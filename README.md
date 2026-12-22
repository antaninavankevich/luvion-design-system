# Luvion by Tonya Vankevich

A universal dark design system for mobile apps in any niche. One set of components, seven accent hues, glass surfaces and big confident numbers. The same screens become a smart home, a shop or a fitness tracker by swapping the content and the hue, never the components.

- Figma: file «Luvion by Tonya Vankevich», page «Luvion — Mobile DS»
- Tokens: [tokens/luvion.tokens.json](tokens/luvion.tokens.json) (DTCG format), [tokens/luvion.css](tokens/luvion.css) (CSS custom properties)
- Rules: [docs/foundations.md](docs/foundations.md), [docs/components.md](docs/components.md)
- How to design a new screen with Luvion: [docs/screen-recipe.md](docs/screen-recipe.md)
- Credits: icons by [Lucide](https://lucide.dev) (ISC licence); photos on the example screens from [Unsplash](https://unsplash.com) (Unsplash licence)

## AI-ready

The system is written for people and for AI agents. An agent given this repository can design a new app in Luvion without a human in the loop:

| File | For |
|---|---|
| [AGENTS.md](AGENTS.md), [CLAUDE.md](CLAUDE.md) | entry point: binding rules, sources of truth, output checklist |
| [ai/rules.md](ai/rules.md) | rules with IDs (C1, T4, L4…) to validate a design |
| [ai/components.json](ai/components.json) | component manifest: category, variants, properties, rules |
| [.claude/skills/luvion-design](.claude/skills/luvion-design/SKILL.md) | Claude skill: the step-by-step workflow for a new app |
| [llms.txt](llms.txt) | index for language models |
| [tokens/](tokens) | DTCG tokens and CSS |

The three example apps (Smart home – Amber, E-commerce – Mono, Fitness – Lime) set the quality bar for anything an agent builds.

## What is inside

| Layer | Count |
|---|---|
| Accent hues | 7: blue, violet, lime, mint, coral, amber, mono |
| Roles per hue | 13: base, light, deep, glow, on, pair, soft-16, soft-32, rim, halo, ember, msg-from, msg-to |
| Core colours | backgrounds, text, glass 04–80, strokes, scrims, status + soft fills |
| Text styles | 22: Display, Heading, Body, Label, Button, Caption, Overline, Numeric |
| Effects | Glass, Glass Frost, Glass + Glow, Rim Light, shadows, glows |
| Spacing / radius | space 4–64, radius 12 / 24 / 32 / 44 / pill |
| Components | 56 in 7 groups: Actions, Inputs, Selection, Navigation, Feedback, Overlays, Content |
| Icons | Lucide, stroke 1.75, bound to text colour |
| Example apps | Smart home – Amber, E-commerce – Mono, Fitness – Lime |

## Theming in one line

Components only ever use `accent/*`. A theme points `accent/*` at one hue of the palette:

```html
<html data-hue="lime">
```

In Figma the Theme collection does the same; with a single mode, a screen in another hue is made by rebinding `accent/*` → `<hue>/*` inside that screen only.

## Rebuild the tokens

1. Export variables and styles from Figma to `tokens/figma-export.json` (via the Figma Plugin API).
2. Run `python scripts/build_tokens.py`.
