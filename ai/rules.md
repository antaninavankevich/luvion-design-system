# Luvion rules (machine checklist)

Each rule is an ID, a rule and a check. Agents validate a design against all of them.

## Colour

| ID | Rule | Check |
|---|---|---|
| C1 | Screen background is `bg/base` #070708 | no other screen fill |
| C2 | Text uses `text/primary`, `text/secondary` (60 %), `text/tertiary` (40 %); on white or `accent/base` use `text/inverse` or `accent/on` | contrast ≥ 4.5 for body |
| C3 | Surfaces are `glass/04–10` with the Glass effect; sheets and menus Glass Frost | no opaque grey cards |
| C4 | Accent only via `accent/*`; hue chosen per product | no hard-coded hue in components |
| C5 | Selected = `glass/10` + 1 px `accent/light` stroke + `accent/light` text and icon | no `accent/soft-16` selected fills |
| C6 | Status colours only for meaning (success, warning, error) | not decorative |
| C7 | One accent moment per area (active chip, current bar, arc, main button) | count accents per area |

## Type

| ID | Rule | Check |
|---|---|---|
| T1 | Unbounded for display, headings, numbers; Manrope for body, labels, buttons | only these two families |
| T2 | Only the main reading is big: Numeric/Hero 88 (≤5 glyphs), Large 72 (≤6 full width, ≤3 in Gauge L), Medium 48 (4–6 in Gauge L) | one Numeric/* per screen |
| T3 | Numbers in cards, tiles, rows use Heading/H1–H3 | no Numeric/* in cards |
| T4 | Values are never truncated, never an ellipsis; choose a size or variant that fits | no «…» anywhere |
| T5 | Gauge: Length=Short for ≤3 glyphs, Length=Long for 4–6 | variant matches value |
| T6 | Copy in English, neutral in components; no «·» | search for «·» |

## Layout

| ID | Rule | Check |
|---|---|---|
| L1 | Screen 393×852; margins 16 for cards, 24 for text | |
| L2 | Header at y 68: Caption over Heading/H1, Glass M icon button on the right | |
| L3 | Groups 24–28 apart, items 12 apart, card padding 20 | |
| L4 | Tab Bar floats 34 above the bottom with a fade; nothing sits under it | no overlap |
| L5 | Detail screens end with one Primary Button L, width 361 | |
| L6 | Radius: tiles 24, cards 28–32, sheets 44, pills 999 | |

## Components

| ID | Rule | Check |
|---|---|---|
| K1 | Every element is an instance of `ai/components.json` | no detached layers |
| K2 | Text goes through component text properties | |
| K3 | Missing piece → new component first (neutral name, variants, note, captions), then use | |
| K4 | Icons are Lucide, stroke 1.75, colour from `text/*` | |

## Imagery and motion

| ID | Rule | Check |
|---|---|---|
| I1 | Photos from Unsplash: dark, low-key, one subject; credit «Photos: Unsplash» | |
| I2 | Text on photos only over a `bg/base` gradient shade | |
| I3 | On mono and lime, photos are desaturated | |
| M1 | Motion is springs; loaders linear (spinner 0.9 s, skeleton 1.4 s) | |
