# Foundations

## Principles

1. **Universal.** Every name and every text in the system is neutral: Button, Title, Label, Value, Price. Content comes from the product, not from the system.
2. **Dark and calm.** Background `bg/base` #070708. Light comes from the content (photos, plasma in all 7 hues, the accent), not from borders or drop shadows. Glass surfaces carry a 1 px `stroke/hairline` edge, which is part of the glass, not a border.
3. **Glass, not boxes.** Surfaces are white 4–10 % with the Glass effect (blur 16, Frost 42), which includes a 1 px hairline edge. No coloured strokes on cards.
4. **One accent.** All emphasis uses `accent/*`; it must work in every hue. Never hard-code a hue inside a component.
5. **Generous air.** Screen margins 16, card padding 20, groups 24–28 apart. When in doubt, more air.
6. **Motion is springs.** Thumbs, sheets, toasts and halos move on springs; loaders are linear.

## Colour

| Group | Tokens | Use |
|---|---|---|
| Background | `bg/base` #070708, `bg/elevated` #111113, `bg/sheet` #151517 | screen, raised areas, sheets |
| Text | `text/primary` white, `text/secondary` 60 %, `text/tertiary` 52 %, `text/inverse` #070708 | content, meta, captions, text on white |
| Glass | `glass/04 06 10 20 40 80` | 06 cards and buttons, 10 pressed and selected, 20 tracks and dots |
| Stroke | `stroke/hairline`, `stroke/strong` | `stroke/hairline` (white 10 %) is the 1 px edge of glass surfaces and the divider line; `stroke/strong` for dividers that must read. Never a coloured card outline: the only coloured strokes are the selected state and badges. |
| Scrim | `scrim/16 40 60` | photo shades, dimming behind sheets |
| Status | `status/success warning error` + `-soft-16`, `-soft-32` | badges, banners, validation |

### Accent roles (13 per hue)

| Role | Use |
|---|---|
| base | fills: checkbox, current bar, toggle, progress |
| light | selected text and strokes, rating stars, highlights |
| deep | dark end of gradients |
| glow | glow and plasma colour |
| on | text and icons on `accent/base` |
| pair | second colour of a gradient (white everywhere except lime, which pairs with violet) |
| soft-16, soft-32 | tinted badge fill and stroke |
| rim, halo, ember | rim light, halos behind icons, warm ember of glows |
| msg-from, msg-to | outgoing message gradient |

### Hues

| Hue | base | light | Character |
|---|---|---|---|
| blue | #2F8BFF | #9CCBFF | default: universal, product |
| violet | #8A38F5 | #D4BAFF | calm, creative |
| lime | #C6F53F | #E5F974 | sport, energy |
| mint | #22D3A6 | #A6F5DE | health, finance |
| coral | #FF5C7A | #FFB3C0 | social, lifestyle |
| amber | #F5A65B | #FBC892 | warm apricot: home, food, comfort |
| mono | #FFFFFF | #FFFFFF | white accent on greys: fashion, premium |

Exact values for every hue and role are in `tokens/luvion.tokens.json` → `palette`.

### Selected state (one rule for the whole system)

Selected = `glass/10` fill + 1 px `accent/light` stroke + `accent/light` text and icon. Do not use the soft accent fill (`accent/soft-16`) as a selected or tile fill.

## Typography

Fonts: **Unbounded** (display, headings, numbers) and **Manrope** (body, labels, buttons). EN copy.

| Style | Size | Use |
|---|---|---|
| Numeric/Hero | 88 | the main reading of a screen, one per screen, up to 5 glyphs (22°, 12:48) |
| Numeric/Large | 72 | main reading, up to 6 glyphs full width (3 240), up to 3 inside a Gauge L |
| Numeric/Medium | 48 | 4–6 glyph values inside a Gauge L (7 420) |
| Display/Large, Default | 34, 28 | section and onboarding titles |
| Heading/H1, H2, H3 | 24, 20, 16 | screen titles, card titles, numbers in cards and tiles |
| Title/Row | 17 | list rows |
| Body/Large, Default, Medium, Small | 20, 16, 16, 14 | text |
| Label/Accent, Md, Sm | 14, 14, 12 | labels, pills, chips |
| Button/Large, Default, Small | 17, 16, 14 | buttons |
| Caption, Overline, Footnote | 12, 11 (caps), 10 | meta, eyebrows, fine print |

### Numbers: glyph count and size are a pair

- Only the top or main reading of a screen is big (Numeric/*). Numbers in cards, tiles and rows stay Heading/H1–H3.
- Pick the size by the number of glyphs (see the table). Inside a Gauge pick `Length=Short` (≤3 glyphs) or `Length=Long` (4–6).
- A value is always shown in full: never truncate, never an ellipsis, never let it touch a ring or an edge.

## Spacing and radius

| space | 2xs 4 | xs 8 | sm 12 | md 16 | lg 24 | xl 32 | 2xl 48 | 3xl 64 |
|---|---|---|---|---|---|---|---|---|

| radius | xs 12 | sm 24 | md 32 | lg 44 | pill 999 |
|---|---|---|---|---|---|

Screen 393×852 (corner 56 in presentations), margins 16, header at y 68, tab bar floats 34 above the bottom.

## Effects

| Effect | Use |
|---|---|
| Glass (GLASS 16) | buttons, cards, tiles, fields |
| Glass Frost (GLASS 42) | sheets, menus, toasts, dialogs |
| Glass + Glow, Rim Light | hero moments only |
| Glow/Accent, Glow/Soft | behind gauges and icons on success screens |
| Shadow/Thumb, Shadow/Float | toggle and slider thumbs, floating bars |

In code the glass is approximated with `backdrop-filter: blur(16px)` and `blur(42px)` (see `--lv-glass`, `--lv-glass-frost`).

## Icons

[Lucide](https://lucide.dev), 24 grid, stroke 1.75, round caps, colour bound to `text/*`. Sizes 16 / 20 / 24. Active tab icon uses `text/inverse` on the white pill.

## Imagery

Photos from [Unsplash](https://unsplash.com). Dark, low-key, one clear subject. On mono and lime screens photos are fully desaturated so the accent stays the only colour. On the other hues use photos that are already low in colour or desaturate them by about 60 % (`filter: saturate(.4)`), so no photo colour competes with the accent. Text on photos sits on a `bg/base` gradient shade, never on a raw photo.

## Motion

| Thing | Motion |
|---|---|
| Thumbs, halos, tabs, sheets | spring (CSS approx. `cubic-bezier(0.34, 1.36, 0.64, 1)`) |
| Toast | spring from y −24, blur 8 → 0 |
| Tooltip | spring from scale 0.96 |
| Spinner | 0.9 s per turn, linear |
| Skeleton | shimmer 1.4 s loop |

## Copy and data

- Time: 24-hour in the UI («19:00», «07:30»), durations as «45 min», «1:32» for a lap or a track time, «12:48» for a timer.
- Numbers: a thin gap for thousands («3 240», «10 000»), a decimal point («6.4»), a space before units («6.4 km», «45 %», «22°» without a space for degrees).
- Dates: «Monday, 22 December»; short «22 Dec». Week ranges «21–27 December».
- Separators in one line: «–» or a comma («19:30 – 30 min»), never «·».
- Never shorten a value to fit; pick another size, variant or wording (T4). The only «…» allowed is a live status that is still in progress («Listening…»).
- Glyph count for the big number (T2, T5): every character counts, digits, «:», «.», «°», «%» and the thousands gap. «3 240» is 5 glyphs, «12:48» is 5, «22°» is 3.
- A unit next to the big number sits on its baseline in Body/Default `text/secondary`; it does not count as a glyph.

## Fonts

Unbounded (400) for display, headings and numbers; Manrope (400, 500, 600) for body, labels and buttons. Both are free on Google Fonts:

```html
<link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@400&family=Manrope:wght@400;500;600&display=swap" rel="stylesheet">
```

Overline is set in capitals: apply `text-transform: uppercase` (`--lv-case-overline` in the CSS).

