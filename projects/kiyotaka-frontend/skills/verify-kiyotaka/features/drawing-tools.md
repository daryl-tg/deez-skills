# Drawing tools

The left toolbar holds the drawing tools: trend line, Fibonacci, patterns,
positions, brush, shapes, arrows, text, emoji and the ruler. A user picks a tool,
clicks the chart to place it, and gets a floating toolbar for colour, width,
lock, settings and delete. A tool search (the `;` key or the magnifier at the
top of the toolbar) finds a tool by name.
Source re-read 2026-12-28 on `origin/main` `51adabb614` (81 commits past
`9ba696da18`), not driven (Aside reported a newer CLI again): a mouse wheel
click deletes a drawing (`dt-wheel-click-delete`). `1m` has no quick
interval button now, so a step below that presses
`tb-interval-pinned-1m-btn` goes through the interval dial.
Source re-read 2026-12-27 on `origin/main` `9ba696da18` (231 commits past
`66d0505d53`), not driven (Aside reported a newer CLI again): an undone
delete stays undone (`dt-undo-slow-delete`); a sloped-line alert keeps its
limits on both screens (`dt-alert-sloped-locks`).
Source re-read 2026-12-26 on `origin/main` `66d0505d53` (124 commits past
`27d9246f9e`), not driven (Aside reported a newer CLI again): a line's price
label sits beside the live price (`dt-price-label-beside`); the drawing rail
stays in full chart mode while its flyout is open (`dt-rail-full-chart`).
Source re-read 2026-12-25 on `origin/main` `27d9246f9e` (67 commits past
`f8c62fa04d`), not driven (Aside reported a newer CLI again): the bar
follows the newest selected drawing (`dt-bar-follows`); the engine pin is
`1329.226`.
Source re-read 2026-12-24 on `origin/main` `f8c62fa04d` (82 commits past
`be62323078`), not driven (Aside reported a newer CLI again): Lock is
back on the drawing bar and the line colour is three recent swatches and a
`+` again (`c2e2c7c31c`, `1ae1718c63`, `dt-toolbar`); the engine pin is
`1329.219`.
Driven 2026-12-23 on `be62323078` (engine `1329.215`), lane `18150`, a
no-session lane driven with agent-browser (Aside would not connect),
backend unreachable: the rail's new order, the Drawing options menu, a
trend line, Hide and its undo, a measure and `Escape`, a fib's `Fill`,
and an Elliott wave's `Degree`.
Source re-read 2026-12-22 on
`38b24349f1`, not driven (Aside again reported a newer CLI): `Escape`
clears a finished measure (`5eedd0c164`, engine `1329.213`,
`dt-measure-escape`). Source re-read 2026-12-21 on
`bf2f6b1f7b`, not driven (Aside again reported a newer CLI): engine
`1329.212` (`8d80efd68d`) adds a `Degree` on Elliott waves
(`dt-elliott-degree`) and a `Fill` switch on Fib Retracement and
Trend-Based Fib Extension (`dt-fib-fill`); the more menu ends with
`tqb-menu-hide` and a hidden drawing shows no toolbar (`597d8a15a9`);
typing a level equal to another row's keeps `Color each level` off
(`ee4f3fcbfe`). Source re-read 2026-12-19 on
`1933c0df9f`, not driven (Aside reported a newer CLI; load 32.9 on 10
cores): since engine `1329.209` (`5991f32f05`) a new measure from the rail
replaces the last one, so measures no longer stack and darken the chart
(pin `tests/utility/chart/engine-measure-one-at-a-time.pin.spec.ts`;
recipe: place three measures, expect one Ruler); since `1329.210`
(`1933c0df9f`) a drawing point past the newest tick or range bar gets no
made-up time tag on the axis (a pixel check, behind `tick-charts` or
`range-charts`). Driven 2026-12-18 on
`e807755591` (`origin/main`, 72 commits past `a3d2fa60f4`), lane `18140`,
a no-session lane through Aside's REPL: `toolbar-item-trendline:tool-icon-btn`
then clicks at `400 400` and `800 300` placed a trend line with
`+ Add Text`, the tag `78 x +1,449.33 (+3.04%)` and the floating bar's
sixteen `tqb-` controls (`tqb-swatch-color-<0|1|2|custom>-btn`, the text
colour swatches, `tqb-cycle-lineStyle-btn`, `tqb-lock-btn`,
`tqb-templates-btn`, `tqb-settings-btn`, `tqb-more-btn`,
`tqb-remove-btn`). Source, not driven: on a back-adjusted CME chart a
drawing follows a contract roll (`422e50233e`). Source read, not driven,
2026-12-09 on `e86b5bebe9` (engine pin `1329.167`): a drawing older than
the loaded candles placed by known candle times (see `dt-known-bars`),
the Cypher pattern's own ratios (see `dt-cypher-ratios`) and the Board's
call tools beside the drawing tools (see the settings guide's
`ss-social`). Source read, not driven,
2026-12-08 on `5affe8a380` (engine pin `1329.160`): the favourite tools
bar's hide toast with `Undo` and its return on a new star (see
`dt-favorites-hide`), a paste that selects its copies (see
`dt-paste-select`), mouse selection in a drawing's text editor (engine
`1329.159`) and the drawing save chain kept across a reload (see
`dt-save-chain`). Source read, not driven,
2026-12-07 on `a9e024b20f` (engine pin `1329.155`): the Elliott waves'
`Line` switch (see `dt-elliott-line`), the settings window's layer under
its own menus (see `dt-settings`) and a position's `Price labels` switch
(see `dt-position-bar`). Driven 2026-12-06 on `f3e42e8cc2`
(`origin/main`, 475 commits past `5e29a3a700`), lane `18124`, a no-session
lane, through Aside's REPL: the gear now opens a tabbed settings window
beside the drawing (`dt-settings`), a Fib's Levels tab takes `Add level`
(`dt-add-level`), `Advanced…` opens the Objects detail page
(`dt-settings-advanced`), a Long Position reverses to a Short
(`dt-position-reverse`), and Clone reads `Duplicate` in both menus
(`dt-context`). Engine pin `1329.150`. Before that, driven 2026-12-04 on `395a5ed78f`
(`origin/main`, 41 commits past `9bee4fa4a1`), lane `18120`, a no-session
lane: a Fibonacci Retracement's `Show trend line` switch hides and shows
its diagonal (see `dt-fib-trend-line`, engine `1329.143`). Before that,
driven 2026-12-02 on `2c7f921bfc`
(`origin/main`, 101 commits past `336a641123`), lane `18121`, a no-session
lane: a Trend Angle's stats box switches off with its last stat chip and
back on with any chip (see `dt-trend-angle-stats`, engine `1329.136`).
Source, not driven: since `1329.136` drawings keep their real bars through a
history trim (`useDataRetention.ts`), and the favourite tools bar shows the
selected tool in every theme (`e84843bb4f`). Source pass 2026-12-01 on
`336a641123` (`origin/main`, 32 commits past `51a3af0e08`), nothing
driven here: engine `1329.128` (`f11bf8d93d`) keeps an extended
Rectangle's text on screen after a switch from a coarse to a fine
timeframe (QA Q-0539), and engine `1329.130` (`cac547e818`) stores a
drawing placed ahead of the last candle on a market that closes (US100,
stocks, forex, futures) on the candle it was placed on, not minutes off,
and stops squeezing an Ichimoku cloud drawn ahead. Both are canvas-only,
with no testid; the perf-sentinel scenarios that pin them are
`fb126-future-slot-keeps-candle` and the Q-0539 one. Last DRIVEN 2026-11-30 on
`51a3af0e08` (`origin/main`, 40 commits past `ae816e402e`), lane `18112`,
a no-session lane: a Long Position on FX OTC EUR/USD offers a `Pips`
label chip, absent on COINBASE BTC-USD (see `dt-position-step`). Not
reached: `Remove N Tools` leaving a locked drawing (on this lane the
store's drawing list stayed empty with four lines on the engine, so the
item read `Remove 0 Tools`; see `dt-remove-all-locked`). Source, not
driven: Fib Circles follow the time and price scales (engine `1329.121`,
`fca9af78ee`), a drawing past the last candle keeps its shape when
dragged (engine `1329.126`, `51a3af0e08`), and `Extend left / right` on
Rectangle, Parallel Line, Fib Retracement, Trend-Based Fib Extension and
Fib Channel (`extendSides`, engine `1329.119`, `7917d5a3a6`). Before that,
last DRIVEN 2026-11-29 on
`ae816e402e` (`origin/main`, 25 commits past `511ce25e50`), lane `18111`,
a no-session lane: two Fibonacci Retracements, the second keeping the
first's levels look after a log-scale edit, through a settings card whose
sections changed (the log-scale switch now sits in the `MORE` fold); and
engine `1329.117` dropping a wheel rolled under a held middle button (see
the magnet note's engine lines). Source, not driven: a press on another
chart clears a finished Ruler (`d54dcb00ac`, walled by `multi-chart`).
Before that, last DRIVEN 2026-11-27 on
`a79bf68710` (`origin/main`, 78 commits past `1d1a3e1410`), lane `18109`, a
no-session lane: in light mode a Long Position's settings card read the
`Position` heading (`.psh-title`) at `rgb(61, 63, 66)` on a white ground
(`a979cf688a`), but the frame taken after showed the `LONG POSITION` card
with a blank body, so the ink is a DOM read, not a pixel proof. A
Fibonacci Retracement drawn with two clicks did not list in Objects (see the
panels guide's `rp-objects`). Source, not driven: a drawing's bar opens on
the first press on another chart (`238c1cef96`; needs two charts, walled
by `multi-chart`), the Show on list covering custom sizes with a locked
chip between two shown sizes (`acff1e2e3d`, `tool-show-on-chip-<label>`),
and a typed `-0,382` reading as `-0.382` in a number field
(`1f928202f8`). Before that, last DRIVEN 2026-11-26 on
`1d1a3e1410` (`origin/main`, 76 commits past `ec531568de`), lane `18108`,
a guest JWT: a Shift+click Ruler started at the clicked price (engine
`1329.103`, see `dt-ruler-shift`), and a Long Position under Lock all left
no labels after a click inside it (`1329.101`, see `dt-position-lock`).
Not driven: the entry label cleared by a close stop or target. Before
that, last DRIVEN 2026-11-25 on
`ec531568de` (`origin/main`, 142 commits past `8cd7ad448e`), lane `18107`,
a guest JWT: **the `Result label` switch is gone** (`2547783a67`, engine
`1329.94`). A Long Position's card, `tool-sizing-more` open, listed
`Colors follow the chart`, `Opacity`, `Always show labels` (off) and the
`Labels` chips, with no `tool-position-result-label-toggle`; the deselected
drawing drew its zones with no result pill and no TP or SL tag, and a hover
brought back `SL hit -250.00 R/R 1.00 Qty 0.1214` and both tags (see
`dt-position-bar`). Two trend lines were drawn on INDEX DXY for the Objects
folder (see [panels](./right-side-panels.md) `rp-objects`). Not driven:
`Always show labels` on keeping the pill at rest, and a held line keeping
its drag through an app mark's redraw (`7119706024`). Before that, last
DRIVEN 2026-11-24 on
`8cd7ad448e` (`origin/main`, 269 commits past `92f4a841ef`), lane `18106`,
a guest JWT: a Long Position's then-new `Result label` switch turned off and on,
with the entry line's `No entry  R/R 1.00` leaving and returning on the
deselected drawing, and the card's rows in their new order (see
`dt-position-bar`). Not driven that night: the carry of the switch to the
next position and into templates, ticks on a futures pane, and the
2026-11-24 drawing fixes (tool search ranking a mistyped short name, level
values open by default, a paste keeping its prices, the candle layer in
templates, the Pips stat, anchored VWAP on every interval: source only).
Before that, last DRIVEN 2026-11-21 on
`92f4a841ef` (`origin/main`, 103 commits past `7c937b0a1f`), lane `18104`, a guest JWT with the backend answering: a
Fibonacci Retracement's `Color each level` switched off restoring the
single ink (see `dt-levels-ink`), a point's time typed as digits with no
colon (see `dt-points`), a Long Position's levels on printed prices and
its Risk row committing a draft once (see `dt-position-bar`). Not driven
tonight, source only: hide all and lock all keeping the account's lines
(`9a6976da1d`), a multi-select edit clamped per drawing (`eb8a713faa`),
the selected swatch following the live colour (`5a5e3d5cfd`), placing
that follows the pointer onto the axes and the brush under the hand on
volume bars (engine `1329.69`), and a multi-select list opening at its
field (`ec51acdd84`). Before that, last DRIVEN 2026-11-20 on
`7c937b0a1f` (`origin/main`, 82 commits past `413f86e5af`, lane `18104`, a
no-session lane: the backend was unreachable; see the README's Baseline
preconditions): the tool search (see `dt-search`), a Fibonacci Retracement's
one-colour row, level chips and Classic template (see `dt-levels-ink`), a
trend line's boxed number rows, free-placed points that now sit on a candle
(see `dt-points`), and a Long Position reading `No entry`, staying planned
above price and filling at 100% opacity (see `dt-position-bar`). Not driven
tonight: the Gann and pitchfork families, the eight tools' Opacity rows other
than the position's, a pasted drawing, a sloped alert on another interval, the
CME point-value Qty and the alert delay row (see the README inventory). Before
that, last DRIVEN 2026-11-19 on `413f86e5af`
(`origin/main`, 184 commits past `cff04f9a01`, lane `18103`, a guest JWT): a
Long Position's one-pill bar with its Risk edit and More menu (see
`dt-position-bar`), the Emoji picker put down by `Escape` (see
`dt-picker-settle`), and a magnet-placed trend line point holding its candle
time from 1m to 1h (see `dt-points`). Before that, last DRIVEN 2026-11-18 on `cff04f9a01`
(`origin/main`, 79 commits past `60b7e6b190`, lane `18103`, a guest JWT, the internal gateway): on NVDA 1h a
Horizontal Line's quick bar (17 `tqb-*` handles, the plain bell), its menu
row `chart-ctx-drawing-alert` (`data-alert-state` `ready`) and Order
submenu, its alert dialog (see `dt-alert`), and the cursor button's face kept
across a reload (see `dt-cursor-memory`). Before that, last DRIVEN 2026-11-17
on `60b7e6b190`
(`origin/main`, 60 commits past `6bfc742bc8`, lane `18103`, a no-session
lane on the internal gateway; see the README's Baseline preconditions): a
trend line placed on BINANCE.F ETHUSDT 4h with its floating toolbar and the
`78 x +169.39 (+7.31%)` tag, then removed with the floating toolbar's trash,
and the cursor group's Arrow kept across a reload (see `dt-cursor-memory`).
Before that, re-stamped 2026-11-16 on `6bfc742bc8`
(`origin/main`, 187 commits past `c7d4eccfac`, lane `18103`, a guest JWT, the
internal gateway): every frame of the pass shows the left rail's line and
position tools drawn as the shapes they make (`1cca58722e`; the
`toolbar-item-<tool>:tool-icon-btn` ids are unchanged, and the a11y names
are still `More tools`), and `Draw by holding` raised after the first
interval pick; no drawing was placed. Last re-driven 2026-11-14 on `c7d4eccfac`
(`origin/main`, 62 commits past `963af59de1`), lane `18103`, a guest-JWT lane with the v2 gateway pointed at the public `wss://api.chart.ore.openmarket.xyz/v2/` (see the README's Baseline preconditions): a trend line placed and
deleted, an FRVP's settings put back by Reset (see `dt-frvp`), and the chart
menu's price card with its Copy price and Add alert (see `dt-chart-menu`).
Before that, re-driven 2026-11-13 on `963af59de1`
(`origin/main`, 87 commits past `74ccd3cdcc`, lane `18103`, a guest JWT) on
BINANCE.F SOLUSDT: an FRVP drawn from Super Search's tool row with its new
settings (see `dt-frvp`), the Order submenu's two rows and its hint (see
`dt-context`), and a Horizontal Line's guest alert, whose `Set Alert` now
shows `Unauthenticated` inside the dialog (see `dt-alert`). Before that, last
re-driven 2026-11-12 on `74ccd3cdcc` (`origin/main`, 113 commits past
`c2c02b7b42`, lane `18103`, a guest JWT): a Horizontal Line's flag-off bell
and its guest alert dialog (see `dt-alert`), a Parallel Line's Levels (see
`dt-parallel-levels`) and a tool group button's tooltip naming its tool.
Before that, last re-driven 2026-11-10 on `c2c02b7b42`
(`origin/main`, 60 commits past `32dd0c6354`, lane `18103`, a guest JWT) on
BINANCE.F SOLUSDT: `toolbar-item-trendline:tool-icon-btn`, two clicks, 16
`tqb-*` handles, `tqb-settings-btn`'s Points rows (`Start`, `End`, unclipped),
`Enter` on an unchanged time writing nothing and a typed time stored exactly
on 1m and on 1h (see `dt-points`). Before that, re-driven 2026-11-09 on `32dd0c6354`
(`origin/main`, 60 commits past `943281a2eb`, lane `18103`, a guest JWT) on
BINANCE.F BTCUSDT 1h: `toolbar-item-trendline:tool-icon-btn`, two clicks, 16
`tqb-*` handles, and `tqb-settings-btn`'s `tool-props-lineStyle-select` still
reading `Solid` after a `1m` switch, the card's value only (see Gotchas). Before that, re-driven
2026-11-08 on `943281a2eb`
(`origin/main`, 59 commits past `dced88e06a`, lane `18103`, a guest JWT) on
BINANCE.F BTCUSDT 1h: `toolbar-item-trendline:tool-icon-btn`, two clicks, 16
`tqb-*` handles (the bar 612 px wide), `tqb-settings-btn` opening the inline
`TREND LINE` card, and its `Style` ComboBox set to `Dashed` (see
`dt-settings`). Before that, re-driven 2026-11-07 on `dced88e06a`
(`origin/main`, 81 commits past `8bcd72f8f5`, engine `1268`, lane `18103`, a
guest JWT) on COINBASE BTC-USD 1h: `toolbar-item-trendline:tool-icon-btn`,
two clicks, 16 `tqb-*` handles (`tqb-remove-btn` last), and `Delete`
removing the line (0 `tqb-*`). Before that, re-driven 2026-11-06 on `8bcd72f8f5`
(`origin/main`, 119 commits past `87a325f4ab`, lane `18103`, a guest JWT) on
COINBASE BTC-USD 15m: `toolbar-item-trendline:tool-icon-btn`, two clicks, a
`.tool-quick-bar` with 16 `tqb-*` handles including `tqb-templates-btn`, and
`tqb-remove-btn` taking it off (`.tool-quick-bar` gone). Before that, re-driven 2026-11-05 on `87a325f4ab`
(`origin/main`, 123 commits past `8436920004`, lane `18103`, a guest JWT) on
COINBASE BTC-USD 1h: a trend line placed by two clicks with 16 `tqb-*`
handles including `tqb-templates-btn`, `tqb-more-menu` with its eight rows,
and `tqb-remove-btn` removing it (`.tool-quick-bar` gone). Nothing a user sees
in the drawing tools changed in that range; its `perf(safari)` commits are
engine-side (source). Created 2026-10-27 from a live drive on product tree
`7290d33d10` (53 behind `origin/main` `df3fdcb62e`), lane `18103`, a real
guest-JWT lane, on CRYPTOCAP BTC.D 1h. Driven: a guest placed a trend line and
deleted it. Re-driven 2026-10-28 on `29c9cda0a2` (`origin/main`, lane
`18103`, no JWT) on COINBASE BTC-USD 1h: the same trend line placed, its
floating toolbar rendered with `toolbar-item-delete-icon-btn` present, and
`press Delete` removed it. Re-driven 2026-10-29 on `78ec9625d9` (`origin/main`,
lane `18103`, no JWT) on CRYPTOCAP BTC.D 1h: a trend line placed, its colour set
from the custom colour popover by typing a hex and clicking outside (kept), a
second typed hex dropped by `Escape` (reverted), a creation cancelled with
`Escape` after one click (no line, no console `TypeError`), and `Delete`
removing the line. Re-driven 2026-11-01 on `120d5d5d32` (`origin/main`, lane
`18103`, no JWT) on BINANCE.F BTCUSDT 1h: the trend line placed with the
`.tool-quick-bar` and all its `tqb-*` handles, the custom colour popover
(`.cpk-hex` read `4DA3FF`; `FF00AA` kept on an outside click, `00FF00` dropped by
`Escape`, the swatch read `rgb(255, 0, 170)` both times), `Delete` removing the
line, a creation cancelled with `Escape` (no line; the console's one `TypeError`
was the guest's `[wrun-registry] package listing unavailable: Failed to fetch`
warning, not the cancel), and a Fibonacci retracement whose settings card
carried the `Fib levels based on log scale` row reading `aria-checked="false"`.
Re-driven 2026-11-03 on `215896e614` (`origin/main`, lane `18103`, a guest
JWT, the gateway name mapped in the browser) on BINANCE.F ETHUSDT 1h: the
trend line placed with two clicks and its `.tool-quick-bar` (the same 15
`tqb-*` handles), `tqb-more-btn` opening `tqb-more-menu` with nine items,
a right-click on the line opening the app's own menu with its
`chart-ctx-drawing-*` rows, and `chart-ctx-drawing-remove` deleting the line
(`.tool-quick-bar` gone). Not driven that day: the colour popover, the
cancelled creation, the fib card and the magnet. Re-driven 2026-11-02 on
`a4488341f6` (`origin/main`, lane `18103`, no JWT) on BINANCE.F SOLUSDT 1h: the trend line placed with two clicks and its
`.tool-quick-bar` (the same `tqb-*` handles plus a `number-input`, and no
`tqb-constrain-btn` on desktop), the custom colour popover (`.cpk-hex` read
`4DA3FF`; `FF00AA` kept on an outside click, `00FF00` dropped by `Escape`, the
swatch read `rgb(255, 0, 170)` both times), `Delete` removing the line, a
cancelled creation with zero `TypeError` lines in the console, the Fibonacci
card's `Fib levels based on log scale` row (`aria-checked="false"`), and the
magnet's strength memory (`Shift+Alt+M` wrote `orange-tc-magnet-strength` =
`weak` into localStorage, which had been `null`). A down-move-up drag followed
by one click left NO selection on this tree; two plain clicks did. Not driven:
the other tools (the vertical line's axis label from titan 1214 included:
`toolbar-item-trendline:tool-submenu-arrow` opened no visible submenu on a
click on 2026-11-01), the Shift constraint (engine-side, frame-only proof),
favorites and their drag reorder (`FAVORITES` wall), the drawing-sync scope,
and whether a guest's drawing persists across a reload. Re-driven 2026-11-04 on
`8436920004` (`origin/main`, lane `18103`, a guest JWT, the gateway resolving)
on COINBASE BTC-USD 1h: the trend line placed with two clicks, its
`.tool-quick-bar` now carrying `tqb-templates-btn` between `tqb-lock-btn` and
`tqb-settings-btn` (16 `tqb-*` handles), the templates list opened from it with
no wall, one `Escape` closing the list with the line still selected and a
second deselecting it, `tqb-more-menu` listing eight rows with no
`tqb-menu-templates`, and `tqb-remove-btn` deleting the line. Not driven that
day: `Save as template…` as a guest, an FRVP's templates, the colour popover,
the cancelled creation, the right-click menu and the magnet.

## Sub-features

- `dt-fib-trend-line` a Fibonacci Retracement, Fib Trend, Fib Time Zone or
  Fib Trend Time shows or hides its diagonal from `Show trend line`
  (`f402212c28`).
- `dt-elliott-line` the five Elliott waves (Impulse, Correction, Triangle,
  Double Combo, Triple Combo) carry a `Line` switch in their Lines
  section: off hides the connecting lines and keeps the circled labels,
  and `Reset` turns the lines back on (`d4fa6c4716`, engine `1329.153` or
  newer; source).
- `dt-elliott-degree` the five Elliott waves show a `Degree` select under
  `Labels` while Labels is on: `Grand Supercycle`, `Supercycle`, `Cycle`,
  `Primary` (the default), `Intermediate`, `Minor`, `Minute`, `Minuette`
  and `Subminuette`. It changes only the label notation, and `Reset` puts
  it back (`8d80efd68d`, engine `1329.212`). Driven 2026-12-23:
  the `Minor` pick changed the labels on the chart. Recipe: place an Elliott Impulse Wave, open its settings, pick `Minor`
  and expect the labels to change notation.
- `dt-fib-fill` Fib Retracement and Trend-Based Fib Extension show a
  `Fill` switch above `Opacity`: off removes the shaded bands, keeps the
  lines and labels, and hides `Opacity` (`8d80efd68d`). Driven 2026-12-23.
- `dt-place` a tool places a drawing on the chart.
- `dt-toolbar` the floating toolbar appears for the selected drawing.
- `dt-delete` the selected drawing is removed.
- `dt-remove-all-locked` every bulk removal (the toolbar and sidebar
  `Remove N Tools`, Remove All, the chart menu, voice) leaves locked and
  read-only drawings, as the Delete key does; N counts only what goes, and
  a second line says how many locked tools stay (`da013453eb`).
- `dt-position-step` a Long or Short Position's Labels chips add `Pips` on
  an FX pane or `Ticks` where the pane knows a tick, off by default; on, the
  drawing's `positionStats` gains `ticks` (`cc3d9534c0`).
- `dt-colour` the floating toolbar's colour popover keeps a typed colour on an
  outside click and drops it on `Escape`.
- `dt-cancel` `Escape` during a creation leaves no drawing behind.
- `dt-context` a right-click on a drawing opens the app's menu for it (settings,
  duplicate, copy, lock, hide, order, show on, delete) above the chart's own rows.
  The clone row reads `Duplicate` since `09115d0ec9`; its testids keep `clone`.
- `dt-templates` the floating toolbar's templates button lists the drawing's
  saved looks, saves one, makes the current look the default for new drawings
  or resets it; `Escape` closes one layer at a time.
- `dt-settings` the floating toolbar's gear opens the drawing's settings
  window on desktop: a dialog beside the drawing (never over it), with one
  tab per section, `Reset` and `Advanced…` in its foot, and the last place
  it was dragged to remembered on the device (`c0a0a98b58`, `67010bc33e`,
  `fe7ce76c9d`). A phone keeps the old unfurled card. Its menus (line
  style, text position) are ComboBoxes. A closed section row shows its
  current values (`3108f7dad6`). The window sits on `--z-settings-window`
  (980, shared with the indicator settings window): over the chart, the
  docks and the quick bar, under every dialog, menu and tooltip, so its own
  Templates menu and its controls' tooltips draw over it (`1e9eed53bf`;
  before, at 9100, it covered them; source).
- `dt-add-level` a Fibonacci, horizontal, vertical or Parallel Line level
  list ends in `Add level`: type a value and press `Return` to append an
  enabled level, which alone gets a `Remove level` button (`04fe475af0`).
- `dt-settings-advanced` `Advanced…` in the window's foot closes it and
  opens the Objects panel on that drawing's detail page.
- `dt-position-reverse` a single Long or Short Position offers `Reverse` in
  its more menu and its right-click menu: it becomes the opposite position
  under a new id, target and stop mirrored, and stays selected; with linked
  alerts a confirm asks first (`0fef576951`).
- `dt-alert` a flat drawing offers an alert from the bar's alert button and
  its right-click menu (an alarm clock since `173ed52be2`; recipes below that
  say bell mean the same `tqb-alert-btn`); a sloped one does not while the one-click flag is dark.
- `dt-parallel-levels` a Parallel Line's settings card lists its levels.
- `dt-frvp` a Fixed Range Volume Profile's settings offer cluster, ladder and
  no-row display modes, Imbalance, Value Text, a range candle, a box border and
  background, and range stats. Since `649d781015` a box whose left part has
  no volume data says `Volume by price starts <date>` (source, 2026-12-24;
  recipe: a long daily box on a CME future).
- `dt-multi` with several drawings selected, the right-click menu, the
  floating toolbar and the gear act on all of them (source only).
- `dt-chart-menu` a right-click on the plot opens the chart menu, led by a card
  with the price under the pointer, a copy button and an alert button.
- `dt-cursor-memory` the cursor group's pick (Crosshair or Arrow) holds across
  a reload: the chart engine starts on the remembered cursor (`f17e7dd90c`).
- `dt-position-bar` a selected Long or Short Position gets a one-pill bar:
  Risk, Settings, More and Remove, with Lock and Templates inside More; a
  signed-in trader also gets an order button and an alert. The result pill
  on the entry line and the TP and SL labels show only while the drawing is
  hovered or selected; the card's `Always show labels` keeps all three at
  rest. A `Price labels` switch (`tool-position-price-labels-toggle`,
  default on) keeps the target, entry and stop tags on the price axis
  while the drawing is deselected; off shows them only while it is
  selected alone, and `Reset` writes it back on (`6cc5affe6c`, engine
  `1329.152` or newer; source). It is not the Trend Line's own
  `priceLabels` switch.
- `dt-ruler-shift` a Shift+click starts a Ruler at the price under the click,
  not the price where Shift went down (engine `1329.103`, `424010ef40`).
- `dt-position-lock` under Lock all, a click inside a Long or Short Position
  paints no TP, SL or entry label, and a stop or target close to the entry
  clears the entry label (engine `1329.101`, `b8f014ae47`).
- `dt-picker-settle` a picker tool (Emoji, Icon, Image) closed with nothing
  picked is put down, and the toolbar returns to the cursor.
- `dt-magnifier-chip` on a phone, a `Magnifier` switch sits beside the `Draw
  by holding` pen while a tool with a lens is armed (`d3537e5ac1`; phone
  only, source).
- `dt-search` the tool search: `;` or the magnifier opens a small panel
  beside the toolbar; typing ranks the tools, `Return` or a click arms the
  pick, and four toolbar switches (Magnet, Stay in drawing mode, Lock, Hide)
  can be flipped from it (`9a0ab7a3cf`).
- `dt-levels-ink` a Fibonacci, Gann or pitchfork drawing takes one colour:
  Auto, Up, Down or a picked colour, on the floating bar and in the settings
  card, with `Color each level` and the built-in `Classic` template for the
  old per-level look (`8ebbd28367`, `694c096f0c`).
- `dt-trend-angle-stats` a Trend Angle's settings card has a Stats chip
  row whose chips are the stats box switch: the last chip off hides the box
  and dims Position and Always show under `Stats are hidden: turn on a stat
  above to show them`; any chip on shows it again (`a0a973d0ea`, engine
  `1329.136`).
- `dt-favorites-hide` hiding a shown favourite tools bar from any door (its
  own Hide, the rail's star, `Alt+Shift+F`) raises a toast, `Favorite tools
  bar hidden` / `Bring it back with the star at the foot of the tools rail`,
  with `Undo` for 8 s; a newer hide replaces it, and showing the bar raises
  none. Starring any tool lifts the hide and the bar returns (`eac33352c0`,
  `userStore.addFavoriteTools`). Source only (2026-12-08, `5affe8a380`); a
  guest may meet the `FAVORITES` wall at the star.
- `dt-paste-select` a paste, `Duplicate` and `Reverse` select the new
  copies, so the next drag, style change or Delete acts on them; an import
  (a layout, a lesson, a social card) selects nothing. A paste made while
  the selection helper loads selects its copies only when no newer paste
  ran and the selection did not change (`16ca46cf4a`, `a6cdae553a`).
  Source only (2026-12-08); reachable for a guest.
- `dt-save-chain` every unsent drawing change goes to disk in order and is
  sent again after a reload; a change that can never land is set aside
  with a toast, `"{name}" is too large to save. It stays on this chart but
  is not saved.` or `The server refused to save "{name}". It stays on this
  chart; your other changes are saved.` Kill flag `tools-durable-chain`, on
  unless minted off, guests included (`fe4421c75d`). Source only
  (2026-12-08); the set-aside toasts need an oversized or refused save.
- `dt-known-bars` on a market that closes (sessions, weekends), a drawing
  placed before the oldest loaded candle sits at its real candle time
  and stays there as history loads, also when it is older than every
  candle the chart can read (`75224eea19`, `09d2b113b3`, `a8c1cfaabb`,
  engine `1329.161` and `1329.164`,
  `src/utility/chart/known-bar-times.util.ts`). Kill flag
  `drawings-known-bars`, on unless minted off, guests included. Not for
  24/7 markets, custom sizes or replay. Source only (2026-12-09,
  `e86b5bebe9`); a guest can open a US stock chart to try it.
- `dt-cypher-ratios` a Cypher pattern prints its own leg ratios (B
  against XA, C against XA from X, D against XC) since engine `1329.162`
  (`5d96d77b94`). Source only (2026-12-09); reachable for a guest.
- `dt-copy-forms` (`667dba7c55`) copying one Image drawing also writes the
  picture (`image/png`), so another app pastes the picture rather than the
  word `Image`; copying one text drawing (Text, Note, Callout) writes its
  words as `text/plain`; a multi-selection keeps the old label. A browser
  that refuses the picture still copies the other parts
  (`src/composables/chart/useChartClipboard.ts`,
  `src/utility/chart/image-src-png.util.ts`). Source only (2026-12-10,
  `bf129a8550`); reachable for a guest with a Text drawing and a user
  gesture (the clipboard write needs one). Since `2c61456cf8` a fixed-range
  volume profile's colours keep their theme owner in templates and saved
  defaults (`src/composables/settings/useFrvpProfileDoor.ts`). Engine
  `1329.169` (`8bc53eaabc`) folds only the forming bar into fixed-range
  profiles, anchored VWAP and the span tools on each tick; no visible
  change is expected.
- `dt-fib-level-text` (`a23b56bd31`) each level row of a Fib Retracement,
  a Trend-Based Fib Extension and a Fib Channel takes a text of your own
  (`levels-text-<i>`, named `Level text`, placeholder `Text`, inside
  `levels-row-<i>` on the settings card's levels list), drawn after the
  ratio and the price. A cleared field removes it; time fibs, Gann and
  pitchforks have no field. Guest recipe: draw a Fib Retracement, open its
  settings, type in `levels-text-3`, expect the words on that level in a
  frame, clear it and expect them gone. Source only (2026-12-16,
  `435636987f`; `src/components/objects/LevelsGrid.vue`).
- `dt-template-words` (`5a904571bb`, `8c8d1348ab`) a template saved from a
  Text, Anchored Text, Note, Anchored Note, Callout or Comment keeps its
  words and fills an empty box only; a box that already holds words keeps
  them and takes the style. A template saved before this change never
  writes words. Doors: `tqb-templates-btn`, then
  `settings-template-save-as` and `settings-template-<id>`. Source only
  (2026-12-16, `435636987f`).
- `dt-ruler-under-hide` (`c3751e407f`, `c0415b77c4`, engine `1329.187`)
  with all drawings hidden, the Ruler
  (`floating-toolbar-ruler-btn`) still measures and the hidden drawings stay hidden. Guest recipe: draw one
  line, hide all drawings, measure with the Ruler, expect the measure in a
  frame and the line still absent. Source only (2026-12-16, `435636987f`).
- `dt-measure-escape` (`5eedd0c164`, engine `1329.213`) `Escape` removes a
  finished measure, and a measure that was pressed leaves the selection
  with it; before, it stayed until the next press. A tool still being
  placed is cancelled first. Guest recipe: press
  `toolbar-item-ruler-icon-btn` on the docked rail
  (`floating-toolbar-ruler-btn` exists only on the floating toolbar),
  click two points, press Escape, and expect no Ruler and an undimmed
  chart. Driven 2026-12-23 on `be62323078`.
- `dt-hide-releases-selection` (`d1183880b5`, engine `1329.196`) Hide all
  and Lock all drop the drawings they cover from the selection, so their
  bar and handles go too, and a Forecast prints its dates in the chart's
  timezone. Guest recipe: select one line, hide all drawings, expect its
  toolbar gone, show them and expect nothing selected. Source only
  (2026-12-17, `a3d2fa60f4`).
- `dt-text-bold-italic` (`221a211eda`, `85be1f88df`, engine `1329.180`)
  every drawing with text offers Bold and Italic in its settings card's
  text section: `tool-text-bold` beside the size chips, or
  `tool-props-bold` and `tool-props-italic` in `tool-text-size-row` where
  there is no size field (`src/components/objects/ToolTextSection.vue`,
  `src/components/objects/tool-prop-sections.ts`). Rectangle gains both;
  Text, Anchored Text, Note, Anchored Note and Callout gain Bold beside
  their Italic; Price Note, Signpost and Comment gain both (their Bold
  draws only on engine `1329.180`). A drawing that never pressed them
  draws as before (an absent key reads off; Price Note, Signpost and
  Comment default to `fontWeight` 400, `fontStyle` `normal`). The same
  engine keeps the R/R ratio on a narrow Long or Short position pill and
  drops the amount first; that has no app handle. Source only
  (2026-12-14, `d6a48d4bcd`); reachable for a guest: draw a Price Note,
  open its settings card, press `tool-props-bold`, and expect the label
  to redraw bold and survive a reload.

- `dt-bar-follows` (`f9c38506b4`, engine `1329.222`; `a22a7a5778`) the
  drawing bar moves to the drawing picked last: a Shift+click on a second
  drawing (from the commit message, the engine source was not read), or a
  box or Objects pick that leaves out the one it stood on
  (`src/composables/toolsSidebar/useToolSelection.ts`). Source only
  (2026-12-25, `27d9246f9e`). Guest recipe: draw two lines in different
  colours, select one, Shift+click the other, expect the bar's swatch to
  show the second colour.
- `dt-price-label-beside` (`0e32d9c1f5`, engine `1329.228`) a drawing's
  label on the price axis that the live price would cover now shows beside
  it (from the commit message; the engine source was not read).
  Source only (2026-12-26, `66d0505d53`). Guest recipe: draw a horizontal line at the live
  price and take a screenshot of the axis.
- `dt-rail-full-chart` (`f14e7d6c61`) in full chart mode the drawing rail
  stays while a flyout is open or the pointer is on a tool's arrow, and a
  tool group says whether its flyout is open (`toolbar-item-<group>`,
  `aria-expanded`). Source only (2026-12-26, `66d0505d53`),
  `src/styles/full-chart-mode.scss`. Guest recipe: enter full chart mode,
  reveal the left rail, open a flyout, move into it, expect the rail to stay.

- `dt-undo-slow-delete` (`8e3bd4a532`) a drawing brought back with Undo
  stays when the server answers its delete late. Source only (2026-12-27, `9ba696da18`),
  `src/store/chart.tools-delta-flush.ts`. Needs a signed-in session: a guest
  saves nothing to a server.
- `dt-alert-sloped-locks` (`760f1f1b5c`) an alert on a sloped line keeps the
  same limits on the quick window and on the Alerts form: only the
  conditions a slope can take (`alert-dialog-op-select-btn`), no change of
  hours and no second condition. Source only (2026-12-27, `9ba696da18`),
  `src/composables/alerts/useAlertDraft.ts`. Needs a signed-in session.
- `dt-wheel-click-delete` (`b7a4e16361`) a click of the mouse wheel (the
  middle button) on a drawing deletes it: press and release on the same
  drawing, no more than 4 px apart. It is one Undo step, and a drawing with
  alerts asks first. Locked drawings stay, and so does everything while Lock
  all or Hide all is on, a tool is in hand or a text editor is open. With
  several selected only the one under the pointer goes. There is no setting
  and no row in Keyboard shortcuts. Source only (2026-12-28, `51adabb614`),
  `src/composables/chart/useMiddleClickDelete.ts`. Signed-out recipe: place a
  Horizontal Line, wheel-click it, expect it gone, press Undo, lock it,
  wheel-click again, expect it to stay.

## How to get to it (user POV)

- Click a tool in the left toolbar, then click two points on the chart.
- Press `;` (or click the magnifier at the top of the toolbar, or type a
  letter with the pointer over the toolbar), type a tool's name and press
  `Return` to arm it.
- Select a drawing to get its floating toolbar. `Delete` removes it.
- Click the floating toolbar's gear to open the drawing's settings window
  beside it; pick a tab, or `Advanced…` for the Objects page. A position's
  `…` menu offers `Reverse`; any drawing's offers `Duplicate`.
- In the floating toolbar, click the `+` swatch to pick a custom colour or type
  a hex; click away to keep it, press `Escape` to drop it.

## Driving it with control-kiyotaka

Preconditions: baseline from [chart boot](./chart-boot-and-data-plane.md), with
the top overlay cleared.

- **Handles.** The toolbar is `left-toolbar`. Each tool is
  `toolbar-item-<tool>:tool` with `-icon-btn` and `-submenu-arrow` children, for
  example `toolbar-item-trendline:tool-icon-btn`,
  `toolbar-item-fibonacciretracement:tool-icon-btn` and
  `toolbar-item-rectangle:tool-icon-btn`. The cursor is
  `toolbar-item-default-icon-btn`, then `toolbar-item-ruler`. Hide and show the
  bar with `toolbar-hide-btn` and `toolbar-show-btn`. **Since `9a0ab7a3cf`
  the first item is the tool search magnifier** (`toolbar-item-tool-search`
  with `toolbar-item-tool-search-icon-btn`), and the order read 2026-11-20 was
  `tool-search`, `default`, `trendline:tool`, `fibonacciretracement:tool`,
  `xabcdpattern:tool`, `longposition:tool`, `brush:tool`, `rectangle:tool`,
  `arrowmarker:tool`, `text:tool`, `emoji:tool`, `ruler`, `magnet`,
  `drawing-mode`, `ink-gesture`, `toolbar-after-drawing`, `lock`,
  `show/hide`, `delete`, `favorite-drawing-tools`.
  **Since `ea00ce5ff0`, driven 2026-12-23,** the order is `tool-search`,
  `default`, `trendline:tool`, `fibonacciretracement:tool`,
  `xabcdpattern:tool`, `longposition:tool`, `brush:tool`,
  `rectangle:tool`, `arrowmarker:tool`, `text:tool`, `ruler`, `magnet`,
  `drawing-mode`, `lock`, `show/hide`, `drawing-options`, `delete`;
  `favorite-drawing-tools` shows only with a favourite. Emoji is the last
  row of the Text group (`dropdown-item-emoji:tool`).
  `toolbar-item-drawing-options-icon-btn` opens the menu that took the
  other two: `Draw by holding`
  (`dropdown-item-drawing-option-ink-gesture`), `Toolbar after drawing`
  (`dropdown-item-drawing-option-toolbar-after-drawing`) and, by source,
  the sync scopes (`dropdown-item-drawings-sync-<scope>`).
- **A group's flyout, driven 2026-12-23.** Move the mouse to the centre of
  `toolbar-item-<group>:tool`, then press its `-submenu-arrow`, which
  shows on hover. Trend lines listed 12 rows, patterns 14 (the Elliott
  waves among them), text 11. Info Line, Trend Angle and the Schiff,
  Modified Schiff and Inside pitchforks left the flyouts; the tool search
  still arms them (source).
- **`dt-place`.** `find testid "toolbar-item-trendline:tool-icon-btn" click`,
  then `browser mouse move 400 400`, `mouse down`, `mouse up`, then the same at
  `800 300`. Quote the testid: it contains a colon.
- **`dt-toolbar`.** (A Fibonacci, Gann or pitchfork drawing shows one
  `tqb-levels-ink` row instead of swatches since `8ebbd28367`; see
  `dt-levels-ink`.) After placement the floating toolbar shows colour swatches,
  text colour, width, line style, lock, templates, settings, more and delete
  (`tqb-remove-btn`; `toolbar-item-delete-icon-btn` is the left rail's). The chart shows the line, an `+ Add Text`
  label and a dimensions tag (`78 x 0.092 (+0.15%)` on the driven run).
- **The floating toolbar's handles, driven 2026-10-29.**
  **Changed again by `1ae1718c63` and `c2e2c7c31c` (source, 2026-12-24):**
  the line's own colour is three recent swatches and a `+` once more
  (`tqb-swatch-color-{0,1,2}-btn`, `tqb-swatch-color-custom-btn`; a filled
  figure uses `borderColor` in place of `color`), and `tqb-lock-btn` is on
  the bar just before `tqb-templates-btn` for every drawing except a Long
  or Short Position, which keeps both in More. Every other colour (text,
  fill) is still one swatch, `tqb-swatch-<field>-btn`, that opens
  `.cpk-popover`. In between, from `ea00ce5ff0` to this change (driven
  2026-12-23), the line had one swatch too and Lock led the More menu.
  `tqb-templates-btn` is on the bar (`5da94e0c0f`), except for a Long or
  Short Position, which keeps it in More. The rest is the 2026-10-29
  drive. It is
  `.tool-quick-bar` and every control has a `tqb-` testid:
  `tqb-swatch-color-{0,1,2,custom}-btn` (line colour, with
  `tqb-swatch-glyph-color`), `tqb-swatch-fontColor-{0,1,2,custom}-btn` (text
  colour; one `tqb-swatch-fontColor-btn` since `ea00ce5ff0`), `tqb-cycle-lineStyle-btn`, `tqb-lock-btn`, `tqb-templates-btn`
  (since `20b0fce8b3`, only on a drawing with settings), `tqb-settings-btn`,
  `tqb-more-btn` and `tqb-remove-btn`. `toolbar-item-delete-icon-btn` is the
  LEFT toolbar's trash, not this bar's.
- **`dt-colour`, driven 2026-10-29.** (These names were gone from
  `ea00ce5ff0` to `1ae1718c63` and are right again by source; not
  re-driven.) `find testid tqb-swatch-color-custom-btn click` opened `.cpk-popover` with a hex field `.cpk-hex` (it read `4DA3FF`).
  Select its text, `type ".cpk-hex" "FF00AA"`, and do NOT press Enter. Click
  outside (the empty ticker-bar strip at `640 62`): the popover closed and
  `tqb-swatch-color-0-btn` became `rgb(255, 0, 170)` with class `--on`, and the
  frame shows the line in that pink. Reopen, type `00FF00`, `press Escape`: the
  popover closed and the swatch stayed `rgb(255, 0, 170)`. Read the colour from
  the swatch's inline `style`; the glyph's computed background is transparent.
  Source: `662faad117`.
- **`dt-cancel`, driven 2026-10-29.** Click
  `toolbar-item-trendline:tool-icon-btn`, click the chart once, move, then
  `press Escape`: no line was left and `browser console` held no `TypeError`
  (before `662faad117` a cancelled creation threw on a null tool).
- **The settings window (driven 2026-12-06 on `f3e42e8cc2`).** Place a
  Fibonacci Retracement (`toolbar-item-fibonacciretracement:tool-icon-btn`,
  clicks at `500 600` and `800 300`), then `tqb-settings-btn`. The window is
  `tool-settings-window` (`role=dialog`, `aria-label` `Fibonacci
  Retracement`, not inside a `.q-dialog`), at `811,190` 384 by 520, clear of
  the drawing's right edge at `800`. Tabs `tool-settings-tab-<id>-btn`:
  `style` `Style`, `text` `Text`, `levels` `Levels`, `position` `Position`,
  `showOn` `Show on` (a Long Position has `setup`, `style`, `showOn`,
  source). Only the open tab's `tool-props-section-*` are in the DOM (the
  Style tab held `tool-props-section-ink` alone). Head:
  `tool-settings-title`, the Templates button and
  `tool-settings-window-close` (`Close`); foot: `tool-settings-reset-btn`
  (`Reset`) and `tool-settings-advanced-btn` (`Advanced…`). On the Levels
  tab the closed `Lines` row read `2 · Solid · Dotted · 2`
  (`tool-props-fold-value`). An FRVP keeps its own
  `tool-settings-frvp-tab-*` tabs (source).
- **`dt-add-level` (driven 2026-12-06).** On the Levels tab, `levels-add`
  (`Add level`) opens `levels-pending` with a focused number field; `fill`
  `3` and `Return` took `fibLevels` from 24 to 25, and the new row alone
  carries `levels-remove` (`aria-label` `Remove level`; 0 before). An empty,
  non-number or Parallel Line edge value writes nothing (source).
- **`dt-settings-advanced` (driven 2026-12-06).** `tool-settings-advanced-btn`
  closed the window, kept the drawing selected and opened
  `objects-detail-page` (`objects-detail-rail`, `-rail-back`,
  `-toggle-visible-btn`, `-remove-btn`, `-show-on-chart-btn`,
  `objects-docked-settings`). A guest met no wall.
- **`dt-position-reverse` (driven 2026-12-06).** Place a Long Position
  (`toolbar-item-longposition:tool-icon-btn`, one click at `1000 330`) and
  wait for `tqb-more-btn` (the bar is Risk, Settings, More, Remove, and it
  takes about a second to mount). `tqb-more-btn` lists `tqb-menu-reverse`
  (`Reverse`) first. A click turned `LongPosition` `6e199056…` into
  `ShortPosition` `1f1c192c…`, with SL now above at `60475.60` and TP below
  at `55792.92`. The right-click twin is `chart-ctx-drawing-reverse`
  (source). Not driven: the linked-alert confirm (`Reverse and delete`),
  which needs alerts a guest cannot set.
- **The floating toolbar's more menu (driven 2026-11-03).** `find testid
  tqb-more-btn click` opens `tqb-more-menu`, its rows inside
  `.tqb-menu-scroll`, each led by an icon: `tqb-menu-clone`, `-copy`,
  `-front`, `-back` and `-show-on-{all,andAbove,andBelow,only}`: eight rows
  on 2026-11-04; on 2026-12-06 a Long Position's menu led with
  `tqb-menu-reverse` and `tqb-menu-clone` read `Duplicate` (nine rows).
  The `-templates` row moved out to `tqb-templates-btn`
  (`20b0fce8b3`). A guest got no `tqb-menu-sync-<scope>` row. Since
  `597d8a15a9` the menu's last row, after a separator, is `tqb-menu-hide`
  (`Hide`): it hides the drawing and the rest of its selection in one undo
  step, and is absent on a drawing already hidden and during the Replay
  start pick. No toolbar shows over a hidden drawing; showing it again
  while it is still selected brings the toolbar back (source). Driven
  2026-12-23: place a trend line, `tqb-more-btn`, then `tqb-menu-hide`: the
  drawing and `tqb-more-btn` went, and undo brought the drawing back. On
  macOS undo is `Meta+z`; `Control+z` did nothing.
- **`dt-templates`: the bar's templates list (driven 2026-11-04).** `find
  testid tqb-templates-btn click` sets its `aria-expanded` to `true` and opens
  `.settings-templates-menu--bar`, whose rows are the settings card's own:
  `settings-templates-empty` (`No saved templates`),
  `settings-template-save-as` (`Save as template…`),
  `settings-template-save-default` (`Use these settings for new ones`, with
  `settings-template-default-note`) and `settings-template-reset-defaults`; a
  saved look adds `settings-template-<id>`, `-rename` and `-delete` (source).
  There is no `settings-templates-trigger` on the bar. A guest met no wall on
  opening it. Since `9033deb4d9` one `Escape` closes one layer: the first
  closed the list (`aria-expanded` back to `false`) with `.tool-quick-bar`
  still up, the second deselected the line; `tqb-more-menu` closes the same
  way. An Escape from the drawing's own text field still ends the edit and
  deselects (source). An FRVP's templates now open this same list instead of
  its settings panel (`useFrvpProfileDoor`, source).
- **`dt-context`: the right-click menu on a drawing (driven 2026-11-03).**
  Move the pointer onto the line (`mouse move 600 350` for a line from `400
  400` to `800 300`), then `mouse down right` and `mouse up right`. The app's
  own menu opens with a `TREND LINE` section,
  `chart-ctx-drawing-{settings,clone,copy,lock,hide,order,show-on,remove}`
  (on 2026-12-06 a trend line's rows read `Settings…`, `Duplicate`, `Copy
  ⌘C`, `Lock`, `Hide`, `Order`, `Show on`, `Delete`, and `Duplicate` made
  two tools),
  and a `CHART` section (`chart-ctx-paste`, `-copy-price`,
  `-add-to-watchlist`, `-reset-view`, `-add-alert`, `-grid`, `-settings`,
  `-report-problem`, `-remove-indicators`). Every row leads with an icon
  (`5c2d8603a6`). Since `c075ba7681` `-copy-price` and `-add-alert` sit in
  the price card that leads the CHART section (see `dt-chart-menu`). On a Trend Line a guest got no `chart-ctx-drawing-alert`
  or `-sync` row. A flat drawing differs: a guest's Horizontal Line listed
  `chart-ctx-drawing-alert` (driven 2026-11-12, see `dt-alert`).
  `chart-ctx-drawing-remove` deletes the line. **The Order submenu (driven
  2026-11-13 on `963af59de1`):** `find testid chart-ctx-drawing-order hover`
  showed `chart-ctx-drawing-bring-front` (`Bring to front`) and
  `chart-ctx-drawing-send-back` (`Send to back`), whose `title` reads
  `Orders drawings against each other. Drawings stay above the candles.`
  (`ff6911af3d`). `Send behind candles` and `Bring in front of candles`
  (`chart-ctx-drawing-under-candles`, `tqb-menu-under-candles`, and the
  Objects row's `data-action="under-candles"`, `9fa71e44a1`) read the
  signed-in session since `06e62c10c2` graduated the `drawings-under-candles`
  flag; a guest saw none (re-driven 2026-11-18 on a Horizontal Line: only the
  two rows). Since `12906d4136` the chart
  cancels the browser menu only on `#main-chart`, and text fields keep the
  native menu (source).
- **`dt-alert`: the alert on a drawing (driven 2026-11-12 on `74ccd3cdcc`).**
  Open the lines group with `find testid "toolbar-item-trendline:tool"
  hover` and then `find testid "toolbar-item-trendline:tool-submenu-arrow"
  click` (a click with no hover first did not open it), pick
  `dropdown-item-horizontalline:tool` and click the chart once. The floating
  bar's `tqb-alert-btn` was the flag-off bell: `title` `Add alert on
  Horizontal Line`, no `data-state`, no text. The right-click menu on the line
  (`HORIZONTAL LINE`) listed `chart-ctx-drawing-alert` between `-show-on`
  and `-remove`. Both doors opened the alert dialog for a guest with no wall
  (`alert-dialog-drawing`, `Alert on Horizontal Line`, `Coinbase · BTC-USD ·
  1h`, `The alert moves with the drawing.`, `alert-dialog-set-btn`), and
  `Set Alert` closed it with the toast `Couldn't set the alert:
  Unauthenticated`: a product gap, since every other guest alert door meets
  the `alert` wall. **Re-driven 2026-11-13 on `963af59de1`, BINANCE.F
  SOLUSDT:** the same doors, the dialog headed `Alert on Horizontal Line`,
  `Binance Futures · SOLUSDT · 1h`, `Drawing · 92.49`. Since `51738ed440`
  `Set Alert` keeps the dialog open and says the failure above its button:
  `alert-dialog-status-error` reading `Unauthenticated`, with
  `alert-dialog-copy-error-btn`; no toast and still no `alert` wall (the
  product gap stands). Close with `alert-dialog-close-btn`. For a
  signed-in session (`drawing-alert-one-click` graduated to it in
  `06e62c10c2`), the bell also greys with a reason
  (`data-alert-state` `blocked`, `data-alert-blocked-reason` such as `feed`,
  `interval` or `limit`) and a plan caps alerts on drawings (free 5, Plus
  50; `59bbc4c5a2`, `a7c862553a`, source). One-click alerts (`9860308996`: the armed pill
  `tqb-alert-btn` with `data-state`, `tqb-alert-menu-{once,every,off,more}`,
  sloped lines, snap back) are the signed-in session's since `06e62c10c2`; a guest
  keeps the plain bell (source). **Re-driven 2026-11-18 on `cff04f9a01`, NVDA
  1h:** the bell read `Add alert on Horizontal Line` with no `data-state`, the
  menu row `chart-ctx-drawing-alert` carried `data-alert-state` `ready`, and it
  opened `Alert on Horizontal Line` (`Nasdaq · NVDA · 1h`) with a `TRADING
  HOURS` `RTH` row (`Evaluate only from 9:30 AM to 4:00 PM New York time.`).
  `More options`' Trigger (`alert-create-trigger-select-btn`) listed only
  `Once only` and `Every time`, and the Check's `Instantly`
  (`alert-create-check-tick-btn`) was open, so the Check's Trigger lock
  (`alert-create-check-close-trigger`, `a8bf80405b`: on a delayed market that
  offers instant alerts, `Once per bar close` names the Trigger, not the late
  data) was not reachable. The chart menu's `chart-ctx-add-alert` gave the
  same two Triggers. Since `57d44cb438` the Trigger is a combobox
  (`src/components/alert/PanelSelect.vue`, `role="combobox"` with a
  listbox): focus stays on it, ArrowUp, ArrowDown, Home, End, Enter,
  Space, Escape and Tab move or pick inside the list, and the page keymap
  no longer sees those keys (ArrowDown used to step the watchlist).
  Source only (2026-12-13, `597a708095`): focus the Trigger, press
  ArrowDown twice and Enter, and expect the next Trigger picked with the
  watchlist row unchanged.
- **`dt-parallel-levels`: a Parallel Line's levels (driven 2026-11-12;
  `c5d9998560`, `71f733bd54`).** Pick `dropdown-item-parallelline:tool` from
  the lines group and click three points (`400 450`, `800 350`, `800 550`),
  then `tqb-settings-btn`. The card's `LEVELS` section held seven rows
  `levels-row-0` to `levels-row-6` (`-0.25`, `0`, `0.25`, `0.5` ...), each
  with `levels-width`, and the two edges showed `levels-fixed-value`. The
  Text section's Position reads `Center` and `Inside` (vertical choices Top,
  Inside, Bottom, source).
- **Group buttons name their tool (driven 2026-11-12, `7282daf11c`).** A
  hover on `toolbar-item-rectangle:tool-icon-btn` showed the tooltip
  `Rectangle ⌥ ⇧ R Double-click to keep active`. The buttons carry no
  `aria-label` or `title`, so read the tooltip text, not the attribute.
- **`dt-frvp`: the FRVP's Dynamic Profile settings (driven 2026-11-13 on
  `963af59de1`, the commit that added them).** The tool has no toolbar icon of its own:
  fill `fixed range volume profile` in Super Search and click
  `super-search-result-tools:FixedRangeVolumeProfile:Tool-btn`, then click
  the chart twice (`450 400`, `750 500`). The overlay
  `FIXED_RANGE_VOLUME_PROFILE_<id>` mounts and the tool is selected. Open
  `tqb-settings-btn`: tabs `tool-settings-frvp-tab-{source,style,show-on}-btn`.
  The Source tab's menus are `combo-box-trigger-btn` ComboBoxes, told apart
  by their text: `Display mode` (`Total`) lists `Total`, `Delta`,
  `Combined`, `Outline`, `Volume Cluster`, `Delta Cluster`, `Delta Ladder`
  and `None`; `Range Candle` (`None`) lists `None`, `Candle`, `Hollow` and
  `Open-Close`; `Value Text` (`Default`) lists `Default`, `Volume`, `Bid x
  Ask`, `Delta`, `% of Total` and `% of POC`; `Imbalance` is a switch (OFF).
  Pick an option with `eval` on `[role=option]` by its text. The Style tab
  carries `tool-settings-frvp-border-toggle`,
  `tool-settings-frvp-background-toggle` and 16 `style-profile-stat-<kind>`
  chips; the new ones are `change`, `high`, `low`, `oiChange`, `longLiq`,
  `shortLiq`, `from` and `to` (`OI Change` and the liquidation chips only on
  a venue that carries them; SOLUSDT does). Proof: after `Volume Cluster`
  and `Candle`, `window.tc[0].getSelectedTools()[0].settings` and the
  overlay's `settings` read `displayMode` `cluster` and `rangeCandle`
  `body`, and the box drew cells with a range candle at its left. Remove it
  with right-click → `chart-ctx-drawing-remove`.
  **Reset puts back the stock profile (driven 2026-11-14 on `c7d4eccfac`;
  `01f008b490`).** The card's `tool-settings-reset-btn` after `Volume
  Cluster` (`cluster`) and `Candle` (`body`) read `displayMode` `buyAndSell`
  and `rangeCandle` `none` again. Source: it also restores the bar width,
  orientation, value area, ticks per row, theme colours and a box with no fill
  or frame, and keeps the window, Follow chart, session, market and block
  size. The Display mode trigger is the `combo-box-trigger-btn` whose text is
  its value (`Total`); the row label sits under a `Display` heading.
- **`dt-chart-menu` (driven 2026-11-14 on `c7d4eccfac`; `c075ba7681`).**
  With nothing under the pointer, `mouse move 700 300`, `mouse down right`,
  `mouse up right`. The menu now opens with `chart-ctx-price-card`:
  `chart-ctx-price` (the price at the pointer, read `80.26`),
  `chart-ctx-copy-price` (`aria-label` `Copy price`) and `chart-ctx-add-alert`
  (`Add alert`), then `chart-ctx-paste`, `-add-to-watchlist`, `-reset-view`,
  `-grid`, `-settings`, `-report-problem` and `-remove-indicators`. The old
  `Copy price {price}` and `Add alert on {symbol} at {price}` rows are gone
  from the main pane (a sub-pane keeps `Copy price`). A guest gets no size row
  and no `chart-ctx-order-buy` or `-sell` (they need a trading session).
  `chart-ctx-copy-price` toasted `Copied 80.26 to clipboard` and closed the
  menu. `chart-ctx-add-alert` opened the price alert dialog at the clicked
  price with no wall, and its `Set Alert` showed a raw `Unauthenticated`
  line (the open product gap in `dt-alert`).
- **`dt-multi` (source, `c3395cb9e8`, `443e995b45`, `732cb5c3e3`,
  `203e8aa0c6`, `4187613adb`, `616fd44539`).** With several drawings selected
  the right-click heading reads `{count} drawings` and drops
  `chart-ctx-drawing-alert`, `-author`, Settings and Add tag; lock, clone,
  order and remove act on all of them, a gear edit, Reset or template reaches
  every one, and a multi-drawing clone is one undo step. A drawing removed
  right behind its creation stays removed, a new drawing lands on top after a
  reorder, and finishing the ruler disarms every chart. Not driven. Since
  `d54dcb00ac` a press on another chart's canvas clears a finished Ruler
  (a left press or one finger; not a right, middle, Ctrl or Cmd press,
  not under Lock all, not on a legend, axis or symbol button, and not
  while that chart's own measure is still being placed): source, walled
  for a guest by `multi-chart`; the perf-sentinel scenario
  `multichart/ruler-sibling-press-clears` is its real-app proof.
- **`dt-delete`.** `press Delete` removed the selected line. To reselect a line
  after an outside click, click on the line itself; `.tool-quick-bar` returns.
- **Proof.** A screenshot with the line and its floating toolbar, then one
  without it. The engine keeps drawings under `window.tc[0]._drawingManager`,
  but no count has been read from it: on 2026-10-28 its `drawingSets`,
  `drawingRenderSets` and `drawingHitBoxes` read `0` before the placement, with
  the line on screen, and after the delete alike. The frames are the proof.
  `toolbar-item-delete-icon-btn` is not a literal in source (the id is built at
  runtime), but it resolved live on 2026-10-28. On 2026-11-17 a `find testid
  toolbar-item-delete-icon-btn click` left the line in place (the left rail's
  trash carries the same id), and a mouse press on the floating toolbar's
  trash at its right end removed it.
- **`dt-cursor-memory` (driven 2026-11-17 on `60b7e6b190`).** The cursor
  group's submenu opens only on a real mouse press of its arrow: `find testid
  toolbar-item-default-submenu-arrow click` opened nothing, while `mouse move
  26 105` (hover the cursor tool), `mouse move 46 106`, `mouse down`, `mouse
  up` showed `Crosshair` and `Arrow`. A press on `Arrow` set
  `window.tc[0].defaultCursorMode` to `default` and the `toolGroupMemory`
  store's `lastByGroup.cursor` to `cursor`; after a full `browser open` of the
  chart URL both read the same (before the fix the engine came back as
  `crosshair` while the toolbar showed Arrow). Pick `Crosshair` the same way
  to restore it (`defaultCursorMode` `crosshair`). **Re-driven 2026-11-18 on
  `cff04f9a01` (`6731e838d1`):** after the reload the cursor group's own button
  (`toolbar-item-default-icon-btn`) still drew the arrow glyph, not the
  crosshair; leaving a drawing tool no longer writes the memory (source).
- **`dt-magnifier-chip` (source, `d3537e5ac1`).** `draw-magnifier-chip`
  (`aria-label` `Magnifier`, `aria-pressed`) renders on the phone layout only,
  not in simple mode, for a tool with a lens (not Pencil or Highlighter); a
  tap shows `Magnifier off` (`draw-magnifier-chip-label`) for 1.5 s and
  writes `kiyotaka:draw-magnifier` and the engine's
  `settings.touchMagnifier`. Not reachable at 1440x900; needs a phone
  viewport with `isMobile` true.
- **`dt-search` (`9a0ab7a3cf`; driven 2026-11-20 on `7c937b0a1f`).** Move
  the pointer onto the plot and `press ";"`. Proof: `tool-search-panel`
  (`role="dialog"`, name `Search tools`), focus on `tool-search-input`, and
  the Pinia store `toolSearch` reading `isOpen` `true`. Rows are
  `tool-search-row-<slug>` with `role="option"`; an empty box listed `Trend
  Line ⌥ T`, `Ray`, `Info Line` and on (a fresh profile has no Recent
  group). `keyboard type "channel"` ranked `tool-search-row-parallelline-tool`
  first with the alias `channel` at its right, then `disjointchannel`,
  `fibchannel`, `regressiontrend` and `flattopbottom`. `press Enter` closed
  the panel, set `toolSearch.lastPick` to `{name: 'ParallelLine:Tool'}`, put
  the name first in the store `toolRecents` (`names`), and the line group
  button took the Parallel Line glyph and lit. The toolbar magnifier
  (`find testid toolbar-item-tool-search-icon-btn click`) opens the same
  panel; `aria-expanded` and `aria-haspopup="dialog"` sit on its wrapper
  `toolbar-item-tool-search`, not on the icon button. `zzzz` showed
  `tool-search-empty` (`No tools match`). `Escape` once cleared the words
  and a second `Escape` closed the panel. `magnet` listed one row,
  `tool-search-row-switch-magnet` reading `Magnet Off`; `Enter` closed the
  panel, the next open read `Magnet On` and `toolbar-item-magnet-icon-btn`
  carried `tool-item__image--toggled` (flip it back the same way). With the
  pointer over the toolbar (`mouse move 26 395`, a real move, not `hover`),
  a bare `c` opened the panel with `c` typed and `Cross Line ⌥ C` first;
  with the pointer over the plot a bare `t` opened the symbol dialog with
  `T` typed instead. A toolbar click also feeds Recent: after a Fib from the
  toolbar and a Trend Line from the search, `toolRecents.names` read
  `TrendLine:Tool`, `ParallelLine:Tool`, `FibonacciRetracement:Tool`. Not
  driven: the floating toolbar's own magnifier
  (`floating-toolbar-tool-search-btn`), the Favorites group (a guest's is
  read-only, source) and the other three switch rows.
- **`dt-fib-trend-line` (`f402212c28`, engine `1329.143` or newer; the
  app pins `1329.150` since `fcf610dc8e`, source; driven
  2026-12-04 on `395a5ed78f`).** Place a Fibonacci Retracement
  (`toolbar-item-fibonacciretracement:tool-icon-btn`, two clicks with
  `mouse down`/`mouse up` at `500 600` and `900 300`) and open
  `tqb-settings-btn`. The LINES section (`tool-props-section-lines`, `width,
  style, diagonal`) is a closed fold: the switch
  `tool-props-showTrendLine-toggle` (`role=switch`, `Show trend line`) is in
  the DOM but a click on it does nothing until
  `[data-testid=tool-props-section-lines] [data-testid=props-section-header-toggle-btn]`
  opens the fold. It read `aria-checked` `true`; one click set it and
  `window.tc[0].canvasChartController.tools[0].settings.showTrendLine` to
  `false`, and with the card closed the dashed pin-to-pin diagonal was gone
  while the levels stayed. A second click drew it again. The row also reads
  off while `trendLineColor` is fully see-through, and turning it on then
  reseeds the colour (source, not driven). Not driven: the other three
  types, templates, Save as default and Reset.
- **`dt-levels-ink` (`8ebbd28367`, `694c096f0c`; driven 2026-11-20 on
  `7c937b0a1f`).** Place a Fibonacci Retracement
  (`toolbar-item-fibonacciretracement:tool-icon-btn`, two clicks). Its bar
  read `tqb-levels-ink` holding `levels-ink-swatch-text` (Auto,
  `aria-pressed` `true`), `-up`, `-down` and `-add`, then `tqb-lock-btn`
  (on the bar again since `c2e2c7c31c`),
  `tqb-templates-btn`, `tqb-settings-btn`, `tqb-more-btn` and
  `tqb-remove-btn`: no `tqb-swatch-*` rows. The drawing's
  `settings.levelsInk` read `text`. `levels-ink-swatch-up` set it to `up`
  and every level and label drew in the Up colour. The settings card holds
  `tool-ink-row` (the same four swatches), a boxed `Opacity`,
  `tool-text-size-{s,m,l}` and `tool-text-bold`, 24 level chips
  (`tool-levels-chip-fibLevels-<i>`: `0`, `0.236`, `0.382` and on),
  `tool-levels-each-toggle` (`Color each level`) and the sections
  `tool-props-section-{ink,text,levels,levelValues,lines,more,position,showOn}`.
  The toggle set `levelsInk` to `each` with no swatch pressed. With `down`
  picked, `tqb-templates-btn` then `settings-template-builtin-classic`
  (`Classic`) set it back to `each`. Not driven: a picked colour through
  `levels-ink-swatch-add` (`custom`), the recent-colour swatches, and the
  Gann and pitchfork families (19 types share the row, source).
  Since `ee4f3fcbfe` typing a level value equal to another row's (the
  `0.618` level set to `0.5`) keeps `tool-levels-each-toggle` off (source
  only, 2026-12-21).
  **Switching `Color each level` off restores the single ink
  (`b50b05eb21`; driven 2026-11-21 on `92f4a841ef`).** With
  `levels-ink-swatch-down` picked (`levelsInk` `down`, the swatch
  `aria-pressed` `true`), `tool-levels-each-toggle` set `levelsInk` to
  `each` with no swatch pressed, and a second click set it back to `down`
  with the Down swatch pressed again. With no earlier single ink it goes
  to Auto, and a second selected drawing goes back to its own colour
  (source).
- **Number rows in a settings card are boxed fields (`81b587279f`; driven
  2026-11-20).** A trend line's card read `tool-props-lineWidth-stepper`
  (`Width`, `2`) and `tool-props-fontSize-stepper` (`Size`, `14`), each a
  bordered field with its glyph. The Highlighter's wider card was not opened.
- **`dt-trend-angle-stats` (driven 2026-12-02 on `2c7f921bfc`, a no-session
  lane).** Fill `trend angle` in Super Search, click
  `super-search-result-tools:TrendAngle:Tool-btn`, then click the chart
  twice (`300 500`, `700 350`). `tc[0].canvasChartController.tools[0]` read
  `TrendAngle`, `showStats` `true`, `stats` `[priceRange, percentChange,
  pips, barsRange]`. `tqb-settings-btn` opened the `TREND ANGLE` card with
  `tool-stats-section`: chips `tool-stats-chip-{priceRange, percentChange,
  barsRange, dateTimeRange, angle, distance, pips}`, four `aria-pressed`.
  Turning `priceRange`, `percentChange` and `barsRange` off kept
  `showStats` `true`; `pips` last set `showStats` `false`, `stats` `[]` and
  raised `tool-stats-off-hint`. `tool-stats-chip-angle` then set
  `showStats` `true`, `stats` `[angle]`. A focused chip keeps a ring that
  reads like a pressed one in a frame; trust `aria-pressed`. Not driven:
  Reset and a template clearing the box, and a saved Trend Angle without
  the key restoring with its box.

## Gotchas

- **The show/hide toolbar button runs its group's last pick, and that pick
  may not be drawings (driven 2026-11-21).** `find testid
  "toolbar-item-show/hide-icon-btn" click` hid the on-chart indicators on
  a fresh guest profile: the VWAP line left the chart, the button's tip
  then read `Show onchart indicators`, and the engine's `hideTools` stayed
  `false` (a second click brought VWAP back). Open the group from
  `toolbar-item-show/hide-submenu-arrow` and pick the drawings row, or run
  the palette's `hide all drawings`, before asserting a drawings hide.
  Since `9a6976da1d` hide all and lock all leave the account's own lines
  (orders, positions, fills, liquidation, session breaks and events)
  painted and movable; the engine lists their id prefixes in
  `window.tc[0].hostToolIdPrefixes` (`hl:`, `cex:`, `futures:order:`,
  `futures:position:`, `futures:fill:`, `ctrader:`, `sb:`, `ev:` and on,
  read 2026-11-21). The kept lines themselves need a connected account
  and were not driven.

- **A group button arms the group's last pick, not the tool in its testid
  (driven 2026-11-20).** After the tool search armed Parallel Line,
  `find testid "toolbar-item-trendline:tool-icon-btn" click` armed
  `ParallelLine` again: two clicks left a half-made three-point drawing and
  no floating bar. The testid names the group, and the group remembers. Arm
  an exact tool through the search (`;`, type `trend line`, `Enter`) or
  check `getSelectedTools()[0].type` after placing.
- **`Escape` with a settings card open also drops the selection (driven
  2026-11-20, on the card the window replaced).** The card closed,
  `getSelectedTools()` read `0` and the bar was gone. Click an end point of
  the drawing to select it again. The desktop window's own `Escape` closes
  it and leaves the drawing selected (source, `ToolSettingsWindowFrame.vue`;
  not driven).
- **Place with two clicks, not a drag (driven 2026-11-02).** `mouse move 400
  400`, `mouse down`, `mouse up`, then `mouse move 800 300`, `mouse down`,
  `mouse up`. A `down`, `move`, `up` drag followed by a click left no selected
  drawing and no `.tool-quick-bar` on `a4488341f6`; the two-click sequence
  placed the line at once. The hex field takes the top-level verb,
  `./control-kiyotaka browser fill .cpk-hex "FF00AA"`; `find css` is not a
  locator (`role, text, label, placeholder, alt, title, testid, first, last,
  nth` are).
- **A solid line stays solid across an interval switch (`68d133f076`, titan
  `1286`; driven 2026-11-09).** A trend line's `tool-props-lineStyle-select` read
  `Solid` before and after `tb-interval-pinned-1m-btn`. That is the card's value
  only: the line's anchors were off-screen on `1m`, so its drawn pixels were not
  compared. The docked card and `.tool-quick-bar` were gone a few seconds after
  the switch, so read the card straight away.
- **Shift squares and snaps (source, `87e6a66297`, titan alpha.1220 and
  later; not driven).** Holding Shift squares a rectangle, rounds an ellipse,
  snaps a line to 45° steps and straightens a drag, TradingView-style. It is
  engine-side, so the only proof is a frame. On a phone the same constraint is
  a latch: `tqb-constrain-btn` (`Align 45°`) in the quick bar, a drawing-bar
  tile and the Super Search row `tools:drawing-constrain`, all rendered only
  when `isMobile` and the tool is constrainable (the fib retracement shows
  none). A desktop guest sees none of them (driven: `tqb-constrain-btn`
  absent).
- **`dt-ruler-shift` (driven 2026-11-26 on `1d1a3e1410`, a guest JWT).**
  agent-browser cannot hold a key, so send raw CDP `Input` events to the
  page target: `mouseMoved` to `600 300`, `rawKeyDown` `Shift`
  (`modifiers` 8), `mouseMoved` to `600 520`, `mousePressed` and
  `mouseReleased` there with `modifiers` 8, then `keyUp` and a move away.
  The engine's drawings are `window.tc[0].canvasChartController.tools`
  (each `type` and `points[{time, price}]`); `getSelectedTools()` is empty
  once a Ruler finishes. Reference prices come from plain Ruler clicks
  (`toolbar-item-ruler`, two clicks): `y 300` read `63256.81` and `y 520`
  `59342.43`. The Shift+click Ruler's first point read `59342.43`, the
  click's own price; before `1329.103` it took the price where Shift went
  down. `removeAllTools()` clears between tries. The page reloaded once
  around the first such gesture (cause not traced): read
  `performance.now()` before trusting a tool list.
- **`dt-position-lock` (driven 2026-11-26 on `1d1a3e1410`, a guest JWT).**
  Place a Long Position (`toolbar-item-longposition:tool-icon-btn`, one
  click at `1000 330`), click empty plot to deselect: no pill or tags at
  rest. Turn on Lock all with `toolbar-item-lock-icon-btn` (`tc[0].lockTools`
  `true`, `lockToolsScope` `drawings`; the icon turns to a closed lock).
  Click inside the body (`1180 280`) and move away: no TP, SL or entry
  label stayed, no `.tool-quick-bar`, `getSelectedTools()` empty. Before
  `1329.101` the click painted the labels and they stayed until a click
  elsewhere. The same button turns the lock off. Not driven: a stop or
  target set close to the entry clearing the entry label.
- **The magnet remembers its strength (source, `38af41350d`; driven
  2026-11-02).** The toolbar magnet, `Shift+Alt+M` and the Super Search
  `magnet` toggle restore the last strength instead of always `weak`
  (`useMagnetMode.ts`, localStorage `orange-tc-magnet-strength`): the first
  press on a fresh profile wrote `weak`. **Its reach changed with engine
  `1329.112` (`43dcbc8c86`, source on `511ce25e50`; live verification
  pending):** weak snaps to the nearest level within 50 CSS px on mouse and
  touch (it was 8 or 24 px), strong snaps to the nearest level of the bar at
  any distance, and the levels follow the plot type (H, L and C on HLC
  Area, the close on a line type). Draw by holding
  (a row of the Drawing options menu since `ea00ce5ff0`,
  `dropdown-item-drawing-option-ink-gesture`) now uses the same magnet (`b98d359e53`,
  `src/utility/chart/ink-magnet.util.ts`); its stroke magnet still reaches
  9 px. A guest recipe: magnet on and weak, click 40 px from a candle's high
  and read the point's price (it equals the high), then 60 px (it stays
  raw). Engine `1329.113` keeps a Line with Markers dot on its line when
  the line leaves the pane, and `1329.114` lets a Path of 11 or more points
  grab handle 10 and up (source). Engine `1329.117` (`d081839077`): a
  selected Price Range, Date and Price Range, Date Range, Info Line,
  pattern or Position Forecast no longer hides its own value readout under
  the size pill (source), and **a wheel notch rolled while the middle,
  back, forward or eraser button is held no longer zooms** (driven
  2026-11-29 on `ae816e402e` with synthetic events on the canvas: a
  `pointerdown` and `mousedown` with `button: 1, buttons: 4`, three
  `wheel` events with `buttons: 4`, then the ups, left the
  `metadata[0].viewport` span at 659.81 bars; three plain wheels then
  took it to 481).
- **`dt-position-bar` (driven 2026-11-19 on `413f86e5af`; `a46a35a692`,
  `b899aa9439`, `90ebc15657`).** Arm the tool with `find testid
  "toolbar-item-longposition:tool-icon-btn" click` (the testid holds a
  colon) and click the plot once. The selected `LongPosition` (3 points)
  showed one pill: `tqb-risk` (`Risk 25%`, with `tqb-risk-btn` `25%`),
  `tqb-settings-btn`, `tqb-more-btn` and `tqb-remove-btn`. It had no colour
  swatches and no `tqb-lock-btn` on the bar. `tqb-more-btn` opened `tqb-lock-btn`,
  `tqb-templates-btn`, `tqb-menu-clone`, `-copy`, `-front`, `-back` and the
  four `tqb-menu-show-on-*` rows. `tqb-risk-btn` opened `tqb-risk-input`
  (`inputmode` `decimal`, value `25`); filling `10` and `Enter` made the pill
  read `Risk 10%`. `tqb-remove-btn` removed it. A guest gets no
  `tqb-order-btn` (shown only when `isTradeOffered`, a signed-in trade rail)
  and no alert pill. For a signed-in trader, the order button opens a draft
  order with the take profit, stop loss and size from Risk, and never sends
  (source, `ToolQuickBarOrderButton.vue`, `position-order.util.ts`). A
  position placed in the past drew `SL hit` with a dashed line to the bar that
  ended its trade (`ed86a661c9`). Since `ff5f22a505` (engine `1329.218`) a
  stop drawn beside the trade no longer reads hit from a price before the
  entry (from the commit text, 2026-12-24; the engine was not read).
  **A box price never traded reads `No entry` (`c8f7198d15`; driven
  2026-11-20 on `7c937b0a1f`, COINBASE BTC-USD 1h).** A Long Position
  clicked at `1200 200`, above price with its box running past the newest
  candle, read `Long`, `R/R 1.00`, `Qty 0.1106` with `TP +250.00` and `SL
  -250.00` tags and no `TP hit`: it stays planned. One clicked at `600 230`,
  wholly in the past and above every candle it spans, read `No entry` with
  `R/R 1.00` and `Qty 0.1106`. So the `SL hit` claim above holds only where
  price traded the entry. `tqb-settings-btn` opens a card with
  `tool-sizing-risk`, `-entry`, `-target`, `-stop` and `-rr`; its `More`
  fold adds `tool-sizing-account`, `tool-sizing-lot`, an `Opacity` field and
  `tool-props-lineWidth-stepper`. Typing `100` into Opacity and `Enter` set
  `settings.backgroundOpacity` from `19` to `100` and both zones drew in the
  full picked colours (`b97785739f`). Not driven: the Qty on a CME contract
  at its point value (`34ee9e4e42`, needs a CME pane and an engine with
  `setSizingMarket`), and the same Opacity row on Regression Trend, the
  Price and Date ranges, Signpost and Callout.
  **Levels land on a printed price (engine `1329.70`, `1329.71`,
  `64e42b9075`, `3afbd13c5e`; driven 2026-11-21 on `92f4a841ef`, COINBASE
  BTC-USD 1h, magnet off).** A Long Position clicked once at `700 380`
  stored `points` prices `71297.33`, `65590.51` and `68443.92`, two
  decimals each as the price scale prints, and the card read `Entry
  68,443.92`, `Target 71,297.33`, `Stop 65,590.51`, `R/R 1.00`. Not
  driven: the same with the magnet on, with Cmd held, and on a log scale.
  **A number row commits its draft once (`31745dcee1`; driven
  2026-11-21).** In the card's `tool-sizing-risk` input, select all and
  `Backspace` left the field empty while `settings.risk` stayed `25`, and
  `Tab` put `25` back: a cleared field no longer saves `0`. Typing `2.5`
  kept `settings.risk` at `25` until `Enter`, which stored `2.5` (pill
  `Risk 2.5%`). The card's rows are `tool-sizing-{qty,risk,entry,target,
  target-pct,stop,stop-pct,rr}` and the fold `tool-sizing-more`.
  **The pill shows on hover or selection only (`2547783a67`, engine
  `1329.94`; driven 2026-11-25 on `ec531568de`, COINBASE BTC-USD 1h).** A
  Long Position clicked once at `700 380`, its card opened with
  `tqb-settings-btn` and `tool-sizing-more`, listed `Colors follow the
  chart` (on), `Opacity`, `Always show labels` (off) and the `Labels` chips:
  no `Result label` row and no `tool-position-result-label-toggle`. A click
  on empty chart (`1100 700`) deselected it; the pointer parked at `1150 200`
  showed both zones with no pill and no tag, and the pointer moved to `760
  430` (inside the box) brought back `SL hit -250.00 R/R 1.00 Qty 0.1214` on
  the entry line and the `TP +250.00` and `SL -250.00` tags. The card
  needed `browser tab t1` first (the tab had drifted hidden). A saved
  drawing that still holds `showResultLabel` loads and ignores it (source).
  The block below is history: its switch no longer exists.
  **One line per row and the Result label (`cc33f124e1`, `a62e66e0e4`,
  `908ee0ff6c`, engine `1329.90`; driven 2026-11-24 on `8cd7ad448e`,
  COINBASE BTC-USD 1h).** A Long Position clicked once at `700 380` and
  opened with `tqb-settings-btn` listed `tool-sizing-qty`, `-risk`,
  `-entry`, `-target-pct`, `-target`, `-stop-pct`, `-stop`, `-rr` and
  `tool-sizing-more`, in that order: each percent row now sits before its
  price. `tool-sizing-more` opened `tool-position-stats-section` with
  `Colors follow the chart` (on), `Opacity`, `Result label` (on), `Always
  show labels` (off) and the `Labels` chips (`Target`, `Stop`, `Points`,
  `Qty`, `Risk / reward`). The switch is
  `tool-position-result-label-toggle`, a `role=switch` button read by
  `aria-checked`; click it and `tool-sizing-more` by testid. Off, the deselected drawing drew no label on its entry line;
  on again, it read `No entry  R/R 1.00`. The profit and loss chip is gone:
  the amount rides the result label, so the switch hides it too (source).
  The tab drifted hidden while the card was open, and clicks on the card
  (by name and by testid) failed as `covered by
  <canvas.titan-charts-main-grid>` until the tab was re-fronted. Not driven: the switch and
  `Always show labels` carried to the next position and into templates and
  `Use for new ones` (`908ee0ff6c`), and exits typed in ticks on a futures
  pane (`cc33f124e1`, needs the CME plane).
- **`dt-position-step` (driven 2026-11-30 on `51a3af0e08`; `cc3d9534c0`).**
  The same steps (`toolbar-item-longposition:tool-icon-btn`, one click at
  `700 380`, `tqb-settings-btn`, `tool-sizing-more`). On COINBASE BTC-USD
  1h the Labels chips read `Target Stop Points Qty Risk / reward`, no step
  chip. On FX OTC EUR/USD 1h (Spot row of `eurusd`) they read `Target Stop
  Points Pips Qty Risk / reward`; the Pips chip is
  `tool-position-stats-chip-ticks` (`aria-pressed` `false`). A click set it
  `true` and the drawing's `settings.positionStats` went from `[target,
  stop, points, qty, riskReward]` to `[target, stop, points, ticks, qty,
  riskReward]`. Not driven: the Ticks label on a futures pane (CME
  unrouted) and the label's text on the drawing (`Always show labels` was
  off, so the deselected position drew no label).
- **`dt-remove-all-locked` (attempted 2026-11-30 on `51a3af0e08`).** The
  trash tile `toolbar-item-delete-icon-btn` opens the list
  `dropdown-item-removealltools` (`Remove N Tools`, with the locked line
  under it when any stay), `-removeallindicators`,
  `-removeallonchartindicators`, `-removealloffchartindicators` and
  `-removealltoolsindicators` (`Remove All`); the sidebar flyout's item is
  `floating-dropdown-RemoveAllTools-btn`. N reads
  `chartStore.toolsByChart[i]` through `bulkRemovableTools`. On this
  no-session lane four trend lines placed by clicks (two of them
  zero-length, from a placement whose `mouse move` lost its arguments) sat
  in `tc[0].canvasChartController.tools`
  while `toolsByChart[0]` stayed `[]`, so the item read `Remove 0 Tools`
  and the chart menu listed no drawing row. Draw on a lane whose tools
  reach the store (a session, or a guest JWT lane), lock one line, and
  expect `Remove 1 Tool` with `1 locked tool stays`: live verification
  pending.
- **`dt-picker-settle` (driven 2026-11-19 on `413f86e5af`; `91f480aa42`).**
  (Since `ea00ce5ff0` Emoji has no rail button: open the Text group and
  press `dropdown-item-emoji:tool`; not re-driven.)
  `find testid "toolbar-item-emoji:tool-icon-btn" click` opened the glyph
  picker (`glyph-picker-cell-*` cells) and lit the button
  (`tool-item__image--selected`). `Escape` closed the picker, unlit the Emoji
  button and lit `toolbar-item-default-icon-btn` again; a chart click after
  that drew nothing. A click outside and a cancelled image dialog settle the
  same way, and a glyph picked before the close stays in hand (source,
  `useToolSelection.ts` `settlePickerToolClose`). The picker's category tabs
  (`glyph-picker-category-<id>-btn`) are navigation, never a pick.
- **Favourite tools reorder by drag (source, `38af41350d`).** A favourite row
  carries `data-favorite-tool`, lifts 4 px and drops through
  `userStore.reorderFavoriteTools` (`ToolsItemWidget.vue`). A guest meets the
  `FAVORITES` wall first. Hiding the bar now offers `Undo`, and a new star
  brings it back (see `dt-favorites-hide`).
- **Positions and defaults (source, `4e48acdc82`, `3ed1679add`).** A new
  position tool starts from the last account size and risk
  (`tool-style-memory.ts`). The settings card's "save as default" goes through
  `saveToolDefaultStyle` and reports with the drawing's name; a tool with an
  empty default lane (Image) shows the row off with a note (`defaultLaneEmpty`,
  `dialogs.settingsTemplates.defaultKeepsNote`). Order-flow tools on a US
  stock's Live price feed ask to switch to Trades first (`dc92b520b5`), which
  a guest never reaches.
- **Fib levels can follow a log scale (source, `679091780e`; the row driven
  2026-11-01 and 2026-11-02).** The Fibonacci retracement and the trend-based fib extension
  carry a `Fib levels based on log scale` switch in their settings card (key
  `levelsOnLogScale`, off by default, `offWhenAbsent` so old fibs show it too;
  Reset turns it off). Reach it by placing
  `toolbar-item-fibonacciretracement:tool-icon-btn` with two clicks and
  opening `tqb-settings-btn`: the card is a floating panel, not a `.q-dialog`
  (the overlay union read `0`). **Its sections changed (driven 2026-11-29
  on `ae816e402e`):** `COLOR`, `TEXT`, `LEVELS`, `LEVEL VALUES`, `LINES`
  (`width, style, diagonal`), `MORE` (`extend, reverse, log scale,
  format`), `POSITION` and `SHOW ON`, each a
  `tool-props-section-<id>` with a `props-section-header-toggle-btn`. The
  switch is `tool-props-levelsOnLogScale-toggle` (`role=switch`,
  `aria-checked`), inside the closed `MORE` fold, so it sits below the
  window and a click misses until
  `[data-testid=tool-props-section-more] [data-testid=props-section-header-toggle-btn]`
  opens the fold. The drawing's own read is
  `window.tc[0].canvasChartController.tools[i].settings.levelsOnLogScale`.
  **A new fib keeps its levels look after a remembered edit
  (`ee458f5c74`).** Smoke driven 2026-11-29 from a clean guest profile:
  fib A (`levelsInk` `text`, level colours `#9598A1`, `#F23645`,
  `#FF9800`), its log-scale switch turned on, then fib B drew with the same
  `levelsInk` and colours and `levelsOnLogScale` `true`;
  `localStorage['toolStyleMemory']` held `lastUsedByType.FibonacciRetracement
  {levelsInk: 'text', levelsOnLogScale: true}`. The bug's red state needs a
  style saved before the levels look existed (no `levelsInk`), which a
  clean profile never has, so the fix itself is source plus the unit pin.
  Comparing level prices on a log scale is still undriven. No settings
  gate was found for a guest.
- **Vertical and cross lines keep their axis labels at rest (source, titan
  1214 via `612ec349cf`; not driven).** A `highlight` flag, on by default, draws
  the vertical line's time label (settings row `Time label`) and the cross
  line's `Price and time labels` when the drawing is not selected; host markers
  such as session breaks stay `readOnly` with no label. The tools sit in the
  trend-line submenu; `toolbar-item-trendline:tool-submenu-arrow` needs a
  hover-intent pass (`useHoverIntent`), and a bare click on it listed nothing
  on 2026-11-01.
- **The hover quick search can cover the toolbar's top tools.** After a pick in
  `quick-search-dropdown`, its `scope-token-line` stayed in the DOM and
  `find testid "toolbar-item-trendline:tool-icon-btn" click` failed with
  `covered by <div.scope-token-line.v2-tokens>`. Move the pointer onto the chart
  and press `Escape` before the tool click; the retry then placed the line.
- **`dt-settings`: the card's menus are ComboBoxes (`18c8a69659`; driven
  2026-11-08 on `943281a2eb`).** The trend line's card (`TREND LINE`,
  `Templates`, `Reset`; sections `LINE`, `TEXT`, `STATS`, `POSITION`, `SHOW
  ON`) held no native `select`. Its rows carry `tool-props-<key>` testids
  (`tool-props-lineStyle-select`, `-textPosition-select`,
  `-textVerticalPosition-select`, `-lineWidth-stepper`, `-color-color`,
  `-extend-left`, `-priceLabels-toggle`, `-section-position` …), and each
  `-select` row wraps a `combo-box-trigger-btn`. Click the trigger inside the
  row (`[data-testid=tool-props-lineStyle-select]
  [data-testid=combo-box-trigger-btn]`), then `combo-box-option-dashed`
  (options `solid`, `dashed`, `dotted`): the trigger read `Dashed` and the
  line drew dashed. Since `978f9741dd` the gear prefetches the card on
  hover and opens it only once its code is in, showing `aria-busy` meanwhile
  (it read no `aria-busy` on a warm lane); since `18c8a69659` the bar keeps
  one width (`max-content`) wherever it is dragged (source).
- **`dt-points`: a point's time is exact (`e1ce349c4a`; driven 2026-11-10 on
  `c2c02b7b42`).** The settings card's Points section is
  `tool-position-section`: one grid of `.coord-row`s whose `.coord-label`
  (`Start`, `End`, or `Anchor n`) is no longer cut off, with
  `tool-position-price-<i>`, `tool-position-time-<i>`, and for a trend line a
  last row `tool-position-width` / `-height`. Read the stored points with
  `window.tc[0].getSelectedTools()[0].points` while the drawing is selected.
  Driven on BINANCE.F SOLUSDT 1m: a placed Start stored
  `1794243191752.104` (a time between bars) under the field `9 Nov 16:53`;
  clicking the field and pressing `Enter` left it unchanged; filling `9 Nov
  17:20` and `Enter` stored `1794244800000`. After `tb-interval-pinned-1h-btn`
  (the card stayed open) filling `9 Nov 17:40` stored `1794246000000`, 17:40,
  not the 17:00 bar open. Arrows step one bar from the stored time (source).
  **Every placed point now sits on a candle (`0ebad54604`, `f713057a3e`,
  `ab955b9c1d`, engine 1329.59; driven 2026-11-20 on `7c937b0a1f`).** With
  the magnet off, a trend line clicked at `403 400` and `797 300` on
  COINBASE BTC-USD 1h stored `1794466800000` and `1794744000000`, both whole
  hours, and `points` now exposes the mark: each point read
  `{price, time, xSpace: 'bar'}`. A Fibonacci Retracement and a Parallel
  Line read the same. So the two older claims below are stale on this tree:
  a free placement no longer stores a time between bars, and `points` does
  show `xSpace`. A typed time still keeps its minute: filling
  `tool-position-time-0` with `12 Nov 09:25` and `Enter` stored
  `1794475500000` (09:25) with `xSpace: 'bar'`. The engine also carries
  `toolTypeHoldsCandles(type)` (`true` for `TrendLine`). Not driven: a
  pasted drawing and a hold across an interval switch for a free point.
  **Digits typed with no colon are read as the clock (`3f595bf2dc`; driven
  2026-11-21 on `92f4a841ef`, a Fibonacci Retracement on COINBASE BTC-USD
  1h).** Filling `tool-position-time-0` with `16 Nov 1640` and `Enter`
  stored `1794847200000` (16 Nov 16:40 UTC) and the field read `16 Nov
  16:40`; `17 Nov 0905` stored 09:05 and `17 Nov 2031` stored 20:31, not
  the year 2031. After a comma four digits stay the year: `17 Nov, 2025`
  stored `1763337600000` and the field read `17 Nov 2025 00:00`. A year
  outside 1970 to twenty years ahead is refused (source).
  **A magnet point holds its candle (`44c3fa5534`, `0f84e48619`; driven
  2026-11-19 on `413f86e5af`).** On that tree a free placement stored a time
  between bars: a trend line on HIP-3 GOLD-USDC 1m stored
  `1795024502880`. With `toolbar-item-magnet-icon-btn` on
  (`tool-item__image--toggled`) the first point snapped to
  `{price 3735.6, time 1795024560000}`, a whole minute, and read the same
  after `tb-interval-pinned-1h-btn`. The engine writes the candle mark
  (`xSpace: 'bar'`) only on a magnet placement and draws a marked point on
  the candle that holds its time on every interval; `points` does not
  expose the mark (the pin is
  `tests/utility/chart/drawing-point-holds-candle.pin.spec.ts`). The app
  keeps the mark through alert snap-back, undo and redo and the Points
  editor (source).
  The field shows the footer's zone (UTC on the lane).
  **Paste lands where the pointer is (source).** A paste goes to the chart a
  menu names, else the chart under the pointer, else the active chart; with no
  pointer (Super Search, Ask) the drawing lands in the middle of the visible
  frame. Copy takes the active chart's selection first, and the pasted
  copies come out selected (see `dt-paste-select`). **Undo returns a
  deleted drawing to its own Indicator pane**, and removing an Indicator takes
  its pane's drawings in one undo step without one step per drawing
  (source, `src/store/undo-step-hold.ts`).
  On 2026-11-10, after an `Escape` had deselected the line, a
  `tqb-remove-btn` click reported `Done` and the line stayed drawn; reselect
  before removing, or clear a guest's drawings with
  `window.tc[0].removeAllTools()`.
- **Bar pattern flipped and mirrored match TradingView (source,
  `59f8cd229b`; not driven).** The settings card's Points rows and a paste
  place a flipped or mirrored Bar Pattern where TradingView does, and typed
  or shown times read the chosen zone's offset at that instant
  (`2cad385819`).
- **The settings card is not the colour popover.** `tqb-settings-btn` opens
  the settings window (`tool-settings-window`) on desktop;
  `tqb-swatch-color-custom-btn` opens `.cpk-popover` (since `1ae1718c63`).
  Close the card with `Escape` before reading swatches, or the popover probe
  reads the card.

- **Recipes above that read one card with every section are older than the
  window.** Since `c0a0a98b58` a section is in the DOM only while its tab is
  open: open `tool-settings-tab-levels-btn` before reading `LEVELS` or
  `LEVEL VALUES`, and the Style tab before `COLOR` rows. The Objects detail
  page still renders every section at once.
- **Tools have no accessible names.** Every tool reads `More tools` in the a11y
  tree. Use the testids.
- **A guest's drawing is not proof of persistence.** Guests have no saved
  workspace, so do not report a reload that loses a guest drawing as a bug.
