# Components

The drawn components in 7 categories plus the plasma background, each with a measured spec per variant in `ai/components.json`, and any component added in code by rule K3.

**This file is the place to edit component rules.** `ai/components.json` is generated from it and from the measured specs in `tokens/figma-components.json` by `scripts/build_ai.py`; edits to the JSON are overwritten.

**Adding a component (rule K3):** add a row to the right table here, optionally write its spec in `specs/<Component>.json` (same shape as a manifest entry: `properties` and `variants`), run `python scripts/build_ai.py`. The build keeps it with `"source": "code"` and lists it in its output. For sizes, padding, gaps, radius, token bindings and children of every variant, read the `variants` of a component in `ai/components.json`. Recurring layouts made of components (header, main reading, photo hero, photo card, fades) are in `docs/patterns.md`.

Rules for all components:
- Text props are neutral (Label, Title, Caption, Value, Price). Change text through the property, not by detaching.
- Never detach an instance on a screen. If a size or variant is missing, add it to the component first.
- Colours only through tokens; emphasis only through `accent/*`.
- Width: most components are 361 wide and sit at x 16 (the card margin). A width of `fill` or 361 means «stretch to the content width»; full-bleed parts (Status Bar, Home Indicator, Nav Bar, Bottom Sheet, Share Sheet, Calendar Month, Background/Plasma) are 393.
- Glass edge: in Figma the Glass and Glass Frost effect styles draw the 1 px edge, so a glass component has no separate stroke in its spec. In code every glass surface gets the edge from `.lv-glass` / `.lv-glass-frost` in `tokens/luvion.css` (fill, backdrop blur and `stroke/hairline` inset). Never add a second outline.

## 00 Backgrounds

| Component | Properties | Rules |
|---|---|---|
| Background/Plasma | Position Bottom / Top / Header; Phase 1 / 2 / 3 | Full-screen 393×852 on bg/base: four blurred ellipses in accent/deep (80 %), accent/glow (50 %), accent/light (20 %), accent/pair (10 %). Follows the hue. Use it on hero and result moments (onboarding, a finished workout, an empty state), at most one per screen, behind everything; not on dense data screens, where glass cards over it lose contrast. Phase animates slowly between 1–2–3. In code: `.lv-plasma` with four `<i>` children, see tokens/luvion.css. |

## 01 Actions

| Component | Properties | Rules |
|---|---|---|
| Button | Label, Leading icon; Variant Primary / Secondary / Text / Gradient; Size L 56 / M 48 / S 40; State Default / Pressed / Disabled | White Primary pill on Glass for the main action, Gradient for hero moments, Secondary glass 6 %, Text. Press = accent/light. No borders, no drop glow. |
| Icon Button | Style Glass / Solid / Ghost; Size XL 64 / L 56 / M 48 / S 40; State Default / Pressed | Round. Glass = white 6 % + Glass. Solid = white with a dark glyph, the main control (send, record, play, pause). Icons 24 / 24 / 20 / 16. |
| FAB | Type Round / Extended | The one main action of a screen, above the tab bar. |
| Player Controls | State Playing / Paused | Bottom controls of an in-progress screen (workout, timer, playback); replaces the Tab Bar there. Previous and Next are Icon Button Glass L, the main action is Solid XL (pause while playing, play while paused), gap 28, centred, bottom edge 34 above the screen bottom. |
| Toolbar | | Floating frost pill 64, padding 12: icon buttons 48 without fill (Ghost), main action on the right as a white 48 circle. Sits 34 above the bottom like the Tab Bar. |
| Context Menu | | Frost card radius 32, rows 48, destructive in status/error, opens from the touch point on a spring. |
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
| Status Bar | | 393×54 at the top of every screen, time in Title/Row. The time is always «9:41», the one fixed exception to 24-hour copy. Never themed. Use the component, do not draw it. |
| Home Indicator | | 393×34 at y 818, with a 134×5 pill in text/primary centred 8 above the bottom edge (pill at y 839). Use the component, not a rectangle. |
| Nav Bar | Type Large / Compact | Large title on top-level screens, compact inside. |
| Tab Bar | Active Item 1 / Item 2 / Item 3 / Item 4 | Floating glass pill 34 above the bottom. Active item = white pill that hugs its icon and label, icon in text/inverse. Inactive items are icon only, in text/tertiary. Swap icons and labels per product. |
| Tabs | Active 1 / 2 / 3 | Top tabs with a short accent bar. |
| Section Header | Style Overline / Title | 361 wide at x 16 with 8 px side padding, so its text starts at x 24 like every text block. Overline style is text/tertiary (a section label); the eyebrow of a main reading is text/secondary. The text action on the right is optional (Action on / off); turn it off unless it opens something, so it does not add accent moments. |
| Divider | Inset No / Yes | 1 px hairline, stretches to its container, inset 20 in lists. |
| Carousel | | Cards with page dots, next card peeks 16 px. |

## 05 Feedback

| Component | Properties | Rules |
|---|---|---|
| Progress Ring | Value 35 / 75 | 72 ring on a glass/10 track, accent/light arc with Glow/Accent, value in Label/Accent inside. The arc starts at 12 o'clock, runs clockwise, has round caps and its length is the real value; the variants are presets. |
| Gauge | Type Ring / Half; Size M 140 / L 280; Length Short / Long | Round-cap arcs 7 (M) / 12 (L) on a glass/10 track. Short ≤3 glyphs: L Numeric/Large 72, M H1. Long 4–6 glyphs: L Numeric/Medium 48, M H2. Value always in full, safe inset 44 / 28 / 18. Ring: the arc starts at 12 o'clock and runs clockwise. Half: it starts at the left end and runs to the right. Round caps; the arc length is the real value, never rounded to a variant. |
| Badge | Type Status / Counter; Tone Accent / Neutral / Success / Warning / Error | Glass/10 pill 32, padding 20, Label/Sm. The tone sets fill, 1 px stroke and text: Accent glass/10, accent/light stroke and text; Neutral glass/10, glass/20 stroke, glass/80 text; Success / Warning / Error status/*-soft-16 fill, status/*-soft-32 stroke, status/* text. Neutral and status tones add a white sheen on top (linear white 14 % at 0 → 0 % at 60 %, fill and stroke). This stroke is the one allowed outline. Counters are solid. |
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
| List Row | Type Navigation / Toggle / Value | 361×64, leading icon in a 40 glass tile radius 16, icon in accent/light (the one place an icon takes the accent, rule K4). Title Body/Default, subtitle Caption text/tertiary. Group rows in a Glass card radius 32. |
| Card | Type Plasma / Glass / Stat | Plasma = hero of a screen (bg/base with the plasma ellipses inside, radius 32, padding 32), Glass = secondary (glass/06, radius 32, padding 20), Stat = a half-width figure card (glass/04, radius 32, padding 24, value in Display/Default: the one place a card uses a display style, rule T3). The icon tile in a Glass card is a 44 circle. Free content goes in a Glass card; recurring layouts are in docs/patterns.md. |
| Info Pill | Label; Icon On / Off | Glass/10 pill 32 high with the Glass effect, padding 8 14 8 12, gap 6, icon 16 text/secondary + Caption text/primary. A row of them sits under a title in the Photo hero (gap 8): duration, amount, level. Code component (source: code). |
| Stat Tile | Value, Label; Icon Off / On | Value Heading/H3, label Caption. Radius 24, padding 16. In a row with gap 12, equal widths. Glyph budget for the value: 7 at 112 wide (three in a row), 12 at 174 (two in a row); a unit that does not fit moves into the label («112» / «kcal»). |
| Product Card | Title, Caption, Price; Favorite No / Yes | Image 172×216 radius 28 with a glass heart. Two per row, gap 12. |
| Cart Item | Title, Caption, Price | Glass row radius 28, image 72, quantity pill. |
| Bar Chart | | 7 columns (a week; for other counts duplicate or hide columns, the columns share the width). Bar 24 radius 12, others glass/10, current in accent/base; label under each bar in Caption text/tertiary, current label text/primary. Set each Bar height 8–120, proportional to the data. «Current» is the one bar to point at: today on a week, the active or peak step on a plan, the best piece on a result. No axis and no value labels: the number the bars explain is the main reading or a Stat Tile. |
| Avatar | Size xs 32 / sm 40 / md 48 / lg 64 | Soft white gradient with a user placeholder, photo fills the circle. |
| Accordion | State Collapsed / Expanded | Glass card radius 24, title row 64, chevron turns on a spring. |
| Search Results | | Search field, recent queries as chips, results as rows; the match highlighted in accent/light. |
| Empty State | | Centred: 88 glass halo with a 36 icon and Glow/Soft, Heading/H2 title, Body/Small text, Secondary Button M. Gap 20. For empty lists, search with no results, first run. |
| Calendar Week | | Strip of 7 Calendar Days, scrolls sideways. |
| Calendar Day | Day, Date; State Default / Today / Past; Mark None / Done / Missed / Upcoming | Glass pill 64×104: day name on top, date in a 36 circle. Today = 1 px accent stroke; Mark adds a dot under the date: Done accent/light, Missed status/error, Upcoming glass/10. Day in Body/Default. |
| Calendar Month | | Month grid of Calendar Dates on a Plasma background, radius 48. |
| Calendar Date | Date; State Default / Streak / Today / Disabled | Circle 44, Body/Default. Default = glass/06; Streak = accent/light fill with accent/on text (a day in a run); Today = glass/04 with a 1 px accent/light stroke; Disabled = glass/04 with text/tertiary. |
