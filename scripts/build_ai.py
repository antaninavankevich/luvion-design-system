"""Build ai/components.json from docs/components.md and ai/llms.txt index.

Run: python scripts/build_ai.py
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
md = (ROOT / "docs" / "components.md").read_text(encoding="utf-8")

components, category = [], None
for line in md.splitlines():
    m = re.match(r"## (\d\d) (.+)", line)
    if m:
        category = m.group(2).strip()
        continue
    if not line.startswith("|") or line.startswith("|---") or category is None:
        continue
    cells = [c.strip() for c in line.strip("|").split("|")]
    if cells[0] in ("Component",):
        continue
    if len(cells) == 2:
        name, props, rules = cells[0], "", cells[1]
    else:
        name, props, rules = cells[0], cells[1], cells[2]
    variants, text_props = {}, []
    for part in [p.strip() for p in props.split(";") if p.strip()]:
        mm = re.match(r"(\w[\w ]*?) ((?:[\w.+]+(?: \d+)?)(?: / [\w.+]+(?: \d+)?)+)$", part)
        if mm:
            variants[mm.group(1)] = [v.strip() for v in mm.group(2).split("/")]
        else:
            text_props += [p.strip() for p in part.split(",") if p.strip()]
    for n in [x.strip() for x in name.split(",")]:
        components.append({"name": n, "category": category, "variants": variants,
                           "properties": text_props, "rules": rules})

manifest = {
    "system": "Luvion by Tonya Vankevich",
    "platform": "mobile, 393×852, dark",
    "tokens": "tokens/luvion.tokens.json",
    "rules": "ai/rules.md",
    "theming": "components use accent/* only; set the hue by pointing accent/* at palette.<hue>",
    "hues": ["blue", "violet", "lime", "mint", "coral", "amber", "mono"],
    "icons": "Lucide, stroke 1.75",
    "photos": "Unsplash",
    "components": components,
}
(ROOT / "ai" / "components.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")

llms = f"""# Luvion by Tonya Vankevich

> Universal dark design system for mobile apps in any niche: 7 accent hues × 13 roles, glass surfaces, Unbounded + Manrope, {len(components)} components, springs. Built in Figma, exported to tokens. Icons: Lucide. Photos: Unsplash.

## Start here
- [AGENTS.md](AGENTS.md): binding rules and output checklist for AI agents
- [ai/rules.md](ai/rules.md): rules with IDs for validation
- [ai/components.json](ai/components.json): component manifest (variants, properties, rules)

## Tokens
- [tokens/luvion.tokens.json](tokens/luvion.tokens.json): DTCG tokens (colour, palette, typography, space, radius, effects)
- [tokens/luvion.css](tokens/luvion.css): CSS custom properties, theme via data-hue

## Docs
- [docs/foundations.md](docs/foundations.md): colour, type, numbers, glass, motion
- [docs/components.md](docs/components.md): components with reasons
- [docs/screen-recipe.md](docs/screen-recipe.md): workflow for a new app

## Reference
- [assets/screens](assets/screens): Smart home (amber), E-commerce (mono), Fitness (lime)
"""
(ROOT / "llms.txt").write_text(llms, encoding="utf-8")
print(f"components.json: {len(components)} components; llms.txt written")
