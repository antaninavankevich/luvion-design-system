"""Build ai/components.json and llms.txt.

Sources:
- tokens/figma-components.json  (scripts/export_components.mjs, read from Figma): the truth for names,
  categories, component properties, variants and their measured spec.
- docs/components.md             : the human rules for each component. This is the file to edit by hand;
  ai/components.json is generated and is overwritten on every build.

Run: python scripts/build_ai.py
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
md = (ROOT / "docs" / "components.md").read_text(encoding="utf-8")
figma = json.loads((ROOT / "tokens" / "figma-components.json").read_text(encoding="utf-8"))["components"]

# rules per component name from the markdown tables (last column)
rules, order = {}, []
for line in md.splitlines():
    if not line.startswith("|") or line.startswith("|---") or line.startswith("| Component"):
        continue
    cells = [c.strip() for c in line.strip("|").split("|")]
    for n in [x.strip() for x in cells[0].split(",")]:
        rules[n] = cells[-1]
        order.append(n)


def clean(node):
    """Drop canvas positions of the component itself; keep child positions (they are offsets inside it)."""
    out = {k: v for k, v in node.items() if k not in ("type",)}
    if "children" in node:
        out["children"] = [clean(c) for c in node["children"]]
    return out


components, missing_rules = [], []
for c in figma:
    name = c["name"]
    group = c["group"] or ""
    m = re.match(r"\d\d (.+)", group)
    category = m.group(1) if m else "Backgrounds"
    props = {}
    for k, d in c["properties"].items():
        props[k] = {"type": "variant", "options": d["options"], "default": d["default"]} if d["type"] == "variant" \
            else {"type": d["type"], "default": d["default"]}
    variants = []
    for v in c["variants"]:
        spec = clean(v)
        spec.pop("x", None); spec.pop("y", None)
        variants.append(spec)
    if name not in rules:
        missing_rules.append(name)
    components.append({
        "name": name,
        "category": category,
        "figma_id": c["id"],
        "properties": props,
        "rules": rules.get(name, ""),
        "variants": variants,
    })

components.sort(key=lambda c: (c["category"] != "Backgrounds", order.index(c["name"]) if c["name"] in order else 999))

manifest = {
    "system": "Luvion by Tonya Vankevich",
    "platform": "mobile, 393×852, dark",
    "generated": "by scripts/build_ai.py from tokens/figma-components.json (Figma) and docs/components.md. Do not edit by hand.",
    "tokens": "tokens/luvion.tokens.json, tokens/luvion.css",
    "rules": "ai/rules.md",
    "patterns": "docs/patterns.md",
    "reference_screens": "ai/reference-screens.json",
    "theming": "components use accent/* only; set the hue by pointing accent/* at palette.<hue>",
    "hues": ["blue", "violet", "lime", "mint", "coral", "amber", "mono"],
    "icons": "Lucide, stroke 1.75",
    "photos": "Unsplash",
    "spec_legend": {
        "w, h": "size in px; 'fill' = stretches to its container",
        "layout": "auto layout: dir row/column, gap, padding [top, right, bottom, left], align primary/counter",
        "radius": "corner radius in px (999 = pill)",
        "fills, strokes": "token names (colour variables) or a literal when the layer is not bound",
        "effect": "effect style from tokens/luvion.tokens.json → effect.*, or 'blur N' for a layer blur",
        "style": "text style from tokens → typography.*",
        "component": "the nested component instance, as 'Set / Variant'",
        "x, y": "position of a child inside its parent",
    },
    "components": components,
}
(ROOT / "ai" / "components.json").write_text(json.dumps(manifest, indent=1, ensure_ascii=False), encoding="utf-8")

llms = f"""# Luvion by Tonya Vankevich

> Universal dark design system for mobile apps in any niche: 7 accent hues × 13 roles, glass surfaces, Unbounded + Manrope, {len(components)} components with measured specs, springs. Built in Figma, exported to tokens and specs. Icons: Lucide. Photos: Unsplash.

## Start here
- [AGENTS.md](AGENTS.md): binding rules, sources of truth in order of authority, output checklist
- [ai/rules.md](ai/rules.md): rules with IDs for validation
- [ai/components.json](ai/components.json): every component with properties, variants and a measured spec per variant

## Tokens
- [tokens/luvion.tokens.json](tokens/luvion.tokens.json): DTCG tokens (colour, palette, typography, space, radius, effects)
- [tokens/luvion.css](tokens/luvion.css): CSS custom properties, theme via data-hue, accent-driven effects and plasma

## Docs
- [docs/foundations.md](docs/foundations.md): colour, type, numbers, glass, motion, copy and data
- [docs/components.md](docs/components.md): components with reasons (the file to edit; the JSON is generated)
- [docs/patterns.md](docs/patterns.md): measured screen patterns built from components (header, main reading, photo hero, photo card, fades)
- [docs/screen-recipe.md](docs/screen-recipe.md): workflow for a new app

## Reference
- [assets/screens](assets/screens): Smart home (amber), E-commerce (mono), Fitness (lime)
- [ai/reference-screens.json](ai/reference-screens.json): the same 12 screens as measured layer trees
"""
(ROOT / "llms.txt").write_text(llms, encoding="utf-8")
print(f"components.json: {len(components)} components; llms.txt written")
if missing_rules:
    print("no rules in docs/components.md for:", ", ".join(missing_rules))
