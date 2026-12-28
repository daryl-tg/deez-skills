# Watchlist

A right-side grid panel holding the account's saved lists of markets as a live
table — price, change, a trend sparkline and configurable columns. The user
switches lists from a chip in the hotbar, clicks a row to open that market on the
active chart, adds symbols through the shared symbol picker, removes them with a
hover ×, drags rows to reorder, and can import TradingView lists. Read-only
built-in lists (seven seeded "starter" lists, hotlists, sector and flagged views)
sit beside the user's own in the same picker.

Source re-read 2026-12-29 on `93419404a9` (`origin/main`), not driven (Aside reported a newer CLI): three row faults are fixed (`wl-row-fixes`). Before that, source re-read 2026-12-28 on `51adabb614` (`origin/main`), not driven (Aside reported a newer CLI): a row for gold, a main currency pair or some indices says when its market is shut (`wl-known-hours`). Before that, source re-read 2026-12-27 on `9ba696da18` (`origin/main`), not driven (Aside reported a newer CLI): cTrader rows are gone from the product (`wl-retired-row`). Before that, source re-read 2026-12-20 on `05209501ae` (`origin/main`), not driven (Aside reported a newer CLI): since `e7270b7782` the ticker bar's `tb-watchlist-toggle-btn`, the Panels menu's `tb-panels-row-watchlist` and the panel's empty and error states draw a list glyph (three dots and three bars, lucide `list`), not an eye (`WatchlistGlyph` in `src/constants/panels.constants.ts`). Last re-driven 2026-12-18 against `e807755591` (`origin/main`, 72 commits past `a3d2fa60f4`), lane `18140`, a no-session lane through Aside's REPL: `tb-watchlist-toggle-btn` raised `Verify your email to unlock Watchlist` (one `.dialog-style.dialog-overlay`, no `watchlist-table`), cleared by two `Escape`s; no watchlist source change in the range. Before that, re-driven 2026-12-06 against `f3e42e8cc2` (`origin/main`, 475 commits past `5e29a3a700`), lane `18124`, a no-session lane through Aside's REPL: `tb-watchlist-toggle-btn` raised `Verify your email to unlock Watchlist` again. Source, all behind the wall: extended hours is one switch whose session mark sits at the extended price (`7091f956ed`; the `Column` and `Second line` choices and the `Ext %` column are gone), a failed lists read says `Couldn't load your watchlists` with `watchlist-lists-retry` instead of opening the default list (`4483414c99`), the table settings pages are rebuilt on the settings kit with the close button last in the title line (`8a3eb612fa`, `f4399582f9`), `Add symbol` stays filled (`9a0785f38c`), a hovered row is one plate across its pinned and scrolling cells (`40e4d1319e`, `6a6e05019e`), and Firefox draws the whole price under a tick tint (`8e76f92c80`). Before that, re-driven 2026-12-05 against `5e29a3a700` (`origin/main`, 48 commits past `395a5ed78f`), lane `18124`, a no-session lane through Aside's REPL: `tb-watchlist-toggle-btn` raised `Verify your email to unlock Watchlist` (one overlay, no `watchlist-table`); the dialog store's `isAuthenticationDialogOpen` stayed `false` and `guestLoginFeatureId` `null`, so read the text. Source, all behind the wall: a folded symbol panel stays folded when a row opens (`814ea53bc6`); the list's own open no longer outlives its landing or reads as an outside move (`44539b0648`); the highlight follows the chart's market when it changes from search, another cell or a link (`c0d24d40fa`); a US stock row shows its regular close and its pre-market or after-hours move, set by Table settings' `Extended hours` (`Column` or `Second line`; the column header `Ext %`, the tags `Pre` and `After`) (`c02abdb9f2`); a price tick tints only the digits it moved (`.wl-cell__moved`, `4b52c72eb0`). Before that, last re-driven 2026-11-29 against `ae816e402e` (`origin/main`, 25 commits past `511ce25e50`), lane `18111`, a no-session lane with the backend unreachable: `tb-watchlist-toggle-btn` raised `Verify your email to unlock Watchlist` with an empty address; no watchlist source change in the range. The button is absent from the bar while a right-side panel is open. Before that, re-driven 2026-11-27 against `a79bf68710` (`origin/main`, 78 commits past `1d1a3e1410`), lane `18109`, a no-session lane with the backend unreachable: `tb-watchlist-toggle-btn` raised `Verify your email to unlock Watchlist` with an empty address, cleared by two `Escape`s; no watchlist source change in the range. Before that, re-driven 2026-11-26 against `1d1a3e1410` (`origin/main`, 76 commits past `ec531568de`), lane `18108`, a guest JWT: the ticker's `Watchlist` button raised the `Watchlist` wall, cleared by `Escape`; the only watchlist source change in the range is the flag names dialog's footer inset (`70fb479e69`). Before that, re-driven 2026-11-25 against `ec531568de` (`origin/main`, 142 commits past `8cd7ad448e`), lane `18107`, a guest JWT: `tb-watchlist-toggle-btn` raised the `Watchlist` wall (`Sign in or create an account`, `guestLoginFeatureId` `watchlist`), cleared by `Escape`. Since `8e3268870c` a list can carry a cTrader account's rows with its bid, ask, spread and day change (`watchlist-broker-connect`, `watchlist-broker-unlisted`; source, behind `fx-ctrader` and the wall), and since `feda09ce1a` the list's menus close only on a scroll that moves their anchor (source). Before that, re-driven 2026-11-24 against `8cd7ad448e` (`origin/main`, 269 commits past `92f4a841ef`), lane `18106`, a guest JWT: the Panels menu's `tb-panels-row-watchlist` raised the `Watchlist` wall (`Sign in or create an account`); nothing behind the wall was reachable. Before that, re-driven 2026-11-21 against `92f4a841ef` (`origin/main`, 103 commits past `7c937b0a1f`), lane `18104`, a guest JWT with the backend answering: `tb-watchlist-toggle-btn` raised the `Watchlist` wall (`Sign in or create an account`, `guestLoginFeatureId` `watchlist`), cleared by `Escape`. The interior stays unverified. Since `d7f8c30e37` the symbols one list holds follow the plan: 250 on Free, 500 on Plus and 1,000 on Max, still 50 lists; past the cap a Free or Plus account gets the upgrade prompt and a Max account a toast (source; the plans page's compare row `console-subscription-compare-watchlistSymbols` read `500` for Plus on 2026-11-21). Since `ebc7e919e6` the delete dialog's note about the active list follows the list on screen, since `fa0c8875cb` the Scanner follows the list the Watchlist pane shows, and since `a8935a39a2` a row under the pointer no longer loads its market ahead of the click (source, all behind the wall). Before that, last re-driven 2026-11-20 against `7c937b0a1f` (`origin/main`, 82 commits past `413f86e5af`, lane `18104`, a no-session lane with the backend unreachable): `tb-watchlist-toggle-btn` raised `Verify your email to unlock Watchlist` with an empty address (the no-session form of the wall; `isAuthenticationDialogOpen` stayed `false`, so read the dialog's text, not the store), and the Panels menu still lists `watchlist`. The interior stays unverified. Since `db5dad142d` the filter box narrows the rows and the count on each key, and the 150 ms timer only saves the filter (source, signed-in only). Before that, last re-driven 2026-11-19 against `413f86e5af` (`origin/main`, 184 commits past `cff04f9a01`, lane `18103`, a guest JWT with the backend answering): the ticker's `Watchlist` button raised the `Watchlist` wall (`Sign in or create an account`, `guestLoginFeatureId` `watchlist`); the Panels menu still lists `tb-panels-row-watchlist`. Before that, re-driven 2026-11-18 against `cff04f9a01` (`origin/main`, 79 commits past `60b7e6b190`, lane `18103`, a guest JWT with the backend answering): the ticker's `Watchlist` button raised the `Watchlist` wall (`Sign in or create an account`, `guestLoginFeatureId` `watchlist`), cleared by `Escape`. Before that, re-driven 2026-11-17 against `60b7e6b190` (`origin/main`, 60 commits past `6bfc742bc8`, lane `18103`, a no-session lane on the internal gateway: the backend was unreachable, so there was no guest token; see the README's Baseline preconditions): the Panels
menu's `tb-panels-row-watchlist` raised `Verify your email to unlock
Watchlist` with an empty address (`We'll send a 6 digit code to .`) instead
of the `Watchlist` wall, so the wall was not proved that night. The one
watchlist source change, `112089840a`, stops the market table's poll from
asking quotes for publisher-only exchanges (`marketTablePoll.ts`, source,
behind the wall). Before that, re-driven 2026-11-16 against `6bfc742bc8` (`origin/main`, 187 commits
past `c7d4eccfac`, lane `18103`, a guest JWT, the internal gateway): the
ticker's `Watchlist` button raised the `Watchlist` sign-in card; no
`src/components/watchlist` source changed. Before that, re-driven 2026-11-14 against `c7d4eccfac` (`origin/main`, lane `18103`,
a guest JWT, the public v2 gateway): `tb-panels-row-watchlist` raised the
`watchlist` wall (`dialogStore.guestLoginFeatureId` `watchlist`). Since
`963af59de1` only the symbol panel body changed (whole-lot volume on CME,
options and US stocks, `6c0cb9e0e6`), behind the wall. Before that, last
re-driven 2026-11-13 against `963af59de1` (`origin/main`, lane `18103`,
a guest JWT): `tb-watchlist-toggle-btn` raised the `watchlist` wall
(`Watchlist / Sign in or create an account`); the button is in the bar only
while no right-side panel is open. Nothing under `src/components/watchlist`
changed since `74ccd3cdcc`. Before that, last re-driven 2026-11-12 against `74ccd3cdcc` (`origin/main`, lane `18103`,
a guest JWT): `tb-watchlist-toggle-btn` raised the `watchlist` wall. Before
that, last re-driven 2026-11-10 against `c2c02b7b42` (`origin/main`, lane `18103`, a
guest JWT) from `tb-panels-row-watchlist`: `guestLoginFeatureId` read
`watchlist` with the sign-in card open. Since `e14bc4d904` a star writes one
add or remove for that item, so a star made on another device is no longer
overwritten (source, behind the wall). Before that, re-driven 2026-11-09 against `32dd0c6354` (`origin/main`, lane `18103`, a
guest JWT) from `tb-panels-row-watchlist`: `guestLoginFeatureId` read
`watchlist` with the sign-in card open. Since `ee1fae1b4d` the list's search
field closes through the shared field's clear control and
`watchlist-close-search-btn` is gone (source, behind the wall). Before that,
re-driven 2026-11-08 against `943281a2eb` (`origin/main`, lane `18103`, a
guest JWT) from `tb-panels-row-watchlist`: `guestLoginFeatureId` read
`watchlist` with the sign-in card open, and `Escape` cleared it. Since
`827ba9d2e8` the seeded Forex starter list is `USD/JPY`, `USD/CAD` and
`USD/CHF` (CNH dropped) and the Overview list carries `USD/JPY` in place of
`JPY/USD` (source, `src/utility/watchlist/starter-list.util.ts`); match
those pairs in any signed-in check. Before that, re-driven 2026-11-07 against `dced88e06a` (`origin/main`, lane `18103`, a
guest JWT) from `tb-watchlist-toggle-btn`: `guestLoginFeatureId` read
`watchlist` with the sign-in card up. Behind the wall (source, `688e2ff054`,
`4b746b40d9`): the list's notice keeps `watchlist-delay-notice` but now names
every delayed governed venue it holds (OPRA, the stocks tape, CME), and a
row's `cme-delay-badge` holds CME's short `10m` or the stocks and OPRA
statement verbatim, clipped with a `title`. Before that, re-driven 2026-11-06 against `8bcd72f8f5` (`origin/main`, lane `18103`, a
guest JWT) from `tb-panels-row-watchlist`: `guestLoginFeatureId` read
`watchlist`, the card headed `Watchlist` over `Sign in or create an account`,
and `Escape` set `isAuthenticationDialogOpen` back to `false`. Before that,
re-driven 2026-11-05 against `87a325f4ab` (`origin/main`, lane `18103`,
a guest JWT) from `tb-panels-row-watchlist`, which set `guestLoginFeatureId =
"watchlist"`; the range's watchlist commits (`f9adfb4c53` server time,
`7505314279` one watchlist read per boot) changed no handle (source). Every
sub-feature behind the wall stays unverified.
This entry was created on 2026-10-23 against product tree `2a1ed750db`; the
wall was re-driven on 2026-10-27 against `7290d33d10` (lane `18103`, real guest
JWT: `tb-watchlist-toggle-btn` set `guestLoginFeatureId = "watchlist"`). On
2026-10-28 against `29c9cda0a2` (`origin/main`, lane `18103`, no JWT) the wall
was re-driven from `tb-panels-row-watchlist` and, for the first time, from
`Alt+W` with the chart focused; both set `guestLoginFeatureId = "watchlist"`.
Re-driven 2026-10-29 against `78ec9625d9` (`origin/main`, lane `18103`, no JWT)
from the Panels row and `Alt+W`, with the same id; no `src/components/watchlist`
handle changed in between. Re-driven 2026-11-01 against `120d5d5d32`
(`origin/main`, lane `18103`, no JWT) from all three doors —
`tb-watchlist-toggle-btn` (the seat is in the bar while no panel is open),
`tb-panels-row-watchlist` and `Alt+W` with the chart focused — each setting
`guestLoginFeatureId = "watchlist"` with no `watchlist-pane` in the DOM; the
range's watchlist commits (`4f5e7b9d94`, `28ca756386` the shared type list for
CRYPTOCAP rows; `42b2a5dbac`, `9f3c7d9288`, `5f48e3fb4a` ink only) changed no
handle, and the limits are still 250 symbols per list and 50 lists. Re-driven
2026-11-02 against `a4488341f6` (`origin/main`, lane `18103`, no JWT) from
`tb-watchlist-toggle-btn`, `tb-panels-row-watchlist` and `Alt+W`, each
setting `guestLoginFeatureId = "watchlist"`; nothing under
`src/components/watchlist`, `src/composables/watchlist`,
`watchlist-limits.constants.ts` or the shortcut table changed in
`120d5d5d32..a4488341f6` (the only touching commit, `69b213ec1b`, is about
stock feeds on a symbol switch). **Only
the guest-side is driven**: the doors and the sign-in wall were proven live.
Source names more doors that wall the same way (read on `120d5d5d32`): Super
Search's `panels:WatchlistPane` row (not even listed to a guest, since the
provider uses `canOpen`), the chart context menu, the Earnings
panel and Ask's watchlist rows (`watchlistGuestGate`); the Space and Arrow
stepper is inert for a guest. Everything behind the wall is source-derived and
UNVERIFIED, because this stack cannot be signed into by an agent — see Gotchas.

## Sub-features

- `wl-open` the panel opens and closes from the ticker-bar seat; a guest gets the
  sign-in wall instead.
- `wl-lists` the list picker switches, creates, renames, duplicates, clears,
  exports and deletes lists.
- `wl-add` symbols are added through the shared symbol picker, or from the chart.
- `wl-open-row` a plain row click opens that market on the active chart.
- `wl-remove` the hover × removes a row, with an 8s Undo toast.
- `wl-reorder` dragging a row reorders it and flips the list to Manual order.
  Since `f17faeb4ea` this also works on a list grouped by Section that has
  no sections, where every drag and Alt+Arrow was refused (source,
  2026-12-17).
- `wl-cme-delayed` (`295456a584`, `8710ef6d45`) on an account with delayed
  CME data, futures rows read their price and 24h change from the delayed
  figures, a new row asks at once, and a row reads a dash when those
  figures stop. Source only (2026-12-17, `a3d2fa60f4`;
  `src/composables/watchlist/marketTablePoll.ts`); needs such an account.
- `wl-import` the TradingView import sheet creates lists from pasted text or a
  `.txt` file. Since `8667c8367d` our own export's formula row
  (`OPENMARKET:FORMULA|<formula>`) and a TradingView spread
  (`BINANCE:XRPUSDT/BINANCE:BTCUSDT`, `(NASDAQ:AAPL+NASDAQ:MSFT)/2`,
  `BINANCE:BTCUSDT.P*2`) import as formula rows, while `OANDA:EUR/USD`
  and `COINBASE:BTC-USD` stay single markets; a spread with an unmatched
  leg or a broken formula stays unmatched as written. Source only
  (2026-12-13, `597a708095`;
  `src/utility/watchlist/import/tradingview-list.util.ts`).
- `wl-limits` 250 symbols per list on Free, 500 on Plus and 1,000 on Max
  (`d7f8c30e37`); 50 lists per account.
- `wl-ask-add` Ask can add the chart's market to a list or create a list
  (`src/ask/commands/rows/watchlist.ts`, `e973f00e50`); a guest gets the same
  wall. Source only.
- `wl-formula-row` a chart whose series is a formula (`BTC/ETH`) adds to a
  list as one row keyed `FORMULA|<formula>`, from Alt+W, the chart's
  right-click row (`Add <formula> to watchlist`), the legend button and Ask
  (`eb104af059`), and since `c410d7656c` from the list's own Add symbol
  search and the empty list's `Add BTC/ETH`: there `/ * - + ( )` build the
  formula, `BYBIT:ETH` names a leg's exchange, the formula row is ticked
  with `asset-list-expression-checkbox` and Add writes it, and a refusal
  reads under the row (`asset-list-expression-notice`, `The watchlist
  can't price this formula yet: it has a futures contract, options,
  economic or prediction part.`); a calculator button by the tabs starts
  an empty formula, and the phone's Add sheet lists up to six formula rows.
  Since `8dbc0d92e7` the row carries a pair mark (`watchlist-formula-mark`,
  `formula-pair-mark`), a title such as `BTC / ETH` or the user's own name
  (menu `Rename`, `watchlist-menu-rename-btn`, inline
  `watchlist-formula-rename-input`, 24 characters, an empty name restores
  the formula), a second line naming the legs' venues (`Binance Futures`,
  `Bybit · Binance Futures`), and a Trend line from the legs' hourly
  closes; the symbol panel lists the legs under `Markets`
  (`watchlist-symbol-panel-legs`, `-leg`, `-leg-price`, `-rename-btn`).
  Venue code and stats still show a dash. A key over 120 characters raises
  the `formulaTooLong` toast, an alert on the row is refused
  (`alertNoFormula`), and a leg on a gated venue, an economic series,
  a prediction, a DEX or Bitget leaves the row unpriced. Source
  only (2026-12-08, `5affe8a380`): every add door is behind the Watchlist
  wall for a guest.
- `wl-figure-floor` a figure column (price, change and the rest) is never
  narrower than its widest printed figure, so a number is never cut to an
  ellipsis; the drag stops at that floor and the saved width is kept. Text
  columns keep their ellipsis. The floor follows late decimals, a locale
  change, broker quote cells and the second line (`f297654831`,
  `2712945150`, `src/utility/watchlist/figure-floor.util.ts`). Source only
  (2026-12-08).
- `wl-socket-down-poll` while the live price socket is down, the poll
  writes prices, so a row no longer holds its last print for the two
  minute hold (`f98cf39773`, `marketTable.ts` `livePriceLaneDown`). No
  visible string; source only (2026-12-08).
- `wl-settings-order` a pane setting changed twice quickly keeps the
  newer value when the older save answers late (`0a2eee3c86`,
  `src/store/watchlist-pane.ts`). In Table settings the `Density` and
  `Coin logos` toggles lay their buttons on equal columns, so the lit
  pill sits on its label (`a5a3658e7b`,
  `src/components/watchlist/TableSettingsDialog.vue`). Source only
  (2026-12-09); behind the wall.
- `wl-crypto-change` a crypto market's change counts from 24 hours ago or
  from 00:00 UTC (`61e5181b22`): Table settings gains `Crypto change
  window` (`watchlist-settings-crypto-change`, control
  `watchlist-settings-crypto-change-control`, `Rolling 24h` or `UTC day`),
  the chart Display settings carry the same row (`Rolling 24h counts from
  the price 24 hours ago, UTC day from 00:00 UTC.`), and Super Search
  lists `Crypto change from 00:00 UTC`.
  Since `a1d387518e` the same choice drives the Screener's crypto tables
  and heatmap and the Markets pages (the column reads `Chg %` with
  `Since 00:00 UTC`; source, 2026-12-23). Under UTC day the ticker bar's
  change pill reads `Change since 00:00 UTC` on hover. Since `e9e99d1e1e`
  the step keys walk the list in the order it was last shown, even with
  the panel closed. Source only (2026-12-11, `61e5181b22`;
  `src/components/watchlist/TableSettingsDialog.vue`); the ticker pill and
  the Super Search row are the guest-side checks, not driven. Since
  `bfc7a6c611` the Add columns list carries the same switch as a row,
  `Crypto change from 00:00 UTC`
  (`watchlist-settings-library-utc-day-toggle`, `aria-pressed` true on UTC
  day), under the 24h change column; it is the one account setting, so the
  `Crypto change window` control moves with it. Source only (2026-12-16,
  `435636987f`).

- `watchlist-feed-row` (Unmerged branch `daryl/feeds-as-symbols` at `305ba2736a`, driven 2026-12-22 on a local relay with sample feeds): a feed row shows its title, latest reading and dashes for volume and change, and follows a push within about 8 s. A feed the account cannot read shows a dash, its bare address and the reason (`watchlist-feed-access`: `private`, `removed by its owner`), never its title.
- `wl-symbol-panel-switch` (`f956ab0442`) the symbol panel under the list has
  a close button (`watchlist-symbol-panel-close-btn`), and the View menu
  (`watchlist-hotbar-view-btn`) has a `Symbol panel` check box that brings it
  back (`watchlist-hotbar-symbol-panel-btn`). Source only (2026-12-26, `66d0505d53`). Signed
  in: open a row, close the panel, open another row and expect no panel,
  then tick the box.
- `wl-cme-phone` (`7abe31e6fe`) on a phone the list shows saved CME markets
  with a delay chip (`mobile-watchlist-row-delay`) and the add search finds
  them. A row whose data terms are not accepted shows no figure on a computer
  or a phone, and a press opens the terms. Source only (2026-12-26, `66d0505d53`),
  `src/utility/watchlist/row-figures.util.ts`. Needs a signed-in session.
- `wl-followed-list` (`acd53d3a20`) a dashboard's list widgets and the add
  button on a post's price card follow the list this device shows, as the
  Scanner does. Source only (2026-12-26, `66d0505d53`).

- `wl-retired-row` (`69b4a850d9`) a saved row on a cTrader broker is not
  drawn and asks for no price; the other rows load. Source only (2026-12-27, `9ba696da18`), read from
  `tests/composables/watchlist/useWatchlist.removed-venue.spec.ts`. Needs a
  signed-in list that still holds such a row.
- `wl-known-hours` (`212a29486a`) a row for gold, silver, a main currency pair
  or some indices marks a shut market, and its tip says when it reopens
  (`watchlist-closed-tooltip-line`). Source only (2026-12-28, `51adabb614`),
  `src/components/watchlist/WatchlistSymbolCell.vue`. Signed-in only.
- `wl-row-fixes` (`c45917baa3`) a saved economic series stays in the list
  whoever publishes it, a saved option contract no longer stops the prices of
  the rows around it, and US stock tape rows (NYSE, NYSE Arca, NASDAQ) wear
  the closed mark out of hours. Source only (2026-12-29, `93419404a9`),
  `src/composables/watchlist/useWatchlist.ts`,
  `src/components/watchlist/WatchlistSymbolCell.vue`. Signed-in only.

## How to get to it (user POV)

- Click the watchlist icon (a list glyph) in the ticker bar — it is one of the six default pins.
- Or open the Panels menu and pick the Watchlist row.
- Or click the watchlist button in the chart legend, which adds the chart's own
  market to a list rather than opening the panel.
- Alt+Shift+W toggles the panel; Alt+W adds the chart's market.

## Driving it with control-kiyotaka

Preconditions: baseline from [chart boot](./chart-boot-and-data-plane.md). The
panel needs `:3000` — list CRUD rides `/api/v1/watchlists` through orange to
tharamine, while prices ride the v2 gateway. With `:3000` down the lists never
load; with the gateway down the rows render but every cell stays a dash.

- **`wl-open` — and read the state before you click.** The pane can already be
  open at boot for a signed-in desktop user, so a blind click CLOSES it. Read
  `aria-pressed` on the seat, or the store, first:

  ```bash
  ./control-kiyotaka browser eval \
    "(()=>{const P=document.querySelector('#app').__vue_app__.config.globalProperties.\$pinia._s;return JSON.stringify({open:P.get('panels').isOpen('WatchlistPane'),pressed:document.querySelector('[data-testid=tb-watchlist-toggle-btn]')?.getAttribute('aria-pressed')})})()"
  ```

  Open proves out as `panels.isOpen('WatchlistPane') === true` plus a
  `watchlist-pane` containing `.watchlist`. **Wait for `.watchlist`, not the panel
  chrome** — the body mounts only after the first chart paint, with a 30s cap.
  If the seat is missing (folded), the fallback door is `tb-panels-trigger-btn`
  then `tb-panels-row-watchlist`.
- **The guest wall is the one thing proven live here.** Driven on
  `2a1ed750db`: clicking `tb-watchlist-toggle-btn` left the panel shut and set
  `dialogStore.isAuthenticationDialogOpen = true` with
  `guestLoginFeatureId = "watchlist"`. `chart-legend-watchlist-btn` raises the
  same wall. A guest still SEES the seat and the Panels row — visibility is not
  permission, so do not read either as the feature being reachable.
- **`wl-add`** opens the shared symbol picker from `watchlist-add-symbol-btn`
  (absent on read-only lists). Fill `symbol-selection-search-input`, tick a row's
  `*-screener-checkbox-*`, then `symbol-selection-apply-btn`, whose label reads
  "Add (n)". **Nothing is written until Apply** — Cancel, Escape and click-outside
  all discard, which makes the discard path a good negative check.
- **`wl-remove`** is `watchlist-row-remove-btn` inside the row. It is
  opacity-hidden until hover and absent on read-only lists, and it ignores
  double-clicks. Undo lives in an 8s toast with no testid — match the text.
- **`wl-reorder` is real pointer events, not HTML5 drag.** Listeners are on
  `document` and a drag starts after 6px of travel (`DRAG_START_PX`), so a
  synthetic `dragstart` does nothing: press, several moves, release. The row's
  hover handle is `watchlist-row-grip` (source, not driven): a click on it opens
  the row menu, and Alt+Arrow also steps a row. It needs an owned list, no active
  filter or search, non-aggregated mode and 2+ rows. On drop the list flips to
  Manual sort — assert `watchlistPane.settings.sortByList[<id>].key === 'manual'`
  as well as the new order.
- **`wl-import`** avoids the OS file chooser via the paste path:
  `watchlist-hotbar-import-btn` → `watchlist-transfer-paste-link` →
  `watchlist-transfer-paste` + `watchlist-transfer-name` →
  `watchlist-transfer-paste-import`, then wait for `watchlist-transfer-open`.
  The parser caps at 256KB / 2000 entries and runs in the browser; only catalog
  lookups leave.
- **Row ids are the stored backend key, case-preserved.** `watchlist-row-<key>`
  where key is `EXCHANGE|RAWSYMBOL` exactly as stored — `POLYGON|AAPL/USD`,
  `COMEX|GC1!`, `HYPERLIQUID_HIP3|xyz:AAPL`, and three-part
  `POLYMARKET|<eventSlug>|<conditionId>`. `|`, `/`, `:` and `!` are all legal.
  Never compose one from a symbol you typed; read it off the DOM or the store.
  Group-coins mode changes them to `watchlist-row-agg:<class>:<NAME>`.
- **Rows are virtualized** — the DOM holds only the rendered window, so count and
  order from the store, never from `querySelectorAll`.
- **Proof.** For each change: the store read naming the list and its symbols, the
  row testid in the DOM, and a screenshot of the pane.

## Gotchas

- **Alt+W walls a guest — driven 2026-10-28.** Blur any field, click the chart,
  then `press Alt+w`: the sign-in wall rises with `guestLoginFeatureId =
  "watchlist"`. Alt+W now goes through the shared `addMarketToWatchlist`
  (`addChartSymbolToWatchlist.ts`), which answers `added`, `exists`, `guest` or
  `failed`.
- **Undo can say it could not undo (source).** The remove toast's Undo now
  returns a result (`watchlistRemoveUndo.ts`, `Watchlist.vue`): when the list
  was deleted after the removal, Undo reports that it could not restore the row
  rather than doing nothing. Not driven.
- **An agent cannot sign into this stack, so everything past the wall is
  unverified.** Driven 2026-10-23: submitting the login form for the local dev
  account does NOT do password auth by default — it sends a **6-digit sign-in
  code by email**, which the harness cannot read. On 2026-10-27 the wall's form
  also carried `login-signup-use-password-btn` and `login-signup-passkey-btn`, so
  a password path exists; no agent-usable credentials do, so the blocker
  stands. The account named in the operator's
  notes as the watchlist login behaves this way. Until someone supplies a code or
  an account that takes a password, `wl-lists`, `wl-add`, `wl-open-row`,
  `wl-remove`, `wl-reorder`, `wl-import` and `wl-limits` are all
  `verified-unreachable` with that as the unmet prerequisite. This caps every
  authed claim in the whole map, not just this entry.
- **Driving this mutates the real account.** Lists, symbols, order, sections,
  flags and notes all write to the server; pane settings PATCH user settings on a
  1.5s debounce; opening or closing the panel rewrites the workspace's terminal
  document; a pin writes user settings. Prefer a throwaway list and delete it;
  otherwise invert every change (or Undo within 8s) and restore the original list
  and panel state.
- **A plain row click has chart side effects.** It opens that market on the active
  chart and persists the workspace symbol. Use Shift/Cmd+click when you only mean
  to select.
- **Creating a list auto-opens the symbol picker.** Close it before asserting
  anything else.
- **The built-in lists are read-only.** Starter (`starter:overview` and six
  siblings), hotlists, sector and flagged views have no add button, no ×, no grip
  and no Remove in the row menu. A reorder or remove recipe aimed at one proves
  nothing — switch to an owned list first.
- **A signed-in but email-UNVERIFIED account hits the same gate with a different
  prompt**: `isVerifyEmailPromptOpen` rather than `isAuthenticationDialogOpen`.
  Asserting the auth dialog on such a lane fails even though the panel correctly
  stayed shut.
- **Starter lists contain governed CME rows** (`COMEX|GC1!`, `NYMEX|CL1!`). Those
  open the data-terms flow instead of the chart until the account is entitled.
- **Desktop only.** The panel is not offered on mobile; phones get a separate
  overlay with `mobile-watchlist-*` testids and no importer. Its price pill
  prints the plain number with no `$` (USD/JPY `158.04`); crypto indices
  (`$1.08T`, `60.51%`) keep their forms, and since `282e26fcb5` an outcome
  reads as a chance (`62.0%`), not cents (source,
  `src/utility/mobile/mobile-watchlist-display.util.ts`).
- **The in-repo doc is stale on reorder.** `docs/features/workspace/watchlist.md`
  says Manual sort must be chosen first; the code lets any sort reorder and flips
  to manual on drop. Trust the code.
- **Another tab can change the lists underneath you.** The store re-reads on tab
  focus and on collab `WATCHLISTS_CHANGED` hints, so do not leave a second driver
  attached.
- **An absolute `24h chg` column joined the library (source, `625bc087a5`;
  read on `215896e614`, not driven: signed-in only).** Its key is
  `chg24hAbs`, in the `price` group, sortable, signed at the price's decimals,
  and not in the default set; add it from the table settings with
  `watchlist-settings-column-chg24hAbs-toggle` (the library is
  `watchlist-settings-column-library`, the shown list
  `watchlist-settings-shown-list`, a row's remove
  `watchlist-settings-column-<key>-remove-btn` and its grip
  `watchlist-column-grip-<key>`). The wall was re-driven 2026-11-03 on
  `215896e614` from `tb-panels-row-watchlist` (`watchlist`).
- Prior art worth reading before writing a new rig: `qa/watchlist-v2/rig-lib.mjs`
  carries open helpers and store probes.
