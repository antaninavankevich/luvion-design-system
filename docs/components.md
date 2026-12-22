# Components

Every component lives on the page «Luvion — Mobile DS» → «03 Components», grouped in 7 categories. Each group shows all variants on a dark plate with a token-style caption under every variant (`button-primary-l`, `gauge-ring-l-long`).

Rules for all components:
- Text props are neutral (Label, Title, Caption, Value, Price). Change text through the property, not by detaching.
- Never detach an instance on a screen. If a size or variant is missing, add it to the component first.
- Colours only through tokens; emphasis only through `accent/*`.

## 01 Actions

| Component | Properties | Rules |
|---|---|---|
| Button | Label, Leading icon; Variant Primary / Secondary / Text / Gradient; Size L 56 / M 48 / S 40; State Default / Pressed / Disabled | White Primary pill on Glass for the main action, Gradient for hero moments, Secondary glass 6 %, Text. Press = accent/light. No borders, no drop glow. |
| Icon Button | Style Glass / Solid / Ghost; Size XL 64 / L 56 / M 48 / S 40; State Default / Pressed | Round. Glass = white 6 % + Glass. Solid = white with a dark glyph, the main control (send, record, play, pause). Icons 24 / 24 / 20 / 16. |
| FAB | Type Round / Extended | The one main action of a screen, above the tab bar. |
| Toolbar | | Floating frost pill with icon buttons 48, main action on the right in white. |
| Context Menu | | Frost card radius 24, rows 48, destructive in status/error, opens from the touch point on a spring. |
| Swipe Actions | | Row slides on a spring and reveals round actions. |

## 02 Inputs

| Component | Properties | Rules |
|---|---|---|
| Text Field | State Default / Focused / Filled / Error / Disabled | Pill 56, glass, icon 20 left, no label. Focus = white 10 % + 1 px accent stroke. |
| Search | | Pill field with a search icon; stretches to the container. |
| Code Input | State Default / Error | Cells 48×56 radius 16. |
| Token Field | | Glass field radius 24 with removable chips. |
| Chat Input | State Typing / Default / Recording | Glass pill 56, action button inside on the right. |
| Message | Type In / Out / Typing | Radius 32 with a 4 px tail; outgoing in the accent message gradient. |

## 03 Selection

| Component | Properties | Rules |
|---|---|---|
| Chip | State Default / Selected / Pressed / Disabled; Icon | Filters, sizes, categories. Selected = glass/10 + 1 px accent/light stroke + accent/light text. |
| Segmented Control | Items 2 / 3; Active; Disabled | Track 56, thumb 44, segments share the width, stretches to any width. |
| Toggle | On No / Yes; Disabled No / Yes | On = accent gradient. |
| Checkbox | Checked No / Yes; Disabled No / Yes | Square 24 radius 8, checked = accent/base with an accent/on check. |
| Radio | Selected No / Yes; Disabled No / Yes | Round 24, selected = accent ring with a dot. |
| Slider | Value 30 / 70 | Glass track, gradient fill, knob with a soft halo. |
| Stepper | State Default / Min / Max | Glass pill 48. At a limit the button fades to text/tertiary. |
| Swatch | Selected No / Yes | Dot 28 in a 40 ring; selected ring 1.5 px accent/light. Override Color per product. |
| Dropdown | State Closed / Open | Glass trigger 56, frost menu. |
| Picker | Type Date / Time / List | Wheel. Selected row on a glass/10 band with a 1 px accent/light stroke and accent/light text; snaps on a spring. |
| Rating | Value 0 / 3 / 5 | Stars 24, filled in accent/light. |

## 04 Navigation

| Component | Properties | Rules |
|---|---|---|
| Status Bar + home indicator | | On every screen, never themed. |
| Nav Bar | Type Large / Compact | Large title on top-level screens, compact inside. |
| Tab Bar | Active Item 1 / Item 2 / Item 3 / Item 4 | Floating glass pill 34 above the bottom. Active item = white pill with label, icon in text/inverse. Swap icons and labels per product. |
| Tabs | Active 1 / 2 / 3 | Top tabs with a short accent bar. |
| Section Header | Style Overline / Title | Optional text action on the right. |
| Divider | Inset No / Yes | 1 px hairline, stretches to its container, inset 20 in lists. |
| Carousel | | Cards with page dots, next card peeks 16 px. |

## 05 Feedback

| Component | Properties | Rules |
|---|---|---|
| Gauge | Type Ring / Half; Size M 140 / L 280; Length Short / Long | Round-cap arcs 7 (M) / 12 (L) on a glass/10 track. Short ≤3 glyphs: L Numeric/Large 72, M H1. Long 4–6 glyphs: L Numeric/Medium 48, M H2. Value always in full, safe inset 44 / 28 / 18. |
| Badge | Type Status / Counter; Tone Accent / Neutral / Success / Warning / Error | Tinted glass pill 32; counters are solid. |
| Progress Bar | Value 25 / 60 / 100 | Glass track, accent fill. |
| Spinner | Size S / M / L | Accent arc on a glass ring, 0.9 s linear. |
| Skeleton, Pull to Refresh, Page Dots | | Loading and position. |
| Tooltip, Toast, Snackbar, Banner, Notification | | Frost glass messages; enter on springs. |

## 06 Overlays

| Component | Rules |
|---|---|
| Bottom Sheet | Frost glass, radius 44 on top, scrim/60 + blur 20 behind. |
| Action Sheet | Frost card radius 32, rows 56, Cancel on its own pill. |
| Share Sheet | Contacts row, app tiles, actions as list rows. |
| Dialog | Centered frost card, halo behind the icon, main action on the right. |

## 07 Content

| Component | Properties | Rules |
|---|---|---|
| List Row | Type Navigation / Toggle / Value | 64 tall, icon in a glass tile. Group rows in a glass card radius 32. |
| Card | Type Plasma / Glass / Stat | Plasma = hero of a screen, Glass = secondary. Radius 32. |
| Stat Tile | Value, Label; Icon Off / On | Value Heading/H3, label Caption. Radius 24, padding 16. In a row with gap 12, equal widths. |
| Product Card | Title, Caption, Price; Favorite No / Yes | Image 172×216 radius 28 with a glass heart. Two per row, gap 12. |
| Cart Item | Title, Caption, Price | Glass row radius 28, image 72, quantity pill. |
| Bar Chart | | 7 columns, bar 24 radius 12, current in accent/base; set each Bar height 8–120. |
| Avatar | Size xs 32 / sm 40 / md 48 / lg 64 | Soft white gradient with a user placeholder, photo fills the circle. |
| Accordion | State Collapsed / Expanded | Glass card radius 24, title row 64, chevron turns on a spring. |
| Search Results | | Search field, recent queries as chips, results as rows; the match highlighted in accent/light. |
| Calendar Week | | Week strip of day pills, today with a 1 px accent stroke; month grid with an accent/light active date. |
