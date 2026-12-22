# Screen recipe: how to design a new app with Luvion

This is the workflow behind the three example apps (Smart home – Amber, E-commerce – Mono, Fitness – Lime). Follow it step by step and a new app comes out at the same level.

## 1. Choose the hue by the niche

| Niche | Hue |
|---|---|
| Home, food, comfort | amber |
| Fashion, premium, editorial | mono |
| Sport, energy, activity | lime |
| Health, finance | mint |
| Social, dating, lifestyle | coral |
| Creative, education | violet |
| Anything else | blue |

Tie-breaks: the product's main promise decides. Effort and performance (training, racing, climbing) → lime; calm, care and recovery (yoga, meditation, sleep, physio) → mint; money → mint; learning → violet. When two fit equally, take the one whose example app is closest (lime: Fitness), and never mix two hues in one app.

## 2. Plan four screens that tell one story

A case is four screens in one row: the entry (overview), a detail, the action in progress, the result. Examples: Home → Room → Device → Scenes; Shop → Product → Bag → Order placed; Today → Workout → Active → Progress.

## 3. Find the photos

- [Unsplash](https://unsplash.com), dark and low-key, one clear subject, matching the hue's mood.
- 1 hero photo per screen at most. Always under a `bg/base` gradient shade where text sits on it.
- On mono and lime: desaturate photos (saturation −100) so the accent is the only colour.

## 4. Lay out the screen

Frame 393×852, `bg/base`, corner 56 in presentations, clip content.

| Zone | Position |
|---|---|
| Status bar | top, full width |
| Header | top-level: x 24, y 68, Caption (date or context, text/secondary) over Heading/H1 title, a Glass M icon button on the right. Detail and in-progress: back and action icon buttons at y 60, title in the content (docs/patterns.md) |
| Main reading | 16 under the header: one big number (Numeric/Hero or Large) or a Gauge L with a soft accent glow behind it |
| Supporting row | Stat Tiles in a row, gap 12, equal widths |
| Content | Section title Heading/H3, then cards or list rows in glass cards radius 32 |
| Bottom | Tab Bar floating 34 above the bottom with a fade behind it, or one Primary Button L full width (361) on detail screens |
| Home indicator | the component, y 839 (bottom edge 8 above the screen bottom) |

Margins 16 for cards, 24 for text. Gaps: 12 inside groups, 24–28 between groups. Nothing may sit under the tab bar.

## 5. Use only the system

- Instances only. Swap icons (Lucide) and text through properties.
- Missing piece? Add it to the system first with a neutral name (a row in docs/components.md, then `python scripts/build_ai.py`), check its group by export, then use it.
- Recurring layouts (header, main reading, photo hero, photo card, bottom fade) are in docs/patterns.md with measurements.
- Selected state is always glass/10 + accent/light stroke and text.
- One accent moment per area: the active chip, the current bar, the gauge arc, the main button.

## 6. Numbers

- At most one big number per screen, the main reading only (none on a detail screen with a Photo hero). Cards and tiles use Heading/H1–H3.
- Size follows glyph count (see foundations). Values always in full, no ellipsis.

## 7. Apply the hue

Rebind `accent/*` → `<hue>/*` on the four screens (fills, strokes, gradient stops, effects). Nothing else changes.

## 8. Check

Export the section and look for: overlaps with the tab bar or fade, text touching edges or rings, broken auto layout, wrong icons, photos without a shade, more than one big number. Fix in the system, not on the screen.

## 9. Credit

Section head: «Example screens built from Luvion components in the <hue> accent. Photos: Unsplash.» Icons: Lucide.
