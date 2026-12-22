// Author tool: read variables, text styles and effect styles from the Luvion Figma file into
// tokens/figma-export.json, the input of scripts/build_tokens.py. Agents do not need it.
// Needs the Figma Bridge plugin running in the Luvion file; set FIGMA_BRIDGE_CLIENT to its client/bridge.mjs.
import { writeFileSync } from "node:fs";
import { pathToFileURL } from "node:url";

const client = process.env.FIGMA_BRIDGE_CLIENT;
if (!client) { console.error("Set FIGMA_BRIDGE_CLIENT to the Figma Bridge client/bridge.mjs"); process.exit(1); }
const { connect } = await import(pathToFileURL(client).href);
const fb = await connect({ file: "Luvion" });

const res = await fb.run(`
const hex = c => '#' + [c.r, c.g, c.b].map(x => Math.round(x * 255).toString(16).padStart(2, '0')).join('').toUpperCase()
  + (c.a !== undefined && c.a < 1 ? Math.round(c.a * 255).toString(16).padStart(2, '0').toUpperCase() : '');
const all = await figma.variables.getLocalVariablesAsync();
const byId = Object.fromEntries(all.map(v => [v.id, v]));
const collections = [];
for (const c of await figma.variables.getLocalVariableCollectionsAsync()) {
  if (!c.name.startsWith('Luvion')) continue;
  const mode = c.modes[0];
  const items = [];
  for (const id of c.variableIds) {
    const v = byId[id]; let val = v.valuesByMode[mode.modeId]; let alias = null;
    if (val && val.type === 'VARIABLE_ALIAS') { const t = byId[val.id]; alias = t.name; val = Object.values(t.valuesByMode)[0]; }
    items.push({ name: v.name, type: v.resolvedType, value: v.resolvedType === 'COLOR' ? hex(val) : val, alias, description: v.description || null, scopes: v.scopes });
  }
  const key = it => it.type === 'FLOAT' ? [1, it.name.split('/')[0], it.value] : [0, '', 0];
  items.sort((a, b) => { const x = key(a), y = key(b); return x[0] - y[0] || x[1].localeCompare(y[1]) || x[2] - y[2]; });
  collections.push({ name: c.name, mode: mode.name, items });
}
const own = s => s.name.startsWith('Luvion/');
const bare = n => n.slice('Luvion/'.length);
const text = (await figma.getLocalTextStylesAsync()).filter(own).map(s => ({ name: bare(s.name), family: s.fontName.family, style: s.fontName.style, size: s.fontSize,
  lineHeight: s.lineHeight, letterSpacing: s.letterSpacing, textCase: s.textCase, description: s.description || null }));
const effects = (await figma.getLocalEffectStylesAsync()).filter(own).map(s => ({ name: bare(s.name), description: s.description || null,
  effects: s.effects.map(e => { const o = { ...e, boundVariables: null }; o.color = e.color ? hex(e.color) : null; return o; }) }));
return { collections, text, effects };
`, {}, { timeoutSec: 120 });

const data = res.result || res;
writeFileSync(new URL("../tokens/figma-export.json", import.meta.url), JSON.stringify({ result: data }, null, 1));
console.log("collections:", data.collections.map(c => `${c.name} ${c.items.length}`).join(", "), "| text", data.text.length, "| effects", data.effects.length);
process.exit(0);
