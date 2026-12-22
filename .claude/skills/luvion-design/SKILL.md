---
name: luvion-design
description: Design mobile app screens with the Luvion design system (dark, glass, 7 accent hues). Use when asked to design, mock up or build an app, a screen set or a case study with Luvion, in Figma or in code.
---

# Designing with Luvion

1. Read `AGENTS.md`, `ai/rules.md` and `ai/components.json`. Load tokens from `tokens/luvion.tokens.json`.
2. Pick the hue from the niche table in `docs/screen-recipe.md`. Say which and why in one line.
3. Plan four screens as one story: overview → detail → in progress → result. Write each screen as a list of components from the manifest, top to bottom, with the one big number named.
4. Check the plan against `ai/rules.md`. If a needed piece is missing, design it as a new component first (neutral name, variants, note) and add it to `ai/components.json`.
5. Find photos on Unsplash: dark, low-key, one subject; desaturate on mono and lime.
6. Build the screens from instances only (Figma) or from the tokens in `tokens/luvion.css` (code). Header at y 68, margins 16 / 24, tab bar floating 34 above the bottom.
7. Apply the hue: `accent/*` → `<hue>/*` on the screens only.
8. Export and check: overlaps with the tab bar, text touching edges or rings, ellipses, more than one big number, missing shades under text on photos. Fix in the system, not on the screen.
9. Credit: «Photos: Unsplash. Icons: Lucide.»

Reference level: `assets/screens/` (Smart home – Amber, E-commerce – Mono, Fitness – Lime). A new case must look as finished as these.
