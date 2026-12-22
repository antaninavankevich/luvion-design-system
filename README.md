# Luvion by Tonya Vankevich 

https://github.com/user-attachments/assets/ce3e8d3a-088f-40a0-acad-69a7ca83bcef

A universal dark design system for mobile apps in any niche. One set of components, seven accent hues, glass surfaces and big confident numbers. The same screens become a smart home, a shop or a fitness tracker by swapping the content and the hue, never the components.

- Tokens: [tokens/luvion.tokens.json](tokens/luvion.tokens.json) (DTCG format), [tokens/luvion.css](tokens/luvion.css) (CSS custom properties)
- Components in code: [components/](components) – all 66 in HTML + CSS, see the [catalog](components/catalog.html); check a page with `python scripts/check.py`
- Rules: [docs/foundations.md](docs/foundations.md), [docs/components.md](docs/components.md), [docs/patterns.md](docs/patterns.md)
- How to design a new screen with Luvion: [docs/screen-recipe.md](docs/screen-recipe.md)
- Credits: icons by [Lucide](https://lucide.dev) (ISC licence); photos on the example screens from [Unsplash](https://unsplash.com) (Unsplash licence)

## AI-ready

The system is written for people and for AI agents. An agent given this repository can design a new app in Luvion without a human in the loop:

| File | For |
|---|---|
| [AGENTS.md](AGENTS.md), [CLAUDE.md](CLAUDE.md) | entry point: binding rules, sources of truth, output checklist |
| [ai/rules.md](ai/rules.md) | rules with IDs (C1, T4, L4…) to validate a design |
| [ai/components.json](ai/components.json) | component manifest: properties, rules and a measured spec for every variant |
| [docs/patterns.md](docs/patterns.md) | measured screen patterns built from components |
| [ai/reference-screens.json](ai/reference-screens.json) | the 12 reference screens as measured layer trees |
| [.claude/skills/luvion-design](.claude/skills/luvion-design/SKILL.md) | Claude skill: the step-by-step workflow for a new app |
| [llms.txt](llms.txt) | index for language models |
| [tokens/](tokens) | DTCG tokens and CSS |
| [components/](components) | every component in HTML + CSS, ready to use; [catalog](components/catalog.html) next to the Figma images |
| [examples/fitness/](examples/fitness) | the Fitness reference screens rebuilt from the code library |
| [scripts/check.py](scripts/check.py) | checks a built page against the rules in headless Chrome |

The three example apps (Smart home – Amber, E-commerce – Mono, Fitness – Lime) set the quality bar for anything an agent builds.

## What is inside

| Layer | Count |
|---|---|
| Accent hues | 7: blue, violet, lime, mint, coral, amber, mono |
| Roles per hue | 13: base, light, deep, glow, on, pair, soft-16, soft-32, rim, halo, ember, msg-from, msg-to |
| Core colours | backgrounds, text, glass 04–80, strokes, scrims, status + soft fills |
| Text styles | 22: Display, Heading, Body, Label, Button, Caption, Overline, Numeric |
| Effects | Glass, Glass Frost, Glass + Glow, Rim Light, shadows, glows; glows follow the accent hue |
| Spacing / radius | space 4–64, radius 12 / 24 / 32 / 44 / pill |
| Components | 64 with measured variant specs: plasma background and 7 groups (Actions, Inputs, Selection, Navigation, Feedback, Overlays, Content) |
| Icons | Lucide, stroke 1.75, bound to text colour |
| Example apps | Smart home – Amber, E-commerce – Mono, Fitness – Lime |

## Theming in one line

Components only ever use `accent/*`. A theme points `accent/*` at one hue of the palette:

```html
<html data-hue="lime">
```

## Use it in code

```html
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600&family=Unbounded:wght@400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="tokens/luvion.css">
<link rel="stylesheet" href="components/luvion-components.css">
<script src="components/luvion.js" defer></script>

<html data-hue="lime"> …
<div class="lv-screen" data-name="Today">
  <button class="lv-button" data-variant="primary" data-size="l"><span data-slot="label">Start</span></button>
</div>
```

Check a page: `python scripts/check.py app/index.html`. Screenshot: `python scripts/shoot.py app/index.html`.

## Add a component

Add a row to `docs/components.md`, its spec in `specs/<Component>.json` (see `specs/_example.json`), its CSS in `components/css/` and markup in `components/html/`, then run `python scripts/build_ai.py` and `python scripts/build_components.py`. The build validates the spec against the tokens.

## For the author

The system is drawn in a private Figma file. After changes there: `node scripts/export_components.mjs` (needs the Figma Bridge plugin, path in `FIGMA_BRIDGE_CLIENT`), `node scripts/export_tokens.mjs`, `python scripts/build_tokens.py`, `python scripts/build_ai.py`, `python scripts/build_components.py`.
