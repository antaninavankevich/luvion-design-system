---
name: luvion-design
description: Design mobile app screens with the Luvion design system (dark, glass, 7 accent hues). Use when asked to design, mock up or build an app, a screen set or a case study with Luvion, in Figma or in code.
---

# Designing with Luvion

1. Read `AGENTS.md`, `ai/rules.md`, `ai/components.json` (with the variant specs) and `docs/patterns.md`. Load tokens from `tokens/luvion.tokens.json` (in code `tokens/luvion.css`).
2. Pick the hue from the niche table in `docs/screen-recipe.md`. Say which and why in one line.
3. Plan four screens as one story: overview → detail → in progress → result. Write each screen as a list of components from the manifest, top to bottom, with its big number named (a detail screen with a Photo hero has none).
4. Check the plan against `ai/rules.md`. If a needed piece is missing, design it as a new component first (neutral name, variants, note): add a row to `docs/components.md`, its spec in `specs/<Component>.json` (see `specs/_example.json`), and in code its CSS in `components/css/` and markup in `components/html/`; run `python scripts/build_ai.py` and `python scripts/build_components.py`.
5. Find photos on Unsplash: dark, low-key, one subject; desaturate on mono and lime.
6. Build the screens from instances only (Figma), or in code from the library in `components/` (markup in `components/html/`, never restyled), each screen in `<div class="lv-screen">`. Headers, main reading, photo hero, photo card and fades as in `docs/patterns.md`. Margins 16 / 24, tab bar floating 34 above the bottom.
7. Apply the hue: `accent/*` → `<hue>/*` on the screens only.
8. Check: `python scripts/check.py <page>` must end with 0 fail; then look at `python scripts/shoot.py <page>` for what a script cannot judge (composition, photo, copy). Fix in the system, not on the screen.
9. Credit: «Photos: Unsplash. Icons: Lucide.»

Reference level: `assets/screens/` (Smart home – Amber, E-commerce – Mono, Fitness – Lime). A new case must look as finished as these.
