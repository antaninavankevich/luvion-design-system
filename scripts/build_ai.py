"""Build ai/components.json and llms.txt.

Sources:
- tokens/figma-components.json  (scripts/export_components.mjs, read from Figma): the truth for names,
  categories, component properties, variants and their measured spec.
- docs/components.md             : the human rules for each component. This is the file to edit by hand;
  ai/components.json is generated and is overwritten on every build.
- specs/<Component>.json         : optional hand-written spec for a component that exists only in code
  (rule K3). Same shape as a Figma component: {"properties": {...}, "variants": [...]}.

A row in docs/components.md with no Figma spec is NOT dropped: it is added with "source": "code", using
specs/<Component>.json when present, and the build prints it so the author can add it to Figma later.

Run: python scripts/build_ai.py
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
md = (ROOT / "docs" / "components.md").read_text(encoding="utf-8")
figma = json.loads((ROOT / "tokens" / "figma-components.json").read_text(encoding="utf-8"))["components"]

# rules per component name from the markdown tables (last column)
rules, order, category_of = {}, [], {}
section = ""
for line in md.splitlines():
    if line.startswith("## "):
        section = line[3:].strip()
        continue
    if not line.startswith("|") or line.startswith("|---") or line.startswith("| Component"):
        continue
    cells = [c.strip() for c in line.strip("|").split("|")]
    for n in [x.strip() for x in cells[0].split(",")]:
        rules[n] = cells[-1]
        order.append(n)
        category_of[n] = re.sub(r"^\d\d\s*", "", section)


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
        "source": "figma",
        "variants": variants,
    })

SPEC_KEYS = {"name", "w", "h", "layout", "radius", "fills", "strokes", "effect", "style", "text", "component", "x", "y",
             "children", "opacity", "gradient", "arc", "strokeWeight", "strokeCap", "iconColor", "iconStroke"}
TOKENS = json.loads((ROOT / "tokens" / "luvion.tokens.json").read_text(encoding="utf-8"))


def token_names(node, path=()):
    for k, v in node.items():
        if k.startswith("$"):
            continue
        if isinstance(v, dict) and "$value" in v:
            yield "/".join(path + (k,))
        elif isinstance(v, dict):
            yield from token_names(v, path + (k,))


COLOR_TOKENS = {n.split("/", 1)[1] for n in token_names(TOKENS) if n.startswith("color/")} | {f"accent/{r}" for r in
    ["base", "light", "deep", "glow", "on", "pair", "soft-16", "soft-32", "rim", "halo", "ember", "msg-from", "msg-to"]}
TEXT_STYLES = {n.split("/", 1)[1].lower() for n in token_names(TOKENS) if n.startswith("typography/")}
RADII = {int(v["$value"].rstrip("px")) for v in TOKENS.get("radius", {}).values()}


def validate(spec, where, errors):
    for k in spec:
        if k not in SPEC_KEYS:
            errors.append(f"{where}: unknown key '{k}' (see spec_legend)")
    for d in ("w", "h"):
        if d in spec and not (isinstance(spec[d], (int, float)) or spec[d] in ("fill", "hug")):
            errors.append(f"{where}: {d} must be a number, 'fill' or 'hug'")
    for d in ("fills", "strokes"):
        for t in spec.get(d, []) or []:
            if not (t in COLOR_TOKENS or t.startswith("#") or t.startswith("gradient")):
                errors.append(f"{where}: {d} '{t}' is not a colour token")
    if "style" in spec and spec["style"].lower() not in TEXT_STYLES:
        errors.append(f"{where}: text style '{spec['style']}' does not exist")
    if isinstance(spec.get("radius"), (int, float)) and spec["radius"] not in RADII:
        errors.append(f"{where}: radius {spec['radius']} is not in the radius scale {sorted(RADII)}")
    for c in spec.get("children", []):
        validate(c, f"{where} > {c.get('name', '?')}", errors)


spec_errors = []

# K3: components described in docs/components.md that are not in Figma yet
code_only = []
known = {c["name"] for c in components}
for name in order:
    if name.startswith("_") or name in known:
        continue
    known.add(name)
    spec_file = ROOT / "specs" / f"{name}.json"
    spec = json.loads(spec_file.read_text(encoding="utf-8")) if spec_file.exists() else {}
    for v in spec.get("variants", []):
        validate(v, f"specs/{name}.json > {v.get('name', '?')}", spec_errors)
    components.append({
        "name": name,
        "category": category_of.get(name) or "Code",
        "figma_id": None,
        "properties": spec.get("properties", {}),
        "rules": rules[name],
        "source": "code",
        "variants": spec.get("variants", []),
    })
    code_only.append(name + ("" if spec_file.exists() else " (no specs/ file: build it from its rules)"))

slug = lambda n: re.sub(r"[^a-z0-9]+", "-", n.lower()).strip("-")
for c in components:
    html = ROOT / "components" / "html" / f"{slug(c['name'])}.html"
    if html.exists():
        first = next((l for l in html.read_text(encoding="utf-8").splitlines() if l.strip().startswith("<") and not l.strip().startswith("<!--")), "")
        c["code"] = {"class": "lv-" + slug(c["name"]), "markup": f"components/html/{slug(c['name'])}.html", "example": first.strip()}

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
        "x, y": "position of a child inside its parent (Figma measurement; in code use the layout, not x/y)",
        "w, h hug": "'hug' = the size follows the content",
        "code": "the component in the code library: CSS class, file with markup of every variant, and the default markup",
        "arc": "for a partial ellipse: start and end angle in degrees (0 = 3 o'clock, clockwise) and inner radius",
        "iconColor, iconStroke": "colour token and stroke width of a Lucide icon instance",
        "gradient": "gradient stops as 'token alpha% @position%'",
        "source": "figma = drawn in Figma and measured; code = added in code by rule K3, spec from specs/<name>.json",
    },
    "components": components,
}
(ROOT / "ai" / "components.json").write_text(json.dumps(manifest, indent=1, ensure_ascii=False), encoding="utf-8")

llms = f"""# Luvion by Tonya Vankevich

> Universal dark design system for mobile apps in any niche: 7 accent hues × 13 roles, glass surfaces, Unbounded + Manrope, {len(components)} components with measured specs, springs. Everything an agent needs is in this repository. Icons: Lucide. Photos: Unsplash.

## Start here
- [AGENTS.md](AGENTS.md): binding rules, sources of truth in order of authority, output checklist
- [ai/rules.md](ai/rules.md): rules with IDs for validation
- [ai/components.json](ai/components.json): every component with properties, variants, a measured spec per variant and its code
- [components/](components): the components in HTML + CSS (luvion-components.css, html/ markup per component, luvion.js icons, catalog.html)
- [scripts/check.py](scripts/check.py): check a built page against the rules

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
print(f"components.json: {len(components)} components ({sum('code' in c for c in components)} with code); llms.txt written")
if spec_errors:
    print("spec errors:\n  " + "\n  ".join(spec_errors))
if code_only:
    print("code-only components (in docs/components.md, not in Figma yet):", "; ".join(code_only))
if missing_rules:
    print("no rules in docs/components.md for:", ", ".join(missing_rules))
