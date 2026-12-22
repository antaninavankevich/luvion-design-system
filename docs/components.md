# Components

Every component lives on the page «Luvion — Mobile DS» → «03 Components», grouped in 7 categories. Each group shows all variants on a dark plate with a token-style caption under every variant (`button-primary-l`, `gauge-ring-l-long`).

**This file is the place to edit component rules.** `ai/components.json` is generated from it and from `tokens/figma-components.json` (the measured spec read from Figma) by `scripts/build_ai.py`; edits to the JSON are overwritten. For sizes, padding, gaps, radius, token bindings and children of every variant, read the `variants` of a component in `ai/components.json`. Recurring layouts made of components (header, main reading, photo hero, photo card, fades) are in `docs/patterns.md`.

Rules for all components:
- Text props are neutral (Label, Title, Caption, Value, Price). Change text through the property, not by detaching.
- Never detach an instance on a screen. If a size or variant is missing, add it to the component first.
- Colours only through tokens; emphasis only through `accent/*`.

## 00 Backgrounds

| Component | Properties | Rules |
|---|---|---|
| Background/Plasma | Position Bottom / Top / Header; Phase 1 / 2 / 3 | Full-screen 390×844 on bg/base: four blurred ellipses in accent/deep (80 %), accent/glow (50 %), accent/light (20 %), accent/pair (10 %). Follows the hue. One per screen, behind everything; Phase animates slowly between 1–2–3. In code: `.lv-plasma` in tokens/luvion.css. |

## 01 Actions

| Component | Properties | Rules |
|---|---|---|
| Button | Label, Leading icon; Variant Primary / Secondary / Text / Gradient; Size L 56 / M 48 / S 40; State Default / Pressed / Disabled | White Primary pill on Glass for the main action, Gradient for hero moments, Secondary glass 6 %, Text. Press = accent/light. No borders, no drop glow. |
| Icon Button | Style Glass / Solid / Ghost; Size XL 64 / L 56 / M 48 / S 40; State Default / Pressed | Round. Glass = white 6 % + Glass. Solid = white with a dark glyph, the main control (send, record, play, pause). Icons 24 / 24 / 20 / 16. |
| FAB | Type Round / Extended | The one main action of a screen, above the tab bar. |
| Toolbar | | Floating frost pill 64, padding 12: icon buttons 48 without fill (Ghost), main action on the right as a white 48 circle. Sits 34 above the bottom like the Tab Bar. |
| Context Menu | | Frost card radius 24, rows 48, destructive in status/error, opens from the touch point on a spring. |
| Swipe Actions | | Row slides on a spring and reveals round actions. |

## 02 Inputs

| Component | Properties | Rules |
|---|---|---|
| Text Field | State Default / Focused / Filled / Error / Disabled | Pill 56, glass, icon 20 left, no label. Focus = white 10 % + 1 px accent stroke. |
| Search Field | State Default / Active | Pill field 56 with a search icon; stretches to the container. |
| Code Input | State Default / Error | Row of Code Cells, gap 12. Error shows the message in status/error under the row. |
| Code Cell | Digit; State Empty / Focused / Filled / Error | Glass cell 48×56 radius 20, digit Heading/H2. Focused = 1 px accent/light stroke. |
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
| Status Bar | | 54 tall at the top of every screen, time in Title/Row. Never themed. Use the component, do not draw it. |
| Home Indicator | | 134×5 pill in text/primary, 8 above the bottom edge of every screen. Use the component, not a rectangle. |
| Nav Bar | Type Large / Compact | Large title on top-level screens, compact inside. |
| Tab Bar | Active Item 1 / Item 2 / Item 3 / Item 4 | Floating glass pill 34 above the bottom. Active item = white pill with label, icon in text/inverse. Swap icons and labels per product. |
| Tabs | Active 1 / 2 / 3 | Top tabs with a short accent bar. |
| Section Header | Style Overline / Title | Optional text action on the right. |
| Divider | Inset No / Yes | 1 px hairline, stretches to its container, inset 20 in lists. |
| Carousel | | Cards with page dots, next card peeks 16 px. |

## 05 Feedback

| Component | Properties | Rules |
|---|---|---|
| Progress Ring | Value 35 / 75 | 72 ring on a glass/10 track, accent/light arc with Glow/Accent, value in Label/Accent inside. |
| Gauge | Type Ring / Half; Size M 140 / L 280; Length Short / Long | Round-cap arcs 7 (M) / 12 (L) on a glass/10 track. Short ≤3 glyphs: L Numeric/Large 72, M H1. Long 4–6 glyphs: L Numeric/Medium 48, M H2. Value always in full, safe inset 44 / 28 / 18. |
| Badge | Type Status / Counter; Tone Accent / Neutral / Success / Warning / Error | Glass/10 pill 32, padding 20, Label/Sm. The tone colours the 1 px stroke and the text (accent/light, status/*); this stroke is the one allowed outline. Counters are solid. |
| Progress Bar | Value 25 / 60 / 100 | Glass/10 track 8, accent fill radius 4. The variants are presets: set the fill width to the real value, never round the data to a variant. |
| Spinner | Size S / M / L | Accent arc on a glass ring, 0.9 s linear. |
| Skeleton | | Glass/04 card radius 40, padding 24, lines 12 tall radius 6 in a white 4 → 10 → 4 % shimmer, 1.4 s linear. Shape it like the content it replaces. |
| Pull to Refresh | State Pulling / Ready / Refreshing | Frost circle 48 over the list. Pulling = arrow 16, Ready = full ring, Refreshing = Spinner. |
| Page Dots | Active 1 / 2 / 3 / 4 | Dots 6, gap 12; active text/primary, others glass/20. Under a Carousel or onboarding. |
| Tooltip | Pointer Top / Bottom | White pill (text/primary) with text/inverse Label, 13 px pointer, Shadow/Float. Points at its target; one at a time. |
| Toast | Type Success / Info / Error | Glass/10 pill with an icon 20 and Body/Medium; centred above the content, leaves by itself after 2 s. |
| Snackbar | Message, Action; Type Timer / Loading / Plain | Frost bar 358×72 radius 36 above the tab bar, Action in accent/light Label/Md (undo, retry). |
| Banner | Tone Info / Success / Warning / Error | Glass card radius 44, padding 20: icon in a 48 glass circle, title and text, close 32. Tone colours only the icon. Stays until closed. |
| Notification | | Frost card radius 44, padding 20: app icon 48 in the accent gradient, title, text and time. Slides from the top on a spring. |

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
| Card | Type Plasma / Glass / Stat | Plasma = hero of a screen (bg/base with the plasma ellipses inside, radius 40, padding 32), Glass = secondary (glass/06, radius 32). Free content goes in a Glass card; recurring layouts are in docs/patterns.md. |
| Stat Tile | Value, Label; Icon Off / On | Value Heading/H3, label Caption. Radius 24, padding 16. In a row with gap 12, equal widths. |
| Product Card | Title, Caption, Price; Favorite No / Yes | Image 172×216 radius 28 with a glass heart. Two per row, gap 12. |
| Cart Item | Title, Caption, Price | Glass row radius 28, image 72, quantity pill. |
| Bar Chart | | 7 columns (a week; for other counts duplicate or hide columns, the columns share the width). Bar 24 radius 12, others glass/10, current in accent/base; label under each bar in Caption text/tertiary, current label text/primary. Set each Bar height 8–120. |
| Avatar | Size xs 32 / sm 40 / md 48 / lg 64 | Soft white gradient with a user placeholder, photo fills the circle. |
| Accordion | State Collapsed / Expanded | Glass card radius 24, title row 64, chevron turns on a spring. |
| Search Results | | Search field, recent queries as chips, results as rows; the match highlighted in accent/light. |
| Empty State | | Centred: 88 glass halo with a 36 icon and Glow/Soft, Heading/H2 title, Body/Small text, Secondary Button M. Gap 20. For empty lists, search with no results, first run. |
| Calendar Week | | Strip of 7 Calendar Days, scrolls sideways. |
| Calendar Day | Day, Date; State Default / Today / Past; Mark None / Done / Missed / Upcoming | Glass pill 64×104: day name on top, date in a 36 circle. Today = 1 px accent stroke; Mark adds a dot (Done accent, Missed status/error, Upcoming text/tertiary). |
| Calendar Month | | Month grid of Calendar Dates on a Plasma background, radius 48. |
| Calendar Date | Date; State Default / Streak / Today / Disabled | Circle 44, Body/Default. Today = accent/light fill with accent/on text; Streak = glass/10 with accent/light text. |
