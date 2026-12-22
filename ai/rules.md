# Luvion rules (machine checklist)

Each rule is an ID, a rule and a check. Agents validate a design against all of them.

## Colour

| ID | Rule | Check |
|---|---|---|
| C1 | Screen background is `bg/base` #070708 | no other screen fill |
| C2 | Text uses `text/primary`, `text/secondary` (60 %), `text/tertiary` (52 %, the smallest that keeps 4.5:1 on bg/base and glass); on white or `accent/base` use `text/inverse` or `accent/on` | contrast ≥ 4.5 for text under 18 px, ≥ 3 for larger, disabled states excepted (`scripts/check.py`) |
| C3 | Surfaces are `glass/04–10` with the Glass effect, which includes a 1 px `stroke/hairline` edge (in code: `.lv-glass`); sheets and menus Glass Frost (`.lv-glass-frost`) | no opaque grey cards, no coloured card outlines, no second outline |
| C4 | Accent only via `accent/*`; hue chosen per product | no hard-coded hue in components |
| C5 | Selected = `glass/10` + 1 px `accent/light` stroke + `accent/light` text and icon | no `accent/soft-16` selected fills |
| C6 | Status colours only for meaning (success, warning, error) | not decorative |
| C7 | One accent moment per area: a card, a header block or a full-width row of tiles is one area (active chip, current bar, arc, main button). Leading icons of List Rows are part of the row style, not a moment | count accents per area (`scripts/check.py`) |

## Type

| ID | Rule | Check |
|---|---|---|
| T1 | Unbounded for display, headings, numbers; Manrope for body, labels, buttons | only these two families |
| T2 | Only the main reading is big: Numeric/Hero 88 (≤5 glyphs), Large 72 (≤6 full width, ≤3 in Gauge L), Medium 48 (4–6 in Gauge L) | at most one Numeric/* per screen; overview, progress and result screens have exactly one, a detail screen with a Photo hero has none |
| T3 | Numbers in cards, tiles, rows use Heading/H1–H3; the only exception is Card Type=Stat (Display/Default) | no Numeric/* in cards |
| T4 | Values are never truncated, never an ellipsis; choose a size or variant that fits. Only a live status in progress («Listening…») may end in «…» | no «…» in values or titles |
| T5 | Gauge: Length=Short for ≤3 glyphs, Length=Long for 4–6. Every character is a glyph («:», «.», «°», «%», the thousands gap); a separate unit is not | variant matches value |
| T6 | Copy in English, neutral in components; no «·» | search for «·» |

## Layout

| ID | Rule | Check |
|---|---|---|
| L1 | Screen 393×852; margins 16 for cards, 24 for text | |
| L2 | Top-level screens: header at y 68, Caption over Heading/H1, Glass M icon button at x 321 y 72. Detail and in-progress screens: Glass M icon buttons at y 60 (back at x 16, action at x 329), title in the content (docs/patterns.md) | |
| L3 | Groups 24–28 apart (a group is a block with its own heading or a separate card; the header and the main reading under it are one group, 16 apart), items 12 apart, card padding 20 (Stat card 24, Plasma card 32), tile padding 16. Never squeeze a group gap under 24: drop a zone instead | |
| L4 | Tab Bar floats 34 above the bottom with a fade; nothing sits under it. In-progress screens use Player Controls instead, detail screens a Primary Button L | no overlap |
| L5 | Detail screens end with one Primary Button L, width 361 | |
| L6 | Radius: cards 32, tiles 24, sheets 44, pills and info pills 999, icon tiles 16, buttons and inputs as in their spec. A radius not in a component spec is not allowed | |

## Components

| ID | Rule | Check |
|---|---|---|
| K1 | Every element is an instance of a component in `ai/components.json` (in code: a `data-component` element built to its variant spec) or part of a pattern in `docs/patterns.md` | no detached layers, no drawn status bar or home indicator |
| K2 | Text goes through component text properties | |
| K3 | Missing piece → new component first: a row in `docs/components.md` (neutral name, properties, rules), its spec in `specs/<Component>.json`, then `python scripts/build_ai.py`, then use it | the component is in `ai/components.json` with `"source": "code"` |
| K4 | Icons are Lucide, stroke 1.75, colour from `text/*`; inactive tab icons `text/tertiary`; the leading icon of a List Row and the active state of a control may use `accent/light` | |

## Imagery and motion

| ID | Rule | Check |
|---|---|---|
| I1 | Photos from Unsplash: dark, low-key, one subject, no visible brand logos; credit «Photos: Unsplash» | |
| I2 | Text on photos only over a `bg/base` gradient shade | |
| I3 | On mono and lime, photos are fully desaturated; on other hues muted (about `saturate(.4)`) | |
| M1 | Motion is springs; loaders linear (spinner 0.9 s, skeleton 1.4 s) | |
