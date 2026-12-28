# Indicators

A user adds an indicator from the Indicators dialog; it mounts as an overlay with
an engine-drawn legend carrying a settings button, a visibility toggle, a close
button, and a loading spinner. Overlays are either native (heatmap, volume, open
interest) or script-backed (TypeScript Indicators; kScript rows are retired and
leave the chart at restore).
Source re-read 2026-12-29 on `origin/main` `93419404a9` (51 commits past
`51adabb614`), not driven (Aside reported a newer CLI again): an author's
large number counts everyone who has ever used the Indicator
(`ind-author-stats`); theme colours are no longer saved as picks
(`ind-theme-default-colours`); footprint settings differ on range and tick
charts (`ind-footprint-built-bars`).
Source re-read 2026-12-28 on `origin/main` `51adabb614` (81 commits past
`9ba696da18`), not driven (Aside reported a newer CLI again): an author's
Stats and Feedback pages are rebuilt (`ind-author-stats`); lower panes keep
their order (`ind-pane-order`); an exact name leads the search
(`ind-search-exact`); `lean-scripts` and `lean-memory` are on for every
browser now (see the README's baseline).
Source re-read 2026-12-27 on `origin/main` `9ba696da18` (231 commits past
`66d0505d53`), not driven (Aside reported a newer CLI again): `Show on`
takes custom intervals and `Only` means one interval (`ind-show-on-exact`);
a template keeps its row size (`ind-template-row-size`); pin the
`lean-scripts` and `lean-memory` sides first (see the README's baseline).
Source re-read 2026-12-26 on `origin/main` `66d0505d53` (124 commits past
`27d9246f9e`), not driven (Aside reported a newer CLI again): a script's table
takes a named look and an unstyled one draws as Clear (`ind-table-looks`);
the lean-scripts experiment decides when hidden scripts run (see the README's
baseline); the kit is `0.137.1`.
Source re-read 2026-12-25 on `origin/main` `27d9246f9e` (67 commits past
`f8c62fa04d`), not driven (Aside reported a newer CLI again): range and tick
charts run scripts that read the bar's open time or a higher timeframe
(`ind-built-bars`); settings mark which data feeds take a slot
(`ind-feed-slots`); a package page takes feedback and reports
(`ind-feedback`); authors get private stats (`ind-author-stats`); the kit is
`0.135.0`.
Source re-read 2026-12-24 on `origin/main` `f8c62fa04d` (82 commits past
`be62323078`), not driven (Aside reported a newer CLI again): alerts
draw an alarm clock everywhere (`173ed52be2`); an indicator on screen
waits at most 5 s for its hidden history before it runs again
(`ind-history-wait`); a layout kept private can be published with an
indicator only some people can use (`ind-private-layout`).
Driven 2026-12-23 on `be62323078`, lane `18150`, a no-session lane
driven with agent-browser (Aside would not connect), backend
unreachable: the dialog's landing (`See all 173`, `Retry`) and a `vwap`
search (Official 3, Community 49). **Since `ea00ce5ff0` there is no
`Plot settings` tab:** its rows are a group on `Style`
(`overlay-settings-plot-group`, source), so read `Style` where a recipe
below says `Plot settings`. Source, same tree: Big Trades keeps the
orders around the chart's start and counts none twice (`f5c148f2c0`,
`e7ca7d7b27`), and a saved TPO, COT or fund series paints on a return to
an interval (`845ddc45ed`).
Source re-read 2026-12-22 on `38b24349f1`,
not driven (Aside again reported a newer CLI): four settings cards
changed, see `ind-settings-only-what-applies`. Source re-read 2026-12-21 on `bf2f6b1f7b`,
not driven (Aside again reported a newer CLI): saving a Volume Footprint's
or Aggregated Volume Footprint's settings re-derives its session for the
chart's interval, so one added on 1h and saved on 1m still draws per-bar
profiles with no POC, VAH or VAL labels (`2e082d96e9`; recipe: add Volume
Footprint on 1h, switch to 1m, open its settings, Save, expect no POC
label). Driven 2026-12-18 on `e807755591`
(`origin/main`, 72 commits past `a3d2fa60f4`), lane `18140`, a no-session
lane through Aside's REPL with the catalog answering `502`:
`tb-indicators-btn` opened the store landing over the chart (`What do you
want to see on BTC?`, `1 / 3`, the Popular, New and Paid tabs, three
`Ask in your own words` cards, `Official` with `See all 172` and
`Couldn't load all official indicators` with `Retry`, Key Levels first,
then `Community`); VWAP mounted on boot. Source, not driven: the Visible
Range Volume Profile mounts in `Number of rows` layout and draws about 24
rows of one size on the bars in view, keeping a held row height while the
view holds 0.65x to 1.6x the row count (`a33a9e951a`); on a tick or range
chart an indicator's points past the last candle stay beside a tint
(`36181cae9e`). Before that, driven 2026-12-05 on `5e29a3a700` (`origin/main`,
48 commits past `395a5ed78f`), lane `18124`, a no-session lane through
Aside: a wrun Indicator's docked side table and its row pick on the dev
fixture `sma-dock-select` (see `ind-wrun-dock-select`). Source, not
driven: kit `0.130.0` and engine `1329.145` (`99a972b2e7`); a published
Indicator's rename reaches the chart rows still carrying its first name
and a restore no longer undoes it (`db14de4bde`, `af997869a5`); a
carried footprint or TPO drops its row block, row height and GEX chain
pick on another market (`1f41fa4534`); the footprint hover card's delta
takes the footprint's own Buy and Sell colours (`4d6368641e`); the
editor's Run keeps a saved Indicator (`b77f98ad3f`). Before that, driven
2026-12-03 on `9bee4fa4a1` (`origin/main`,
53 commits past `2c7f921bfc`), lane `18123`, a no-session lane: VWAP on a
Polymarket market draws its first period from the seeded session rows (see
`ind-vwap-seed-case`). Source, not driven: VWAP reads each formula leg on
its own session in the seed (`3d3367f346`). Before that, driven 2026-12-02
on `2c7f921bfc` (`origin/main`,
101 commits past `336a641123`), lane `18121`, a no-session lane: the Session
Volume Profile's `Levels only` display mode from its settings card and from
Super Search (see `ind-svp-levels-only`). Source, not driven: kit `0.128.0`
(`4894a345f3`) refuses a colour setting cast to an integer in any spelling;
TPO hides its volume controls on a market without volume (`2ed72daac8`); a
legend card reads `This data is not available for your account.` when the
gateway answers `DATA_NOT_ENTITLED` (`385ba79985`); a wrun failure names its
gateway, network or access cause instead of `Run failed` (`3012bc5379`), an
add refused for a missing token offers no Buy or Request (`f4e35b1c7b`), and
a dead sandbox worker fails only the Indicator that killed it (`3132412cf1`).
Before that, driven 2026-12-01 on `336a641123` (`origin/main`,
32 commits past `51a3af0e08`), lane `18113`, a no-session lane: after a
typed search the first ArrowDown moves the highlight off the top row to
the second (see `ind-dialog-arrow`). Source, not driven: kit `0.127.1`
(`a4365b6c3f`) lets a published Indicator carry up to 128 inputs (was 32;
an alert still reads at most 32), and `wrun-chart-host` `0.30.0`
(`c2916641ba`) moves the Timeframe menu's refusals into the package for
the phone, with no web change. Before that, driven 2026-11-30 on `51a3af0e08` (`origin/main`,
40 commits past `ae816e402e`), lane `18112`, a no-session lane: VWAP's Plot
settings hide its legend values (see `ind-legend-show`); a wrun dev
fixture's folded settings section creates its rows at the first open (see
`ind-wrun-fold-rows`); the GPU shapes drawer refuses a guest at the flag
and SwiftShader at the GPU class, even under its force key (see
`ind-gpu-shapes`). Not reached: the held, dimmed rows while an Indicators
search waits (the registry answered in about 140 ms). Source, not driven:
TPO Chart session on futures (`a6566e9150`), saved pane heights beside a
Clean strip or side chart (`9546e1dab8`), kit `0.125.0` and `0.127.0` (an
indicator may declare 1,024 settings), and a wrun `panel_layout` dashboard
in one cell (`448b829081`). Before that, driven 2026-11-29 on `ae816e402e` (`origin/main`,
25 commits past `511ce25e50`), lane `18111`, a no-session lane: the moving
average ribbon's EMA 200 held its value at a fixed bar while 1500 older
bars loaded (see the ribbon note under `New on 849fb08e95`), and the
Indicators dialog opened for a guest (`2 / 3`, `1 slot left`). Source,
not driven: the options flow lane reads DTE and moneyness from a select
setting (`af132d909e`), and kit `0.124.0` (`ac477641cd`). Before that,
driven 2026-11-28 on `511ce25e50` (`origin/main`,
125 commits past `a79bf68710`), lane `18110`, a no-session lane: `net drift`
listed the official Net Flow first (see `ind-trader-names`), the
`pane-sides` hint's `Right` moved VRVP to a side column with an `Undo`
notice (see `ind-pane-sides`), and a held Shift still left every `rsi` pill
at `Add` (see `ind-shift-all`). Source only, not driven: Bar Statistics now
wears the chart's own candle colours after a colour pick, a theme switch
and a reload (`40cf036e2c`, `d72a424ca7`; `chartStore.addIndicator
('BAR_STATISTICS')` throws `no indicatorControl registered`, since it is a
script indicator, and the dialog's Add is walled); Put/Call Ratio's coin and
the Implied Volatility and Skew Deribit pins follow a symbol switch only
onto BTC or ETH (`8437179436`); pane failure and timeout texts are
translated (`a1d94cfa5d`). Before that, driven 2026-11-27 on `a79bf68710` (`origin/main`,
78 commits past `1d1a3e1410`), lane `18109`, a no-session lane: `/` opened the
Indicators window with no wall (`See all 168`, `Couldn't load all official
indicators` with the backend down), an `RSI` search listed eight registry
rows that all kept `Add` with Shift held, and the RSI `Add` raised `Verify
your email to unlock Technical Indicators` with `Indicators 1/3` unchanged
(see `ind-shift-all`). Source read the same night, not driven (signed-in or
walled): an indicator's `No older history here` chip (`9454952ad7`), a
refused script naming the chart size it needs (`Needs {interval} or finer`,
`36e74c618f`), the Timeframe menu offering what the run accepts
(`f44891f5f0`), a finer pinned interval drawing on a bigger chart
(`0c83ab16eb`), the FRVP's `Volume by price is not available for this
period` (`8c319c490e`), a private package with no `Package page` door
(`739d74fa47`) and wrun rows recomputed after a wake heal (`3499a34f03`).
Before that, source read 2026-11-26 on `1d1a3e1410`
(`origin/main`, 76 commits past `ec531568de`), not driven (a guest's Add is
walled and the guest's VWAP is not a wrun, so no guest overlay reaches
these): **a volume-reading script on a market with no volume now draws
over volume 0 instead of pausing** (`5b11ef557e`), and its note ends `it
reads volume 0 on every candle` (`e1b5ee0eea`; the chart candles' volume is
a non-blocking input, so the row is never greyed); a typed Big Trades size
is a stored `typed: true` mark on the row's `scriptInputs`, set on commit
and cleared by reset, so a size typed equal to the default stays yours and
follows the chart across candle sizes (`00304d5f4e`, `e5998b2417`,
`4438311a1b`); the Order Book Heatmap runs at seven custom sizes on crypto
and CME and the six volume profiles at custom sizes on CME and US stock
sessions, while a refused candle-derived indicator holds no rows at a
custom size (`3cacf4483d`, `e3aacfcdd0`, `6141fce90d`); a TPO row draws on
the trades it holds (`7195312214`); the legend no longer crashes on a
multi-venue row (`8807d871ac`). This entry was last DRIVEN on 2026-11-25 against
product tree `ec531568de` (`origin/main`, 142 commits past `8cd7ad448e`),
lane `18107`, a guest JWT: **a bare `/` on the chart opened the Indicators
window with no sign-in card** (`b768f620ad`; `indicator-panel-v2`, then the
store landing with `See all 245`, `guestLoginFeatureId` `null`); `See all`
drew 25 rows in a 19761 px `indicator-list-scroll` box (the list is
virtualized, so a row count is never the total); the Paid tab's first ten
`indicator-name-*` rows were unchanged after a scroll to the end
(`b384724346`); VWAP mounted at boot. The `Draw by holding` sheet ate the
first `/` until `Escape`. Not driven: a list asking its next page only after
a scroll (`e607b41f8f`), a volume-reading script on a market with no volume
(`0cfe7c8874`), and the FRVP box's restore (`e071430e15`). Before that, this
entry was last DRIVEN on 2026-11-24 against
product tree `8cd7ad448e` (`origin/main`, 269 commits past `92f4a841ef`),
lane `18106`, a guest JWT: the Indicators dialog's store landing (the
Official shelf's `indicator-store-see-all-official-btn` read `See all
181`), VWAP mounting at boot (`Indicators 1/3` on the warm reload), and the
new candles-hidden chip from the main row's eye with its `Show` (see
`ind-candles-hidden`). Source only that night: the legend fold now folds
the price pane's rows only (`4113a74816`), and a stalled script Indicator's
debug row names what its run waits on (`07d6569e88`). Before that, last
DRIVEN on 2026-11-21 against
product tree `92f4a841ef` (`origin/main`, 103 commits past `7c937b0a1f`), lane `18104`, a guest JWT with the backend answering
(the catalog served: the Official shelf read `See all 245`): a crypto spot
pair's refusal of Open Interest, Open Interest Profile and Net Longs &
Shorts on the picker row and at a fresh add, the sweep on a perp to spot
switch and the hide lifting on the way back (see Gotchas; the 2026-11-19
possible gap is fixed by `03845577ee`), Net Longs & Shorts refitting its
pane after a Unit change (see `ind-net-longs`), `Escape` closing a legend
row's `More` menu (see `ind-legend-row`), and the stop loss Ask tile shown
on a Hyperliquid perp and absent on a Binance perp (see `ind-ask-tiles`).
Not driven tonight, source only: a removed row put back by Undo under a
refusing mode (`eceb795bf5`), Big Trades' Whale lifted over a typed Min
(`cf9dbea566`), a profile price on a row edge (`3ca130591e`) and script
feeds at custom sizes (`ed79f240c9`, `3d85243e66`). Before that, last
DRIVEN on 2026-11-20 against
product tree `7c937b0a1f` (`origin/main`, 82 commits past `413f86e5af`), lane
`18104`, a no-session lane with the backend unreachable (no catalog, every
Add walled by the verify-email card): the legend row's buttons shown only
under the pointer and its `More` menu (see `ind-legend-row`), the settings
number field as a typed text field (see `ind-number-field`), the dialog's
look with no catalog and its Ask tiles on a spot chart, a Binance perp and a
Hyperliquid perp (see `ind-ask-tiles`). Not driven tonight, source only: Big
Trades' ranked default and Whale lift, Skew and Put/Call Ratio on stock and
CME charts, a coarser indicator Timeframe on stock, forex and index charts,
the session profile's roll at the open, CME dollar figures at the point
value, and the small-chart buttons under `pane-sides` (see the README
inventory). Before that, last DRIVEN on 2026-11-19 against
product tree `413f86e5af` (`origin/main`, 184 commits past `cff04f9a01`), lane
`18103`, a guest JWT with the backend answering: the slot card at `2/3` with
no rows (see `ind-limit`), the dialog's `big trades` search, the pane-sides
legend menu and a guest's move of a pane to the right under the dev override
(see `ind-pane-sides`), and a spot-gated Net Longs & Shorts that kept its
gate on a perp (see Gotchas). Before that, last DRIVEN on 2026-11-18 against
product tree `cff04f9a01` (`origin/main`, 79 commits past `60b7e6b190`), lane `18103`, a guest JWT on the
internal gateway: a programmatic `TIME_PRICE_OPPORTUNITY` (11 rows,
`Indicators 2/3`) through a Dark flip, its `Block shape` term card, its typed
number fields and its hover card under a chart menu (see the TPO bullets), a
bare `addIndicator('BIG_TRADES')` refused, and the dialog's `big trades`
search (`indicator-name-big-trades-official-big-trades` first) whose Add
raised `indicators`. Before that, last DRIVEN on 2026-11-17 against
product tree `60b7e6b190` (`origin/main`, 60 commits past `6bfc742bc8`),
lane `18103`, a no-session lane on the internal gateway (the backend
unreachable; see the README's Baseline preconditions): a programmatic
`TIME_PRICE_OPPORTUNITY` (12 rows, `Indicators 2/3`) whose Profile tab kept
`Thickness` with the POC off while the Volume POC drew (see the TPO bullet),
then removed with `legends.closeBtn`; the dialog on the unreachable catalog
(`Couldn't load all official indicators`, a fallback list) and a `big
trades` row whose Add raised `Verify your email to unlock Technical
Indicators`, so Big Trades `0.13.0` was not mounted. Before that, last
DRIVEN on 2026-11-16 against
product tree `6bfc742bc8` (`origin/main`, 187 commits past `c7d4eccfac`), lane
`18103`, a guest-JWT lane on the internal gateway: hovering `tb-indicators-btn`
showed the slot card (see `ind-limit`), a `net longs` fill listed
`indicator-name-net-longs-shorts-official-open-interest-positions` and its row
Add raised the `indicators` wall, a programmatic `OPEN_INTEREST_POSITIONS`
drew (see `ind-net-longs`), and traders' words found official rows (see
`ind-trader-names`). Pivot Points Standard is `v0.1.6` on this tree
(`f16f0b44f3`, labels kept inside the plot; source: the search fill did not
land, so the detail was not read). Before that, last DRIVEN on 2026-11-14 against
product tree `c7d4eccfac` (`origin/main`, 62 commits past `963af59de1`),
lane `18103`, a guest-JWT lane with the v2 gateway pointed at the public `wss://api.chart.ore.openmarket.xyz/v2/` (see the README's Baseline preconditions): a `pivot points` fill listed
`indicator-name-pivot-points-standard-official-pivot-points`, whose detail
read `v0.1.5` (`ab701ff15c`: Quarterly and Yearly levels read the right
period), and its `Add to chart` raised the `indicators` wall with the counter
still `Indicators 1/3`. Before that, last DRIVEN on 2026-11-13 against
product tree `963af59de1` (`origin/main`, 87 commits past `74ccd3cdcc`), lane
`18103`, a guest-JWT lane: `tb-indicators-btn` opened `indicator-panel-v2`,
an `RSI` fill listed
`official-indicator-add-official-indicator-relative-strength-index-rsi-official-rsi-btn`
first, and its click raised `indicators` (`Technical Indicators`) with the
overlay count unchanged. The FRVP's new Dynamic Profile settings are mapped
in the drawing tools guide (`dt-frvp`), since the FRVP is drawn as a box. Before
that, last DRIVEN on 2026-11-12 against product tree `74ccd3cdcc`
(`origin/main`, 113 commits past `c2c02b7b42`), lane `18103`, a guest-JWT
lane: a `TPO` search (`Official 2`, TPO and Agg. TPO) whose `Add to chart`
raised the `indicators` wall (`Technical Indicators`), and a programmatic
`TIME_PRICE_OPPORTUNITY` (21 rows, `Indicators 2/3`) removed through
`legends.closeBtn` back to `Indicators 1/3`. Before that, last DRIVEN on 2026-11-10 against
product tree `c2c02b7b42` (`origin/main`, 60 commits past `32dd0c6354`), lane
`18103`, a guest-JWT lane: the dialog's guest strip (still `popular, trending,
new, paid`, no Favorites tab), an `rsi` search (`Community 13`), and the
community package `RSI + Divergence [SolAtlas]`'s pane star raising the
`indicators` wall (see `ind-favorites`). Before that, last DRIVEN on 2026-11-09 against
product tree `32dd0c6354` (`origin/main`, 60 commits past `943281a2eb`), lane
`18103`, a guest-JWT lane: a programmatic `ORDERBOOK_PROFILE` on BINANCE.F
BTCUSDT and its new `Grouping mode` (see `ind-ob-grouping`), and the settings
search's three `Escape` steps on a `SESSION_VOLUME_PROFILE`. Before that, last
DRIVEN on 2026-11-08 against
product tree `943281a2eb` (`origin/main`, 59 commits past `dced88e06a`), lane
`18103`, a guest-JWT lane on the remote dev backend: an `Open Interest` search
(`Official 8`, `Community 2`) whose row Add raised the `indicators` wall, a
programmatic `OPEN_INTEREST` on BINANCE.F BTCUSDT (357 rows, `Indicators
2/3`), its settings card's `Plot type` switched from Candles to Line through
the new ComboBox (see `ind-oi-plot`), and the system-origin remove back to
`Indicators 1/3`. Not driven: the CVD flow dominance grey bar and the wrun
`has nothing to draw` note (see Gotchas). Before that, DRIVEN on 2026-11-07 against
product tree `dced88e06a` (`origin/main`, 81 commits past `8bcd72f8f5`), lane
`18103`, a guest-JWT lane on the remote dev backend: an `rsi` search
(`Official 4`, `Community 12`). Since `d02874f2a8` every wrun indicator runs
on US equities, NASDAQ tapes included, and an app-layer overlay such as the
stock Tape's `Dark pool prints` gets no window door and no gear or close in
its legend (source). Before that, DRIVEN on 2026-11-06 against
product tree `8bcd72f8f5` (`origin/main`, 119 commits past `87a325f4ab`), lane
`18103`, a guest-JWT lane on the remote dev backend. Driven that day: an `rsi`
search (`Official 4`, `Community 12`) whose `Add to chart` raised the sign-in
card (the add stopped at the wall, counter still `Indicators 1/3`), and on
COINBASE BTC-USD `15m` a programmatic `SESSION_VOLUME_PROFILE` whose docked
card read `Session Daily` and carried the new in-place settings search (see
`ind-settings-search` and `ind-session-default`). Before that, DRIVEN on 2026-11-05 against
product tree `87a325f4ab` (`origin/main`, 123 commits past `8436920004`),
lane `18103`, a guest-JWT lane on the remote dev backend (`See all 243`
official). Driven that day: an `rsi` search (`Official 4`, `Community 12`)
whose `RSI` row Add raised the `indicators` wall with the words left
unselected (the wall stops the add, so the new select-after-add was not
reached), programmatic `BITCOIN_DOMINANCE` (`Indicators 1/3`) and
`TIME_PRICE_OPPORTUNITY` (`Indicators 2/3`) mounts, the TPO settings card's
new `Trading hour` list (see the TPO bullet), and both removed through
`legends.closeBtn`. Not reached: a capped strip picture (every cover the dev
backend served was a 112 x 112 square). Before that, DRIVEN on 2026-11-04 against
product tree `8436920004` (`origin/main`), lane `18103`, a guest-JWT lane on
the remote dev backend. Driven that day: an `open interest` search (`Official
8`, `Community 2`), programmatic `OPEN_INTEREST`, `FUNDING_RATE` and
`LIQUIDATIONS` mounts on the spot COINBASE BTC-USD pane (gated hidden, see the
spot-pane bullet) beside a visible `AGGREGATED_OPEN_INTEREST`, the counter at
`Indicators 5/3` with the `Plus workspace · locked` strip, a guest's click on
a pane's merge button raising the `indicators` wall with no Plus prompt (see
the pane-merge bullet), and `chartStore.removeIndicator` clearing every
programmatic overlay. Before that, DRIVEN on 2026-11-03 against
product tree `215896e614` (`origin/main`), lane `18103`, a guest-JWT lane whose
`.env.local` proxies to the operator's remote backend. Driven that day: the
dialog at 1440 px as a **split view** (the store card beside
`indicator-pane`, which showed the first shelf card, `Key Levels`, with
`indicator-detail-apply-btn` `Add to chart`, `indicator-detail-favorite-btn`
and `indicator-pane-more-btn`; `See all 193`), the shorthand search `poc`
listing six volume-profile rows, two sentences that never reached the
sentence lane (see the search bullet), the `RSI` row Add raising the `indicators` wall, programmatic
`BITCOIN_DOMINANCE` and `MA_RIBBON` adds (`Indicators 3/3`), the docked
settings card (10 `setting-term` rows, `settings-panel-mode-btn`), the
legend's more menu with eight rows (see the pane-move bullet), and its
`Move to price pane` on the Bitcoin Dominance pane raising the same
`indicators` wall. Before that, DRIVEN on 2026-11-02 against product tree
`a4488341f6` (`origin/main`), lane `18103`, a guest lane with no JWT. Driven: the
store landing (`See all 243`, tabs `popular, trending, new, paid`, three shelf
cards, the Ask block with its hide and show; on BINANCE.F ETHUSDT the three
questions were `footprint, levels, market_structure`, see the Ask bullet), an
`RSI` query (`Official 4`, `Community 12`, the first row
`official-indicator-add-official-indicator-relative-strength-index-rsi-official-rsi-btn`
with `Oscillator 14, close` and an `Add · 1 slot` affordance), that row's Add
raising the `indicators` wall, programmatic `BITCOIN_DOMINANCE` and
`MA_RIBBON` adds (464 rows each, the counter `Indicators 3/3`, the ribbon's
legend `Moving Average Ribbon`), the docked settings card (10 `setting-term`
rows, `settings-templates-trigger` and `-value`, the Float/Dock toggle
`settings-panel-mode-btn`, `overlay-settings-close-btn`), the legend's more
menu (`indicator-menu` with `indicator-menu-{settings,copy,pane-move,show-on,remove}`;
the `-scale` and `-fold` rows were missed that day, see the pane-move bullet),
**the pane move, which is guest-walled**: `indicator-menu-pane-move` (`Move
to new pane`) raised the sign-in wall headed `Technical Indicators` with
`guestLoginFeatureId = "indicators"`, which is why the 2026-11-01 attempt saw
no move; `legends.closeBtn.click()` tearing both overlays down (`Indicators
1/3`); and the `?wrunRef=@om-core/trend-candles` link (URL stripped,
`indicators` wall, the package stashed in `sessionStorage`). Earlier,
2026-11-01 on `120d5d5d32` (`origin/main`, lane `18103`, no JWT). Driven: the
dialog on its store landing (`See all 243`, tabs `popular, trending, new,
paid`, three shelf cards, the Ask block's families `derivatives, order_book,
delta_cvd` and its hide and show), an `RSI` query (`Official 4`, `Community
12`, the first row `official-indicator-add-official-indicator-relative-strength-index-rsi-official-rsi-btn`
with the new plain-words subtitle `Oscillator 14, close`), a guest row Add
raising the `indicators` wall, programmatic `BITCOIN_DOMINANCE` and `MA_RIBBON`
adds (both mounted with 440 rows, the counter read `Indicators 3/3`), the
docked settings card (`settings-panel`, 10 `setting-term` rows, the Float/Dock
toggle `settings-panel-mode-btn`, `overlay-settings-close-btn`), the legend's
visibility and close controls, and a `?wrunRef=@om-core/trend-candles` link
(URL stripped, `indicators` wall, the package stashed). Attempted, not proven:
the pane move (`Move to new pane` was reached once through the legend's more
menu but the ribbon stayed on the price pane; a dispatched `contextmenu` on
the canvas opened no menu). Earlier, 2026-10-29 on `78ec9625d9`
(`origin/main`, lane `18103`, no JWT): the dialog
on its store landing (`See all 241`, tabs `popular, trending, new, paid`) with
the restyled Ask block and its hide and show controls, a programmatic
`BITCOIN_DOMINANCE` add (it mounted, the counter read `2/3`, and its pane drew
367 rows at 1h), and its settings card, whose rows now explain themselves
(`setting-term` labels and a hover card). Earlier, 2026-10-28 on `29c9cda0a2`:
`RSI` listing `Official 4` / `Community 12`, a guest row Add raising the
`indicators` wall, the legend's visibility and close controls, the
`OPEN_INTEREST_PROFILE` `Display` section (`Display mode` reads `Net`), and the
chartless `?wrunRef=` package link, which a guest meets as the `indicators`
wall. The Pine paste offer, the paid and Mine tabs, a real cap REFUSAL (the
dialog path, so a signed-in session), the `Split` display option, the Options
Heatmap's new node-size and ink sliders and its dealer-flow basis (OPRA or CME
options data, and since `e6a40b8063` a Deribit coin chain's live positions
every 5 minutes, signed-in), and the window doors of the built-in options
indicators were not driven.

## Sub-features

- `ind-dialog` the Indicators dialog opens (the ticker-bar button or a bare `/`) and searches.
- `ind-dialog-arrow` after a typed search the top row is drawn as picked, so
  the first ArrowDown moves to the second row, not onto the top one
  (`3b2f5d8b03`).
- `ind-add` an indicator mounts as an overlay.
- `ind-legend` the legend's settings / visibility / close controls work.
  Since `4113a74816` the legend fold folds the price pane's rows only; a
  sub-pane's legend rows stay visible (source).
- `ind-candles-hidden` hiding the candles with the main row's eye puts a
  `Candles hidden` chip on the price pane, with `Show` and a dismiss.
- `ind-legend-row` a legend row shows its buttons only while the pointer is
  on it (or on a lone pane), and keeps them while its `More` menu is open;
  guide, copy, code, fold, pin and add-alert moved into `More`
  (`e19acd9a19`, engine 1329.65).
- `ind-number-field` a number in an indicator's settings is a real text
  field: the first click selects it, long numbers take group marks, `Up`
  and `Down` step it, and there is no drag or wheel (`76c1ff02fe`).
- `ind-ask-tiles` the Indicators dialog's `Ask in your own words` block
  offers question tiles chosen for the chart; the stop loss question is
  offered only where its answer can run (`7c937b0a1f`).
- `ind-catalog` official indicators are listed when the catalog is seeded.
- `ind-limit` the guest cap is enforced. Since `a0bf0ea5b6` hovering
  `tb-indicators-btn` shows `tb-indicators-tip`: `n of 3 slots across your
  charts`, a row of cells, `tb-indicators-tip-used` and
  `tb-indicators-tip-room` (`2 left`, then `Full`). Driven 2026-11-16: `1 of 3
  slots`, `2 left`; at `2/3` the dialog's head read `1 slot left / Some larger
  indicators may no longer fit.` Ultimate's 40 per chart and 80 per workspace
  are signed-in only. Since `52a152326b` the card lists who holds the slots
  (`tb-indicators-tip-rows`, one `tb-indicators-tip-row` per indicator, then
  `tb-indicators-tip-more`, `tb-indicators-tip-no-slot` and the heavy note
  `tb-indicators-tip-foot`), but only when some indicator holds no slot or
  more than one and the rows add up to the count (`slotTipRows` in
  `src/utility/chart/slot-tip-rows.util.ts`). Driven 2026-11-19 with VWAP
  and Net Longs & Shorts: `Indicators 2 of 3 slots 1 left` and no rows. The
  rows themselves need a zero-slot or multi-slot indicator and are not
  driven.
- `ind-pane-sides` with the dark `pane-sides` flag, an indicator's own pane
  moves left, right, above or below the chart from its legend's menu, and a
  pane below takes a Classic or Clean look. Since `9546e1dab8` a layout
  dragged beside a Clean strip or a side chart comes back at its saved
  heights after a reload (a price pane under 0.13 of the stack is lifted
  to 0.13; a restore that still moves the shares logs
  `pane-heights-rescaled`; source, not driven).
- `ind-net-longs` Net Longs & Shorts (`OPEN_INTEREST_POSITIONS`,
  `fa22c19308`) splits open interest by the side that traded at market, perps
  only. A guest's dialog Add raises `indicators`, so mount it with
  `chartStore.addIndicator('OPEN_INTEREST_POSITIONS',{},0)`. Driven
  2026-11-16 on BINANCE.F ETHUSDT 4h: its own pane, 138 rows, legend `Net
  Longs & Shorts New longs … New shorts … Longs closed … Shorts closed …`,
  `Indicators 2/3`; four floating bars per candle about a zero line. The
  `Display` row's `Running total` (two lines) was not driven.
  **The pane refits after a Unit change (`4108f4be57`; driven 2026-11-21
  on BINANCE.F BTCUSDT 15m).** The row's `More` menu, `Settings…`, then
  `indicator-open-interest-positions-currency-segmented` (a ComboBox:
  click its `combo-box-trigger-btn`, then `combo-box-option-USD`). The
  engine's `settings.currency` went `Coin` to `USD`, the pane's `high`
  went from about `1119` to about `68.8M`, and the axis read `75M`, `50M`,
  `25M`, not `75000000.00`. The card's Source tab holds `Pairs`, `Display`
  (`indicator-open-interest-positions-meta.display-segmented`, `Per
  candle`) and `Unit`. On a crypto spot pair the same `addIndicator` is
  now refused with a toast and mounts nothing (see Gotchas).
- `ind-trader-names` the dialog and Super Search find an official indicator by
  the words traders type (`923b75656e`, `src/constants/indicator-names.ts`).
  Driven 2026-11-16: `large lot tracker` listed
  `indicator-name-big-trades-official-big-trades`, and `cvd` listed
  `indicator-name-cvd-official-cumulative-volume-delta` first. **`net
  drift` finds the official Net Flow (`2a95b44953`; driven 2026-11-28 on
  `511ce25e50`, a no-session lane):** filling `indicator-search-bar-input`
  with `net drift` listed `official-indicator-net-flow-openmarket` (`Net
  Flow`, `matched net drift`, `Market data`, `Add`, `1 slot`) under
  `Official` and above a community `Net Drift — OTM LEVELS A` row, even with
  the `Couldn't load all official indicators` banner up. Kit `0.123.6`
  (`be790f1b62`) describes Net Flow as `also called net drift`, adds a
  `Calls minus puts` line and a `0DTE only` setting; those show after an
  add, which is walled (source).
- `ind-settings-search` a long built-in's settings card filters its rows in
  place from a search field.
- `ind-built-bars` since `2fccc35cf0` the Visible Range Volume Profile
  runs on a range chart (plain visible-range scope). Since `98573ceb6a`
  and `5e161cc8cd` a tick chart runs VWAP (not the `Custom` anchor), the
  Visible Range Volume Profile, the Fixed Range tool, Cumulative Volume
  Delta, Volume Delta and Buy/Sell Volume Ratio. Since `5e2b9c8d91` the
  three delta rows draw on CME futures (in contracts, also when the row is
  saved in USD, `fc4fa9a148`) and US stocks as well as on crypto books
  with proven units. A row a tick chart cannot draw keeps its pane, its
  legend row and its settings (`e2b779214c`), reads `Off on a tick chart`
  with `Off on a tick chart. Pick a time interval to use it.` on hover,
  and draws again when the chart can. Since `9f67ad7197` a range chart
  runs a person's own Indicator too, and since `2811b0c3d6` so does a
  tick chart. Since `68dfd1e4db` one table judges both: the bar itself, the
  time facts of its open (`bar_open_sec`, `trade_date`, `session`) and
  closed candles of a coarser interval of the chart's market all run, and
  a tick chart also gives volume by side; `bar_close_sec`, `session_last`
  and every other feed are refused by name (source, 2026-12-25). The
  refusals and handles are in
  [the ticker bar's range and tick charts](./symbol-search-and-ticker-bar.md).
  Since `c1206ac087` an ETF Flows, ETF Premium Rate or ETF Holdings row
  on `This chart` moves to what a fresh add opens when the chart goes to
  a market that is no US listing (a coin, an index future). Source only
  (2026-12-17, `a3d2fa60f4`).
- `ind-store-order` (`f63e630156`) the store's lists follow the order the
  registry gives and no longer draw public usage numbers: an author's hover
  card has no score, an attachment card no fork count. Source only
  (2026-12-17, `a3d2fa60f4`); a check needs a reachable registry.
- `ind-momentum-arrows-line` (`cc6b0e86d4`) on a line chart the `Momentum
  arrows` row is held with `Shown on candle charts only.`
  (`momentum-arrows-line-hint` in Chart settings) and keeps the saved
  choice. Guest recipe: pick Line, open the chart's settings and read the
  hint, go back to candles and expect the row live again. Source only
  (2026-12-17, `a3d2fa60f4`).
- `ind-back-adjust` (`6cbf5a27cf`) on a continuous future (`NQ1!`) with
  the footer's back-adjustment on, every indicator's own price read carries
  the adjustment the candles carry, so a price indicator no longer steps
  away from the candles before a roll
  (`footer-back-adjust-toggle-btn`). Source only (2026-12-16,
  `435636987f`); it needs a CME chart with history across a roll.
- `ind-settings-one-ground` (`0ef5a6db58`) an indicator's settings window,
  floating, draws its rows on the window's own ground
  (`--floating-window-bg`, no card behind the rows, a 1 px hairline
  between rows, rows at least 44 px; `.osd--one-ground` on the dialog
  content only when it hosts an indicator). Docked in Objects it keeps the
  dock's ground; Chart settings, the drawing window and the phone are
  unchanged. On desktop a dimmed row's reason moves into the dotted name's
  card (`role="dialog"`); a touch host keeps the lines under the rows.
  Source only (2026-12-14, `d6a48d4bcd`); a guest can open an RSI's
  settings and read `.osd--one-ground`.
- `ind-session-default` a session volume profile on an intraday chart defaults
  to the Daily session.
- `ind-share-link` a package link opens the Indicators dialog on that package:
  `?indicator=@scope/name`, and since `58903c3f75` also a chartless
  `?wrunRef=@scope/name[@x.y.z]`, which the route rewrites to the share link.
- `ind-ob-grouping` Order Book Profile's `Grouping mode` keeps its bands fixed
  at every zoom, or joins them as you zoom out.
- `ind-oi-plot` Open Interest and Agg. Open Interest draw as Candles (the
  default) or as a Line of the closes, picked from the settings card's
  `Plot type`.

- **`ind-pane-sides` (driven 2026-11-19 on `413f86e5af` under the dev
  override; `de043a4789`, `ae7a5da789`).** The flag is dark: unminted, absent
  and guest read off. On this lane
  `localStorage.setItem('kiyo.flag-overrides','{"pane-sides":true}')` and a
  reload made a guest's `feature-flags` store read `isOn('pane-sides')`
  `true`. Mount Net Longs & Shorts on a perp (BINANCE.F BTCUSDT; on spot it is
  gated hidden, see Gotchas). Hover its legend title
  (`[data-legend-id^=OPEN_INTEREST_POSITIONS] .titan-charts-legend-title-text`)
  so the row's buttons get a box, then click `.titan-charts-legend-more-btn`
  (accessible name `More`) by its coordinates. `indicator-menu` opened with
  `Settings…`, `Copy`, `Move to price pane`, the `place-menu-block`, `Scale`,
  `Show on`, `Fold legend` and `Remove`. The block held `place-map` with
  `place-map-left`, `-top`, `-bottom` and `-right`, and `pane-look-pair` with
  `pane-look-classic` (`aria-checked` true) and `pane-look-clean`.
  `place-map-right` raised no wall for the guest: the pane became a small
  chart in a right-hand column and its settings read `panePlace` `{side:
  right, order: 0}`. With the override, the Release Notes page leads with
  `4.56.0` (see the Super Search guide's `set-notes`). Not driven: the Clean
  look, the `Current period` scope, the greyed scope and display picks, the
  column width grip and the hidden-for-space tag. **Since `d7ba8f37b4` and
  `c8eebcd9e1` (source, not driven)** a small chart shows its two buttons,
  `pane-options-door-<id>` (move) and `pane-options-more-<id>` (`More`),
  while the pointer is anywhere in its pane, not only on its name row, and a
  wheel over a button scrolls the column; the card is `pane-options-popover`.
  Side columns shrink before a side hides (engine contract v 9, source).
  **The one-time hint moves the profile itself (`3da48c22d3`; driven
  2026-11-28 on `511ce25e50` under the same override).** Clear
  `localStorage['kiyo.paneSides.hintSeen']`, reload with the override, and
  mount a profile (`chartStore.addIndicator('VISIBLE_RANGE_VOLUME_PROFILE',
  {}, 0)` mounts on a guest lane). `pane-sides-hint` rose by the price
  axis: `Move VRVP off the candles` / `Give it a column of its own beside
  the chart. Its rows stay level with the prices.`, `pane-sides-hint-left`
  (`Left`), `pane-sides-hint-right` (`Right`), `pane-sides-hint-close` (an
  X; `Got it` is gone) and `Change it later from` with a `VRVP ⋯` chip
  (`pane-sides-hint-mark`), while the VRVP legend row was outlined on the
  chart. `pane-sides-hint-right` set the profile's `panePlace` to `{side:
  right, look: classic, order: 0}`, closed the hint, wrote `hintSeen` `1`
  and raised `VRVP moved to the right` with `Undo`; the `Undo` button put
  it back to `{side: chart}`.
- `ind-shift-all` with Shift held, a row's Add pill reads `Add to all` only
  where the add lands on every chart of a layout with two or more charts (one
  chart always reads `Add` since `d5d7413613`): a native official row or
  a built-in routed to its proven twin (RSI, the moving averages, Volume),
  which mount on every chart as one undo step. Registry packages, community
  scripts, feeds and setup doors keep `Add` (`34904b4ba8`). Every Add lane,
  native official included, is walled for a guest; only the label shows.
  Since `1f3ae80fb2` a result row's Added menu names it too: with Shift
  held, `indicator-add-another-<slug>-btn` reads `Add to all charts`
  instead of `Add another` wherever the pill reads `Add to all`, on an open
  menu too; a package keeps `Add another` (source). The app reads Shift
  from `keydown` and `keyup` on `window`, so `eval "window.dispatchEvent(new
  KeyboardEvent('keydown',{key:'Shift',shiftKey:true}))"` holds it for a drive
  (send the matching `keyup` after). Since `d5d7413613` the next pointer move
  or press without Shift clears that hold (source, 2026-12-29), so read the
  pill before the pointer moves. On 2026-11-28 on `511ce25e50`
  that held Shift left every `rsi` row's pill at `Add` on a one-chart guest
  layout, and the menu needs an added row, which a guest cannot make from
  the dialog: live verification pending.
- `ind-legend-show` an indicator's Plot settings carry `Show indicator name
  in legend` and `Show indicator values in legend`, plus `Show indicator
  settings in legend` where the indicator has arguments; built-in scripts
  get the name switch too; user and community scripts get none. The choice
  is the overlay setting `legendShow`, and a part turned back on is
  written `true`, never dropped (`63978d90d1`).
- `ind-search-held` while an Indicators search waits on the store listing,
  the rows already painted stay, dimmed to half opacity under one status
  line (`Searching` after about 700 ms), and no skeleton paints over typed
  words (`36606be2b5`).
- `ind-wrun-fold-rows` a wrun Indicator's folded settings section shows its
  header only; its rows are created at its first open and stay (hidden)
  when folded again, until a page or filter change (`11635ca8d0`).
- `ind-gpu-shapes` behind the `gpu-shapes` flag, on Chrome with a hardware
  GPU, every script drawing (lines, boxes, labels) draws on the chart's
  WebGL canvas and 2D ink lies over it; a shed script keeps its marks
  (`4c4e68689d`, `7056ee96ba`, `1f151e2f49`, engine `1329.125`). Since
  `c69cba1720` a guest has the flag on (`GUEST_DEFAULT_FLAGS`, read before
  the guest session exists; a remote rate of 0 kills it), so a guest's
  dump should no longer read `source: "flag"`, and SwiftShader still
  stops it at `gpuClass`. Since `d0a07a57b3` Firefox has its own arm,
  `gecko-gpu-shapes` (`kiyo:exp:gecko-gpu-shapes`, next load); a remote
  stop of one arm never reaches the other. Source, 2026-12-08 on
  `5affe8a380`.
- `ind-wrun-panels` one wrun script may draw a dashboard in one cell: a
  `panel_layout` grid with wrapped cells and filled tiles (`448b829081`,
  kit `0.126` or later; source only, no fixture carries one).
- `ind-wrun-dock-select` on a desktop cell at least 480 px wide, a wrun
  Indicator may dock up to four side tables or tile sets (`panel_dock`)
  in a strip at the chart's right edge, and the plot narrows to make room.
  With `panel_select`, a click on a table row moves a pill to that row and
  only that row group's lines draw; the pick is saved on the Indicator's
  settings and never reruns it. A narrower cell, a window cell or the
  phone keeps the table below the candles (`99a972b2e7`, kit `0.130.0`).
- `ind-svp-levels-only` the Session Volume Profile (and its Aggregated twin)
  offers a fifth Display mode, `Levels only` (`Only the POC, VAH and VAL
  lines, no bars`): no bars, the POC drawn as a line, and the `Behind
  candles` and `Hollow bars` rows hidden; Super Search's `Session VP:
  levels only mode` sets every mounted one (`ef04c4bd61`).
- `ind-vwap-seed-case` VWAP and Anchored VWAP name the market in its
  listed case when they read the rows before the first visible bar, so a
  Polymarket or HIP-4 id (case-sensitive) seeds the first period instead
  of starting it from zero sums (`d269552908`, `43b97b4e27`); on a formula
  chart each leg is seeded on its own session (`3d3367f346`, source).
- `ind-venue-hover` the CVD, Funding Rate, Skew and Margin Rates legend
  venue icons name a venue once: a Bybit spot leg hovers as `Bybit`, the
  perp as `Bybit Futures` (`2aec28dc23`). Source only (2026-12-08,
  `5affe8a380`); reachable for a guest only where the add is not walled.
- `ind-reset-colours` on a built-in script (Parabolic SAR, for one), the
  settings Template menu's `Reset to original settings` writes the colours
  a fresh add gets from the theme, and a reload keeps them (`cf4c8d7c2c`,
  `src/utility/chart/indicator-factory-settings.util.ts`). Source only
  (2026-12-09, `e86b5bebe9`); it needs a lane whose official catalog
  serves, so the built-in can be added.
- `ind-gex-lines` the GEX Profile's settings, signed in with options
  data: `Abs GEX levels` (off by default, Metric Net GEX) numbers its
  lines `G1` down and skips the Call wall and Put wall strikes while
  those lines show; a numbered strike on another key level joins that
  level's name (`Top ★ · G1`), draws no line and does not count toward
  `Abs GEX count` (1 to 10, default 5) (`e86b5bebe9`, `4ce0cca51c`).
  `Expected move` and `1σ range` (both off by default) draw `Move high`
  and `Move low` solid and `1σ high` and `1σ low` dashed around the
  prior close (`e52641f1f7`). `Label background` (on by default) shows
  while `Level labels` is `Words`; off, a level's name draws with no box
  (`e60682ff3c`). The board keeps the newest answer and prices it again
  when the candles land, so a 1d chart no longer waits a day for its
  lines (`61aad924c4`). Sources: `src/indicators/controls/options-gex/OptionsGexSettings.vue`,
  `src/utility/indicators/options-gex.util.ts`. Source only (2026-12-09).
- `ind-slow-pause-draw-all` on the legend card of a script the chart
  paused for being slow (`legend-diagnostic-card`, `Paused by the
  chart`), ticking `Always draw everything`
  (`legend-diagnostic-card-draw-everything`) resumes the script and
  closes the card (`0b27f01bd9`,
  `src/utility/chart/kscript-perf-shed.util.ts`). Since engine
  `1329.165` an indicator pane zoomed by hand keeps its picture when its
  values re-base on a tab flip, a rerun or a history load
  (`cf0d2b10bd`). Source only (2026-12-09); both need a script the chart
  can pause or re-base, so no simple guest recipe.
- `ind-legend-row-mode-gate` (`a0f6a6a5ff`) a hidden indicator keeps its
  legend row, with its eye, when a mode gate sets and lifts (a CME chart
  moved to a seconds interval and back, or a perpetual to a spot pair and
  back); before it the row went missing and the indicator could not be
  shown again (`src/utility/chart/chart-mode.util.ts`,
  `restoreIndicatorFromMode`). Source only (2026-12-10, `bf129a8550`);
  reachable for a guest: hide Volume or VWAP with its legend eye, switch to
  a mode that gates it off, switch back, and assert the row and its eye
  are still there.

- `ind-settings-only-what-applies` four settings cards list only choices
  that do something. Aggregated CVD's `Anchor period` has one choice that
  restarts on every bar: on 4h it reads `Continuous`, `4 hours`, `1 day`,
  `1 week`, `1 month`, `1 year`, with no `1 hour` (`5222566c4f`). Margin
  Rates shows a VIP level only for a selected source
  (`indicator-margin-rates-binance-vip-level-term`,
  `indicator-margin-rates-bybit-vip-level-term`), and hides
  `Advanced settings` with neither (`dd5e63e520`). ETF Premium Rate has
  `Asset` and no `Coin` dropdown (`685c5147ec`). Sector Volume's Spot reads
  Binance, Bybit and OKX, and every row reads exactly the exchanges its
  icons under `indicator-sector-volume-asset-type-term` show (`265fe2a164`,
  `4ed7d2908a`). Source only (2026-12-22, `38b24349f1`). Recipe: add each
  one, open its settings, and read the lists.
- `ind-history-wait` (`f8c62fa04d`) a TypeScript Indicator already drawn
  waits at most 5 s for the candles before the view, then runs again, so
  its live line does not freeze behind a slow history read. A long average
  can shift slightly when that history lands. Source only (2026-12-24); no
  simple hand check, it needs a slow history read.
- `ind-private-layout` (`b234bd4594`) signed in, a layout published as
  Private may hold an indicator only some people can use; a retired kScript
  row still blocks it. Switching that layout to Public checks it first.
  Source only (2026-12-24, `src/components/dialogs/LayoutPublishDialog.vue`).

- `ind-feed-slots` (`677581cb0c`, `4c4ebbe65f`) a TypeScript Indicator is
  charged only for the data feeds its settings switch on. In its settings a
  feed's mark (`wrun-feed-<name>-btn`) is named `Loads data, counted in your
  slots` or `Loads data when switched on`, and its card
  (`wrun-feed-<name>-card`) says how many slots it uses. With no slot free,
  switching one on opens Make room. Source only (2026-12-25, `27d9246f9e`),
  `src/indicators/controls/technical-script/inputs/WrunFeedMark.vue`. Needs
  an Indicator with a feed behind a switch.
- `ind-settings-rows` (`c6181b9add`) script settings can share one line
  (`wrun-pair-<row>`) and a section can leave with its switch
  (`wrun-section-<slug>`). Source only (2026-12-25, `27d9246f9e`),
  `src/indicators/controls/technical-script/inputs/WrunLayoutPanel.vue`.
  Dev-build recipe, signed out: `?wrunDev=1`,
  `__wrunDev.add('shared-rows-tour')`, open its settings, read
  `wrun-pair-average`, turn on `Smooth the average`, pick `Adaptive`, expect
  one more section.
- `ind-feedback` (`86ccec308c`) a community package's page has `Give
  feedback` (`indicator-page-feedback-btn`) and `Report indicator`
  (`indicator-page-report-btn`); a guest's press raises the sign-in. A row
  or page may carry one public label such as `Often favorited`
  (`indicator-signal-<slug>`, `indicator-page-signal`). Both forms send for
  real, so a check stops before Send. Source only (2026-12-25,
  `27d9246f9e`),
  `src/components/dialogs/indicator-dialog-v2/IndicatorDetailPanel.vue`.
  Needs the registry.
- `ind-author-stats` (`86ccec308c`) signed in as the author of a published
  Indicator, `Indicator stats` in the account menu
  (`profile-indicator-stats`), in Super Search and on own rows
  (`indicator-stats-<slug>`) opens private numbers and readers' feedback in
  two tabs (`indicator-author-tab-<stats|feedback>`, title
  `indicator-author-title`). Rebuilt in `5a2a6c613b`: Stats
  (`indicator-author-report`) leads with everyone who has ever used it
  (`indicator-author-count`, `people have used it`; before `dfc4b727f2` it was
  the last seven days) and `+n today` (`indicator-author-fresh`), then that
  running total as a line (`indicator-author-plot`; hover a day to read it),
  three figures (`last 7 days`, `favorites`, `came back`; a dash means not
  recorded) and `Latest feedback` (`indicator-author-latest`). With nobody yet
  it offers Copy link (`indicator-author-copy`). The `...` menu
  (`indicator-author-more`) holds `View in library` and `Weekly update`.
  Feedback is a list (`indicator-feedback-inbox`) filtered by
  `indicator-feedback-filter-<option>`, and a row opens its conversation
  (`indicator-author-conversation`). The account's own Official Indicators
  show Stats too (`f2b4f16f13`). Source only (2026-12-28, `51adabb614`),
  `src/components/dialogs/indicator-dialog-v2/author/IndicatorAuthorScreens.vue`.
  Read only: a reply reaches a real person.
- `ind-table-looks` (`0e1b514b61`) a script can style a whole table with one
  word: `clear`, `ladder`, `heat` or `profile`. A table that names none now
  draws as Clear, so an older script's table looks different with no edit.
  Source only (2026-12-26, `66d0505d53`),
  `packages/wrun-chart-host/src/utility/wrun/wrun-named-table-look.util.ts`.
  Needs an Indicator that draws a table; the canvas needs a screenshot.

- `ind-show-on-exact` (`b32576f9e6`) an indicator's `Show on` list takes
  custom intervals, and `Only 2h` means 2h alone; before, it also showed on
  1h. The legend's More menu has `indicator-menu-show-on` with
  `indicator-menu-show-on-only`; the settings card has
  `indicator-visibility-section`. The built-in Volume row has no `Show on`,
  and a list saved before keeps its old reach until it is edited. Source only (2026-12-27, `9ba696da18`),
  `src/components/objects/tool-interval-visibility.util.ts`. Guest recipe:
  add VWAP on 2h, pick `Only 2h`, switch to 1h and expect it hidden, then
  back to 2h and expect it shown.
- `ind-template-row-size` (`df8b539054`) a settings template with a row size
  draws its rows at that size on the chart it lands on; before, the number
  could change over the old rows. Source only (2026-12-27, `9ba696da18`),
  `src/utility/chart/profile-row-size-stamp.util.ts`. Footprint needs a
  signed-in session; the other profiles were not checked for a guest.
- `ind-legend-quiet-value` (`82b076218c`, engine `1329.243`) a script's
  legend shows its values with no pointer on the chart, on a quiet or closed
  market too. Source only, from `docs/features/chart/legend-content.md`
  (2026-12-27; the engine was not read). Guest recipe: open a stock out of
  hours, add a script, keep the pointer off the chart, read the legend.
- `ind-pane-height` (`cad8840307`, engine `1329.236`) a new lower pane takes
  its height from the price pane first, which keeps a quarter; from the
  seventh pane on, none opens under a tenth of the chart. Source only, from
  `docs/features/ui/pane-expand.md` (2026-12-27). Guest recipe: add two lower
  indicators and compare the pane heights.
- `ind-script-corrections` three script fixes with no handle: marks from a
  first short run leave when the full run takes them back (`9ba696da18`), a
  settings edit no longer draws a hidden part as a thick line
  (`24796e94b5`), and a stuck or double-counted footprint column on a US
  stock's Trades chart is repaired (`88f4aa3b0f`, `c07352083f`). Source only
  (2026-12-27); the footprint part is from the commit messages.
- `ind-pane-order` (`c924d7e28d`, `02d1b41126`) after a reload lower panes
  come back in the order they were added, and a script's own panes stay where
  the pane arrows put them. Source only (2026-12-28, `51adabb614`), read from
  `docs/features/chart/rowless-pane-heights.md`. Needs a chart that is saved:
  add two lower Indicators, move one, reload, compare the order.
- `ind-search-exact` (`a239c7abdb`) in the Indicators search, a community
  Indicator typed by its exact name is the first Community row, and near
  misses come after. Source only (2026-12-28, `51adabb614`), `src/composables/chart/useIndicatorCatalogV2.ts`.
  Needs the registry.
- `ind-official-language` (`6db999e8ae`) official Indicators' descriptions
  follow the chosen language; their names stay English. Source only (2026-12-28, `51adabb614`),
  `src/utility/wrun/official-description.util.ts`. Recipe: change the
  language, open an official Indicator's page, read the description.
- `ind-retry-download` (`f7ea03186e`) `Retry` on an Indicator whose package
  never downloaded now loads it; before, nothing happened. Source only (2026-12-28, `51adabb614`),
  `src/utility/wrun/wrun-user-rerun.util.ts`. Block the package request, load
  a chart that has a community Indicator, unblock, press `Retry`.
- `ind-legend-saved-colour` (`1ef9adfac6`) after a reload in a gradient theme
  on a light chart, VWAP's legend value keeps a readable colour instead of
  white. Source only (2026-12-28, `51adabb614`), `src/utility/chart/saved-gradient.util.ts`.
- `ind-alert-now` (`f62b1ac493`) with the chart moved back in time, the alert
  suggestions no longer show an old value as `now <value>`. Source only (2026-12-28, `51adabb614`),
  `src/utility/alert/sentence/chart-lines.ts`. Needs a signed-in session.
- `ind-footprint-built-bars` (`a63cfa4202`, `644b804a54`) in the footprint
  settings on a range or tick chart, `Auto` row size shows no tick count and
  the Session hours row is hidden. Cluster search is off there:
  `footprint-open-cluster-search` is disabled and `chart-ctx-cluster-search`
  is greyed, with the reason in the title. Source only (2026-12-29,
  `93419404a9`),
  `src/indicators/controls/volume-footprint/VolumeFootprintSettings.vue`.
  Needs a signed-in session. `Split rows by` still shows, though the engine
  side turns it off on these charts: check whether it does anything.
- `ind-theme-default-colours` (`6cca641010`) VWAP's rising and falling colours
  and the footprint's unfinished auction marker follow the theme after a
  switch and a reload. A colour you picked stays. Source only (2026-12-29,
  `93419404a9`), `src/composables/chart/useChartTheme.ts`. Add VWAP, switch
  between Dark and Light, reload, and compare.
- `ind-pane-dblclick-hidden-drawing` (`861b32398b`) a double-click on an empty
  spot of a lower pane expands the pane, and no longer opens the settings of a
  drawing that is out of view. Read from the product doc
  `docs/features/ui/pane-expand.md` (2026-12-29); the fix is in the engine.
  Signed-out recipe: draw on the chart, scroll the drawing away, double-click
  the lower pane.
- `ind-liq-venues` (`c45917baa3`) the `Liquidation markers` switch shows only
  on venues that report liquidations: not on spot, BitMEX, Kraken futures or
  Variational. Source only (2026-12-29, `93419404a9`),
  `src/utility/chart/liquidation-markers-settings.util.ts`.
- `ind-tabs-still` (`d5d7413613`) the tabs of the Indicators dialog appear
  together, so none arrives late and moves the others. Source only
  (2026-12-29, `93419404a9`),
  `src/composables/chart/useIndicatorCatalogV2.ts`.

## How to get to it (user POV)

- Click `Indicators` in the ticker bar, search, and pick one.
- The mounted overlay's legend sits at the top-left of its pane.
- Open a package link someone shared (`?indicator=@scope/name`, or a chartless
  `?wrunRef=@scope/name`); a guest is asked to sign in first.

## Driving it with control-kiyotaka

Preconditions:

- Baseline from [chart boot](./chart-boot-and-data-plane.md), guest modal dismissed.

- **Open the dialog.** Run
  `./control-kiyotaka browser find role button click --name "Indicators" --exact`,
  then `./control-kiyotaka browser snapshot -i -c`. The dialog carries
  `textbox "Search official indicators"` and
  `textbox "Add a package by exact name (@scope/name)"`. It is a `.dialog-style`
  overlay, **not** a `.q-dialog`.
  **Current handles, driven 2026-10-27 on `7290d33d10`.** The root is
  `indicator-panel-v2` and the search field is `indicator-search-bar-input`
  (`indicator-dialog-skeleton-input` while it loads), not the textboxes named
  above. With no query the dialog opens on a store landing:
  `indicator-store-landing`, an Ask block (`indicator-ask-block`,
  `indicator-ask-question-<topic>`), the official shelf
  (`indicator-store-official-shelf`, `indicator-shelf-card-<slug>`, and
  `indicator-store-see-all-official-btn` reading `See all <n>`) and
  `indicator-store-community`. A query switches to grouped results: group heads
  are `indicator-list-head-<key>` with the count in `indicator-list-head-<key>-count`
  (`official`, `community`), inside `indicator-results-list` /
  `indicator-list-scroll`. `indicator-list-group-count` and
  `indicator-category-chip-technical` are GONE (zero matches live and in source).
  The guest strip showed `popular, trending, new, paid` (again on 2026-11-10).
  A signed-in viewer also gets `indicator-store-tab-favorites`, last in the
  strip and shown even with nothing starred (`46208d6a31`, source); the strip's
  divider sits before Mine, or before Favorites when there is no Mine.
- **The dialog was rebuilt as a "store", and every tab handle this entry used is
  gone.** `indicator-control-bar-tab-indicators-btn`, `-tab-kscript-btn`,
  `-favorites-btn`, `-sort-btn`, `indicator-source-tab-official`/`-community`,
  `indicator-registry-tab-*`, `indicator-tab-discover-btn`/`-all-btn` and
  `indicator-browse-all-btn` have ZERO matches in source. The strip is now
  `indicator-store-tabs` with
  `indicator-store-tab-{popular,trending,new,following,paid,mine,favorites}`, and it hides
  itself when a viewer qualifies for fewer than two tabs. The empty state is
  `indicator-empty-state` / `-action-btn`.

  Handles that survived: `indicator-panel-v2` (root), `indicator-search-bar-input`
  (plus a skeleton twin `indicator-dialog-skeleton-input`),
  `indicator-search-bar-chart-only-btn`, `indicator-list-card-upgrade-btn`, and
  `indicator-catalog-unseeded-notice` — the last now gated on
  `import.meta.env.DEV` alone, so it is a dev-build banner rather than a
  catalog-state signal. Row adds are
  `official-indicator-add-official-indicator-<slug>-btn`; once that indicator
  is on the chart the same pill becomes `indicator-added-<slug>-btn`, which
  opens `indicator-added-menu-<slug>` with `indicator-add-another-<slug>-btn`
  and `indicator-remove-<slug>-btn`, and `indicator-count-<slug>` shows from
  two copies (`IndicatorAddPill.vue`, source). On the detail page and the
  pane, `indicator-detail-apply-btn` is Add (`Add to chart`, driven
  2026-11-03), `indicator-detail-added-btn` is Added, and
  `indicator-detail-add-btn` is now that menu's `Add another` item, not the
  Add button (`IndicatorDetailPanel.vue`); it keeps `Add another` with Shift
  held, since `1f3ae80fb2` relabels the result row's menu only (source).

  **At 1100 px and wider the dialog is a split view (`c6aad32e02`; driven
  2026-11-03 at 1440).** `SPLIT_VIEW_MIN_WIDTH_PX` is `1100`
  (`indicator-split-window.ts`). Beside the store card sits `indicator-pane`,
  which opened on the first shelf card (`Key Levels`) rather than on
  `indicator-pane-empty`. A row or shelf card under the pointer for 150 ms
  (`PANE_REST_MS`) or highlighted by the arrow keys fills the pane instead of
  opening the full page, so a "click a row, then go back" recipe holds only
  below 1100 px. Pane handles, read live: `indicator-pane-page`,
  `indicator-pane-picture` and `-picture-cover`, `indicator-pane-information`
  with `indicator-pane-info-{maker,category,version,updated,price,uses}`,
  `indicator-pane-more` / `-more-title` / `-more-<entryId>` (for example
  `indicator-pane-more-official:OPTIONS_HEATMAP`), and
  `indicator-pane-more-btn`, which opens `indicator-pane-menu` with
  `indicator-pane-door-<share|window|page|source|fork|post|like|people>`
  (source, not opened).

  **`wrun-registry` is no longer a flag at all** — the lane is unconditional and
  `kiyo.flag-overrides` cannot turn it off. Drop any "read the strip, it flipped
  twice" caveat.

- **Pine paste is a separate user path.** A Pine snippet in the search can render
  an `IndicatorPineOffer` above the list, and empty/searching states may offer
  Kata or paste guidance. Verify that affordance separately from ordinary rows.
- **Add through the dialog and assert the engine.** The current seeded guest lane
  added RSI through its official row and increased `window.tc[0].metadata` from
  two to three entries. A direct `chartStore.addIndicator` call is not equivalent
  to a user add: admission depends on caller options, duplicate-family checks, and
  pane budgets, so use the dialog path for user-facing proofs.

  **Use `BITCOIN_DOMINANCE` for a programmatic add.** It is exchange-independent
  (reads CRYPTOCAP `BTC.D`), needs no venue resolution, sets
  `onlySingleInstance = false`, is not row-capped, and returns a single real
  template — so it clears the gate that the old probe keys could never clear. On
  a COINBASE BTC-USD 1h lane no gate between entry and mount applies: the mode is
  `FULL`, a bare call skips the slot gate, and `addIndicator` awaits
  `loadControl` itself, so no dialog warm-up is needed. Pre-check, then add:

  ```js
  // expect COINBASE / 1h / budget null / tc true
  (()=>{const m=chartStore.mergedAllCharts[0].metadata;return JSON.stringify({ex:m.exchange,iv:m.interval,budget:chartStore.paneBudget?.maxIndicators,tc:!!window.tc?.[0]})})()
  ```

  ```js
  (async()=>{const seen=new Set();
   const iv=setInterval(()=>document.querySelectorAll('.q-notification').forEach(n=>seen.add(n.innerText.trim())),50);
   let r,err; try{ r=await chartStore.addIndicator('BITCOIN_DOMINANCE',{},0);}catch(e){err=String(e)}
   await new Promise(x=>setTimeout(x,300)); clearInterval(iv);
   return JSON.stringify({r,err,seen:[...seen],
     mounted:window.tc[0].metadata.some(m=>m.settings?.ovType==='BITCOIN_DOMINANCE')})})()
  ```

  **DRIVEN 2026-10-23 and it works.** On a guest lane at COINBASE BTC-USD 1h the
  call returned the id `BITCOIN_DOMINANCE…` with `mounted:true` in **439ms**, no
  toast and no error. That closes the question four earlier passes got wrong:
  the add path was never broken — those passes probed `ALWAYS_LOAD_TYPES` keys
  that cannot mount. Pre-check first (`COINBASE` / `1h` / `budget:null` /
  `tc:true`), then add.

  **Do not pick an `ALWAYS_LOAD_TYPES` key.**
  That list means "preload this control when a hardcoded panel restores", not
  "addable": `TRADING_TOTAL_LIQUIDITY`'s control returns
  `{side:'offchart', template: []}` and `addIndicator` refuses on
  `Array.isArray(template)`, while `TRADING_TOTAL_VOLUME` returns
  `side:'external'`. Neither can mount through this path, and earlier passes of
  this map spent four runs concluding the bypass was broken because they probed
  exactly those two keys. Use a dialog-addable native key instead —
  `AGGREGATED_FUNDING_RATE`, `AGGREGATED_OPEN_INTEREST`, `BITCOIN_DOMINANCE`.

  Two rules make the next failure readable:

  - **`undefined` is always a refusal.** A successful add returns the overlay id,
    and anything thrown is caught, logged, toasted AND rethrown — so a throw
    reaches your caller as a rejection, and `undefined` is a deliberate early
    return, never a silent success.
  - **A missing toast proves nothing.** Toasts default to 1500ms and the long wait
    happens BEFORE the refusal, so a separate snapshot misses them. Watch for
    notifications while awaiting, in one eval:

    ```js
    (async()=>{const seen=new Set();
      const iv=setInterval(()=>document.querySelectorAll('.q-notification')
        .forEach(n=>seen.add(n.innerText.trim())),50);
      const r=await chartStore.addIndicator('<KEY>',{},0);
      await new Promise(x=>setTimeout(x,300)); clearInterval(iv);
      return JSON.stringify({r,seen:[...seen]})})()
    ```

  Source-derived on `61d1e911cc`; not yet re-driven.

  **Driven 2026-10-12 on tree `1570b59d69` (the desktop parity sweep's `ind-add`, same result in both hosts):**
  `await chartStore.addIndicator('TRADING_TOTAL_VOLUME', {}, 0)`, with `chartStore` read from
  `document.querySelector('#tc-container-0').__vueParentComponent.setupState`, mounted `TRADING_TOTAL_VOLUME` into
  `window.tc[0].metadata` and then rejected with `TypeError: Cannot read properties of undefined (reading 'find')`. On
  that tree the key does mount through this path, and the throw reaches the caller instead of being caught and
  toasted. Read `metadata` for the mount and report the rejection as its own finding.
- **Confirm it mounted.** Run
  `./control-kiyotaka browser eval "(()=>JSON.stringify(window.tc[0].metadata.map(m=>m.settings?.ovType ?? m.overlayType ?? m.type)))()"`.
  Keep the `overlayType` rung: on an overlay row `type` is the SIDE
  (`onchart` / `offchart`), not an indicator key, so a bare `?? m.type` prints
  placeholders that read like overlays.
  The new key is in the array — that is the assertion, not the legend text.
- **`ind-candles-hidden` (`c268d045f3`, `b94800d715`; driven 2026-11-24 on
  `8cd7ad448e`, COINBASE BTC-USD 1h, a guest JWT).** Move the pointer onto
  the price row (the OHLC line, `mouse move 200 144` at 1440x900) until the
  first `.titan-charts-legend-eye-btn` computes `visibility: visible`, then
  click it by its own coordinates (the Main row's
  `.titan-charts-legend-title-text` measured 0 by 0, so a hover on it does
  nothing). The chip `[data-testid=candles-hidden-cue]` (`role=group`,
  `data-wording` `candle`) appeared at the top of the price pane reading
  `Candles hidden` with `candles-hidden-cue-show` (`Show`) and
  `candles-hidden-cue-dismiss` (`aria-label` `Dismiss`), and
  `$pinia._s.get('chart').mergedAllCharts[0].metadata.isMainHidden` read
  `true`. `find testid candles-hidden-cue-show click` drew the candles
  again, removed the chip and set `isMainHidden` `false`. Source only: other
  chart types read `Bars hidden`, `Line hidden` or `Price hidden`, and a
  dismissed chip stays away until the candles are shown and hidden again.
- **`ind-legend-row` (`e19acd9a19`, `48ca667bbe`, `3bdbb07b7b`; driven
  2026-11-20 on `7c937b0a1f`, COINBASE BTC-USD 1h with VWAP).** Each row's
  buttons live in `.titan-charts-legend-control-pane`. At rest all three
  panes (Main, Vol, VWAP) computed `visibility: hidden`, `opacity: 0`. Tag
  the row's `.titan-charts-legend-title-text` and `browser hover` it: the
  VWAP pane computed `visible` and held four shown buttons,
  `.titan-charts-legend-eye-btn` (`data-tooltip` `Hide`), an unclassed gear
  (`data-tooltip` `Settings`), `.titan-charts-legend-close-btn` (`Remove
  indicator`) and `.titan-charts-legend-more-btn` (`aria-label` `More`). The
  fifth, Move to, needs the dark `pane-sides` flag and was absent. Main
  showed Hide and Settings only; Vol showed Hide, Remove and More. On this
  three-row price pane the pointer elsewhere in the pane (`mouse move 900
  450`) left the VWAP pane `hidden`: the whole-pane rule is for a lone pane
  (source). A click on the `More` button opened `indicator-menu` with
  `indicator-menu-settings` (`Settings…`), `-copy` (`Copy VWAP`),
  `-pane-move` (`Move to new pane`), `-show-on` and `-remove` (`Remove
  VWAP`), and the button read `aria-expanded="true"`; with the pointer moved
  to the ticker bar the row stayed `visible` while the menu was open.
  `Escape` did not close the menu on this drive; a click on the plot did.
  **`Escape` closes it since `fa03fc2b92` (driven 2026-11-21 on
  `92f4a841ef`):** on the Net Longs & Shorts row the menu listed
  `indicator-menu-settings`, `-copy`, `-pane-move` (`Move to price pane`),
  `-scale`, `-show-on`, `-fold` (`Fold legend`) and `-remove`, and one
  `Escape` left no `indicator-menu` in the DOM. The same fix covers the
  merged-pane menu, the signal dropdown and the pane options door
  (source).
  Not driven: the armed alert mark on the row (an alarm clock since
  `173ed52be2`), the Guide and Code rows of a
  script-backed row, and the menu's alert row (`indicator-menu-alert`).
- **`ind-number-field` (`76c1ff02fe`; driven 2026-11-20).** Open VWAP's
  settings from the row's gear. The fields are `.scrub-number` wrappers
  (`indicator-vwap-momentumLength-number`) holding an
  `input.scrub-number__input` with `data-testid="scrub-number-input"`,
  `type="text"` and `data-typed-number="own"`; they read `9` and `2`. A
  first click selected the whole value. Typing `12345` showed `12,345` while
  the engine still read `9`; `Enter` committed and clamped to the row's
  maximum (`500`, `settings.momentumLength` `500`). `ArrowDown` stepped to
  `499`. A second click in a focused field places the caret, so more typing
  appends: reopen the dialog, click once and type to replace the value (`9`
  and `Enter` restored it). Not driven: `10k`, `5m` and `1e-6` on a row with
  room for them, a pasted `$1,000,000`, and that a drag no longer scrubs.
- **`ind-ask-tiles` (`7c937b0a1f`; driven 2026-11-20, partial).** The block
  is `indicator-ask-block` with `indicator-ask-promise`,
  `indicator-ask-hide-btn` and tiles `indicator-ask-question-<family>`. On
  COINBASE BTC-USD no tile had drawn 0.8 s after the open (not read again
  later). On BINANCE.F ETHUSDT, 2.5 s after the open, it read
  `delta_cvd` (`Are buyers or sellers more aggressive?`), `volume_profile`
  and `macro_flows` (`Are ETFs buying or selling ETH?`), with no
  `indicator-ask-question-derivatives`. On HYPERLIQUID.F BTC it read
  `footprint`, `levels` and `market_structure`, again with no derivatives
  tile. The stop loss tile (`Where are stop losses piling up?`, answered by
  the Hyperliquid TP/SL heatmap) never showed, so the fix's positive case is
  not proved: this lane had no catalog, and the tiles shown differ per
  chart. Re-drive on a lane whose `doctor` catalog line reads `serves`.
  **The positive case, driven 2026-11-21 on `92f4a841ef` (a guest JWT,
  the catalog serving), about 4 s after the open.** On HYPERLIQUID.F BTC
  the tiles read `indicator-ask-question-derivatives` (`Where are stop
  losses piling up?`, `Derivatives`), `order_book` (`Where are the big
  resting orders?`) and `delta_cvd`. On BINANCE.F BTCUSDT they read
  `delta_cvd`, `volume_profile` (`At what price did the most volume
  trade?`) and `macro_flows` (`Are ETFs buying or selling BTC?`), with no
  derivatives tile. A tile was not clicked.
- **The dialog with no catalog (driven 2026-11-20).** The Official shelf
  read `Couldn't load all official indicators` with `Retry` over skeleton
  tiles, the Community list still listed `Price Action Toolkit`, and 19
  `indicator-name-*` rows were present. `Add to chart` raises the
  verify-email card on a no-session lane.
- **Drive the legend.** Since `e19acd9a19` a DOM click on a row button needs
  the hover first (see `ind-legend-row`); the handles below are `.click()`
  calls on engine objects, and the flags that hide the guide, copy, pin and
  fold glyphs make some of them absent (not re-read 2026-11-20). It is engine-built DOM, not Vue:
  `./control-kiyotaka browser eval "window.tc[0].metadata.find(m=>m.settings?.ovType==='<KEY>').legends.settingsBtn.click()"`.
  Also available: `closeBtn`, `toggleVisibilityBtn`, `loader`, plus `codeBtn`,
  `infoBtn`, `guideBtn`, `alertBtn`, `maximizeBtn`, `moveUpBtn` / `moveDownBtn`,
  `collapseLegendBtn`, `pinToChartBtn` and `mergePaneBtn`. For a deterministic
  spinner state in a layout proof, use
  `window.tc[0].updateLoadState(<metaId>, true)`.
  **Poll after a legend click, never assert straight after it** — a `closeBtn`
  click took several seconds to leave `metadata`, so an immediate re-read reports
  the overlay still mounted and the teardown looks broken.
  **The legend controls are only trustworthy on an overlay the DIALOG added.** On
  an overlay added programmatically, neither `closeBtn.click()` nor a real
  browser click on that button removed it within 25s on an earlier tree, even
  though the button was connected, visible and `shouldShowCloseBtn` was true, so
  prove any legend claim on a dialog-added overlay and do not report a removal
  bug from a programmatic one. To clean up programmatic mounts, call the store
  with the system origin: on 2026-11-04 (`8436920004`)
  `await chartStore.removeIndicator(id, 0, {}, {origin:'system'})` took six
  programmatic overlays (`OPEN_INTEREST`, `FUNDING_RATE`, `LIQUIDATIONS` and
  three `AGGREGATED_*`) out of `metadata` within 4 s, and the counter went
  back to `Indicators 1/3`.
- **Guest cap — driven 2026-10-23, and the counter does NOT stay pinned.** A bare
  `addIndicator` still bypasses ENFORCEMENT: four successive adds all succeeded
  with no toast and no refusal. But the ticker counter tracks every one of them
  and goes visibly over the limit — `1/3` → `2/3` → `3/3` → `4/3` → `5/3`. An
  earlier note here claimed it stayed pinned at `3/3` while `metadata` grew; that
  is wrong. Assert the over-limit reading, not a pinned one. The cap gate only
  runs when the caller passes `opts.recordUndo` or `opts.enforceIndicatorLimit`,
  which the dialog path does and a bare call does not.
- **Legend handles — driven 2026-10-23 and again 2026-10-27.** All fourteen
  documented handles were present on the programmatically added overlay, and
  `legends.closeBtn.click()` removed it cleanly (four overlays torn down in
  sequence, counter falling back to `1/3`). An older warning here said close was
  untrustworthy on a programmatic overlay; that is no longer true. Still poll
  after the click — each teardown took about a second. On 2026-10-27
  `settingsBtn.click()` opened the overlay's settings dialog (`Template`, `Style`,
  `Plot settings`, `Visibility`, `Pane`; `Escape` closes it), and
  `toggleVisibilityBtn.click()` flipped the metadata row's `isHidden` from `false`
  to `true` and back. The legend also exposes `copyBtns`, `moreBtn`,
  `rowActionBtn`, `bylineBtn`, `errorChipBtn`, `seriesChips` and `overflowChip`.
  One legend probe built from a shell variable holding an arrow-function filter
  failed with `SyntaxError: Unexpected token ';'` under `browser eval` (cause not
  isolated); the same probe written with `function` callbacks worked.


- **The settings open as a docked card, not a dialog — driven 2026-10-28.**
  `settingsBtn.click()` now opens a card at the right of the chart
  (`data-testid=settings-panel`, with `indicator-<slug>-settings` inside, for
  example `indicator-open-interest-profile-settings`). The overlay union
  `.q-dialog, .dialog-style, [role=dialog].open` reads `0` while it is open, so
  probe `[data-testid=settings-panel]` instead. Close it with
  `overlay-settings-close-btn`: on 2026-10-29 an `Escape` sent while a
  `setting-term-card` was up left the panel open. Since
  `a3fde686d1` a frame shows on the click while the settings chunk loads, so
  poll for the card's own fields before you assert them.
- **The card's menus are ComboBoxes, not native selects (`18c8a69659`;
  driven 2026-11-08 on `943281a2eb`).** On a programmatic `OPEN_INTEREST` the
  card held no `select` and three `combo-box-trigger-btn` buttons
  (`role=combobox`, `aria-expanded`), reading `USD`, `Candles` and `Symbol`.
  Several share the testid, so pick one by its text or by the row's own
  testid. A click lists `combo-box-option-<value>` rows (`role=option`).
- **`ind-oi-plot`: Open Interest as a line (`254c5ce876`; driven 2026-11-08
  on `943281a2eb`).** Add `OPEN_INTEREST` on a derivative
  (`chartStore.addIndicator('OPEN_INTEREST',{},0)` on BINANCE.F BTCUSDT), open
  its card with `legends.settingsBtn.click()`, click the
  `combo-box-trigger-btn` that reads `Candles` (the `Plot type` row under
  `Display`), then `find testid combo-box-option-spline click` (`Line`; the
  other option is `combo-box-option-candle`). Proof: the overlay's
  `settings.meta.plotType` went from `candle` to `spline` with its 357 rows
  kept, the trigger read `Line`, and the pane redrew as one line. Agg. Open
  Interest carries the same row (source,
  `src/indicators/controls/open-interest/plot-type.ts`).
- **`ind-ob-grouping`: Order Book Profile grouping (`0f3c552e1f`; driven
  2026-11-09 on `32dd0c6354`).** On a derivative, mount
  `await chartStore.addIndicator('ORDERBOOK_PROFILE',{},0)`, open the card with
  `legends.settingsBtn.click()`, and open the `Grouping mode` ComboBox (its
  trigger reads `Dynamic`; pick it by its text, `combo-box-trigger-btn` is
  shared). The menu lists `combo-box-option-dynamic` (`Bands join as you zoom
  out, so values stay readable`) and `combo-box-option-fixed` (`Keeps your
  grouping at every zoom`). `combo-box-option-fixed` wrote `settings.groupingMode`
  `fixed` and the trigger read `Fixed`. Remove with `legends.closeBtn.click()`.
- **`ind-settings-search`: search a built-in's settings in place (driven
  2026-11-06 on `8bcd72f8f5`).** Since `1235632725` and `fb01153fbe` the
  docked card shows a magnifier (`settings-search-btn`, `Search settings`)
  when the overlay is not the main chart, the device is not a phone, it is not
  a script row, and the form owns its own page rail (TPO, footprint) or has
  more than 12 rows. A card of 12 rows or fewer has no magnifier, so the
  10-row `BITCOIN_DOMINANCE` card is a negative. Wrun indicators keep their own
  filter. `Cmd+F` opens the field while the card holds focus. `Escape` takes three
  presses since `ee1fae1b4d`: the first clears the words (the field keeps
  focus and `settings-search-clear-btn` goes), the second leaves the search,
  the third closes the card (driven 2026-11-09 on `32dd0c6354`). On a programmatic
  `SESSION_VOLUME_PROFILE` (62 `.i-overlay-settings-row`) the magnifier came
  about 5 s after the card (poll for it), and `find testid
  settings-search-input fill "wid"` left 6 rows visible (`Session`, `Display`,
  `Bar width 70`, `Level lines`, `Width Default` …), the card carrying
  `data-settings-searching` and `data-search-ready`; hidden rows carry
  `data-search-hidden`. `fill "zzzz"` showed `settings-search-empty`: `No
  settings match “zzzz” Some settings show only when another setting is on.`
  Matching is by word start on the row name, its group head and its option
  names; the match highlight uses the CSS Custom Highlight API, so no DOM span
  marks it.
- **`ind-session-default` (driven 2026-11-06 on `8bcd72f8f5`).** Since
  `13acd4683c` a `SESSION_VOLUME_PROFILE` (and the aggregated one) with no saved
  session type defaults to Daily from `1m` up to below `1d`, and to Targeted
  below `1m` and from `1d` up; Delta, OI and Liquidation profiles keep
  Targeted. Assert the drawn session, not the stored word: on BTC `15m`
  `settings.sessionType` read `null` and `settings.session` `86400000`, and the
  card's Session row read `Session Daily`. The `1d` switch back to Targeted is
  not driven.
- **Every settings row explains itself — driven 2026-10-29.** Since
  `899c3b1af2` a row label is a `setting-term` (`src/components/common/SettingTerm.vue`).
  `BITCOIN_DOMINANCE`'s card carried 10 (`Width`, `Smoothing effect`,
  `Color mode`, `All intervals`, `Axis label`, `Name label`, ...). Hover one
  (`find testid setting-term hover` takes the first) and `setting-term-card`
  opens with the explanation: `Width` read `How thick the line draws, from 1 to
  10. Every line this indicator draws takes the same width.`
  `setting-term-learn-more` shows only when a docs origin is configured (absent
  on the lane) and `setting-term-staff` only for staff (absent). The form's own
  testids are templated: `indicator-<slug>-settings`,
  `-section-<group>`, `-<fieldKey>-row`, `-note-<fieldKey>`, `-<toggle>-toggle`.
  The on and off controls are the app-wide pill since `8b8b211759`:
  `[role=switch][data-testid=on-off-toggle-btn]` read by `aria-checked` (four on
  this card).
- **The Ask block — driven 2026-10-29 and 2026-11-02.** The store landing's
  `indicator-ask-block` carries `indicator-ask-promise` (`Nothing is added
  until you choose`), three `indicator-ask-question-<topic>` buttons and
  `indicator-ask-hide-btn`. Its click left the block with
  `indicator-ask-show-btn` and no questions; the show button brought all three
  back. **The three families rotate.** They read `derivatives, order_book,
  delta_cvd` on 2026-10-29 and 2026-11-01 and `footprint, levels,
  market_structure` on 2026-11-02 (BINANCE.F ETHUSDT): `ASK_QUESTION_FAMILIES`
  in `src/utility/chart/indicator-ask-questions.util.ts` advances by three on
  every open (`ASK_QUESTIONS_SHOWN`), and only families the
  chart's market answers (`askQuestionFits`) are offered, so assert three
  distinct `indicator-ask-question-*` ids, not which three.
- **The dialog remembers its last query (driven 2026-11-02).** A reopen after
  an `RSI` search lands on the results with `RSI` still in
  `indicator-search-bar-input`, so `indicator-store-landing`,
  `indicator-store-see-all-official-btn` and the Ask block are absent. Clear
  the field (`find testid indicator-search-bar-input fill ""`) and the landing
  returns within 2 s. `See all N` is `Math.max(storeShelfCount,
  entries.length)` for the active tab (`IndicatorOfficialShelf.vue`,
  `useIndicatorCatalogV2.ts`), so it is the official rows in that tab, not a
  backend total. The slot count is a caption under the row's Add,
  `indicator-slots-<slug>` (`1 slot`; `0 slots` when it costs none; read
  2026-11-03), and a row's favourite star carries no testid (match it by
  accessible name); the pane's star is `indicator-detail-favorite-btn`.
- **`ind-favorites`: the Favorites tab and stars on community packages
  (`46208d6a31`; the wall driven 2026-11-10 on `c2c02b7b42`).** A community
  (registry) package can now be starred: the pane star is enabled on it, titled
  `Add to favorites` or `Remove from favorites`, and it is disabled (titled
  `Favorites are not available for this indicator yet`) only on a row with no
  favourite key, such as a converted script. A signed-in star flips at once,
  writes `PATCH` or `DELETE /users/favoritePackages`, reverts with a toast if
  refused, and stops at 300. The Favorites tab lists starred rows from both
  the Official and Community sides (Official only on a governed CME chart
  while the `cme-lanes` flag is dark, `a6b1b28fe1`);
  empty, it reads `Star an indicator to keep it here.` Unstarring the
  highlighted row on Favorites keeps it in the pane until the highlight moves
  (source). **For a guest:** fill `rsi`, click
  `indicator-name-rsi-divergence-solatlas-solatlas` (the community group head
  read `Community 13`); the pane star read enabled, `Add to favorites`. Its
  click raised the sign-in card headed `Technical Indicators`
  (`guestLoginFeatureId` `indicators`), sent no `favoritePackages` request (a
  wrapped `fetch` saw none) and left the star unchanged. Not driven: the tab
  and a real star (signed-in only).
- **Shorthand and sentence search (driven 2026-11-03).** Trader shorthand finds
  indicators (`e93440ac46`, `src/constants/indicator-names.ts`): `poc` listed
  `Sliding Volume Profile`, `Session Volume Profile`, `VRVP`, `Value Area
  Reversion`, `Volume Profile and Value Area` and `Agg. Session Volume
  Profile`. The sentence lane (`indicator-list-sentence`, its no-fit head
  `indicator-sentence-no-fit` "No exact fit" with
  `indicator-sentence-band-closest` and `-band-family`; source,
  `bdc652a36f`) did not engage for a guest: `show me where whales hide purple
  bananas at night` gave `No indicators found`, and `where are buyers more
  aggressive than sellers` showed no empty state, with no
  `indicator-sentence-*` node either time. The lane's `enabled()` needs a
  sentence host (`useIndicatorCatalogV2.ts`); why a guest had none was not
  traced, so the sentence bands stay unproven.
- **Open Interest Profile `Display` — driven 2026-10-28.** On BINANCE.F
  ETHUSDT, `addIndicator('OPEN_INTEREST_PROFILE',{},0)` mounted and its settings
  `Source` tab showed a `Display` section: `Display mode` (`Net`), `Bar width`,
  `Hollow bars`, `Background`, `Behind candles`. The modes come from
  `metricProfileDisplays` (`src/utility/chart/metric-profile.util.ts`); the
  source adds `Split` for this member. A synthetic `click()` on the select did
  not open its list, so `Split` is source-only. Mount it on a derivative: open
  interest does not exist on spot.
- **`ind-share-link` — driven 2026-10-28 as a guest.** Open
  `http://127.0.0.1:<lane>/chart/?wrunRef=@om-core/trend-candles`. The address
  bar ends at `/chart/` with both params stripped, the sign-in wall rises with
  `guestLoginFeatureId=indicators`, and `sessionStorage` holds
  `kiyotaka:indicator-share-link` = `{"package":"@om-core/trend-candles",...}`,
  which the sign-in reload acts on. So a guest never sees the dialog open on the
  package; that half needs a signed-in session. A link that names a chart keeps
  its mount instead (`applyWrunRefDeepLink`). Source:
  `src/router/guards/wrun-ref-root-link.guard.ts`,
  `createIndicatorShareDeepLink` in
  `src/utility/sharing/indicator-share-link.util.ts`, wired in
  `src/pages/chart.vue`.
- **`ind-shift-all` (driven 2026-11-27 on `a79bf68710`, a no-session lane,
  half).** Press `/`, fill `indicator-search-bar-input` with `RSI`. The
  pills are `official-indicator-add-official-indicator-<slug>-btn`. Hold
  Shift (`browser keydown Shift`, or dispatch a `keydown` with `shiftKey:
  true` on `window`: the app listens on `window` in the capture phase) and
  read the pills: all eight rows, every one a registry package
  (`relative-strength-index-rsi-openmarket` first), kept `Add`. The `Add to
  all` half needs the official catalog, which needs the backend: on this
  lane the window read `Couldn't load all official indicators`. Clicking
  the RSI pill raised `Verify your email to unlock Technical Indicators`
  (a guest JWT gets the `indicators` sign-in card).
- **Proof.** Screenshot the pane with the legend visible, plus the engine-state
  read naming the overlay. Capture the settings dialog as its own frame if the
  claim is about settings.
- **`ind-dialog-arrow` (driven 2026-12-01 on `336a641123`, COINBASE BTC-USD
  1h, a no-session lane).** `find role button click --name "Indicators"
  --exact`, then `find testid indicator-search-bar-input fill "rsi"`. The
  highlighted row is the visible `.ir-row`, `.ishc-card` or `.iod-row`
  whose class carries `--highlighted`. Settled, 23 rows: row 0 (`Relative
  Strength Index (RSI)`) was highlighted. One `press ArrowDown` with the
  input focused moved it to row 1 (`RSI Pro`). Close the dialog with
  `Escape` twice: the first only leaves the field, and a dialog left open
  covers the next drive's clicks (`covered by
  <div.dialog-style.dialog-overlay>`).
- **`ind-legend-show` (driven 2026-11-30 on `51a3af0e08`, BINANCE.F
  BTCUSDT 1h, a no-session lane).** `eval
  "window.tc[0].metadata.find(m=>m.settings?.ovType==='VWAP').legends.settingsBtn.click()"`,
  then the `Plot settings` tab (a group on `Style` since `ea00ce5ff0`,
  not re-driven). The tab's content sits in the DOM while
  another tab shows, so a click by testid lands under the nav bar
  (`covered by <header.global-nav...>`): take the tab's ref from `snapshot
  -i -c` (`tab "Plot settings"`) and click it, then the switch's ref.
  VWAP listed `Hide weekends`, `Show indicator name in legend`
  (`chart-data-settings-legend-name-toggle`) and `Show indicator values in
  legend` (`chart-data-settings-legend-values-toggle`), no settings
  switch (VWAP shows no arguments in its legend). Values off: the switch
  read `OFF`, the overlay's `settings.legendShow` `{values:false}`, and
  the legend read `VWAP` with no number. On again: `{values:true}`.
- **`ind-search-held` (attempted 2026-11-30 on `51a3af0e08`).** With
  `rsi` settled (188 rows in `indicator-results-list`), a MutationObserver
  recorded the list while `fill "rsi divergence xyz"` ran: the status
  stayed `indicator-list-finding-status` (empty), `indicator-list-scroll`
  never took `il-scroll--dim`, opacity stayed `1`, no
  `indicator-list-skeleton`, and the rows settled to 50 within 140 ms.
  The registry listing answered at once, so nothing waited. The held,
  dimmed state needs a slow store read: live verification pending.
- **`ind-wrun-fold-rows` (driven 2026-11-30 on `51a3af0e08`).** `browser
  open "<lane>/chart/?wrunDev=1"` (dev builds; no backend needed), wait for
  candles, then `eval "window.__wrunDev.add('typed-inputs-tour')"` (it
  resolves to the overlay id; poll a stored copy). The overlay
  `Typed Inputs Tour (wrun dev)` (`ovType` `TECHNICAL_SCRIPT`) mounts;
  open its card with `legends.settingsBtn.click()`. The Signal page held
  two `.wrun-sec` sections: the first with 8 rows shown, `Session` with
  an empty `.wrun-sec__body` (`display: none`, 0 children).
  `wrun-fold-session-btn` (`aria-expanded` `false`) opened it: 2 rows,
  `Active hours` and `Active days 5 selected`. A second click folded it
  and kept both rows in the DOM, `display: none`. Pages are
  `wrun-page-<id>-btn` (`signal`, `bands`, `style`, `plot`, `visibility`,
  `priceMarker`). A symbol switch afterwards dropped the dev overlay.
- **`ind-wrun-dock-select` (driven 2026-12-05 on `5e29a3a700`, a
  no-session lane, Aside REPL at 1440 by 900).** Open
  `<lane>/chart/?wrunDev=1` (dev builds; no backend needed), wait for
  candles, then `await window.__wrunDev.add('sma-dock-select')` (it
  resolved to `TECHNICAL_SCRIPT…`). After about 8 s `window.tc[0].metadata`
  held two new rows: `SMA Dock Select (wrun dev)` and
  `<id>::panel:averages` named `Averages`. The price scale moved from
  x 1360 to x 1120 and the strip drew an `Average` / `From close` table:
  `SMA 20 -4.90 %` / `at 50882.02, falling`, `SMA 50`, `SMA 200`, with
  SMA 20 in the pill and only its line on the chart. The strip is canvas:
  no testid or accessible name, so click by position. A click at
  (1260, 196) moved the pill to SMA 50 and the legend value to
  `53584.96` with only the SMA 50 line drawn; (1260, 255) moved it to
  SMA 200 (`58346.46`). `__wrunDev.liveStats(id).computes` read `0`
  throughout. Not driven: the saved `panel:averages:select` row (not
  found in the chart store's state), undo, a narrow cell, the phone, and
  the cloud lane, which draws every group.
- **`ind-gpu-shapes` (driven 2026-11-30 on `51a3af0e08`).** `eval
  "window.__enableKiyoLazyLoadDebug()"`, then read the dump's
  `"shapeDrawer"` section from `String(window.__dumpKiyoLazyLoadDebug())`
  (the dump is not one JSON document; slice the text). A guest read
  `page {drawer:"2d", source:"flag"}`, chart 0 `drawer "2d"`. With
  `localStorage['kiyo:shape-drawer-rig']='gl'` set and the page reloaded
  (read once before the page answer; dev, staging and INT only):
  `page {drawer:"2d", source:"gpuClass"}`, `force "gl"`. SwiftShader is
  not a hardware GPU class, so the GL drawer needs the real-GPU lane:
  live verification pending. Remove the key after.
- **`ind-svp-levels-only` (driven 2026-12-02 on `2c7f921bfc`, a no-session
  lane).** On COINBASE BTC-USD 1h add the profile from the store (the
  dialog's Add walls a guest): `await
  chartStore.addIndicator('SESSION_VOLUME_PROFILE',{},0)` returned its id,
  and the overlay read `displayMode` `stacked-bar`, `showDelta` `false`,
  `barWidth` `0.7`, `stickToLeft` `true`. The legend row's three icon
  buttons carry no name until hovered: the first is `Hide` (it hides the
  overlay), the second opens the settings card
  (`indicator-session-volume-profile-settings`). Its `Display mode`
  combobox (`Total`) lists `Total`, `Split`, `Delta`, `Outline` and `Levels
  only`, each with its hint. `Levels only` wrote `displayMode`
  `levels-only` with `showDelta` `false`, `barWidth` and `stickToLeft`
  unchanged; the card dropped `Behind candles` and `Hollow bars` and kept
  `Background` and `Bar width`; the chart drew one set of level lines per
  day and no bars. In Super Search, `svp total` lists
  `super-search-result-featureCommands:svp-mode-total-btn` (`Session VP:
  total mode`, back to `stacked-bar`) and `svp levels only` lists
  `...:svp-mode-levels-only-btn` (back to `levels-only`). Not driven: the
  D and W period letters on the level labels (canvas), the Aggregated
  twin, and a reopened card reading the saved mode.
- **`ind-vwap-seed-case` (driven 2026-12-03 on `9bee4fa4a1`, a no-session
  lane; `d269552908`).** Chart a Polymarket market as in `sym-predict`
  (`bitcoin`, the `Predict` tab, `Enter`; it charted `What price will
  Bitcoin hit in 2026?` on 1h, 250 bars, with the default VWAP). Find the
  VWAP overlay with `window.tc[0].metadata.find(m => m.name === 'VWAP')`
  (index 2 after `Main` and `Vol`; each row is a timestamp then its
  values). The first main bar (11:00 UTC, a Session anchor that opened at
  00:00) had a typical price of 0.53, and the first VWAP row's values read
  0.587 to 0.666, centred near 0.63, so the eleven hours before the first
  visible bar were folded in; an
  empty seed read (the old uppercased id) would start the period at the
  first visible bar. No RED run on the old tree. One VWAP row was
  `null`, at a session-start bar with zero volume; that is the formula,
  not a gap. Not driven: a HIP-4 market, Anchored VWAP, and a formula
  chart's per-leg sessions.

## Gotchas

- **A crypto spot pair refuses Open Interest, Funding Rate, Liquidations
  and Net Longs & Shorts at the picker, at a fresh add and at a switch
  (`03845577ee`; driven 2026-11-21 on `92f4a841ef`, a guest JWT).** On
  COINBASE BTC-USD the dialog's `open interest` search greyed three
  Official rows with `indicator-disabled-reason-<slug>` reading `Needs
  open interest data, which this market doesn't have` (Open Interest,
  Open Interest Profile, Net Longs & Shorts) and a disabled `Add`
  (`official-indicator-add-official-indicator-open-interest-official-open-interest-btn`,
  `disabled` `true`; a click added nothing and raised no toast or wall),
  while Agg. Open Interest, Sector Open Interest, Positioning Regimes, OI
  Changes and Liquidation Map carried no reason line (their `Add` was not
  pressed). A programmatic
  `chartStore.addIndicator('OPEN_INTEREST_POSITIONS',{},0)` there mounted
  nothing and raised a `.q-notification` with the same sentence (it used
  to mount gated hidden; the 2026-11-04 Gotcha below describes that older
  mount). Mounted on BINANCE.F BTCUSDT it drew (`isHidden` `false`,
  `Indicators 2/3`); a symbol dialog switch to COINBASE BTC-USD swept it
  (`isHidden` and `isPaneHidden` `true`, zero rows, no toast, the counter
  still `2/3`); and the switch back to BINANCE.F BTCUSDT lifted the hide
  (`isHidden` and `isPaneHidden` `false`, 425 rows, the pane drawn). So
  the possible gap recorded on 2026-11-19, next, is fixed. Funding Rate
  and Liquidations read `Needs funding rate data, …` and `Needs
  liquidation data, …` (source, `src/locales/en.json`). Not driven: a
  hidden row removed and put back by Undo, which keeps the hide on spot
  and shows on the perp (`eceb795bf5`, source).
- **FIXED by `03845577ee` (see the entry above): a spot-gated Net Longs &
  Shorts kept its gate on a perp (driven
  2026-11-19 on `413f86e5af`; possible product gap).** On COINBASE BTC-USD
  1h a guest's `chartStore.addIndicator('OPEN_INTEREST_POSITIONS',{},0)`
  mounted gated hidden, as the spot rule says. A switch through the symbol
  dialog to BINANCE.F BTCUSDT (the store's exchange read
  `BINANCE_FUTURES`) cleared its `errorMessage`, but the engine meta kept
  `isHidden` and `isPaneHidden` `true`. The overlay gate module (imported in
  the page through vite as
  `/chart/src/utility/chart/overlay-gate-visibility.util.ts`) read
  `overlayGates` `["mode"]`, while the workspace row's `isHidden` was
  `false`. It held 25 s later and with the `pane-sides` override on and off.
  The same indicator added directly on BINANCE.F drew its pane. Only the
  programmatic mount was driven; the dialog Add walls a guest.

- **New in `dced88e06a..943281a2eb`, source only, not driven:** CVD flow
  dominance and CVD draw a bar grey (no side) where the spot or perps leg did
  not trade or has no venue, and keep every leg
  (`src/indicators/controls/cvd-flow-dominance/flow-side.ts`, `943281a2eb`). A
  wrun indicator that draws nothing says so in its legend: `{name} has
  nothing to draw on this chart.`, or that it reads a longer interval than
  this chart's history holds (`wrun.refusal.sentence.nothingDrawn` and
  `nothingDrawnReach`, `a169947dca`); a slow sandbox worker is now waited on
  for up to 180 s instead of being quarantined. The Price only pause also
  names the stock Tape's `Dark pool prints` layer (`b7ffd40d4b`). Each needs
  a market or a signed-in wrun add this guest lane did not reach.
- **New in `120d5d5d32..a4488341f6`, source only, not driven:**
  - A US stock's Live price feed lifts a row's wall through the Trades feed:
    the row shows `indicator-trades-feed-<slug>` (`Trades feed`), an Add on it
    asks to switch to Trades first, and the legend's diagnostic card offers
    `legend-diagnostic-card-switch-trades` (`IndicatorRow.vue`,
    `LegendDiagnosticCard.vue`; `dc92b520b5`, `94f2354f15`). The add doors are
    wrapped by `answerRefusedAdd` and `stockFeedWallFor`
    (`chart.add-indicator.ts`); a crypto lane never meets them, and since
    `06e62c10c2` no `us-equities-full` flag stands in front of them.
  - The settings card's template menu gains a "Save as default" row and
    `settings-template-default-note` (`SettingsTemplatesMenu.vue`,
    `3ed1679add`; toasts `defaultSaved` and `defaultNothingToKeep`). On
    2026-11-02 the docked card showed `settings-templates-trigger` and
    `-value`; the note was not in the DOM with the menu closed.
  - Every store-listed indicator carries a plain-words subtitle
    (`indicator-labels.builtin.json`, `indicator-label-basis.util.ts`;
    `6471ebc723`, `4f8f1a4bf4`); `ae55578e77` and `b10888e36c` record which
    row a sentence answer led to (`sentenceAnswered`, `sentencePicked`), with
    no surface.
  - The ten options overlays follow the chart's market after a switch
    (`8a69220785`); Cumulative Returns by Session draws only inside its session,
    closed hours faint, as unbroken steady lines (`c963ab53df`, `38bc469231`,
    `440d23be2d`, `f67ff294ef`); Big Trades 0.10.0 sets its minimum in coins
    on crypto charts (`c45a9f4e80`), and since `83d1683b82` Big Trades
    0.11.0 draws one bubble per aggressor order (fills that share a
    sub-millisecond stamp and side join) and Min size filters bubbles but
    never resizes one; Big Trades 0.13.0 (`5123080fc9`, `7e11c07d72`) adds a
    `Size position` select, `Beside` (the default) or `Inside`, which writes
    the size inside a bubble where it fits and beside it otherwise (the
    sheet holds the word `fit`); the row hides while `Show size` is `Off`
    (source, not driven: the 2026-11-17 lane could not mount it); Big
    Trades 0.14.0 (`d14df5186e`, `c18000ee96`) makes it four choices,
    `Beside`, `Inside` (rounds the size to fit, `$20.5M` reads `$21M`; sheet
    word `fit_short`), `Inside only` (no number on a bubble too small;
    `fit_only`) and `Inside, full number` (0.13.0's `Inside`; `fit`), and a
    size stays inside its bubble under a smaller bubble on top (source; on
    2026-11-18 a bare `addIndicator('BIG_TRADES')` refused with `no
    indicatorControl registered`: it is a wrun twin, so the dialog, which
    walls a guest, is its door), and since
    `640d8ac061` its default Min value reads the last 24 hours the market
    traded, closed days removed, on stock Tape charts too (source); since
    `20bfd15ccc` and `b71bdb8a6d` a fresh Big Trades ranks the loaded orders
    for its minimum (about one bubble per five candles, never under ten
    orders, rounded down on a 1, 1.2, 1.5, 2, 2.5, 3, 4, 5, 6, 8 ladder and
    never under the market base), an untouched Whale is lifted to the larger
    of its default and ten times a typed Min, a typed value never moves, and
    since `8e99c32598` a Min typed in coins or contracts stays on its own
    market and candle size at every door (source, not driven: no catalog on
    2026-11-20 and the Add walls a guest; with the debug ring on, its
    `wrun-market-size-ranked` event carries `source` `ranked`, `held` or
    `base`, `n`, `orders`, `value` and `whale`, source); Big
    Trades 0.12.0 (`5ca53ece24`) defaults its Style
    page's Look to Glass and adds Solid (Soft dot, Ring and Square stay), takes
    the candle colours, and offers Bubble size, Opacity (hidden for Solid) and
    Show size beside the bubble (source, not driven); a wrun banded order-book input with a
    `when` gate (`47fff639e5`); the kit was `0.109.0` on `a4488341f6`,
    `0.110.0` from `987eb6e7ac` (the Liquidation Map look) was `0.118.0`
    from `49653af1f6`, `0.119.0` from `2ea15572d9`, and is `0.120.0` since
    `957dcb6036` (source).
- **New on `849fb08e95`, source only, never driven:**
  - The moving average ribbon is a built-in, `MA_RIBBON` (`dedda2c7bf`,
    `src/indicators/controls/ma-ribbon/`, chart-schema `0.8.1`). It needs no
    catalog row. Since `d017530f30` a visible EMA line fetches one hidden
    head of older candles, so its value no longer moves when older history
    loads; SMA, WMA, HMA and VWMA lines read no head. **Driven 2026-11-29 on
    `ae816e402e` (a no-session lane):** on BINANCE.F BTCUSDT 4h, mount it
    with slot 8 on, `chartStore.addIndicator('MA_RIBBON', {meta: {lines:
    [<SMA 20, 50, 100, 200 visible>, <EMA 8, 21, 50 off>, {type: 'EMA',
    length: 200, visible: true}]}}, 0)`. Find the overlay as the
    `metadata` entry whose `id` starts with `MA_RIBBON`; its rows are `[ts,
    slot1 … slot8]`, so EMA 200 is column 8. Record the column at a fixed
    bar time T, then pan back until `metadata[0].rawData.length` grows, and
    read T again by time, not index. 466 to 1966 bars left EMA 200 at T
    `70776.44440823681` both times, and the first loaded row already held
    an EMA 200 value while SMA 200 was `null` there (the head). The legend
    read `Moving Average Ribbon SMA 20 … EMA 200`. The pan needs a visible
    tab and a synthetic wheel (see the boot guide's Gotchas). Mount it the
    way the other guest recipes do,
    `chartStore.addIndicator('MA_RIBBON', {}, 0)`; a fresh mount
    should draw four SMA lines (20, 50, 100, 200) with four EMA slots off, and
    the legend names each line (`SMA 20`).
  - A late read now says why in its legend row (`c4dbe3d045`):
    the chip's words (class `.kiyo-legend-chip-label`, not a testid) read
    `Waiting on network`, `Slow network` or `Still loading` with a seconds
    counter, `.kiyo-legend-chip-retry` retries, and the testid
    `pane-footer-slow-network` adds `· Slow network` to the footer. The words
    appear at 5 s with evidence of a stall, 15 s without. No deterministic guest
    trigger was found.
  - A settings row now hides only while its value has no effect (`d9727ce894`,
    `0c0f2ec4e5`, `587939bdaa`); toggle the controlling switch and assert the
    `-<fieldKey>-row` testid comes and goes.
  - The regular TPO marks each profile's open and close block (`cb070d70a5`),
    with Color-tab switches `highlightOpen` and `highlightClose`. Since
    `b477d40c8b` (titan `0.0.4-alpha.1292`) a closed session's block fills its
    whole span with no gap at its edges (source, engine-side).
  - **TPO's POC `Thickness` stays while any POC line draws (driven
    2026-11-17 on `60b7e6b190`; `f8ebe47323`).** Mount
    `TIME_PRICE_OPPORTUNITY`, open its card with `legends.settingsBtn.click()`
    and `find role tab click --name "Profile" --exact`: `Point of Control
    (POC)` ON with `Color` and `Thickness` under it. Its switch off (a mouse
    press on the row's `[role=switch]`) hid `Thickness`; the `Volume` tab's
    `Volume profile` on (its own `Point of Control (POC)` ON by default) brought
    `Thickness` back on the Profile tab with the POC still OFF. The
    prior-session POC keeps it too (source). Since `84ac56af37` a session
    volume profile's POC outline keeps its mark on rows thinner than 2 px
    (engine, source).
  - **TPO's `Block shape` and the theme's inks (driven 2026-11-18 on
    `cff04f9a01`).** `Block shape` sits on the Color tab
    (`indicator-time-price-opportunity-blockShape-term`, `Wide`); hovering the
    term showed `Square: every block is a square, as tall as its price row at
    most and never wider than a Wide block, so the profile stays inside its
    session.` (`aa8e3f2274`). A Dark flip through Super Search
    (`super-search-result-themes:mode:dark-btn`) moved the TPO's level inks
    with it: `pocColor` `#000000` to `#FFFFFF`, `vahColor` and `valColor`
    `#505050` to `#B0B0B0` (`3deefef41d`). Other profiles take the same white
    or black level inks, a template's edited mark ignores them
    (`aee367890b`, `70d4c23da5`, `af3807ab99`), and leaving `Volume only` puts
    the volume profile back as it was (`eb485636f1`): source.
  - **The profile cell hover card hides under a chart menu (driven
    2026-11-18; `b848bc77ab`).** On a visible tab a pointer on a TPO block
    showed the card (its root holds `[data-profile-cell-title]`,
    `data-placement` `right`; `64825.00 – 64925.00`, `3 of 48 TPOs`). A
    right-click opened the chart menu and the card's root went `display:
    none`; pointer moves kept it hidden while the menu stayed, and after
    `Escape` the next hover showed it again. The price-axis, time-axis and TPO
    period menus and the level badge card follow the same rule (source). The
    hover lights one block: the row-wide light (`924073484f`) was reverted by
    `58bffa0e83`. A tab that has drifted hidden shows no card at all, so read
    `document.visibilityState` first.
  - **Typed number fields (driven 2026-11-18; `8d41a00a97`, `cff04f9a01`).**
    The card's number rows (`indicator-time-price-opportunity-
    valueAreaPercentage-number`, `-pocThickness-number`, `-ibrMinutes-number`)
    are bare inputs with `inputmode` `decimal` and no minus or plus buttons;
    Up and Down step them (source: a keyboard step on this drive did not
    show cleanly in the engine settings, so it is unproven). The heatmap
    popover's Intensity grid and the editor's `settings-font-size-field` (10
    to 28) use the same field and are walled for a guest.
  - A footprint whose rows set its geometry waits for the main candles and
    asks once, so a market switch no longer shows an aborted first ask and a
    re-ask (`64c9c0b522`, `9ed29c0009`; source).
  - **TPO follows the chart's session by default (driven 2026-11-05;
    `b9cc632661`, `4d858bf835`, `af3004b625`).** A new TPO stores
    `tradingHour: null` with `tradingHourVersion: 2`, which the settings card
    shows as `Trading hour` `Chart session`. Its list, read live: `Chart
    session` (`Follows the chart: regular hours on a stock chart that shows
    them, else the whole day`), `All hours`, `Pre-Market`, `Regular`,
    `Post-Market` (New York time), `Asia` and `Asia full` (Tokyo time),
    `London` and `London full` (London time), `New York` and `New York full`,
    `Pre-Close` (UTC) and `Custom`, with a `Custom sessions` switch above it.
    Open the card with `legends.settingsBtn.click()` and the list with the
    `.combo-box__trigger` that holds `Chart session`. On a crypto chart Chart
    session draws the whole day; the regular-hours case needs a US stock
    chart (the `us-equities-full` flag graduated in `06e62c10c2`; not driven).
    Since `a6566e9150` Chart session also follows a future's regular hours
    on a chart set to RTH (ES 09:30 to 16:15, CL 09:00 to 14:30, New York),
    derived and never stored (`tradingHour` stays `null`), and the tooltip
    says `stock or futures chart` (source; CME is unrouted on this seat). TPO and
    range profiles now draw on US stock charts instead of `No data in range`
    (`e5dee82216`, source), and the order-flow and session tools start a
    regular-hours stock day at 09:30 (`e4bda0a273`, source).
  - **Store pictures cap their zoom (source, `ad2c5fc913`, `422b70b2ba`).** A
    strip-shaped cover drawn past 1.5 screen pixels per picture pixel is drawn
    at that cap on its right end over a `#0d0c11` ground, and its layer carries
    `data-picture-fit="capped"`; opening such a card's page skips the flight.
    Not driven: on 2026-11-05 the dev backend served only 112 x 112 square
    covers, so no `[data-picture-fit]` node existed.
  - **After an add the search words are selected (source, `2fba2696fa`).** The
    next name typed replaces them. A guest's dialog Add raises the
    `indicators` wall first, so this needs a signed-in session.
  - **Order-flow tools pause on a stock's free `Price only` feed (source,
    `315fa465d9`).** Their legend chip reads `Paused. {feed} has no trades.`
    and the legend card offers Back to Trades and Get real-time. Needs a stock
    on its free `Price only` feed (the `us-equities-full` flag graduated in
    `06e62c10c2`); not driven.
  - The Indicators dialog's favourite star reads disabled, with its reason in
    the title, on a row that cannot take one (`f6ba61116e`); a guest's
    favourite write is walled.

- **Whether the catalog is seeded depends on which backend the lane proxies.**
  With the operator's `.env.local` the lane proxies to a remote dev backend that
  IS seeded (2026-10-27: `See all 241` official, `RSI` gave four official rows,
  `official-indicator-add-official-indicator-relative-strength-index-rsi-official-rsi-btn`
  first). The unseeded case below applies to a lane pointed at a fresh local
  stack.
- **A fresh local stack lists NO official indicators.** The dialog renders only
  backend catalog rows; the FE registry never synthesizes them. An unseeded local
  mongo therefore shows zero official indicators — RSI, Open Interest, the whole
  options suite — which reads as a broken feature. Fix with
  `./control-kiyotaka cli -- node scripts/seed-official-catalog.mjs`. Dev builds
  render a warning banner naming that command
  (`indicator-catalog-unseeded-notice`, dev builds only). `Browse all indicators`
  and `Discover` are LEGACY names; the current dialog opens on the store landing,
  so look for the notice in the results list, not under those tabs.
- **A catalog endpoint that ERRORS looks nothing like an unseeded one, and doctor
  calls it green.** When the stack answers but fails, the LEGACY view renders
  `Couldn't load indicators / Check your connection, then try again. Retry` and
  `Retry` never succeeds. Probe the endpoint directly before blaming the frontend:

  ```bash
  curl -s -o /dev/null -w '%{http_code}\n' -X POST \
    http://127.0.0.1:3000/api/v1/scripts/query -H 'Content-Type: application/json' -d '{"limit":1}'
  ```

  `500` means `ind-catalog` and every dialog-driven add are unreachable on this
  stack, and that is an operator-stack blocker, not drift.

  **A `200` is not a seeded catalog, and this is the trap that looks like drift.**
  The endpoint answering says nothing about whether the rows exist: an unseeded
  local mongo answers `200` and returns zero official rows, so a search for `RSI`
  reads `RESULTS 0 / No indicators found` — indistinguishable from a broken search
  until you open `Browse all indicators`, which names it outright:

  ```
  OFFICIAL INDICATORS 0
  Official catalog is empty: this local stack has no seeded official indicators.
  Run: node scripts/seed-official-catalog.mjs
  ```

  That banner is the only unambiguous signal, and it does **not** render on the
  `Discover` tab the view opens on. `doctor`'s `catalog` line probes the endpoint,
  so it goes green on exactly this stack.
- On the guest lane the dialog still lists WRUN packages and `@parity/*` ports,
  so "the dialog has content" is not proof the catalog loaded.
- Do not assert an overlay mounted by reading the legend — the legend is engine
  DOM that appears a frame later. Read `metadata`.
- **Every DIALOG add path is guest-walled, so `ind-add` via the UI is not a guest
  proof.** The V2 dialog's add lanes refuse a guest through `refuseGuestAdd`
  (`src/composables/chart/useIndicatorCatalogV2.ts`), so a guest row's Add or
  star raises the `Technical Indicators` wall instead of mounting. Opening
  the dialog is not walled: the ticker-bar button and, since `b768f620ad`,
  the bare `/` key both open it for a guest (driven 2026-11-25; before it the
  `/` key raised the wall). On the guest lane the engine
  add (`chartStore.addIndicator`) is the only way to mount an overlay — and it is
  the one that bypasses the cap, so guest proves the cap's DISPLAY only.
- Persisted overlay visibility is user intent only. Never assert on
  `overlay.isHidden` to prove an app-side hide; app-side hides are engine-side
  gates.
- **A retired kScript row refuses to add, and a saved one leaves the chart
  (source, `58903c3f75`, `d7500721fc`, `722911b50f`; read on `120d5d5d32`).** A
  row that `isRetiredKscriptDoc` matches raises a 3 s warning toast
  (`dialogs.indicatorDialog.kscriptRetire.cannotAdd`) and mounts nothing
  (`src/composables/chart/useIndicatorCatalog.ts`). A saved kScript row that
  reads `retired` is taken out of the restore and the workspace document once
  (`src/utility/chart/kscript-retired-rows.util.ts`); the `Retires in {n}
  days` chips, the sunset toast and the `legend-diagnostic-card-sunset` card
  are gone, and `KscriptSunsetNotice.vue` now only toasts a lossy twin
  conversion's settings reset (`kscript-sunset-settings-reset`). A missing
  overlay after such an Add, or after a restore, is the retirement, not a
  broken add. A guest has no saved rows, so none of it is guest-reachable.
- **The pane move is guest-walled (source, `66450484c2`, `fbb32ff5c2`;
  driven 2026-11-02 on `a4488341f6`).** `OWN_PANE_MOVABLE_TYPES` is `VWAP`
  and `MA_RIBBON` (`src/composables/chart/useIndicatorMenu.ts`): on the price
  pane their legend menu and the chart right-click menu (after Hide) offer
  `Move to new pane`, and in their own pane `Move to price pane`. The legend's
  `moreBtn.click()` opens the Vue menu `indicator-menu` (`IndicatorMenu.vue`)
  with `indicator-menu-settings`, `indicator-menu-copy`,
  `indicator-menu-pane-move` (`Move to new pane`), `indicator-menu-scale`
  (a submenu, `indicator-menu-scale-<side>`), `indicator-menu-show-on`,
  `indicator-menu-fold` (`Fold legend`) and `indicator-menu-remove`
  (`-move-up` and `-move-down` exist in source; read live 2026-11-03 on the
  Bitcoin Dominance pane: eight rows, header `BITCOIN DOMINANCE`). Pick the
  row's own legend `More` button: the price pane carries one per row, and the
  last `[class*=legend] button[aria-label=More]` was the Bitcoin Dominance
  pane's. The pane-move row is not only for `OWN_PANE_MOVABLE_TYPES`: an
  own-pane indicator gets `Move to price pane` as a pin
  (`indicatorMenuFacts`, `action: 'pin'`), and a merged row `unmerge`. On
  2026-11-03 the pin move on Bitcoin Dominance raised the same `indicators`
  wall and the overlay stayed `offchart`.
  A guest's click on `indicator-menu-pane-move` raises the sign-in wall headed
  `Technical Indicators` (`guestLoginFeatureId = "indicators"`) and the ribbon
  stays `type: "onchart"`; that is what the 2026-11-01 attempt saw as "the
  move not observed". Proving the move itself needs a signed-in session; read
  the overlay's `type` (`onchart` to `offchart`) and the Objects panel's `PANE
  n` badge (`Bitcoin Dominance PANE 2` showed there for the own-pane
  indicator).
- **The settings card docks, and floats on a toggle (driven 2026-11-01).**
  `settings-panel` opened docked at the right (`union 0`, 10 `setting-term`
  rows, header `Bitcoin Dominance Template No template Style …`);
  `settings-panel-mode-btn` switched it to floating and back without closing
  it; `overlay-settings-close-btn` closed it. The ticker reads `Indicators
  n/3` with the word in front again (`Indicators 3/3` with three overlays,
  `Indicators 1/3` after their close).
- **Not every legend shows the pin and window doors (source, `672415eaff`).**
  `hasPinToChartDoor(type)` in `src/constants/indicator.constants.ts` hides the
  pin button, `Move to price pane` and the Objects pin for foreign-domain and
  on-chart types, and the nine built-in options indicators in
  `WINDOW_NATIVE_OWNER_TYPES`
  (`packages/wrun-chart-host/src/utility/chart/window-owner.leaf.ts`) now get
  the window doors and skip the pane move. Check `shouldShowPinToChartBtn`
  before asserting `pinToChartBtn`.
- **A spot pane refuses Open Interest, Funding Rate and Liquidations
  (`cdfa9c212d`; driven 2026-11-04 as far as a guest reaches).** The add gate's
  spot row (`RESTRICTED_MODES` in `src/store/chart.ts`, block list
  `SPOT_BLOCKED_INDICATORS` in `src/constants/tradfi.constants.ts`, the venue
  rule in `src/utility/exchange/derivative-venue.leaf.ts`) is meant to say why:
  `Needs open interest data, which this market doesn't have`, `Needs funding
  rate data, …` and `Needs liquidation data, …` (`handleIndexModeErrorMessage`
  writes it into the engine's `errorMessage`). The aggregated and sector
  versions stay allowed. On COINBASE BTC-USD 1h a guest's programmatic
  `addIndicator('OPEN_INTEREST'|'FUNDING_RATE'|'LIQUIDATIONS', {}, 0)` mounted
  each one gated (`isHidden` true, no pane on screen) while
  `AGGREGATED_OPEN_INTEREST` drew its own pane; 2.5 s later the engine's
  `settings.errorMessage.text` read `No data in range` (OI, liquidations) and
  `Slow network` (funding), not the `Needs …` words, and no `Needs` text was
  anywhere in the page. Whether the dialog path, which a guest cannot take,
  shows the words is live verification pending on a signed-in session; read
  the `errorMessage` from `window.tc[0].metadata` and the legend row. Since
  `b9304f474d` an empty Liquidations pane's status chip reads `No
  liquidation data for this exchange` (`indicatorStatus.chip.noLiquidationData`)
  instead of `No data in range`; the matching legend sentence was reverted
  (`87683be1e9`). Source only: it needs a derivatives venue with no
  liquidation feed, where the pane is not gated hidden.
- **Pane merge is open to every plan (`ee80751357`; driven 2026-11-04).**
  `FEATURE_LIMITS.paneMerge` is `{ free: true, plus: true }` and the Plus
  sheet's pane merge line is gone, so a free account no longer meets `Pane
  Merge is part of Plus`. A guest still meets the sign-in wall: with
  `AGGREGATED_OPEN_INTEREST` and `AGGREGATED_FUNDING_RATE` in their own panes,
  `metadata.find(m=>m.settings?.ovType==='AGGREGATED_FUNDING_RATE').legends.mergePaneBtn.click()`
  raised the wall with `guestLoginFeatureId` `indicators` and no Plus text.
  The target picker and the merge itself (`settings.hostPaneId` on the
  member) need a signed-in session; `docs/features/indicators/pane-merge.md`
  in the product is the contract.
- **Options indicators carry shorter names (`db24918a6e`, source).** For
  example `options flow by expiry` and `options implied move`
  (`src/constants/indicator-names.ts`, `indicator-labels.builtin.json`); the
  OPRA tier shows as filed. Re-read any name-based search or legend-text
  assertion on an options indicator.
- Some indicators are interval-sensitive: TPO sessions are daily, so at `1m` the
  profile is off-screen and the frame looks blank. Pin a sane interval first.
- **A relay feed pane (`FEED`) drives on the guest lane (live, production tree
  `aa214b9c43`, 2026-11-10).** Add it through the store, the call the feed
  picker makes:
  `$pinia._s.get('chart').addIndicator('FEED', {address:'@scope/name', scope, name, title, cadence_s, units:'', version:1, plot:'line', color:'#8b5cf6', pane:'lower', column:''}, 0, undefined, undefined, undefined, {recordUndo:false, enforceIndicatorLimit:false})`.
  A guest lane sends `chart=guest-workspace` as the grant, so a private feed
  answers `403`; wrap `window.fetch` to rewrite `chart=` on
  `relay.openmarket.xyz/api/v2/feeds` URLs to a chart that references the feed.
  The stream door answers `404` there and the session polls `head` every 10 s.
  Read the pane with
  `tc.metadata.find(m=>/FEED/.test(m.id))`: `rawData.length` is the rows
  mounted, `subsetRange` the draw window. Seen on this tree: rows mounted with
  `subsetRange` `[0,0]` and a blank pane until `tc.processData()` ran, so a
  legend value is not proof of a drawn line. Open the PNG.
- **A feed pane draws bars and offers a Plot type row (live on MR !12791's
  branch `1aeb937233`, 2026-11-10; on `main` since `6dd881288a`, not re-driven
  there).** The plot type's tooltip reads `Draw this feed as a line or as
  bars.`; a feed main plot is named by its feed and shows no market rows
  (`a8b8b6febd`), and a pane draws as soon as its first rows land
  (`ac292b5170`, source). Add with the FEED recipe above
  and `plot:'bars'`. Proof on the overlay: `plot === 'bar'`,
  `settings.plot === 'bars'`, `settings.meta.plotType === 'bar'`,
  `settings.width === 1`, two equal `settings.colors`, rows mounted and a
  non-empty `subsetRange`. A cold lane took about 5 s to mount the rows, so poll
  `rawData.length` before the frame. To choose it by hand:
  `metadata.find(m=>m.settings?.column==='<col>').legends.settingsBtn.click()`,
  then the `combo-box-trigger-btn` inside the row holding
  `indicator-feed-plot-term` (reads `Line`), then `combo-box-option-bars`
  (reads `Bar`). An agent-style update is
  `chartStore.saveIndicatorSettings(id, {...saved, plot:'bars'}, saved, 0, undefined, {origin:'remote-apply'})`;
  it switched the renderer both ways with a stale `meta.plotType`.
- **Template picks and suggested names (source, `85527bc4fc`,
  `ada90837d8`).** The last template pick is kept per instance, so two copies
  of one indicator keep their own `settings-templates-value` and `edited`
  mark across a reopen. Saving a new template lists existing names under the
  field (`settings-template-name-suggestions`, header `Your templates`,
  `settings-template-suggestion-<id>`). A colour the user picked by hand is
  never rewritten by the contrast guard, and a reset reaches the overlay
  (`a6878c6984`). Not driven: saving needs sign-in.
- **TPO prior-session toggles lost the word `label` (source, `268266a4ee`).**
  The badges on the Profile page's `Prior-session levels` row read `Show
  pPOC`, `Show pVAH`, `Show pVAL`, `Show pHi` and `Show pLo`, and switching
  one off hides its line and its label. They show only with that row on; the
  2026-11-12 drive found the row `OFF` and did not switch it.
- **The registry blocked hint (source, `7ad2f0f893`).** When the registry
  host is unreachable from the browser and a trace read shows it blocked, a
  `role=note` line `indicator-registry-blocked-hint` sits under the `Couldn't
  load` row of the list, the landing, the official shelf and an author's list.
  Not driven: it needs a blocked network.
- **`browser press Escape` left the tab `hidden` twice (2026-11-10).** Every
  later screenshot was the last painted frame or a loading splash while `eval`
  kept answering. Read `document.visibilityState` before a frame. Recover by
  closing the browser session and reopening; guest state is lost.
