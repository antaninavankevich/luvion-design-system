# Patterns

Recurring layouts made of Luvion components and tokens, measured on the 12 reference screens (`ai/reference-screens.json`, `assets/screens/`). They are not components: build them from the parts listed, with these measurements. In code, tag the root of each with `data-pattern="<name>"`. If a pattern repeats inside one app, turn it into a component (rule K3).

Coordinates are on a 393×852 screen.

## Screen frame

| Part | Spec |
|---|---|
| Screen | 393×852, `bg/base`, corner radius 56 when shown as a device |
| Status Bar | component, x 0 y 0, 393×54 |
| Home Indicator | component, 393×34 at y 818 (pill at y 839) |
| Margins | cards and tiles x 16 (width 361), text x 24 |
| Bottom controls | one per screen, bottom edge at y 818 (34 above the screen bottom): Tab Bar on top-level screens, Primary Button L on detail screens, Player Controls on in-progress screens, Toolbar in editors |

## Top-level header (overview and result screens)

Caption (date or context, `text/secondary`) over Heading/H1, gap 4, at x 24 y 68. On the right an Icon Button Glass M (48) at x 321 y 72. Example: «Monday, 22 December» / «Today».

## Detail header (detail and in-progress screens)

Two Icon Buttons Glass M at y 60: back (chevron-left) at x 16, an action (more, favourite, share) at x 329. No title in the bar: the title sits lower, in the Photo hero or as the first block of content. An in-progress screen keeps only the close or back button on the left.

## Main reading

The one big number of the screen (rule T2), never inside a card:
- optional Overline eyebrow (`text/secondary`), gap 12;
- the value in Numeric/Hero 88 (≤ 5 glyphs) or Numeric/Large 72 (6 glyphs), `text/primary`;
- a unit on the same baseline in Body/Default `text/secondary`, 8 after the value;
- one line under it in Body/Small `text/secondary`, gap 8.

Starts 16 below the header (one group with it, rule L3). Left-aligned at x 24 on overview and result screens; centred inside a Gauge L (280) on progress screens, where the Gauge sets the size (rule T5).

## Accent glow behind a gauge

An ellipse 220×220 centred behind the Gauge, fill `accent/base`, layer blur 70, opacity 20 %. In CSS: `.lv-glow` in `tokens/luvion.css`.

## Photo hero (top of a detail screen)

| Part | Spec |
|---|---|
| Photo | full width, 393×440 (product: 520), from y 0, Unsplash, desaturated on mono and lime |
| Shade | the same size over the photo, linear top → bottom in `bg/base`: 50 % at 0, 0 % at 25 %, 20 % at 70 %, 100 % at 100 % |
| Header | Detail header on top of the photo |
| Title block | x 24, bottom at about y 430: Overline (category) or a Badge, gap 12, Heading/H1 or Display/Default title, gap 12, a row of glass/10 info pills with the Glass effect (height 32, radius 999, padding 8 14 8 12, gap 6, icon 16 `text/secondary` + Caption `text/primary`), 8 apart. In code: `.lv-info-pill` if present, else build it from these values and add it as a component (K3) |

In CSS: `.lv-shade-hero`.

## Photo card

A card with a photo behind its text, used for «Up next», a featured item or a scene.

| Part | Spec |
|---|---|
| Frame | x 16, 361×124, radius 32, clips its content |
| Photo | fills the card |
| Shade | left → right in `bg/base`: 85 % at 0, 20 % at 60 %, 0 % at 100 % |
| Text | x 20, centred vertically: Caption (time, length) over Heading/H3 (title), gap 4 |
| Action | optional Icon Button Solid L (56), right inset 20, centred vertically |

In CSS: `.lv-shade-card`.

## Bottom fade

Under a floating Tab Bar or Toolbar so content can scroll beneath without touching it: a rectangle full width from about 150 above the screen bottom (y 702) to the bottom, linear top → bottom in `bg/base`: 0 % at 0, 92 % at 55 %, 100 % at 100 %. Content may pass under the fade but must end before the Tab Bar (rule L4). In CSS: `.lv-fade-bottom`.

## In-progress screen

Close button (Icon Button Glass M) at x 16 y 60; optionally a Caption context line centred at y 62 (workout name, step). Main reading centred: in a Gauge L with `.lv-glow` behind it, or as a centred Numeric/Hero with an Overline eyebrow. Below it the current step in a Glass card (title, a Badge with the target on the right, a Progress Bar), then a Stat row. Player Controls at the bottom. No plasma: the screen must stay readable while moving. A full-screen photo behind it is dimmed whole with `.lv-scrim-photo` (scrim/photo, 72 %).

## Result screen

Top-level header (Caption context over H1 «Done», «Workout done»), the main reading, a Badge for a record if there is one, then a Stat row and one chart or list. It ends like the screen it returns to: the Tab Bar if the flow started from a tab, a Primary Button L «Done» if it was a modal flow (checkout, onboarding). Plasma Position=Top behind the header is allowed here.

## Plasma: which position

| Screen | Position |
|---|---|
| hero, onboarding, empty state with a Primary Button at the bottom | Bottom |
| result or celebration with a Tab Bar | Top (Bottom would sit under the Tab Bar) |
| a screen with a header photo-like glow only | Header (a 393 band at the top that fades out) |
| dense data, lists, in-progress screens | none |

## Stat row

Two or three Stat Tiles in a row at x 16, gap 12, equal widths, 24 below the block above. In code: `<div class="lv-stat-row">`.

## List in a card

List Rows grouped in a Glass card (radius 32, padding 4 0, no gap between rows; rows keep their own 20 side padding).

## Vertical rhythm

Groups 24–28 apart, items inside a group 12, card padding 20, tile padding 16. When four zones do not fit in 852, drop a zone or move it below the fold; do not squeeze groups under 24.

## Presentation

When screens are shown together (a case, a README, a review), place them in one row on `bg/elevated` with a 40 gap, each as a device with corner radius 56, titled above in Heading/H2 with a Caption line of credits (Photos: Unsplash. Icons: Lucide).
