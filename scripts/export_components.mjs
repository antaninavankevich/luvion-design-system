// Reads every Luvion component from Figma (page «Luvion — Mobile DS») through the Figma Bridge plugin
// and writes tokens/figma-components.json: real component properties, variant sizes, layout, radius,
// token bindings, effect styles and children, plus ai/reference-screens.json.
// Run: FIGMA_BRIDGE_CLIENT=<path to bridge.mjs> node scripts/export_components.mjs
import { writeFileSync } from "node:fs";
import { pathToFileURL } from "node:url";

if (!process.env.FIGMA_BRIDGE_CLIENT) { console.error("Set FIGMA_BRIDGE_CLIENT to the Figma Bridge client (bridge.mjs)."); process.exit(1); }
const { connect } = await import(pathToFileURL(process.env.FIGMA_BRIDGE_CLIENT).href);

const fb = await connect({ file: "Luvion", name: "luvion components export" });
const res = await fb.run(`
  const page = figma.root.children.find(p => p.name.includes('Mobile DS'));
  await page.loadAsync();
  const vars = {}; for (const v of await figma.variables.getLocalVariablesAsync()) vars[v.id] = v.name;
  const effects = {}; for (const e of await figma.getLocalEffectStylesAsync()) effects[e.id] = e.name.replace('Luvion/','');
  const texts = {}; for (const t of await figma.getLocalTextStylesAsync()) texts[t.id] = t.name.replace('Luvion/','');
  const r1 = x => Math.round(x * 10) / 10;
  const hex = c => '#' + [c.r, c.g, c.b].map(v => Math.round(v * 255).toString(16).padStart(2, '0')).join('').toUpperCase();
  const paint = (p, node, key, i) => {
    if (!p || p.visible === false) return null;
    const b = node.boundVariables && node.boundVariables[key] && node.boundVariables[key][i];
    if (b) return vars[b.id] || 'var?';
    if (p.boundVariables && p.boundVariables.color) return vars[p.boundVariables.color.id];
    if (p.type === 'SOLID') return hex(p.color) + (p.opacity !== undefined && p.opacity < 1 ? ' ' + Math.round(p.opacity * 100) + '%' : '');
    if (p.type === 'IMAGE') return 'image';
    return p.type.toLowerCase().replace('gradient_', 'gradient-');
  };
  const paints = (node, key) => Array.isArray(node[key]) ? node[key].map((p, i) => paint(p, node, key, i)).filter(Boolean) : [];
  const radius = n => typeof n.cornerRadius === 'number' ? n.cornerRadius : (n.topLeftRadius !== undefined ? [n.topLeftRadius, n.topRightRadius, n.bottomRightRadius, n.bottomLeftRadius] : undefined);
  async function spec(n, depth) {
    const o = { name: n.name, type: n.type, x: r1(n.x), y: r1(n.y), w: r1(n.width), h: r1(n.height) };
    if (n.layoutSizingHorizontal === 'FILL') o.w = 'fill';
    if (n.layoutSizingVertical === 'FILL') o.h = 'fill';
    if (n.type === 'INSTANCE') { const m = await n.getMainComponentAsync(); if (m) o.component = (m.parent && m.parent.type === 'COMPONENT_SET') ? m.parent.name + ' / ' + m.name : m.name; }
    if (n.layoutMode && n.layoutMode !== 'NONE') {
      o.layout = { dir: n.layoutMode === 'HORIZONTAL' ? 'row' : 'column', gap: n.itemSpacing,
        padding: [n.paddingTop, n.paddingRight, n.paddingBottom, n.paddingLeft], align: n.primaryAxisAlignItems + '/' + n.counterAxisAlignItems };
    }
    const r = radius(n); if (r !== undefined && r !== 0) o.radius = r;
    const f = paints(n, 'fills'); if (f.length) o.fills = f;
    const s = paints(n, 'strokes'); if (s.length) { o.strokes = s; o.strokeWeight = n.strokeWeight; }
    if (n.effectStyleId && effects[n.effectStyleId]) o.effect = effects[n.effectStyleId];
    else if (n.effects && n.effects.filter(e => e.visible !== false).length) o.effect = n.effects.filter(e => e.visible !== false).map(e => e.type === 'LAYER_BLUR' ? 'blur ' + e.radius : e.type.toLowerCase()).join('+');
    if (n.type === 'RECTANGLE' && Array.isArray(n.fills)) { const g = n.fills.find(p => p.type && p.type.startsWith('GRADIENT') && p.visible !== false); if (g) o.gradient = g.gradientStops.map(st => (st.boundVariables && st.boundVariables.color ? vars[st.boundVariables.color.id] : hex(st.color)) + ' ' + Math.round(st.color.a * 100) + '% @' + Math.round(st.position * 100)); }
    if (n.opacity !== undefined && n.opacity < 1) o.opacity = r1(n.opacity);
    if (n.type === 'TEXT') { o.text = n.characters; o.style = texts[n.textStyleId] || null; }
    if (depth > 0 && 'children' in n && n.type !== 'INSTANCE') {
      const kids = n.children.filter(c => c.visible);
      if (kids.length) o.children = await Promise.all(kids.slice(0, 14).map(c => spec(c, depth - 1)));
    }
    return o;
  }
  const seen = new Set(), out = [];
  const top = n => { let s = n; while (s.parent && s.parent.type !== 'PAGE') s = s.parent; return s; };
  const nodes = page.findAll(n => (n.type === 'COMPONENT_SET' || (n.type === 'COMPONENT' && n.parent.type !== 'COMPONENT_SET')) && !n.name.startsWith('Icon/') && !/temp|QA/i.test(top(n).name));
  for (const n of nodes) {
    if (seen.has(n.name)) continue; seen.add(n.name);
    const props = {};
    const defs = n.componentPropertyDefinitions || {};
    for (const [k, d] of Object.entries(defs)) props[k.split('#')[0]] = d.type === 'VARIANT' ? { type: 'variant', options: d.variantOptions, default: d.defaultValue } : { type: d.type.toLowerCase(), default: d.defaultValue };
    const variants = n.type === 'COMPONENT_SET' ? await Promise.all(n.children.map(v => spec(v, 2))) : [await spec(n, 2)];
    let g = n.parent; while (g && g.parent && g.parent.parent && g.parent.parent.type !== 'PAGE') g = g.parent;
    const section = g;
    out.push({ name: n.name, id: n.id, group: section ? section.name : null, description: n.description || null, properties: props, variants });
  }
  const screens = [];
  for (const [app, ids] of Object.entries(params.screens)) for (const id of ids) {
    const sc = await figma.getNodeByIdAsync(id);
    if (sc) screens.push({ app, ...(await spec(sc, 3)) });
  }
  return { count: out.length, components: out, screens };
`, { screens: {
  "Smart home – Amber": ["2:25262", "2:25407", "2:25532", "2:25645"],
  "E-commerce – Mono": ["2:26661", "2:26776", "2:26844", "2:26958"],
  "Fitness – Lime": ["2:28233", "2:28338", "2:28474", "2:28551"],
} }, { timeoutSec: 300 });
const data = res.result || res;
writeFileSync(new URL("../tokens/figma-components.json", import.meta.url), JSON.stringify({ components: data.components }, null, 1));
writeFileSync(new URL("../ai/reference-screens.json", import.meta.url), JSON.stringify({
  note: "The 12 reference screens from Figma, three levels deep: position, size, layout, radius, token bindings, effect styles, text styles and the component of every instance. Use it to match spacing and patterns, not to copy screens.",
  screens: data.screens }, null, 1));
console.log("components:", data.count);
process.exit(0);
