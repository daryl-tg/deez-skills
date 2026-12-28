# kiyotaka-frontend verification map

The maintained source for verifying user-facing chart behavior. Read this index
before driving, then use the matching feature file as the recipe.

Maintenance pass: 2026-12-29 (nightly). **Source only, not driven.** `aside
guide` reported a newer CLI (`2.26.1229.110` over `2.26.1220.1820`), and
updating Aside is the operator's call, so no browser step ran and no lane was
started. Source read on `origin/main` `93419404a9`, 51 commits past
`51adabb614`. **Corrected from source:** Agents is `Connect your AI`
(`connect-ai-window`); the newest release is `4.70.0` and `?whatsnew=latest`
opens its own window (`release-ai-window`, `set-notes`, `set-weekly-roundup`);
Volume Footprint is no longer refused on every range and tick chart
(`int-range-charts`, `sym-footprint-built-bars`); `Post to Discord` is behind
`integrations`; the Discord and Telegram connect pages; an author's large
number is all time (`ind-author-stats`); which venues show open interest and
funding (`tb-oi-funding-by-venue`). **New, source only:** clan trade history,
layouts opened as a try, a funding clock per market, bonds on published days,
alerts to Discord and Telegram, Paper starting at the first use, and the older
screens left over from last night: the marketplace's collection, seller,
checkout and payout pages, the sell wizard, Board settings and clan settings.
No row was live-verified tonight.

Maintenance pass: 2026-12-28 (nightly). **Source only, not driven.** `aside
guide` reported a newer CLI (`2.26.1224.1830` over `2.26.1220.1820`), and
updating Aside is the operator's call, so no browser step ran and no lane
was started. Source read on `origin/main` `51adabb614`, 81 commits past
`9ba696da18`. **Corrected from source:** the experiments to pin before a
check (Baseline preconditions: two are gone, three now cover everyone, one
is new); the starting interval buttons are `5m`, `15m` and `1h`
(`int-starting-row`); a held release reaches every desktop browser
(`boot-held-version`); the Integrations door (`integrations-door`); the
desktop futures screens that were deleted. **New, source only:** Telegram
(`connect-telegram`, `share-telegram`), wheel-click delete
(`dt-wheel-click-delete`), closed hours for gold and forex
(`boot-known-hours`), an author's rebuilt Stats, launch flags for guests,
and 26 older screens this table had missed, most of them on the Board,
in sharing and on the phone. No row was live-verified tonight.

Maintenance pass: 2026-12-27 (nightly). **Source only, not driven.** `aside
guide` reported a newer CLI (`2.26.1224.1830` over `2.26.1220.1820`), and
updating Aside is the operator's call, so no browser step ran and no lane
was started. Source read on `origin/main` `9ba696da18`, 231 commits past
`66d0505d53`, most of them removals. **Gone from the product:** cTrader
(`rp-ctrader-ended`), swaps on Robinhood Chain, the `/v2` gateway wire and
its flag, every launch window older than 4.66.0 except 4.57.0, and the
Black Friday sale. **Corrected from source:** how to replay a launch window
(`set-notes`), the `lean-scripts` experiment (now half of all browsers, with
a new key), three more experiments to pin before a check (Baseline
preconditions), the down page's scope and words (`boot-down-page`), the clan
menu, and a chart type read that no longer exists. **New, source only:** 20
rows for the 231 commits and 14 for older screens this table had missed. No
row was live-verified tonight.

Maintenance pass: 2026-12-26 (nightly). **Source only, not driven.** `aside
guide` reported a newer CLI (`2.26.1224.1830` over `2.26.1220.1820`), and
updating Aside is the operator's call, so no browser step ran and no lane
was started. Source read on `origin/main` `66d0505d53`, 124 commits past
`27d9246f9e`. **Corrected from source:** dashboards are behind the
`wrun-dashboards` flag, which a dev lane turns on by itself (dashboard rows,
`ss-new-doors`); `New feed` is hidden from every door (`ss-social`); an
article address has a guest page of its own (`omg-article`); voice control's
key and gate (`voice-control.md`). **New, source only:** the editor's `New in
wrun` page, script cost tips, table looks, paid clans, sessions on crypto
charts, the watchlist's symbol panel switch, and the Options desk's leg
editor. **Older screens this table had missed:** 15 rows, found by comparing
page, dialog and panel file names with this map, among them
cluster search, copying indicators between charts, Hyperliquid margin and
leverage, and the market data agreement page. No row was live-verified
tonight.

Maintenance pass: 2026-12-25 (nightly). **Source only, not driven.** `aside
guide` reported a newer CLI (`2.26.1224.1830` over `2.26.1220.1820`), and
updating Aside is the operator's call, so no browser step ran and no lane
was started. Source read on `origin/main` `27d9246f9e`, 67 commits past
`f8c62fa04d`. **Corrected from source:** `?whatsnew=latest` opens the weekly
roundup, not the What's new window (`set-whats-new`); the newest release is
`4.69.0` (`set-notes`); older launch windows no longer open at boot
(`rp-screeners-launch`); range and tick charts run scripts that read the
bar's open time or closed coarser candles (`int-range-charts`,
`ind-built-bars`); a clan invitation key has 12 characters, so the old
recipe could not work (`omg-clan`); the clan beta line names the account
(`omg-clan-beta`). **New, source only:** dashboards (six rows, no guide
yet), the weekly roundup, Integrations, the CME contract form, Creator feeds
home, feed slots, an agent's draft in the editor, Indicator feedback and
author stats, a stock's 24 hour volume, Hyperliquid sub-accounts, paper
expiry, strategy webhooks, and Board and clan changes. No row was
live-verified tonight.

Maintenance pass: 2026-12-24 (nightly). **Source only, not driven.**
`aside guide` reported a newer CLI (`2.26.1222.1922` over
`2.26.1220.1820`), and updating Aside is the operator's call, so no
browser step ran and no lane was started. Source read on `origin/main`
`f8c62fa04d`, 82 commits past `be62323078`. **Corrected from source:** a
clan opens in its Lobby, with rooms and places on the left and no wall
tabs (`ss-social`); the drawing bar has Lock and the three recent line
colours again (`dt-toolbar`); `Guest mode` shows on every signed-out lane
(`boot-guest-mode-btn`), so it no longer tells you the lane has a guest
token; CME data is sold as two halves with a Plus price (`plans-page`);
the Board says post where it said om; alerts draw an alarm clock. **New,
source only:** the settlement close and its `SET` button, the footer's
open space, top bar numbers on their way, a closed swap's reopening, the
kept zoom, the line chart's dot, `Add alert on` with every indicator, the
panels' one close X, a reducing order without kept exits, Post to
Discord, `/connect/discord`, a guest on a profile link, theme undo. No
row was live-verified tonight.

Maintenance pass: 2026-12-23 (nightly). **Driven, in part.** The first
live pass since 2026-12-18, on `origin/main` `be62323078`, 81 commits
past `38b24349f1`, lane `18150`, a no-session lane driven with
agent-browser (Aside would not connect), backend unreachable. Aside's
CLI is current again, but `aside repl` could not connect to its own
daemon, so agent-browser drove. **Proved live for the first time:** date
ranges, the Elliott `Degree` and fib `Fill`, Hide in the more menu,
`Escape` on a measure, range and tick charts, the redesigned Screener
with its watchlist line, row menu and Undo, the feeds catalogue, and
`/pricing`. **New:** the Screener's Chart view, the Drawing options
menu, one Stats panel, the shorter axis menus, a wheel over a control.
**Corrected:** the plans door opens a dialog, colour swatches are one
button each, Lock is in More, a date range draws at most 450 candles,
the Panels menu has 14 rows. **Removed:** the Black Friday card and
doors, the chart menu's Alert lines submenu. **Not driven:** anything
signed in, voice, the feed rigs, bonds.

Maintenance pass: 2026-12-22 (nightly). **Source only, not driven.**
`aside guide` reported a newer CLI for the fourth night
(`2.26.1220.1820` over `2.26.1215.1717`), and updating Aside is the
operator's call, so no browser step ran and no lane was started. Source
read on `origin/main` `38b24349f1`, 43 commits past `bf2f6b1f7b`.
**Removed from the product:** the Pulse page, the beta invite and mobile
unsupported pages, the top bar's Board button, and the Wrapped card's
separate share buttons. **Corrected from source:** the Wrapped share
studio (`boot-wrapped`), Futures' More button (`rp-screener-futures`), the
Options arrow (`rp-options`), a feed's record and Report (`feed-record`),
date ranges (`boot-date-ranges`). **New, source only:** the plans door and
`/pricing`, the bars' held seats, pushed items on their own market, the
Screener's watchlist limit, row menu, More tools and wrun scan, the
Screeners launch window, bond prices, the bond info card, the feeds
catalogue, feed page, feed alert and seller screens, `Escape` on a
measure, refused Indicators in the add-alert menu, and four indicator
settings cards. No row was live-verified tonight.

Maintenance pass: 2026-12-21 (nightly). **Source only, not driven.**
`aside guide` again reported a newer CLI (`2.26.1218.1125` over
`2.26.1215.1717`), and updating Aside is the operator's call, so no
browser step ran and no lane was started. Source read on `origin/main`
`bf2f6b1f7b`, 29 commits past `05209501ae`; no route was added, the
`options-desk` flag graduated (`c9cdc86e7f`), and the engine pin moves to
`1329.212`. **Corrected from source:** the Options desk and main page
open for any signed-in session once its flag answers are in, with no
override (`rp-options`, `rp-options-payoff`); the crypto Screener markets
read `Cryptocurrencies`, `Perps & spot` and `Memecoins` (`rp-etf`); a
member's clan page is the wall first, with no band and no chat
(`ss-social`); the clan trades sheet adds Lighter. **New, source only:**
the Elliott `Degree` and the fib `Fill` switch, `Hide` in the drawing
toolbar's more menu, the redrawn security info card
(`sym-security-info`), saved candles kept for extended-hours stocks, a
date range press that lights at once, impossible Screener figures as
`—`, Memecoins prices in their quote token, Ownership's shared-spot
cards and filed line, Portfolio's cold open and totals, the payoff
table's narrow form, an alert summary's level, a dotted broker symbol's
grouping key, a footprint saved on a smaller interval, article cards and
the block menu, a disconnected shared account's row, feed history kept
on the device, a feed's record and Report, and the screenshot failure
toast. No row was live-verified tonight.

Maintenance pass: 2026-12-20 (nightly). **Source only, not driven.**
`aside guide` again reported a newer CLI (`2.26.1218.1125` over
`2.26.1215.1717`), and updating Aside is the operator's call, so no
browser step ran and no lane was started. Source read on `origin/main`
`05209501ae`, 20 commits past `1933c0df9f`; no route, flag or Super
Search provider changed, and the engine pin moves to `1329.211`.
**Corrected from source:** bond search lists one row per yield with its
yield and bp move, hides the index twin, and the quick dropdown has a
Bonds tab (`sym-bonds`); the futures Screener opens on `Popular` beside
`Gainers` and `Losers`, its Overview adds 1W, 1M and 3M, and More is not
drawn there (`rp-screener-futures`); the Board's call pill reads `Notify
me` and `Notifying`, and its right column follows the feed with
`social-board-page-side-column` in place of `-side-scroll` and
`-side-body` (`ss-social`). **New, source only:** the Screener's wrun
table as a Plus row, one-line Screener page rows and the testers' fixes,
a pair typed whole opening itself, the list glyph on the Watchlist
button, a held price axis row that takes no click, an alert edit that
keeps its stored level, a no-time release on its own date's candle,
Congress trades by trade date, named call notices and call charts on
every market, the footprint lens and Replay's hover cards on engine
`1329.211`, and the account records re-read. No row was live-verified
tonight.

Maintenance pass: 2026-12-19 (nightly). **Source only, not driven.**
`aside guide` reported a newer CLI (`2.26.1218.1125` over
`2.26.1215.1717`), and updating Aside is the operator's call, so no
browser step ran; `doctor` on lane `18140` also failed twice on machine
load (32.9 on 10 cores, `OVERLOADED`) and on the backend and catalog
lines (the proxy to `dboons-nutz` unreachable, `/scripts/query` `502`;
transform ok, the v2 gateway reachable). Source read on `origin/main`
`1933c0df9f`, 111 commits past `e807755591`. **Corrected from source:**
the footer's calendar button is `Date ranges` and opens the range dial
(Go to date is its last row); the countdown corner reads `aria-pressed`
`false` while held and says why; the Calendar page's search and its
`High`, `Medium`, `Low` level sit on the week line; `Price only` is
`Live price` and a US stock opens on it without the add-on; the bond
venue reads `ICE`; the `cme-user-scripts` flag is retired; a feed card
lists the whole stack and `feed-event-more` is gone; the Products menu
leads with ETFs; the engine pin is `1329.210`. **New, source only:** the
Breadth, Positioning and Portfolio pages, Ownership marks and panel, the
Options payoff table, the CME futures Screener and the redesigned
Screener page, typed formula chains, footer date ranges, the holiday hat
and snow, and Wrapped's share card on return. No row was live-verified
tonight.

Maintenance pass: 2026-12-18 (nightly). **Live again, through Aside's
REPL, for the first time since 2026-12-06.** Aside is now `2.26.1215.1717`,
the CLI the last eleven nights were waiting on. Its incognito window
was not open in the profile, so the drives ran in Aside's regular window
against the lane origin, which carries no sign-in (every boot read
`Free`, `Guest Workspace` and no session). Source read and driven on
`origin/main` `e807755591`, 72 commits past the 2026-12-17 tree
`a3d2fa60f4`. Lane `18140` in a detached worktree; `doctor` failed twice
on the backend and catalog lines only (the proxy to `dboons-nutz`
unreachable, `/scripts/query` answered `502`; transform ok, chart-schema
not aliased, the v2 gateway reachable, load 14.6 on 10 cores), so the
guest lane was driven and the backend reads failed as expected. Driven:
boot (250 bars cold in 26 s, warm in 3 to 5 s with VWAP), the ticker, the
V2 symbol dialog and an `ETHUSDT` search, the Indicators store landing,
Super Search's theme rows, the chart menu's settings panel, the
Watchlist and Indicator editor email cards, the Orderbook ladder, the
Panels menu, the Tape, a trend line with its floating bar, the clip and
om not-available pages, and the frames of `/calendar`, `/world`, `/etfs`
and `/etfs/SPY` (World, ETFs and the fund page failed to load with the
backend down; the Calendar drew no rows). **Corrected from the drive:**
the Calendar page is a root address now (`/chart/calendar` redirects to
`/calendar`, `b5470a23de`), and the Super Search capsule reads `Search or
ask anything ⌘K`, not `Ask anything ⌘K`. **Corrected from source:**
Charts Wrapped plays over the chart (`820006d325`; `wrapped-page` and
`src/pages/WrappedPage.vue` are gone, `/wrapped` is a link that lands on
the chart, which the drive confirmed), Big Trades draws on tick charts
(`27e89644ee`), and the engine pin is `1329.208`. New from source:
government bond yields behind `bonds-otc` (`sym-bonds`; the override did
not light it on this lane because the flags fetch never answered), one
Recents row per market, the VRVP's row layout, tick and range chart
fixes, contract-roll drawings, the Options desk's own-expiry pricing,
the Screener's label search, the Board fixes and the stream health
capsule. Not driven: the feed rigs, voice (not guest-reachable), and
everything behind a flag or a sign-in.

Maintenance pass: 2026-12-17 (nightly). **Source only: no live drive.**
Source read on `origin/main` `a3d2fa60f4`, 133 commits past the 2026-12-16
tree `435636987f`. Aside reported a newer CLI (`2.26.1215.1717` over the
installed `1.26.1126.1735`), so no browser step ran for the eleventh
night. The lane `18140` came up in a detached worktree (build
`local-mxqm9k9f`), and `doctor` failed twice on the backend and catalog
lines only (the proxy to `dboons-nutz` unreachable, `/scripts/query`
answered `502`; transform ok, the v2 gateway reachable, load 20 on 10
cores). **The Layouts window is a sidebar dialog now** (`fa980bec9c`):
of the 1,848 handles this map quotes, the four that the 2026-12-16 tree
had and this one lacks are all its own (`layouts-tab-my-workspaces`,
`layouts-tab-community-browse`, `layouts-search-input`,
`layouts-dialog-close-btn`); the settings guide names the replacements.
**A US fund has its own page** at `/etfs/<TICKER>`, and `/screener/etfs`
opens for a guest with the Screener flag off (`687680df06`), so the notes
sending both to the chart or to `/` are corrected. The delta rows now draw
on CME and US stock tick charts, and a person's own Indicator can run on a
range chart; last night's notes refusing both are corrected. New from
source: Charts Wrapped 2026 (`/wrapped`, dark), the tick charts launch
window, a greyed Super Search row's reason, Go to date on a tick chart and
centred on stocks and forex, the shared-chart capsule's X, the Options
desk's column and sheet fixes, and the Board's composer and waiting-oms
fixes. The watch events guide gained its way-in section. Not user-facing:
the /v3 moves, most engine pins and the dock colour and spacing batch.

Maintenance pass: 2026-12-16 (nightly). **Source only: no live drive.**
Source read on `origin/main` `435636987f`, 67 commits past the 2026-12-15
tree `5bb4b10984`. Aside reported a newer CLI (`2.26.1215.1717` over the
installed `1.26.1126.1735`), so no browser step ran for the tenth night.
The lane `18140` came up in a detached worktree (build `local-mxp5lxfg`),
and `doctor` failed twice on the backend and catalog lines only (the proxy
to `dboons-nutz` unreachable, `/scripts/query` answered `502`; transform
ok, the v2 gateway reachable, load 17 on 10 cores). **The Markets page is
now World at `/world`** (`e97965bf28`): a globe of every country leads it,
its US stocks, Treasury yields and ETFs sections are gone, country pages
are `/world/<slug>`, every `/markets` and `/economy` address redirects
there, and the pages have no Back button. On a lane the World and ETFs
addresses lose `/chart`. Of the 2,233 handles this map quotes, two that
the 2026-12-15 tree had are gone from source: `mh-hero-map` and
`mp-page-back`. **Tick charts changed most:** CME contracts and US stocks
now scroll back through stored bars, VWAP, the volume profiles and the
delta rows run on them, and Volume candles are allowed, so yesterday's
notes refusing those are corrected. New from source: the Calendar page (a
guest gets it), the shared-chart capsule, a shut market's word under the
price, typed keys kept for the symbol dialog, text on a fib level, a
template's words, the Ruler under Hide all, the call as a post and Track
in place, whole join requests, the ETF launch window, the session
notice's words and the watchlist's UTC-day row. Not user-facing: the /v3
moves.

Maintenance pass: 2026-12-15 (nightly). **Source only: no live drive.**
Source read on `origin/main` `5bb4b10984`, 39 commits past the 2026-12-14
tree `d6a48d4bcd`. Aside reported a newer CLI (`2.26.1213.1715` over the
installed `1.26.1126.1735`), so no browser step ran for the ninth night.
The lane `18140` came up in a detached worktree with the operator's
`.env.local` linked in and a fresh `pnpm install`, and `doctor` failed
twice: machine load 48 on 10 cores (`OVERLOADED`), the backend proxy to
`dboons-nutz` unreachable and `/scripts/query` answering `502`; transform
ok, chart-schema served from `node_modules`, and the v2 gateway name
resolved only through the tailnet resolver (`doctor` printed the
`KIYO_BROWSER_ARGS` map). **The Economy page is gone** (`b46fc49513`):
`/economy`, `/economy/<slug>` and `/economy/countries` now redirect into
the Markets page and a new country page (`/markets/<slug>`, `country-page`
with parts), so the 2026-12-13 Economy handles (`economy-page`,
`economy-ranking`, `economy-world-map`) are wrong. The ETFs page was
redrawn (`c2f42f95b6`, `bddefa8de1`) and every 2026-12-14 `ep-*` hero
and card handle is gone. VRVP now runs on range charts (`2fccc35cf0`,
engine `1329.185` reports `builtBarsProfileWindowLevel` 2), so last
night's refusal note is wrong. New from source: tick charts on US stocks
(Trades feed), crypto tick charts scrolling back through stored bars, a
person's own Indicator on a tick chart, clan trades on the Board (panel,
chart layer, sharing sheet with Hyperliquid, NinjaTrader, Bybit and
Binance), the Post dialog's Article and Call tools and the call maker's
bar sizes, the people-only `@` list, the Options desk's drag line and
Close, the locked `Show on` chip's real fix, extended-hours Price only
stock bars on the 04:00 grid, and the RTH/ETH flip keeping the view's
edges. Not user-facing: the /v3 moves, the poll and live-pace changes.

Maintenance pass: 2026-12-14 (nightly). **Source only: no live drive.**
Source read on `origin/main` `d6a48d4bcd`, 33 commits past the 2026-12-13
tree `597a708095`. Aside still reported a newer CLI (`2.26.1210.2014`
over the installed `1.26.1126.1735`), so no browser step ran for the
eighth night. The lane `18140` came up in a detached worktree with the
operator's `.env.local` linked in and a fresh `pnpm install`, and
`doctor` failed twice on the backend and catalog lines only (the proxy
to `dboons-nutz` unreachable, `/scripts/query` answered `502`; transform
ok, the v2 gateway reachable). The lane's HTML named the build
`local-mxma9ia9`. Parts of the Board redesign came back behind
`om-social-network`: the redesign's desktop menu look with four rows,
the Settings list page, the two-pane Articles place, the right column's
boxes, and on a phone the `Board` slot (`mobile-nav-btn-Board`), the
Places page `/home/places` (`social-places-page`), `/home/search`, the
Home head (`social-home-face`) and one notification center; the
2026-12-13 note calling those handles gone is wrong on this tree. The
desktop X-frame groups, hidden messages and the one messenger window
stay gone, and the wall's Replies tab was never removed. New from
source: the ETFs page (`/etfs`, first in the Products menu), Options
doors that carry their chart, the Strike heading's reverse order, the
Volatility curve's put and call sides, the Options launch window,
Bold and Italic on every drawing with text (engine `1329.180`),
`Alt+Shift+E` for trading hours, the full chart clock, the indicator
settings window on one ground, and range charts' undo keeping Phantom
bars. VRVP on range charts stays refused: the `1329.180` build carries
no `builtBarsProfileWindowLevel`.

Maintenance pass: 2026-12-13 (nightly). **Source only: no live drive.**
Source read on `origin/main` `597a708095`, 36 commits past the 2026-12-12
tree `4feda540a8`. Aside still reported a newer CLI (`2.26.1210.2014`
over the installed `1.26.1126.1735`), and its update is the operator's
call, so no browser step ran for the seventh night. The lane `18143` came
up in a detached worktree with the operator's `.env.local` linked in and
a fresh `pnpm install` (11 s), and `doctor` failed twice on the catalog
line only (`/scripts/query` answered `502`, the backend proxy to
`dboons-nutz` unreachable; the v2 gateway resolved). The lane's HTML
named the build `local-mxl1yas4`. The 2026-12-11 Board redesign is taken
back out (`49e7a4c6dd`, `93a78bd12d`), so everything the 2026-12-12 pass
added for it is gone: the X-frame groups, hidden messages, the phone's
Board slot and Places page, the one chat window and the in-app symbol
link's Back. The handles `social-page-group-*`, `mobile-nav-btn-Board`,
`social-home-face`, `social-places-page` and `social-messenger-back` are
gone from source. Corrected from source: the Products menu leads with
`Markets` for every desktop reader, so a guest now gets the door; tick
charts gain `1T` and `10T` and take Heikin Ashi; range charts run 17
more built-ins, VWAP, the FRVP tool and `Phantom bars`; the ETF screener
drops its delayed note and re-reads every minute. Guides gained source
notes: the Markets and Economy pages (panels `rp-markets-pages`), the
Options main page tiles, the alert Trigger's keys (drawing tools) and the
watchlist import's formula rows.

Maintenance pass: 2026-12-12 (nightly). **Source only: no live drive.**
Source read on `origin/main` `4feda540a8`, 75 commits past the 2026-12-11
tree `61e5181b22`. Aside still reported a newer CLI (`2.26.1210.2014`
over the installed `1.26.1126.1735`), and its update is the operator's
call, so no browser step ran for the sixth night. The lane `18131` came
up in a detached worktree with the operator's `.env.local` linked in and
a fresh `pnpm install`, and `doctor` failed twice on the catalog line
only (`/scripts/query` answered `502`, the backend proxy to `dboons-nutz`
unreachable); the v2 gateway resolved again (it did not on 2026-12-11).
The lane's HTML named the build `local-mxjq1s2u`. No handle the map
quotes is gone from source since `61e5181b22`. Corrected from source:
a guest at `/options` now lands on the sign-in page with `redirect`, not
Error404; Products lists Options first with no `Tools` head; a single
refused range size says why in its own title and the range source rule
changed; the Deriv venues wear the Deriv icon, not letter discs; the
grey banner's `Version:` names the build id; Thin bars shows only where
the engine draws it and defaults on. Guides gained source notes: the
Board on X's frame, the Board on a phone, the chart's one chat window
(settings), the saved view that brings back a deleted drawing (panels)
and the desk's `?move=` link.

Maintenance pass: 2026-12-11 (nightly). **Source only: no live drive.**
Source read on `origin/main` `61e5181b22`, 144 commits past the 2026-12-10
tree `bf129a8550`. Aside still reported a newer CLI (`2.26.1209.2245` over
the installed `1.26.1126.1735`), and its update is the operator's call, so
no browser step ran for the fifth night. The lane `18110` came up in a
detached worktree with the operator's `.env.local` linked in and a fresh
`pnpm install` (8 s), and `doctor` failed twice: the catalog line
(`/scripts/query` answered `502`, the backend proxy to `dboons-nutz`
unreachable) and, new tonight, the v2 gateway
(`tsdb-gateway.int.ore.kiyotaka.ai` did not resolve on the system or the
tailnet resolver), so even a guest lane would draw no candles. One handle
the map quoted is gone from source: `social-cards-call-form` (the Call
form became the call card and the call maker). Corrected from source: the
Screener, the Options desk and main page, and the Calendars panel are now
dark behind `screener-all-markets`, `options-desk` and `calendars-panel`
(the Events and Earnings panels are back with the flag off); Chart
settings' pages are a side list, not a tab strip; a fresh toolbar pins
Replay; the Board's call tools draw a claim and open its card. Guides
gained source notes: range and tick charts (ticker bar), the fired alert
row and Enter to set (panels), and the crypto change window (watchlist).

Maintenance pass: 2026-12-10 (nightly). **Source only: no live drive.**
Source read on `origin/main` `bf129a8550`, 159 commits past the 2026-12-09
tree `e86b5bebe9`. Aside still reported a newer CLI (`2.26.1208.708` over
the installed `1.26.1126.1735`), and its update is the operator's call, so
no browser step ran for the fourth night. The lane `18120` came up in a
detached worktree with the operator's `.env.local` linked in and a fresh
`pnpm install` (10 s), and `doctor` failed twice on the catalog line only
(`/scripts/query` answered `502`, the backend proxy to `dboons-nutz` was
unreachable, the gateway name resolved; load 10.5 on 10 cores). Two
handles the map quoted are gone from source: `clan-guest-take-seat-btn`
and `clan-guest-not-now-btn` (an invitation is now a page of its own).
Corrected from source: the clan guest page's invitation and failed state,
the post and clip guest pages' state page, the clip page's sign-in doors,
the Super Search `explore` row (removed with the Explore place), the
Plus card's backtest line, Chart settings' Reset, the ETF screener (now
the Screener) and the `Pre` and `After` tag (the watchlist row's price, no
tape seed). Guides gained source notes: the Screener and the `Products`
menu, the Options main page and desk, the Calendars panel and alerts from
typed words (panels); the parity rows, the state page and the sign-in
fallback (settings); the Deriv venues (symbol search); the late tick and
the history bucket round (boot); the legend row through a mode gate
(indicators); and the copy forms (drawings).

Maintenance pass: 2026-12-09 (nightly). **Source only: no live drive.**
Source read on `origin/main` `e86b5bebe9`, 77 commits past the 2026-12-08
tree `5affe8a380`. Aside still reported a newer CLI (`2.26.1208.708` over
the installed `1.26.1126.1735`), and its update is the operator's call, so
no browser step ran for the third night. The lane `18124` came up in a
detached worktree with the operator's `.env.local` linked in and a fresh
`pnpm install` (12 s), and `doctor` failed twice on the catalog line only
(`/scripts/query` answered `502`, the backend proxy to `dboons-nutz` was
unreachable, the gateway name resolved; load 10 on 10 cores). One handle
the map quoted is gone from source: `clan-guest-code-field` (drops are
removed). Corrected from source: the clan guest page (no drops, no code
field, an invite that asks to join), the Alerts panel's signed-out state
(`Sign in to see your alerts`, no longer `No alerts yet`), the CFD alert
wording (price and Indicator alerts) and the CFD venue's gateway rule
(every signed-in account, and a server venue list). Guides gained source
notes: the Board's call tools (settings); the GEX Profile's numbered
levels, move lines and label background, the reset colours and the
slow-pause tick (indicators); known candle times for old drawings and the
Cypher ratios (drawings); the Pre and After seed, pop-ups waiting for a
menu, ratio zoom on the scales and the live feed redial (boot); alert
load failures and the per-tab toast (panels); and a broker row's flag,
note and name with the settings save order (watchlist).

Maintenance pass: 2026-12-08 (nightly). **Source only: no live drive.**
Source read on `origin/main` `5affe8a380`, 69 commits past the 2026-12-07
tree `a9e024b20f`. Aside still reported a newer CLI (`2.26.1207.418` over
the installed `1.26.1126.1735`), and its update is the operator's call, so
no browser step ran. The lane `18124` came up in a detached worktree with
the operator's `.env.local` linked in and a fresh `pnpm install` (11 s), and
`doctor` failed on the catalog line only (`/scripts/query` answered `502`,
the backend proxy to `dboons-nutz` was unreachable). Every map handle that
existed on the 2026-12-07 tree still exists. Guides gained source notes:
the favourite bar's hide `Undo`, a paste that selects its copies and the
drawing save chain (drawings); the formula row's Add symbol door, pair mark
and Rename, the figure floor and the socket-down poll (watchlist); keys of
any script, the picker chip and favourites prices (symbol search); the
layout tab hover card, replay's Space, the Explore row and the plan card's
`strategy backtest` (settings); CFD alerts, the overnight ETH hint and the
rules write conflict (panels); the guest GPU shapes drawer and the Firefox
arm, venue hover names (indicators); the US stocks night session, the
history window and the stored-edit conflict bar (boot); and the new clan
guest page `/clan/<slug>` (om page).

Maintenance pass: 2026-12-07 (nightly). **Source only: no live drive.**
Source read on `origin/main` `a9e024b20f`, 42 commits past the 2026-12-06
tree `f3e42e8cc2`. Aside, the browser driver this machine requires, reported
a newer CLI (`2.26.1207.418` over the installed `1.26.1126.1735`), and its
update is the operator's call, so no browser step ran. The lane `18124`
came up in a detached worktree with the operator's `.env.local` linked in
and a fresh `pnpm install` (9 s), and `doctor` failed on the catalog line
only (`/scripts/query` answered `502`, the backend proxy to `dboons-nutz`
was unreachable, the gateway name resolved). No testid the map quotes was
removed. New rows are source-supported and pending; four guides gained
source notes (drawing settings window layer, the Elliott `Line` switch, a
position's `Price labels`, the held kind-rows slot, the list shape, the
ticker-shaped aliases, the What's new window, a formula watchlist row, the
bell's busy press), and the om page's flag gotcha is corrected
(`public-om-pages` is deleted).

Maintenance pass: 2026-12-06 (nightly). Source read and live drive on the
same tree, `origin/main` `f3e42e8cc2`, 475 commits past the 2026-12-05 tree
`5e29a3a700`: a design-system and copy round (about 410 commits: dialogs,
menus, settings kit, toasts, sentence case, about 1,050 changed English
strings) plus the night's features. The lane was `18124` in a detached
worktree, with the operator's `.env.local` linked in and a fresh `pnpm
install` (12 s). Load was 4 to 10 on 10 cores.

**A no-session pass, driven through Aside.** The backend proxy to
`dboons-nutz` was unreachable and `/scripts/query` answered `502`; the
tracked `doctor` failed on its catalog line only, and the gateway name
resolved. The live feed never ticked on this lane (the price held at
`48,227.9`), so every boot met the connection strip. Every map handle was
checked against the new tree: one was gone (`voice-control-mic-dot`).

Driven:
- The drawing **settings window** (`c0a0a98b58`): tabs beside the drawing,
  `Add level` (`04fe475af0`), `Advanced…` to the Objects detail page, and
  a Long Position **reversed** to a Short (`0fef576951`); Clone reads
  `Duplicate` (`09115d0ec9`).
- The **Settings nav** in `ACCOUNT` / `APP` / `HELP` groups, a desktop
  `Appearance` page, `Language` for the old Preferences page, and Apple
  key glyphs; Release notes still lead with `4.62.0`.
- **Chart settings as a tab strip** (`3ee2abb6b8`) with a glyph `Reset to
  defaults`; `chart-settings-root` is hidden on desktop now.
- The sentence-cased **walls** (`Verify your email to unlock Indicator
  editor`, `… Watchlist`) and the **bottom-centre action toast** (`Lite
  charts off. … Undo`).
- The connection strip's **`stall` and `long`** waits, under the grey
  `Connection lost. Reconnecting…` banner, for the first time.
- The **public om page** signed out (`a89421094f`): not-available and
  failed states, at the host root.
- Smoke: boot (250 bars in 6 s), Super Search, the Indicators dialog.

Product gap: the layout tab keys' two shortcut rows (`defcf26546`) are not
on the Keyboard shortcuts page; the key itself is taken.

Not reached: the stopped-live capsule (the strip outranks it on a silent
lane), the signup modal's new copy (no guest token), and every signed-in,
flagged or broker change of the night (bell, Board door, clans, watchlist
interior, GEX, CFD Fusion, Pulse and trade settings, house confirm).

Maintenance pass: 2026-12-05 (nightly). Source read and live drive on the
same tree, `origin/main` `5e29a3a700`, 48 commits past the 2026-12-04 tree
`395a5ed78f`. The lane was `18124` in a detached worktree, with the
operator's `.env.local` linked in and a fresh `pnpm install` (10 s). Load
was 5 to 13 on 10 cores.

**A no-session pass again, and the first one driven through Aside.** The
backend proxy to `dboons-nutz` was unreachable and `/scripts/query`
answered `502`; the tracked `doctor` failed on its catalog line only. The
gateway name resolved on the system resolver, so no host map was needed,
and Aside's REPL drove every step (`openTab`, `evaluate`, `mouse`,
`screenshot` printed as base64 on stdout). Each REPL call is a fresh
incognito session: no tab or binding survives to the next call, so every
step reopens the lane and waits for candles inside its own 120 s.

Driven:
- A wrun Indicator's **docked side table and its row pick** (`99a972b2e7`):
  `?wrunDev=1` and `__wrunDev.add('sma-dock-select')` drew an `Averages`
  strip at the right edge, and clicks moved the pill from SMA 20 to SMA 50
  to SMA 200 with only that line drawn.
- A **greyed axis menu row shows no check** (`76e87ad4f6`): `Pre/post
  market price label` on BTC-USD.
- The signed-out **`/chart/new?symbol=` link** still lands on `/chart/`
  with its market (`9270815433` only changes the signed-in boot).
- The top bar's screenshot button reads `Screenshot` with a Lucide camera
  (`784f86a727`).
- Smoke: boot (250 bars with VWAP), the Watchlist wall, the Indicators
  dialog (`Couldn't load all official indicators` with the catalog down),
  Super Search, and the AAPL footer's RTH to ETH pick.

Not reached: the `Guest mode` button (a guest-token session only until
`31d378fdfb`), the
hours choice across session families (no CME row on this seat), the legend
chip fit (a guest AAPL pane carries one chip), the options exact-root
order (no options row for a guest), and every broker, Rithmic, cTrader,
watchlist-interior, editor and `/v3` change of the night (see the
inventory's pending rows).

Maintenance pass: 2026-12-04 (nightly). Source read and live drive on the
same tree, `origin/main` `395a5ed78f`, 41 commits past the 2026-12-03 tree
`9bee4fa4a1`. The lane was `18120` in a detached worktree, with the
operator's `.env.local` linked in and a fresh `pnpm install` (15 s). Load
was 7 to 18 on 10 cores.

**A no-session pass again.** The backend proxy to `dboons-nutz` was
unreachable and `/scripts/query` answered `502`. The gateway name was
NXDOMAIN on both resolvers; the browser ran with
`KIYO_BROWSER_ARGS='--host-resolver-rules=MAP tsdb-gateway.int.ore.kiyotaka.ai 10.1.1.10'`
(TCP 443 there answered). The tracked `doctor` failed on its catalog line
only; hub PR #26's `doctor` passed. Aside's REPL failed with `Could not
inspect browser windows` and cannot take the host map, so every step ran
on the wrapper's agent-browser.

Driven:
- A **wheel over a pane card zooms the chart** (`08f4371f40`): synthetic
  `WheelEvent`s on the watermark and the pane action bar (both carry
  `data-wheel-zoom-bridge="cell"`) took the viewport from 254 to 185 to 135
  visible bars.
- A typed **currency opens its dollar pair's group** (`701ff501d2`): `EUR`
  heads `EUR/USD` and `yen` / `JPY` head `USD/JPY`, Spot first; `eur` then
  Enter charted FX OTC EUR/USD; `usd` and `sek` stay flat.
- **Bitget is gone** (`0c58be282c`): `bitget` lists only the BGB token
  rows, and the exchange filter reads `No exchanges match`.
- A Fib's **`Show trend line` switch** (`f402212c28`) hides and shows the
  diagonal.
- The **phone sheet as a guest** (`00155ee4e6` and the night's mobile
  work): under `set device "iPhone 14"`, the grab raises the email wall and
  the Trade and Positions tabs and the quick trade pill are absent.
- Smoke: boot (250 bars with VWAP), Super Search, the Indicators dialog and
  the clip guest page.

Not proved: the wheel-dead probe (`05453e01c6`) reads trusted wheels only,
and per-call `mouse wheel` is too slow for its 400 ms streak. Not reached:
every broker, Rithmic, cTrader, session-feed and signed-in change of the
night, the feeds Yours rows, and the wire-only `/v3` moves (see the
inventory's pending rows).

Maintenance pass: 2026-12-03 (nightly). Source read and live drive on the
same tree, `origin/main` `9bee4fa4a1`, 53 commits past the 2026-12-02 tree
`2c7f921bfc`. The lane was `18123` in a detached worktree, with the
operator's `.env.local` linked in and a fresh `pnpm install`. Load was 9
to 17 on 10 cores.

**A no-session pass again.** The backend proxy to `dboons-nutz` was
unreachable and `/scripts/query` answered `502`. The gateway name resolved
on the system resolver, so no host map was needed. The tracked `doctor`
failed on its catalog line; hub PR #26's `doctor` passed. The tab drifted
hidden twice; `browser tab new` gave a visible tab again.

Driven:
- A **pinned `manual` price pane refits on the new market** after a symbol
  switch (BTC-USD to the AAPL stock row) and stays `manual`.
- The **down page** at `/chart/down.html`: its words, `Reload`, the
  countdown, the X and Discord links, and no reload on its own 200.
- **Convert from Pine's `Expect a partial result` note** at 201 settings,
  absent at 200 (the dialog mounted through its store; a guest has no
  door).
- **VWAP on a Polymarket market** starts from its seeded session rows.
- Under the `cfd-otc` override a guest sees **no BlackBull CFD row**; a
  guest's Super Search lists **no Variational row**.
- BTC.D's **10m, 45m, 2h and 3d** are not reachable by a guest (not on
  the dial; the Custom moment calls them not available).
- Smoke: boot (250 bars with VWAP), the symbol dialog, Super Search, the
  editor drawer, the Watchlist email card, the Orderbook switch, a trend
  line (16 `tqb-*` handles) and the clip guest page.

Not reached: every broker, Hyperliquid, paper and signed-in change of the
night, and the wire-only `/v3` moves (see the inventory's pending rows).

Maintenance pass: 2026-12-02 (nightly). Source read and live drive on the
same tree, `origin/main` `2c7f921bfc`, 101 commits past the 2026-12-01 tree
`336a641123`. The lane was `18121` in a detached worktree, with the
operator's `.env.local` linked in and a fresh `pnpm install` (30 s). Load
was 11 to 23 on 10 cores.

**A no-session pass again.** The backend proxy to `dboons-nutz` was
unreachable and `/scripts/query` answered `502`. The gateway name was
NXDOMAIN on both resolvers; the browser ran with
`KIYO_BROWSER_ARGS='--host-resolver-rules=MAP tsdb-gateway.int.ore.kiyotaka.ai 10.1.1.10'`.
The tracked `doctor` failed on its catalog line; hub PR #26's `doctor`
passed, and PR #26 is still open. The tab drifted hidden after several
`browser open` calls; `browser tab new` gave a visible tab again.

Driven:
- The Session Volume Profile's **`Levels only`** display mode, from its
  settings card and from Super Search.
- A plain **body drag pins the price scale `manual`** (was `auto`; the
  right-button zoom also pins `manual`, not `held`).
- **`/chart/handoff`**, the phone app's sign-in link: `Signing you in`, the
  fragment stripped, and a hostile `to` sent to `/chart`.
- The Orderbook's **pill switch** and 14 px gear; the Tape's
  **Liquidations** listing the day's rows (now read from `/v3`).
- A Polymarket market's **24h volume in shares** (`231.0K shares`).
- In Light, **readable venue logos** for Gate, BitMEX and Bybit.
- A **Trend Angle's stats box** switching off and on from its chips.
- Under the `om-social-network` override: **no `Trading focus`** on Board
  settings' Notifications page.

Not reached: a real handoff redeem, and every broker, Hyperliquid and
signed-in change of the night (see the inventory's pending rows).

Maintenance pass: 2026-12-01 (nightly). Source read and live drive on the
same tree, `origin/main` `336a641123`, 32 commits past the 2026-11-30 tree
`51a3af0e08`. The lane was `18113` in a detached worktree, with the
operator's `.env.local` linked in and a fresh `pnpm install` (10 s). Load
was 5.8 to 14.7 on 10 cores.

**A no-session pass again.** The backend proxy to `dboons-nutz` was
unreachable and `/scripts/query` answered `502`. The tracked `doctor`
failed on its catalog line; hub PR #26's `doctor` passed, and PR #26 is
still open. Boot drew 250 bars with VWAP in about 40 s.

Driven:
- The Indicators dialog's **first ArrowDown after a search** moves to the
  second row.
- **Motion rest**: after 30 s idle the page holds its endless animations,
  and a click wakes it.
- Lighter's USDCAD perpetual reads **its pair once** (`USD` `CAD`).
- **`aapl iex`** in the quick search presses the IEX cell, and Enter charts
  AAPL on Trades with the Tape's filter on IEX.
- A Polymarket market's **venue word is grey**, not violet.
- The prediction Tape's sound lines open the **shared 44-sound picker**.
- Under the `om-social-network` override: the **Clans** and **Articles**
  Super Search rows, no `My vibes`, **seven Board settings pages**, the new
  `Links to your articles` push kind, and the **`/chart/home` routes**
  (`/chart/board/saved` becomes `/chart/home/bookmarks`).

Not reached: `aapl iex` past a pinned favourite or recent (no pinned AAPL
row resolved on this lane), and the Clans tab's content (its skeleton never
clears without a viewer). Signed-in or broker only, source: the alert
sheet's ring, louder, hover, add-button and thickness rows, the chart
menu's Alert lines, a broker TP/SL line's projected P&L, the cTrader fill's
broker, the crypto Options exchange strip, Variational swap fixes, and the
stock Tape's session table.

Maintenance pass: 2026-11-30 (nightly). Source read and live drive on the same
tree, `origin/main` `51a3af0e08`, 40 commits past the 2026-11-29 tree
`ae816e402e`. The lane was `18112` in a detached worktree, with the
operator's `.env.local` linked in and a fresh `pnpm install` (10 s). Load
was 4.6 to 17 on 10 cores.

**A no-session pass again.** The backend proxy to `dboons-nutz` was
unreachable and `/scripts/query` answered `502`. The tracked `doctor`
failed on its catalog line; hub PR #26's `doctor` passed, and PR #26 is
still open. Boot drew 250 bars with VWAP in about 45 s.

Driven:
- **Kind rows with no override**: the `search-kind-rows` flag is deleted
  (`91cf8934ea`). A US stock's pane adds `Trades by exchange` (17 cells),
  Price only reads `Live price`, and a cell charts Trades and stores the
  Tape's exchange; the quick search lists the stock's exchange doors.
  `xauusd` and `eurusd` read `Tick volume, no order book`.
- The **closed-market note folds** to its glyph with a click and back,
  one choice per device.
- **Crosshair Style and Width**, and **Session break colour, style and
  width**, on the Chart settings pages.
- VWAP's **`Show indicator values in legend`** switch.
- **Release Notes** lead with `4.62.0`, the pane opening on the row title.
- Under the `om-social-network` override: the **social Super Search rows**
  and **Board settings** with its folded notification groups.
- A wrun dev fixture's **folded section creates its rows** at first open.
- A Long Position's **`Pips` chip** on FX OTC EUR/USD.

Not reached: the stock Tape's exchange filter (the tape lookup fails with
the backend down, so the crypto tape shows), `Remove N Tools` keeping a
locked drawing (this lane's drawings never reach the store's list),
Treasury 32nds (`ZN` lists no future), the GPU shapes drawer (refused at
the flag, and at `gpuClass` under its force key), and the held rows of a
waiting Indicators search (the registry answered at once).

Harness:
- The tab drifted hidden at least four times. While hidden, screenshots repeat the
  last frame and evals read stale DOM; `browser tab t1` before each step.
- A venue pane cell below the pane's scroll edge takes a reported click
  that does nothing; scroll it into view first.

Product gap still open (re-driven): the Chart settings search shows a row
inside a closed Advanced fold as a blank gap (`tooltips`). The forex
caption gap from 2026-11-27 is gone: the row now reads `Tick volume, no
order book`.

Evidence (local, `evidence check` passed):
`~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/vk-nightly-20261130/r1/`.

Previous pass: 2026-11-29 (nightly). Source read and live drive on the same
tree, `origin/main` `ae816e402e`, 25 commits past the 2026-11-28 tree
`511ce25e50`. The lane was `18111` in a detached worktree, with the
operator's `.env.local` linked in and a fresh `pnpm install` (9 s). Load
was 5 to 18 on 10 cores.

**A no-session pass again.** The backend proxy to `dboons-nutz` was
unreachable and `/scripts/query` answered `502`. The gateway name resolved
on the system resolver, so no override was needed. The tracked `doctor`
failed on its catalog line; hub PR #26's `doctor` passed twice in two, and
PR #26 is still open. Boot drew 250 bars with VWAP in 25 s.

Driven:
- The **directory's new order**: Build your own in the right column,
  Convert from Pine first.
- **`Zoom price with time`** (`set-zoom-price`): the palette row and the
  Scales & Spacing row, no wall, and on a Manual scale a body zoom that
  stretched price only with the switch on.
- The **8 to 60 password**: 7 and 61 refused with their messages, 60
  accepted.
- Under the `search-kind-rows` override, **a US stock's pane**: Trades and
  Price only over the price, change and line summary; Price only charted
  Price only, Enter on Stock charted Trades.
- The **MA ribbon's EMA 200 held** at a fixed bar while 1500 older bars
  loaded.
- Engine `1329.117`: a wheel under a held middle button did not zoom.
- Two fibs, the second keeping the first's look after a log-scale edit.
  The fib card's sections changed, and the drawing guide is rewritten for
  it.
- Smoke: the Indicators dialog, the Orderbook, the Watchlist and Editor
  walls, and a private clip page.

Not reached: the Options quick view (no Options row without a session),
the `Real-time` words, and every signed-in row (alerts, Publish, Pine,
two-window sync).

Harness:
- `browser mouse wheel` and mouse drags do not move the chart. A synthetic
  `WheelEvent` on the canvas does, with the tab visible (see the boot
  guide's Gotchas).
- The tab drifted hidden twice; `browser tab t1` brought it back.
- On a no-session lane the walls read `Verify your email`. Open the
  sign-in card with `openAuthenticationDialog()`.

Open question for the operator: AAPL on Price only still drew a volume pane
under a row that says `No volume or order flow`.

Evidence (local, `evidence check` passed):
`~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/vk-nightly-20261129/r1/`.

Previous pass: 2026-11-28 (nightly). Source read and live drive on the same
tree, `origin/main` `511ce25e50`, 125 commits past the 2026-11-27 tree
`a79bf68710`. The lane was `18110` in a detached worktree, with the
operator's `.env.local` linked in and a fresh `pnpm install` (11 s). Load
was 4 to 23 on 10 cores.

**This was a no-session pass again.** `dboons-nutz` answered NXDOMAIN on
both resolvers and `refresh-token` answered `502`. The gateway name also
failed the system resolver while the tailnet resolver answered `10.1.1.10`.
The browser ran with `KIYO_BROWSER_ARGS='--host-resolver-rules=MAP
tsdb-gateway.int.ore.kiyotaka.ai 10.1.1.10'`. Hub PR #26's `doctor`
passed twice in two. The tracked `doctor` failed on its catalog line, and
PR #26 is still open. Boot drew 250 bars with VWAP.

Driven:
- **Chart settings as a list of pages** (`set-pages`): the four guest
  pages, the back arrow, the search, its empty state, and the `Chart data`
  Advanced fold holding `Value Precision`. The `tb-price-precision` recipe
  is rewritten.
- Super Search's `Price line width` row landing on Scales & Spacing.
- **My layouts** (`set-layouts`): Shift+T with no wall, `Select` disabled
  with one layout, and `Clear search`.
- The interval dial's one tray.
- The empty symbol search line.
- `net drift` listing the official Net Flow first.
- The **candle countdown reading `00:01` in the last second and gone at
  the close**.
- The **pane-sides hint's `Right` and `Undo`**.
- The Alerts settings wall.

Attempted:
- The US100 and US500 stand-in history. No index tile appears without a
  session. Under the override, the Indices tab answered `Network issue`.
- Bar Statistics. `addIndicator('BAR_STATISTICS')` throws, and the dialog's
  Add is walled.
- The Added menu's `Add to all charts`. Shift held, the pills stayed `Add`.
- An OSI contract row. No `opra` without a session.

**Product gap (the operator's call):** the Chart settings search shows a
row inside a closed Advanced fold as a blank gap. The row is
`visibility: hidden` by a scoped rule that outranks the searching rule.
See the settings guide's Gotchas.

Harness:
- The tab drifted hidden once and stalled the live bar.
  `browser tab t1` brought it back.
- Name countdown frames by millisecond.

Evidence (local, `evidence check` passed):
`~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/vk-nightly-20261128/r1/`.

Previous pass: 2026-11-27 (nightly). Source read AND live drive on the same
tree, `origin/main` `a79bf68710` (78 commits past the 2026-11-26 tree
`1d1a3e1410`). Lane `18109` in a detached worktree with the operator's
`.env.local` linked in and a fresh `pnpm install` (8 s); load 3 to 19 on 10
cores. **A no-session pass:** the backend host `dboons-nutz` had left the
tailnet (NXDOMAIN on the system and the tailnet resolver,
`refresh-token` `502`) while the gateway resolved, so the tracked `doctor`
failed twice on its catalog line and hub PR #26's wrapper passed twice in
two, once more after a surprise and twice on a relaunch. 250 bars 20 s
after `open`, VWAP
mounted, no `Guest Mode` badge; every wall read as the email card. Driven:
**forex tick volume** on FX_OTC EUR/USD (`Tick vol` pane, a quote count in
`rawData[i][5]`, rising live on the forming bar, on 5m and also on 1m);
**1w bars opening on Monday 00:00 UTC**; the symbol dialog's **star raising
the `Favorites` wall with no request**; a signed-out **`/chart/new?symbol=`
link opening the market** on `/chart/`; **kind rows** under the
`search-kind-rows` override (btc, nvda, gold, eurusd, `gold volume`); the
Custom moment offering `Use 7h` under the `typed-interval-widths` override
(the chart landed on 4h); the Indicators window's Shift labels on registry
rows (all `Add`) and the `Technical Indicators` wall; Release Notes (86 rows,
`4.61.0` first); the Orderbook; the `Watchlist` and `Indicator Editor` walls,
the editor drawer from Super Search, voice's absence and the clip page's
private state; and, on a relaunched lane at 20:33 UTC, **AAPL's
Thanksgiving status** (`Closed · Reopens Fri, 9:30 AM EST`). Partial: the
light-mode position heading's ink (a DOM read; the frame showed the card
body blank). Attempted: a Fibonacci Retracement
did not list in Objects, so the folder fix was not driven. Not proved
tonight: every signed-in or walled outcome (the heatmap fixes, the wrun
refusals, the history-edge chip, Pine's stall, cTrader and Rithmic, the
starter layouts, the sign-up name checks) and feed views (no relay rig).
Possible product gap (the operator's call): the `search-kind-rows` caption
for forex Spot reads `Price only, no volume` while the same market now
draws a `Tick vol` pane of quote counts (the flag is dark). (Gone on
2026-11-30, `51a3af0e08`: the row reads `Tick volume, no order book`.) Harness: the
tab drifted hidden once (`browser tab t1`); `find css` is not a locator
(use `find first "<css>"`). Evidence (local,
`evidence check` passed):
`~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/vk-nightly-20261127/r1/`.

Previous pass: 2026-11-26 (nightly). Source read AND live drive on the same
tree, `origin/main` `1d1a3e1410` (76 commits past the 2026-11-25 tree
`ec531568de`). Lane `18108` in a detached worktree with the operator's
`.env.local` linked in and a fresh `pnpm install` (11 s), driven through the
hub's tracked `bin/control-kiyotaka`; load 5 to 16 on 10 cores. `doctor`
failed twice on the `v2 gateway` line (NXDOMAIN on the system and the tailnet
resolver), `curl --resolve` at `10.1.1.10` answered `400` three times in
three, and with `KIYO_BROWSER_ARGS` mapping the gateway to `10.1.1.10`
`doctor` passed and the lane drew live candles all pass (see Baseline
preconditions). A guest-JWT lane (`Guest Mode`): 250 bars 25 s after `open`,
VWAP mounted. Driven: **a guest reload opens `/v3` and no `/v2` socket** (a
CDP capture over 45 s; `ddfe3af943`); Release Notes with 84 rows led by
`4.61.0 Latest` (`Custom intervals, free on every plan.`); the guest plans
page's new `Strategy backtest` compare row and the Plus card's `50,000
candles per backtest`, with no `Custom intervals` line for a guest; under
the `typed-interval-widths` override a guest's Custom moment now offers `Use
20m` (no Plus sentence) and the gateway refuses the size, leaving the chart
on 15m; a Shift+click Ruler starting at the clicked price; a locked Long
Position leaving no labels after a click; the heatmap switch's `Order Book
Heatmap` wall (from the Panels row); the `Watchlist` and `Indicator Editor`
walls, voice's absence and the clip page's private state. Product gap: the
`4.61.0` note says the order book heatmap stays on the regular intervals,
but `3cacf4483d` (an hour later) runs it at seven custom sizes. Not proved
tonight: the heatmap's off-and-on look (walled), wrun volume 0 and the
indicator pane's decimals (a guest's Add is walled; VWAP is not a wrun), the
first-frame stand-in, and every signed-in outcome. Harness: the page reloaded
once around the first raw-CDP gesture (cause not traced); the tab drifted
hidden once; the `Draw by holding` sheet took two `Escape`s. Evidence
(local, `evidence check` passed):
`~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/vk-nightly-20261126/r1/`.

Previous pass: 2026-11-25 (nightly). Source read AND live drive on the same
tree, `origin/main` `ec531568de` (142 commits past the 2026-11-24 tree
`8cd7ad448e`). Lane `18107` in a detached worktree with the operator's
`.env.local` linked in and a fresh `pnpm install` (9 s), driven through the
hub's tracked `bin/control-kiyotaka`; load 2 to 17 on 10 cores. `doctor`
passed twice in two (backend through `dboons-nutz`, gateway reachable), so
this was a guest-JWT lane (`Guest Mode`): 250 bars 15 s after `open`, VWAP
mounted. Driven: **a guest now dials the gateway's `/v3`** (a CDP capture of
the reload's sockets: `/v3/` first at 2.5 s, a `/v2/` socket at 3.6 s;
`isOn('gateway-v3')` `true`); a bare `/` opening the Indicators window with
no wall (`See all 245`, was 181); the interval dial's stars (`1m` and `1h`
starred for a guest, a star click raising `Favorites`); the Long Position
card with no `Result label` row and its pill showing only on hover; the
Orderbook's Grouping list as decimals on BINANCE.F DOGEUSDT (`0.00001` to
`0.002`); Release Notes (83 versions, `4.59.0` leading); the guest plans
page (no sale); the new guest limit card through its dev preview
(`?guest-limit=check` and `=wait`); INDEX DXY's price axis at two decimals
at every zoom; and an Objects folder that stays folded across a panel close.
A relaunched lane (`doctor` ok) then re-drove the `Watchlist` and
`Indicator Editor` walls, voice's absence (no mic, no `voice` row) and the
clip page's private state. The V2 symbol dialog read `v2` 20, `legacy` 0. What changed for a guest:
`GUEST_DEFAULT_FLAGS` maps `gateway-v3` to `GUEST_GATEWAY_V3_DEFAULT`
(`true`); the router and the 44 gate ids did not change; no flag was added
to or removed from the guest defaults. Stale claims corrected: the guest's
v2-only wire, the walled `/` key, the position `Result label` switch, the
`See all` count, the Release Notes count and leader, the symbol seat's
height, the star as a toggle for a guest, and the `asset-row-*` handle
(the suffix is now a server group id, `asset-row-grp_<hash>-btn`, so match
the row's text). Not proved tonight: dragging a multi-selection onto a
folder (Shift-click did not extend the selection), the fold across a reload,
wrun volume 0, the FRVP restore, slow pace at rest, Solana pool candles,
and every signed-in outcome (Black Friday, cTrader, the broker futures,
Pulse, the ticket, replay). Harness: the first BINANCE.F pick made vite
re-optimize a dependency and reload the page; the tab drifted hidden twice
(`browser tab t1`); the `Draw by holding` sheet ate the first `/` until
`Escape`. Feed views were not driven (no relay rig). Evidence (local,
`evidence check` passed on both):
`~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/vk-nightly-20261125/r1/`
and `r2/`.

Previous pass: 2026-11-24 (nightly). Source read AND live drive on the same
tree, `origin/main` `8cd7ad448e` (269 commits past the 2026-11-21 tree
`92f4a841ef`). Lane `18106` in a detached worktree with the operator's
`.env.local` linked in and a fresh `pnpm install` (18 s), driven through the
hub's tracked `bin/control-kiyotaka`; load 6 to 11 on 10 cores. `doctor`
passed twice in two: the backend answered through `dboons-nutz` and the
gateway resolved, so this was a guest-JWT lane (`Guest Mode`). The cold first
boot was slow: 250 bars only about two minutes after `open`, with
`[refresh-token] all retries exhausted` (15 s timeouts) and `Indicators 0/3`;
a warm reload drew 251 bars at 11 s and VWAP at 15 s. Driven: the TPO chart
type's guest wall (`Time Price Opportunity`), the new candles-hidden chip and
its `Show`, a Long Position's new `Result label` switch off and on with the
label leaving and returning on the deselected drawing, the position card's
new row order, the plans page's three live-data cards (US options new, at
`$4.95/mo`) above `Compare features` with the US stocks `Monthly`/`Yearly`
switch and a guest's US-options `Add` raising `Purchases`, Super Search's
new `OPRA real-time options data` row for a guest (raising `Purchases`) and
no `Draw a trade` row, the V2 symbol dialog (`v2` 20), the Indicators
dialog (`See all 181`), the Orderbook on COINBASE BTC-USD, Release Notes
(82 versions), the walls `watchlist`, `script-editor`, `news`,
`multi-chart` and `billing`, voice's absence, and the clip page. What
changed for a guest: `GUEST_DEFAULT_FLAGS` gained `opra: true` (read live);
the flag registry lost `draw-to-trade` and `cme-engine` and gained
`futures-rithmic-shared` and `futures-ninjatrader-resume` (`tpo-chart` and
`replay-trading` came and went inside the range); the router and the gate ids did not change.
Stale claims corrected: the OSI contract row's `opra` half (a guest reads it
on now), the plans page's card list, order and CME button wording, the
position card's row order, and the order button's `draw-to-trade` gate. Not
proved tonight: an OSI contract row (none came back; the OPRA plane is
likely unrouted here), the TPO chart itself, the legend fold on sub-pane
rows, 2M and 4M sizes, and every signed-in outcome (replay trading, draw a
trade, cTrader, the cart, the layout limit sheet, the sign-up marketing box,
the first-run examples). Harness: the tab drifted hidden before several
steps; the `Draw by holding` tutorial sheet covered the chart-type trigger
until `Escape`; the guest signup modal fired once on the cold boot and not
on the reload (once per device and day). Evidence (local, `evidence check`
passed):
`~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/vk-nightly-20261124/r1/`.

Previous pass: 2026-11-21 (nightly). Source read AND live drive on the same
tree, `origin/main` `92f4a841ef` (103 commits past the 2026-11-20 tree
`7c937b0a1f`). Lane `18104` in a detached worktree with the operator's
`.env.local` linked in and a fresh `pnpm install` (9 s), driven through the
hub's tracked `bin/control-kiyotaka`; load 4 to 13 on 10 cores. **The backend
answered:** `dboons-nutz` resolved, the lane's refresh-token call answered
`200`, the internal gateway resolved to `10.1.1.10` and `doctor` passed
twice in two on the tracked wrapper, so this was a guest-JWT lane (`Guest
Mode`, the signup modal, the catalog serving). Driven: boot (250 bars);
digits typing an interval through Super Search; a bare `T` opening the
symbol dialog and `Alt+Shift+T` doing nothing for a guest; `Escape` closing
the interval dial and a legend row's `More` menu; the symbol button's fixed
width across five markets; a crypto spot pair refusing Open Interest and Net
Longs & Shorts on the picker row, at a fresh add, on a perp to spot switch,
and the hide lifting on the way back; Net Longs & Shorts refitting in USD;
the stop loss Ask tile on a Hyperliquid perp and its absence on a Binance
perp; the footer timezone menu's `Exchange` row and search, with a stock on
New York time; the plans page at `/chart/plans` with `/chart/plus`
redirecting, and a guest's add-on press raising the `Purchases` card; Super
Search's plans and Trade panel rows and no cTrader or Black Friday row;
Release Notes (82 versions); a first settings nav click that took; the walls
`watchlist`, `news`, `script-editor`, `multi-chart`, `alert`,
`chart-actions`, `billing` and `default`; the hover warm's absence in the
debug ring; a Fibonacci Retracement's ink restored when `Color each level`
goes off; a drawing time typed as digits with no colon; a Long Position's
levels on printed prices and its Risk row's single commit; the Orderbook and
Tape on BINANCE.F ETHUSDT; the custom size's plan sentence (`Plus and Max`)
under the `typed-interval-widths` override; voice's absence; and the clip
page. What changed for a guest: nothing in the 44 gate ids or
`GUEST_DEFAULT_FLAGS`; the router moved the plans page to `/plans` with
`/plus` redirecting; the flag registry gained `fx-ctrader` and
`black-friday-2026`, both off for a guest (read live); digits, the bare `T`,
the `Exchange` zone, the `Escape` fixes, the fixed symbol seat and the spot
refusal are everyone's; the hover warm is gone for everyone. Stale claims
corrected: a bare digit no longer switches the interval by itself, the plans
page is no longer at `/chart/plus` and its eleven-question list is gone, the
timezone list has no bare `UTC` row, `Escape` does close the indicator menu,
a list holds 250, 500 or 1,000 symbols by plan, and the 2026-11-19 possible
gap (a spot-gated pane kept hidden on a perp) is fixed. Harness: the tab
drifted hidden before most steps; the first Orderbook open reloaded the page
once (vite re-optimise); the venue list opens on the Perp pill; the
show/hide toolbar button ran `Show onchart indicators`, not a drawings hide.
Not proved tonight: `Shift` with a digit, hide all and lock all keeping
account lines, a swept row's remove and Undo, the heatmap's typed range, the
replay interval refusal (walled), feed views on `main`, everything on the
stocks and CME planes beyond AAPL's clock, and all signed-in work (the bag's
checkout, Max holders' look, Black Friday, cTrader, the broker ticket's quote
note, the One-click switch, watchlist caps, the strategy tester's server
test). Evidence (local, `evidence check` passed):
`~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/vk-nightly-20261121/r1/`.

Previous pass: 2026-11-20 (nightly). Source read AND live drive on the same
tree, `origin/main` `7c937b0a1f` (82 commits past the 2026-11-19 tree
`413f86e5af`). Lane `18104` in a detached worktree with the operator's
`.env.local` linked in and a fresh `pnpm install`, driven through the hub's
`bin/control-kiyotaka`; load 3 to 11 on 10 cores. **The backend was
unreachable again:** Tailscale was stopped, `dboons-nutz` did not resolve
and every `/api/v1` call answered `502`, while the internal gateway was
reachable. `doctor` failed twice on the tracked wrapper, on its catalog line
alone, and passed twice with the wrapper from the open hub PR #26 (the same
fix the 2026-11-17 pass wrote; still unmerged). So this was a **no-session**
lane: no `Guest Mode` badge, no signup modal, walls as `Verify your email to
unlock <feature>`, no catalog. Driven: boot (250 bars, the countdown, the
tool search magnifier first in the toolbar), the legend row's buttons under
the pointer and its `More` menu, the tool search (`;`, ranking, a pick, the
empty state, the Magnet switch, a bare letter over the toolbar), a
Fibonacci Retracement's one-colour row, level chips, `Color each level` and
`Classic` template, a trend line's boxed number rows, free-placed points
that now sit on a candle, a Long Position that stays planned above price,
reads `No entry` in the past and fills at 100% opacity, Super Search whole
on its first frame with `channel` leading to Parallel Line, the hover warm
and its press join in the debug ring, the `Latest` glide with Lite charts
off and its cut with Lite on, the countdown held off on `1M`, the perp
ticker, the Indicators dialog with no catalog and its Ask tiles on three
charts, the settings number field, the Orderbook and Tape on HYPERLIQUID.F
BTC, the Watchlist and editor verify-email cards, voice's absence, the clip
page, the plans page and Release Notes (84 versions). What changed for a
guest: nothing in the router, the 44 gate ids, `GUEST_DEFAULT_FLAGS` or the
flag registry; the tool search, one-colour fib drawings, the five-button
legend row, hover warm, glides and the typed settings number are everyone's.
Stale claims corrected: a free-placed drawing point no longer stores a time
between bars, and a delayed feed no longer holds the countdown off (source).
Harness: the tab drifted hidden at least seven times; a group toolbar button
arms the group's last pick, so a tool search pick changes what
`toolbar-item-trendline:tool-icon-btn` arms; the first settings nav click
after the open did not take. Not proved tonight: every guest wall, the stop
loss Ask tile's positive case, Big Trades' ranked default, everything on the
stocks and CME planes (the delayed countdown, Skew and Put/Call, CME dollar
figures, the alert delay row, the session profile roll), the pane-sides
small-chart buttons and all signed-in work (the moved-member notice, `Add a
year`, share links, the One-click switch, right-click futures orders).
Evidence (local, `evidence check` passed):
`~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/vk-nightly-20261120/r1/`.

Previous pass: 2026-11-19 (nightly). Source read AND live drive on the same
tree, `origin/main` `413f86e5af` (184 commits past the 2026-11-18 tree
`cff04f9a01`). Lane `18103` in a detached worktree with the operator's
`.env.local` linked in and a fresh `pnpm install` (14 s), driven through the
hub's `bin/control-kiyotaka`; load 3 to 12 on 10 cores. The backend answered
(`doctor` passed three times in three), so this was a guest-JWT lane. Driven:
boot with the candle countdown on by default, the index venue for a guest
(`dxy`, `us2000`, `us10y`, INDEX DXY drawn), the slot card, AAPL's footer
session menu, the Emoji picker put down by `Escape`, a Long Position's
one-pill bar, a magnet point across intervals, the pane-sides legend menu and
a guest's move to the right under the dev override, Release Notes with and
without that override, the plans page's broker answer, the grouped Tape's
held settings, the speed dial in a 900 px window, and the main paths (the
Indicators dialog's `big trades`, the Watchlist and editor walls, voice's
absence, the Orderbook and the clip page). What changed for a guest:
`GUEST_DEFAULT_FLAGS` gained `indices-otc: true` (`03b9fb5888`), so the index
and yield venue is every session's; `typed-server-futures` was deleted
(`391ef1d643`), so CME custom sizes load server history for everyone; the
candle countdown is on by default (`de94b0271b`); the footer session word is a
menu (`5b02dfdcb9`). Possible product gap: a spot-gated Net Longs & Shorts kept
its `mode` gate after a switch to BINANCE.F (see the indicators guide's
Gotchas). Harness: one unexplained page reload under the pane-sides override
(doctor passed after it and it did not recur), and the tab drifted hidden once.
Not proved tonight: the stock Tape's size chip, the guest CME strip, B-ADJ and
CME custom sizes (the stocks and CME planes are unrouted on this seat), the
slot card's rows, market-bound thresholds, implied volatility on stocks and
CME, the layouts Featured row (walled) and all trading. Evidence (local,
`evidence check` passed):
`~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/vk-nightly-20261119/r1/`.

Previous pass: 2026-11-18 (nightly). Source read AND live drive on the same
tree, `origin/main` `cff04f9a01` (79 commits past the 2026-11-17 tree
`60b7e6b190`). Lane `18103` in a detached worktree with the operator's
`.env.local` linked in and a fresh `pnpm install` (8 s), driven through the
hub's `bin/control-kiyotaka`; load 3 to 12 on 10 cores. **The backend
answered again:** `dboons-nutz` resolved, the lane's refresh-token call
answered `200`, the internal gateway was reachable and `doctor` passed twice
in two, so this was a guest-JWT lane (`Guest Mode`, the signup modal, then the
ink tutorial). Driven: boot, the V2 dialog with `btc.d` and `us2000`, NVDA on
Trades, a Horizontal Line's bell, menu row and Order submenu, its alert dialog
on a delayed stock, the cursor face across a reload, a bare and an `Alt`
digit, a programmatic TPO through a Dark flip with its `Block shape` card,
typed number fields and hover card under a chart menu, the footer connection
card, Options' absence, the Indicators dialog's `big trades`, the Watchlist
and editor walls, voice's absence, the Orderbook, the plans page and the clip
page. What changed for a guest: the flags `drawing-alert-one-click`,
`drawings-under-candles`, `options-panel`, `trading-hub` and
`polymarket-execution` graduated to the signed-in session (`06e62c10c2`,
`b1f10f1e3b`), so a guest's one-click alert, `Send behind candles`, Options
button, trading hub and Polymarket row stay absent; `us-equities-full` is gone
and the US stocks surfaces are everyone's; Big Trades is `0.14.0`; TPO's
row-wide hover light was reverted. Not proved tonight: Big Trades' four `Size
position` choices (a wrun twin has no programmatic mount and the Add walls),
the alert Check's Trigger lock (a guest's Trigger lists no `Once per bar
close`), arrow-key stepping, pane sides and the index venue (dark), and all
trading. The tab drifted hidden once mid-pass (see the chart boot guide's
Gotchas). Evidence (local, `evidence check` passed):
`~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/vk-nightly-20261118/r1/`.

Previous pass: 2026-11-17 (nightly). Source read AND live drive on the same
tree, `origin/main` `60b7e6b190` (60 commits past the 2026-11-16 tree
`6bfc742bc8`). Lane `18103` in a detached worktree with the operator's
`.env.local` linked in and a fresh `pnpm install` (14 s), driven through the
hub's `bin/control-kiyotaka`; load 3 to 13 on 10 cores; the internal gateway
resolved to `10.1.1.10` with no map. **The backend was unreachable:**
Tailscale was stopped, so `dboons-nutz` (the `/api/v1` target,
`VITE_BACKEND_DOMAIN`) did not resolve and every `/api/v1` call answered
`502`. `doctor` failed on its catalog line for that reason alone; a doctor
fix that treats the catalog `502` as part of an unreachable backend (and
names `VITE_BACKEND_DOMAIN`) passed twice and went to review. The public
backend refused the lane's dev `Origin` (`403 Not allowed by CORS`), and no
origin was spoofed. So this was a **no-session** lane, not a guest one: no
`Guest Mode` badge, no signup modal, and every wall read `Verify your email
to unlock <feature>` with an empty address (see the chart boot guide's
Gotchas). Driven: boot, symbol search, the speed dial, Super Search, a trend
line, the clip page and voice's absence, plus what changed: the Tape grouped
by `1s` with no presets, the Orderbook Delta's `5 Minutes` window, Go to
date's in-place edit, the chart zone's today and `Invalid date`, the header
price at Integer and Manual 4, the cursor kept across a reload, TPO's POC
`Thickness`, and the layout tab's colour swatches. Not proved tonight: every
guest wall, the tab colour's pick, Big Trades `0.13.0` (no catalog, the Add
walled), the Liquidations chip, the heatmap cross-section, the replay top
bar, workspace rebuilds and all trading. Evidence (local, `evidence check`
passed):
`~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/vk-nightly-20261117/r1/`.

Previous pass: 2026-11-16 (nightly). Source read AND live drive on the same
tree, `origin/main` `6bfc742bc8` (187 commits past the 2026-11-14 tree
`c7d4eccfac`; the 2026-11-15 run ended on a usage limit and wrote nothing).
Lane `18103` in a detached worktree with the operator's `.env.local` linked in
and a fresh `pnpm install` (8 s), a guest-JWT lane driven through the hub's
tracked `bin/control-kiyotaka`; load 4 to 10 on 10 cores. **The internal
gateway answered again**: `tsdb-gateway.int.ore.kiyotaka.ai` resolved to
`10.1.1.10` through the system resolver and `curl` got `302`, so the lane ran
on `.env.local` alone with no public-gateway export and no resolver map, and
`doctor` passed three times in three (the env-precedence wrapper fix is still
open for review). Driven: the main guest path of every guide (the watchlist,
editor and voice ones to their walls or absence), plus what changed: the
interval speed dial, the `/chart/open` link, the Indicators slot card, Net
Longs & Shorts, indicator search by traders' names, the Tape's one grid,
Group by and hover cards, the alert box seeded on the live price, the
history-reach notice in Go to date, a long market code and the Highlights
and Clean look rows in the palette, the Economy tab, the plans page with its
questions, and the Orderbook's Delta. Product gap: a guest's price alert
still ends in a raw `Unauthenticated` line rather than the `alert` wall. Not
reachable here: the pane-sides and draw-to-trade flags (dark), custom candle
sizes (dark), the multi-chart look and price scale sync (walled), Footprint
split rows (walled), iceberg beads (Plus CME), everything trading. Not driven
though reachable: TPO's block shape and time-of-day scheme, Big Trades
0.12.0's looks and the Pivot Points `v0.1.6` detail (the search fill did not
land; source only). Evidence (local, `evidence check` passed):
`~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/vk-nightly-20261116/r1/`.

Previous pass: 2026-11-14 (nightly). Source read AND live drive on the same
tree, `origin/main` `c7d4eccfac` (62 commits past the 2026-11-13 tree
`963af59de1`). Lane `18103` in a detached worktree with the operator's
`.env.local` linked in and a fresh `pnpm install` (13 s), a guest-JWT lane
driven through the hub's tracked `bin/control-kiyotaka`; load 9 to 10 on 10
cores. **The gateway name was NXDOMAIN on both resolvers and `10.1.1.10` had
no route at all** (`curl --resolve` timed out three times in three; the
machine's routing table carried no `10.0.0.0/8` route through the tailnet), so
the resolver map could not help. The lane ran with
`VITE_V2_WEB_SOCKET_DOMAIN=wss://api.chart.ore.openmarket.xyz/v2/`, the
public gateway the live site uses, exported before `up` and `doctor`; it
served this dev guest live candles all pass (see Baseline preconditions).
`doctor` read only `.env.local` until this pass changed the wrapper to prefer
the process env (non-map change, sent for review). Driven: the main guest
path of every guide (the watchlist, editor and voice ones to their walls or
absence), plus what changed: the chart menu's price card and its Copy price
and Add alert, the Price axis page's line width and colours, the Tooltips
switch, a forex pair typed in the palette, the refused-sign-in line, Release
Notes for a guest, the FRVP's Reset, Pivot Points Standard `v0.1.5`, the
settle dim's ring under its new hold rule, and the absent typed-width,
quick-trade and confirm rows. Product gap: a guest's price alert, now also
from the price card, still ends in a raw `Unauthenticated` line rather than
the `alert` wall. Not reachable here: everything trading (the price card's
order lines, the quick trade pill, the confirmation card, NinjaTrader,
Rithmic and Tradovate), the CME snapshot fix (`GC1!` found nothing with the
CME plane unrouted), whole-lot sizes and the Footprint panel. Evidence
(local, `evidence check` passed):
`~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/vk-nightly-20261114/r1/`.

Previous pass: 2026-11-13 (nightly). Source read AND live drive on the same
tree, `origin/main` `963af59de1` (87 commits past the 2026-11-12 tree
`74ccd3cdcc`). Lane `18103` in a detached worktree with the operator's
`.env.local` linked in and a fresh `pnpm install` (11 s), a guest-JWT lane
driven through the hub's tracked `bin/control-kiyotaka`; load 10 to 12 on 10
cores. **The gateway name was NXDOMAIN on both resolvers again**; `10.1.1.10`
answered `302` three times in three, and with `KIYO_BROWSER_ARGS` mapping the
name there `doctor` passed (it failed twice without the map). Driven: the main
guest path of every guide (the watchlist, editor and voice ones to their walls
or absence), plus what changed: Super Search's `Settings` row and the formula
gate, the spot Tape's `No liquidation feed for these markets`, a feedless
market's `No trades for this market`, a closed Tape that a pick leaves
closed, the `&feed=trades` link, the settle dim, the price scale's `held`
state, the FRVP's new settings, and the Order submenu's hint. Product gaps: a
guest's drawing alert still meets no `alert` wall (`Set Alert` now shows an
inline `Unauthenticated` and keeps the dialog); a click on the AAPL `Equities`
row before its figures load charts BINANCE.F AAPLUSDT, while Enter, and a
click after the figures load, chart the stock. Evidence (local, `evidence
check` passed):
`~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/vk-nightly-20261113/r1/`.

Previous pass: 2026-11-12 (nightly). Source read AND live drive on the same
tree, `origin/main` `74ccd3cdcc` (113 commits past the 2026-11-10 tree
`c2c02b7b42`; the 2026-11-11 run ended on an API error and wrote nothing).
Lane `18103` in a detached worktree with the operator's `.env.local` linked in
and a fresh `pnpm install` (31 s), a guest-JWT lane (`isGuest` true) driven
through the hub's tracked `bin/control-kiyotaka`; load 15 on 10 cores, the
gateway on the system resolver. `doctor` passed twice. Driven: the main guest
path of every guide (the watchlist, editor and voice ones to their walls or
absence), plus what changed: Go to date and its history window, the typed
interval, a chart type kept across a symbol switch, the palette's first-row
cursor and joined words, the Tape's sections as palette rows, the Parallel
Line's levels, a group button's tooltip, and prediction prices as a chance.
Closed: the bare `asset-row-BTCUSDT|1-btn` no longer exists, so no ticker row
opens a Binance option (`7d837c752a`). Product gaps: a guest's alert on a flat
drawing opens the alert dialog and `Set Alert` ends in `Couldn't set the
alert: Unauthenticated` instead of the `alert` wall; the VWAP axis pill prints
`0.875` beside its `87.5%` legend on a prediction chart. Evidence (local,
`evidence check` passed):
`~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/vk-nightly-20261112/r1/`.

Previous pass: 2026-11-10 (nightly). Source read AND live drive on the same
tree, `origin/main` `c2c02b7b42` (60 commits past the 2026-11-09 tree
`32dd0c6354`). Lane `18103` in a detached worktree with the operator's
`.env.local` linked in and a fresh `pnpm install` (11 s), a guest-JWT lane
(`isGuest` true) driven through the hub's tracked `bin/control-kiyotaka`; load
8 to 12 on 10 cores, the gateway on the system resolver (no browser map).
`doctor` passed twice. Driven: the main guest path of every guide (the
watchlist, editor and voice ones to their walls or absence), plus what
changed: the Lite charts notice on a cold boot (words, not raw keys: the
2026-11-09 gap is closed) and `Keep`; Super Search's one row per action and
the palette's Full chart with no pointer; a community package's star and its
`indicators` wall; the Orderbook's Spread only on a book served at its tick;
a trend line's exact point times. Product gap: the bare ticker row still
opens a Binance option (`BINANCE.O BTC/USDT 25 Dec 2026 74,000 Call`).
Evidence (local, `evidence check` passed):
`~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/vk-nightly-20261110/r1/`.

Previous pass: 2026-11-09 (nightly). Source read AND live drive on the same
tree, `origin/main` `32dd0c6354` (60 commits past the 2026-11-08 tree
`943281a2eb`). Lane `18103` in a detached worktree with the operator's
`.env.local` linked in and a fresh `pnpm install` (10 s), a guest-JWT lane
(`isGuest` true) driven through the hub's tracked `bin/control-kiyotaka`; load
3 at the start and 13 at `doctor`, the gateway on the system resolver (no
browser map). `doctor` passed three times. Driven: the main guest path of every
guide (the watchlist, editor and voice ones to their walls or absence), plus what
changed: the search rail (`Stocks`, `Futures`, `Predictions`, the new Exchanges
section), the renamed strip and placeholder, the Lite charts switch, chip and
auto-on notice, the settings nav's new Performance page, Order Book Profile's
`Grouping mode`, the settings search's three `Escape` steps, the heatmap
popover's pills, a trend line across an interval switch and Full chart's exit.
Product gaps: the bare ticker row still opens a Binance option (`BINANCE.O BTC/USDT
25 Dec 2026 80,000 Put`), and on a cold boot the Lite charts notice can read raw
keys. Evidence (local, `evidence check` passed):
`~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/vk-nightly-20261109/r1/`.

Previous pass: 2026-11-08 (nightly). Source read AND live drive on the same
tree, `origin/main` `943281a2eb` (59 commits past the 2026-11-07 tree
`dced88e06a`). Lane `18103` in a detached worktree with the operator's
`.env.local` linked in and a fresh `pnpm install` (11 s), a guest-JWT lane
(`isGuest` true) driven through the hub's tracked `bin/control-kiyotaka`;
load 3 at the start and 13 on 10 cores at `doctor`. **The gateway name
resolved through the system resolver again** (`10.1.1.10`), so `doctor`
passed twice with no browser map. Driven: the main guest path of every
guide (the watchlist, editor and voice ones to their walls or absence), plus
what changed: the stock legend's feed chip, now one control reading
`Trades` (no timing span or `Live ›` without the stocks gate) with its menu;
the heatmap popover's kind pills and their wall; Open Interest's new `Plot
type` (Candles to Line) through the new ComboBox; the drawing card's
ComboBoxes; and the footer's timezone offsets. Product gap: the bare ticker
row still opens a Binance option, now seen on `BTCUSDT` (`BINANCE.O BTC/USDT
27 Nov 2026 77,000 Put`; `ETHUSDT` listed no bare row). Evidence (local,
`evidence check` passed):
`~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/vk-nightly-20261108/r1/`.

Previous pass: 2026-11-07 (nightly). Source read AND live drive on the same
tree, `origin/main` `dced88e06a` (81 commits past the 2026-11-06 tree
`8bcd72f8f5`). Lane `18103` in a detached worktree with the operator's
`.env.local` linked in and a fresh `pnpm install` (9 s), a guest-JWT lane
(`gateway-v3` `false`, `us-equities-full` `true`) driven through the hub's
tracked `bin/control-kiyotaka`; load 13 on 10 cores at `doctor`. **Both
resolvers answered NXDOMAIN for the gateway name again**; `10.1.1.10` answered
`400` three times in three, and with `KIYO_BROWSER_ARGS` mapping the name
there `doctor` passed on its first run and the lane drew live candles all
pass. Driven: the main guest path of every guide (the watchlist and voice
ones to their walls), plus what changed: the new NinjaTrader Super Search row
is absent for a guest, the symbol dialog shows no `Yours` tab on a pane with
no om series, the Orderbook's DOM ladder and the crypto Tape carry no delay
notice, POLYGON AAPL wears no `Delayed` label on this lane, and the Panels
menu marks the open Tape with a `tb-panels-row-tape-on` node. The tab drifted
hidden four times; a `back` strip stayed up while hidden (see the boot
guide). Product gap: the bare `ETHUSDT · Crypto` row still opens a Binance
option, now a call (`ETH-261109-2275-C`). Evidence (local, `evidence check`
passed):
`~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/vk-nightly-20261107/r1/`.

Previous pass: 2026-11-06 (nightly). Source read AND live drive on the same
tree, `origin/main` `8bcd72f8f5` (119 commits past the 2026-11-05 tree
`87a325f4ab`). Lane `18103` in a detached worktree with the operator's
`.env.local` linked in and a fresh `pnpm install` (10 s), a guest-JWT lane
(`gateway-v3` `false`, `us-equities-full` `true`) driven through the hub's
tracked `bin/control-kiyotaka`; load 3 to 11 on 10 cores. **Both the system
resolver and the tailnet resolver answered NXDOMAIN for the gateway name**;
the last known address `10.1.1.10` still served it, so the pass drove with
`KIYO_BROWSER_ARGS` mapping the name there (see Baseline preconditions).
Driven: the main guest path of every guide (the watchlist and voice ones to
their walls), plus what changed: US stocks opened to guests (one search row
per stock, the bare ticker, no seconds intervals, the stock Tape's chrome
with the stocks gate routed, the `4.53.0` `The US tape.` spotlight from its
Release Notes badge), service notices (banner, pill, list, back to normal)
from an injected notice, the in-place settings search and the Daily session
default on a session volume profile, Super Search's covers and `Drawing
tool` tag, and the strip's `offline` and `back` under the new waits.
**Lane gap: the stock Tape needs the stocks gate, which the operator's
`.env.local` does not route, and with it routed the gate answered nothing for
this guest** (no print, AAPL candles stalled; see Baseline preconditions).
Product gap: the bare `ETHUSDT · Crypto` row still opens a Binance option put
(`ETH-261113-2250-P`). Evidence (local, `evidence check` passed):
`~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/vk-nightly-20261106/r1/`.

Previous pass: 2026-11-05 (nightly). Source read AND live drive on the same
tree, `origin/main` `87a325f4ab` (123 commits past the 2026-11-04 tree
`8436920004`). Lane `18103` in a detached worktree with the operator's
`.env.local` linked in and a fresh `pnpm install`, a guest-JWT lane
(`gateway-v3` read `false`) driven through the hub's tracked
`bin/control-kiyotaka`; load 5 to 16 on 10 cores. **At about 20:33 UTC the
gateway name left the system resolver** and the TCP probe of its address
flapped (one in five failed); the rest of the pass drove with
`KIYO_BROWSER_ARGS` holding the resolver map, after `doctor` passed on its
fifth run (see Baseline preconditions). Driven: the main guest path of every
guide except the watchlist and voice recipes behind their walls, plus what
changed: the desktop connection strip (`offline`, `back`, and `long` with its
Reload when the gateway went), the TPO `Chart session` default and its
city-clock list, the dollar-pair lead for a typed currency and the quick
search's `XAUUSD`, Carbon's translucent volume, the sign-in card's Turnstile
hold on clean traffic, and the clip page's private state after the clip
rewrite. Product gap: the bare `ETHUSDT · Crypto` row still opens a Binance
option put (`ETH-261113-2275-P`). Not driven: a public clip (no id), a capped
store picture (the dev backend serves square covers only), the wake heal.
Evidence (local, `evidence check` passed):
`~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/vk-nightly-20261105/r1/`.

Previous pass: 2026-11-04 (nightly). Source read AND live drive on the same
tree, `origin/main` `8436920004` (80 commits past the 2026-11-03 tree
`215896e614`). Lane `18103` in a detached worktree with the operator's
`.env.local` linked in and a fresh `pnpm install` (10 s), a guest-JWT lane
driven through the hub's tracked `bin/control-kiyotaka`, the gateway name
resolving through the system resolver all pass (no browser map needed). Load 3
at the start, 13 at `doctor`. Driven: the main guest path of every guide
except the voice and watchlist recipes behind their walls, plus what changed:
the rebuilt one-card sign-in sheet and its password pane, the drawing bar's
`tqb-templates-btn` and the one-layer `Escape`, the spot pane's gate on Open
Interest, Funding and Liquidations, the pane merge's guest wall (no Plus
prompt any more), the new 2FA panel behind `?twofa=true`, and the absence of
the connection chip. Product gaps: the bare `ETHUSDT · Crypto` row still
opens a BINANCE.O put; the spot pane's `Needs … data` words never reached the
engine or the page on a guest's programmatic mount (the status layer wrote
`No data in range` and `Slow network` over them; the dialog path is
signed-in only, so this is unconfirmed); the guest `CME` tab read `CME
contracts aren’t loading right now` twice (cause not traced). Evidence
(local, `evidence check` passed):
`~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/vk-nightly-20261104/r1/`.

Previous pass: 2026-11-03 (nightly). Source read AND live drive on the same
tree, `origin/main` `215896e614` (131 commits past the 2026-11-02 tree
`a4488341f6`). Lane `18103` in a detached worktree with the operator's
`.env.local` linked in and a fresh `pnpm install` (9 s), a guest lane that
this time carried a guest JWT (`isGuest` true), driven through the hub's
tracked `bin/control-kiyotaka` (now merged, so the installed skill has its
`bin/`). Load 4 to 12 on 10 cores. **About two minutes after `up` the gateway
name stopped resolving through the system resolver** while the tailnet DNS
still answered it; the page stuck at 1 bar and a re-run of `doctor` read `v2
gateway UNREACHABLE`. A browser launched with a `--host-resolver-rules` map
for that one name drove the whole pass with live data (see Baseline
preconditions). Driven: the main guest path of every guide, but not the wake heal,
the Predict tab, the Preferences page or the input-method guard, plus what
changed: the Indicators dialog's split view and
pane, shorthand search, the legend menu's eight rows and the pin move's wall,
the regrouped chart-type menu, the Tape markets menu's `Follow the chart`
row, the drawing right-click menu, Release Notes' scroll box, and the new
sign-in return flags (`?oauth=true`, `?twofa=true`). Product gaps: the bare
`ETHUSDT · Crypto` row still opens a BINANCE.O put; **`SPY / GLD` charts the
NYSE ETFs again** (closed). Evidence (local, `evidence check` passed):
`~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/vk-nightly-20261103/r1/`.

Previous pass: 2026-11-02 (nightly). Source read AND live drive on the same
tree, `origin/main` `a4488341f6` (90 commits past the 2026-11-01 tree
`120d5d5d32`). A quiet machine (load 2 to 5 on 10 cores): lane `18103` in a
detached worktree with the operator's `.env.local` linked in and a fresh
`pnpm install` (8 s from the shared store), a guest lane with no JWT, driven
through the `control-kiyotaka` from the hub's open wrapper branch (PR #11 is
not merged, so the installed skill still has no `bin/`). Driven: every
guest-reachable sub-feature of the nine guides again on a gateway that
resolved all pass, plus the wake heal (392 s hidden, 5 blank slots to 0, the
full ring chain; it exposed a recipe artifact, see the boot guide), the
rebuilt Tape with its docked Liquidations on ETHUSDT and SOLUSDT, the
Orderbook on both (it mounts only while the tab is visible), the 17-row
Panels menu, the pane move's `indicators` wall, the `liquidations` and `Tape
sounds` palette rows, the Preferences page's `appearance-mode-*` handles, the
magnet's strength memory, and a new guest route, the clip page
(`/chart/clip/<id>`, its private state). Product gaps: the bare `ETHUSDT ·
Crypto` row still opens a BINANCE.O put, and `SPY / GLD` now charts a
BINANCE.F `SPYUSDT` perp over NYSE GLD. Evidence (local, `evidence check`
passed):
`~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/vk-nightly-20261102/r1/`.

Previous pass: 2026-11-01 (nightly). Source read AND live drive on the same
tree, `origin/main` `120d5d5d32` (153 commits past the 2026-10-30 tree
`849fb08e95`; the 2026-10-31 pass was killed before it wrote anything). A quiet
machine (load 3 on 10 cores): lane `18103` in a detached worktree with the
operator's `.env.local` linked in, a guest lane with no JWT, driven through a
regenerated `control-kiyotaka` (now the hub's tracked `bin/control-kiyotaka`;
the old copy hung on an iCloud read). Driven: every guest-reachable sub-feature
of the nine guides again, and for the first time the footer undo and redo
(`tb-undo`), the one-menu rule, the interval menus' testids, the docked
settings card's Float/Dock toggle, the `?wrunRef=` wall, the Explore row's
`workspace` wall, the Gray row's `light-mode` wall, the Preferences page (13
languages), the fib log-scale row, and the absence of every retired kScript
handle. **The v2 gateway name stopped resolving on the machine at about 21:55
UTC**, two hours into the pass (tailnet-only DNS; see Baseline preconditions),
so the wake heal, a SOL Tape and Orderbook re-check and the left-pan floor were
not driven and stay stamped 2026-10-29. Product gaps found: the bare `ETHUSDT ·
Crypto` row still opens a BINANCE.O put, and `SPY / GLD` now charts Solana
tokenized stocks. Evidence (local, `evidence check` passed):
`~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/vk-nightly-20261101/r1/`.

Previous pass: 2026-10-30 (nightly). Source read on `origin/main`
`849fb08e95` (135 commits past the 2026-10-29 tree `78ec9625d9`); the inventory
and the guides carry what that read found, each labelled source. **The live
pass was blocked**: with the machine's load average between 100 and 220 on 10
cores from other sessions, lane `18103` passed `doctor` five times but the
guest page never drew a candle in five boots over two and a half hours (see the
load bullet in Baseline preconditions). Nothing on `849fb08e95` was driven, so
every "last driven" stamp below is still the 2026-10-29 drive on `78ec9625d9`.
Logs (no frames): `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/vk-nightly-20261030/r1/`.

Previous pass: 2026-10-29 (nightly). Source read and live drive on the same
tree, `origin/main` `78ec9625d9` (56 commits past the 2026-10-28 tree
`29c9cda0a2`). Lane `18103` in a detached worktree with the operator's
`.env.local` linked in, a guest lane with no JWT whose backend proxy is a remote
dev box with a seeded catalog. Driven: every guest-reachable sub-feature of the
nine guides again, the lone-bar wake heal, and the new outcomes a guest can
reach: the Predict tab (Polymarket and HIP-4 behind venue chips, a Polymarket
event charted), the hover quick-search list, the self-explaining indicator
settings rows and the Ask block's hide and show, the Volt theme row, the drawing
colour popover's keep and revert and a cancelled creation, the heatmap and
layout-sync switches, and the input-method guard (the composing `Escape` gap is
fixed). Not driven: anything behind sign-in (no agent credentials), the
Super Search Guides section (the dev backend answers `surface:false`), and
voice, which stays absent on a guest. Evidence (local, `evidence check`
passed): `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/vk-nightly-20261029/r1/`.

## Baseline preconditions

- **Check the backend before you plan the guest walls.** The `/api/v1` and
  `/api/v2` proxies go to `VITE_BACKEND_DOMAIN` (`http://dboons-nutz:3000`, a
  tailnet name). With Tailscale stopped (2026-11-17, and again 2026-11-20) it does not resolve, the
  lane issues no guest token, and the pass becomes a no-session pass: data
  surfaces work, walls read as the email card. `curl -s -o /dev/null -w
  '%{http_code}' -X POST http://127.0.0.1:<lane>/api/v1/auth-v2/refresh-token`
  answering `502` is the tell (on 2026-11-18 and 2026-11-21, with the name resolving, it answered
  `200`, and on 2026-11-21 the tracked `doctor` passed twice in two). Do not start Tailscale for the operator; drive
  what the data plane allows and mark every wall pending. On such a lane the
  tracked `doctor` exits non-zero on its catalog line (`/scripts/query
  answered 502`) even though its backend line already says `guest lane
  only`. Hub PR #26 (`daryl/verify-kiyotaka-doctor-backend-domain-20261117`)
  reads that `502` as part of the unreachable backend; until it merges, run
  that branch's `bin/control-kiyotaka` for the pass (it passed twice in two
  on 2026-11-20, and again on 2026-11-27 and 2026-11-28, PR still open) and say so in the
  report. On 2026-11-27 the name was gone from the tailnet itself
  (`tailscale status` listed no `dboons-nutz`; `nslookup dboons-nutz
  100.100.100.100` answered NXDOMAIN), not just from the system resolver.
- Launch the lane on its **assigned** port (`18097`–`18197`), bound to
  `127.0.0.1`: `./control-kiyotaka up`. Never pick a free port, never `8080`.
  `doctor` reporting `lane FOREIGN` means another checkout holds the default
  port — a neighbouring worktree's live lane, not residue. Do not reclaim it:
  take another slot with `KIYO_LANE_PORT`, and set `KIYO_SESSION` too so your
  browser commands cannot drive the neighbour's tab.
  Every later command in the run needs the same two variables exported.
- `./control-kiyotaka doctor` exits zero. The `chart-schema` line must read `ok`,
  or `not-aliased <version> (dev serves node_modules)` when there is no sibling
  `orange-shared` checkout, which is also fine.
- **The lane needs the operator's `.env.local`.** A new worktree has none, and
  the guest boot then gets `Backend error: unauthenticated` from the gateway and
  zero candles while `doctor` stays green. Link it in before `up` (see
  [chart boot](./chart-boot-and-data-plane.md) Gotchas). With it, `doctor`'s
  `backend :3000 DOWN` line is about `:3000` only; the lane talks to whatever
  `VITE_BACKEND_PROXY_TARGET` names.
- **Read `uptime` before you plan a pass. A loaded machine cannot boot a dev
  lane, and nothing in `doctor` says so.** On 2026-10-30, with the load average
  between 100 and 220 on 10 cores from other sessions, every `doctor` passed while the page
  showed `Startup is taking longer than expected` (the chart route never marked
  itself booted, `window.__BOOT_ERRORS__` empty), the guest's
  `POST /api/v1/auth-v2/refresh-token` through the lane took 18 to 50 s against
  the app's 15 s timeout (`[refresh-token] all retries exhausted`), the data
  worker died with an empty `Error initializing worker:` and parked, and
  `agent-browser` wedged with `os error 35` three times. The same request
  straight to the backend took under 2 s. Exporting the backend's IP as
  `VITE_BACKEND_PROXY_TARGET` before `up` (the process env overrides
  `.env.local`) cut the lane's proxy time to under 4 s, because Node's own
  lookup of the tailnet hostname took about 4 s under that load, but the boot
  still stalled. When the load average is far above the core count, report the
  pass blocked rather than reading those failures as product regressions.
- **When the gateway name stops resolving through the system resolver, map it
  in the browser (driven 2026-11-03).** That day `nc` and `curl` failed with
  `nodename nor servname provided` for `tsdb-gateway.int.ore.kiyotaka.ai`
  while `nslookup tsdb-gateway.int.ore.kiyotaka.ai 100.100.100.100` answered
  `10.1.1.10` and `curl --resolve …:443:10.1.1.10` got `302`. Close the
  session's browser and drive every browser command of the run through
  `agent-browser --session "$KIYO_SESSION" --args
  "--use-angle=swiftshader,--enable-unsafe-swiftshader,--host-resolver-rules=MAP
  tsdb-gateway.int.ore.kiyotaka.ai <address>"`, with the address read from the
  tailnet resolver that day. Re-set the viewport after the relaunch. The
  lane's own `/api` proxy did not need the name.
  **Since the wrapper reads `KIYO_BROWSER_ARGS` this is one export (driven
  2026-11-05).** `doctor` prints the fix itself when the system resolver has
  lost the name and the tailnet resolver answers: export
  `KIYO_BROWSER_ARGS='--host-resolver-rules=MAP
  tsdb-gateway.int.ore.kiyotaka.ai <address>'`, run `agent-browser close
  --session "$KIYO_SESSION"`, and every `control-kiyotaka browser …` then
  launches with the map; `doctor` reads `reachable at <address> through the
  browser's KIYO_BROWSER_ARGS map`. Its probe is one TCP connect: on
  2026-11-05 the address answered about four connects in five, and `doctor`
  failed four runs in a row over eight minutes (three of them reading
  `UNREACHABLE (system resolver and tailnet resolver …)`, two of those with
  the map already set) before passing on the fifth. Re-run it before calling
  the lane down.
  **When the tailnet resolver has lost the name too, try the last known
  address (driven 2026-11-06).** That day `nslookup
  tsdb-gateway.int.ore.kiyotaka.ai 100.100.100.100` answered NXDOMAIN, so
  `doctor` printed `UNREACHABLE (system resolver and tailnet resolver
  100.100.100.100)` and no fix. `curl -s -o /dev/null -w '%{http_code}'
  --resolve tsdb-gateway.int.ore.kiyotaka.ai:443:10.1.1.10
  https://tsdb-gateway.int.ore.kiyotaka.ai/v2/` answered `400` (the websocket
  path, no upgrade) three times in three; with
  `KIYO_BROWSER_ARGS='--host-resolver-rules=MAP tsdb-gateway.int.ore.kiyotaka.ai
  10.1.1.10'` exported, `doctor` passed on its first run and the lane drew
  live candles all pass. The same held on 2026-11-07: NXDOMAIN on both
  resolvers, `400` three times in three at `10.1.1.10`, and `doctor` green on
  the first run with the map. On 2026-11-08 the system resolver answered
  `10.1.1.10` again and `doctor` passed twice with no map, so read the line
  each run rather than carrying the map forward. On 2026-11-13 both
  resolvers answered NXDOMAIN again: `doctor` failed twice on the `v2
  gateway` line, `curl --resolve` at `10.1.1.10` got `302` three times in
  three, and with the map exported `doctor` passed and the lane drew live
  candles all pass. The same held on 2026-11-26: NXDOMAIN on both resolvers,
  `400` three times in three at `10.1.1.10`, and `doctor` green on the first
  run with the map.
  **When `10.1.1.10` does not answer either, point the lane at the public
  gateway (driven 2026-11-14).** That day both resolvers answered NXDOMAIN,
  `curl --resolve …:443:10.1.1.10` timed out three times in three, and the
  routing table had no tailnet route for `10.0.0.0/8`, so no map could work.
  The live site's own gateway, `wss://api.chart.ore.openmarket.xyz/v2/`
  (read from the production bundle), served this dev lane's guest JWT live
  candles, symbol search, the Tape and the Orderbook all pass. Export it
  before `up` and keep it exported for `doctor` (the process env wins over
  `.env.local`):
  `export VITE_V2_WEB_SOCKET_DOMAIN=wss://api.chart.ore.openmarket.xyz/v2/`.
  The wrapper's `doctor` reads the process env first only from the change
  sent for review on 2026-11-14; an installed wrapper without it still
  probes the `.env.local` name and fails the `v2 gateway` line. The first
  symbol search through it sat on skeleton rows for about a minute, then
  answered; later searches answered in about 5 s.
- **The stock Tape needs the stocks gate routed, and the operator's
  `.env.local` does not route it (driven 2026-11-06).** It has no
  `VITE_STOCKS_V2_WEB_SOCKET_DOMAIN` (and its CME line is commented out), so
  the stocks plane is unrouted: a US stock still charts (POLYGON candles over
  v2), but the Tape's market lookup fails at once and the panel falls back to
  the old trades stream (`AAPL/USD`, `No trades match filters`). To see the
  stock Tape, export `VITE_STOCKS_V2_WEB_SOCKET_DOMAIN` and
  `VITE_STOCKS_LIVE_FEED_URL` from the product's `.env.sample` before `up`
  (the process env wins over `.env.local`; never edit the operator's file).
  With them routed on 2026-11-06 the stock Tape's chrome mounted, but the gate
  answered nothing for this guest (`StreamMarkets timed out after 15000ms`),
  no print arrived and the AAPL chart stalled at 0 bars, so relaunch without
  the exports for the rest of a pass. See the right-side panels guide,
  `rp-stock-tape`.
- **A fresh headless device gets Lite charts by itself (driven 2026-11-09 and
  2026-11-10).** The software GL lane counts as a weak class, so about 12 s
  into a boot with no stored decision `kiyo:pref:light-charts` becomes `1` and
  a staying `.q-notification` (`Keep`, `Turn off`) sits at the bottom of the
  frame; `kiyo:pref:light-charts:decided` stays absent until `Keep` or `Turn
  off`. `Keep` clears it for the rest of the run. Clear it before a capture and
  record the state in any drag or performance read. See `set-lite` in the
  Super Search guide.
- **The stores are not window globals.** `chartStore`, `dialogStore` and
  `jwtStore` in these recipes are Pinia stores: read them as
  `document.querySelector('#app').__vue_app__.config.globalProperties.$pinia._s.get('<id>')`
  with the ids `chart`, `dialog` and `jwt` (`typeof chartStore` is
  `undefined` in the page).
- **Keep the tab visible.** A headless tab drifts to `visibilityState: hidden`
  mid-drive, which freezes rAF and runs the app's hidden path. Since the sign-in
  card became an animated sheet (`4b8f78a775`) this also strands its exit: an
  `Escape` on a hidden tab sets `isAuthenticationDialogOpen` to `false` but
  leaves `.login-signup-overlay` in the DOM as `dialog-style--leaving` (pointer
  events off, its animations parked), so the overlay union reads `1` and a
  dismiss helper sees a wall that is already gone. Re-front the tab and read
  again (driven 2026-11-04: it drifted hidden five times in one pass). Check
  `document.visibilityState` before each capture, and re-front with
  `./control-kiyotaka browser tab` then `./control-kiyotaka browser tab t1`
  (a `tab t1` sent straight after an `open` did not take on 2026-11-02; read
  the state back). The Orderbook is the canary: its ladder never mounts while
  the tab is hidden, while the Tape keeps printing and every `eval` answers.
- **A lazy panel's first open can reload the page.** Driven 2026-11-12: the
  first Orderbook open made vite log `dependencies optimized: ...` and
  `optimized dependencies changed. reloading`, and the page went back to the
  boot splash; the guest workspace came back on COINBASE BTC-USD 1h with every
  pick lost. A cold boot that races the same optimizer can leave a `Failed to
  fetch dynamically imported module` entry in `__BOOT_ERRORS__` that a warm
  reopen does not repeat. When a drive suddenly reads default state, grep the
  lane log (`.control-kiyotaka/lane-<port>.log`) for `reloading` before
  calling it a product fault, then re-drive from the top.
- Viewport set to `1440 900` before any layout assertion.
- Candles present: `window.tc[0].metadata[0].rawData.length > 50`. Budget two
  minutes on a cold boot.
- Interval read, never assumed: `chartStore.activeInterval` (a guest with no
  stored state lands on `1h`).
- The catalog endpoint serves AND is seeded. `doctor`'s `catalog` line probes
  `/scripts/query` and catches a `500`, but a `200` only means the endpoint
  answered: an unseeded local mongo serves `200` with zero official rows. The
  seeded check is in the dialog, under `Browse all indicators` — a header reading
  `OFFICIAL INDICATORS 0` plus a banner naming
  `node scripts/seed-official-catalog.mjs` means `ind-catalog` is unreachable, and
  that is an operator-stack blocker, not drift.
- `doctor`'s `freshness` line read before anything else. A clean tree on `main`
  says nothing about whether it is CURRENT: a checkout hundreds of commits behind
  `origin/main` serves stale code while every other doctor line reads green, and
  a whole pass can then describe an app nobody is running. This has happened —
  one pass drove a tree 324 commits behind, so its live evidence and its
  source findings were about different code. When the line says BEHIND, either
  bring the checkout forward first (the operator's call, not yours) or label
  every finding with which tree it came from.
- `doctor` run twice on a freshly-`up`ed lane, with the second run believed. Its
  first transform probe compiles the module graph cold and has exceeded the
  budget, printing `the tree does not compile` about a healthy tree.
- BOTH first-load overlays cleared: the once-per-device ink tutorial
  (`find testid ink-tutorial-close click`) and the signup modal. The order varies
  (2026-10-27: signup modal first, ink tutorial after it), so read the top
  overlay and dismiss what is there. They share the
  `.dialog-style.dialog-overlay` shell, so probing only the signup modal's testid
  on a fresh device reports `No element found` and reads as a stuck modal.
- Guest signup modal dismissed
  (`find testid guest-signup-modal-close-btn click`) — dismiss it immediately
  before each capture, never once up front. Do **not** drive it by the name
  `Close`: three buttons answer to that name and the matcher picks one under the
  overlay.
- Nothing on top:
  `eval "document.querySelectorAll('.q-dialog, .dialog-style, [role=dialog].open').length"`
  reads `0`. Do **not** count bare `[role=dialog]`: the signup modal and both
  app dialogs are `.dialog-style` overlays carrying no `role=dialog`, so that
  count stays `0` whether or not something is on top.
  The union does not see an indicator's settings card either: since
  2026-10-28 it docks at the right of the chart as `[data-testid=settings-panel]`
  and the union reads `0` while it is open. Probe it by testid.
- **`jwtStore.isGuest` is not a guest check.** A lane started by
  `control-kiyotaka up` can carry NO JWT at all: `jwtMetadata` stays absent, so
  `isGuest` AND `isLoggedIn` both read `false` and the role is `null`, while the
  UI still says `Guest Workspace`. Record which state you drove.

  **The flag-override recipe a previous pass recorded here is DEAD.**
  `GUEST_DEFAULT_FLAGS` was emptied — `search-v2`, `option-chain`, `pulse`,
  `wrun-registry`, `free-tier-v2`, `voice-control` and the rest were all
  graduated out of the flag system during October 2026. Setting
  `kiyo.flag-overrides` for any of them does nothing. Delete that step from any
  recipe that still carries it. The table now lives in
  `src/constants/guest-default-flags.constants.ts` and holds three entries,
  all `true`: `indices-otc` (since `03b9fb5888`), which lists the index and
  yield venue for a guest, `opra` and `gpu-shapes`. `gateway-v3` left with
  the `/v2` wire (`1e9c978b51`; source, 2026-12-27). The override still lights a flag the registry
  reads through `isOn`: on 2026-11-19 `{"pane-sides":true}` and a reload made
  a guest's `isOn('pane-sides')` read `true` (see the indicators guide's
  `ind-pane-sides`). `us-equities-full: true` (from `bda0563ab1`) left with the
  flag itself: the US stocks surfaces a free account gets on the 15-minute
  delayed lane are now every session's, guest included. A guest's `feature-flags` store read `isOn('gateway-v3')` `false` and
  `isOn('us-equities-full')` `true` on 2026-11-06. A listed key is the
  guest's final answer from boot.

  What replaced them is a **signed-in check**, not a flag: most graduated gates
  read `isSignedInSession()`, which needs a real JWT `id` and a non-guest role.
  On 2026-11-03 the same `up` gave a lane WITH a guest JWT (`isGuest` true,
  `isLoggedIn` false), so read the state on every run.
  So a no-JWT lane and a real guest both fail them, and the practical split is
  now signed-in versus not:

  - The V2 symbol dialog is **structural**, not flag-gated: V2 renders whenever
    the dialog is opened from a main chart on desktop and is not pair/screener/
    comparison mode. Guests get V2 there. The legacy `intent-filter-class-*`
    dialog appears only in those excluded contexts.
  - Surfaces that now need a signed-in session include the `memecoins` and
    `options` category tabs, Events/Earnings panels, the Pulse lane, the 4x4
    free-tier grids, and voice control.

  Source-verified on `fcc8e53b12`; not driven.
- **Identify the overlay before dismissing it — there are now two, and they
  alternate.** A guest boot raises the ink tutorial AND the signup modal, and the
  signup modal re-raises ~15s after the last blocking surface closes, so a
  multi-step drive gets interrupted repeatedly. Three drives were lost this pass
  clicking `guest-signup-modal-close-btn` while the INK TUTORIAL was the thing on
  top. Read what is there, then dismiss that:

  ```bash
  ./control-kiyotaka browser eval \
    "(()=>{const d=[...document.querySelectorAll('.dialog-style,.q-dialog')];return JSON.stringify(d.map(x=>[...x.querySelectorAll('[data-testid]')].map(y=>y.dataset.testid)[0]))})()"
  ```

  A `covered by <div.dialog-style.dialog-overlay>` failure means re-read, not
  retry.
- **A guest's flags can now change after load (`dc37aee901`; source, 2026-12-28).**
  Beside the build's table, a page with a guest token takes the server's
  public launch flags once the first chart has painted. Read a flag after the
  candles, not at boot (`guest-launch-flags`).
- **An authed lane cannot be self-served.** Driven 2026-10-23: the local dev
  stack's login form does not do password auth by default — it sends a
  **6-digit sign-in code by email**, which the harness cannot read. On 2026-10-27
  the form also offered `login-signup-use-password-btn` and a passkey, but no
  agent has credentials for either. So every "authed lane" claim in
  this map is currently unverifiable by an agent alone, and a guest-walled
  surface can only ever be proven as far as its wall. Ask the operator for a code
  or a password-capable account before planning an authed run; do not burn a pass
  discovering this again.
  Since `906df31d1b` (2026-10-29) the product repo's own project-local skill
  (`.claude/skills/verify-kiyotaka/SKILL.md` and `sign-in.md`) describes a
  signed-in route: `agent-browser --restore kiyo-verify-auth-<target>` carries a
  saved login per target (`local`, `int`, `prod`), and `local` re-signs in from
  an `agent-browser auth` profile named `kiyo-local`. That profile is bound to
  port `8097`, the operator's port, which this map never drives, and on
  2026-10-30 `agent-browser auth list` printed `No auth profiles saved` and no
  `kiyo-verify-auth-*` file existed. So the route does not reach an agent lane
  yet; an operator-saved profile for an agent port would open it.
- **`browser eval` returns JSON with escaped quotes.** A store read such as
  `{"open":true}` comes back as `"{\"open\":true}"`, so a shell `case` or
  `grep` on `"open":true` never matches. Strip the backslashes (`tr -d '\\'`)
  before matching. On 2026-11-01 a helper that compared the raw string skipped
  every `Escape`, the first wall stayed up, and seven Panels rows read as walled
  by the previous row's id until the match was fixed.
- **The v2 gateway is a tailnet-only name, and it can stop resolving mid-pass.**
  `tsdb-gateway.int.ore.kiyotaka.ai` is NXDOMAIN on public DNS; only the
  tailnet resolver `100.100.100.100` answers it, and `tailscale dns status`
  shows no split route for it on this machine. On 2026-11-01 it resolved at
  05:00 local and stopped at about 21:55 UTC: `doctor`'s `v2 gateway` line
  flipped to `UNREACHABLE`, `connection-status-chip` read `Reconnecting…`, the
  console filled with `v2 Streaming socket error` / `v2 Orderbook socket
  error`, OI and funding read `—`, the live panels sat on `Waiting for …`, and
  a reload still painted candles from the OHLCV cache. Re-run `doctor` before
  reading any empty live surface as a regression, and do not start the wake
  heal while the line is red.
- **The counter reads `Indicators n/3`, with the word.** The SKILL's "bare
  `2/3`" is stale: on `120d5d5d32` `tb-indicators-btn` read `Indicators 1/3`
  at boot and `Indicators 3/3` with three overlays.
- **`lean-scripts` is on for every browser (`229c58214a`; source, 2026-12-28).** A
  script nobody can see (its eye off, its pane folded, the chart scrolled
  back) waits instead of running, so make it visible before you judge its
  output. A side stored earlier in `kiyo:exp:lean-scripts-50` is ignored. To
  compare with the old behaviour set
  `globalThis.__KIYO_LEAN_SCRIPTS__ = false` before the app starts, and
  record it (`docs/features/perf/lean-scripts.md`).
- **Name the side of the other experiments too (source, 2026-12-28).** The list is
  `src/utility/chart/engine-policy/engine-arms.registry.ts`. A stored
  `kiyo:exp:` key counts only while the experiment covers part of the
  browsers.
  - `lean-memory` and its newest steps, `lean-memory-next` (every browser,
    `b496e53501`, `2f1eeda3ba`): some menus, tickets and Board parts load at
    their first use, so a first press can show a loading frame. Force it with
    `localStorage['kiyo:debug:lean-memory']` = `0` (off), `3` (without the
    newest steps) or `7` (all, the default).
  - `smooth-press-first` (one browser in five, `51adabb614`): a press lights its
    control before the chart switches (`int-press-first`). Pin it by setting
    both `kiyo:exp:smooth-loop` and `kiyo:exp:smooth-press-first-20` to `on`,
    or the second to `off`, and reload.
  - `kept-profiles` (one browser in five, `eec03890e3`): session profiles and
    Volume Footprint keep their picture on the graphics card during a drag or
    a zoom, so numbers and thin lines can differ for a moment while the chart
    moves. Set `globalThis.__KIYO_KEPT_PROFILES__` to `true` or `false` before
    the app starts. Compare pictures at rest. (Source, 2026-12-29.)
  - `load-half` (every desktop browser, `ea080c5a38`) works only on the
    public production host, so a lane never shows it (`boot-held-version`).
  - `chart-first` (`3efab99ea2`) and `early-code` (`b746dd4124`) are gone.
- Never drive an instance this verification run did not start.

## Driving conventions

- Start every recipe from the baseline unless its preconditions say otherwise.
- Prefer ARIA roles and accessible names over CSS selectors or DOM position.
  Where a control has no accessible name — layout grid cells, Panels rows, drawing
  tools — fall back to `find testid <data-testid>`, which this app populates well,
  rather than concluding there is no handle. Chart-type entries DO carry names, but
  as `generic` nodes, so match their text rather than a button role.
- **A name is not a handle if several controls share it.** A guest boot carries
  three buttons named `Close`; `--name "Close" --exact` picks one of the two that
  sit under the signup overlay and the drive dies as `covered by
  <div.dialog-style.dialog-overlay>`. Where a name is ambiguous, use the testid.
- Never key on an accessible name that is really *content*. The symbol-search
  field's name is the current symbol; match its placeholder instead.
- Browser actions run through `control-kiyotaka browser`, terminal actions
  through `control-kiyotaka cli -- <command>`.
- Treat every command as literal. Keep quoted names and flags unchanged.
- `agent-browser`'s fill text is **positional**:
  `find <locator> <value> fill "<text>"`. There is no `--text` flag; passing one
  types the literal string `--TEXT <text>` into the field and the failure looks
  like a search that returned nothing.
- Check an exit code unpiped. `cmd | tail` reports `tail`'s status, which has
  produced both a false "the wrapper swallows failures" finding and a false
  `doctor` pass in this map's own history.
- Assert engine state (`window.tc`) for anything the a11y tree cannot see. The
  chart canvas is WebGL and carries no accessible structure.
- Restore seeded state after a mutation. Never remove proof artifacts.

## Lanes

Each entry names the lane it needs. **Guest** needs only the lane; **authed**
needs the operator's local stack (`:3000`, `:4001`) plus a login, and mutates a
real account's autosaving workspace — use a throwaway account.

A guest-lane surface can still stop at a sign-in wall partway through: the entry
point opens, the control responds, and the *commit* raises
`Sign in or create an account`. `src/constants/authFeatures.constants.ts` is the
registry of every gated surface — 47 ids in the `FeatureId` enum (counted
2026-12-25 on `27d9246f9e`; 44 on 2026-11-02 on `a4488341f6`; 45 on 2026-10-29, `TRADE_LIQUIDATIONS` left with
the panel), among them `MULTI_CHART`, `MONITOR`,
`SCRIPT_EDITOR`, `TERMINAL`, `INDICATORS`, `WORKSPACE`, `ALERT`, `WATCHLIST`,
`FAVORITES`, `ONE_SECOND_INTERVAL`, `TAPE_MODE` and `LAYOUTS` — and
`promptGuestLogin` is what raises the wall. Read it before mapping something as
guest-reachable, and report the wall as the unmet precondition rather than
photographing a click that did nothing. Clear the wall with `Escape` before the
next step: it has no close button but it is not sticky, and
`dialogStore.guestLoginFeatureId` names the surface that raised it.

## Proof and skip reporting

- Capture the user action and the resulting state, not only the final screen.
- Chart proof is a **triple**: the engine-state read, the accessible name, and a
  screenshot. The first is the side effect, the last is the only thing that
  proves pixels were drawn.
- CLI proof includes the command, stdout, stderr, and exit code.
- Frames and `evidence-manifest.json` go in `artifacts/<run-id>/<revision>/`;
  validate with `./control-kiyotaka evidence check <run-id> <revision>` and hand
  back that path. There is no publish step on this seat. Never hand back a lane
  URL.
- Report an unreachable path with the attempted command and the unmet
  precondition. Never report a skipped entry point as verified via another path.

## Feature entry contract

An H1 title, one paragraph of user-visible behavior, then exactly four H2s in
order: `Sub-features`, `How to get to it (user POV)`,
`Driving it with control-kiyotaka`, `Gotchas`.

Keep implementation detail out. Name only user paths, stable handles, required
state, commands, and observable proof.

## Which dialog am I on?

No flag picks the dialog any more. `search-v2` graduated and
`GUEST_DEFAULT_FLAGS` holds `indices-otc`, `opra` and `gpu-shapes`, all
`true` (`gateway-v3` left in `1e9c978b51`, `us-equities-full` graduated in
`06e62c10c2`); none of them picks the dialog. On 2026-11-25 on `ec531568de` a guest open read `v2` 20,
`legacy` 0. On 2026-11-24 on `8cd7ad448e` a guest open read `v2` 20,
`legacy` 0. On 2026-11-21 on `92f4a841ef` a guest open read `v2` 20,
`legacy` 0. On 2026-11-18 on
`cff04f9a01` a guest open read `v2` 20, `legacy` 0. On 2026-11-10 on `c2c02b7b42`, 2026-11-09 on `32dd0c6354`, 2026-11-08 on `943281a2eb` and
2026-11-07 on `dced88e06a` a guest open read `v2` 20, `legacy` 0, as on 2026-11-05 on `87a325f4ab`. The dialog is V2 when it opens from a main chart
on desktop and is not in pair, screener or comparison mode. Every lane, guest
included, gets V2 there, so `sym-scope` is a guest proof. The legacy
`intent-filter-class-*` dialog appears only in the excluded contexts and on
mobile. Source-verified on `df3fdcb62e` (`isSearchV2` in
`src/components/symbolSelection/SymbolSelectionDialog.vue`) and driven
2026-10-27 on `7290d33d10` and 2026-10-28 on `29c9cda0a2`: a guest open read
`v2` 22, `legacy` 0 both times. On 2026-10-29 on `78ec9625d9` it read `v2` 20,
`legacy` 0: the `hip4` tab and its hidden twin are gone (`93b3a757c0`).

The gate has changed three times, so read it off the DOM at the start of any
symbol run:

```bash
./control-kiyotaka browser eval \
  "JSON.stringify({v2:document.querySelectorAll('[data-testid^=search-v2-category-]').length,legacy:document.querySelectorAll('[data-testid^=intent-filter-class-]').length})"
```

## Features

- [Chart boot and the data plane](./chart-boot-and-data-plane.md) — guest (the
  wake heal recipe needs the backend reachable for the wake's token refresh)
- [Indicators](./indicators.md) — guest (the official catalog needs a SEEDED
  backend, not a login: the operator's remote dev backend is seeded; a fresh
  local stack needs `node scripts/seed-official-catalog.mjs`)
- [Symbol search and the ticker bar](./symbol-search-and-ticker-bar.md) — guest
- [Script editor and kScript](./script-editor-and-kscript.md) — guest proves the
  read-only drawer through Super Search and the toggle's wall; kScript is
  retired on this tree (no engine, no date, no flag), so the authed rows are
  TypeScript Indicators only
- [Watchlist](./watchlist.md) — guest proves the wall ONLY; every sub-feature
  behind it is unverified because this stack cannot be signed into by an agent
- [Voice control](./voice-control.md) — NOT guest-reachable: the `voice-control`
  flag graduated to `isSignedInSession()`, so the override is dead and a guest
  lane has no mic, chip or seam at all
- [Super Search and settings](./super-search-and-settings.md) — guest (Super
  Search, theme and formula rows, Keyboard shortcuts, Appearance, Language,
  Release notes, Chart settings' pages and search, My layouts, and the
  shared sign-in wall with its feature ids)
- [Right-side panels](./right-side-panels.md) — guest for Orderbook, the Tape
  with its docked Liquidations (the Trades and Liquidations panel is retired),
  the three stats panels, Journal, Alerts, Objects, the Screener and the
  heatmap popover, plus the World, country, ETFs and Calendar pages;
  Options, alert creation and seven Panels rows stop at the
  wall; the Breadth, Positioning, Ownership, Portfolio and payoff table
  surfaces are dark behind their own flags and source only (2026-12-19)
- [Drawing tools](./drawing-tools.md) — guest
- [Clip guest page](./clip-guest-page.md) — guest (`/chart/clip/<id>`; the
  private state is driven, a public clip needs an id)
- [Public om page](./om-guest-page.md) — signed out (`/home/post/<id>` at the
  host root; the not-available and failed states are driven, a public post
  needs an API with `social.publicOms` on; the clan guest page
  `/clan/<slug>` is source only)
- [Feed views and candles from your own data](./feed-views-and-candles.md):
  signed out with the `feeds` override, against a local relay rig; driven
  2026-11-19 on the branch `land/byod-any-data` (`2c2dc7fda0`) before it
  merged as !13599 (`b63afe412f`, 2026-11-20); not re-driven on `main`; needs a kit that ships `view-catalog.json`
- [A watch's events on the chart](./feed-events.md): signed out, and an owner
  stand-in, against a local relay rig; driven 2026-12-16 on the branch
  `daryl/watch-event-track`, merged as !15588, seen live the same day; the
  `feedEvents` market link driven 2026-12-17 on the branch
  `daryl/feed-events-link`, merged as !15695, production pick pending

## Surface inventory

Re-discovered 2026-12-29 from kiyotaka-frontend source on `origin/main`
`93419404a9` (51 commits past `51adabb614`). Against `51adabb614`: no route
was added or removed, and a symbol link takes `fresh=1`; no flag was added or
removed and `GUEST_DEFAULT_FLAGS` has no change; one experiment was added,
`kept-profiles`; Super Search renames its two agent rows and adds no provider;
the release catalog adds 4.70.0 and drops 4.38.0; the engine pin moves to
`1329.256` and the indicator kit stays at `0.137.1`. Of the names this map
quotes, two left the source, `exit-guard.ts` and `exit-guard-runner.ts`, which
moved into `@orangecharts/trading-core`; their rows say so. The screens listed
as not traced on 2026-12-28 were traced and have rows now. **Still not
traced:** the Look panel of a clan, the Membership sheet's own controls, the
feed steps of the sell wizard, and every Super Search row built from live
data. 30 rows are new. No row is live-verified tonight.

Re-discovered 2026-12-28 from kiyotaka-frontend source on `origin/main`
`51adabb614` (81 commits past `9ba696da18`). Against `9ba696da18`: the router
adds `ConnectTelegram` (`/connect/telegram`) and removes nothing; one flag was
added, `telegram-bot`, and none left; `GUEST_DEFAULT_FLAGS` has no change in
its entries; Super Search adds `post-to-telegram`; the release catalog still
tops out at 4.69.0; the engine pin moves to `1329.249` and the indicator kit
stays at `0.137.1`. Of the component and file names this map quotes, four
left the source, all from the desktop futures screens, and their rows now
name the replacements. Older screens in sharing, the console, the
marketplace, the Board, chat and the phone were traced to the door that
opens them, which gave 26 with no row. **Still not traced:** the
marketplace's seller, collection and checkout pages, the sell wizard's own
steps, seller payouts, and the controls inside Board settings and clan
sheets. `New feed` stays closed from every door (`MADE_FEEDS_READY` is
false), and the Board's trade record (`SocialWallTrades.vue`) is kept without
a door on purpose. 41 rows are new. No row is live-verified
tonight.

Re-discovered 2026-12-27 from kiyotaka-frontend source on `origin/main`
`9ba696da18` (231 commits past `66d0505d53`). Against `66d0505d53`: no route
was added or removed; five flags left (`fx-ctrader`, `fx-ctrader-desktop`,
`robinhood-trading`, `gateway-v3`, `data-load-family-second-child`) and none
was added; `GUEST_DEFAULT_FLAGS` loses `gateway-v3`; Super Search loses its
`ctrader` and `ctraderConnect` providers; the release catalog now runs from
4.38.0 to 4.69.0; the engine pin moves to `1329.243` and the indicator kit
stays at `0.137.1`. Seven cTrader rows are removed and one row says it has
ended. Beyond the diff, 529 page, dialog, panel, menu and card files whose
name this map does not hold were sorted by the screen they belong to. About
60 were followed to the door that opens them, which gave 14 older screens
with no row. **The rest were not traced one by one**, so parts of the Board,
sharing, the console, the marketplace and the phone chat may still hold
missing screens. 34 rows are new. No row is live-verified tonight.

Re-discovered 2026-12-26 from kiyotaka-frontend source on `origin/main`
`66d0505d53` (124 commits past `27d9246f9e`). Against `27d9246f9e`: the
router adds `ArticleGuest` and `CollectionGuest` (`/home/article/:id`,
`/home/collection/:id`) and removes nothing; one flag was added,
`wrun-dashboards`, none left, and `GUEST_DEFAULT_FLAGS` has no diff; Super
Search adds `clan-paid`, lists `new-dashboard` only with the flag and hides
`new-feed`; the release catalog still tops out at 4.69.0; the engine pin
moves to `1329.231` and the indicator kit to `0.137.1`. Beyond the diff, the
names of 354 page, dialog and panel files and all 112 route paths were
compared with this map. 223 file names did not appear in it. Many are parts of
a screen the map covers under other words; about 40 were looked up, which
gave 15 older screens with no row. **The rest were not traced, so more
missing screens are likely**, and settings inside a dialog were not compared.
33 rows are new. No row is live-verified tonight.

Re-discovered 2026-12-25 from kiyotaka-frontend source on `origin/main`
`27d9246f9e` (67 commits past `f8c62fa04d`). Against `f8c62fa04d`: the
router adds `ConsoleFeeds` (`/console/feeds`, `feedsConsoleGuard`) and
removes nothing; a dashboard is a layout, so it adds no route; one flag was
added, `integrations`, none left, and `GUEST_DEFAULT_FLAGS` has no diff;
`FeatureId` adds `DASHBOARD_COPY` and now counts 47; Super Search adds
`new-dashboard`, `wrun-whats-new`, `feeds-creator-home`,
`settings:integrations` and the `indicatorAuthor` provider; the release
catalog adds 4.69.0; the engine pin moves to `1329.226` and the indicator
kit to `0.135.0`. Of the 2,245 hyphenated names this map quoted in
backticks, none left the product source since `f8c62fa04d`. 25 rows are new.
No row is live-verified tonight.

Re-discovered 2026-12-24 from kiyotaka-frontend source on `origin/main`
`f8c62fa04d` (82 commits past `be62323078`). Against `be62323078`: the
router adds `ConnectDiscord` (`/connect/discord`, with
`/desktop/sign/discord` redirecting to it) and removes nothing, a clan
slug is read in lower case, and the Chart route takes `?press=<key>` out
of its address first; one flag was added, `post-to-discord`, none left,
and `GUEST_DEFAULT_FLAGS` has no diff; Super Search adds
`post-to-discord`, `Dot follows crosshair` and `Settlement as close`; the
release catalog still tops out at 4.68.0; the engine pin moves to
`1329.219` and the indicator kit to `0.130.5`. Of the 2,203 hyphenated
names this map quotes in backticks, one left the product source,
`social-clan-wall-tabs`, with the short form `-clan` of the Board's
account card; both are corrected. All 111 route paths were read against
this table: only `/connect/discord` had no row. 19 rows are new. No row is
live-verified tonight.

Re-discovered 2026-12-23 from kiyotaka-frontend source on `origin/main`
`be62323078` (81 commits past `38b24349f1`). Against `38b24349f1`: the
router adds `ScreenerChartPage` (`/screener/:market/chart`) and removes
nothing; no flag was added or removed; Super Search gains `pmSignal` and
`Chart: <market>` and loses `black-friday`; the release catalog still
tops out at 4.68.0; the engine pin moves to `1329.215`. Of the 1,752
handles this map quotes, seven left the product source, all from the
Black Friday card, the plans menu and the Panels menu's customize
button. 20 rows are new.

Re-discovered 2026-12-22 from kiyotaka-frontend source on `origin/main`
`38b24349f1` (43 commits past `bf2f6b1f7b`). Against `bf2f6b1f7b`: the
router drops `BetaInvite` and `MobileUnsupported`, `/pulse` redirects to
the chart (`/pulse/:address` stays), and the plans page gains the alias
`/pricing`, a root address too (`PRICING_PATH` in
`src/router/home-address.ts`); the `pulse-main` kill switch left the flag
list, no flag was added and `GUEST_DEFAULT_FLAGS` has no diff; Super
Search loses its `pulse` provider and gains `feedCommands`
(`feeds-catalogue`, `feeds-publish`, `feeds-new-bundle`); the release
catalog adds 4.68.0 (Screeners); the engine pin moves to `1329.213`. Of
the 2,051 hyphenated names this map quoted in backticks, six left the
product source: the Board door, the Wrapped card's X, Board and menu
buttons, and the feed detail's notice and Report buttons, all corrected
where they were recipes. No row is live-verified tonight.

Re-discovered 2026-12-21 from kiyotaka-frontend source on `origin/main`
`bf2f6b1f7b` (29 commits past `05209501ae`). Against `05209501ae`: no
route added or removed; the `options-desk` flag left `FeatureFlag`
(graduated, `c9cdc86e7f`) and the desk's guard now waits for the flag
map and sends `/options` to `/options/all-expiries` only after a failed
fetch; `GUEST_DEFAULT_FLAGS` has no diff; the Screener Super Search
provider adds the crypto markets' old names as aliases; the engine pin
moves to `1329.212`. Of the 2,053 hyphenated names this map quotes in
backticks none left the product source since `05209501ae`. Changed rows:
the Options desk, the Screener, the payoff table, the clan board, clan
trades. New rows: the Elliott Degree and fib Fill, the toolbar's Hide,
the security info card, extended-hours saved candles, date range
presses, Screener figures and Memecoins prices, Ownership shared spots,
Portfolio's cold open, the narrow payoff table, the alert summary level,
the dotted broker key, the footprint save, article cards and the block
menu, the disconnected shared account, feed history on the device, a
feed's record and Report, the screenshot failure toast, Replay hover
cards after the bar moves. No row is live-verified tonight.

Re-discovered 2026-12-20 from kiyotaka-frontend source on `origin/main`
`05209501ae` (20 commits past `1933c0df9f`). Against `1933c0df9f`: no
router, flag, `GUEST_DEFAULT_FLAGS` or Super Search provider diff (the
provider README only records the quick dropdown's own bond lane); the
engine pin moves to `1329.211`. Of the 2,039 hyphenated names this map
quotes in backticks none left the product source, but the short forms
`-side-scroll` and `-side-body` of the Board's right column did
(`social-board-page-side-column` is new). Changed rows: bond yields, the
futures Screener, the Board's call post, Footer date ranges. New rows:
the wrun Plus lock, Screener page rows, a pair typed whole, the
Watchlist glyph, the account records re-read, engine `1329.211`, the
held price axis row, an alert edit's stored level, no-time releases on
daily charts, Congress order, call notices and charts, the Board's right
column. No row is live-verified tonight.

Re-discovered 2026-12-19 from kiyotaka-frontend source on `origin/main`
`1933c0df9f` (111 commits past `e807755591`). Against `e807755591`: the
router adds `Breadth` (`/breadth`, `breadthPageGuard`), `Positioning`
(`/positioning`, `positioningPageGuard`) and `Portfolio` (`/portfolio`,
`portfolioPageGuard`), each after `marketPagesGuard` and landing on `/`
with its flag off, and the Screener's market list adds `futures`
(`/screener/:market(stocks|etfs|coins|cex|dex|futures|wrun)`); on a root
host the Screener and heatmap pages show at the host root
(`isScreenerLanePath`). Five flags were added, `market-breadth`,
`positioning`, `stock-ownership`, `options-payoff-table` and
`portfolio-page`, and one left, `cme-user-scripts`; `GUEST_DEFAULT_FLAGS`
has no diff. The engine pin moves to `1329.210`. Super Search adds
`open-breadth`, `open-positioning`, `open-portfolio`, the Ownership panel
row and the date range rows (`dateRange:<id>`); the release catalog only
renames `Price only` to `Live price`. Of the 1,964 hyphenated names this
map quotes in backticks, one handle is gone from the product:
`feed-event-more`; `mp-state-retry` and `cal-list-seg-<id>` left the
source text but are still rendered, built from a prop. Changed rows:
Go to date, the countdown, the Calendar page, Charts Wrapped, the Options
desk, a US stock's venue pane, CME user scripts. New rows: Breadth,
Positioning and the COT pane, Ownership, Portfolio, the Options payoff
table, the futures Screener and page, typed formula chains, Live price
home, footer date ranges, the tools on engine `1329.210`, the held
countdown and layout links, the Calendar controls and country page,
Wrapped on return, the holiday hat, stream and voice fixes, Board fixes,
the feed card. No row is live-verified tonight.

Re-discovered 2026-12-18 from kiyotaka-frontend source on `origin/main`
`e807755591` (72 commits past `a3d2fa60f4`). Against `a3d2fa60f4`: the
router serves `Calendar` at the host root like World and ETFs (`/calendar`,
`CALENDAR_PATH` in `src/router/home-address.ts`, with
`calendarWarmGuard` and `calendarAddressFlagGuard`), and `Wrapped`
(`/wrapped`) mounts `NoopComponent`, opens the story over the chart when
the flag reads on, and always returns `/`. One flag was added,
`bonds-otc`; none left; `GUEST_DEFAULT_FLAGS` has no diff (`gateway-v3`,
`indices-otc`, `opra`, `gpu-shapes`). The engine pin moves to `1329.208`.
Super Search adds no provider or action; the release catalog has no new
version. Of the 1,969 hyphenated names this map quotes in backticks, one handle is gone from source:
`wrapped-page`. Changed rows: the Calendar page, Charts Wrapped. New
rows: bond yields, Big Trades on tick charts, the tick and range chart
fixes, contract rolls, the VRVP rows, Recents, the Screener's label
search, the Options desk, the Board fixes, the stream health capsule.
Live-verified tonight: boot, the ticker, the Indicators dialog, symbol
search, Watchlist, Super Search, the editor wall, drawing tools, the
Panels menu, Orderbook, the Tape, the clip and om pages, the sign-in
wall; partial: World, ETFs, the fund page, Calendar, Wrapped.

Re-discovered 2026-12-17 from kiyotaka-frontend source on `origin/main`
`a3d2fa60f4` (133 commits past `435636987f`). Against `435636987f`: the
router adds `EtfFund` (`/etfs/:ticker`, `marketPagesGuard`, no flag), sends
any other tail under `/etfs` to `/etfs`, and adds `Wrapped` (`/wrapped`,
off unless `charts-wrapped` is on); `screenerPageGuard` lets the ETF table
through with `screener-all-markets` off. One flag was added,
`charts-wrapped`, and one left, `perf-live-pace-budget`; `GUEST_DEFAULT_FLAGS` has no diff, and the engine pin
moves to `1329.205`. Super Search adds the `wrapped` provider
(`open-wrapped`), and every provider's greyed row now carries its reason.
The release catalog adds `4.67.0` `Tick charts.`, for viewers with the
tick row. Changed rows: the Layouts window, range and tick charts, the
ETFs page, the Options desk, the shared-chart capsule. New rows: Charts
Wrapped, the fund page and the ETF table's page, the tick charts launch
window and Go to date, own Indicators on range charts, greyed rows, the
Options column and list fixes, the Board fixes, delayed CME watchlist
rows, replay and ticket fixes, and the chart fixes. No row is
live-verified tonight.

Re-discovered 2026-12-16 from kiyotaka-frontend source on `origin/main`
`435636987f` (67 commits past `5bb4b10984`). Against `5bb4b10984`: the
router moves `Markets` to `/world` and `MarketsCountry` to
`/world/:country`, keeps `/markets/...` as `MarketsOld` (renders nothing,
`marketPagesGuard` redirects), adds `Calendar`
(`/calendar/:tab(earnings|dividends|ipos)?`, any other tail to
`/calendar`), and serves World and ETFs at the host root on
`openmarket.xyz`, `localhost` and `127.0.0.1`. No flag was added; the
engine pin moves to `1329.190`. Super Search's `open-markets` reads
`World`, `open-economy` lands on `/world#economy`, and the
`markets-pages` provider adds the Calendar page rows. The release catalog
adds `4.66.0` `ETFs.` (every viewer on a computer). Changed rows: World
and country pages, the ETFs page, tick charts, VRVP and range charts, the
Options desk. New rows: the Calendar page, the shared-chart capsule, the
shut-market word, typed keys, fib level text and text box templates, the
Ruler under Hide all, the call post, the session notice and the smaller
fixes. No row is live-verified tonight.

Re-discovered 2026-12-15 from kiyotaka-frontend source on `origin/main`
`5bb4b10984` (39 commits past `d6a48d4bcd`). Against `d6a48d4bcd`: the
router's `MarketsCountry` renders the new `CountryPage.vue`, and
`Economy`, `EconomyCountries` and `EconomyCountry` render nothing
(`NoopComponent`) while `marketPagesGuard` redirects them into
`/markets/<slug>#cp-economy` or `/markets#countries`. The flag registry
and `GUEST_DEFAULT_FLAGS` have no diff; the engine pin moves to
`1329.185` (through `1329.182`). Super Search's `open-economy` lands on
`/markets#economy`, and the `social` provider adds `clan-trades` and
`clan-trades-share`. Changed rows: the Markets and Economy pages, the
ETFs page, range and tick charts. New rows: clan trades, the Post dialog
and call maker, the people-only `@` list, tick charts on US stocks and
stored scroll-back, own Indicators on tick charts, VRVP on range charts
and the range fixes, the Options desk split and Close, the locked chip,
the 04:00 grid and the RTH/ETH view edges. No row is live-verified
tonight.

Re-discovered 2026-12-14 from kiyotaka-frontend source on `origin/main`
`d6a48d4bcd` (33 commits past `597a708095`). Against `597a708095`: the
router adds `Etfs` (`/etfs`, `marketPagesGuard`, no flag; a phone goes to
`/`) and, inside the Board shell, `SocialPlacesList` (`/home/places`) and
`SocialSearchPhone` (`/home/search`), both phone only under
`socialPhoneGuard` (a wider window goes to Home). The flag registry has
no diff; the engine pin moves to `1329.180`. Super Search adds `ETFs`
(`open-etfs`) to the `markets-pages` provider; both Options rows carry
the chart's `workspace` and `chart` keys; `Switch to RTH` and `Switch to
ETH` also show on a stock with extended hours, with new aliases; the
phone's Chat row folds into the social Chat row again on a signed-in
flagged phone. New rows: the ETFs page, the Board's 2026-12-14 return,
the phone notification center, the Options doors and desk changes, Bold
and Italic on drawings, `Alt+Shift+E`, the full chart clock, the one
ground settings window, range undo keeping Phantom bars and the
strategy tester's y labels. Changed row: the Board redesign revert
(what stays gone). No row is live-verified tonight.

Re-discovered 2026-12-13 from kiyotaka-frontend source on `origin/main`
`597a708095` (36 commits past `4feda540a8`). Against `4feda540a8`: the
router adds `Markets` (`/markets`), `MarketsCountry`, `Economy`
(`/economy`), `EconomyCountries` and `EconomyCountry` behind
`marketPagesGuard` (no flag; a phone goes to `/`), drops
`SocialPlacesList` (`/home/places`), moves `SocialArticle` back out of
the Board shell, and `chartSymbolLinkGuard` replaces the entry on every
press again (the redesign's Back fix is reverted). The flag registry and
`GUEST_DEFAULT_FLAGS` have no diff, and the engine pin stays `1329.179`.
Super Search adds the `markets-pages` provider (`Markets`, `Economy`) and
the range chart's `Phantom bars` toggle row and the `1T`/`10T` sizes;
the phone's Chat row no longer folds into the social Chat row, and
Notifications wears the Bell glyph again. Removed rows (the outcome is
gone from source, `49e7a4c6dd`): the Board on X's frame, the Board on a
phone and the chart's one chat window. New rows: the Markets and Economy
pages, the Board redesign revert, US ETF indicators and the night's
smaller fixes. Changed rows: the Options page, the Screener, range and
tick charts, the Board door and 2026-12-12's smaller fixes. No row is
live-verified tonight.

Re-discovered 2026-12-12 from kiyotaka-frontend source on `origin/main`
`4feda540a8` (75 commits past `61e5181b22`). Against `61e5181b22`: the
router adds `SocialPlacesList` (`/home/places`, a phone only; a wider
window is sent to Home) and moves `SocialArticle` inside the Board
shell; `optionChainRouteGuard` sends a guest to `Auth` with `redirect`
instead of Error404; the symbol link guard replaces only the boot entry,
so an in-app press keeps Back. The flag registry and
`GUEST_DEFAULT_FLAGS` have no diff; the flag store writes a per-account
mirror of `om-social-network` for the phone bar's Board slot. Super
Search: the phone's Chat row folds into the social Chat row on a
signed-in phone, Notifications wears the Inbox glyph, and main-series
style rows are offered only where the engine draws them. The release
catalog adds no version; `package.json` drops its `version` (the build id
is the only version). The engine pin moved from `1329.174` to `.179`.
No quoted handle was removed. New rows: the Board on X's frame, the Board
on a phone, the chart's one chat window, the build id, the saved view
restore, the main-series rows, the night's smaller fixes, `/v3` reads and
engine work. Changed rows: the Options page, range charts and the Board
door and Chat place. No row is live-verified tonight.

Re-discovered 2026-12-11 from kiyotaka-frontend source on `origin/main`
`61e5181b22` (144 commits past `bf129a8550`). Against `bf129a8550`: the
router adds no route; `/options` and `/options/chain` gain
`optionsDeskRouteGuard` (flag off, they move to `/options/all-expiries`),
and the screener page guard moved to
`src/router/guards/screener-page.guard.ts` and sends every
`/screener/*` and `/heatmap/*` address to `/` with its flag off. The flag
registry adds `range-charts`, `tick-charts`, `screener-all-markets`,
`options-desk` and `calendars-panel`, all read off for a guest;
`GUEST_DEFAULT_FLAGS` has no diff. Super Search adds the `rangeSizes` and
`tradeCountSizes` providers and gates the screener market rows, the
options desk rows and the calendar rows on those flags. The release
catalog adds `4.64.0` `Range charts.`, audience-gated to the range row's
viewers. The engine pin moved from `1329.170` to `.174`, pb-common from
`12.99.0` to `12.102.0`. One quoted handle was removed
(`social-cards-call-form`). New rows: range and tick charts, the crypto
change window, a clan's shared things. Changed rows: the Options page,
the Screener, the Calendars panel, Chart settings' pages, Replay, the
trading hub's broker words and the Board's call tools. No row is
live-verified tonight.

Re-discovered 2026-12-10 from kiyotaka-frontend source on `origin/main`
`bf129a8550` (159 commits past `e86b5bebe9`). Against `e86b5bebe9`: the
router adds `ScreenerPage` (`/screener/:market`, stocks, etfs, coins, cex,
dex or wrun) and `ScreenerHeatmapPage` (`/heatmap/:market`, stocks, etfs
or coins), with bare `/screener` opening the last view and bare
`/heatmap` the coins heatmap; `/options` (alias `/options/chain`) is now
the Options main page and desk, and the chain moved to
`/options/all-expiries` (`OptionsChainAll`); `SocialExplore` is deleted
(`/home/explore` redirects to Home); `SocialLearn` moved out of the Board
shell behind a guard that leaves for the guide site; new guards send a
signed-in viewer from the public clip page and `/user/<name>` to the
Board, and several routes hold the start screen (`holdBootLoader`). The
flag registry adds `cfd-deriv`; `GUEST_DEFAULT_FLAGS` and the engine arms
have no diff. Super Search adds the screener, options desk, calendar,
alert sentence and Chart settings parity providers and rows, and drops
the social `explore` row. The release catalog adds no version (`4.63.0`
stays latest). The engine pin moved from `1329.167` to `.170`,
trading-core to `0.17.0`. Two quoted handles were removed
(`clan-guest-take-seat-btn`, `clan-guest-not-now-btn`). New rows: alerts
from typed words, the Chart settings parity rows, the state page, the
sign-in fallback, the Deriv venues, the late tick and history buckets,
the legend row through a mode gate, the copy forms, the broker wait
notices and Lighter forget, the Board and clans round, the Home address
guards, the stray file drop, the `/v3` reads and the night's engine
work. Changed rows: the Options page (now the main page and desk), the
ETF screener (now the Screener), the Calendars panel (was market events
and the earnings calendar), the clip guest page, the clan guest page, the
Clans and Board round, and the `Pre` and `After` tag. No row is
live-verified tonight.

Previous discovery: 2026-12-09 from kiyotaka-frontend source on `origin/main`
`e86b5bebe9` (77 commits past `5affe8a380`). Against `5affe8a380`: the
router adds `AcademyCommunitySettings` (`/clan/:slug/settings/:section?`,
behind the clan twin guard, so a visitor without Home lands on the clan
guest page). The flag registry adds `drawings-known-bars` (a kill switch,
on unless minted off); `GUEST_DEFAULT_FLAGS` has no diff. The engine arms
add `profile-live-cadence` (every engine, a kill switch). Super Search
adds three call tool rows (`Target`, `Range`, `Path`) to the tools
provider while the Board is open. The release catalog adds no version
(`4.63.0` stays latest; the GEX clip is redrawn). The engine pin moved
from `1329.160` to `1329.167`. One quoted handle was removed
(`clan-guest-code-field`). New rows: the Alerts panel's signed-out and
failed states, the per-tab alert toast, the call tools, the member's clan
board with its settings page, the GEX Profile lines, the reset colours,
the slow-pause tick and the hand-zoomed pane, known candle times for old
drawings, the broker candle hand-back, the CME `Check again` card, the
quiet Variational swap, the Pre and After seed, pop-ups waiting for a
menu, the settings and dialog polish, a broker login's accounts, the
Lighter round, the Show me walk and the scale menus, the watchlist's
broker row and save order, the server venue list, the live feed redial,
the `/v3` reads and the night's engine work. Changed rows: the Alerts
panel, CFD alerts, the CFD venue, the clan guest page, both Clans rows,
the registry handoff, the CME delay card and Treasury 32nds. No row is
live-verified tonight.

Previous discovery: 2026-12-08 from kiyotaka-frontend source on `origin/main`
`5affe8a380` (69 commits past `a9e024b20f`). Against `a9e024b20f`: the
router adds `ClanGuest` (`/clan/:slug`, open to a signed-out visitor, the
twin of Home's `AcademyCommunity`) and `SocialExplore` (`/home/explore`,
signed in with `om-social-network`). The flag registry adds `cfd-alerts`
(dark, read with `isOn`), and `GUEST_DEFAULT_FLAGS` gains `gpu-shapes`
(on). The engine arms add `gecko-gpu-shapes`. Super Search adds the social
`explore` row and reads an exchange-prefixed name (`BINANCE:BTCUSDT`) as a
scoped symbol query. The release catalog adds no version (`4.63.0` stays
latest). No map handle was removed. New rows: the clan guest page, the
Clans and Board round, the favourite bar's hide Undo, paste selection, the
drawing save chain, replay's Space and the resting step keys, the layout
tab hover card, the US stocks night session, keys of any script, the
picker chip, favourites prices, the watchlist figure floor and socket-down
poll, the formula row's door and mark, CFD alerts and the alert hint and
conflict, the stored-edit conflict bar and settings retries, venue hover
names, the plan card wording, the history window, the futures exit guard,
the phone market cap rule, the `/v3` reads, and the night's engine work.
Changed rows: the GPU shapes drawer (on for guests), the footer session
switch, the feedback banner, Home addresses and Clans. No row is
live-verified tonight.

Previous discovery: 2026-12-07 from kiyotaka-frontend source on `origin/main`
`a9e024b20f` (42 commits past `f3e42e8cc2`). Against `f3e42e8cc2`: the
router adds `SocialArticleWrite` (`/home/write/:draftId`, a signed-in
guard, then the social page guard). The flag registry adds `ask-live-index`
(off for guests) and `gpu-shapes-notice` (a kill switch, on unless minted
off) and deletes `public-om-pages`; `GUEST_DEFAULT_FLAGS` has no diff. Super
Search adds and removes no row: the axis and settings providers reword
ticker-shaped aliases, and `useSuperSearch.ts` guards a stale open's
prewarm. The release catalog adds `4.63.0` (latest, no audience). No map
testid was removed; the night removed the never-mapped Board and om rows
from the right-click, legend, watchlist and Layout menus. New rows: the
What's new window, the ticker-shaped aliases, the held kind-rows slot, the
search list shape, the stale palette probe, the Ask round, the Elliott
`Line` switch, the settings window's layer, a position's `Price labels`,
the Journal delete and storage outbox, the removed Board and om rows, the
new-engine notice, a formula watchlist row, the social round with its
article write page, the broker and account round, the footprint side
words, and the night's engine and perf work. Changed rows: Release notes
(`4.63.0`) and the notifications bell. No row is live-verified tonight.

Previous discovery: 2026-12-06 from kiyotaka-frontend source on `origin/main`
`f3e42e8cc2` (475 commits past `5e29a3a700`). Against `5e29a3a700`: the
`FeatureId` registry and `GUEST_DEFAULT_FLAGS` have no diff. The router
adds `OmGuest` (`/home/post/:id/:by?`) and `OmGuestCard` (`/@:handle/…`),
both open to a signed-out reader. The flag registry adds `cfd-fusion`,
`cfd-otc-book`, `cfd-fusion-book`, `live-stopped-sign` (on unless minted
off) and `public-om-pages`, and `root-addresses` now defaults on. Super
Search adds `svp-other-side-delta` and `trade:one-click-ladder-orders`,
retitles `social:messages` to the Chat place, and shows Appearance on
desktop. Release Notes stay at `4.62.0`. Every testid the map quotes was
checked against the tree: only `voice-control-mic-dot` is gone. New rows:
the drawing settings window, Add level, Reverse, Duplicate, the grouped
Settings nav and Appearance page, the layout tab keys, the copy round,
the toast lanes, the public om page, the stopped-live grey, the Board
door and Chat place, the house dialog, CFD Fusion and the quote ladder,
the GEX picks, the profile Other side, the ladder-orders palette row, an
ended Polymarket market, the hover card and symbol switch, the night's
wrun round, and its engine and perf work. Changed rows: the connection
strip (`stall` and `long` driven), Lite charts, Chart settings' pages,
the digit chords, the notifications panel, the Settings dialog, and the
copy in the password and Price alerts rows.

Previous discovery: 2026-12-05 from kiyotaka-frontend source on `origin/main`
`5e29a3a700` (48 commits past `395a5ed78f`). Against `395a5ed78f`: the
router, `GUEST_DEFAULT_FLAGS`, the flag registry, the `FeatureId` registry
and the Super Search providers have no diff. New rows: the wrun docked
side table and row pick, the held axis menu row, the `Guest mode` button
and top bar glyphs, the hours choice per session family, pane choices kept
across tabs, the live stall re-reads, trades refused on quote-only venues,
a starred typed width's cell, the footprint hover tones and carried
profile base, a renamed Indicator's chart rows, the watchlist round, the
options exact root and OPRA units, Ask's one guide, the temporary `/new`
workspace, the symbol-row chip fit and the broker chip's card, the broker
round of the night, a refused publish's way out, the night's `/v3` reads,
and the night's perf and engine work. Changed rows: the `/new` link and the
Watchlist wall (re-driven). No user surface: a test-only commit
(`018819a921`).

Previous discovery: 2026-12-04 from kiyotaka-frontend source on `origin/main`
`395a5ed78f` (41 commits past `9bee4fa4a1`). Against `9bee4fa4a1`: the
router, `GUEST_DEFAULT_FLAGS`, the flag registry
(`packages/wrun-chart-host/src/constants/feature-flags.constants.ts`) and
the Super Search providers have no diff. Release Notes stay at `4.62.0`.
New rows: the session-feed `Load failed` chip and its retry, the wheel
over a pane card, the wheel-dead probe, the Fib `Show trend line`
switch, the currency pair group, Bitget retired, the stock option root
apart from a futures root, the phone sheet's Trade and Positions tabs and
the phone quick trade pill, the Rithmic quote capsule and closed-quote
retry, the cTrader asleep mark, the night's broker ticket fixes, the
unanswered entitlement, the feeds' YOUR SERIES rows and `<0.01%`, kScript
candle reads on seconds charts, the template spaces, the Rithmic capture
notice, a saved candle hole on session markets, the cloud wrun history in
one run, and the night's `/v3` reads. Changed row: the order flow gap tag
is removed (`02344e2515`). No user surface: the save-banner and passkey
diagnostics (`df25958d84`), the Ask help index refresh (`16eccfcac7`) and
the boot keys for the phone sheet labels (`af1d0dbafd`).

Previous discovery: 2026-12-03 from kiyotaka-frontend source on `origin/main`
`9bee4fa4a1` (53 commits past `2c7f921bfc`). Against `2c7f921bfc`: the
router and `GUEST_DEFAULT_FLAGS` have no diff. The flag registry gained
`variational-execution` and `cfd-otc`; none removed. Super Search adds,
removes and renames no row: only `providers/cexTrading.ts` changed (a
venue must be on the build's network, and the link rows take the venue's
own hint). Release Notes stay at `4.62.0`. New rows: the pinned pane
refit, the down page, the Pine large-script note, VWAP's seed case and
per-leg sessions, formula legs in capitals, the BlackBull CFD venue,
Variational Omni trading, cancel by what it takes, exchange order-history
ids and fills, the NinjaTrader linked exits, paper's quiet market, toast
labels on one line, two wrun fixes, the dominance and stock `/v3` sizes,
and the night's background history, restore and engine work. No user
surface: the `/home` and `/clan` ingress routes (`0e76e2203a`), the `/v3`
one-off reads of coin metrics, block sizes, a book's coin and a coin's
venues and option venues, and blk Solana pools (`61d0c27fee`,
`5cb30c01a8`, `92036f780a`, `7ef539b87f`, `18afc10a7b`), the served
window name (`d6200e91f7`), a category-less BYBIT profile and prediction
profiles on `/v3` (`0f4ef23514`, `68d1b3da43`), and test commits.

Previous discovery: 2026-12-02 from kiyotaka-frontend source on `origin/main`
`2c7f921bfc` (101 commits past `336a641123`). Against `336a641123`: the
router gained `/handoff` (`WebHandoff`, `src/pages/handoff.page.vue`).
`GUEST_DEFAULT_FLAGS` and the flag registry have no diff. Super Search
gained `featureCommands:svp-mode-levels-only` and
`settings:trade:futures-exits-follow`; none removed. Release Notes stay at
`4.62.0`; its yearly-plans line now reads `until 2 December`. New rows:
Session VP Levels only, the handoff link, the Trend Angle stats box, 24h
volume units, the Tape's `/v3` liquidations, the futures exits and stops,
the order flow gap tag and Rithmic's kept markets, the save capsule, Earn
Plus removed, the Seller Hub scroll, the TPO volume gate, the legend's
still dots and synced drag hold, the data-not-entitled message, the wrun
failure names and warm-up chain, a moved chart with a fixed range
profile, the trim floor and engine `1329.133` to `.138`, the `/v3` reads of
the night, market events polling, the connected ladder on a log axis, the
client tag and the favourite tools bar. Changed rows: Black Friday, the
price scale, the Orderbook, one look (Light logos) and the social network.
No user surface: analytics on chart row failures (`1871ba8d33`), the
restore herd (`503d7d7067`, `d1972414f4`), forced layout reads and
repaints (`abd89fcec0`, `579f1e3ab2`), the vendored `/v3` contracts
(`9283bd5cc3`), and test or docs commits.

Previous discovery: 2026-12-01 from kiyotaka-frontend source on `origin/main`
`336a641123` (32 commits past `51a3af0e08`). Against `51a3af0e08`: the
router moved the social section to `/home` (`/home/post/:id`,
`/home/bookmarks`, `/home/clans`, `/home/articles`, `/home/clips`,
`/@:handle` and its post, article, collection and feed paths, `/clan/:slug`),
rewrites the old `/board/...` paths, and drops `SocialVibes`.
`GUEST_DEFAULT_FLAGS` has no diff. The flag registry lost `om-board`
(`om-social-network` is the Board's only flag) and gained `root-addresses`.
Super Search gained `social:clans`, the
`socialArticles` provider and the signed-in `alerts:look:*` rows, and lost
`social:vibes`. New rows: the Indicators first arrow key, motion rest, a
pair read once, the exchange word past favourites, the prediction venue
ink, the shared sound picker, the alert ring and look rows, engine
`1329.128` and `.130`, a broker TP/SL line's P&L, the cTrader fill's
broker, the crypto Options exchange strip, the options flow 5m reach,
Variational swaps, the stock Tape's session table, the `/v3` reads, Home
addresses, Clans, Articles and kit `0.127.1`. Changed rows: Board
(Academy), chart clips' flags, the social network, Board settings, the
alert line style, and the Options quick view. No user surface: the
workspace save buckets (`e9ef124c15`, analytics only), `wrun-chart-host`
`0.30.0` (`c2916641ba`, the phone's Timeframe verdicts), the Board
skeletons matched to their rows (`76acdfb963`, a look), and a docs-only
commit (`2c4ad952b5`).

Previous discovery: 2026-11-30 from kiyotaka-frontend source on `origin/main`
`51a3af0e08` (40 commits past `ae816e402e`). Against `ae816e402e`: the
router gained the social routes behind `om-social-network` (`SocialOm`
`om/:id`, `SocialNotifications`, `SocialMessages`, `SocialSaved`,
`SocialLists`, `SocialList`, `SocialVibes`, `SocialSettings`,
`SocialProfile` `u/:handle`, `SocialFeedView`, `SocialMod`, `@:handle`).
`GUEST_DEFAULT_FLAGS` has no diff. The flag registry gained
`om-social-network` and lost `search-kind-rows`. Super Search gained the
`social.ts` provider (gated), the desktop `profile-script` command, Board
panel aliases, and keyword rows for the crosshair and session break rows.
New rows:
- The exchange doors in a stock's pane, the quick search and the classic
  search; benchmark tickers and the forex gets line.
- The OM social network and Board settings.
- The closed-market note's fold, crosshair style and width, session break
  look, and the legend's settings and values switches.
- Remove N Tools keeping locked drawings, the position Pips/Ticks chip,
  Fib Circles on the scales, and a drawing past the last candle.
- Treasury 32nds, and TPO Chart session on futures.
- The Indicators list held while a search waits, a folded wrun section's
  rows at first open, the GPU shapes drawer, a wrun panel dashboard, the
  broker pause card's instrument, kit `0.125.0` and kit `0.127.0`.
- Saved pane heights beside a Clean strip, the heatmap's live-hole
  refetch, Release Notes `4.62.0`, the collab take-copy, and the Board
  push click.

Changed rows: kind rows (no flag) and the US stock pane. No user surface:
the stalled-row analytics (`9c279c9e3d`), history pieces in flight
(`01273e3657`), the boot strip skins and banner rise (`6c4519e24d`, a
look), the `wrun-chart-host` releases, and the reverted UI clean-up
(`4d85a79953`; no map text described it).

Previous discovery: 2026-11-29 from kiyotaka-frontend source on `origin/main`
`ae816e402e` (25 commits past `511ce25e50`). Against `511ce25e50`: the
router has no diff, and neither do `GUEST_DEFAULT_FLAGS` nor the flag
registry. Super Search gained one provider row,
`toggle:zoom-price-with-time` (`settings.ts`), and its directory was
reordered (`superSearchDirectory.constants.ts`). New rows:
- The directory order, and `Zoom price with time`.
- The 8 to 60 sign-in password.
- A US stock's two-feed pane and summary, and the Options quick view
  snapshot.
- Engine `1329.117`, the fib levels look, and the Ruler cleared from
  another chart.
- An alert's delivery option, the slot charge up to the plan, and Pine's
  6 attempts.
- Two windows' layout sync, the wrun source reads, and the options flow
  select.

Extended: the MA ribbon's EMA hold (`d017530f30`). No user surface: the
failed-run and NinjaTrader telemetry (`6a3087d7f7`, `f8c5e3527b`), kit
`0.124.0` (`ac477641cd`), and the test-only `0d0bc0b623` and
`a2a3acca28`.

Previous discovery: 2026-11-28 from kiyotaka-frontend source on `origin/main`
`511ce25e50` (125 commits past `a79bf68710`). Against `a79bf68710`: the
router has no diff, and neither do the 44 gate ids nor
`GUEST_DEFAULT_FLAGS`. The flag registry gained `index-stand-in` (a kill
switch: unminted and guest read on) and `ask-show-me` (off unless minted,
off for a guest). Super Search changed two providers, and both rows now
land on the new Chart settings pages: `axis.ts` opens Scales & Spacing on
the price line row, and `synoptic.ts` opens Trading Hours on `synoptic`.
`useSuperSearch.ts` gained the Ask `Show me` rows; no provider row was
added or removed, and `settings:chart-settings:display` still exists.
Changed rows: the price line, tooltips, highlights, Lite charts, the
countdown, the interval stars, the pane sides, Shift+Add and the folder
drop. New rows:
- Chart settings as pages, and My layouts.
- The US100 and US500 stand-in history.
- `net drift`, and the Bar Statistics colours.
- The alert line style, and the magnet's reach.
- Engine `1329.113` to `.116`, and the cell nav bar.
- The locked Show on chip, and the options coin pins.
- The day-restart bar rule, and Ask `Show me`.
- The profile menu's pages, and the one-look style round.
- The broker round, and the CME wall's way out.
- The options data round, and the one-time holder's plan.
- The empty search line.

No user surface:
- The `/v3` moves: OPRA and stock block sizes, the Exchange menu and crypto index candles, which read equal to v2.
- The collab sync pill counter, the perf program notes, and the boot chunk and bar-arithmetic ratchets.
- The bundled help index and the Ask description repairs.

Previous discovery: 2026-11-27 from kiyotaka-frontend source on `origin/main`
`a79bf68710` (78 commits past `1d1a3e1410`). Against `1d1a3e1410`: the
router changed only in `chart-symbol-link.guard.ts` (a signed-out `/new`
link lands on `/`); the 44 gate ids and `GUEST_DEFAULT_FLAGS` have no diff;
the flag registry gained `fx-tick-volume` (a kill switch, on unless minted
off), `fx-ctrader-desktop`, `typed-interval-odd-hours` (a kill switch under
`typed-interval-widths`) and `search-kind-rows` (off unless minted, off for
a guest), and lost `slow-load`. No Super Search provider changed. Deleted:
`SlowLoadChip.vue` and the browser slow-load test (`a3da724c92`), so that
row is removed. New rows: forex tick volume, the Monday 1w floor, candles
without WebGL, the expanded pane kept, the dialog star's wall, the
signed-out `/new` link, kind rows, the day-restart sizes, the NYSE
holidays, the countdown at a session close, the continuous lead, Shift+Add
to all, the history-edge chip, the refused size named, the finer pin, the
FRVP note, the private package page, the Pine stall, the drawing bar's
first press, Show on for custom sizes, a drawing leaving its folder, the
alert drag verdict, the Tape's finer axis, the settings heading ink, the
sign-up name checks and the whole-feed link. Extended: the heatmap's off
and on look (`1d6da8cd63`), Release Notes (no table diff). No user surface:
the `/v3` moves (stock tape lookup, blk search, flow windows, unlocks, OPRA
live), Sentry sampling, the boot chunk holds, the wrun chart host releases
`0.26.0` and `0.27.0`, the alert replay spread, the Ask help index refresh,
and engine pins `1329.107` to `.109` (line text gap, long bar pattern,
stretched smooth line, future trend line points on session markets, the
crosshair after a keyboard pan; source).

Previous discovery: 2026-11-26 from kiyotaka-frontend source on `origin/main`
`1d1a3e1410` (76 commits past `ec531568de`). Against `ec531568de`: the
router, the gate ids and `GUEST_DEFAULT_FLAGS` have no diff; the flag
registry gained `one-account-dock` (a kill switch, on for a signed-in
desktop session) and `slow-load` (0% with an allow list) and lost none. The
Super Search providers changed only in `wrunRegistry` (a held Backspace no
longer re-runs it) and `symbolPick` (a pick can name its pane). New
user-facing files: `SessionFeedLine.vue`, `SlowLoadChip.vue`,
`BusyLabel.vue`, `SpokeSpinner.vue`, `CheckoutWaitLine.vue`,
`CTraderDockSection.vue` and `CTraderScopeFace.vue`; none deleted. Removed
with source evidence: the slow pace at rest row (`887347c37c` deleted
`rest-slow-pace.util.ts` and `.leaf.ts`). New rows: a guest's `/v3` page
with no `/v2` socket, custom sizes on every plan, the plans page's backtest
reach, the Shift+click Ruler, a locked position's labels, the heatmap's
off-and-on look, the first-frame stand-in, the indicator pane's decimals,
the cTrader dock section, the broker session feed line, the checkout busy
look and the slow-load chip. Extended: Release Notes (`4.61.0`), the wrun
volume reader (now draws), the feeds' Yours rows, and the Max plan sentence.
No user surface: the cTrader and Rithmic reconnect internals, the
`ctrader-core` lift, kit pins, nginx, the deploy probe and engine bumps
`1329.101` to `.104` beyond the rows above.

Previous discovery: 2026-11-25 from kiyotaka-frontend source on `origin/main`
`ec531568de` (142 commits past `8cd7ad448e`). Against `8cd7ad448e`: the
router and the 44 gate ids have no diff; `GUEST_DEFAULT_FLAGS` reads
`gateway-v3` through `GUEST_GATEWAY_V3_DEFAULT` (`true`), so a guest rides
`/v3` from its first dial (`9d2bbbeaa0`, `0fdc88b40f`); the flag registry
gained `futures-rithmic-order-life`, `futures-ninjatrader-seconds`,
`futures-seconds-from-connect` and `gpu-shapes` (unminted) and lost none.
The Super Search providers changed in `ctrader`, `ctraderConnect`,
`indicators` and `wrunRegistry` (a typed store search from two
characters). New user-facing files: `GuestLimitDialog.vue`,
`BlackFridayChartBanner.vue`, `BlackFridayMascot.vue`, `PlansHeroSale.vue`,
`CTraderLaunchHero.vue`, the `broker-connect/` cards,
`HLTicketPickButton.vue`, `BottomDockResizeHandle.vue` and eight cTrader
components. New rows: the guest limit card, the guest's `/v3` wire, the
quoted market's axis decimals, the interval stars, the Orderbook's decimal
grouping, the Objects folders, the ticket's price pick, the ticket's
refusal checks, the broker connect cards, the cTrader launch spotlight,
the cart return page, the OAuth consent headline, the support outreach
note, the GPU shapes switch, slow pace at rest and the index day candles.
Extended: the Indicators dialog (`/` for a guest), the position card (no
`Result label`), Release Notes, the plans page and Black Friday, cTrader,
the broker futures and replay. No user surface: the collab digest checks,
the cTrader restore timing, perf, CI and the engine bumps `1329.94` to
`.99` beyond the rows above.

Previous discovery: 2026-11-24 from kiyotaka-frontend source on `origin/main`
`8cd7ad448e` (269 commits past `92f4a841ef`). Against `92f4a841ef`: the
router and the 44 gate ids have no diff; `GUEST_DEFAULT_FLAGS` gained
`opra: true` (US options for guests, `6b3e077975`); the flag registry gained
`futures-rithmic-shared` and `futures-ninjatrader-resume` and lost
`draw-to-trade` and `cme-engine` (`tpo-chart` and `replay-trading` came and
went inside the range); `useFeatureGate` sends a full `workspaces`
allowance to a layout-limit sheet. The Super Search providers changed in
`featureCommands` (the `opra-realtime-data` row now reaches a guest),
`panels` (draw a trade is signed-in), `agents`, `axis`, `chartStyle`,
`ctrader` and `symbols`. New user-facing files: `CandlesHiddenCue.vue`,
`WorkspaceTabListMenu.vue`, `LayoutLimitList.vue`,
`PlusSheetLayoutsMeter.vue`, `PlanAddonAskDialog.vue`,
`FirstRunAskExamples.vue`, `RatingLinks.vue`, the replay trading
components and a set of cTrader components; deleted: the old CME purchase
pages and `CTraderHubRow.vue`. New rows: the candles-hidden chip, the
position Result label, the position card's one line per row, US options for
guests, the TPO chart, the legend fold on sub-pane rows, the price tag's
chips, a broker trading round and a drawing fixes batch. Extended: boot, the
Indicators dialog, symbol search, the walls, Super Search, Release Notes,
drawing tools, multi-chart, the Orderbook, Options, the OPRA and CME
purchase, the plans page and its cart, typed widths, draw a trade, cTrader,
replay, sign-up, first-run and workspace tabs. No user surface: the
gateway-v3 solo-arm and one-mode work, perf and scheduling, the live-feed
and diagnostics dump changes, engine bumps `1329.72` to `.90` beyond the
rows above, and tests and docs. Previous discovery: re-discovered 2026-11-21 from kiyotaka-frontend source on `origin/main`
`92f4a841ef` (103 commits past `7c937b0a1f`). Against `7c937b0a1f`: the 44
gate ids and `GUEST_DEFAULT_FLAGS` have no diff; the router moved
`ConsoleSubscription` from `/plus` to `/plans` and added a `/plus` redirect
that keeps the query and hash; the flag registry gained `fx-ctrader` and
`black-friday-2026` (no removals); the Super Search providers gained
`ctrader.ts` and `ctraderConnect.ts`, `featureCommands` gained a
`black-friday` row and the aliases `plans` and `ultimate` on the plans row,
`panels` runs the trade row through the rail's key, and `symbols` lost its
warm on dwell. New user-facing files: `BlackFridayTakeover.vue`,
`FooterSaleCard.vue`, `MovedToUltimateCard.vue`, `UltimatePlanName.vue`, the
three `market-data-bag/*.vue`, ten `pages/console/components/plans/*.vue`,
the cTrader components and `StrategyDeepRunBar.vue`; deleted:
`LiveByMarketTable.vue`, `SubscriptionFaq.vue` and
`market-intent-warm.request.ts`. The release list gained `4.58.0`. New rows:
the data add-on bag, the Max name, Black Friday, cTrader, the bare `T` and
the trade rail's key, the `Escape` fixes, the symbol button's seat, hide all
and lock all keeping account lines, the replay interval refusal, the
heatmap's kept range and chips, the strategy tester's server test, the
broker ticket's quote note with the dollar choice and the per-pane One-click
switch, NinjaTrader inside the desktop app, plan limit messages with the
watchlist caps, layout and template fixes, and a batch of menu and chrome
fixes. One row removed: the hover warm (`a8935a39a2` deleted it; its absence
was driven). The plans, timezone, typed interval, digit, typed width, spot
refusal, Net Longs & Shorts, drawing, legend row, Ask tile and moved-member
rows are extended. No user surface: the analytics bundling and cost cuts
(`a24c4e9bfc`, `c85016f142`, `d3ea4b751f`, `3ed4ed1204`, `2582c7c232`), the
`/v3` lane moves and keepalive (`805b123312`, `6f7121f025`, `5d44dd6539`,
`b89456cd04`; guests run v2), the wrun rebuild holds and order book parse
work (`dcf5bec7de` to `bee47778f0`), the request pace by plan
(`50f952d61d`) and the build fix (`bc1c52e324`). Previous discovery:
re-discovered 2026-11-20 from kiyotaka-frontend source on `origin/main`
`7c937b0a1f` (82 commits past `413f86e5af`). Against `413f86e5af`: the
router, the 44 gate ids, `GUEST_DEFAULT_FLAGS` and the flag registry have no
diff; the Super Search providers `tools` (aliases from the tool search's
registry), `symbols` (a warm hook on the row under the cursor), `axis` (the
Auto row eases) and `quickTrade` (a `one-click-trading` row for a connected
Hyperliquid session) changed. New user-facing files: `ToolSearchPanel.vue`,
`LevelsInkSwatches.vue`, `LevelChips.vue`, `ToolRowNumber.vue`,
`AlertDelayRow.vue`, `CmeDelayHoverCard.vue`, `MovedToUltimateHero.vue` and
`MovedToUltimateLimits.vue`; `useStrategyTesterExitCollapse.ts` is deleted
(the tester's exit lands in one frame, no behaviour change). New rows: the
tool search, one-colour fib, Gann and pitchfork drawings, the legend row's
buttons, the hover warm, the Latest and Reset view glide, one-frame dialogs
and motion, the Ask tiles' stop loss question, the session profile's roll,
Skew and Put/Call on stock and CME charts, a coarser indicator Timeframe,
CME dollar figures at the point value, the moved-member notice and Add a
year, share links, and the One-click switch with right-click futures
orders; the drawing tools, countdown, typed number field, typed width, Big
Trades, pane sides, delayed alert, heatmap key and watchlist rows are
extended. No user surface: the v3 lane sign-in and standby dial
(`50e7d6ee45`, `10d4c3b3e8`; guests run v2), the gateway's `unavailable`
class read as transient (`eecda5be98`), the venue-memory migration
(`5b8d93a007`) and the paper cross-device pacing (`c80f38e9c7`). Previous
discovery: re-discovered 2026-11-19 from kiyotaka-frontend source on `origin/main`
`413f86e5af` (184 commits past `cff04f9a01`). Against `cff04f9a01`: the router
and the 44 gate ids have no diff; `GUEST_DEFAULT_FLAGS` gained `indices-otc:
true`; the flag registry deleted `typed-server-futures` and reworded
`indices-otc` as on for signed-in accounts and guests; `pane-sides` and
`draw-to-trade` stay dark; the Super Search `settings` provider gained the
countdown default and the micro contracts row, and `useSuperSearch.ts` routes
help questions to up to three guide answers. New rows: the candle countdown
default, the slot card's rows, the position one-pill bar, the picker tool
put-down, the grouped Tape's held settings, the Tape size chip, market-bound
thresholds, implied volatility on stocks and CME, a Manual pane's scale, the
heatmap scale's market key, the layouts Featured row, pane heights and resize
previews, Polymarket chance and axis labels, the prediction Orderbook,
futures contract picks and server sizes, and ticket exits and paper buying
power; the index venue, footer session, pane sides, release notes, plans,
typed widths, guest CME, help answers, support, spot refusal and delayed
stock rows are extended. Previous discovery: re-discovered 2026-11-18 from kiyotaka-frontend source on `origin/main`
`cff04f9a01` (79 commits past `60b7e6b190`). Against `60b7e6b190`: the router
and the 44 gate ids have no diff; `GUEST_DEFAULT_FLAGS` lost
`us-equities-full`; the flag registry graduated `us-equities-full`,
`drawings-under-candles`, `drawing-alert-one-click`, `wrun-converging-prefix`,
`trading-hub`, `options-panel`, `polymarket-execution`, `variational-markets`
and `collab-sync-v2` (the drawing pair, the hub, Options and Polymarket now
read the signed-in session, Variational is a signed-in venue like Bitget, the
stocks surfaces are everyone's), reads `futures-trading`,
`futures-ninjatrader` and the two broker lane keys as default-ON kill
switches and `cme-user-scripts` and the CME, OPRA and stocks lanes as licence
gates, and gained three dark flags (`indices-otc`, `typed-server-futures`,
`futures-ninjatrader-depth`); the Super Search providers `featureCommands`,
`ninjatrader`, `polymarket`, `rithmic`, `settings`, `symbols` and `tape`
changed only their gate reads and venue icons. New rows: the theme flip's
indicator inks, hover cards under a chart menu, the cursor face after a
reload, digit chords left to the browser, typed-only number fields, the
connection card's words, the index and yield venue, the signed candle time,
the delayed stock reads and om series titles; the themes, drawing tools,
Options, trading hub, Polymarket, US stocks, NinjaTrader, plans, strategy
tester, drawing alert, under-candles, price card, pane sides, TPO and Big
Trades rows are extended. Previous discovery: re-discovered 2026-11-17 from
kiyotaka-frontend source on `origin/main` `60b7e6b190` (60 commits past `6bfc742bc8`). Against `6bfc742bc8`: the
router, the 44 gate ids, `GUEST_DEFAULT_FLAGS`, the flag registry and the
Super Search providers have no diff. New user-facing files:
`DrawMagnifierChip.vue`, `useDrawMagnifier.ts` and `tool-group-memory.ts`.
New rows: the header price at Value Precision, TPO's POC `Thickness`,
indicators on session custom sizes, the heatmap cross-section at load, the
Liquidations chip, the CME Order Book Profile's whole contracts, Funding
Rate's held tags, the phone magnifier and workspace rebuilds in place; the
Tape, Orderbook, Go to date, history cap, workspace tabs, drawing tools,
replay, Big Trades, US stocks tape, trading hub, strategy tester, Lite
charts, Indicators dialog, CRYPTOCAP, alerts and broker round rows are
extended. Previous discovery: re-discovered 2026-11-16 from kiyotaka-frontend source on `origin/main`
`6bfc742bc8` (187 commits past `c7d4eccfac`). The live column is re-stamped
only where this pass drove something new; rows whose main path was re-driven
unchanged keep their earlier stamp (the pass header lists what was driven).
Against `c7d4eccfac`: the router gained `/open` (the chat app's link, a
redirect to `/` keeping only `symbol` and `interval`) and the auth guard reads
a 401 or 403 as a refusal only when our own backend said it (`14c0c29f8b`,
signed-in only); the 44 gate ids and `GUEST_DEFAULT_FLAGS` have no diff; the
flag registry gained two dark flags (`draw-to-trade`, `pane-sides`) and lost
`interval-menu-short`, so the short interval menu is every desktop user's;
the Super Search providers `symbols` (an OSI contract row and the new
`osiContractLookup.ts`), `agents` (`agent-trading-arm`), `panels` (`DrawTrade`)
and `settings` (`toggle:bar-highlights`, `toggle:layout-look-clean`) changed,
and `queryShape.ts` replaced `isTickerShapedQuery` with `symbolQueryShape`.
`TBIntervalCustomRow.vue` is deleted (the custom size is now
`TBIntervalCustomMoment.vue` in the speed dial's foot). New rows: the
`/chart/open` link, Net Longs & Shorts, indicator search by traders' names,
the Economy tab's publishers, the long-code palette row, Highlights and the
VWAP end label, panes on any side, the multi-chart look and price scale sync,
Footprint split rows, TPO's block shape and time-of-day scheme, Big Trades
0.12.0, the legend's pause mark, the liquidation heatmap profile, iceberg
beads, the script editor's runtime-error trace, the Tape's option flow date
and `1 share`, agent trading doors, draw-to-trade, the gateway request
allowance and the broker round; the interval, indicator cap, alerts, plans,
history cap, Orderbook, Tape and typed width rows are extended. Previous
discovery: re-discovered 2026-11-14 from kiyotaka-frontend source on `origin/main`
`c7d4eccfac` (62 commits past `963af59de1`). The live column is re-stamped
only where this pass drove something new; rows whose main path was re-driven
unchanged keep their 2026-11-13 stamp (the pass header lists what was driven).
Against `963af59de1`: the
router, the 44 gate ids, `GUEST_DEFAULT_FLAGS` and the flag registry have no
diff; the Super Search providers `axis`, `customIntervals`, `settings` and
`symbols` changed, and `quickTrade` and `tooltips` are new. New user-facing
files: `ChartMenuOrderCard.vue`, `TBIntervalCustomRow.vue`,
`TooltipsSettingRow.vue`, `TradovateLaunchHero.vue`, `ConfirmCard.vue`,
`ConfirmRiskBar.vue`, `usePriceLineStyleEdits.ts`,
`usePaneBudgetLegendNotes.ts`, `useRefusalHelpFold.ts`,
`usePasswordChange.ts`, `useQuickTradePillPane.ts`, `useQuickTradeSize.ts`,
`useConfirmSwitches.ts`, `useHLMovePreviewLine.ts`, `live-open-pnl.ts`,
`frvp-stock-profile.util.ts` and `session-wanted.ts`. New rows: the chart
menu's price card, the price line style, the Tooltips switch, the palette's
forex pair, the refused sign-in line, the quick trade pill, the one
confirmation card, the password change refusal, the CME guest snapshot,
whole-lot sizes, the delayed-data alert notices, the right side's floor and
the saved spread formula's futures legs; the multi-chart, cached frame,
futures, market order exits, forex, NinjaTrader, Lite charts, typed interval,
FRVP, settle dim and release notes rows are extended. Previous discovery:
re-discovered 2026-11-13 from kiyotaka-frontend source on `origin/main`
`963af59de1` (87 commits past `74ccd3cdcc`), and the live column re-stamped
from the same day's drive where a row was driven. Against `74ccd3cdcc`: the
router, the 44 gate ids and `GUEST_DEFAULT_FLAGS` have no diff; the flag
registry (`packages/wrun-chart-host/src/constants/feature-flags.constants.ts`)
gained two dark flags (`drawings-under-candles`, `typed-interval-widths`); the
Super Search providers `axis`, `createLocalProvider`, `customIntervals`,
`featureCommands`, `formulas` and `settings` changed. New user-facing files:
`FailureLines.vue`, `HLTicketNoSession.vue`, `DrawingAlertsLaunchHero.vue`,
`PulseChartBinding.vue`, `useSettleDim.ts`, `boot-grid-cover.ts`,
`useDrawingsUnderCandlesFlag.ts`, `profile-imbalance-field.ts`,
`profile-row-text-field.ts`, `frvp-range-stats.util.ts`,
`price-scale-auto-state.util.ts`, `closed-by-user.util.ts`,
`tape-empty-state.util.ts`, `stock-tape-opened.util.ts`, the
`drawing-alert-{blocked,cap}` and `slope-offers` utilities, the typed-width
family and `src/utility/trading/venue-words/`. New rows: the FRVP Dynamic
Profile settings, the settle dim, the price scale's held state, the Tape a
person closed, the `&feed=trades` link, a failed press said in place, the
broker ticket's no-session state, Send behind candles, typed candle widths,
and the drawing-alert cap and greyed doors; the boot, Indicators dialog,
editor, watchlist, Super Search, formula, Release Notes, drawing, Tape, clip,
cached frame, US stocks and drawing alert rows are extended. Previous
discovery: re-discovered 2026-11-12 from kiyotaka-frontend source on `origin/main`
`74ccd3cdcc` (113 commits past `c2c02b7b42`), and the live column re-stamped
from the same day's drive where a row was driven. Against `c2c02b7b42`: the
router, `GUEST_DEFAULT_FLAGS` and the panel registry have no diff; the flag
registry gained six dark flags (`cme-lanes`, `opra-lanes`, `stocks-lanes`,
`drawing-alert-one-click`, `broker-venue-lane-rithmic`,
`broker-venue-lane-ninjatrader`) and the flag store their reader seat; the Super Search providers
changed (`commands`, `createLocalProvider`, `customIntervals`,
`featureCommands`, `indicators`, `people`, `settings`, `symbols`, `tape`,
`wrunRegistry`) with the new `compounds.ts`. New user-facing files include
`FooterGoToDate.vue`, `FooterChartSessionControls.vue`, the typed interval,
pane move and history window utilities, `ToolQuickBarAlertPill.vue` and the
`drawing-alert-*` family, `parallel-line-levels.util.ts`,
`CmeBookDepthLine.vue`, `IndicatorRegistryBlockedHint.vue`, the alert slot
and make-room files, the shared broker framework under
`src/trading/host-venues/`, and `prediction-chance-format.util.ts`. New rows:
Go to date, the typed interval, the chart type kept, the palette cursor, the
Tape's section rows, the directory's alias and option filter, prediction
chances, the drawing alert, Parallel Line levels, multi-drawing actions,
alert slots, the CME depth line, template picks, the registry blocked hint,
the session and back-adjust switches, the limited WebGL mode and the
governed-lanes flags; the multi-chart, kick dialog, onboarding, trading,
NinjaTrader, data purchase, Ask, feed and undo rows are extended. Previous
discovery: re-discovered 2026-11-10 from kiyotaka-frontend source on `origin/main`
`c2c02b7b42` (60 commits past `32dd0c6354`), and the live column re-stamped
from the same day's drive where a row was driven. Against `32dd0c6354`: the
router, the 44 gate ids, `GUEST_DEFAULT_FLAGS` and the flag registry have no
diff; the Super Search core changed (`useSuperSearch.ts`, `types.ts`, the
`commands`, `objects` and `panels` providers) with the new
`keymapSecondDoors.constants.ts`. New user-facing files: `src/session-feed/session-heatmap*.ts`,
`favorite-packages-cap.util.ts`, `own-feed-catalog.util.ts`,
`compare-strip-height.util.ts`, `undo-step-hold.ts`, the
`src/utility/orderbook/book-{tick,touch,print-precision}.util.ts` trio,
`src/utility/i18n/deferred-reads.util.ts` and `raw-key-sweep.util.ts`, and
the paper trading `paper-quote` and `paper-event-time` utilities. New rows:
the indicator Favorites tab and package stars, Super Search's one row per
action, Yours' owned feeds, the session-feed heatmap, the compare strip's
measured height, and exact drawing point times; the Orderbook Spread rule,
the Options head fold, the Lite charts words and the sign-in bot-check
refusal extend existing rows. Previous discovery: re-discovered 2026-11-09 from kiyotaka-frontend source on `origin/main`
`32dd0c6354` (60 commits past `943281a2eb`), and the live column re-stamped
from the same day's drive where a row was driven. Against `943281a2eb`: the
router, the 44 gate ids, `GUEST_DEFAULT_FLAGS`, the panel registry and the
flag registry have no diff; among the Super Search providers only `settings.ts`
changed (a row title). New user-facing files: `src/utility/chart/lite/` with
`LiteChartsSettingRow.vue` and `PerformanceSettingsPage.vue`,
`TBHeatmapPanelOptionsBody.vue`, `family-logo.util.ts`, the shared `Button`,
`CloseButton`, `ConfirmDialog` and `SearchField` (`CustomButton.vue`,
`SearchInput.vue` and `StockFeedSwitchDialog.vue` deleted). New rows: Lite
charts, the search rail's exchanges, Order Book Profile grouping, the Options
heatmap knobs, the session feed's long and sub-minute bars, wrun twins' built-in
words, the shared search field and dialog language, and Full chart's exit; the
stock venue label, the dark pool layer, the screenshot and clip privacy
changes and the marketplace relist extend existing rows. Previous discovery:
re-discovered 2026-11-08 from kiyotaka-frontend source on `origin/main`
`943281a2eb` (59 commits past `dced88e06a`), and the live column re-stamped
from the same day's drive where a row was driven. Against `dced88e06a`: the
router, the 44 gate ids, `GUEST_DEFAULT_FLAGS` and the Super Search
providers have no diff. Deleted: `TBSourceDropdown.vue` (the heatmap's
Source menu). New user-facing files: `useHeatmapKinds.ts`,
`heatmap-last-type.util.ts`, `open-interest/plot-type.ts`,
`display-timezone-offset.util.ts`, `stock-legend-delay.util.ts`,
`dark-pool-chart-settings.util.ts`, `useOpenWhenLoaded.ts` and the in-place
screenshot utilities. New rows: Open Interest's plot type, the heatmap by
kind, the footer timezone offsets, ComboBox menus with one-width panels, and
CVD's grey no-side bars; the merged stock chip, the dark pool settings box,
the wrun `nothing to draw` note, the socket keepalive, the in-place
screenshot and the forex starter list extend existing rows. The 2026-11-07
discovery follows.

Previous discovery: re-discovered 2026-11-07 from kiyotaka-frontend source on `origin/main`
`dced88e06a` (81 commits past `8bcd72f8f5`), and the live column re-stamped
from the same day's drive where a row was driven. Against `8bcd72f8f5`: the
router, the 44 gate ids and `GUEST_DEFAULT_FLAGS` have no diff; the Super
Search providers gained `ninjatrader.ts` (36 files) and `settings.ts` routes
`ninjatrader` and `tradovate` to the Connections page. New component file:
`NinjaTraderConnectDialog.vue`. New rows: NinjaTrader as the futures lane's
second broker, a relay feed as the chart's main plot, the share dialog's
account lines, and governed search rows that draw no figures; the Yours tab
(`cadb450cdb`, now on `main`), the Tape-driven dark pool layer
(`c106437eb7`, `841ea60455`) and the delay labels on every surface
(`63c1fa257a`, `688e2ff054`) extend existing rows. The 2026-11-06 discovery
follows.

Previous discovery: re-discovered 2026-11-06 from kiyotaka-frontend source on `origin/main`
`8bcd72f8f5` (119 commits past `87a325f4ab`), and the live column re-stamped
from the same day's drive where a row was driven. Against `87a325f4ab`: the
router and the 44 gate ids have no diff; the Super Search providers are still
35 files (`indicators`, `tools`, `feeds`, `wrunRegistry` and
`createLocalProvider` modified for covers and the drawing-tool kind);
`GUEST_DEFAULT_FLAGS` moved to `src/constants/guest-default-flags.constants.ts`
and gained `us-equities-full: true`. New component files: the service-notice
banner, pill, host, inline and list (`src/components/banners/`), the
`UsTapeLaunchHero.vue` spotlight, `TapeRowCard.vue` and
`TapeDockResizeHandle.vue`; deleted: `FooterMaintenance.vue`. The rows below
carry each, plus three new rows (service notices, the restore removal notice,
the settings search). Every new source path was checked against `8bcd72f8f5`.
The 2026-11-05 discovery follows.
Re-discovered 2026-11-05 from kiyotaka-frontend source on `origin/main`
`87a325f4ab` (123 commits past `8436920004`), and the live column re-stamped
from the same day's drive where a row was driven. Against `8436920004`: the
router, the 44 gate ids and the panel registry have no diff; the Super Search
providers are still 35 files (`symbols` modified, and `useSuperSearch.ts`
now offers its `Open symbol search` row as a backup while a device holds no
market name list); `GUEST_DEFAULT_FLAGS` gained its one entry, `gateway-v3:
false`. New component files: `ConnectionStrip.vue`, `StockGoLiveCard.vue`,
`ClipVideoPlayer.vue` and `AlertDeliveryFailedNotice.vue`; deleted: the clip
poster player and its scene, hand and overlay layers. The rows below carry
each, plus six new rows (dollar pairs, the strip, alert delivery failures,
store picture zoom, the search words, futures contract picks). Every new
source path was checked against `87a325f4ab`. The 2026-11-04 discovery
follows. Re-discovered 2026-11-04 from kiyotaka-frontend source on `origin/main`
`8436920004` (80 commits past `215896e614`), and the live column re-stamped
from the same day's drive where a row was driven. Against `215896e614`: no
diff in the router, the 35 Super Search provider files, the 44 gate ids, the
panel registry, the flag registry or `GUEST_DEFAULT_FLAGS` (`{}`). The range
rebuilt the sign-in card (`LoginSignupDialog.vue` with `LoginCodePanel.vue`
and `TwoFAVerifyPanel.vue`), added the drawing bar's templates button,
replaced the CME ghost bars with one delayed tag (`CmeDelayBadge.vue`;
`CmeDelayGhostBars.vue` is deleted), opened pane merge to every plan, gated
spot panes on derivative data, gave the connection chip one glyph per state,
and ran the first-run steps on phones; the rows below carry each. Every new
source path was checked against `8436920004`. The 2026-11-03 discovery
follows. Re-discovered 2026-11-03 from kiyotaka-frontend source on `origin/main`
`215896e614` (131 commits past `a4488341f6`), and the live column re-stamped
from the same day's drive where a row was driven. Against `a4488341f6`: the
router changed only the Chart route's sign-in return handling
(`signInReturnGuard`); the Super Search providers are still 35 files, with
`featureCommands`, `settings` and `symbols` modified; the 44 gate ids, the
panel registry and `GUEST_DEFAULT_FLAGS` (`{}`) have no diff; the flag
registry gained `wrun-converging-prefix` (57 to 58, dark). The new
component files of the range are the Show on chart panel and footer door,
four Indicators dialog parts (add pill, pane menu, pane picture, pop menu),
`ScrollCueBar.vue`, `RithmicLaunchHero.vue`, `MobileScrollToLatestButton.vue`
and a futures ticket figure. Every source path below was checked against
`215896e614`. The 2026-11-02 discovery follows. Re-discovered 2026-11-02 from
kiyotaka-frontend source on `origin/main` `a4488341f6` (90 commits past
`120d5d5d32`), and the live column re-stamped from the same day's drive on
that tree. The rows come from the router
(`src/router/routes.ts`: the Board gained `clips`, `clips/:id`, `setup/:key`
and `c/:slug`, and a guest-reachable top-level `/clip/:id` joined), the Super
Search providers (35 files, none added or removed; eight modified: academy,
indicators, memecoins, panels, settings, symbols, tape, tools), the 44 gate
ids in `src/constants/authFeatures.constants.ts` (`TRADE_LIQUIDATIONS` left),
the panel registry (`src/constants/panels.constants.ts` lost
`TradeAndLiquidations`), the flag registry
(`packages/wrun-chart-host/src/constants/feature-flags.constants.ts` lost
`script-offers` and `opra-alerts`, 59 to 57; `GUEST_DEFAULT_FLAGS` in
`src/store/feature-flags.ts` is still `{}`), the Ask command catalog (three
one-line diffs; the do lane is now picked from the feature registry by
`src/ask/pick/`, and `src/ask/decide/route.ts` and `parts.ts` are deleted)
and the commits in `120d5d5d32..a4488341f6`, not from the guides. Every
source path was checked against `a4488341f6`; the Trades and Liquidations
component, the kScript read-only viewer (`KScriptLegacyNotice.vue`) and
`src/ask/decide/parts.ts` that the 2026-11-01 rows cited are deleted and
their rows rewritten below. Gates were read from those registries and a usage grep, not from
each component; "gate not checked" says so where nothing was found. "Live"
names the run that last drove the outcome. An `unmapped` row has no recipe yet
and has never been driven by this map. Most of them stop at a sign-in wall, and
no agent can sign in on this stack (see Baseline preconditions).

| User outcome | Product source path | Guide / sub-feature | Live verification | Prerequisite or gap |
|---|---|---|---|---|
| Chart opens and draws candles from the worker-owned feed | `src/pages/chart.vue`, `src/workers/worker-manager.ts`, `src/workers/services/websocket.worker.service.ts` | [boot](./chart-boot-and-data-plane.md) `boot-mount`, `boot-candles`, `boot-worker` | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): a cold boot drew 250 bars on COINBASE BTC-USD 1h in 46 s, warm boots in 3 to 5 s. Before that: 2026-12-18, `e807755591`, a no-session lane through Aside (backend unreachable): a cold boot drew 250 bars on COINBASE BTC-USD 1h in 26 s with `Indicators 0/3` and `__BOOT_ERRORS__` `[]`; later boots drew 251 bars in 3 to 5 s with VWAP (`Indicators 1/3`). Before that: 2026-11-29, `ae816e402e`, a no-session lane: 250 bars on COINBASE BTC-USD 1h with VWAP 25 s after `open`, no signup modal; one vite re-optimise reload on the first Orderbook open came back on COINBASE BTC-USD 1h. Before that: 2026-11-27, `a79bf68710`, a no-session lane (the backend off the tailnet): 250 bars on COINBASE BTC-USD 1h with VWAP 20 s after `open`, `Indicators 1/3`, no `Guest Mode`. Before that: 2026-11-24, `8cd7ad448e`, a guest JWT: a cold first boot drew 250 bars on COINBASE BTC-USD 1h only about 2 min after `open`, with `Indicators 0/3` and `[refresh-token] all retries exhausted` (15 s timeouts) in the console; a warm reload drew 251 bars at 11 s and VWAP at 15 s (`Indicators 1/3`, `__BOOT_ERRORS__` empty). Before that: 2026-11-21, `92f4a841ef`, a guest JWT: 250 bars on COINBASE BTC-USD 1h with VWAP about 25 s after `open`, `Guest Mode`, `Indicators 1/3`, `__BOOT_ERRORS__` empty; one vite re-optimise reload on the first Orderbook open. Before that: 2026-11-13, `963af59de1`, 250 bars on COINBASE BTC-USD 1h with VWAP 12 s after `open`, the gateway name mapped to `10.1.1.10` (NXDOMAIN on both resolvers); before that 2026-11-12, `74ccd3cdcc`, 250 bars on COINBASE BTC-USD 1h, `__BOOT_ERRORS__` `[]` on a warm reopen; before that 2026-11-10, `c2c02b7b42`, 250 bars on COINBASE BTC-USD 1h within 10 s of `open`; before that 2026-11-09, `32dd0c6354`, 250 bars on COINBASE BTC-USD 1h with VWAP at 14 s cold, `Indicators 1/3`, `__BOOT_ERRORS__` `[]`; before that 2026-11-08, `943281a2eb`, 250 bars on COINBASE BTC-USD 1h with VWAP, `Indicators 1/3`, `__BOOT_ERRORS__` `[]`, the gateway name on the system resolver; before that 2026-11-07, `dced88e06a`, 250 bars on COINBASE BTC-USD 1h with VWAP, `Indicators 1/3`; before that 2026-11-05, `87a325f4ab`, guest-JWT lane, 250 bars on COINBASE BTC-USD 1h, `__BOOT_ERRORS__` `[]`; before that 2026-11-04, `8436920004`, guest-JWT lane, the gateway resolving, 250 bars, `__BOOT_ERRORS__` `[]`, no chip; the ring not dumped (2026-11-02 for `v2-socket-route`) | the operator's `.env.local` in the lane's tree; the one-loader handoff (`d4c822292e`) seen only as its end state; since `a03b0af8ce` a socket whose Cloudflare path fails, stalls or crawls redials a direct host for 10 minutes (`VITE_{CME,OPRA,STOCKS}_GATE_DIRECT_URL`, ring `edge-route-change`), not driven; since `77b44cfcc1` the worker pings an idle feed socket itself (`feedIdlePing`, 15 s), so a hidden tab whose price title holds still keeps it, and a page-made close is echoed at once (`9ca7ecdd6c`): source, not driven; a wake or tab return asks only the candles the saved copy cannot prove (`d4113f01da`) and a pane is not rebuilt under a live gesture (`058530d565`): source, not driven; the first boot on a fresh lane can be slow while the refresh token times out: poll candles for longer than two minutes on a cold open, or reload once (2026-11-24) |
| Ticker shows live price, 24h volume, OI and funding | `src/services/live-feed.service.ts`, `src/components/TickerBar/TBMarketStats.vue` | [boot](./chart-boot-and-data-plane.md) `boot-live` | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): spot COINBASE BTC-USD drew price and volume; the price then stood still for about nine minutes (unsettled, see the boot guide). Before that: 2026-12-18, `e807755591`, a no-session lane through Aside (backend unreachable): spot COINBASE BTC-USD `46,062.42 +5.24%`, `24H VOLUME $714.61M`, no OI or funding (spot). Before that: 2026-11-21, `92f4a841ef`, a guest JWT: perp BINANCE.F BTCUSDT `58,568.0 -5.69%`, `24H VOLUME $25.40B`, `OPEN INTEREST $5.62B`, `FUNDING / COUNTDOWN -0.0043% · 03:15:39`. Before that: 2026-11-12, `74ccd3cdcc`, perp BINANCE.F ETHUSDT `2057.18 +0.38%`, `24H VOLUME $6.21B`, `OPEN INTEREST $4.74B`, `FUNDING / COUNTDOWN +0.0072% · 05:44:31`; before that 2026-11-07, `dced88e06a` (perp BINANCE.F ETHUSDT `2228.41 -0.93%`, `24H VOLUME $7.97B`, `OPEN INTEREST $5.29B`, `FUNDING / COUNTDOWN +0.0058% · 03:39:28`); before that 2026-11-05, `87a325f4ab` (perp BINANCE.F ETHUSDT `2,417.84 +5.66%`, OI `$5.75B`, funding `+0.0055% · 03:16:35`; a hidden tab reads `—` in the price slot); before that 2026-11-04, `8436920004` (perp BINANCE.F ETHUSDT `2289.72 +1.71%`, OI `$5.44B`, funding `+0.0100%`); the spot edge 2026-11-02 | OI and funding exist only on derivatives, and since `3db024ab19` and `cdfa9c212d` a spot venue is not even asked (`src/utility/exchange/derivative-venue.leaf.ts`); a tab that drifts `hidden` freezes the slots; both read `—` during the gateway outage; since `53d871d60a` the 24h change reads the gateway reference first (it matched the search row within 0.02 points); a hidden tab shows `—` in the price slot |
| A woken tab backfills the candles it missed | `src/composables/chart/useVisiblityChanges.ts`, `src/utility/chart/wake-resync-overlay-plan.util.ts` | [boot](./chart-boot-and-data-plane.md) `wake-heal` | 2026-11-02, `a4488341f6`, the lone-bar heal on BINANCE.F SOLUSDT 1m from a 392 s visibility override (5 blank slots to 0, `main-heal-commit` `row-width`, the token refreshed in 178 ms); the recipe's `updateData` write had replaced the series, so the heal was judged on a six-bar chart (see the boot guide) | the wake's token refresh needs the backend proxy reachable and the heal needs the gateway; `fc079a95eb` closes the v3 lanes at the start of a wake (`closeV3LanesAfterSleep`, no ring event of its own); a real sleep and the process-suspend lane not driven |
| Indicators dialog opens, searches and adds an overlay | `src/components/dialogs/IndicatorDialogV2.vue`, `src/store/chart.add-indicator.ts` | [indicators](./indicators.md) `ind-dialog`, `ind-add` | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): the landing read `See all 173` with `Retry`; `vwap` found Official 3 and Community 49. Before that: 2026-12-18, `e807755591`, a no-session lane through Aside (backend unreachable), the catalog answering `502`: `tb-indicators-btn` opened the store landing (`1 / 3`, `See all 172`, `Couldn't load all official indicators` with `Retry`, Key Levels first). Before that: 2026-11-29, `ae816e402e`, a no-session lane: `Indicators` opened the dialog (`2 / 3`, `1 slot left`) with the ribbon and VWAP mounted. Before that: 2026-11-25, `ec531568de`, a guest JWT: a bare `/` on the chart opened the store landing with no wall (`b768f620ad`), `See all 245`; its list drew 25 rows in a 19761 px scroll box (virtualized), and the Paid tab's first ten rows did not move after a scroll to the end (`b384724346`). Before that: 2026-11-24, `8cd7ad448e`, a guest JWT: `tb-indicators-btn` opened the store landing; `indicator-store-see-all-official-btn` read `See all 181`. Before that: 2026-11-21, `92f4a841ef`, a guest JWT: `open interest` listed `Official 9` and `Community 7`; the landing read `See all 245` on the Official shelf; a guest add was not pressed (the mounts were programmatic). Before that: 2026-11-13, `963af59de1`, an `RSI` search listing `official-indicator-add-official-indicator-relative-strength-index-rsi-official-rsi-btn` first, whose click raised `indicators`; before that 2026-11-12, `74ccd3cdcc`, a `TPO` search (`Official 2`) whose `Add to chart` raised the `indicators` wall, a programmatic `TIME_PRICE_OPPORTUNITY` (21 rows, `Indicators 2/3`) removed back to `1/3`; before that 2026-11-10, `c2c02b7b42`, an `rsi` search (`Community 13`) and a community package in the pane; before that 2026-11-08, `943281a2eb`, an `Open Interest` search (`Official 8`, `Community 2`) whose row Add raised `indicators`; before that 2026-11-07, `dced88e06a`, an `rsi` search (`Official 4`, `Community 12`); before that 2026-11-05, `87a325f4ab`, an `rsi` search (`Official 4`, `Community 12`, `See all 243`) and the `RSI` row's `indicators` wall; before that 2026-11-04, `8436920004`, an `open interest` search (`Official 8`, `Community 2`); the split view, `poc` and the `RSI` wall 2026-11-03 | a dialog-path mount needs a signed-in session; a retired kScript row refuses with a toast (source); the favourite star works on every row that can take one and reads disabled, with its reason in the title, on the rest (`f6ba61116e`); a guest's favourite write is walled; the sentence lane (`indicator-list-sentence`, `indicator-sentence-no-fit`) never engaged for a guest (two sentences tried); the pane's door menu (`indicator-pane-door-*`) not opened; since `ee1fae1b4d` the search field is the shared `SearchField` (source); 2026-11-17 with the catalog unreachable: skeletons for about 20 s, then `Couldn't load all official indicators` with `Retry` over a fallback list (testids end `-openmarket`), and an Add with no session raised the email card, not the wall; Back from a chart edge's `See all` list clears the side filter (`4589de1c37`), source; the Official count follows the backend's catalog (245 on 2026-11-21, 181 on 2026-11-24, 245 on 2026-11-25), so never pin it; a list asks one page on open and more only after a scroll (`e607b41f8f`), source |
| The legend's settings, visibility and close controls work | `src/components/chart/ChartLegends.vue`, `src/store/chart.indicator-mgmt.ts` | [indicators](./indicators.md) `ind-legend` | 2026-11-03, `215896e614`; the docked card (10 `setting-term` rows) from the legend menu's `indicator-menu-settings`; the menu's eight rows incl. `indicator-menu-scale` and `-fold` | pin and window doors depend on the type (source); close the card with `overlay-settings-close-btn` |
| Indicator settings rows explain themselves | `src/components/common/SettingTerm.vue`, `src/components/common/IndicatorSettingsForm.vue` | [indicators](./indicators.md) `ind-legend` | 2026-11-03, `215896e614`, 10 terms on `BITCOIN_DOMINANCE`; the hover card 2026-10-29 | `setting-term-learn-more` needs a docs origin; the ticker-bar heatmap popover's terms need a signed-in session; a row now hides only while its value has no effect (`d9727ce894`, `0c0f2ec4e5`, `587939bdaa`), not driven; a 10-row card has no settings search (see the settings search row) |
| Search a long built-in's settings in place (`1235632725`, `fb01153fbe`) | `src/composables/settings/useSettingsSearch.ts`, `src/utility/settings/settings-search-match.util.ts`, `src/components/dialogs/OverlaySettingsDialog.vue` | [indicators](./indicators.md) `ind-settings-search` | 2026-11-09, `32dd0c6354`, a programmatic `SESSION_VOLUME_PROFILE`: `Escape` cleared the words, left the search, then closed the card; before that 2026-11-06, `8bcd72f8f5`, a programmatic `SESSION_VOLUME_PROFILE` (62 rows): `wid` left 6, `zzzz` showed `settings-search-empty` | `Cmd+F` and the two-step `Escape` not driven; TPO and footprint always get the field (source) |
| Official indicators are listed | `src/services/indicator-catalog.service.ts`, `src/composables/chart/useIndicatorCatalogV2.ts` | [indicators](./indicators.md) `ind-catalog` | 2026-11-03, `215896e614`, seeded remote dev backend (`See all 193`, three shelf cards) | a seeded backend; a fresh local stack needs `node scripts/seed-official-catalog.mjs`; the builtin seen marks (`e491d0feb9`) are a network side effect with no surface |
| The indicators-per-chart cap holds | `src/store/chart.add-indicator.ts`, `src/composables/chart/useSuiteApplication.ts`, `packages/wrun-chart-host/src/constants/feature-limits.constants.ts`, `src/components/TickerBar/TBIndicatorSlotsTip.vue` | [indicators](./indicators.md) `ind-limit` | 2026-11-16, `6bfc742bc8`, hovering `tb-indicators-btn` showed `tb-indicators-tip` (`1 of 3 slots`, `tb-indicators-tip-room` `2 left`) and the dialog's `1 slot left` line at `2/3` (`a0bf0ea5b6`); before that 2026-11-05, `87a325f4ab`, display only (`Indicators 1/3` then `2/3` on two programmatic mounts); before that 2026-11-03, `215896e614`, display only (`Indicators 3/3` after two programmatic adds over VWAP) | the cap is per tier (free 3, plus 10, ultimate 40 per chart and 80 per workspace since `a0bf0ea5b6`, signed-in only), and enforcement runs only on the dialog path, which a guest cannot take |
| Symbol search finds and switches a market; scope chips filter | `src/components/symbolSelection/SymbolSelectionDialog.vue`, `src/components/symbolSearchV2/CategoryStrip.vue` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-search`, `sym-scope`, `sym-stock` | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): `ETHUSDT` listed its assets and 14 venues in the V2 dialog. Before that: 2026-12-18, `e807755591`, a no-session lane through Aside (backend unreachable): `tb-symbol-info-btn` opened V2 (`v2` 20, `legacy` 0); `ETHUSDT` drew skeleton rows for about 3 s, then `ETH Ethereum · Crypto · 5 venues` over four perps and BINANCE spot. Before that: 2026-11-24, `8cd7ad448e`, a guest JWT: `tb-symbol-info-btn` opened the V2 dialog (`v2` 20, `legacy` 0, no `search-v2-view-us-options-btn`) and `ETHUSDT` listed rows. Before that: 2026-11-21, `92f4a841ef`, a guest JWT: fills of `BTCUSDT`, `BTC-USD`, `ETHUSDT`, `BTC` and `AAPL` charted BINANCE.F BTCUSDT, COINBASE BTC-USD (after the Spot pill), BINANCE.F ETHUSDT, HYPERLIQUID.F BTC and AAPL on Trades. Before that: 2026-11-12, `74ccd3cdcc`, a `BTCUSDT` fill with no bare `asset-row-BTCUSDT\|1-btn` (the option-row gap closed by `7d837c752a`), `asset-row-Bitcoin\|1-btn` to BINANCE.F BTCUSDT, `asset-row-Ethereum\|1-btn` to BINANCE.F ETHUSDT; before that 2026-11-10, `c2c02b7b42`; v2 20 / legacy 0, venue rows to BINANCE.F BTCUSDT, ETHUSDT and SOLUSDT, the bare `asset-row-BTCUSDT\|1-btn` still to a BINANCE.O call; before that 2026-11-09, `32dd0c6354`; v2 20 / legacy 0, the bare `asset-row-BTCUSDT\|1-btn` charted `BINANCE.O BTC/USDT 25 Dec 2026 80,000 Put`, `venue-row-BINANCE_FUTURES\|BTCUSDT-btn` charted BINANCE.F BTCUSDT (381 bars), `asset-row-AAPL\|4-btn` charted AAPL (252 bars), `venue-row-BINANCE_FUTURES\|ETHUSDT-btn` charted BINANCE.F ETHUSDT (250 bars); before that 2026-11-08, `943281a2eb`; v2 20 / legacy 0, the `Ethereum` row charted DERIBIT.F ETH_USDC-PERPETUAL (356 bars), `venue-row-BINANCE_FUTURES\|BTCUSDT-btn` charted BINANCE.F BTCUSDT (357 bars), `asset-row-AAPL\|4-btn` charted AAPL (252 bars); before that 2026-11-07, `dced88e06a`; v2 20 / legacy 0, no `search-v2-category-yours-btn`, `venue-row-BINANCE_FUTURES\|ETHUSDT-btn` charted BINANCE.F ETHUSDT (333 bars), `asset-row-AAPL\|4-btn` charted POLYGON `AAPL/USD` (252 bars); before that 2026-11-06, `8bcd72f8f5`; v2 20 / legacy 0; `AAPL` listed one stock row (`asset-row-AAPL\|4-btn`) that charted POLYGON `AAPL/USD` with the bare ticker; before that 2026-11-05, `87a325f4ab`; the `Ethereum` row to BINANCE.F ETHUSDT; the Equities tab 2026-11-01; the `CME` tab failed for the guest 2026-11-04 (`CME contracts aren’t loading right now`, twice) | the bare ticker row's option gap is closed: on 2026-11-12 a `BTCUSDT` query listed no bare `asset-row-BTCUSDT\|1-btn` (`7d837c752a`); before that it was a product gap: on 2026-11-08 an `ETHUSDT` query listed no bare row, but the bare `asset-row-BTCUSDT\|1-btn` charted `BINANCE.O BTC/USDT 27 Nov 2026 77,000 Put`; before that, the bare `ETHUSDT · Crypto` asset row STILL opens a Binance ETH put, re-confirmed 2026-11-04, 2026-11-05 and 2026-11-06 (`BINANCE_OPTIONS` `ETH-261113-2250-P`): product gap (`resolveEnterTargetVenue` filters no instrument category); the memecoin lane answers only a pasted Solana mint (`9ffb5345bf`); continuous `6A1!`, `6S1!` and `6N1!` now resolve their lead contract (`84153ce7aa`), not driven (a guest's `NQ1!` fill listed no row on an earlier pass) |
| A CRYPTOCAP index (BTC.D, TOTAL2 ...) is the main series | `src/utility/symbol-search-v2/crypto-index-search.util.ts`, `src/utility/chart/crypto-index-format.util.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-cryptocap` | 2026-11-03, `215896e614`, BTC.D 250 bars (`60.30% ▲ BTC.D`) through `asset-row-CRYPTOCAP\|BTC.D-btn` | the alert gate and refusals in `docs/features/data/cryptocap-indices.md` are not driven; the header price follows Value Precision on BTC.D too (`8733808579`, source; the rule is driven on BTC-USD, see `tb-price-precision`) |
| Browse and chart prediction markets: the Predict tab with Polymarket and HIP-4 venue chips | `src/components/symbolSearchV2/CategoryStrip.vue`, `src/components/symbolSelection/component/IntentFilter.vue`, `src/utility/symbol-selection/prediction-preview.util.ts`, `src/utility/symbol-selection/discovery-category.util.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-predict` | 2026-11-12, `74ccd3cdcc`, a Polymarket row from the Predict tab to 78 bars reading a chance (`90.0%`, `+73.0`, chips in percent, `282e26fcb5`); the VWAP axis pill printed `0.875` (product gap); before that 2026-11-02, `a4488341f6`, the three chips (`all` pressed) through the Browse rail's `search-v2-view-predictions-btn` (the tab's own click was covered); a Polymarket Senate event charted (143 bars, `25.5¢`) | none for a guest; the `HIP-4` tab was folded into Predict by `93b3a757c0` |
| Hover quick-search switches the symbol without the full dialog | `src/components/TickerBar/QuickSymbolSearchDropdown.vue` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-quick` | 2026-11-05, `87a325f4ab`, the list opened on hover and a typed `XAUUSD` listed its forex row first; before that 2026-11-03, `215896e614`, `SOLUSDT` to BINANCE.F SOLUSDT through `quick-search-v2-group-Solana\|1-btn` (a provisional `unresolved:crypto:SOL` group came first, at 5 s) | the memecoin and Pulse rows need a signed-in session |
| Memecoin lane, liquidity floor and memecoin rows | `src/components/symbolSelection/component/MemecoinRow.vue`, `src/components/symbolSearchV2/RefineControls.vue`, `src/components/pulse/PulseRow.vue` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-memecoins` | live verification pending; the lane's absence for a guest driven 2026-11-02 (`pepe` lists no memecoin row) | a signed-in session (the `memecoins` tab and the compact board need it); since `9ffb5345bf` and `eb1f3b83be` the lane answers only the Memecoins tab or a pasted Solana mint (`quick-search-v2-memecoins-tail-btn` deleted) |
| Interval, chart type and layout pickers re-drive the chart | `src/components/TickerBar/TBIntervalSelector.vue`, `src/utility/chart/interval-picker.util.ts`, `src/components/TickerBar/TBChartTypeSelector.vue`, `src/components/TickerBar/TBLayoutPicker.vue`, `src/utility/stocks/stock-seconds.util.ts` | [ticker bar](./symbol-search-and-ticker-bar.md) `tb-interval`, `tb-plot`, `tb-layout`, `sym-stock` | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): an interval switch and Heikin Ashi redrew the chart; a layout pick raised `Up to 16 charts, free`. Before that: 2026-11-21, `92f4a841ef`, a guest JWT: `tb-interval-chevron-btn` opened `tb-interval-dial-big` and `Escape` closed it (`09c2e1ef47`); `tb-layout-entry-2V-btn` raised the `multi-chart` wall. The chart type picker was not driven. Before that: 2026-11-16, `6bfc742bc8`, the speed dial for every desktop user (`b39d19d457`, `361f95fc68`, `8eb725bd17`): `tb-interval-chevron-btn` opened `tb-interval-dial-big` (`1m 5m 15m 30m 1h 4h 1d 1w`), `tb-interval-dial-row-s` and `-d` and `tb-interval-option-tape-btn`, no sections and no `Custom…`; `tb-interval-option-4h-btn` gave `4h` (389 bars) and `4h` joined the quick buttons; before that 2026-11-12, `74ccd3cdcc`, the typed interval `15` to `15m` and `7` to `Not available on this chart`; Line kept from BTCUSDT to ETHUSDT (`plot` `spline`, `1f90d20d03`); `tb-layout-entry-2H-btn` raised the multi-chart wall; before that 2026-11-10, `c2c02b7b42` (`tb-interval-pinned-1m-btn` to `1m`, 499 bars, and `1h` back); before that 2026-11-07, `dced88e06a` (`tb-interval-pinned-1m-btn` to `1m`, 431 bars, `Undo Change interval` back to `1h`); before that 2026-11-06, `8bcd72f8f5` (`tb-interval-option-15m-btn`; the chevron menu on AAPL with no seconds section, 12 options, against BTC's `tape` and `1s` to `30s`); 2026-11-04, `8436920004` (`tb-interval-pinned-1m-btn` and its undo); 2026-11-03, `215896e614` (Heikin Ashi and the regrouped menu, `tb-layout-entry-2H-btn` walling `multi-chart`) | a multi-chart grid needs a signed-in session; the `ChartArea` interval menu not opened; a saved seconds interval landing on `1m` on a stock not driven |
| Pickers peek on hover; the bar folds into the Panels menu | `src/components/TickerBar/TBChartTypeSelector.vue`, `src/composables/chart/useTickerBarFoldedControl.ts`, `src/composables/chart/useTickerBarFit.ts` | [ticker bar](./symbol-search-and-ticker-bar.md) `tb-hover`, `tb-more`, `tb-one-menu` | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): the Panels menu listed 14 rows; `tb-panels-customize-btn` is gone. Before that: 2026-11-02, `a4488341f6` (the Panels menu's 17 rows; opening the layout picker closed a click-pinned chart-type menu); the peeks 2026-10-29 | there is no `⋯` button; a narrow viewport was not driven; the quick search's `held` block on hover-opens not proven |
| The right-hand cluster toggles its panels | `src/components/TickerBar/TBPanelToggle.vue`, `src/components/TickerBar/TBPanelsMenu.vue` | [ticker bar](./symbol-search-and-ticker-bar.md) `tb-bar-toggles` | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): Orderbook, Tape, Alerts, Objects, Journal and Stats opened; News and Replay raised walls. Before that: 2026-11-03, `215896e614` (`tb-panels-row-watchlist`, `-news` and `-editor` walled); the seats themselves 2026-11-02 | Watchlist, News and Editor wall a guest; an open panel folds every seat away |
| The script editor drawer opens | `src/components/scriptEditor/shell/EditorDrawer.vue`, `src/components/TickerBar/TBEditorToggle.vue` | [editor](./script-editor-and-kscript.md) `ks-open` | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): the `Indicator editor` wall only. Before that: 2026-12-18, `e807755591`, a no-session lane through Aside (backend unreachable): `tb-editor-toggle-btn` raised `Verify your email to unlock Indicator editor`; the Super Search drawer not opened. Before that: 2026-11-24, `8cd7ad448e`, a guest JWT: `tb-panels-row-editor` raised the `Indicator Editor` wall (the drawer itself not re-opened); before that 2026-11-13, `963af59de1`, Super Search `editor` opened the drawer (`kscript-run-btn`, no `kscript-save-btn`) and `tb-editor-toggle-btn` raised `script-editor`; before that 2026-11-12, `74ccd3cdcc`, `tb-editor-toggle-btn` raised `script-editor`; before that 2026-11-10, `c2c02b7b42`, `super-search-result-panels:Editor-btn` opened it with no wall; before that 2026-11-09, `32dd0c6354`, `super-search-result-panels:Editor-btn` opened the drawer (`kscript-run-btn`, no `kscript-save-btn`) and the Panels row raised `script-editor`; before that 2026-11-08, `943281a2eb`, `super-search-result-panels:Editor-btn` opened the drawer (`kscript-run-btn`, no `kscript-save-btn`) and the Panels row raised `script-editor`; before that 2026-11-07, `dced88e06a`, `super-search-result-panels:Editor-btn` opened the drawer (`kscript-run-btn`, no venue banner on crypto); before that 2026-11-05, `87a325f4ab`, through Super Search (`New indicator`, `No indicators yet`, `No script open`) with no wall; before that 2026-11-04, `8436920004`, through Super Search (`New indicator`, `No script open`, no wall); the Panels `editor` row walled `script-editor` 2026-11-03 | the ticker-bar toggle and the Panels row raise the sign-in wall for a guest |
| An own TypeScript Indicator runs, or reports its problem; a kScript document opens nowhere (a 3 s toast at every door) | `src/store/script.ts`, `src/components/scriptEditor/shell/KScriptWorkspace.vue`, `src/store/editor-shell.ts` | [editor](./script-editor-and-kscript.md) `ks-run`, `ks-lint` | live verification pending (the retired handles' absence driven 2026-11-02) | a signed-in session; the browser kScript engine, the analysis worker, the grammar and the read-only kScript viewer are deleted (`722911b50f`, `4f7be7723c`) |
| A protected or WRUN script returns from the hosted lane | `src/workers/services/kscript-ws.worker.service.ts` (the cloud answers `KSCRIPT_RETIRED` for a kScript document) | [editor](./script-editor-and-kscript.md) `ks-protected` | live verification pending | a signed-in session; `protected-kscript-cache.service.ts` is deleted (`722911b50f`); since `a169947dca` an indicator that draws nothing says so in its legend (`nothingDrawn`, `nothingDrawnReach`) and a slow sandbox worker is waited on for up to 180 s (source) |
| WRUN launch box and Pine conversion create a draft | `src/components/wrun/launch/KataPineBox.vue`, `src/components/scriptEditor/shell/PineConvertDialog.vue` | [editor](./script-editor-and-kscript.md) `ks-wrun-launch` | live verification pending | a signed-in session and the entitlement |
| OPRA data in user scripts | `packages/wrun-chart-host/src/utility/chart/opra-user-scripts-gate.util.ts`, `src/utility/chart/opra-user-scripts-gate.util.ts`, `src/utility/options/opra-user-scripts-rejudge.util.ts` | unmapped (a source note in [editor](./script-editor-and-kscript.md) Gotchas) | live verification pending | the `opra-user-scripts` gate answers on since `61f23cdf65` (the flag record still exists, marked launched); a signed-in session plus the OPRA entitlement and tier |
| Watchlist panel opens; a guest gets the sign-in wall | `src/components/watchlist/Watchlist.vue`, `src/components/TickerBar/TBPanelToggle.vue` | [watchlist](./watchlist.md) `wl-open` | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): the wall only. Before that: 2026-12-18, `e807755591`, a no-session lane through Aside (backend unreachable): `tb-watchlist-toggle-btn` raised `Verify your email to unlock Watchlist`, cleared by two `Escape`s. Before that: 2026-12-05, `5e29a3a700`, a no-session lane through Aside: `tb-watchlist-toggle-btn` raised `Verify your email to unlock Watchlist`, no `watchlist-table`. Before that: 2026-11-29, `ae816e402e`, a no-session lane: `tb-watchlist-toggle-btn` raised `Verify your email to unlock Watchlist`. Before that: 2026-11-24, `8cd7ad448e`, a guest JWT: `tb-panels-row-watchlist` raised the `Watchlist` wall. Before that: 2026-11-21, `92f4a841ef`, a guest JWT: `tb-watchlist-toggle-btn` raised the `Watchlist` wall (`guestLoginFeatureId` `watchlist`). Before that: 2026-11-13, `963af59de1`, `tb-watchlist-toggle-btn` raised `watchlist` (the button leaves the bar while a right-side panel is open); before that 2026-11-12, `74ccd3cdcc`, `tb-watchlist-toggle-btn` raised `watchlist`; before that 2026-11-10, `c2c02b7b42`, `tb-panels-row-watchlist` raised `watchlist`; before that 2026-11-09, `32dd0c6354`, `tb-panels-row-watchlist` raised the `watchlist` wall; before that 2026-11-08, `943281a2eb`, `tb-panels-row-watchlist` raised the `watchlist` wall; before that 2026-11-07, `dced88e06a`, `tb-watchlist-toggle-btn` raised the `watchlist` wall; before that 2026-11-05, `87a325f4ab`, the wall from `tb-panels-row-watchlist`; before that 2026-11-04, `8436920004`, the wall from the Watchlist seat (the one-card sheet headed `Watchlist`); the Panels row 2026-11-03 | none for the wall; the seeded Forex list is `USD/JPY`, `USD/CAD`, `USD/CHF` since `827ba9d2e8` (source); on 2026-11-20 a no-session lane read `Verify your email to unlock Watchlist`; since `db5dad142d` the filter box narrows the rows on each key (source, signed-in only) |
| Lists are picked, added to, pruned, reordered, imported and capped | `src/components/watchlist/WatchlistListMenu.vue`, `src/store/watchlist.ts`, `src/composables/watchlist/useWatchlistImport.ts`, `src/constants/watchlist-limits.constants.ts`, `src/ask/commands/rows/watchlist.ts` | [watchlist](./watchlist.md) `wl-lists` to `wl-limits`, `wl-ask-add` | live verification pending | a signed-in session; an absolute `24h chg` column (`chg24hAbs`, `625bc087a5`) joined the column library (source) |
| A spoken command changes symbol, interval and indicators | `src/components/voiceControl/VoiceControlNavButton.vue`, `src/utility/voice-control/voice-control-gate.util.ts`, `src/utility/voice-control/voice-grammar.util.ts`, `src/utility/voice-control/chart-target.util.ts` | [voice](./voice-control.md) `vc-*` | 2026-11-24, `8cd7ad448e`: still absent for a guest (Super Search `voice` listed no row); before that 2026-10-12, `7347b94e69`, through the rig seam with the flag forced; absence on a guest re-confirmed 2026-11-02 | a signed-in session; the microphone and multi-chart targeting were never driven; absence re-confirmed 2026-11-03 (no `[data-testid^=voice]` node); absence re-confirmed 2026-11-08 (`window.__voiceControl` undefined, no `voice` or `mic` testid); absence re-confirmed 2026-11-09 on `32dd0c6354` (`window.__voiceControl` undefined) |
| Super Search palette opens and runs rows | `src/composables/superSearch/useSuperSearch.ts`, `src/components/GlobalNav/NavSearchField.vue`, `src/components/superSearch/SuperSearchResultRow.vue` | [Super Search](./super-search-and-settings.md) `ss-open`, `ss-rows` | 2026-12-18, `e807755591`, a no-session lane through Aside (backend unreachable): `global-nav-search-btn` (`Search or ask anything ⌘K`) opened `super-search-overlay`; `theme` listed eight colour themes, shuffle and three modes. Before that: 2026-11-29, `ae816e402e`, a no-session lane: the empty box's directory read `market` and `orderflow` left, `automate`, `build` and `learn` right (see the directory row); `zoom price` listed `toggle:zoom-price-with-time`. Before that: 2026-11-24, `8cd7ad448e`, a guest JWT: `draw a trade` and `voice` listed no row; `options` led with `featureCommands:opra-realtime-data-btn` (`OPRA real-time options data`), which raised the `Purchases` wall; `release notes` led with `settings:tab:notes-btn`. Before that: 2026-11-21, `92f4a841ef`, a guest JWT: `Meta+k` opened it; `plans` led with `featureCommands:plus-page` and `Enter` opened `/chart/plans` in a new tab; `trade panel` listed `commands:toggleTradePanel` with `⌥ ⇧ T`; `replay` then `Enter` raised the `chart-actions` wall. Before that: 2026-11-13, `963af59de1`, `settings` listing `settings:dialog` (`Settings`) first, whose click opened `settings-pages-body`; `open settings` listing it second and `performance` listing `settings:tab:performance` first; before that 2026-11-12, `74ccd3cdcc`, the first row stays active with no pointer move (`are`, `area`), `heat map`, `full screen` and `fullscreen` as one name, `go to date` to `Go to date ⌥ G`, the Tape's `Liquidations` section row; before that 2026-11-10, `c2c02b7b42`; one row per action for `chat`, `hide all drawings`, `magnet`, `keyboard shortcuts`, `candle` and `spline` (`ss-one-row`); before that 2026-11-09, `32dd0c6354`; `dark` toggled `body--dark` and back, `heatmap` listed the indicator rows and the commands, `editor` listed `panels:Editor`, the clear control reads `Clear`, `super-search-keycap` read `⌘ K`; before that 2026-11-08, `943281a2eb`; `dark` toggled `body--dark` and back, `heatmap` listed the heatmap indicator rows and the `heatmapMagnifier` and `openHeatmapPanel` commands; before that 2026-11-07, `dced88e06a`; `ninjatrader` lists only `symbols:open-search` for a guest, `editor` lists `panels:Editor`; before that 2026-11-06, `8bcd72f8f5`; `anchored vwap` (an indicator row with its cover, a tool row tagged `Drawing tool`, the Enter hint `Draw` then `Add`), `editor`, `release notes`; before that 2026-11-05, `87a325f4ab`; `carbon`; the directory, `hide candles`, `show candles` 2026-11-04; `volt`, `gray`, `terracotta`, `SPY / GLD` 2026-11-03 | per-provider gates; `Mod+J` not driven; the Ask starters need a signed-in session; since `215896e614` the `trade-history` and `open-trades` rows are gone for `show-on-chart` rows listed only while an own account draws (source); since `f3f2993a12` an `open`, `go to` or `show` before a word is stripped and ranks no higher than a synonym (`launchVerbRest`) |
| A help question lists user-guide sections under Guides | `src/composables/superSearch/useSuperSearch.ts`, `src/components/superSearch/SuperSearchDialog.vue` | [Super Search](./super-search-and-settings.md) `ss-guides` | live verification pending; attempted 2026-11-02, `a4488341f6`: `No results found` (`/ask/config` read `surface:false` on 2026-11-01) | the backend's `/api/v1/ask/config` must answer `surface:true` (the dev backend answered `false`); since `af438e7ba2` the guide card (`super-search-ask-guide-card`, `src/components/superSearch/ask/AskGuideCard.vue`) holds up to three answers and words the Ask gate holds `outside` go to the guide lane when a guide may answer them (`guideMayAnswer`, `src/ask/decide/lanes.ts`), signed-in only, source |
| Themes: dark and light, the colour themes (Volt, Percept ...); Gray and Cream appearance | `src/composables/superSearch/providers/themes.ts`, `src/utility/theme/appearance-modes-flag.util.ts` | [Super Search](./super-search-and-settings.md) `ss-theme` | 2026-11-18, `cff04f9a01`, `super-search-result-themes:mode:dark-btn` flipped `body--light` to `body--dark` and back, a TPO's level inks following (see the theme inks row); before that 2026-11-10, `c2c02b7b42`, `themes:mode:dark` flipped `body--light` to `body--dark` and back; before that 2026-11-09, `32dd0c6354`, `themes:mode:dark` flipped `body--light` to `body--dark` and back; before that 2026-11-07, `dced88e06a`, `themes:mode:dark` flipped `body--light` to `body--dark` and back; before that 2026-11-05, `87a325f4ab`, Carbon applied (`themes:color:CarbonCore`, `theme-carbon`) with translucent volume bars; before that 2026-11-03, `215896e614`, Volt applied (`theme-kiyotaka`) and Terracotta restored (`theme-percept`), Gray raising `light-mode`; the Preferences page 2026-11-02 | Gray and Cream are listed on every desktop and wall a guest (`light-mode`); a pick past the wall needs a signed-in session |
| Compare mode and formula charts | `src/composables/superSearch/providers/formulas.ts`, `src/utility/symbol-selection/plot-typed-formula.util.ts` | [Super Search](./super-search-and-settings.md) `ss-formula` | 2026-11-13, `963af59de1`, Super Search `SPY / GLD` (`Plot SPY ÷ GLD`, `Formula · Ratio`) and `BTC-ETH` (`Plot BTC − ETH`, `Formula · Spread`) list a formula row, `bid-ask` and `order-book` none; before that 2026-11-03, `215896e614`, the row charted `NYSE SPY / GLD` again (252 bars, title `SPY / USD / GLD / USD`) | the 2026-11-01 and 2026-11-02 gap (Solana tokens, then a BINANCE.F perp) is closed on `215896e614`, closing commit not traced; the compare overlay path not driven; since `e023fe8c84` an unspaced hyphen pair is a formula only when both sides are known tickers (`formulaTermIsKnown`; with no market list loaded yet syntax decides), and since `f3f2993a12` a name with a space beside its operator is never one |
| Account settings, Profile: values at rest, Edit, and Escape as Cancel | `src/pages/settings/MyInformation.vue`, `src/pages/settings/components/tabs/ProfileTab.vue` | [Super Search](./super-search-and-settings.md) `set-my-info` | 2026-12-17, `3b54405de3` (landed on `main` as `cd81f185d2`), a made-up account in page memory | saving, the photo crop and the Security tab's forms need a signed-in session |
| Keyboard shortcuts | `src/pages/settings/KeyboardShortcuts.vue`, `src/components/dialogs/SettingsPagesDialog.vue` | [Super Search](./super-search-and-settings.md) `set-shortcuts` | 2026-11-10, `c2c02b7b42`, `Meta+/` opened it (nav `shortcuts`, `performance`, `language`, `notes`); before that 2026-11-09, `32dd0c6354`, `Meta+/` opened it (nav `shortcuts`, `performance`, `language`, `notes`); before that 2026-11-05, `87a325f4ab`, `Meta+/` opened it (nav `shortcuts`, `language`, `notes`); before that 2026-11-04, `8436920004`, `Meta+/` opened it (nav `shortcuts`, `language`, `notes`) | the `Reset all` overlap fix needs a customised shortcut, not driven; since `664d7f0a8d` Cmd/Ctrl+C is left to the browser when the last press landed in a text selection (source) |
| Release notes, and a release's launch window replayed from its `Watch` button | `src/pages/settings/ReleaseNotes.vue`, `src/pages/settings/ReleaseNotesBody.vue`, `src/constants/releases.constant.ts` | [Super Search](./super-search-and-settings.md) `set-notes` | 2026-11-27, `a79bf68710`, a no-session lane: 86 `release-notes-version-*-btn` rows led by `4.61.0 Latest`, `4.59.0`, `4.53.0 Spotlight`, `4.50.0` (`wrun is out of beta`); the releases table has no diff since `1d1a3e1410`, so the two extra rows follow the viewer's audience (not traced). Before that: 2026-11-26, `1d1a3e1410`, a guest JWT: 84 `release-notes-version-*` rows led by `4.61.0 Latest` (`Custom intervals, free on every plan.`, November 25, 2026), then `4.59.0`, `4.53.0 Spotlight`; no `4.60.0` and no `4.58.0` row. Before that: 2026-11-25, `ec531568de`, a guest JWT: 83 `release-notes-version-*` rows led by `4.59.0 Latest` (`TPO chart, trading in replay and more.`, November 24, 2026, no spotlight badge), then `4.53.0 Spotlight`; no `4.60.0` row. Before that: 2026-11-24, `8cd7ad448e`, a guest JWT: 82 `release-notes-version-*` rows led by `4.53.0 Latest Spotlight The US tape.`, down to `1.1.0`. Before that: 2026-11-21, `92f4a841ef`, a guest JWT: 82 `release-notes-version-*` rows led by `4.53.0 Latest`, down to `1.1.0`; no `4.57.0` and no `4.58.0` row. Before that: 2026-11-19, `413f86e5af`, `4.53.0 Latest Spotlight The US tape.` first (82 versions), and with the `pane-sides` override `4.56.0 Latest Spotlight Panes on any side.` first (83; audience `pane-sides`, `92d1f0f188`); before that 2026-11-13, `963af59de1`, `4.53.0 Latest Spotlight The US tape.` first, no `4.54.0`; before that 2026-11-09, `32dd0c6354`, `4.53.0 Latest Spotlight The US tape.` first; before that 2026-11-07, `dced88e06a`, 82 versions, `4.53.0 Latest Spotlight The US tape.` first; before that 2026-11-06, `8bcd72f8f5`, 82 versions, `4.53.0 Latest Spotlight The US tape.` first; its badge opened the spotlight and `Open AAPL on Trades` charted POLYGON `AAPL/USD`; before that 2026-11-05, `87a325f4ab`, `4.49.0` newest; the scroll box 2026-11-03 | since `26687592ba` and `72e93371a2` the list runs from `4.38.0` to `4.69.0` (29 entries before audiences), `4.60.0` and `4.58.0` are gone, and only `4.57.0`, `4.66.0`, `4.67.0`, `4.68.0` and `4.69.0` keep a window (source, 2026-12-27); the rest of this cell is older. `4.61.0` has no audience and its text says the order book heatmap stays on the regular intervals, which `3cacf4483d` made untrue (a product copy gap); Earlier: `4.52.0` (`Trade futures.`), `4.51.0` and `4.50.0` are audience-filtered; a guest never gets a spotlight at boot (no account creation date); announcements are not rendered (`src/store/announcements.ts`); `4.54.0` (`Alerts on drawings.`, `3b007b5f4f`) has the audience `drawing-alerts`, listed only while `drawing-alert-one-click` reads on, so a guest never sees it; `4.55.0` (`Trade with Tradovate.`, `1a7075d760`) has the audience `ninjatrader` (`futures-trading` and `futures-ninjatrader`), so on 2026-11-14 a guest's list still started at `4.53.0` |
| Guest sign-in wall and feature-aware signup prompt; since `4b8f78a775` one sign-in card, a sheet with a welcome line and provider pills | `src/components/dialogs/LoginSignupDialog.vue`, `src/components/dialogs/login-signup-dialog/AuthFormView.vue`, `src/store/dialog.ts`, `src/store/guest-prompt.ts` | [Super Search](./super-search-and-settings.md) `guest-wall` | 2026-12-18, `e807755591`, a no-session lane through Aside (backend unreachable): the Watchlist and Indicator editor email cards (`Verify your email to unlock <feature>`). Before that: 2026-11-24, `8cd7ad448e`, a guest JWT: walls `watchlist` (`Watchlist`), `script-editor` (`Indicator Editor`), `news` (`Stay Ahead of the Market`), `multi-chart` (`Up to 16 charts, free`), `billing` (`Purchases`) and, new, the TPO chart type (`Time Price Opportunity`); the signup modal was recorded as shown on the cold boot (`guest-prompt` store `modalShownThisSession` `true`) and did not rise on the reload. Before that: 2026-11-21, `92f4a841ef`, a guest JWT: walls `watchlist` (`Watchlist`), `news` (`Stay Ahead of the Market`), `script-editor` (`Indicator Editor`), `multi-chart` (`Up to 16 charts, free`), `alert` (`Price Alerts`), `chart-actions` (`Chart Actions`), `billing` (`Purchases`, from a plans page add-on) and `default` (`Premium Features`, from a custom size), each cleared by `Escape`. Before that: 2026-11-12, `74ccd3cdcc`, the `Up to 16 charts, free` card from `tb-layout-entry-2H-btn`, `Technical Indicators` from a dialog Add, `watchlist` and `script-editor` from their toggles; on a hidden tab `Escape` left the card `dialog-style--leaving` until re-fronted; before that 2026-11-10, `c2c02b7b42`, the `Technical Indicators` card from a package star (`indicators`); before that 2026-11-05, `87a325f4ab`, the sheet from the camera's `screenshot` wall with `login-signup-turnstile`; `Email me a code` disabled empty, enabled after an email on clean traffic (not submitted); before that 2026-11-04, `8436920004`, the sheet from the Watchlist seat (`login-signup-welcome-spoken`, `auth-mascot`), its password pane, `Escape`, the `alert`, `indicators` (pane merge) walls; 2026-11-03, `215896e614`, the doors in this table's walls (`indicators`, `multi-chart`, `light-mode`, `alert`, `chart-actions`, `watchlist`, `terminal`, `news`, `community-chat`, `volume-footprint`, `script-editor`) | none for a guest lane |
| Sign in, sign up, code request with Turnstile, reset and verify | `src/pages/auth/auth.page.vue`, `src/components/dialogs/LoginCodePanel.vue` (`login-code-email-chip`, `login-code-welcome-handle`; `login-code-resend-btn` deleted) | unmapped | live verification pending | no agent-readable sign-in code or password; Turnstile fails under Playwright; a first factor's pending 2FA answer reaches the 2FA step and an expired pending 2FA sign-in restarts (`8aa30c96ab`, `5027d30d82`, source); since `4fe6fb323e` a code refused for its bot check returns to the address step (source); since `872b65ab9c` the register step carries `login-code-marketing-checkbox` (`I agree to receive marketing emails from OpenMarket.`), ticked by default: source only, it needs a fresh email and a real code (2026-11-24) |
| First-run onboarding: look and ask steps | `src/components/onboarding/FirstRunOnboarding.vue`, `src/components/onboarding/FirstRunLook.vue`, `src/components/onboarding/FirstRunAsk.vue` | unmapped | live verification pending | runs for a new account; a guest gets a light look (source); a Watchlist step joined as step 4 and after every Ask end (`243b283433`, `95596540de`, `src/components/onboarding/FirstRunWatchlist.vue`); since `ae42b69f6a` the steps also run on phones (`src/components/onboarding/phone/`, `first-run-ask-head`), a phone viewport this map does not drive; the Look step is one centred card `first-run-look-card` with the four looks in one row (`3699027808`, `8ae32ce380`; source); since `eb9a109348` a first-run Ask step offers four one-press examples (`first-run-ask-example-{gold,futures,heatmap,stocks}`, `FirstRunAskExamples.vue`); `firstRunStartBlocker` refuses a guest: source only (2026-11-24) |
| Delete and restore account | `src/pages/DeleteAccount.vue`, `src/components/dialogs/RestoreAccountDialog.vue` | unmapped | live verification pending | a signed-in throwaway account |
| Settings dialog: profile, security, appearance, timezone, trade and workspace settings | `src/components/dialogs/SettingsPagesDialog.vue` | unmapped (the guest pages are `set-shortcuts`, `set-notes`, `set-appearance` and the Language page below) | live verification pending; 2026-12-06 a no-session lane's nav read `ACCOUNT` (Account settings, Billing, Connections, API, Referrals), `APP` (Appearance, Language, Keyboard shortcuts, Performance), `HELP` (Reach out, Release notes) and `Sign out` | `ACCOUNT_SETTINGS` wall; the notification settings dialog (`d2b34b0b70`), the Trade and trading hub Preferences pages (`0796df3d69`, `bec8517ffc`) and the Pulse drawer (`83f0003c85`) are rebuilt on the settings kit (source); 2FA needs `TWO_FACTOR`; the Trade page's fill-sound and idle menus are ComboBoxes since `18c8a69659` (source) |
| Pick a display language (13 locales since `ca141ab144`: pt-BR, fr, de, it, pl joined) and an appearance mode from the Preferences page | `src/pages/settings/LanguageSettings.vue`, `src/constants/locale.constants.ts`, `src/components/GlobalNav/LanguageButton.vue`, `src/composables/superSearch/providers/settings.ts` | [Super Search](./super-search-and-settings.md) `set-shortcuts` (the dialog's `settings-pages-nav-language-btn` page) | 2026-11-02, `a4488341f6`, the page opened for a guest: 13 `language-option-*`, `appearance-mode-{dark,gray,light,cream}`, 8 `preferences-theme-*` | a language pick hard-reloads the page (source) and was not clicked; Gray and Cream wall `light-mode` |
| Approve a device sign-in and see where it started | `src/pages/auth/authorize.page.vue`, `src/services/device-auth.service.ts` (`050bfc5940`) | unmapped | live verification pending | the route has no signed-in meta, so a guest reaches the shell; approving needs a device code and an account |
| Guided tour | `src/components/tour/GuidedTour.vue`, `src/store/guidedTour.ts` | unmapped | live verification pending | excludes guests; the Super Search command needs a verified email |
| Referrals | `src/pages/settings/Referral.vue` | unmapped | live verification pending | `REFERRALS` wall; the page lists every referral code and sums their counts (`163569b8cb`, `referral-code-row`, `referral-code-joined`) |
| Support center and contact | `src/components/dialogs/ReachOutPopoverContent.vue`, `src/components/dialogs/SupportInboxDialog.vue` | unmapped | live verification pending | `SUPPORT_CENTER` wall; since `6bb6c8a289` Reach out shows checked help answers while typing (`ask-answer-list`, `src/components/dialogs/ask/AskAnswerList.vue`) and sends on the first click, source |
| Plus subscription, upgrade, trial and payment status | `src/pages/console/ConsoleSubscription.vue`, `src/components/dialogs/UpgradeDialog.vue`, `src/pages/PaymentStatus.vue` | [settings](./super-search-and-settings.md) `plans-page` | 2026-11-24, `8cd7ad448e`, a guest JWT: `/chart/plans` read `Monthly` and `Yearly Save 17%`, one Plus card (`$35` struck, `$348 a year`, `Get Plus`) and five questions; no `Max`, `Ultimate` or `black-friday` node. Before that: 2026-11-21, `92f4a841ef`, a guest JWT: `/chart/plus?ref=vk` redirected to `/chart/plans?ref=vk`; the rebuilt page read `Elite charting`, one Plus card (`$29/mo` yearly, `Get Plus`), `Compare features` (`18 features.`), the live data add-ons with their bag and five questions; no Max card for a guest. Before that: 2026-11-19, `413f86e5af`, the broker answer's plain last sentence (`… stay 10 minutes delayed`; the depth wording needs a broker depth key, `37d2147e5e`); before that 2026-11-18, `cff04f9a01`, `/chart/plus` for a guest: the Plus card (`50 indicator alerts`, `200 price alerts`), no Ultimate card; before that 2026-11-16, `6bfc742bc8`, `/chart/plus` for a guest: the billing switch, `console-subscription-plus-card` (`$29/mo` annual), the free bar, the compare table and eleven `console-subscription-faq-q-<n>-btn` questions, the first opened (`6231da90e9`); no Ultimate card and no sale strip | the page moved to `/chart/plans` (`7e88ad6552`, `src/constants/plans-page.constants.ts`) and was rebuilt (`2bf8b7cd57`, `src/pages/console/components/plans/`); the top plan reads Max in customer copy (`0ebf5de381`) and a Max holder gets the plan's own look (`ad5a38e0d5`); every plan limit message goes through one upgrade path (`bc0a24055e`, `da5257442c`): source, signed-in. Earlier: purchase, trial and payment status need a signed-in session; the Ultimate card and the plan-limit offer (`b4a028d14d`, `61ac3de124`) and the sale strip (`427c082876`) did not show for a guest (the strip needs a live offer); `BILLING`; flags `free-trial`, `prepaid-plus-cn`, `plus-usdc-autopay`; a purchase refusal now names its reason (`849fb08e95`, `src/utility/billing/purchase-refusal.util.ts`), a failed renewal says paid access is paused (`bbb391f233`), and a partner discount badge follows the term (`b3a3ee935d`); an Ultimate card lists 1,000 price and 250 indicator alerts (`5bdb3ba1fc`) and the yearly move up keeps the sale price (`console-subscription-kept-price`, `000c68435d`), source |
| Developer console: plans, API keys, `Your AI` (was agents), usage, and Creator feeds (its own row) | `src/pages/console/ConsoleLayout.vue` | unmapped | live verification pending | signed-in; `API_KEY`; flag `api-console` |
| Connect your AI (was Agents): pick an AI, follow the steps, and the connected view; the bottom bar button (`d4b53d05ee`, `5b87f8ca73`) | `src/components/dialogs/ConnectAgentDialog.vue`, `src/components/dialogs/connect-ai/`, `src/components/footer/FooterAgents.vue` | [Super Search](./super-search-and-settings.md) `connect-ai-window`, `connect-ai-connected`; [script editor](./script-editor-and-kscript.md) `ks-connect-ai-row` | live verification pending; source, 2026-12-29 | signed in on a computer; `AGENTS`; flag `agents-surface`; the connected view needs an agent |
| Alerts panel opens; creating an alert | `src/components/alert/AlertSidebar.vue`, `src/components/alert/AddAlertMenu.vue` | [panels](./right-side-panels.md) `rp-alerts` | 2026-11-21, `92f4a841ef`, a guest JWT: the panel opened from `tb-alerts-toggle-btn` (`No alerts yet`); `alert-list-create-btn` opened `alert-add-menu` and `alert-add-menu-price-btn` raised the `alert` wall. Before that: 2026-11-16, `6bfc742bc8`, `Alt+A` on BINANCE.F ETHUSDT opened the price box seeded on the live price (`1822.02` beside a Tape print of `1,822.26`), `Set Alert` enabled, and `Set Alert` showed a raw `Unauthenticated` in `alert-dialog-status-error` with no wall (product gap; `9674fb0847`, `e3687fbe7a`); before that 2026-11-12, `74ccd3cdcc`, the panel from `tb-panels-row-alerts` with no wall; a Horizontal Line's bell and `chart-ctx-drawing-alert` opened the alert dialog for a guest and `Set Alert` toasted `Couldn't set the alert: Unauthenticated` (product gap); before that 2026-11-10, `c2c02b7b42`, the panel from `tb-panels-row-alerts` with no wall; before that 2026-11-09, `32dd0c6354`, the panel from `tb-panels-row-alerts` with no wall; before that 2026-11-07, `dced88e06a`, the panel from `tb-panels-row-alerts` with no wall; before that 2026-11-05, `87a325f4ab`, the panel from `tb-panels-row-alerts` and its History tab (no `alert-history-undelivered`); before that 2026-11-04, `8436920004`, the panel, `alert-list-create-btn`, `alert-add-menu-price-btn` walling `alert` | creating, listing and delivery need a signed-in session; the US options alert lane is retired with one flat refusal (`b059e70852`; the `opra-alerts` flag is gone); every alert but a price alert is refused on an option contract (`5de842c052`), a plan-paused alert says why (`alert-card-plan-paused-reason`, `0736f6a34a`) and CME units are named by market, all source; a click on a pane's move arrow no longer opens the alert card (`fce5f57168`, engine, source); since `a6271752c0` a signed-out viewer reads `Sign in to see your alerts` (`alert-list-signed-out`) in the panel, so the 2026-11-21 `No alerts yet` read is history (source, 2026-12-09) |
| Notifications panel: since `08578e202d` a signed-in top bar carries a bell (`notification-bell`, filled while a row is newer than its last look) with a 360 px popover (`notification-popover`, `notification-view-all-btn`); the dialog reads on open, groups New and Earlier, and draws two-line rows (`1915aad1ff`, `b36f0dde87`); the bell list names a fired alert's coin (`2b6f02adc5`) | `src/components/GlobalNav/NotificationPanel.vue`, `src/components/GlobalNav/NotificationBell.vue`, `src/components/notification/NotificationDialog.vue` | unmapped | live verification pending; 2026-12-06 a no-session lane had no bell (`Navbar.vue` shows it only signed in) | `NOTIFICATION` wall (`Notification center`); a fired alert opens its market from its toast, notification row and web push (`9f12f38b7d`, `src/components/notification/content/fired-alert-open.util.ts`); since `1937e00b59` the popover opens only once its list and rows are in, the bell reads `aria-busy` meanwhile and a second press cancels (source, 2026-12-07) |
| Drawing tools and the floating toolbar | `src/components/toolsSidebar/ToolsSidebar.vue`, `src/components/toolsSidebar/FloatingToolbar.vue` | [drawing tools](./drawing-tools.md) `dt-*` | 2026-12-18, `e807755591`, a no-session lane through Aside (backend unreachable): a trend line placed from `toolbar-item-trendline:tool-icon-btn` with `+ Add Text`, `78 x +1,449.33 (+3.04%)` and sixteen `tqb-` controls. Before that: 2026-11-29, `ae816e402e`, a no-session lane: two Fibonacci Retracements, the second keeping the first's levels look after a log-scale edit made in the card's new `MORE` fold; a wheel under a held middle button did not zoom (engine `1329.117`, synthetic events). Before that: 2026-11-27, `a79bf68710`, a no-session lane: a Long Position placed with one click and its `tqb-settings-btn` card opened; a Fibonacci Retracement drawn with two clicks. Before that: 2026-11-26, `1d1a3e1410`, a guest JWT: a Shift+click Ruler started at the clicked price (`59342.43`, the plain click's price at that height, not the `63256.81` where Shift went down; engine `1329.103`), and a Long Position under Lock all showed no labels after a click inside it (`1329.101`), see `dt-ruler-shift` and `dt-position-lock`. Before that: 2026-11-25, `ec531568de`, a guest JWT: a Long Position placed with one click on COINBASE BTC-USD 1h, its card with no `Result label` row, and its pill only on hover (see `dt-position-bar`); two trend lines on INDEX DXY. Before that: 2026-11-24, `8cd7ad448e`, a guest JWT: a Long Position placed with one click, its card's then-new `Result label` switch turned off and on (see `dt-position-bar`), and removed with `tqb-remove-btn`. Before that: 2026-11-21, `92f4a841ef`, a guest JWT: a Fibonacci Retracement (two clicks) and a Long Position (one click) placed, edited from their cards and removed with `tqb-remove-btn`. Before that: 2026-11-20, `7c937b0a1f`, a Fibonacci Retracement, a Parallel Line and a trend line placed and removed on COINBASE BTC-USD 1h; the toolbar starts with the tool search magnifier, and a group button armed the group's last pick (Parallel Line from `toolbar-item-trendline:tool-icon-btn`); before that 2026-11-18, `cff04f9a01`, a Horizontal Line on NVDA 1h (17 `tqb-*`, the plain bell, the menu's `chart-ctx-drawing-alert` and Order rows) and the cursor face kept across a reload; before that 2026-11-17, `60b7e6b190`, a trend line placed and removed on BINANCE.F ETHUSDT 4h, and the cursor group's Arrow kept across a reload (`dt-cursor-memory`, `f17e7dd90c`); before that 2026-11-13, `963af59de1`, a Horizontal Line's bell and dialog, an FRVP drawn from Super Search's tool row with its new settings (`dt-frvp`), the Order submenu's two rows; before that 2026-11-12, `74ccd3cdcc`, a Horizontal Line's flag-off bell, a Parallel Line's seven `levels-row-*`, and a group tooltip naming its tool; before that 2026-11-10, `c2c02b7b42`, trend line (two clicks), 16 `tqb-*`, the Points rows' exact times (`dt-points`); before that 2026-11-09, `32dd0c6354`, trend line (two clicks), 16 `tqb-*`, `tool-props-lineStyle-select` still `Solid` after a `1m` switch (the card's value; the line's pixels not compared); before that 2026-11-08, `943281a2eb`, trend line (two clicks), 16 `tqb-*`, the gear's card with its `Style` ComboBox set to `Dashed` (`dt-settings`); before that 2026-11-07, `dced88e06a`, trend line (two clicks), 16 `tqb-*`, `Delete` removed it; before that 2026-11-05, `87a325f4ab`, trend line (two clicks), 16 `tqb-*` handles, `tqb-more-menu` eight rows, `tqb-remove-btn`; before that 2026-11-04, `8436920004`, trend line (two clicks), `tqb-templates-btn` and its list (`20b0fce8b3`), the one-layer `Escape` (`9033deb4d9`), `tqb-more-menu` (eight rows, no `-templates`), `tqb-remove-btn`; the right-click menu 2026-11-03; the colour popover, fib row and magnet 2026-11-02 | favorites and their drag reorder need `FAVORITES`; drawing sync (`drawings-sync:<scope>`), the Shift constraint (`87e6a66297`, engine-side), the log-scale flip and the vertical and cross lines' resting axis labels (titan 1214) not driven; a flipped or mirrored Bar Pattern's points and paste (`59f8cd229b`) not driven; a position drawing no longer freezes the chart on place, select or release (`33576216e4`) and a line drawn across a selected shape takes the press (`b783073b60`): source, not driven |
| Object tree | `src/components/objects/ObjectsLayout.vue` | [panels](./right-side-panels.md) `rp-objects` | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): opened with no wall. Before that: 2026-11-25, `ec531568de`, a guest JWT on INDEX DXY: opened from `Panels` with `tb-panels-row-objects`, a selected Trend Line row's `objects-bulk-create-folder-btn` (`New folder`) made a folder (`Folder name` field, `Remove folder`), renamed `F` and collapsed; the panel closed and reopened with `F` still folded (`4cc722ac07`) and `localStorage['kiyotaka.objects-panel.folders.v1']` listing `F` under `guest-workspace\|INDICES_OTC\|DXY`. Before that: 2026-11-12, `74ccd3cdcc`, opens with no wall; before that 2026-11-10, `c2c02b7b42`, opens with no wall; before that 2026-11-09, `32dd0c6354`, opens with no wall; before that 2026-11-05, `87a325f4ab`, opens with no wall; before that 2026-11-03, `215896e614`, opens with no wall (no `panel-header-title`); the handles 2026-11-02 | none |
| Replay | `src/components/replay/ReplayOverlay.vue`, `src/composables/chart/useReplayToggle.ts` | [panels](./right-side-panels.md) `rp-walled` (the wall only) | 2026-11-21, `92f4a841ef`, a guest JWT: `Start Bar Replay` from Super Search raised the `chart-actions` wall. Before that: 2026-11-10, `c2c02b7b42`, the Panels row raised `chart-actions`; before that 2026-11-09, `32dd0c6354`, the Panels row raised `chart-actions`; before that 2026-11-07, `dced88e06a`, the Panels row raised `chart-actions`; before that 2026-11-05, `87a325f4ab`, the Panels row raises the `chart-actions` wall; before that 2026-11-03, `215896e614`, the Panels row raises the `chart-actions` wall | a signed-in session, then the tier budget in `useReplayToggle`; while a replay runs the ticker's change is measured against the replayed day and reads live while the start is picked (`d755d59fb7`, `f34c01122c`), source; since `f0bbaf3ecb` trading inside a bar replay is on for every signed-in account with paper trading (the `replay-trading` flag is gone): a replay dock (`replay-dock`, `replay-account-*`), a ticket, a history list and a `replay-session-pnl` chip on the desktop bar; replay also starts inside the plan's history depth (`3bd7ced8e1`): source only (2026-11-24); since `6bafda31fd` a refused interval switch offers `{interval} replay goes back to {date}` with `replay-interval-offer-start-btn` (`Start there`), and since `ad02e480b1` a fresh toolbar pins `tb-replay-toggle-btn` (source, 2026-12-11) |
| Multi-chart grid, monitors and Trinity layouts | `src/composables/chart/useMonitorPicker.ts`, `src/components/chart/TrinityBar.vue` | unmapped (the picker is `tb-layout`) | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): the wall only (`Up to 16 charts, free`). Before that: 2026-11-24, `8cd7ad448e`, a guest JWT: the wall only: `tb-layout-entry-2V-btn` raised `Up to 16 charts, free`. Before that: 2026-11-21, `92f4a841ef`, a guest JWT: the wall only: `tb-layout-entry-2V-btn` raised `multi-chart` (`Up to 16 charts, free`). Before that: 2026-11-12, `74ccd3cdcc`, the wall only: `tb-layout-entry-2H-btn` raised `Up to 16 charts, free` for a guest; the grid itself is pending | `MULTI_CHART`, `MONITOR` walls; Trinity is a Super Search command; since `6d36f36a68` a right-click `chart-ctx-move-chart` (`-left/-right/-up/-down`) and four `Move chart ...` palette rows swap two charts, all or nothing (`6522ff8396`); dividers reset on double click and resize drags preview with a 2 px bar (`4428f6d8f4`); the grid holds through a window resize or a focus move (source); since `13a73ab4fb` a lite layout's hidden onchart row reads `<Title> · layout limit` in its legend (the `pane-budget-notice` toast is gone; offchart rows get `pane-budget-summary-btn`), medium and small cells fold their legends (`data-legend-fold-default`), and a still-loading cell holds no pointer (`fbade2564c`; source) |
| Workspace tabs: new, rename, duplicate, delete, import, share | `src/components/GlobalNav/workspace-tabs/WorkspaceTabStrip.vue`, `src/components/GlobalNav/workspace-tabs/WorkspaceNewTabMenu.vue` | unmapped | live verification pending | `WORKSPACE` wall; mutates an autosaving workspace; since `47879b68c1` a layout saved in another tab is adopted instead of raising the conflict banner (two signed-in tabs); 2026-11-17, `60b7e6b190`: a right-click on the tab showed `workspace-tab-menu` with seven swatches `workspace-tab-menu-color-{red,orange,yellow,green,teal,blue,purple}` (group `Tab color`, `aria-pressed` false) under Pin tab (`256692cd6b`); a pick on the no-session lane wrote nothing and raised no wall, so the colour tile `workspace-tab-tile` and a guest's `WORKSPACE` wall are not proved; since `17f795a91b` the strip's list menu (`workspace-tab-list`, `-list-menu`, `-list-count`) shows only when the tabs overflow, a full layout allowance opens a sheet naming what fills it (`LayoutLimitList.vue`, `PlusSheetLayoutsMeter.vue`) instead of a toast, and the new-tab menu's count footer is never shown to a guest: source only (2026-11-24) |
| Layouts window rebuilt as lists plus an Explore catalogue of templates (`5db5e38f15`); community publish | `src/components/dialogs/LayoutsDialog.vue`, `src/components/layouts/explore/ExplorePane.vue`, `src/components/dialogs/ApplyLayoutDialog.vue`, `src/components/dialogs/LayoutPublishDialog.vue` | [Super Search](./super-search-and-settings.md) `guest-wall` (the Explore row), `set-layouts` | 2026-11-02, `a4488341f6`, the Super Search `Explore` row raised the `workspace` wall for a guest | `WORKSPACE` and `INDICATORS` walls inside the dialog (source); `LayoutsCoverFlow.vue`, `WorkspaceDetailView.vue` and `LayoutMenuRow.vue` are deleted; Explore shows each template's own capture and its share of this week's uses (`c4a50b5d69`), ranked in the server's order (`922ede51f6`), source; since `fa980bec9c` a sidebar dialog whose places, search and Close have new handles (`sidebar-dialog-item-<place>`, `sidebar-dialog-search`, `sidebar-dialog-close`), source 2026-12-17, `a3d2fa60f4`; the new frame is live verification pending (guest: `Shift+T`) |
| Right-side panel grid and panel picker | `src/components/panels/RightSideGrid.vue`, `src/constants/panels.constants.ts` | [panels](./right-side-panels.md) (the toggles are `tb-bar-toggles`) | 2026-12-18, `e807755591`, a no-session lane through Aside (backend unreachable): 17 rows plus `tb-panels-row-orderbook-on`. Before that: 2026-11-10, `c2c02b7b42`, 17 rows plus `tb-panels-row-orderbook-on`; before that 2026-11-09, `32dd0c6354`, 17 rows on BINANCE.F BTCUSDT plus `tb-panels-row-tape-on`, the seven walls unchanged, Orderbook, Alerts, ETF screener, Market Stats, Journal and Objects with no wall; on AAPL 16 rows with `tb-panels-row-heatmap` `aria-disabled`; before that 2026-11-08, `943281a2eb`, 17 rows on BINANCE.F BTCUSDT plus `tb-panels-row-tape-on`, the `watchlist` and `script-editor` walls, Market Stats with no wall; before that 2026-11-07, `dced88e06a`, 17 rows on COINBASE BTC-USD plus `tb-panels-row-tape-on` while the Tape was open, the seven walls unchanged; before that 2026-11-05, `87a325f4ab`, 17 rows on COINBASE BTC-USD; seven walls and the rest open; before that 2026-11-04, `8436920004`, 17 rows on COINBASE BTC-USD; ten open and seven walled 2026-11-03 | signed-in content of each panel |
| Scanner and Markets panels (the old Terminal tabs; the Terminal toggle is retired) | `src/constants/panels.constants.ts` | [panels](./right-side-panels.md) `rp-walled` (Scanner's wall only) | 2026-11-10, `c2c02b7b42`, Scanner raised `terminal`; before that 2026-11-09, `32dd0c6354`, Scanner raised `terminal`; before that 2026-11-07, `dced88e06a`, Scanner raised `terminal`; before that 2026-11-05, `87a325f4ab`, Scanner raises the `terminal` wall; before that 2026-11-03, `215896e614`, Scanner raises the `terminal` wall | a signed-in session; Markets is not offered to a guest and needs an eligible chart |
| Orderbook ladder, DOM, delta and heatmap | `src/components/orderbook/Orderbook.vue`, `src/composables/chart/useHeatmapToggle.ts` | [panels](./right-side-panels.md) `rp-orderbook`, `rp-heatmap` | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): `Book` drew a live ladder (`Imbalance 53.6% bid`). Before that: 2026-12-18, `e807755591`, a no-session lane through Aside (backend unreachable): the ticker's `Orderbook` opened `Book` on COINBASE BTC-USD with a live ladder (`orderbook-canvas`, `Imbalance 51.8% bid`). Before that: 2026-12-02, `2c7f921bfc`, a no-session lane: `tb-panels-row-orderbook` opened `Book` on COINBASE BTC-USD with a live ladder, the Book, Delta and DOM pill switch (`.orderbook-panel__views` 24 px, `segmented-*-btn` 18 px at weight 500; `72ec6f6682`) and a 14 px gear (`43500825ed`); on a Polymarket market the Yes book in cents. Before that: 2026-11-29, `ae816e402e`, a no-session lane: the ticker's `Orderbook` opened `Book` on COINBASE BTC-USD with levels and an imbalance line. Before that: 2026-11-24, `8cd7ad448e`, a guest JWT: `tb-panels-row-orderbook` opened the Orderbook on COINBASE BTC-USD with its Book, Delta and DOM tabs and a live ladder. Before that: 2026-11-21, `92f4a841ef`, a guest JWT: the Orderbook on BINANCE.F ETHUSDT (`orderbook-canvas`, `orderbook-source-btn`) after its first open reloaded the page once. Before that: 2026-11-17, `60b7e6b190`, the Delta drawer's time window lists `5 Minutes`, `1 Hour`, `4 Hours`, `12 Hours`, `1 Day` and `5 Minutes` applies (`35bc1a10ef`); before that 2026-11-16, `6bfc742bc8`, on COINBASE BTC-USD `orderbook-canvas` within 3 s after a reload, and `segmented-delta-btn` drawing live Added and Subtracted rows with no wall (`01a68ae4c0`); before the reload the tab had drifted hidden, and fronting it and reopening the panel left the canvas absent for 21 s; before that 2026-11-12, `74ccd3cdcc`, `orderbook-canvas` on COINBASE BTC-USD (Imbalance, no Spread) after a vite reload on its first open; before that 2026-11-10, `c2c02b7b42`, `orderbook-canvas` on BINANCE.F BTCUSDT and ETHUSDT (Imbalance only) and SOLUSDT (`Spread 0.01 · 0.012%`): Spread only at the tick (`e1ce349c4a`); before that 2026-11-09, `32dd0c6354`, `orderbook-canvas` and `orderbook-source-btn` on BINANCE.F BTCUSDT; before that 2026-11-08, `943281a2eb`, `orderbook-canvas` and `orderbook-source-btn` on BINANCE.F BTCUSDT; before that 2026-11-07, `dced88e06a`, the DOM ladder live on COINBASE BTC-USD, no `orderbook-*delay-notice`; before that 2026-11-05, `87a325f4ab`, `orderbook-canvas` on BINANCE.F ETHUSDT once the tab was re-fronted; before that 2026-11-04, `8436920004`, the ladder on BINANCE.F ETHUSDT (`orderbook-canvas`); the mid row 2026-11-03; the heatmap wall 2026-11-02 | `ORDERBOOK_DELTA`, `ORDERBOOK_HEATMAP` walls; the ladder does not mount while the tab is hidden (40 s blank); the CME first-paint seed (`795ed05bfe`) and a venue pick in `orderbook-source-btn` not driven; the book heatmap's colour scale follows the data (`4eb1324155`, canvas only, source); the settings button toggles the Delta drawer, so a second press hides the dropdown; the connected ladder on a log axis (`5b85e628ae`) and the redrawn glyph (`be69be84f3`) not driven |
| Options panel: Levels, Flow, Volatility and Chain; Options Heatmap | `src/components/TickerBar/TBOptionsButton.vue`, `src/utility/options/options-panel-gate.util.ts`, `src/indicators/controls/options-heatmap/data-source.ts`, `src/composables/superSearch/providers/panels.ts` | [panels](./right-side-panels.md) `rp-options` | 2026-11-24, `8cd7ad448e`: still absent for a guest (no `tb-options-btn`); before that 2026-11-18, `cff04f9a01`, absent for a guest: no `tb-options-btn`, no Panels row and no `options chain` palette row (the gate is the signed-in session since `b1f10f1e3b`); before that 2026-11-09, `32dd0c6354`, `tb-options-btn` raises the `terminal` wall; before that 2026-11-05, `87a325f4ab`, `tb-options-btn` raises the `terminal` wall; before that 2026-11-02, `a4488341f6`, the button's `terminal` wall | a signed-in session (the `options-panel` flag graduated, `b1f10f1e3b`); OPRA data needs flag `opra`; the Options Heatmap's dealer-flow basis (`7ccb568d29`) and node-size and ink sliders (`b6a26346c4`) need OPRA or CME options data; on a continuous CME chart the head reads the fold across every futures month (`685c96d6ba`, source); `opra` reads on for a guest since `6b3e077975`, but the panel's gate is still the signed-in session (`options-panel-gate.util.ts`) |
| The Options main page and desk at `/options` (alias `/options/chain`: the shelf of Recent and Popular roots, then Strategy, Levels, Volatility and Flow for one root), the full chain moved to `/options/all-expiries`, the chart bar's desk arrow and the Products menu's Options row; a CME option's open interest priced in USD by settlement (`2d36de9553`, `dbb88b9bd5`, `c615631b82`) | `src/pages/options/OptionsEntryPage.vue`, `src/pages/options/OptionsChainPage.vue`, `src/router/guards/option-chain.guard.ts`, `src/composables/superSearch/providers/options-desk.ts` | [panels](./right-side-panels.md) `rp-options` | live verification pending; 2026-12-10 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | a signed-in session with options data for `options-main-page`, `options-desk-page` and `tb-options-desk-arrow`: the `options-desk` flag graduated in `c9cdc86e7f`, so no override is needed and the doors wait only for the account's flag answers; after a failed flag fetch `/options` and `/options/chain` move to `/options/all-expiries` (`src/router/guards/options-desk.guard.ts`; source, 2026-12-21, `bf2f6b1f7b`); before that the desk was dark behind the flag (`1ce8372c02`); a guest can check only that `/options` lands on the sign-in page with `redirect` set to the full address (Error404 before `d541356d07`) and that Super Search lists neither `Options` nor `Options desk` (source, 2026-12-12, `4feda540a8`); since `d541356d07` a desk link may carry `?move=<zone>`; since `f8cc061254` there is no `Tools` head (the Products menu leads with `ETFs`, `World` and `Calendar`, then `Breadth` and `Positioning` when their flags read on, then Options; source, 2026-12-19, `1933c0df9f`); since `18619218fb` each main-page tile is 222 px with logo, price, change, day line and expected move (`options-main-tile-logo` ... `-move`) and a refresh paints the account's kept copy dimmed (source, 2026-12-13, `597a708095`) |
| Options flow tape | `src/components/options/OptionsFlowTape.vue` | unmapped | live verification pending | a launch needs a resolved chain (`launchable`) |
| The Screener (the ETF screener's panel since `961829dda2`): one panel for stocks, ETFs, crypto coins, CEX pairs, DEX pairs and wrun (since `411fa4741d` the crypto markets read `Cryptocurrencies`, `Perps & spot` and `Memecoins`, and Super Search still finds the old names) with stock, ETF and coin heatmaps, the top bar's `Products` menu, `Open as a page` with the page routes `/screener/<market>` and `/heatmap/<market>`, `Screener: <market>` and `Heatmap: <market>` Super Search rows, and coins named and opened outside the pairs listing (`2a86fdf129`, `6d906b53da`) | `src/components/screener/`, `src/pages/screener/ScreenerPage.vue`, `src/components/GlobalNav/NavProductsDoor.vue`, `src/composables/superSearch/providers/screener.provider.ts`, `src/components/etf-screener/EtfScreenerPanel.vue` | [panels](./right-side-panels.md) `rp-etf` | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): the page with `screener-all-markets` on: coins, cex and dex rows loaded, stocks and ETFs showed the load failure, the coins heatmap opened. Before that: the Screener live verification pending; 2026-12-10 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; the ETF screener before it: 2026-11-10, `c2c02b7b42`, opens with no wall; before that 2026-11-09, `32dd0c6354`, opens with no wall; before that 2026-11-07, `dced88e06a`, opens with no wall; before that 2026-11-05, `87a325f4ab`, opens with no wall (rows not read); before that 2026-11-03, `215896e614`, opens with no wall (rows not read) | every market beyond ETFs, the heatmaps, the pages and the `Products` door's screener rows are dark behind `screener-all-markets` (`5b6ec31b69`): flag off, the panel shows `etf-screener-panel` alone, `/chart/screener/coins` ends on `/` (source, 2026-12-11, `61e5181b22`); since `f8cc061254` a guest gets `nav-products-door` holding `Markets` alone (source, 2026-12-13, `597a708095`); since `c7de00e060` the ETF screener's foot reads `Prices as of <day>` with no delayed note and it and the ETFs heatmap re-read every minute in the 09:45 to 17:30 New York window (source); the markets need `{"screener-all-markets":true}` in `kiyo.flag-overrides` (dev build or internal role); with it on the page routes carry `authorized: true` and the guard source lets a guest stay (not driven); a phone goes to `/`; DEX and wrun rows depend on the gateway; the dev backend's ETF universe was empty again; saving a screen needs an account |
| OPRA and CME data purchase, registration and terms | `src/components/options/CmeTermsDoor.vue`, `src/components/options/OpraDelayDoor.vue`, `src/components/options/OpraRealtimeCard.vue`, `src/components/dialogs/market-data/MarketDataPurchaseFlow.vue` | unmapped | partial, 2026-11-24, `8cd7ad448e`, a guest JWT: `opra` now reads on for a guest (`GUEST_DEFAULT_FLAGS`, `6b3e077975`; read live), so the plans page shows the US options card and Super Search lists `OPRA real-time options data`; both stop at the `Purchases` wall; the purchase itself is live verification pending | `BILLING`; flag `opra`; a purchase; the real-time US stocks add-on is priced at $19 a month (`a0a6189c82`); the CME declaration asks each country's own postal address and refuses one it cannot file (`95d04c8db5`, `usePostalAddressForm.ts`; `CmeAttestationPage.vue` is gone from `src/` on `ec531568de`); the attestation review step is gone from the purchase flow (`f05deb53bc`, source); since `435aab30bb` CME pay is sold first to non-professionals only and the `cme-engine` flag is gone; the data terms sit above the purchase page (`af08bbf6c4`) and the Settings status row opens the declaration (`3ad5fe8a24`): source only, needs the CME plane |
| Tape mode and the 1s interval | `src/composables/chart/useTapeMode.ts` | unmapped | live verification pending | `ONE_SECOND_INTERVAL`; `TAPE_MODE` on mobile |
| Range charts (`NR`) and tick charts (`NT`): the interval dial's `R` and `T` rows, rungs and stars, Super Search sizes, refusal toasts (`56e978d6bb`, `cad1a5fc1a`, `71b815278f`, `c4af555db9`) | `src/components/TickerBar/TBIntervalSelector.vue`, `src/utility/chart/range-chart.util.ts`, `src/composables/superSearch/providers/rangeSizes.ts`, `src/composables/superSearch/providers/tradeCountSizes.ts`, `src/constants/releases.constant.ts` | [symbol search and ticker bar](./symbol-search-and-ticker-bar.md) `int-range-charts` | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): with both flags on, `100R` drew 3,025 bars and `1000T` 1,901; the reload came back on `1h`. | `range-charts` and `tick-charts` are dark (`kiyo.flag-overrides` on a dev build); the reload needs a session that keeps its interval; small sizes need a signed-in account; the 4.64.0 launch window left in `72e93371a2` |
| Footprint and TPO, including the TPO outline display mode; TPO follows the chart's session with sessions on their city clocks (`b9cc632661`, `af3004b625`) | `src/composables/chart/chartTypePick.ts`, `src/components/dialogs/TimePriceOpportunityDialog.vue`, `src/indicators/controls/tpoSettingsTabs.ts`, `packages/wrun-chart-host/src/indicators/controls/tpo-session.util.ts` | [indicators](./indicators.md) `ind-legend` (the TPO session bullet); the rest unmapped (the Footprint panel's wall is `rp-walled`) | 2026-11-24, `8cd7ad448e`, a guest JWT: the chart type menu lists `tb-chart-type-option-tpo-btn`, and a guest's pick raised the sign-in card headed `Time Price Opportunity` (no overlay mounted; `chartTypePick.ts` walls Footprint the same way). Before that: 2026-11-12, `74ccd3cdcc`, a guest's programmatic TPO mounted 21 rows; the renamed prior-level badges (`Show pPOC` ...) are source only; before that partial, 2026-11-05 on `87a325f4ab`: a guest's programmatic TPO stored `tradingHour` `null` and its card listed `Chart session` first, then the New York, Tokyo and London sessions; the profile itself and the footprint not driven | `VOLUME_FOOTPRINT` (the Panels row raised it 2026-10-29), `TIME_PRICE_OPPORTUNITY` walls; the regular TPO now marks each profile's open and close block (`cb070d70a5`, `src/indicators/controls/tpo-open-close.util.ts`, Color tab `highlightOpen` / `highlightClose`); the footprint gained a Candle position setting (`candlePosition`, `bb06598aef`), a Mid stats row (`b496ab5650`) and a Row size auto that follows symbol and interval (`5055c750d6`), source; the TPO chart (`a79242edf5`, `2184793e3a`, engine `1329.84`/`.85`) is on for every signed-in account with no flag: picking `tpo` draws square blocks on a profile axis (`settings.__tpoChart`); not driven, it needs a sign-in |
| The Tape (one tape for every market, with its docked Liquidations and a Heatmap view; the Trades and Liquidations panel is retired, `ad67d47c62`); market, volume and liquidity stats | `src/components/trades/Trades.vue`, `src/components/trades/CryptoTapePanel.vue`, `src/components/trades/TapeLiquidations.vue`, `src/components/trades/TapeSoundSettings.vue`, `src/utility/panels/trade-liquidations-to-tape.util.ts`, `src/components/tradingVolume/Stats.vue`, `src/components/trades/TapeGroupRows.vue`, `src/components/trades/TapeTradeCard.vue` | [panels](./right-side-panels.md) `rp-tape`, `rp-stats` | 2026-12-18, `e807755591`, a no-session lane through Aside (backend unreachable): `tb-tape-toggle-btn` opened `Tape` on COINBASE BTC-USD (`crypto-tape-panel`, `tape-group-row`, the docked `tape-liquidations`). Before that: 2026-11-21, `92f4a841ef`, a guest JWT: BINANCE.F ETHUSDT from the `panels:Tape` palette row: `1s` groups with `Bought · Sold` and `Largest`, the docked Liquidations printing. Before that: 2026-11-17, `60b7e6b190`, a fresh Tape on COINBASE BTC-USD opened grouped by `1s` (`tape-group-by-1s-btn` pressed, 120 `tape-group-row`) and `Tape settings` had no preset row and no `Custom` badge (`24a1b4b7d6`); before that 2026-11-16, `6bfc742bc8`, on BINANCE.F ETHUSDT the one grid (`4572edeb1a`: `stock-tape-columns` `TIME PRICE SIZE`, rows with no `title` and a pointer cursor), `tape-group-by-1m-btn` (120 `tape-group-row`, one `data-forming`, the group card `+$561.9K net 02:54 to 02:55`) and back to `tape-group-by-each-btn`, then a hovered print's `tape-trade-card` (`Bought 0.127 ETH at 1,822.02`) and the hold chip `47 new` (`e1d1eed6a1`); before that 2026-11-13, `963af59de1`, on COINBASE BTC-USD the dock read `tape-liquidations-unavailable` `No liquidation feed for these markets`, on BINANCE.F SOLUSDT it printed rows, and CRYPTOCAP TOTAL showed `tape-no-trade-feed` `No trades for this market`; before that 2026-11-12, `74ccd3cdcc`, the Tape from the palette's `tape-section:liquidations` row on BINANCE.F ETHUSDT with `tape-liquidations` docked; before that 2026-11-10, `c2c02b7b42`, `crypto-tape-panel` printing on BINANCE.F SOLUSDT with the docked Liquidations; before that 2026-11-09, `32dd0c6354`, `crypto-tape-panel` on COINBASE BTC-USD (`75,849.8▼`) with `tape-liquidations`, no `tape-delay-notice`; before that 2026-11-07, `dced88e06a`, `crypto-tape-panel` on COINBASE BTC-USD (`75,755.95▼`) with `tape-liquidations`, no `tape-delay-notice`; before that 2026-11-06, `8bcd72f8f5`, the Tape printing on COINBASE BTC-USD (`75,891.40`) with `Liquidations` (`No liquidations today`); before that 2026-11-05, `87a325f4ab`, on BINANCE.F ETHUSDT (`2,418.50▲`) with `tape-liquidations`; 2026-11-03: the markets menu's `tape-markets-follow-btn`; the stats panels opened | the sound control (`tape-sound-*`, `ba8e2cc280`) was not in a guest's panel DOM; the old `CEXTradesStream` is the fallback for CME, OPRA, formulas, on-chain pools and a US stock whose tape lookup failed (driven 2026-11-06: an unrouted stocks gate showed `AAPL/USD`, `No trades match filters`); the crypto Tape uses the `stock-tape-row*` testids too; the whole family sits on `Waiting for …` during a gateway outage; since `754f3871c0` a spot venue carries no liquidation feed, so the 2026-11-06 `No liquidations today` on COINBASE BTC-USD now reads `No liquidation feed for these markets`, and a market that publishes no trades (an index, a quote perp, an economic series, a US stock whose tape lookup failed) shows `tape-no-trade-feed` instead of the old `No trades match filters`; a Tape saved before `24a1b4b7d6` moves once to the one look and `1s` (source, not driven) |
| News feed and synoptic streams; the header's Sort menu and Customize (`0d62414892`) | `src/components/topic-feed/TopicFeedPanel.vue` (`topic-feed-sort-btn`) | unmapped (the wall is `rp-walled`) | live verification pending | `NEWS` wall (driven 2026-11-03); flags `feeds`, `synoptic-streams`; Synoptic posts can be pinned on a chart, chosen per chart (`eb8c278a1d`) |
| Add a paid Live Series feed from the indicator detail panel, buy it, see publisher-tier prices (`3d003b1c67`) | `src/components/dialogs/indicator-dialog-v2/IndicatorDetailPanel.vue`, `src/components/dialogs/marketplace/EmbeddedCheckoutDialog.vue`, `src/services/feeds.service.ts`, `src/utility/chart/feed-catalog.util.ts` | unmapped | live verification pending | flag `feeds`; adding walls a guest on `INDICATORS`; buying needs a signed-in session |
| A kick dialog names the session that took over, with its device label (`b97be8f4b6`) | `src/components/dialogs/SessionKickedDialog.vue`, `src/components/dialogs/SessionTakeoverDetails.vue`, `src/composables/live/useSessionTakeover.ts` | unmapped | live verification pending | a second session on the same account; a guest gets no superseded frame; since `d8bfe2ffae` every gateway dial carries a tab tag (`kiyo:tab-id`), a plan-limit kick reads `Too many tabs open` or names the device cap, and its buttons claim the seat for the person (`claim=user`, 120 s; source) |
| The Calendars panel (the Events panel renamed): Economic, Earnings, Dividends and IPOs tabs with search, filters and a week strip, and four Super Search rows that open it on a tab; the old Earnings panel and its seat are gone (`4688168592`); the chart event lane | `src/components/calendars/CalendarsPanel.vue`, `src/composables/superSearch/providers/panels.ts`, `src/components/chart/ChartEventLane.vue` | [panels](./right-side-panels.md) `rp-calendars` | live verification pending | a signed-in session and the dark `calendars-panel` flag (`b28f92ec26`; `kiyo.flag-overrides`, dev build or internal role); flag off, the Events and Earnings panels are back with their seats and Super Search rows and the four calendar rows are absent (source, 2026-12-11, `61e5181b22`); a guest is offered none of them |
| Tweet callers bar | `src/components/tweet-callers/TweetCallerBar.vue` | unmapped | live verification pending | `TWEET_CALLERS` wall |
| Journal | `src/components/journal/JournalLayout.vue` | [panels](./right-side-panels.md) `rp-journal` | 2026-11-12, `74ccd3cdcc`, opens with no wall; before that 2026-11-10, `c2c02b7b42`, opens with no wall; before that 2026-11-09, `32dd0c6354`, opens with no wall; before that 2026-11-07, `dced88e06a`, opens with no wall; before that 2026-11-05, `87a325f4ab`, opens with no wall; before that 2026-11-03, `215896e614`, opens with no wall | writes are gated on a guest session (source); entries need an account |
| Hyperliquid account dock, trade rail and order ticket; the Balances tab as one list of holdings by account, named wallets and moving funds between them (`47525136bd`, `b0d7a91522`) | `src/components/hyperliquid/trade/HLTradeTicketPanel.vue`, `src/components/hyperliquid/account-panel/HLAccountDock.vue`, `src/components/hyperliquid/account-panel/HLBalancesTab.vue`, `src/components/dialogs/HLTransferSheet.vue`, `src/components/trading-hub/AccountMenu.vue` | unmapped (the desktop map covers the shell's wallet handoff) | live verification pending | flag `ems-hyperliquid`; a funded testnet wallet; the account menu now reaches HIP-3 (`40a1989b6e`) and is signed-in only; each TP/SL leg shows its estimated p&l on every venue (`9c4f8d1354`, `src/utility/trading/leg-pnl.util.ts`) and the desktop positions strip hides from its X or the bottom bar (`42e5d7bb2d`, `src/components/footer/FooterPositionsToggle.vue`); the Transfer sheet reads both wallets and hides on a unified account, and View-as follows the chart in the account drawer (`49461bebcd`, `491a767b82`, `b5b985d075`, `65d202b563`); an order can be sized by the money at risk (`55c4201ad7`), a TP/SL leg keeps both sides through a unit change (`cef3a12dfd`), and the trade rail and positions strip hold through a grid focus move (`8f305434df`; source) |
| Trading hub, CEX connect, paper trading and new venues | `src/components/trading-hub/TradingHubDialog.vue`, `src/components/dialogs/CexConnectDialog.vue`, `src/components/cex/link/`, `src/utility/cex/paper/paper-flag.util.ts` | unmapped | live verification pending | a signed-in session for the hub and Variational (`trading-hub` and `variational-markets` graduated in `b1f10f1e3b`; Variational is a signed-in venue like Bitget, and Bitget shows no order book, `b257a0d691`); flags `paper-trading` and `lighter-execution`; paper trading also needs a signed-in user; paper now runs on Binance futures, Bybit and Hyperliquid perp charts with funding and a server-synced book (`96c64ceeb2`, `9051480dae`, `c30e9afe1c`, source); CME futures order entry with live-quote paper fills and fill markers (`d0017347a8`, `eb57b298b1`); a paper trade made on another device shows `Paper updated from your other device` on a visible tab (`523a3320ac`), a paper setting set back to its old value stays the person's (`e97a215bf0`, `cec90666e5`), a paper pane's order uses the pane's account and row actions refuse a pane that is not shown (`f3a32a802f`, `ba1d856cf3`): source, signed-in; since `b8883ae27a` a venue the browser cannot read says `Couldn't reach {venue} from this browser` and a server error `{venue} is having trouble right now`, and since `47a63bbfa2` the broker page names each broker's let-go (`ninjatrader-connect-remove` `Remove link`) (source, 2026-12-11) |
| Trading Volume page | `src/components/trading-hub/VolumePage.vue`, `src/composables/tradingVolume/useTradingVolume.ts` | unmapped | live verification pending | flag `TradingVolume` (dark in production) |
| Memecoin compact board, token overview and onchain swap; the Pulse page is removed and `/chart/pulse` lands on the chart (`8393f7bc43`) | `src/components/pulse/PulseCompactBoard.vue`, `src/components/tokenOverview/TokenOverviewPanel.vue` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-memecoins` (the removal and the compact board); the rest unmapped | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): only `/chart/pulse` landing on `/chart/`. Before that: live verification pending | a signed-in session |
| Marketplace store, purchases and seller hub; publish, key, price and manage a feed from the Sell tab (`182e34b3d0`) | `src/components/marketplace/MarketplaceStoreLayout.vue`, `src/components/marketplace/sellerHub/feeds/SellerHubFeeds.vue`, `src/services/feeds-publish.service.ts` | unmapped | live verification pending | signed-in route; the feed screens need flag `feeds` and a seller session; the creator docs link is the public guide (`9c8e4fb26f`); a paused Indicator relists at a new price, and registry refusals are worded (`45873d66d2`, source) |
| Sharing hub and the My access page | `src/components/sharing/SharingHost.vue`, `src/pages/MyAccessPage.vue` | unmapped | live verification pending | flags `sharing-hub`, `my-access`; signed-in route |
| Kata AI assistant | `src/components/kata/KataPanel.vue` | unmapped | live verification pending | `KATA` wall |
| Ask: plan cards and apply; reading each part of a request in any language and the common questions (`88a347d270`, `217811fe2c`) | `src/ask/execute/plan.ts`, `src/ask/pick/` (`8826196f40`: Jev picks the do lane from the feature registry; `decide/route.ts` and `decide/parts.ts` are deleted), `src/ask/extract/language.ts`, `src/composables/superSearch/useSuperSearch.ts` | unmapped | live verification pending | a signed-in session (a guest gets no plan card, driven 2026-10-28, and no starters, 2026-11-02); a how-to question now gets the Apply card and fragments get command chips (`e21fa5b62c`), both on the signed-in Ask lane; zoom-reset and go-to-date are Ask-only verbs (`e973f00e50`); a waiting plan card's slot opens its picker (`super-search-ask-plan-door-btn`, `5bb97da880`) and an on or off slot offers `On` and `Off` chips (`00a00cf67a`); signed-in only (source) |
| Community chat and DMs | `src/components/chat/CommunityChat.vue` | unmapped (the wall is `rp-walled`) | live verification pending | `COMMUNITY_CHAT` wall (driven 2026-11-03) |
| Go live, streams and spectating | `src/components/collab/GoLiveButton.vue`, `src/pages/LiveStreams.vue` | unmapped | live verification pending | `GO_LIVE`, `FOLLOWING`; signed-in routes |
| Author profiles and people search | `src/pages/AuthorProfile.vue`, `src/composables/superSearch/providers/people.ts` | unmapped | live verification pending | `AUTHOR_PROFILE`; people search needs a signed-in session and flag `people-search` |
| Board (Academy) | `src/pages/academy/AcademyPage.vue` | [Super Search](./super-search-and-settings.md) `ss-social` | partial, 2026-12-01, `336a641123`, a no-session lane under the override: `/chart/home?lens=clans` routed to `Academy` | since `0654a60cb7` the flag is `om-social-network` (`om-board` retired) and the page is `/chart/home`; the feed needs a session and the backend |
| Chart clips: record a voiced clip (a video of the pane with a chart snapshot since `54331e6699`), post it to the Board, replay it | `src/components/clips/ClipRecordButton.vue`, `src/clips/recorder/useClipRecorder.ts`, `src/components/academy/AcademyAttachmentCard.vue`, `src/composables/academy/useChartClipsFlag.ts` | unmapped | live verification pending | flags `om-board` AND `chart-clips` (`02c3fa9c01`; `om-social-network` AND `chart-clips` since `0654a60cb7`, the wall now `/chart/home/clips`) and a server flag; signed-in; no clip button for a guest (2026-10-28, 2026-11-02); since `6b7ef2cd2a` a clip replays the author's surfaces, typed text, clicks and keys, with no voice holds; phase 6 (`d5d9e33713`) adds the Board's clip wall (`/board/clips`, `clips/:id`, `setup/:key`, `c/:slug`; a guest open of `/chart/board/clips` landed on `/chart/`, driven 2026-11-02) and the gesture, hand and camera fixes (`ec8e001d2d`, `479b782d5c`, `f63becdf6a`, `79b1c41da2`, `f6e068a812`); since `501a37fc9c` a recording whose private lines cannot be hidden is refused or discarded (`src/clips/recorder/clip-privacy.ts`, source) |
| A clip's public page: the clip as a video (`54331e6699`), title, author, market and Copy link; a private or unknown clip says so | `src/pages/ClipGuestPage.vue`, `src/components/clips/ClipVideoPlayer.vue`, `src/services/academy-guest.service.ts`, `src/router/routes.ts` (`ClipGuest`, `authorized: false`) | [clip guest page](./clip-guest-page.md) `clip-private` | 2026-12-18, `e807755591`, a no-session lane through Aside (backend unreachable): `/chart/clip/not-a-real-id` read `This clip is not public` and `Open the chart`. Before that: 2026-11-29, `ae816e402e`, a no-session lane: `/chart/clip/nightly-nonexistent-id` read `This clip is not public` and `Open the chart`. Before that: 2026-11-24, `8cd7ad448e`, a guest JWT: `/chart/clip/nightly-probe-20261124` showed `clip-guest-private` (`This clip is not public`, `Open the chart`). Before that: 2026-11-21, `92f4a841ef`, a guest JWT: `/chart/clip/nightly-probe-20261121` showed `clip-guest-private` (`This clip is not public`, `Open the chart`). Before that: 2026-11-13, `963af59de1`, `/chart/clip/zzz` private state, and the home link back to candles; before that 2026-11-12, `74ccd3cdcc`, `/chart/clip/zzz` private state and the home link; before that 2026-11-10, `c2c02b7b42`, `/chart/clip/zzz` private state, the home link back to 250 bars; before that 2026-11-09, `32dd0c6354`, `/chart/clip/zzz` private state with `clip-guest-home-link` back to the chart; before that 2026-11-08, `943281a2eb`, `/chart/clip/zzz` private state with `clip-guest-home-link`; before that 2026-11-07, `dced88e06a`, `/chart/clip/zzz` private state and its home link back to the chart; before that 2026-11-05, `87a325f4ab`, `/chart/clip/zzz` private state, no `clip-video-player`, no wall; before that 2026-11-04, `8436920004`, `/chart/clip/zzz` rendered `clip-guest-page` with `clip-guest-private` and `clip-guest-home-link`, no wall | a published clip id for the player; Take over, Open the chart and Reply go to `/auth?redirect=/board/clips/<id>`; since `f4bb7f889b` the private state adds `clip-guest-private-detail` and a failed read is `clip-guest-failed` (source, 2026-12-10); a signed-in viewer with Home and `chart-clips` on is moved to the Board before the page paints, and the doors render only while signed out |
| A stuck data socket heals itself, and the connection chip offers Reconnect and Reload (`e2967128e2`) | `src/components/common/ConnectionStatusChip.vue`, `src/composables/live/useConnectionLatency.ts`, `src/utility/v2/socket-storm-census.util.ts` | [boot](./chart-boot-and-data-plane.md) Gotchas | 2026-11-05, `87a325f4ab`: on desktop the yellow `connection-strip` (`offline`, `back`, and `long` with `connection-strip-reload` during a real gateway loss); the chip stayed absent; before that live verification pending; the chip's absence on a healthy lane driven 2026-11-04 | since `734d51a814` one glyph per state (`data-glyph`, `conn-chip--<tone>`) and a slow start reads `Slow network`; since `7728b5fcf6` a method storm is counted at the wire, 150 in 30 s (source); a degraded socket (`reconnectEligible`: status `reconnecting`, the candle socket not open, an establish timeout or failure); the 2026-11-01 gateway outage is the state that shows it; since `0c4e1493f7` the chip also reads `Slow network` (`slowNetwork`) while the data worker is slow, suppresses Reconnect while it is stalled or replacing, and offers Reload when it is exhausted (source) |
| The top-bar Layouts menu keeps its rows where they first draw (`f4c9e56e82`) | `src/components/GlobalNav/layouts/LayoutsMenu.vue` | unmapped | live verification pending | handles `layouts-menu-{recent-held,open-tab,layout,search,grid,pinned,close-<id>,keep-<id>-btn,scratch}` (source); saved layouts need a signed-in session |
| Screenshot and chart-data export; symbol watermark | `src/components/dialogs/ScreenshotDialog.vue`, `src/components/dialogs/ExportChartDataDialog.vue`, `src/components/chart/SymbolWatermarkHost.vue` | unmapped (the guest wall is `guest-wall`) | live verification pending | `SCREENSHOT` wall (driven 2026-10-29); since `d4a385ff9d` a Playwright lane counts as a screenshot renderer only with `__omScreenshotRenderer` planted, so `?screenshot=1` there gets the free-tier clamp; since `96282b0cfd` a picture is taken in place without freezing the page (`src/utility/screenshot/in-place-capture.util.ts`; the off-by-default `screenshot-legacy-capture` flag keeps the old path): source, the dialog is walled for a guest; since `1abaabad8d` a picture names who sees it, and `cc10dab607` and `b2dfd0bbf1` keep its temporary changes off the live chart (source, the dialog is walled) |
| Simple mode, light charts and Layers | `src/composables/chart/useSimpleMode.ts`, `src/store/layers.ts` | unmapped | live verification pending | `SIMPLE_MODE`; flag `layers` |
| Strategy tester | `src/components/strategy-tester/StrategyTesterPanel.vue` | unmapped | live verification pending | gate not checked; a grain contract counts in dollars per point and the 6A, 6S and 6N rows exist (`2aef004e09`), source; a trades section of three rows or fewer draws whole in a short tab (`2182a32fd4`, `strategy-trades-section-{closed,open,pending}`), source |
| History cap and Manage history | `src/utility/chart/history-cap.util.ts`, `src/components/dialogs/ManageHistoryDialog.vue` | [chart boot](./chart-boot-and-data-plane.md) `boot-go-to-date` | 2026-11-16, `6bfc742bc8`, Go to date `2020/01/05` on BTC-USD 1m kept the dialog open with `1m charts go back to Nov 5, 17:24. Pick a later date, or use a larger interval for older dates.` (`cc34a9b534`) | Manage history behind the `CHART_HISTORY` wall; the greyed calendar days not read; the history fetch refuses bounds that are not numbers (`aafd636567`, source) |
| Partner landings (the beta invite page is removed, `60dffb026f`) | `src/pages/Partners.vue` | unmapped | live verification pending | a partner referral |
| Script registry SSO handoff | `src/pages/RegistrySso.vue`, `src/environment/registry-origins.ts` | unmapped | live verification pending | a signed-in session; since `2774da19e9` `/registry-sso?challenge=&registry=<origin>` returns the ticket to the registry that asked, only when that exact origin is on the allow-list, else to the default registry (source, 2026-12-09) |
| App commands as Super Search rows (hide candles, swap candle colours ...) | `src/composables/superSearch/providers/askCommands.ts`, `src/ask/commands/catalog.ts`, `src/ask/commands/rows/chart.ts` | [Super Search](./super-search-and-settings.md) `ss-ask-commands` | 2026-11-03, `215896e614`, `candles-visible:off` then `:on` for a guest (`metadata[0].isHidden` true then false) | each row's own `available()`; `alert lines` lists nothing for a guest |
| Package share links: `?indicator=` and a chartless `?wrunRef=` | `src/router/guards/wrun-ref-root-link.guard.ts`, `src/utility/sharing/indicator-share-link.util.ts` | [indicators](./indicators.md) `ind-share-link` | 2026-11-02, `a4488341f6`, `?wrunRef=@om-core/trend-candles` stripped from the URL, the `indicators` wall, the package stashed in `sessionStorage` | the dialog opening on the package needs a signed-in session |
| Open Interest Profile Net and Split display modes | `src/indicators/controls/MetricProfileSettings.vue`, `src/utility/chart/metric-profile.util.ts` | [indicators](./indicators.md) `ind-legend` | 2026-10-28, `29c9cda0a2`, the `Display mode` field (`Net`) on a programmatic mount | `Split` not opened; a dialog-path add needs a signed-in session |
| The symbol search leaves an input-method composition alone | `src/utility/dom/ime-composition.util.ts`, `src/components/symbolSelection/SymbolSelectionDialog.vue` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-ime` | 2026-11-01, `120d5d5d32`, synthetic composition events; a composing `Escape` with `code` set keeps the dialog open, `compositionend` uppercases to `ETH`, a plain `Escape` closes it | a real input method not driven; a synthetic composing `Escape` without `code` still closes the dialog (the filter skips an empty `code`) |
| Built-in options indicators open as window cells | `packages/wrun-chart-host/src/utility/chart/window-owner.leaf.ts`, `src/composables/chart/useIndicatorMenu.ts` | unmapped (a source note in [indicators](./indicators.md) Gotchas) | live verification pending | options data needs a signed-in session |
| Saved chart themes: delete from the theme row with Undo | `src/components/dialogs/ChartThemeRow.vue`, `src/store/my-themes.ts` | unmapped | live verification pending | a saved theme, probably account-only (source not read far enough) |
| Trade prediction markets through a Polymarket lane; create the deposit wallet, approve trading on it and fund it from a sheet (`b27526f353`, `4ea9f85b26`, `ae9e5ae7a6`) | `src/composables/superSearch/providers/polymarket.ts`, `src/components/dialogs/PolymarketConnectDialog.vue`, `src/components/polymarket/link/PmLinkFundBlock.vue`, `src/components/polymarket/trade/PredictionTicketPanel.vue`, `src/components/polymarket/account/PredictionAccountPanel.vue`, `src/utility/polymarket/pm-venue-gate.util.ts` | unmapped | live verification pending; no `Link Polymarket` row for a guest (2026-10-28, again 2026-11-18 on `cff04f9a01`: `polymarket` listed only `symbols:open-search-btn`); a guest can chart Polymarket events through the Predict tab (`sym-predict`, 2026-11-01) | a signed-in session (the `polymarket-execution` flag graduated, `b1f10f1e3b`); a linked Polymarket account; since `004429d11c` a user links with a wallet and trades through a session key, `10c9c26834` redeems a resolved market from Positions, `95330816c9` makes market orders one field; `7fe104cb52` withdraws pUSD from the deposit wallet in-app (`src/components/dialogs/PmWithdrawSheet.vue`, `dialogStore.pmWithdrawSheet`) and `c9554d855d` makes the deposit address the copy control in one funding card |
| "What should we build next" feedback banner | `src/components/banners/BuildNextBanner.vue`, `src/utility/feedback/prompted-question-schedule.util.ts` | unmapped | live verification pending; absent for a guest (2026-10-28) | a signed-in account past its signup day, then the prompt schedule; source 2026-12-08 (`03941a3271`): the card adds `This goes to our team, not to an AI.` (`reach-out-build-next-note`) and `Need help with the app? Ask here` (`reach-out-build-next-ask-btn`), which opens Super Search and keeps the draft; Reach out shows the card only to a signed-in user |
| Undo and redo chart changes from the footer: symbol switches and compares, interval, chart type, chart settings, session, price scale and the Volume row, each step named in the button | `src/components/footer/FooterUndoRedo.vue`, `src/composables/chart/useUndoRedoControls.ts`, `src/store/undo-redo.ts`, `src/store/undo-redo-swap.ts`, `src/utility/undo/undo-step-label.ts` | [ticker bar](./symbol-search-and-ticker-bar.md) `tb-undo` | 2026-11-12, `74ccd3cdcc`, source only: a Move chart in a layout keeps both charts' undo history (`6522ff8396`); before that 2026-11-07, `dced88e06a`: `Undo Change symbol` back from the option and from AAPL, `Undo Change interval`; before that 2026-11-05, `87a325f4ab`: `Undo Change symbol` back from the option put and from EUR/USD, `Redo Change symbol` forward again; before that 2026-11-04, `8436920004`: `Undo Change symbol` back from the option put to COINBASE BTC-USD and `Undo Change interval` back to `1h`; `Undo Change chart type` 2026-11-03 | none for a guest (`Footer.vue` mounts the pair with no gate); chart settings, session, price scale, Volume, `drawingsLocked` and `drawingsHidden` steps not driven; the phone drawing bar has its own pair (`a7cc3ed7e6`) |
| Moving average ribbon built-in; since `d017530f30` an EMA line holds its value when older history loads | `src/indicators/controls/ma-ribbon/index.ts`, `src/indicators/controls/ma-ribbon/MaRibbonSettings.vue`, `src/indicators/controls/ma-ribbon/ma-ribbon-head.util.ts` | [indicators](./indicators.md) `ind-add` | 2026-11-29, `ae816e402e`, a no-session lane: on BINANCE.F BTCUSDT 4h a mount with EMA 200 on held `70776.44440823681` at a fixed bar while history grew from 466 to 1966 bars (`d017530f30`); the first row carried an EMA value where SMA 200 was `null`. Before that: 2026-11-03, `215896e614`, a programmatic `MA_RIBBON` mount read in the legend; the four SMA lines 2026-11-01 | a dialog-path add needs a signed-in session |
| Merge an off-chart pane into another (open to every plan since `ee80751357`; the Plus prompt is gone) | `packages/wrun-chart-host/src/constants/feature-limits.constants.ts` (`paneMerge`), `src/utility/chart/pane-merge.util.ts`, `src/instances/titan-charts.ts` | [indicators](./indicators.md) Gotchas | the wall only, 2026-11-04 on `8436920004`: a guest's `legends.mergePaneBtn` click on the Agg. Funding Rate pane raised `indicators`, no Plus text | a signed-in session for the target picker and the merge (`settings.hostPaneId`) |
| A spot pane refuses Open Interest, Funding Rate and Liquidations and says which data it lacks (`cdfa9c212d`) | `src/store/chart.ts` (`RESTRICTED_MODES` spot row, `handleIndexModeErrorMessage`), `src/constants/tradfi.constants.ts` (`SPOT_BLOCKED_INDICATORS`), `src/utility/exchange/derivative-venue.leaf.ts` | [indicators](./indicators.md) Gotchas | 2026-11-21, `92f4a841ef`, a guest JWT: on COINBASE BTC-USD the picker greyed Open Interest, Open Interest Profile and Net Longs & Shorts with `Needs open interest data, which this market doesn't have` and a disabled `Add`; a programmatic add was refused with the same toast; a pane mounted on BINANCE.F BTCUSDT was swept on the switch to spot (`isHidden` and `isPaneHidden` `true`) and shown again on the switch back. Before that: partial, 2026-11-04 on `8436920004`: a guest's programmatic mounts on COINBASE BTC-USD went gated hidden, but the engine message read `No data in range` / `Slow network` and no `Needs … data` text showed (possible product gap) | `03845577ee` adds a `SPOT` mode read by the picker, the add gate, the switch sweep and the fetch gate, and fixes the 2026-11-19 possible gap; not driven: Funding Rate and Liquidations rows, a restore on a saved spot chart, and a swept row removed and put back by Undo (`eceb795bf5`). Earlier: the dialog-path add needs a signed-in session; the aggregated and sector versions stay allowed (Agg. Open Interest drew); possible product gap 2026-11-19 on `413f86e5af`: a spot-gated `OPEN_INTEREST_POSITIONS` kept `overlayGates` `["mode"]` and no pane after a switch to BINANCE.F BTCUSDT while its row read `isHidden` `false` (see the indicators guide's Gotchas) |
| Move an indicator between the price pane and its own pane (`66450484c2`, `fbb32ff5c2`: VWAP and the MA ribbon, from the legend menu or the chart right-click menu) | `src/composables/chart/useIndicatorMenu.ts`, `src/components/chart/IndicatorMenu.vue`, `src/components/chart/ChartContextMenu.vue` | [indicators](./indicators.md) Gotchas | the wall only, 2026-11-02 on `a4488341f6`: `indicator-menu-pane-move` (`Move to new pane`) in the legend's `indicator-menu` raised the `indicators` wall and the ribbon stayed `onchart` | `promptGuestLogin(FeatureId.INDICATORS)` guards the move; on 2026-11-03 the pin move (`Move to price pane` on the Bitcoin Dominance pane) raised the same wall; a signed-in session, then the overlay's `type` and the Objects panel's `PANE n` badge as proof |
| A late indicator read says why in its legend row, with a counter and Retry | `src/utility/chart/indicator-status-chips.util.ts`, `src/utility/chart/legend-chip-label.util.ts` | [indicators](./indicators.md) `ind-legend` | live verification pending | needs a stalled read (5 s with evidence, 15 s without); no deterministic guest trigger found |
| A stale cached frame paints dimmed at its true time until the fresh rows land | `src/utility/chart/cached-paint-dim.util.ts`, `src/components/chart/ChartArea.vue` | [boot](./chart-boot-and-data-plane.md) `boot-candles` | live verification pending | a cached tail more than 3 bars old (`PAINT_WALL_AGE_BARS`); handles `cached-paint-veil`, `cached-paint-updating-chip`; since `3a9d439865` the settle dim borrows the same veil (`data-settle-dim`); since `13a73ab4fb` it has no chip of its own and carries `data-settle-line` (its own row) |
| kScript retired (`722911b50f`, `d7500721fc`, `4f7be7723c`): a kScript document opens nowhere (a 3 s toast at every door); a saved retired row leaves the chart at restore; a lossy twin conversion toasts a settings reset | `src/components/scriptEditor/shell/KScriptWorkspace.vue`, `src/store/editor-shell.ts`, `src/utility/chart/kscript-retired-rows.util.ts`, `src/components/chart/KscriptSunsetNotice.vue`, `src/utility/chart/kscript-sunset.util.ts` | [editor](./script-editor-and-kscript.md) Gotchas | live verification pending; the old chip, toast, card and frozen-bar handles confirmed absent 2026-11-02 on `a4488341f6` | a signed-in session with a saved kScript document; the read-only viewer and the frozen bar are deleted too (`4f7be7723c`); there is no date, mode or flag any more |
| US stocks consolidated tape: open to guests since `bda0563ab1` on the delayed lane, and every session's since `06e62c10c2` graduated `us-equities-full`; one search row per stock and the bare ticker (`a743605d03`, `8bcf77ee46`), no seconds intervals (`8465b1e6fb`), the feed chip, the go-live card on a delayed stock (`stock-go-live-card`, `e1f0b7f6ec`), the stock Tape (`Time and sales` with an exchange pick kept per pane, `4d47a06e31`) with Dark pool and Option flow sections that resize (`3e017f5fb8`), row cards (`13df67d37c`, `8ee5f2ea3c`) and a Heatmap view; dark pool prints on the chart (`daf25b86f0`), since `c106437eb7` and `841ea60455` an eye-only `Dark pool prints` legend row the open Dark pool section mounts on the chart the Tape follows (`useDarkPoolChartLayer.ts`; the eye writes `darkPoolOnChart`; collapse, Heatmap or Dark pool off removes it); its `4.53.0` launch window is gone (`72e93371a2`) | `src/components/chart/StockFeedChip.vue`, `src/components/trades/StockTapePanel.vue`, `src/components/trades/StockTapeDarkPool.vue`, `src/components/trades/TapeRowCard.vue`, `src/components/trades/TapeDockResizeHandle.vue`, `src/components/trades/StockTapeHeatmap.vue` | [panels](./right-side-panels.md) `rp-stock-tape`; [symbol search](./symbol-search-and-ticker-bar.md) `sym-stock`; [Super Search](./super-search-and-settings.md) `set-notes` | partial, 2026-11-18 on `cff04f9a01`: `asset-row-NVDA\|4-btn` charted NVDA on Trades (252 bars) and opened the Tape on `NVDA/USD` over `No trades for this market` (the stocks gate unrouted); before that partial, 2026-11-13 on `963af59de1`: Enter on `asset-row-AAPL\|4-btn` charted AAPL on Trades (`stock-feed-chip` `Trades`); a click on the same row before its figures loaded charted BINANCE.F AAPLUSDT three times in three (product gap), and after they loaded charted AAPL; `/chart/?symbol=POLYGON:NVDA/USD&feed=trades` charted NVDA on Trades; before that partial, 2026-11-08 on `943281a2eb`: `asset-row-AAPL\|4-btn` charted AAPL, the merged feed chip read `Trades` with no timing span and no `Live ›` (stocks gate unrouted), and its menu listed `stock-feed-row-trades-all`, `stock-feed-addon-row` and the Price only group; before that, 2026-11-06 on `8bcd72f8f5`: the search row, the bare ticker, `stock-feed-chip`, the interval menu, the spotlight, and the stock Tape's chrome with the stocks gate routed (`stock-tape-delay-line`, `stock-tape-venue-selector-btn`, `stock-tape-dark-pool`, `stock-tape-option-flow`, both resize handles) | live verification pending for prints, the venue pick, the row cards, a resize, the Heatmap view and the on-chart dark pool lane: the operator's `.env.local` routes no stocks gate, and with `.env.sample`'s gate routed the gate answered nothing for this guest (`StreamMarkets timed out`) and the AAPL chart stalled; the go-live card, the feed switch and the purchase need a signed-in session; since `f8eff0c288` and `688e9254cc` the chip and the delay tag are one control (`stock-feed-chip-delay`, `stock-feed-chip-realtime`, Go live as `Live ›`); since `183e61b6ee` the dark pool prints row has a settings box (`Smallest print`, `Smallest flag`; source); since `445f656ade` the POLYGON vendor code is never printed as a venue: AAPL's head reads `EQUITIES · TRADES · ALL US EXCHANGES` (driven 2026-11-09); since `04f374a678` the dark pool layer stays on a full chart (source); finished dark pool days from 2026-11-16 on are read whole from a 90 day store, and the template reads about 90 days back (`0f4d73a0da`), source |
| CME and Rithmic futures order entry; Rithmic order routing from the chart; the account panel's Fills tab and windowed Orders and Fills tables (`1c88224eff`) | `src/components/hyperliquid/trade/HLTradeTicketPanel.vue`, `src/components/hyperliquid/account-panel/HLAccountPanel.vue`, `src/components/futures/phone/`, `src/store/rithmic-trading.ts`, `src/composables/superSearch/providers/rithmic.ts` | unmapped | live verification pending | flags `futures-trading`, `futures-byof-chart` and `futures-byof-history` together; Rithmic is dark (`aaf4fec58c`); a signed-in session and a venue account; `2a4ccfcefa` adds Rithmic ticket actions, a trailing stop, a Balances tab, a reconnect line and a sign-in sheet (`src/components/dialogs/RithmicConnectDialog.vue`), plus a futures order-confirmation setting and its palette row (`trade:futures-order-confirm`); one-press Rithmic trading with opt-in confirmations, Stay connected (on by default, kept 7 days), one Web Lock per Rithmic login (`1620e44838`, `c8bda7a3b8`, `f01364a6a7`, `12f71dc90b`); the `4.52.0` launch window is gone (`72e93371a2`); since `ffd247abed` a refused Rithmic login offers Message support and the Rithmic-login step comes first, and Stay connected Off holds across tabs (`b61a49a6f9`, `e15a04361f`, source); Rithmic and NinjaTrader ride the shared trading framework (`e598299222`; nothing reads the `broker-venue-lane-*` flags since `f1df78862f`, which also deleted the futures-only desktop screens, `rp-futures-phone`; source, 2026-12-28); since `72b80f37c7` the confirm switches are one `Ask before sending` set for every account (`trade:confirm-{order,change,cancel,position}`; `trade:futures-order-confirm` is gone), Rithmic positions show live open P&L and a Reverse on the broker line (`a249870926`), and the connect dialog's help opens itself after a refused sign-in (`08c7f63bff`) (source) |
| CME user-authored chart studies (browser only) | `packages/wrun-chart-host/src/utility/chart/cme-user-scripts-gate.util.ts`, `src/utility/chart/cme-user-scripts-entitlement.util.ts` | unmapped (the CME twin of the OPRA row) | live verification pending | the `cme-user-scripts` flag is retired (`c3c9f29e30`, source 2026-12-19): a CME entitlement and a signed-in session; a guest stays walled |
| Sign-in return flags are spent from the address; `?twofa=true` opens the authenticator-code step (`dd6c6f4161`, `0a0d1b8313`) | `src/router/guards/sign-in-return.guard.ts`, `src/router/routes.ts` | [Super Search](./super-search-and-settings.md) `auth-return` | 2026-11-05, `87a325f4ab`: `/chart/?twofa=true` left a clean address and showed `twofa-verify-code-input`; before that 2026-11-04, `8436920004`: `/chart/?twofa=true` left a clean address, one navigation entry and `isOAuthTwoFADialogOpen` true, now the 2FA panel (`twofa-verify-code-input`, one field); `?oauth=true` 2026-11-03 | finishing the OAuth or 2FA sign-in needs a real account; the two-tab reload loop it fixes was not driven |
| Show on chart: pick what your own trading draws on every venue (`66a5bcb680`) | `src/components/footer/FooterShowOnChart.vue`, `src/components/chart/show-on-chart/ShowOnChartPanel.vue`, `src/composables/chart/useOwnChartPanes.ts`, `src/composables/superSearch/providers/featureCommands.ts` | unmapped | live verification pending; absent for a guest (no `footer-show-on-chart-btn`, driven 2026-11-03) | an own account drawing on a pane (a Hyperliquid wallet, an exchange credential or paper account, or a Rithmic session); handles `show-on-chart-panel`, `show-on-chart-row-<kind>`, `show-on-chart-group-<id>-btn`, `show-on-chart-hide-all-btn`, `show-on-chart-labels-btn` (source) |
| A US stock's Options chain row under its feeds (`9a0149e404`) | `src/components/symbolSelection/component/StockFeedBlock.vue`, `src/components/symbolSelection/component/VenuePanel.vue`, `src/utility/symbol-selection/option-chain-gate.util.ts` | unmapped (a source note in [symbol search](./symbol-search-and-ticker-bar.md) Gotchas) | live verification pending | `isSignedInSession()` and flag `opra`; the row routes to the signed-in `OptionsChain` page; a guest gets no row (source) |
| Liquidation profiles drawn like the reference with cluster labels, and the liquidation heatmap's Running total (`b273fa04f1`) | `src/components/TickerBar/TBHeatmapPanel.vue` (`tb-heatmap-running-total-btn`) | unmapped | live verification pending | the button shows only for a liquidation heatmap and is disabled in the `heatmap` display mode (source); the heatmap popover's settings need a signed-in session |
| A delayed market wears one quiet `Delayed N min` tag in its legend, and no band covers the newest bars (`b3503ffaba`) | `src/components/chart/CmeDelayBadge.vue` (`cme-delay-badge`; `CmeDelayGhostBars.vue` and `cme-delay-ghost*` deleted) | unmapped | live verification pending | a delayed CME chart; on 2026-11-04 the guest's `CME` tab failed to list contracts, so no CME chart was reached; since `63c1fa257a` and `688e2ff054` (source) one label per screen on CME, the stocks tape and OPRA: stocks and OPRA say `Delayed 15 minutes` verbatim, CME rows `{mins}m`; a panel shows its own notice (`orderbook-delay-notice`, `orderbook-dom-delay-notice`, `orderbook-delta-delay-notice`, `tape-delay-notice`, `watchlist-delay-notice`, `alert-create-cme-delay-notice`) only when no chart on screen labels the plane; POLYGON AAPL on a guest lane with no stocks gate wore no label anywhere (2026-11-07); the card's `stock-feed-add-realtime-btn` (stocks) and `opra-delay-notice-line` (OPRA) are existing handles; on a US stock the feed chip carries the words since `f8eff0c288` and `cme-delay-badge` stays hidden; on 2026-11-08 AAPL on a lane with no stocks gate showed neither |
| A session profile's Session pick shows each session's hours on its own city's clock, with an Asia / London / New York split (`ad5f2d57d3`, `c0da940874`, `907a3d6364`); an intraday session profile defaults to Daily (`13acd4683c`) | `src/indicators/controls/session-volume-profile/session-profile-fields.ts`, `packages/wrun-chart-host/src/utility/chart/market-sessions.util.ts`, `src/utility/chart/custom-session-window.util.ts` | [indicators](./indicators.md) `ind-session-default` | partial, 2026-11-06 on `8bcd72f8f5`: a programmatic `SESSION_VOLUME_PROFILE` on BTC `15m` read `Session Daily` (`settings.session` `86400000`, `sessionType` `null`) | the city-clock list and the `Sessions` split (30m or less) not driven; the `1d` fallback to Targeted not driven; the dropdown has no testids, match by label; CME session picks name only CME trade dates |
| A market order's TP/SL draws on the chart before it is sent; legs that wait on their entry share its fate (`740b798d59`, `f93d35895e`) | `src/composables/hyperliquid/useHLTicketDraftLine.ts`, `src/store/hyperliquid-trading.ts` | unmapped | live verification pending | a signed-in trading account (the Hyperliquid row's prerequisites); since `a9333c994f` and `c7d4eccfac` a market order's exits measure from the price it fills at (ask for a buy, bid for a sell) and stay the typed distance from the live price, and the close and TP/SL sheets hold still under a ticking price (`a784f0cca8`; source) |
| A typed currency leads with its dollar pair; a typed metal or forex pair is listed at once (`105356d766`, `0b49c541a9`) | `src/utility/symbol-search-v2/forex-spot.util.ts`, `src/utility/symbol-search-v2/universe-quick-rows.util.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-forex` | 2026-11-05, `87a325f4ab`: `JPY` led `USD/JPY`, `eur` led `EUR/USD` (charted FX_OTC), the quick search's `XAUUSD` led its forex row within 1.5 s | none; the palette's own pair rows are their own row (`ss-forex`) |
| NinjaTrader as the futures lane's second broker: a Super Search `Link NinjaTrader` row, the Connections page reached by `ninjatrader` or `tradovate`, a connect sheet, two-broker tickets (`3dd3e5d0c3`) | `src/components/dialogs/NinjaTraderConnectDialog.vue`, `src/composables/superSearch/providers/ninjatrader.ts`, `src/composables/superSearch/providers/settings.ts`, `src/utility/futures/ninjatrader-flags.util.ts`, `src/store/ninjatrader-trading.ts` | [Super Search](./super-search-and-settings.md) Gotchas (the guest absence only) | the guest absence only, 2026-11-07 on `dced88e06a`: `ninjatrader` listed no row and the guest settings nav has no Connections page | live verification pending: the kill switches `futures-trading` and `futures-ninjatrader` (default ON for a signed-in session since `b1f10f1e3b` and `06e62c10c2`; web only, off in the desktop shell), the trading hub active on desktop, a signed-in session and a NinjaTrader account; the sheet's handles are `ninjatrader-connect-dialog` and `ninjatrader-connect-{username,submit,linked,queued,error}` (source); a NinjaTrader session feeds live candles where the CME tier is delayed (`2174c9b652`, `futures-ninjatrader-data`), close goes by contract id and a rate-limited link start says to wait (source); the hub card reads `Tradovate / NinjaTrader` and comes first (`1a7075d760`), the connect sheet says orders and fills are recorded (`b9b5a52a4d`), a kept session reopens on a page load (`9a47c58576`), order flow backfills from the session (`5cc83cbfea`, `c6b0306edf`) and its fills reach the trading ledger (`6209b99e81`, `4ec648284b`) (source); round 2026-11-18 (source): a NinjaTrader-fed pane draws its order book from the user's own session (`0e9f4dd5d1`, dark flag `futures-ninjatrader-depth`) and a ladder a broker session writes draws nothing from the delayed feed (`02d24c9541`, `orderbook-dom-source-line`); a bracket trails its stop and asks once under a change dialog (`d328c37a44`, `e8d1e257fa`), the trail ticks are typed (`hl-ticket-sl-trail-ticks`, `cf2b614cd1`); the link renews on a visit for every lane user and a page-load connect keeps the session mark (`1415b0600b`, `a63da4735f`, `56f6fb3d61`, `fbc2ab28b2`) |
| A relay feed drawn as the chart's main plot, by column, on one shared feed session (`7aa2979a78`) | `src/composables/chart/useFeedMainSeries.ts`, `src/composables/chart/feed-main-state.ts`, `src/indicators/controls/feed/feed-session-core.ts`, `src/components/chart/ChartEmptySeriesOverlay.vue` | [feed views](./feed-views-and-candles.md) `feed-main` | live verification pending on `main`; driven 2026-11-19 on the unmerged branch `2c2dc7fda0` (signed out, local relay rig: the price feed on Line then Candle, 57 of 57 at 1 minute; the OHLCV feed with no column, 231 of 231 at 1 minute and 47 of 47 at 5 minutes) | the `feeds` flag (forced on in a dev lane by `DEV_FORCED_FLAGS`, off for a production guest; the branch runs set `kiyo.flag-overrides {"feeds":true}`) and a feed address; the branch runs opened `OM` `feed:rig/watch.price:price` and `feed:rig/watch.index`; the main plot is a line, a refusal shows on the empty-series card (source); on `main` since `6dd881288a` a feed pane draws bars, a feed main plot is named by its feed with no market rows, and parked panes wake on its first rows (source) |
| A FEED view draws a feed as any catalog shape, changed in its settings dialog (Draw as, Shows, Columns), with one legend row that reopens it; candles from one value or from the feed's own OHLC columns, in a pane and as the main plot; seconds intervals, silences, live for every viewer (!13599, `b63afe412f`) | `src/indicators/controls/feed/feed-view.ts`, `src/indicators/controls/feed/feed-view-session.ts`, `src/indicators/controls/feed/feed-session-core.ts`, `src/indicators/controls/feed/FeedSettings.vue`, `src/services/feeds.service.ts`, `src/utility/chart/feed-format.util.ts` | [feed views](./feed-views-and-candles.md) | live verification pending on `main`; driven 2026-11-19 on the unmerged branch `2c2dc7fda0`, kit `0.121.0-byod.6` (two signed-out browsers, local relay rig: one-value candles 48 of 48 at 1 minute and 587 of 587 at 5 s; own OHLC 45 of 45 at 5 minutes with one `value=` bars read per column; volume 45 of 45 sums; 15 of 15 shapes; 12 of 12 legend rows; push to drawn p95 325 ms in both browsers at load 8 to 12) | the `feeds` override, a relay serving a public feed (`VITE_LEDGER_API_ENDPOINT`), and a kit that ships `view-catalog.json`. Not driven: a signed-in browser (a candle choice surviving a reload of a saved chart), an agent-built document rendering (needs collab deployed), production (nothing deployed, stream switch off). Known defects listed in the guide's Gotchas |
| The share dialog's account lines: Fills, Positions and Orders switches, and clip recording that refuses an uncropped capture while NinjaTrader data shows (`3dd3e5d0c3`) | `src/utility/screenshot/screenshot-account-lines.util.ts`, `src/clips/recorder/clip-capture.ts` | unmapped | live verification pending | a signed-in session with a futures account line; keys `kiyotaka.screenshot-fills`, `-positions`, `-orders` (source) |
| A search row on a gate-governed plane (a CME future, a stock tape) draws no price, change or sparkline (`63c1fa257a`) | `packages/wrun-chart-host/src/utility/options/option-venue-disclosure.util.ts` (`rowFiguresAllowed`), `src/components/symbolSelection/component/AssetRow.vue`, `VenueRow.vue` | [symbol search](./symbol-search-and-ticker-bar.md) Gotchas | live verification pending; on 2026-11-07 `asset-row-AAPL\|4-btn` kept `342.96 ↓ 0.36%` because its venue POLYGON is not gate-governed | a CME row (the guest `CME` tab failed on 2026-11-04) or a stock-tape venue row |
| A degraded connection raises a yellow strip: slow, offline, still reconnecting with Reload, back to live (`b2623958e8`); waits of 5 s (icon), 15 s (strip) and 30 s (Reload), reconnecting said only on transport evidence, and the strip on the phone's Chart tab (`c16de1bf2e`, `1e45e23e73`, `69247f4c27`, `22fc0cede7`) | `src/components/banners/ConnectionStrip.vue`, `src/utility/live/connection-strip.util.ts`, `src/utility/live/connection-self-heal.util.ts` | [boot](./chart-boot-and-data-plane.md) `boot-strip` | 2026-12-06, `f3e42e8cc2`, a no-session lane whose live feed never ticked: `stall` (`Your network is slow`) at about 15 s and `long` (`Still reconnecting`, `Reload`) at 30 s, to 106 s, under the grey `Connection lost. Reconnecting…` banner. Before that: 2026-11-07, `dced88e06a`: `offline` within 6 s, `back` at once; `back` stood while the tab was hidden and cleared when it was re-fronted; 2026-11-06, `8bcd72f8f5`: `offline` at the 5 s poll and `back` within 1 s through the browser's offline switch; 2026-11-05, `87a325f4ab`: `long` with `connection-strip-reload` during a real gateway loss | `stall` and `long` driven only on a lane whose live feed was silent from boot, not by blocking a host mid-session; the phone strip and its one self-reload not driven |
| Service notices: an admin's status notice as a banner, closed into a top-bar pill that opens the status list, "back to normal", the severity-100 popup and the sign-in inline line (`c88d56c7c9`; the footer maintenance line is deleted) | `src/components/banners/service-notice/ServiceNoticeGate.ts`, `src/components/banners/ServiceNoticeBanner.vue`, `src/components/banners/ServiceNoticePill.vue`, `src/composables/useServiceNotices.ts`, `src/utility/service-notices-polling.ts`, `src/store/maintenance.ts` | [boot](./chart-boot-and-data-plane.md) `boot-notices` | 2026-11-06, `8bcd72f8f5`, a notice injected through the `maintenance` store: banner `active`, pill `warn`, the list's one row, then banner and pill `resolved` | the dev backend serves no notice, so the feed (`GET /maintenance/notices` every 60 s, `/auth/alive` signed in) is not driven; a partial notice, the severity-100 popup and the sign-in inline line not driven |
| A restore that takes a saved row off a chart says so once: a retired kScript row, an indicator or a drawing this build cannot draw (`fd0cf9a5de`, `bd80751b9b`) | `src/utility/chart/restore-removal-notice.util.ts`, `src/utility/chart/restore-removal-notice-show.util.ts` | unmapped | live verification pending | needs a saved workspace holding such a row (no UI trigger); once per removal per device (`localStorage['kiyo:restore-removal-seen']`); close is `restore-removal-notice-close` (source) |
| A failed alert delivery shows as a notice and a `Not delivered` History line; a refused Telegram save says why (`1d48f6b088`) | `src/components/notification/content/AlertDeliveryFailedNotice.vue`, `src/components/alert/HistoryCard.vue` | [panels](./right-side-panels.md) `rp-alerts` | live verification pending; the History tab opened with no undelivered row 2026-11-05 | a guest cannot create or fire an alert (`alert` wall) |
| Store pictures cap their zoom; a capped strip's page opens without the flight (`ad2c5fc913`, `422b70b2ba`) | `src/components/dialogs/indicator-dialog-v2/store-picture-fit.ts` | [indicators](./indicators.md) `ind-dialog` | live verification pending; attempted 2026-11-05: the dev backend served only 112 x 112 square covers, so no `[data-picture-fit]` node | a backend serving the Official strip thumbnails |
| The Indicators search selects its words after an add so the next name replaces them (`2fba2696fa`) | `src/components/dialogs/indicator-dialog-v2/IndicatorSearchBar.vue` | [indicators](./indicators.md) `ind-dialog` | live verification pending; a guest's Add raised the `indicators` wall first (2026-11-05) | a signed-in session |
| Trade a smaller related futures contract from a full-size chart; the ticket offers only contracts the account may trade (`5f5ce41666`, `1794d15972`) | `src/components/hyperliquid/trade/HLTradeTicketPanel.vue`, `src/components/futures/phone/FuturesPhoneTicket.vue`, `src/components/chart/CmeContinuousChip.vue` | unmapped | live verification pending | a signed-in futures account |
| Phone chart scroll-to-latest button (`45b569a60c`) | `src/components/chart/MobileScrollToLatestButton.vue` (`chart-nav-scroll-latest-mobile`) | unmapped | live verification pending | the phone shell; this map drives desktop at 1440 x 900 |
| Desktop sign page | `src/pages/desktop/sign.page.vue` | [desktop map](../../verify-kiyotaka-desktop/features/browser-handoff-wallet.md) `sign-page` | 2026-10-12, `133c5af8ca`, in the desktop map | none |
| Desktop browser sign-in and checkout returns | `src/pages/desktop/signin.page.vue`, `src/pages/desktop/return.page.vue`, `src/pages/desktop/checkout-return.page.vue` | unmapped (belongs with the desktop map) | live verification pending | the desktop shell |
| Open Interest and Agg. Open Interest draw as Candles or a Line (`254c5ce876`) | `src/indicators/controls/open-interest/plot-type.ts`, `src/indicators/controls/open-interest/OpenInterestSettings.vue`, `src/indicators/controls/aggregated-open-interest/AggregatedOpenInterestSettings.vue` | [indicators](./indicators.md) `ind-oi-plot` | 2026-11-08, `943281a2eb`, a programmatic `OPEN_INTEREST` on BINANCE.F BTCUSDT went from `plotType` `candle` to `spline` through `combo-box-option-spline` (357 rows kept, the pane drawn as a line) | Agg. Open Interest not driven; a dialog-path add needs a signed-in session |
| Pick a heatmap by kind (Order Book, Hyperliquid, Options) and its variant; turning it on brings back the pane's last kind (`50075ec0bd`) | `src/components/TickerBar/TBHeatmapPanel.vue`, `src/composables/useHeatmapKinds.ts`, `src/utility/chart/heatmap-last-type.util.ts` | [panels](./right-side-panels.md) `rp-heatmap` | partial, 2026-11-26, `1d1a3e1410`: from `tb-panels-row-heatmap` on COINBASE BTC-USD, the switch `aria-checked="false"`, `Order Book` and `Options` pills unpressed, and the switch raised `Order Book Heatmap`. Before that partial, 2026-11-09, `32dd0c6354`: `Order Book` and `Options` pills on COINBASE BTC-USD and BINANCE.F BTCUSDT, a pill click raised `orderbook-heatmap`; on AAPL the Panels row is `aria-disabled` and opens nothing; before that partial, 2026-11-08, `943281a2eb`: `Order Book` and `Options` pills on BINANCE.F BTCUSDT, a pill click raised `orderbook-heatmap` | turning a heatmap on, a variant pick and the last-kind restore need a signed-in session; `TBSourceDropdown.vue` deleted; since `72f6560bd3` the pills are always listed and a kind the market lacks holds dimmed with a Tooltip (source, no held pill seen) |
| The footer's timezone menu labels each zone with its offset at this instant; chart times read the zone's offset at each instant (`2cad385819`); since `2c00cd33c6` an `Exchange` zone shows each chart on its market's own clock | `src/components/footer/timezone/TimeZone.vue`, `src/utility/chart/display-timezone-offset.util.ts`, `src/components/footer/timezone/TimeZone.vue`, `src/utility/chart/market-display-zone.util.ts` | [Super Search and settings](./super-search-and-settings.md) `set-timezone` | 2026-11-21, `92f4a841ef`, a guest JWT: the menu held `footer-timezone-search` and 109 rows led by `timezone-row-exchange` (`Exchange`, `Market's own time`); `tok`, `new y` and `zzzz` filtered to two rows, one row and `No time zone matches`; `Exchange` set `settings.timezoneMode` `exchange` and AAPL's footer read `UTC-5` `15:46` against `20:46` UTC; the `Reykjavik` row set the mode back to `fixed`. Before that: 2026-11-09, `32dd0c6354`: the list read `UTC-8 Los Angeles`; before that 2026-11-08, `943281a2eb`: `Los Angeles` listed `UTC-8`; the pick set the footer to `UTC-8` and `12:06:18` against `20:06` UTC, no wall | the `Exchange` zone and the one-row-per-city list with a search (`2c00cd33c6`, `c75024f3ca`); a CME chart on Chicago time, the time axis menu row and the phone page are not driven. Earlier: an axis time across a clock change not driven |
| Menus in settings cards are ComboBoxes; floating panels keep one width; a frame opens with its body (`18c8a69659`, `978f9741dd`) | `src/components/common/ComboBox.vue`, `src/components/objects/ToolPropertiesEditor.vue`, `src/composables/common/useOpenWhenLoaded.ts` | [indicators](./indicators.md) settings card; [drawing tools](./drawing-tools.md) `dt-settings` | 2026-11-08, `943281a2eb`: the OI card's three ComboBoxes and the trend line card's `Style` ComboBox, no native `select` | the gear's `aria-busy` wait shows only on a cold chunk (not seen warm); the Trade settings' menus need a signed-in trading context |
| CVD flow dominance and CVD draw a bar grey where a leg did not trade or has no venue, and keep every leg (`943281a2eb`) | `src/indicators/controls/cvd-flow-dominance/flow-side.ts` | [indicators](./indicators.md) Gotchas | live verification pending | a market and window where one leg is missing; not driven; pinned at 0.1.2 by `152645efa7` (a missing or zero leg draws no side, source) |
| Lite charts: a per-device preset of four engine levers for slow computers, switched from Settings Performance, the chart settings On Screen page or its chip; default-on for a weak device with a timed top-right `Turn off` notice (`14e97da372`, `e46bf72484`, `b62ef4c998`, `fe722ed806`, `3f5157eca1`) | `src/utility/chart/lite/lite-hint.ts`, `src/utility/chart/lite/lite-preset.ts`, `src/utility/chart/light-charts.util.ts`, `src/components/settings/LiteChartsSettingRow.vue`, `src/components/settings/PerformanceSettingsPage.vue` | [Super Search and settings](./super-search-and-settings.md) `set-lite` | 2026-12-06, `f3e42e8cc2`, a no-session lane: the Performance switch on, then `light-charts-chip` and `light-charts-turn-off` raised `toast-action` `Lite charts off. Change it anytime in Settings. Undo` at the bottom centre (`570,794`); the Performance switch itself raises no notice. Before that: 2026-11-10, `c2c02b7b42`: a cold boot's notice read its words (no `perfHints.` key; `bf17ae49cd`), `Keep` wrote `:decided` `on` and no notice came back; before that 2026-11-09, `32dd0c6354`: on a fresh software-GL device the preset turned on by itself about 12 s into the boot (`kiyo:pref:light-charts` `1`, a staying notice), `light-charts-setting-row` flipped it off and on, `light-charts-chip` opened `light-charts-card` and `light-charts-turn-off` turned it off with a `Lite charts off` notice | the On Screen page's copy (the Display page before `1607afdb85`) and the phone drawer not driven; product gap: on a cold boot the notice read raw `perfHints.liteCharts.*` keys (boot bundle lacks them, the notice fires 5 s after mount regardless of first paint); since `893badc3ab` (titan `0.0.4-alpha.1317`) Lite charts keeps every bubble, marker and label through a pan or zoom (canvas only; not compared); on 2026-11-14 the notice came up on its own and `Keep` wrote `kiyo:pref:light-charts:decided` `on`; Brave's random core count no longer switches Lite on (`be7a50d95d`) and the price scale glides again during a drag on Lite charts (`33142ebd44`): source; since `3f5157eca1` the auto-on notice is a timed top-right `toast-banner` with `Turn off` only (`Keep` is gone, source; Aside's browser does not count as weak, so it did not fire) |
| The search rail names kinds Stocks, Futures, Options and lists the top exchanges; tabs, presets and the Exchange menu lead with general markets (`32dd0c6354`, `2d6c7e7894`) | `src/components/symbolSearchV2/ViewsRail.vue`, `src/components/symbolSearchV2/CategoryStrip.vue`, `src/constants/symbol-search-v2.constants.ts`, `src/utility/symbol-search-v2/family-logo.util.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-rail` | 2026-11-09, `32dd0c6354`: four kind rows, the seven `search-v2-rail-exchange-*` rows, NASDAQ and NYSE narrowing the list with `search-v2-refine-exchange-btn` reading `NYSE` | the `Options` row needs a signed-in session with OPRA |
| Full chart: the pane's exit sits below the hover toolbar (`cd1f34ff89`) | `src/components/chart/ChartPaneActionBar.vue`, `src/styles/full-chart-mode.scss` | [ticker bar](./symbol-search-and-ticker-bar.md) `tb-full-chart` | 2026-11-10, `c2c02b7b42`: the palette's `commands:expandChart` with no pointer set `activeExpandChartIndex` `null` to `0`; `chart-pane-expand-btn` back; before that 2026-11-09, `32dd0c6354`: `chart-pane-expand-btn` entered the mode, named `Exit full chart` at about `(1325, 52)`; `Escape` left it | none |
| Order Book Profile holds its grouping at every zoom in `Fixed` mode (`0f3c552e1f`) | `src/indicators/controls/orderbook-profile/OrderbookProfileSettings.vue`, `src/utility/chart/orderbook-profile-grouping.util.ts` | [indicators](./indicators.md) `ind-ob-grouping` | 2026-11-09, `32dd0c6354`: a programmatic `ORDERBOOK_PROFILE` on BINANCE.F BTCUSDT, `Grouping mode` set to `Fixed` (`settings.groupingMode` `fixed`) | the drawn bands not compared across a zoom; a dialog-path add needs a signed-in session |
| Shared search fields and dialogs: one clear control, one close and confirm language (`ee1fae1b4d`) | `src/components/common/SearchField.vue`, `src/components/common/CloseButton.vue`, `src/components/common/ConfirmDialog.vue`, `src/components/common/Button.vue` | [indicators](./indicators.md) `ind-settings-search`; [Super Search and settings](./super-search-and-settings.md) | partial, 2026-11-09, `32dd0c6354`: the settings search's three `Escape` steps and `settings-search-clear-btn`, `super-search-clear-btn` named `Clear` | the signed-in dialogs on the new `ConfirmDialog` not driven |
| The Options heatmap's knobs in the heatmap panel (`72f6560bd3`) | `src/components/TickerBar/TBHeatmapPanelOptionsBody.vue`, `src/composables/useOptionsHeatmapPanelControls.ts` | [panels](./right-side-panels.md) `rp-heatmap` | live verification pending | a signed-in session with OPRA or CME options data |
| A session feed builds 3D and longer bars from OpenMarket's finished daily rows, and live candles below a minute (`760f05c8c0`, `4153316e09`) | `src/session-feed/session-official-days.ts`, `src/session-feed/session-buckets.ts`, `src/components/chart/SessionFeedChip.vue` | unmapped | live verification pending | a signed-in Rithmic session with CME entitlement |
| A built-in's wrun twin names its chart lines and Style headings in the built-in's own words, on one row per setting and a single colour look (`9143158f71`, `173e9a7e46`, `537639ebca`, `6e8a12ab4b`) | `packages/wrun-chart-host/src/utility/wrun/wrun-output-words.util.ts`, `packages/wrun-chart-host/src/utility/wrun/wrun-style-names.util.ts`, `src/utility/wrun/wrun-builtin-line-words.util.ts` | unmapped | live verification pending | a signed-in session with a mounted wrun twin |
| Favorites tab in the Indicators dialog and stars on community packages (`46208d6a31`) | `src/components/dialogs/indicator-dialog-v2/IndicatorStoreTabs.vue`, `src/composables/chart/useIndicatorCatalogV2.ts`, `src/utility/chart/favorite-packages-cap.util.ts` | [indicators](./indicators.md) `ind-favorites` | the wall only, 2026-11-10, `c2c02b7b42`: a guest's star on `RSI + Divergence [SolAtlas]` raised `indicators` and wrote nothing; no Favorites tab for a guest | the tab and a real star need a signed-in session |
| Super Search lists one row per action: a key command folds into its own palette row, which keeps the key caps (`e1ce349c4a`) | `src/constants/keymapSecondDoors.constants.ts`, `src/composables/superSearch/useSuperSearch.ts`, `src/composables/superSearch/providers/commands.ts` | [Super Search](./super-search-and-settings.md) `ss-one-row` | 2026-11-10, `c2c02b7b42`: `hide all drawings` one row with `⌘ ⌥ H`, `chat` only `panels:Chat`, `magnet` no `commands:` row, `keyboard shortcuts` with `⌘ /` | `Chat` and `Hide all drawings` toggling from the palette not driven |
| Yours lists every feed the viewer owns, on any symbol; a feed row targets `feed:scope/name:column` (`fcf9538dda`, `103270ee3c`, `998ee4317a`) | `src/utility/chart/own-feed-catalog.util.ts`, `src/utility/symbol-search-v2/quick-render-list.util.ts` | [symbol search](./symbol-search-and-ticker-bar.md) (the Yours tab) | live verification pending; the guest lane shows no Yours tab (2026-11-10) | a signed-in owner of a registry feed |
| A broker session's heatmap is live from its own book, the legend reading `Live · {source}` (`c2c02b7b42`) | `src/session-feed/session-heatmap-lane.ts`, `src/session-feed/session-heatmap-notice.util.ts`, `src/components/chart/SessionFeedChip.vue` | [panels](./right-side-panels.md) `rp-options` (a source note) | live verification pending | a connected Rithmic lane |
| A compare strip that wraps to two rows pushes the symbol row and pane bar below it (`e1ce349c4a`) | `src/utility/chart/compare-strip-height.util.ts`, `src/components/chart/ChartArea.vue` | unmapped | live verification pending | not driven; source shows no guest gate |
| A drawing point's time is exact; a paste lands at the pointer; undo returns a drawing to its Indicator pane (`e1ce349c4a`) | `src/components/objects/ToolPositionSection.vue`, `src/composables/chart/useChartClipboard.ts`, `src/store/undo-step-hold.ts` | [drawing tools](./drawing-tools.md) `dt-points` | partial, 2026-11-10, `c2c02b7b42`: `Enter` on an unchanged time wrote nothing, typed times stored exactly on 1m and 1h | the paste target and the pane undo not driven |
| Go to date: the footer's calendar, the time axis's menu row and the palette move the chart to a past window, which keeps the live price off the title and axis (`3a64fcc3af`, `19d6420302`, `232072c6ab`) | `src/components/footer/FooterGoToDate.vue`, `src/utility/chart/historical-window.util.ts` | [boot](./chart-boot-and-data-plane.md) `boot-go-to-date` | 2026-11-17, `60b7e6b190`, the field opened on the chart zone's day (`2026/11/16`, the device on 17 Nov), a month retyped in place read `2026/09/16`, and `2026/02/30` kept the dialog open with `Invalid date` (`7712272f20`, `aafd636567`); before that 2026-11-12, `74ccd3cdcc`, `footer-go-to-date-btn` to 2026/11/05, the title the bare `BTC-USD`, `Reset chart` back to live | the time axis's `time-axis-ctx-go-to-date` and the 15 s top-bar poll are source only; since `9c5f94aba1` the footer button reads `Date ranges` and opens the range dial, whose last row `footer-date-range-dial-go-to-date-btn` opens Go to date (source, 2026-12-19) |
| Type an interval: the comma key opens the palette with the typed interval first, or `Not available on this chart` (`3a64fcc3af`); since `30e7cf86f1` number-row and Numpad digits open it too | `src/utility/chart/typed-interval.util.ts`, `src/utility/chart/typed-interval-session.util.ts`, `src/composables/superSearch/providers/customIntervals.ts` | [super search](./super-search-and-settings.md) `ss-typed-interval` | 2026-11-21, `92f4a841ef`, a guest JWT: a bare `5` opened the palette with `5` typed and `Select 5m interval` first, `Enter` set `5m`; `1`, `5`, `Enter` set `15m`. Before that: 2026-11-12, `74ccd3cdcc`, `15` to `15m`, `7` to the unavailable row | none for a guest; the interval menu's `Custom…` row (`tb-interval-custom-btn`, `de79bfe6e9`, twelve offered widths since `9e3f9d33eb`) is behind the dark `typed-interval-widths` flag: absent for a guest on 2026-11-14 |
| A picked chart type survives a symbol switch (`1f90d20d03`) | `src/utility/chart/plot-type-on-switch.util.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `tb-plot-kept` | 2026-11-12, `74ccd3cdcc`, Line kept from BTCUSDT to ETHUSDT | the economic-series and legacy-commodity Area rule is source only |
| The palette keeps the first row active until the pointer or an arrow moves, and reads words typed apart as one name (`a44bdd903d`) | `src/composables/superSearch/useSuperSearch.ts`, `src/composables/superSearch/compounds.ts` | [super search](./super-search-and-settings.md) `ss-cursor` | 2026-11-12, `74ccd3cdcc`, `are` and `area`, `heat map`, `full screen` and `fullscreen` | the Ask card's Edit selecting all words is source only |
| The Tape's docked sections are palette rows that open the Tape with that section (`ef5ee8b229`) | `src/composables/superSearch/providers/tape.ts` | [panels](./right-side-panels.md) (the Tape section bullet) | 2026-11-12, `74ccd3cdcc`, `tape-section:liquidations` on BINANCE.F ETHUSDT | `Dark pool` and `Option flow` need a stock Tape (US equities for a guest not tried) |
| The symbol directory draws a group's logo, finds it by an alias, and lists no option contract as a venue (`7054f0b502`, `7d837c752a`) | `src/utility/symbol-selection/universe-cache.util.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-search` (the bare-row note) | 2026-11-12, `74ccd3cdcc`, no bare `asset-row-BTCUSDT\|1-btn` for `BTCUSDT` | alias search (`google`) and the logos not driven |
| Prediction prices read as a chance in percent with unitless moves (`282e26fcb5`) | `src/utility/chart/prediction-chance-format.util.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-predict` | 2026-11-12, `74ccd3cdcc`, top bar `90.0%`, `+73.0`, title and chips in percent | product gap: the VWAP axis pill printed `0.875`; the tape, book and ticket keep cents (source) |
| An alert on a drawing: the flag-off bell and the right-click row on a flat drawing; one-click alerts with an armed look, sloped lines and snap back for a signed-in session (`9860308996`; `drawing-alert-one-click` graduated in `06e62c10c2`) | `src/components/chart/ToolQuickBarAlertPill.vue`, `src/composables/alerts/useDrawingAlertOneClickFlag.ts`, `src/utility/alert/drawing-alert-one-click.ts` | [drawings](./drawing-tools.md) `dt-alert` | 2026-11-18, `cff04f9a01`, NVDA 1h: the plain bell (`Add alert on Horizontal Line`, no `data-state`), `chart-ctx-drawing-alert` with `data-alert-state` `ready`, the dialog with its `RTH` trading hours row (`Set Alert` not pressed); before that 2026-11-13, `963af59de1`, the bell opened `alert-dialog-drawing` (`Binance Futures · SOLUSDT · 1h`, `Drawing · 92.49`) with no wall; `Set Alert` now keeps the dialog open with `alert-dialog-status-error` `Unauthenticated` above it (`51738ed440`), still no `alert` wall (product gap); before that 2026-11-12, `74ccd3cdcc`, the guest bell and menu row open the alert dialog; `Set Alert` toasted `Couldn't set the alert: Unauthenticated` (product gap) | one-click alerts need a signed-in session; a signed-in create not driven; the Check's Trigger lock line (`alert-create-check-close-trigger`, `a8bf80405b`) needs a delayed market offering instant alerts and `Once per bar close`, which a guest's NVDA alert did not list (source) |
| A Parallel Line's level list in the drawing editor, with its label placed against the whole channel (`c5d9998560`) | `src/components/objects/parallel-line-levels.util.ts`, `src/components/objects/LevelsGrid.vue` | [drawings](./drawing-tools.md) `dt-parallel-levels` | 2026-11-12, `74ccd3cdcc`, seven `levels-row-*`, two `levels-fixed-value`, Position `Center` and `Inside` | editing a level not driven |
| Several selected drawings: the right-click menu, floating toolbar and gear act on all, one undo step for a clone (`c3395cb9e8`, `443e995b45`, `732cb5c3e3`) | `src/utility/chart/drawing-selection-actions.util.ts`, `src/utility/chart/drawing-action-targets.util.ts` | [drawings](./drawing-tools.md) `dt-multi` | live verification pending | source only; needs a multi-select drive |
| Alert slots, plan lifetime and repeat words on the alert card; a make-room dialog at the cap; a move amount in its own field (`0952697bb8`, `197695fbf9`) | `src/composables/alerts/useAlertMakeRoom.ts`, `src/utility/alert/alert-slot.util.ts` | [panels](./right-side-panels.md) `rp-alerts` | live verification pending | a signed-in session with alerts |
| The Orderbook states a CME plan's depth cap with a `See depth plan` door (`ada90837d8`) | `src/components/orderbook/CmeBookDepthLine.vue` | [panels](./right-side-panels.md) (the CME depth cap bullet) | live verification pending | a CME plan without full depth |
| Settings templates: the last pick kept per instance, suggested names when saving (`85527bc4fc`, `ada90837d8`) | `src/components/dialogs/SettingsTemplatesMenu.vue`, `src/utility/chart/settings-templates-last-picked.util.ts` | [indicators](./indicators.md) (the template picks bullet) | live verification pending | saving a template needs sign-in |
| The Indicators dialog says when the registry is blocked on the viewer's side (`7ad2f0f893`) | `src/components/dialogs/indicator-dialog-v2/IndicatorRegistryBlockedHint.vue`, `src/utility/wrun/wrun-registry-reach.util.ts` | [indicators](./indicators.md) (the registry blocked hint bullet) | live verification pending | a network that blocks the registry host |
| Session (RTH / ETH) and back-adjust (`B-ADJ`) switches in the bottom bar (`6d36f36a68`) | `src/components/footer/FooterChartSessionControls.vue`, `src/components/footer/FooterChartSessionMenu.vue`, `src/utility/chart/chart-data-session-controls.util.ts`, `src/utility/chart/back-adjust-memory.util.ts` | [boot](./chart-boot-and-data-plane.md) `boot-footer-session` | partial, 2026-11-19, `413f86e5af`: the session word is a menu since `5b02dfdcb9`; AAPL's `footer-session-menu` listed RTH and ETH with their hours and ETH set `data-session` `extended` | `B-ADJ` needs a CME continuous chart (the CME plane is unrouted on this seat); since `7ef0ab4bc6` a pane keeps its B-ADJ choice through a detour (`chart.backAdjustMemory`), source; since `df2f515abb` a US stock's ETH row reads `ETH · 21:00 to 20:00 New York` (the 23/5 night session) and the status word `Overnight` shows 21:00 to 04:00 (source, 2026-12-08; see `boot-footer-session`) |
| A chart that cannot get WebGL mounts in a limited mode after the boot dialog, with a `Show me how` toast (`0b678710e3`) | `src/utility/chart/acceleration-gate.util.ts`, `src/utility/chart/webgl-degraded-notice.util.ts` | unmapped | live verification pending | a browser with WebGL off |
| The governed-lanes flags `cme-lanes`, `opra-lanes` and `stocks-lanes` open strategy testing, Cloud runs and every alert kind on their plane (`a6b1b28fe1`) | `packages/wrun-chart-host/src/constants/feature-flags.constants.ts`, `src/utility/alerts/opra-alert-door.util.ts` | [script editor](./script-editor-and-kscript.md) (the flags note) | live verification pending | dark flags; a guest reads them off |
| FRVP Dynamic Profile settings: Volume Cluster, Delta Cluster, Delta Ladder and None display modes, Imbalance, Value Text, a Range Candle, a box Border and Background, and range stats chips (`963af59de1`) | `src/indicators/controls/fixed-range-volume-profile/FixedRangeVolumeProfileSettings.vue`, `src/components/toolsSidebar/toolsWidget/SettingsDialogWindow.vue`, `src/indicators/controls/profile-row-text-field.ts`, `src/indicators/controls/profile-imbalance-field.ts`, `src/utility/chart/frvp-range-stats.util.ts` | [drawings](./drawing-tools.md) `dt-frvp` | 2026-11-13, `963af59de1`, drawn on BINANCE.F SOLUSDT from `super-search-result-tools:FixedRangeVolumeProfile:Tool-btn`; the Source tab's eight display modes and the `Range Candle` and `Value Text` options; the Style tab's `Border`, `Background` and 16 stat chips; `Volume Cluster` with `Candle` read `displayMode` `cluster` and `rangeCandle` `body` on the tool and its overlay; 2026-11-14, `c7d4eccfac`, `tool-settings-reset-btn` put both back to `buyAndSell` and `none` (`01f008b490`) | `OI Change` and the liquidation chips show only on a venue that carries the metric; Imbalance, Value Text and the delta modes not checked on chart pixels |
| A pane still loading its indicators 400 ms after a pick shows a load line on the plot, greyed only while held (`3a9d439865`, `13a73ab4fb`); internal viewers on a heavy page also hold pan and zoom (`79148c48b8`, `8bf9b42de2`) | `src/composables/chart/useSettleDim.ts`, `src/components/chart/ChartArea.vue`, `src/components/chart/CachedPaintUpdatingChip.vue` | [boot](./chart-boot-and-data-plane.md) `boot-settle-dim` | 2026-11-13, `963af59de1`, a BINANCE.F SOLUSDT pick raised `cached-paint-veil[data-settle-dim]` with the chip `Loading indicators...` for about 280 ms; ring `settle-dim-raised`, `settle-dim-paint`, `settle-dim-lowered` (`settled`, 243 ms) and `settle-hold-refused` (`audience`); 2026-11-14, `c7d4eccfac`, two light loads on SOLUSDT gave `settle-dim-raised`, `settle-load-weight` (`weight` 0, `heavy` false) and `settle-dim-lowered` (`settled`, 367 and 567 ms) with no veil revealed and no hold event | shown only after 400 ms, so a fast pick may show nothing, and nothing at all on a hidden tab; the load line (`data-settle-line`, `data-settle-free`) not yet photographed; the hold needs an internal role and a page load weight of at least 1000 ms; a multi-chart page load holds `workspace-switch-veil` until every pane has candles (`d2c55a855d`), behind the `multi-chart` wall |
| The price scale's `A` shows a paused auto scale (`held`) after a zoom gesture, and one click fits the axis again (`58ea64190f`) | `src/utility/chart/price-scale-auto-state.util.ts`, `src/components/chart/PriceScaleManualCue.vue` | [boot](./chart-boot-and-data-plane.md) `boot-scale-held` | 2026-12-02, `2c7f921bfc`, a no-session lane: a plain left drag up the body on COINBASE BTC-USD set `data-scale-state` `manual` (`aria-pressed` `false`), and so did the right-button zoom; the `A` returned `auto` (`42d124e9aa`). Before that: 2026-11-13, `963af59de1`, a right-button drag zoom on BINANCE.F BTCUSDT set `price-scale-corner-auto` to `data-scale-state` `held` (`aria-pressed` `false`); its click returned `auto` | since `42d124e9aa` a body drag pins `manual`; `held` was not seen on 2026-12-02 |
| A market pick never reopens a Tape (or a right side) the person closed; their own open clears that (`0823ecf9b5`) | `src/utility/panels/closed-by-user.util.ts`, `src/store/panels.ts`, `src/store/stock-tape-venue.ts` | [panels](./right-side-panels.md) `rp-tape-closed` | 2026-11-13, `963af59de1`, `panel-header-close-btn` wrote `panels.closedByUser` `["Tape"]`; a Trades pick of AAPL and the NVDA `feed=trades` link opened no Tape; `tb-panels-row-tape` opened it and wrote `[]` | per browser, never saved with the layout; a pick with the key empty opening the stock Tape not driven (the stocks gate is unrouted) |
| A stock opens on Trades from a symbol link with `&feed=trades`, and tape use is counted (`2c67c451ee`) | `src/composables/chart/useChartSymbolLaunch.ts`, `src/utility/stocks/stock-tape-opened.util.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-stock-link` | 2026-11-13, `963af59de1`, `/chart/?symbol=POLYGON:NVDA/USD&feed=trades` charted NVDA, `stock-feed-chip` `Trades`, chart-store `stockFeed` `trades`, the query stripped | the `stock-tape:opened` event not read (no store); another `feed` value or a non-stock symbol changes nothing (source) |
| A failed press says why where it was made, and a dialog closes only on a real success (`51738ed440`) | `src/components/common/FailureLines.vue`, `src/components/alert/AlertDialog.vue` | [drawings](./drawing-tools.md) `dt-alert` | 2026-11-13, `963af59de1`, a guest's drawing alert `Set Alert` showed `alert-dialog-status-error` `Unauthenticated` (with `alert-dialog-copy-error-btn`) and kept the dialog | 2026-11-14: the chart menu's `chart-ctx-add-alert` reached the same dialog and the same `Unauthenticated` line (product gap); `FailureLines` in the NinjaTrader and Rithmic connect, delete workspace, profile, photo crop, Plus and sign-in surfaces not driven |
| The broker ticket says when a pane has no session, with Sign in, Reconnect or Connect and a paper door (`cb2342f509`) | `src/components/hyperliquid/trade/parts/HLTicketNoSession.vue`, `src/composables/trading/useBrokerTicketState.ts` | unmapped | live verification pending | `hl-ticket-no-session`; no guest door to the ticket found; the last Risk kept per account (`c231134c68`) is a signed-in setting |
| Send a drawing behind the candles from the Order menu, the quick bar and the Objects panel (`9fa71e44a1`) | `src/composables/chart/useDrawingsUnderCandlesFlag.ts`, `src/components/chart/ChartContextMenu.vue`, `src/components/chart/ToolQuickBar.vue` | [drawings](./drawing-tools.md) `dt-context` | 2026-11-18, `cff04f9a01`, a guest's Horizontal Line on NVDA: the same two rows; before that 2026-11-13, `963af59de1`, flag off: the Order submenu lists only `chart-ctx-drawing-bring-front` and `chart-ctx-drawing-send-back`, whose hint reads `Orders drawings against each other. Drawings stay above the candles.` | a signed-in session (`drawings-under-candles` graduated in `06e62c10c2`; `chart-ctx-drawing-under-candles`, `tqb-menu-under-candles`, `Send behind candles`) |
| Typed candle widths that divide a day (`20m`, `90m`, `3h` ...) (`97f7a6a484`) | `packages/wrun-chart-host/src/constants/typed-width.leaf.ts`, `src/utility/chart/typed-width-flag.leaf.ts`, `src/composables/superSearch/providers/customIntervals.ts` | [ticker](./symbol-search-and-ticker-bar.md) `tb-interval` | 2026-11-27, `a79bf68710`, a no-session lane: partial, under the override: `7` + `h` read `7 hours` and `Use 7h` (a day-restart size, on by default), and the chart landed on `4h`. Before that: 2026-11-26, `1d1a3e1410`, a guest JWT: partial, under the override: `20` read `20 minutes` and `Use 20m` (`data-verdict="use"`), no plan sentence, since `7248dba544` made custom sizes free on every plan; the gateway refused the guest's 20m and the chart sat on 15m (see the custom sizes on every plan row). Before that: 2026-11-21, `92f4a841ef`, a guest JWT: partial, under the override `{"typed-interval-widths":true}`: the dial's `tb-interval-custom-btn` opened the moment, `20` read `Custom sizes are part of Plus and Max` (`data-verdict="plan"`, `See Plus`), `Enter` raised `Premium Features`, and digits `2` `0` listed `Switch to 20m Interval` first. Before that: live verification pending (2026-11-16: the speed dial had no `Custom…` for a guest) | day and week sizes on futures, stocks, options and forex (`f459aa7d5f`), script feeds, a script's buy and sell volume, futures open interest and the tape at custom sizes (`ed79f240c9`, `3d85243e66`): source, needs Plus and the session planes; an actual switch to a custom size is not driven. Earlier: since `391ef1d643` the `typed-server-futures` flag is deleted and a CME-family size under a day loads server-built history for everyone (`src/utility/chart/typed-history-door.util.ts`; `typed-history-flag.leaf.ts` is gone), source; custom sizes on every round-the-clock market (`5d17f30a99`) and under a day on CME, US stocks, options and forex (`8c98010383`), with footprints, profiles, TPO, options panes and order-flow lines on them (`64a54cdbe0`, `c5d3b22c48`, `c74a22937b`); the custom size is `TBIntervalCustomMoment.vue` in the speed dial's foot (`tb-interval-custom-{input,say,act,use-btn,back-btn}`); dark flag `typed-interval-widths` and the Plus limit `typedIntervalWidths`; the palette row `customIntervals:typed-width` (`Switch to {interval}`); the free viewer's sentence and the Plus popup title read `Custom sizes are part of Plus and Ultimate` (`0870a5906c`, `c66b95bc2c`), a futures custom size has no browser-built fallback (`fc471acb6b`) and a long window is read in pieces (`87c02566ac`): source; on 2026-11-20 a no-session dial had no `tb-interval-custom-btn`; since `7721017841` `2M` and `4M` parse as sizes (typed in the Custom moment; no dial rung), since `e02bbb3468` and `06d827e300` custom sizes reach index charts and formula charts of listed crypto venues, since `17c10f5af0` US stock sizes under a day are read from the server, since `4f130c3f73` a Solana pool's custom history comes from the gateway, and since `4d40ed4705` and `7a670b0397` the size menu judges a server-run script by the server's cap: all source only (2026-11-24) |
| The chart menu opens with a price card: the price under the pointer, Copy price and Add alert; on a trading pane, a size and Buy or Sell orders at that price (`c075ba7681`) | `src/components/chart/ChartContextMenu.vue`, `src/components/chart/ChartMenuOrderCard.vue` | [drawings](./drawing-tools.md) `dt-chart-menu` | 2026-11-14, `c7d4eccfac`, `chart-ctx-price-card` read `80.26` with `chart-ctx-copy-price` (`Copy price`, toast `Copied 80.26 to clipboard`) and `chart-ctx-add-alert` (`Add alert`, opened the alert dialog at the clicked price) | the size row and `chart-ctx-order-buy` / `-sell` need a trading session; a guest's `Set Alert` there shows a raw `Unauthenticated` (product gap); since `4df6e53b18` and `1f2e91e887` the card's Trade fold (`chart-ctx-trade-fold`) keeps the size and Buy or Sell folded and a chart draft order line draws for everyone with a trading pane, no flag, with two-tone order labels (`3e621534af`), source; a guest's menu on 2026-11-18 held `chart-ctx-price-card` and no `chart-ctx-trade-fold` |
| The last price line's width and its bullish and bearish colours, on Chart settings' Scales & Spacing page (the Price axis page before `1607afdb85`) and as palette rows (`fd7c368a8c`) | `src/components/dialogs/PriceAxisSettingsComponent.vue`, `src/composables/chart/usePriceLineStyleEdits.ts`, `src/composables/superSearch/providers/axis.ts` | [Super Search](./super-search-and-settings.md) `set-price-line` | 2026-11-28, `511ce25e50`, a no-session lane: the palette's `Price line width` row opened `chart-settings-page-scales` (`Scales & Spacing`) with the Price axis Advanced fold open and `Price line width 1 px` in view; before that 2026-11-14, `c7d4eccfac`, the palette row opened the page; `Label` hid the three rows and `Line` showed them; width 2 stored `priceLineWidth` 2 and the page's reset cleared it | the colours not changed live; the line's pixels not compared |
| One switch hides or shows the app's own tooltips (`af600b6397`) | `src/components/settings/TooltipsSettingRow.vue`, `src/composables/superSearch/providers/tooltips.ts` | [Super Search](./super-search-and-settings.md) `set-tooltips` | 2026-11-28, `511ce25e50`: the Chart settings search found `tooltips` under `On Screen`, the row inside the closed `display-settings-fold-app`, drawn blank (product gap: a searched row in a closed fold stays `visibility: hidden`); before that 2026-11-14, `c7d4eccfac`, the palette row wrote `kiyotaka:tooltips:v1` `off` and `tips-off`, then `on`; the Display page's `tooltips-setting-row` read `ON` | the tooltip's own look not photographed; desktop only |
| A forex or metal pair typed in the palette is listed and charts (`40c9e7f45c`) | `src/composables/superSearch/providers/symbols.ts` | [Super Search](./super-search-and-settings.md) `ss-forex` | 2026-11-14, `c7d4eccfac`, `EURUSD` listed `symbols:forex:EUR` and charted FX_OTC `EUR/USD`; `XAU/USD` listed `symbols:forex:XAU`; `4h` held 252 bars over 65 s (`9089a0c6c6`) | the server ask for a pair not yet stored not isolated |
| A refused sign-in or account action says so in the app's words (`c93de362ff`) | `src/components/dialogs/login-signup-dialog/AuthFormView.vue`, `src/components/dialogs/login-signup-dialog/ForgotPasswordView.vue`, `src/components/dialogs/LoginCodePanel.vue` | [Super Search](./super-search-and-settings.md) `guest-refusal` | 2026-11-14, `c7d4eccfac`, a made-up address on the password pane read `Could not sign in with that email and password. Try again.` (`ZKP_USER_NOT_FOUND` in the console only) | the code request, reset, 2FA, sign out all and verify pages not driven (a real code or account) |
| A refused password change says why on the form (`6c656fc639`) | `src/composables/settings/usePasswordChange.ts`, `src/pages/settings/components/MobileMyInformation.vue` | unmapped | live verification pending | a signed-in session |
| The quick trade pill: exits in ticks, movable, hidden per chart, and its palette and chart menu rows (`dbb53dbcbe`) | `src/components/hyperliquid/HLQuickTradePill.vue`, `src/composables/hyperliquid/useQuickTradePillPane.ts`, `src/composables/hyperliquid/useQuickTradeSize.ts`, `src/composables/superSearch/providers/quickTrade.ts` | unmapped | live verification pending; 2026-11-14 a guest's `quick trade` listed nothing | a signed-in trading account with the pill turned on in Trade settings |
| One confirmation card and one set of `Ask before sending` switches for every account (`72b80f37c7`) | `src/components/trading/ConfirmCard.vue`, `src/components/trading/ConfirmRiskBar.vue`, `src/composables/trading/useConfirmSwitches.ts`, `src/pages/settings/TradeSettings.vue`, `src/components/trading-hub/HubPreferences.vue` | unmapped | live verification pending; 2026-11-14 a guest's `ask before sending` listed nothing | a signed-in trading session and an order |
| A guest's CME snapshot chart stays drawn when empty fetches settle over it (`a265593655`) | `src/composables/chart/useCmeGuestChart.ts` | unmapped | live verification pending; 2026-11-14 a guest `GC1!` search read `No results for "GC1!"`; 2026-11-19 `GC1!` again found nothing and `gold`'s first row opened HYPERLIQUID HIP-3 GOLD-USDC | the CME plane routed (the operator's `.env.local` comments out `VITE_CME_V2_WEB_SOCKET_DOMAIN`); since `b26b2dc6f3` the guest CME strip `cme-guest-compliance` (`cme-guest-eod-caption`, `cme-guest-legend`, `cme-guest-terms-toggle`) is a row under the canvas, so the time axis stays whole above it (`src/components/chart/CmeGuestComplianceBlock.vue`), source |
| Contract and share sizes print whole (`12`, not `12.00`) on books, the delta, the DOM, the Tape, the watchlist panel and the Footprint panel; the Delta drawer locks USD on a CME book (`6c0cb9e0e6`, `17a549f678`, `8c675b5dfe`, `30aa0cf0ed`) | `src/utility/chart/market-size-text.util.ts`, `src/utility/orderbook/size-text-orderbook.util.ts`, `src/utility/trades/size-text-tape.util.ts`, `src/components/orderbook/OrderbookDeltaDrawer.vue` | [panels](./right-side-panels.md) (entry head) | live verification pending | a CME or US stock book on this lane; the Footprint panel is behind `volume-footprint` |
| A drawing or price alert on delayed CME or US stock data says it fires when the chart shows the cross, and a drawing alert on a nearer interval says so (`2015211d74`, `9ad2ba4c51`, `23773e9624`, `ab63027359`) | `src/components/alert/AlertCreateForm.vue` (`alert-create-cme-delay-notice`), `src/utility/alert/drawing-alert-rules.util.ts` | [drawings](./drawing-tools.md) `dt-alert` | live verification pending | a delayed-tier CME or stock owner past the `alert` wall; the one-click pill (`47dba5d1bc`) needs the dark `drawing-alert-one-click` flag; since `70ca7763c6` the delay is one row with `Get real-time` (`src/components/alert/AlertDelayRow.vue`, `alert-create-cme-delay-notice`), and since `a9ce99f369` a sloped alert follows its line on the alert's own interval (`src/utility/alert/drawing-alert-slope.util.ts`): source |
| The right side is never narrower than its panels beside the trade rail (`caaff833e2`, `f427719959`) | `src/components/panels/RightSideGrid.vue`, `src/components/panels/panel-geometry.ts` | [panels](./right-side-panels.md) | live verification pending | the trade rail needs a trading session |
| A saved spread formula keeps its continuous futures legs (`bec5953106`) | `src/store/chart.ts` | unmapped | live verification pending | a CME leg such as `GC1!`, not reachable on this lane |
| Alerts on drawings capped per plan, greyed with a reason where a drawing cannot alert, and slanted lines on a stock's Trades chart (`59bbc4c5a2`, `a7c862553a`, `b7848e7538`) | `src/utility/alert/drawing-alert-cap.util.ts`, `src/utility/alert/drawing-alert-blocked.util.ts`, `src/utility/alert/slope-offers.util.ts` | [drawings](./drawing-tools.md) `dt-alert` | live verification pending | dark flag `drawing-alert-one-click` and a served `policy.drawingAlerts`; `tqb-alert-btn` `data-alert-state` `blocked` with `data-alert-blocked-reason` |
| The chat app's link `/chart/open?symbol=…&interval=…` lands on the symbol link (`5cb00c2155`) | `src/router/routes.ts`, `src/utility/chart/chart-symbol-link.util.ts` | [chart boot](./chart-boot-and-data-plane.md) `boot-open-link` | 2026-11-16, `6bfc742bc8`, `/chart/open?symbol=BINANCE:ETHUSDT&interval=15m&junk=1#x` landed on `/chart/` charting BINANCE ETHUSDT 15m (471 bars) | the symbol names an exchange id (`BINANCE:`), not a display name: `BINANCE.F:SOLUSDT` landed on the default market; the app-claimed path on Android and iOS is not a browser surface |
| Net Longs & Shorts: open interest split by the side that traded at market (`fa22c19308`) | `src/indicators/controls/open-interest-positions/index.ts` | [indicators](./indicators.md) `ind-net-longs` | 2026-11-21, `92f4a841ef`, a guest JWT: on BINANCE.F BTCUSDT 15m the Unit ComboBox set to `USD` refit the pane (`high` about `68.8M`) and the axis read `75M`, `50M`, `25M` (`4108f4be57`). Before that: 2026-11-16, `6bfc742bc8`, a programmatic `OPEN_INTEREST_POSITIONS` on BINANCE.F ETHUSDT 4h: its own pane, 138 rows, `New longs`, `New shorts`, `Longs closed`, `Shorts closed`, `Indicators 2/3`; the dialog's Add raised `indicators` | `Running total` display not driven; spot markets refuse it (source) |
| Official indicators found by the names traders type (`923b75656e`) | `src/constants/indicator-names.ts` | [indicators](./indicators.md) `ind-trader-names` | 2026-11-16, `6bfc742bc8`, `large lot tracker` listed `indicator-name-big-trades-official-big-trades` and `cvd` listed `indicator-name-cvd-official-cumulative-volume-delta` first | the Super Search indicator rows for the same words not driven |
| The Economy tab lists only economic publishers (`e12e19a764`) | `src/utility/symbol-selection/economic-search-request.util.ts` | [ticker bar](./symbol-search-and-ticker-bar.md) `sym-economy` | 2026-11-16, `6bfc742bc8`, the dialog's `Economy` tab listed economic series (India Foreign Exchange Reserves first) and no FINRA short-volume rows | — |
| A long market code in the palette offers Open symbol search; an OSI option code lists its contract (`b68e436042`) | `src/composables/superSearch/queryShape.ts`, `src/composables/superSearch/providers/symbols.ts`, `src/composables/superSearch/osiContractLookup.ts` | [settings](./super-search-and-settings.md) `ss-long-code` | 2026-11-16, `6bfc742bc8`, `AAPL261120C00360000` showed `No results found` over `super-search-result-symbols:open-search-btn` (`Open symbol search for "AAPL261120C00360000"`) | the contract row (`symbols:contract:OPRA\|…`) needs `opra`, dark for a guest |
| Highlights for stand-out bars and the VWAP line's end label (`8f44e9c9cc`) | `src/components/dialogs/DisplaySettingsComponent.vue`, `src/indicators/controls/vwap/vwap-end-label.util.ts`, `src/composables/superSearch/providers/settings.ts` | [settings](./super-search-and-settings.md) `set-highlights` | 2026-11-28, `511ce25e50`: the Chart settings search found `display-settings-row-barHighlights` under `On Screen`; before that 2026-11-16, `6bfc742bc8`, the palette's `settings:toggle:bar-highlights` read `Highlights ON`, then `OFF` after a click, and back; the VWAP plate `VWAP Session 64877.03` sat at the line's end in every frame | the calmer bars on the canvas not compared; the VWAP `Label` switch and the On Screen row's toggle not driven |
| Panes on any side: a pane above the chart, small charts on a side, a profile in its own pane left or right, the Clean look for a pane below, the indicator menu opening whole (`60dffd93ac`, `84779270c4`, `22a097c6ee`, `9a2507f6bf`) | `src/components/chart/place/IndicatorPlaceMenuBlock.vue`, `src/components/chart/place/PaneSidesChrome.vue`, `src/components/chart/IndicatorMenu.vue`, `src/components/chart/place/PlaceTiles.vue`, `src/composables/chart/legend-place-buttons.ts` (`indicator-menu`, `place-menu-block`, `place-map-{left,top,bottom,right}`, `pane-look-{classic,clean}`, `pane-options-door-<id>`) | [indicators](./indicators.md) `ind-pane-sides` | partial, 2026-11-28, `511ce25e50`, under the same override: the one-time hint (`pane-sides-hint`, `Move VRVP off the candles`) and its `pane-sides-hint-right` moved VRVP to `{side: right}` with a `VRVP moved to the right` notice whose `Undo` restored `{side: chart}` (`3da48c22d3`); before that partial, 2026-11-19, `413f86e5af`, under `kiyo.flag-overrides` `{"pane-sides":true}`: the legend `More` menu's place block, and `place-map-right` moved Net Longs & Shorts to a right-hand small chart (`panePlace` `{side: right}`) with no wall for a guest | dark flag `pane-sides` and the engine's `paneSides` capability; since `de043a4789` the move starts from the legend row's place button or `More` (`EdgePlus.vue` is deleted), with a column width grip; the Clean look and a `Current period` scope for volume profiles (`ae7a5da789`) and pane-height restore are not driven; since `d17d75b240` a move that leaves a pane no room toasts `{name} is hidden for space` and the tag `pane-sides-hidden-tag` reads `{count} hidden for space`, any own-pane indicator or script sits left or right (`3a3490d281`), the layout holds through start-up (`6c6788234c`) and the corner buttons clear a side pane (`fc14299761`), source; since `d7ba8f37b4` and `c8eebcd9e1` a small chart's two buttons (`pane-options-door-<id>`, `pane-options-more-<id>`) show while the pointer is anywhere in its pane and pass a wheel to the column, and side panes shrink before a side hides (`e9f04897db`, contract v 9): source, not driven 2026-11-20 |
| Multi-chart layouts: one divider and a Clean look, price scale sync between charts of one market, a seeded pane keeps none of its source's market (`d8a23b47d6`, `e26c584989`, `a8ae7fc0b6`, `3d114a5eeb`) | `src/components/TickerBar/TBLayoutPicker.vue` (`tb-layout-look-{standard,clean}-btn`) | unmapped | live verification pending | the `multi-chart` wall; the palette row `settings:toggle:layout-look-clean` (`Look: Clean OFF`) listed for a guest 2026-11-16 |
| Footprint rows split by time, exchange, or spot and perps (`ed072ca9ac`, `4876cb5953`) | `src/indicators/controls/volume-footprint/FootprintRowSplitPicker.vue` | unmapped | live verification pending | the `volume-footprint` wall |
| TPO block shape (Wide, Square), the time-of-day colour scheme and a row-first hover card (`3974124b9e`, `70f617d947`, `86ebc64c01`; a row-wide hover light, `924073484f`, was reverted by `58bffa0e83`) | `src/indicators/controls/tpoSettingsTabs.ts` | [indicators](./indicators.md) (the TPO bullets) | partial, 2026-11-18, `cff04f9a01`, a programmatic TPO: the Color tab's `Block shape` term card with the reworded Square sentence (`aa8e3f2274`) and the hover card on one block | the Square pick, the time-of-day scheme and the card's layout not compared; leaving `Volume only` restores the volume profile (`eb485636f1`), source |
| Big Trades 0.12.0 to 0.14.0: Glass by default, Solid, candle colours, size beside or inside the bubble; the wrun mark looks (`5ca53ece24`, `2ea15572d9`, `5123080fc9`) | `src/constants/wrun-twins.json` | [indicators](./indicators.md) (Big Trades) | live verification pending | the dialog's Add walls a guest; a programmatic mount not driven 2026-11-16; Big Trades is `0.14.0` since `d14df5186e`: `Size position` offers `Beside`, `Inside` (rounds to fit), `Inside only` and `Inside, full number` (0.13.0's `Inside`), and a size stays inside its bubble under a smaller one (`c18000ee96`), and the default Min value reads the last trading day, on stock Tape charts too (`640d8ac061`): source; the 2026-11-17 no-session lane could not mount it; on 2026-11-18 a bare `addIndicator('BIG_TRADES')` refused (`no indicatorControl registered`: a wrun twin) and the dialog's `big trades` Add raised `indicators`; the ranked default minimum, the Whale lifted above a typed Min and a typed coin or contract size kept on its market (`20bfd15ccc`, `b71bdb8a6d`, `8e99c32598`; `packages/wrun-chart-host/src/utility/wrun/wrun-market-size-rank.leaf.ts`, ring `wrun-market-size-ranked`): source, the 2026-11-20 lane had no catalog |
| The legend's pause mark for paused indicators and its card (`9bb9d62a38`) | `src/components/chart/PausedIndicatorsCard.vue` | unmapped | live verification pending | needs a market that refuses a saved indicator |
| A fresh liquidation heatmap opens with its profile beside the tiles, in the candle colours (`57fb0ba0d3`, `84945e9593`) | `src/composables/useHeatmapControls.ts`, `src/utility/chart/heatmap-profile-look.util.ts` | unmapped | live verification pending | a market offering the Hyperliquid heatmap kind |
| Iceberg bead strings on the chart and the Chart marks setting (`6771ce3132`) | `src/components/orderbook/ChartMarksPicker.vue` | unmapped | live verification pending | `isL3Entitled()`: Plus, CME, live |
| The script editor names the function, line and bar a draft Indicator tripped on and marks the whole statement (`bfd3b8bf97`, `3d4e84942c`, `6ebd427ce4`, `495697b685`, `2658296f51`) | `src/utility/scriptEditor/wrun-trap-replay.controller.ts`, `src/utility/scriptEditor/runtime-lint-marks.util.ts` | [editor](./script-editor-and-kscript.md) | live verification pending | the editor's write paths wall a guest (`tb-editor-toggle-btn` raised `Indicator Editor` 2026-11-16) |
| The stock Tape's option flow picks any kept trade date; a one-share print says `1 share` (`f18d30947c`, `ed3f299184`) | `src/components/trades/StockTapeRows.vue`, `src/components/trades/StockTapeDarkPool.vue` | [panels](./right-side-panels.md) `rp-tape` | live verification pending | a printing stocks gate (`stock-tape-option-flow-range-btn`); the 90-day dark pool source is switched off (`21a8dc06cf`) |
| Agent trading opens from the hub account menu, the accounts menu and search (`d3a6f8a893`) | `src/composables/superSearch/providers/agents.ts` (`agent-trading-arm`) | unmapped | live verification pending | a connected wallet or a Binance or Bybit key |
| Draw a trade on the chart to fill the ticket; a decluttered ticket with filled tags on the order preview (`68f0bcc314`, `c9c5493872`, `a99000cab7`, `792a31b1ea`) | `src/composables/superSearch/providers/panels.ts` (`DrawTrade`), the trade rail (`hl-ticket-draw`, `hl-ticket-risk`) | [drawing tools](./drawing-tools.md) `dt-position-bar` (the order button) | the guest absence only, 2026-11-24, `8cd7ad448e`: Super Search `draw a trade` listed no row | a signed-in session and a trade rail; since `a5150f09ed` the `draw-to-trade` flag is gone and the Draw button and its row show for every signed-in account (`isSignedInSession()`) |
| The gateway's request allowance follows the plan, split across this browser's tabs (`a69aa14213`) | `src/workers/constants/gateway-plan-budget.ts`, `src/constants/pacer-profiles.ts` | unmapped | live verification pending | worker-internal, invisible; a guest is metered as free |
| Broker round 2026-11-16: NinjaTrader reconnect in about 3 s and parked on a hidden page, bracket trailing stops, ledger holds, Breakeven and Reverse holds, Rithmic's refused list, Bybit isolated margin, paper market exits from the fill (`01148dccae`, `6024777a28`, `0650ad1be7`, `360ef9788c`, `4ef2cd49a6`, `ca9cd7d816`, `ddc4873a49` and more) | `src/utility/trading/`, `src/utility/futures/`, `src/components/trading/`, `src/components/futures/` | unmapped | live verification pending | broker sessions; round 2026-11-17 (source): a breakeven is refused when the stops together, or one stop, exceed the position (`93cdcb7566`, `e3ce86acb7`); a typed contract count or tick distance is read whole on its text (`f0d74ccea6`, `43866d4b69`, also the Hyperliquid legs); a reverse's close outcome stays open through another fill (`72fdb13ab8`); the Hyperliquid account picker goes through the wallet connector (`b99de16e73`) |
| The header price, its popover and the tab title print at the chart's Value Precision (`8683fb99d7`, `8733808579`) | `src/utility/chart/market-price-text.util.ts`, `src/components/TickerBar/TBMarketStats.vue`, `src/components/dialogs/MainChartSettingsComponent.vue` | [symbol search](./symbol-search-and-ticker-bar.md) `tb-price-precision` | 2026-11-17, `60b7e6b190`, COINBASE BTC-USD `64,882` at Integer, `64,882.1` at Manual 1, `64,882.0800` at Manual 4, `64,882.08` back at Default, `document.title` the same | the popover and the phone header not read; BTC.D source only |
| TPO's POC `Thickness` stays in the form while any POC line draws (`f8ebe47323`); a session volume profile keeps its POC mark on thin rows (`84ac56af37`) | `src/indicators/controls/tpoSettingsTabs.ts` | [indicators](./indicators.md) (the TPO bullets) | 2026-11-17, `60b7e6b190`, POC off hid `Thickness`, the Volume tab's Volume profile (its POC on) brought it back with the POC still off | the prior-session POC case and the thin-row POC mark (engine, pixels) not driven |
| Footprints, CVD, Volume Delta and VWAP on session custom sizes on CME and US stock charts (`1ce50459b0`) | `src/utility/chart/pane-interval.util.ts`, `src/utility/chart/typed-session-venue.util.ts` | unmapped | live verification pending | needs a CME or US stock chart with a session custom size; footprints take 4m 6m 8m 20m 40m 90m 3h and refuse 9m 12m 16m 18m 80m (source) |
| The heatmap's cross-section pane mounts at chart load and keeps its place (`8247932d12`) | `src/utility/chart/heatmap-cross-section.util.ts`, `src/store/chart.add-indicator.ts` | unmapped | live verification pending | the heatmap is behind `ORDERBOOK_HEATMAP`; needs a session with it and a reload |
| An empty Liquidations pane's chip reads `No liquidation data for this exchange` (`b9304f474d`; the legend sentence reverted, `87683be1e9`) | `src/utility/chart/indicator-status-chips.util.ts` | [indicators](./indicators.md) (the gated-pane note) | live verification pending | needs a derivatives venue with no liquidation feed; a spot pane is gated hidden |
| CME Order Book Profile prints whole contracts and hides `Volume decimals` (`8733808579`) | `src/indicators/controls/orderbook-profile/OrderbookProfileSettings.vue` | unmapped | live verification pending | needs the CME plane |
| Funding Rate's value tags hold through a new candle (`041d842151`) | `src/indicators/controls/funding-rate/index.ts` | unmapped | live verification pending | only visible at a bar roll on a perp; engine-side |
| A phone `Magnifier` switch beside the Draw by holding pen (`d3537e5ac1`) | `src/components/chart/DrawMagnifierChip.vue`, `src/composables/toolsSidebar/useDrawMagnifier.ts` | [drawing](./drawing-tools.md) `dt-magnifier-chip` | live verification pending | phone layout only (`isMobile`, not simple mode); not reachable at 1440x900 |
| A page load rebuilds the panes a newer server copy changed in place, and a workspace switch builds the newer copy instead of waiting (`cc0f554e8b`, `8685305a34`) | `src/utility/chart/swr-behind-pane-heal.lazy.ts` | unmapped | live verification pending | needs a signed-in saved workspace with a stale device copy |
| A Dark or Light flip recolours indicator palettes and profile level lines (`3deefef41d`, `aee367890b`, `70d4c23da5`, `af3807ab99`) | `src/composables/chart/useChartTheme.ts`, `src/utility/indicators/level-line-ink.util.ts` | [indicators](./indicators.md) (the TPO bullets) | 2026-11-18, `cff04f9a01`, a programmatic TPO: `pocColor` `#000000` to `#FFFFFF` and `vahColor` and `valColor` `#505050` to `#B0B0B0` on `themes:mode:dark` | other palettes and a template's edited mark not driven; Gray and Cream wall a guest |
| Chart hover cards hide while a chart menu is open (`b848bc77ab`) | `src/utility/chart/chart-menu-open.leaf.ts`, `src/utility/chart/chart-hover-cards.util.ts`, `src/components/chart/ChartContextMenus.vue` | [indicators](./indicators.md) (the TPO bullets) | 2026-11-18, `cff04f9a01`, a TPO cell card hidden on a right-click, kept hidden under pointer moves, back after `Escape` | the level badge card (L3: Plus, CME) and the TPO period menu not driven |
| The cursor button shows the remembered cursor after a reload (`6731e838d1`) | `src/composables/toolsSidebar/tool-group-memory.ts`, `src/components/toolsSidebar/FloatingToolbar.vue` | [drawings](./drawing-tools.md) `dt-cursor-memory` | 2026-11-18, `cff04f9a01`, Arrow picked, a full reload, `toolbar-item-default-icon-btn` still the arrow glyph and `defaultCursorMode` `default` | the floating toolbar leaving the memory alone after a drawing tool not driven |
| Ctrl, Cmd and Alt digit chords go to the browser, except Cmd or Ctrl 1 to 9, which the layout tab strip takes since `defcf26546` (see the layout tab keys row); a bare or Numpad digit picks an interval (`f0e506ecaf`) | `src/utility/keyboard/bareKey.ts`, `src/pages/chart.vue` | [ticker bar](./symbol-search-and-ticker-bar.md) `tb-digit-keys` | 2026-11-21, `92f4a841ef`, a guest JWT: a bare digit no longer switches the interval: it opens Super Search with the digit typed and `Enter` switches (`5` then `Enter` gave `5m`). Before that: 2026-11-18, `cff04f9a01`, COINBASE BTC-USD: `Alt+5` left `1h`, a bare `5` switched to `30m` | `30e7cf86f1` replaced the bare-digit switch; `Shift` with a digit cannot be shown by the harness (the synthetic key carries the digit), and `Alt` with a digit was not re-driven. Earlier: Ctrl and Cmd chords not driven (the browser owns them) |
| Number fields are typed only: no minus or plus buttons, Up and Down step (`8d41a00a97`, `cf2b614cd1`, `cff04f9a01`) | `src/components/common/NumberInput.vue` | [indicators](./indicators.md) (the TPO bullets) | 2026-11-18, `cff04f9a01`, the TPO card's `-valueAreaPercentage-number`, `-pocThickness-number` and `-ibrMinutes-number`: bare inputs, `inputmode` `decimal`, no stepper buttons | 2026-11-20 on `7c937b0a1f`: the indicator settings number (`ScrubNumber.vue`, `76c1ff02fe`) is a text field, driven on VWAP (first click selects, `12345` shows `12,345`, `Enter` clamps to 500, `ArrowDown` steps to 499; see `ind-number-field`); the `k`, `m` and `e` suffixes, a pasted `$1,000,000` and the removed drag are not proved; the heatmap Intensity grid (`orderbook-heatmap` wall), the editor's font size and the trade tickets need a session; the iPhone keypad for negatives is phone-only |
| The footer connection card says the network state in words; order tickets mark a slow network (`2ad3af4310`) | `src/components/footer/connection/ConnectionStatusDialog.vue`, `src/composables/live/useNetworkPace.ts`, `src/components/trading/TradeNetworkMark.vue` | [boot](./chart-boot-and-data-plane.md) `boot-connection-card` | 2026-11-18, `cff04f9a01`, `footer-connection-btn`: `Connected`, `data-net` `good`, `Orders and prices arrive on time.`, `connection-leg-ping` `Ping 13 ms`; no `trade-network-mark` | the `slow` words need a slow network; the mark sits on desktop ticket title bars (a session) |
| The index and yield venue (stock indices, the dollar and volatility indices, US Treasury yields), first in search with one tile per instrument, official bars at 1D and wider (`1f0376b484`, `c5a38eda7c`, `79193f352b`, `475799e3e8`, `56d8995c7d`) | `packages/wrun-chart-host/src/utility/chart/index-otc.leaf.ts`, `src/utility/symbol-search-v2/index-otc-leads.util.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-index` | 2026-11-19, `413f86e5af`, a guest: `dxy` led with `asset-row-USD Index\|7-btn` and opened INDEX DXY 1h (252 bars); `us2000` led with two `Indices` tiles; `us10y` with `US 10Y Yield` | since `03b9fb5888` `GUEST_DEFAULT_FLAGS` lists `indices-otc: true`, so guests get the venue signed-in accounts have had since 2026-11-17; the flag row stays the signed-in kill switch; official bars at 1D and wider were not checked |
| A bar before 1970 decodes from the signed wire time and is never drawn in the future (`7bfaa1cf8f`) | `src/utility/common/wire-timestamp.util.ts`, `src/workers/series/v2-series-adapter.ts` | unmapped | live verification pending | a series with rows before 1970 (the index venue, dark; an economic series with such rows was not looked for) |
| A delayed stock chart reads its history in one window and pans back in one padded request; the load line no longer waits on the Tape's Dark pool (`bcf619d9d9`, `677794203d`, `6d6e7e66fb`) | `src/instances/titan-charts.ts`, `src/utility/chart/pane-settle-work.util.ts` | unmapped | live verification pending | guest-reachable on NVDA; on 2026-11-18 the lazy-load ring dump came back empty, so the request count was not read; since `2b74735d11` a delayed stock opened mid-minute draws a right first candle (`src/utility/chart/tape-window-true-up.util.ts`), source |
| An om series chart is named by the series title, a watch-sourced one with its watch beside it (`3c942b94dd`) | `src/composables/chart/om-target-name.ts`, `src/store/omSeries.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-om-series` | live verification pending on `main` (driven 2026-11-17 on the unmerged branch, seeded) | the om daemon's `setSeries` and the `feeds` flag; a guest has no om series |
| A chart with no stored choice shows the candle countdown; an explicit off stays off; a calendar interval shows none; since `fc0f54ec54` a delayed feed shows it on a clock that runs behind by the served delay (`de94b0271b`) | `src/utility/titan-charts/main-control-defaults.util.ts`, `src/utility/chart/candle-countdown.util.ts` | [boot](./chart-boot-and-data-plane.md) `boot-countdown` | 2026-11-28, `511ce25e50`, COINBASE BTC-USD 1m: `00:02` at `:58`, `00:01` at `:59.532`, no tag at `:00.246`, `00:58` at `:02` (engine `1329.115`, `67ecabd28f`: never `00:00` while the bar is open); before that 2026-11-20, `7c937b0a1f`, the calendar hold: HYPERLIQUID.F BTC on `1M` showed no countdown under the price tag and `36:12` back on 1h; before that 2026-11-19, `413f86e5af`, `11:02` under the price on COINBASE BTC-USD 1h, `10:23` on INDEX DXY 1h, `38:40` on AAPL 1h | the delayed-feed countdown is source only (the stocks and CME planes are unrouted on this seat); no word beside the countdown says it runs behind; the weekly `0d 00h` fix and the rounded market events and maintenance countdowns (`aa3ffa1b18`) are source only; since `f7398d136e` the corner reads `aria-pressed` `false` while the countdown is held and its tooltip says why (source, 2026-12-19) |
| The Indicators slot card lists which indicator holds which slots (`52a152326b`) | `src/components/TickerBar/TBIndicatorSlotsTip.vue`, `src/utility/chart/slot-tip-rows.util.ts`, `src/composables/chart/useIndicatorSlotRows.ts` | [indicators](./indicators.md) `ind-limit` | partial, 2026-11-19, `413f86e5af`: `2 of 3 slots 1 left` with no rows for two one-slot indicators | the rows show only when an indicator holds no slot or several; not driven |
| A selected Long or Short Position gets a one-pill bar (Risk, Settings, More, Remove; Lock and Templates in More; an order button that drafts an order with its exits for a trader) (`a46a35a692`, `b899aa9439`, `90ebc15657`, `b5759d01d6`) | `src/components/chart/ToolQuickBar.vue`, `src/components/chart/ToolQuickBarOrderButton.vue`, `src/utility/chart/position-order.util.ts` | [drawing tools](./drawing-tools.md) `dt-position-bar` | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): `tqb-lock-btn` led the More menu on other drawings too. Before that: 2026-11-19, `413f86e5af`, a guest: `Risk 25%` to `Risk 10%` through `tqb-risk-input`, More with `tqb-lock-btn` and `tqb-templates-btn`, no `tqb-order-btn` | the order button and its draft need a signed-in trade rail (`isTradeOffered`) |
| A picker tool (Emoji, Icon, Image) closed with nothing picked is put down and the toolbar returns to the cursor (`91f480aa42`) | `src/composables/toolsSidebar/useToolSelection.ts`, `src/components/dialogs/GlyphPicker.vue` | [drawing tools](./drawing-tools.md) `dt-picker-settle` | 2026-11-19, `413f86e5af`, the Emoji button lit while its picker was open and unlit after `Escape`, the cursor lit | the click-outside and image-dialog paths are source only |
| A grouped Tape holds the settings its rows do not read, with `Applies to Each trade` (`f373fcd41e`) | `src/components/trades/StockTapeSettingsMenu.vue`, `src/utility/trades/stock-tape-settings.util.ts` | [panels](./right-side-panels.md) (the Tape's held settings) | 2026-11-19, `413f86e5af`, the crypto Tape: fade, emphasize, tags, size, venue, time and hide-under disabled; row color, Liquidations and Sound live | the stock Tape's own lines need the stocks gate routed |
| The stock Tape's Dark pool and Option flow carry a size chip with six sizes; the Dark pool floor can go under $1M (`2a551574a0`) | `src/components/trades/StockTapeDarkPool.vue`, `src/components/trades/StockTapePanel.vue`, `src/composables/trades/useTapeDock.ts` | [panels](./right-side-panels.md) (the docked sections) | live verification pending | the stocks gate routed and answering (unrouted on this seat) |
| A typed volume threshold (footprint, volume profiles, TPO, Open Interest Profile) is bound to the market it was typed on; another market takes its own remembered value or the default (`4244be42a4`, `4df78d7081`, `e9a39d360c`, `372b97c14a`) | `src/utility/chart/market-bound-threshold.util.ts`, `packages/wrun-chart-host/src/settings-templates/market-bound.ts` | unmapped | live verification pending | a typed threshold and a market switch; a refusal logs ring `market-bound-refused` |
| Implied volatility draws a daily at-the-money line (1 week, 1 month, 3 months) on CME futures and options, OPRA contracts and US stocks, not only Deribit (`b4ecc39169`) | `src/constants/options-panel.constants.ts`, `docs/features/indicators/options-overlays.md` | unmapped | live verification pending | the Options door is signed-in only; the stocks and CME planes routed; since `92a001c141` Skew (`SKEW_TICKER`, one 25 delta 1 month line) and Put/Call Ratio (`BINANCE_PUT_CALL_RATIO`) draw on stock and CME charts too, with the crypto coin and venue fields hidden (`src/indicators/controls/governed-options-pane.util.ts`, `src/constants/tradfi.constants.ts`): source |
| An indicator pane set to a Manual scale keeps its mode and range through an add or restore (`eaf3d6c1eb`) | `src/store/chart.add-indicator.ts` | unmapped | live verification pending | a Manual scale set from the pane's scale menu, then a reload |
| A heatmap row's colour range is keyed to its market and settled at every door, including a scale from another tab; the debug dump reports how the range fits its data (`de0839e01c`, `df942daf3f`, `d93bb27f3a`, `467bd9be16`, `9851098386`) | `src/utility/chart/heatmap-scale-key.util.ts`, `src/utility/chart/heatmap-scale-door.util.ts`, `src/utility/chart/heatmap-scale-fit.util.ts` | unmapped | live verification pending | a typed heatmap range and a market switch; dump verdict `heatmapScaleFit`, ring `heatmap-scale-settled`; since `d01c1b0ff3` a row with no market stamp keeps its saved brick size (source) |
| Layouts: a Featured row of templates in Explore and the + menu, led by Month and Year Profiles; a template names the view it opens at; community layouts with side panes are marked; a My Layouts row keeps its chart's market (`1927324a66`, `f5a88776f1`, `b1e59f5488`, `090d6a2047`, `1bd26c6105`) | `src/components/layouts/explore/ExplorePane.vue` (`layouts-featured`), `src/components/GlobalNav/workspace-tabs/WorkspaceNewTabMenu.vue` (`workspace-new-tab-menu-template-<id>`), `src/utility/layouts/featured-templates.util.ts`, `src/components/layouts/my-layouts/MyLayoutsPane.vue` | unmapped | live verification pending | the `workspace` wall; a signed-in session |
| Pane heights restore exactly after a reload, a resize preview drag cancels on `Escape`, and a right-side panel resize previews its bar and lays the grid out once on release (`4b14d3a47f`, `e11e815698`, `0e25d14987`, `f82055acd4`) | `src/utility/chart/offchart-grid-heights.util.ts`, `src/utility/dom/resize-preview-drag.util.ts`, `src/components/panels/PanelChrome.vue` | unmapped | live verification pending | a pointer drag on a divider or panel edge |
| A Polymarket chart reads chance in its chart menu, alert level (`22.9` stores 0.229, offsets in points) and layouts list, and its price scale never repeats a label (`5540f8b5a0`, `7bb0fe23b7`) | `src/components/chart/ChartContextMenu.vue`, `src/components/alert/AlertCreateForm.vue`, `src/utility/titan-charts/chart-init-config.util.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-predict` | live verification pending | a Polymarket chart from the Predict tab; the alert part meets the guest alert gap |
| A prediction market's Orderbook header follows the market's outcome list, and `This market has been resolved` shows only on the venue's answer (`fef2f16f7b`, `e4ff8938c5`) | `src/composables/orderbook/usePredictionOrderbookSelection.ts`, `src/utility/orderbook/book-empty-frame-recheck.util.ts` | unmapped | live verification pending | a Polymarket chart and the Orderbook |
| Futures: the smaller contract pick is kept per market with a size per contract and a cap for micros (`5d495c7aa3`) | `src/composables/futures/futures-contract-pick.ts`, `src/store/futures-contract-picks.ts`, `src/composables/superSearch/providers/settings.ts` (`trade:futures-max-contracts-micro`) | unmapped | live verification pending | a signed-in broker ticket |
| A trade ticket keeps the exits the trader set and a right-click order carries them; a paper ticket states its buying power; the Hyperliquid menu's limit draft sits on the price grid (`bf58f6e002`, `a35560e74e`, `45d6f340fd`, `476f1a3b1e`) | `src/components/chart/ChartMenuOrderCard.vue`, `src/components/hyperliquid/trade/HLTradeTicketPanel.vue` (`hl-ticket-buying-power`) | unmapped | live verification pending | a signed-in trade rail (`trading-hub`); since `2426af0110` the ticket fills its size from the chosen size and the Trade menu has a One-click switch (`trading-hub-account-menu-one-click`, Super Search `one-click-trading`; on 2026-11-20 a no-session `one click trading` search listed nothing), since `18843c8e4d` a right-click on a routed futures pane sends an order without the ticket (`chart-ctx-order-buy`, `-sell`, `chart-ctx-size`), and an unknown point value is never a dollar a point (`d2bede84fe`): source, see the panels guide |
| A tool search finds a drawing tool or a toolbar switch by name: `;`, the toolbar magnifier or a letter typed over the toolbar opens it, `Return` arms the pick, and picks feed a Recent group (`9a0ab7a3cf`) | `src/components/toolsSidebar/ToolSearchPanel.vue`, `src/composables/toolsSidebar/useToolSearch.ts`, `src/store/tool-search.ts`, `src/store/tool-recents.ts` | [drawings](./drawing-tools.md) `dt-search` | 2026-11-20, `7c937b0a1f`, `;` opened `tool-search-panel`; `channel` ranked Parallel Line first and `Enter` armed it (`lastPick` `ParallelLine:Tool`); `zzzz` read `No tools match`; `magnet` flipped the switch to `Magnet On`; a bare `c` over the toolbar opened it with `c` typed | the floating toolbar's magnifier, the Favorites group and the other three switch rows not driven |
| A Fibonacci, Gann or pitchfork drawing takes one colour (Auto, Up, Down or a pick), with level chips, `Color each level` and a built-in `Classic` template (`8ebbd28367`, `694c096f0c`) | `src/components/objects/LevelsInkSwatches.vue`, `src/components/objects/LevelChips.vue`, `src/components/objects/levels-ink.util.ts` | [drawings](./drawing-tools.md) `dt-levels-ink` | 2026-11-21, `92f4a841ef`, a guest JWT: with Down picked, `tool-levels-each-toggle` set `levelsInk` `each` and a second click restored `down` (`b50b05eb21`). Before that: 2026-11-20, `7c937b0a1f`, a Fibonacci Retracement: `tqb-levels-ink` with no `tqb-swatch` rows, `levelsInk` `text` to `up`, 24 chips, the toggle to `each`, `down` then `Classic` back to `each` | a picked colour (`custom`), the recent swatches, and the Gann and pitchfork families not driven |
| Every placed drawing point sits on a candle; a pasted drawing and a typed time keep the candle they name (`0ebad54604`, `f713057a3e`, `ab955b9c1d`) | `src/utility/chart/candle-hold.util.ts`, `src/composables/chart/drawing-paste-coords.ts`, `src/instances/titan-charts.ts` | [drawings](./drawing-tools.md) `dt-points` | 2026-11-21, `92f4a841ef`, a guest JWT: a time field typed as `16 Nov 1640` stored 16:40, `17 Nov 2031` stored 20:31 and `17 Nov, 2025` stored the year 2025 (`3f595bf2dc`). Before that: 2026-11-20, `7c937b0a1f`, a free trend line on COINBASE BTC-USD 1h stored whole-hour times with `xSpace` `bar` (magnet off); a typed `12 Nov 09:25` stored 09:25 with `xSpace` `bar` | a pasted drawing and a free point's hold across an interval switch not driven |
| A position drawing that price never traded reads `No entry`, one reaching the newest candle stays planned, its fill reaches the picked colour at 100% opacity, and its Qty uses the market's point value (`c8f7198d15`, `b97785739f`, `34ee9e4e42`) | `src/utility/chart/position-levels.util.ts`, `src/utility/chart/sizing-market.util.ts`, `src/components/objects/ToolPositionSizingSection.vue` | [drawings](./drawing-tools.md) `dt-position-bar` | 2026-11-21, `92f4a841ef`, a guest JWT: a Long Position stored `71297.33`, `65590.51` and `68443.92`, two-decimal printed prices (engine `1329.70`, `1329.71`); magnet, Cmd and log scale not driven. Before that: 2026-11-20, `7c937b0a1f`, a Long Position above price read `Long R/R 1.00 Qty 0.1106` with no `TP hit`; one in the past read `No entry`; Opacity `100` set `backgroundOpacity` 100 and a saturated fill | the Qty on a CME contract (a routed CME pane and an engine with `setSizingMarket`); the Opacity row on the other seven tools |
| Drawing settings show every number row as a boxed field (`81b587279f`) | `src/components/objects/ToolRowNumber.vue` | [drawings](./drawing-tools.md) (Driving, the number rows bullet) | 2026-11-21, `92f4a841ef`, a guest JWT: the position card's Risk row: a cleared field kept `25` on blur and `2.5` with `Enter` stored `2.5` (`31745dcee1`). Before that: 2026-11-20, `7c937b0a1f`, a trend line's `tool-props-lineWidth-stepper` (`2`) and `tool-props-fontSize-stepper` (`14`) | the Highlighter's wider card not opened |
| A legend row shows its buttons (Hide, Settings, Remove, Move to, More) only under the pointer and keeps them while its menu is open; guide, copy, code, fold, pin and add-alert sit in More (`e19acd9a19`, `48ca667bbe`, `3bdbb07b7b`, `d7a8e30b80`) | `src/utility/chart/legend-row-flags.util.ts`, `src/utility/chart/legend-expanded-button.util.ts`, `src/components/chart/IndicatorMenu.vue` | [indicators](./indicators.md) `ind-legend-row` | 2026-11-21, `92f4a841ef`, a guest JWT: on the Net Longs & Shorts row the `More` menu listed seven rows and `Escape` closed it (`fa03fc2b92`). Before that: 2026-11-20, `7c937b0a1f`, the VWAP row: control pane `hidden` at rest, `visible` on hover with Hide, Settings, Remove and More; `indicator-menu` with Settings, Copy, Move to new pane, Show on, Remove; `aria-expanded` kept the row shown | the Move to button (dark `pane-sides`), an armed alert bell on the row, a lone pane's whole-pane hover, a script row's Guide and Code rows |
| `Latest` and `Reset view` slide to a near target and cut to a far one; a person's own pick of Auto eases the price range back (`0cb582eb9f`, `02de83a38a`, `ad91c24b3b`) | `src/utility/chart/camera-glide.util.ts`, `src/utility/chart/chart-motion.util.ts`, `src/components/chart/ChartNavOverlay.vue` | [boot](./chart-boot-and-data-plane.md) `boot-glide` | 2026-11-20, `7c937b0a1f`, `Alt+Shift+ArrowRight` after a drag back: five intermediate windows over about 500 ms with Lite charts off, one step with Lite on | `Reset view`, a far target's cut, the Auto ease, OS Reduce Motion |
| Main dialogs and the Cmd+K search open whole in one frame; tips share one wait, menus and toasts move on one short motion, buttons answer the press, and regions beside the chart land in one frame (`7fb07230c6`, `1df95642d2`, `28f0ccf993`, `3bcabc05ec`, `8442a67498`, `5aa3b645e1`, `f34498d0e3`, `adbe723b79`) | `src/styles/dialog-entrance.scss`, `src/styles/press.scss`, `src/utility/dom/tip-wait.util.ts` | [Super Search](./super-search-and-settings.md) `ss-rows` (the first frame) | 2026-11-20, `7c937b0a1f`, partial: at insert the Super Search overlay and field read `opacity` 1 and `animation-name` `none` with no `entered` class, and the Indicators dialog's overlay, container and content read `animation-name` `none` | live verification pending for the tips' 300 ms first rest and 400 ms warm window (`tip-shown`), the 140 ms press, toasts, the side regions and the at-once settings redraw |
| The Indicators dialog offers the stop loss question only where its answer can run (`7c937b0a1f`) | `src/utility/chart/indicator-ask-questions.util.ts` | [indicators](./indicators.md) `ind-ask-tiles` | 2026-11-21, `92f4a841ef`, a guest JWT: HYPERLIQUID.F BTC listed `indicator-ask-question-derivatives` (`Where are stop losses piling up?`); BINANCE.F BTCUSDT listed `delta_cvd`, `volume_profile` and `macro_flows` with no such tile. A tile was not clicked. Before that: live verification pending | 2026-11-20: no `indicator-ask-question-derivatives` tile on BINANCE.F ETHUSDT or on HYPERLIQUID.F BTC, where it should show; the lane had no catalog, so the positive case needs a lane whose backend answers |
| The developing session profile rolls to the new session at the session open (`ee338ca88a`) | `src/indicators/controls/developing-session-profile/index.ts`, `src/utility/chart/dsp-session-window.util.ts` | unmapped | live verification pending | a session-bearing chart (stocks or CME, unrouted here) across a real session open; rings `dsp-session-roll`, `dsp-session-roll-wait` |
| An indicator's coarser Timeframe draws on stock, forex and index charts, and a `1W` Timeframe reads weekly candles (`c9aa8fde68`, `77575cedb5`) | `packages/wrun-chart-host/src/utility/wrun/wrun-run-interval.util.ts`, `src/utility/chart/kscript-source-window-mode.util.ts` | [script editor](./script-editor-and-kscript.md) (the intro note) | live verification pending | a mounted built-in on a stock, forex or index chart (the Add needs a session and a catalog) |
| Live CME dollar figures (Volume Delta, the stats panels, the Scanner, DOM big lots, footprint Big trades) are priced at the contract's point value, and an unpriced contract shows no `$` (`974097bcb2`, `d2bede84fe`) | `src/utility/chart/cme-units.util.ts`, `src/utility/chart/footprint-big-trades.util.ts`, `src/services/live-feed.service.ts` | [panels](./right-side-panels.md) (Driving, the CME dollar figures bullet) | live verification pending | a routed CME pane |
| A member moved from annual Plus to Ultimate gets a `4.57.0` notice at boot and an `Add a year` control on the plans page (`ebbd08ef1d`) | `src/components/banners/MovedToUltimateHero.vue`, `src/components/banners/MovedToUltimateLimits.vue`, `src/composables/billing/useAddYearWindow.ts`, `src/utility/plan/moved-to-ultimate-news-gate.util.ts` | [Super Search](./super-search-and-settings.md) `plans-page` | live verification pending | a signed-in moved member; on 2026-11-20 a no-session `/chart/plus` had no `console-subscription-add-year-*` node and Release Notes had no `4.57.0` row; since `2a9b9d4e9c` the notice's hero is a member card that flips from Plus to the top plan (`MovedToUltimateCard.vue`), and customer copy names that plan Max (`0ebf5de381`), source |
| New chart share links use `share.openmarket.xyz` (`c464a2f371`) | `src/environment/index.ts`, `src/utility/screenshot-link.util.ts` | unmapped | live verification pending | a signed-in screenshot (`screenshot` wall for a guest): `screenshot-copy-link-btn` |
| A script plot of a near-neutral colour is lifted to grey, not pure red (`e72a775508`) | `src/utility/common/color-math.util.ts`, `src/utility/chart/kscript-contrast-guard.util.ts` | [script editor](./script-editor-and-kscript.md) (the intro note) | live verification pending | a mounted script with a near-neutral plot colour |
| Buy live-data add-ons (CME futures, US stocks, US options) in one bag on the plans page (`2bf8b7cd57`) | `src/components/market-data-bag/MarketDataBagBar.vue`, `MarketDataBagSheet.vue`, `src/pages/console/components/plans/ExchangeDataSection.vue` | [settings](./super-search-and-settings.md) `plans-page` | the wall only, 2026-11-24, `8cd7ad448e`: `Live exchange data` now sits above `Compare features` and holds three cards, CME futures, US stocks and US options (`console-subscription-opra-addon-card`, `$4.95/mo`, `Without it: 15 min delayed`); the US stocks card's `Monthly`/`Yearly` switch read `$19/mo` and `Billed $228 a year.` on Yearly; a guest's `console-subscription-opra-addon-cta-btn` raised `Purchases` and the bag stayed at `0 add-ons`. Before that, the wall only, 2026-11-21, `92f4a841ef`: the bag bar read `0 add-ons`, `$0/mo`, `Continue`, and a guest's `console-subscription-stocks-addon-cta-btn` raised `Purchases` (`billing`) | the bag's count, sheet, checkout and return (`MarketDataBagReturn.vue`) need a signed-in account; since `72628180ca`, `9380ec3b8c` and `784eeb5207` the plan rides the same cart (`market-data-bag-bar-plan`, sheet title `Cart`), payment comes first and the exchange forms follow the paid return, and Get Plus or Get Max asks about live data (`PlanAddonAskDialog.vue`): all signed-in, source only |
| The top plan is named Max in customer copy; a Max holder gets the plan's own look (`0ebf5de381`, `ad5a38e0d5`) | `src/components/common/UltimatePlanName.vue`, `src/utility/plan/plus-sheet-copy.util.ts` | [ticker](./symbol-search-and-ticker-bar.md) `tb-interval`, [settings](./super-search-and-settings.md) `plans-page` | partial, 2026-11-21, `92f4a841ef`: a guest's custom size sentence read `Custom sizes are part of Plus and Max` (gone since `7248dba544`: on 2026-11-26 the same override read `Use 20m`); the guest plans page held neither `Max` nor `Ultimate` | a Max card, the holder's look and the limit messages need a signed-in account; the tier id stays `ultimate` |
| Black Friday 2026: a self-opening `4.58.0` card, a sale card on the footer plan chip and a Super Search row, each opening the sale page (`3686b10ead`, `21e174ae02`, `ba6a52c0a7`) | `src/components/banners/BlackFridayTakeover.vue`, `src/components/footer/FooterSaleCard.vue`, `src/utility/promotions/black-friday.util.ts` | unmapped | removed: `41ad78a27b` deletes the card, the footer sale card and the search row (source, 2026-12-23) | none; the plans page's sale is gone too (`80d73b5819`) |
| A bare `T` over the chart types a symbol; the trade rail's key is `Alt+Shift+T` (`ef98d427d4`) | `src/composables/trading/tradeRailKey.ts`, `src/constants/keymap.constants.ts` | [ticker](./symbol-search-and-ticker-bar.md) `tb-type-symbol` | partial, 2026-11-21, `92f4a841ef`: `t` opened the V2 dialog with `T` typed; `Alt+Shift+T` changed nothing for a guest; the palette's `Trade panel` row showed `⌥ ⇧ T` | the rail's toggle needs a session where Trade is offered |
| `Escape` closes the top bar's hover menus, a menu nested in a top bar panel and the indicator menus, top surface first (`09c2e1ef47`, `8df3506836`, `fa03fc2b92`) | `src/composables/useOneOpenMenu.ts` | [ticker](./symbol-search-and-ticker-bar.md) header, [indicators](./indicators.md) `ind-legend-row` | 2026-11-21, `92f4a841ef`: `Escape` closed the interval dial and a legend row's `More` menu | the chart type, layout, create and profile menus, the nested templates menu, the merged-pane menu and the signal dropdown are not driven |
| The symbol button keeps one fixed seat, so the interval buttons do not slide on a symbol change (`9c5a2b92b4`) | `src/components/TickerBar/TBSymbolButton.vue`, `src/styles/ticker-bar.scss` | [ticker](./symbol-search-and-ticker-bar.md) `tb-symbol-seat` | 2026-11-21, `92f4a841ef`: `tb-symbol-info-btn` 178 px on COINBASE BTC-USD, BINANCE.F BTCUSDT, BINANCE.F ETHUSDT, HYPERLIQUID.F BTC and AAPL on Trades | a Pulse token and a market with no logo are not driven |
| Hide all and Lock all drawings keep the account's own lines painted and movable (`9a6976da1d`) | `src/utility/chart/drawing-lock.util.ts`, `src/instances/titan-charts.ts` | [drawings](./drawing-tools.md) Gotchas | live verification pending; 2026-11-21 the engine listed `hostToolIdPrefixes` (`hl:`, `cex:`, `futures:order:` …) | needs a connected account with a working order; the toolbar's show/hide button ran its group's last pick, not a drawings hide |
| A replay keeps running, with a toast, when the new interval's candles do not reach the anchor (`671529a5bb`) | `src/replay/useChartReplay.ts`, `packages/wrun-chart-host/src/replay/replayLadder.ts` | [panels](./right-side-panels.md) (source note) | live verification pending | Replay stops at a guest's `chart-actions` wall (re-driven 2026-11-21) |
| The heatmap keeps a typed sensitivity range across a symbol or interval visit, and its last exchange chip when clicked off (`bc05d3e13a`, `2373f3fc0b`) | `src/utility/chart/heatmap-scale-door.util.ts`, `src/store/chart.symbol-pipeline.ts` | [panels](./right-side-panels.md) (source note) | live verification pending; 2026-11-21 only the popover's kind buttons were read | not attempted: the heatmap's settings were not opened this pass |
| The strategy tester runs a server test over the plan's most recent candles on a `1m` chart (`e17d9f325a`) | `src/components/strategy-tester/parts/StrategyDeepRunBar.vue`, `src/composables/strategy-tester/useStrategyDeepRun.ts` | [editor](./script-editor-and-kscript.md) header | live verification pending | behind the editor's wall; off unless the script socket lists `wrun-deep-run`; Plus up to 50,000 candles, Max 100,000, a lock on Free (source) |
| The broker ticket says why the live quote is down and offers Resume; a dollar size reaches the Hyperliquid ticket as dollars; the One-click switch reads the focused pane's own account (`1c308dd401`, `47cb20cf14`, `2611ca559d`) | `src/components/hyperliquid/trade/parts/HLTicketBrokerNotes.vue`, `src/utility/hyperliquid/click-size.util.ts`, `src/utility/hyperliquid/one-click-arm.util.ts` | [panels](./right-side-panels.md) (source note) | live verification pending; 2026-11-21 a guest's `one click` listed no palette row | needs a connected broker or Hyperliquid account; handles `hl-ticket-quote-note`, `hl-ticket-quote-resume`, `hl-accounts-menu-one-click`, `hl-accounts-menu-one-click-hint` (source) |
| NinjaTrader links inside the desktop app through the system browser; a return starts the reconnect ladder at its first step (`a2c0975b7b`, `37a7d884d5`, `51aaffaaf5`) | `src/ninjatrader/desktop-link.ts`, `src/pages/desktop/return.page.vue` | unmapped (the desktop shell is `verify-kiyotaka-desktop`'s) | live verification pending | desktop app only, a signed-in session and a broker account; a browser lane's `ninjatrader` listed no palette row (2026-11-21) |
| A list holds 250, 500 or 1,000 symbols by plan; the Scanner follows the list the Watchlist pane shows; the delete dialog's note follows the list on screen (`d7f8c30e37`, `fa0c8875cb`, `ebc7e919e6`) | `src/utility/watchlist/watchlist-symbol-cap.util.ts`, `src/composables/watchlist/followedWatchlist.ts`, `src/components/dockview/ScannerPanel.vue` | [watchlist](./watchlist.md) `wl-limits` | live verification pending; 2026-11-21 the plans page's compare row read `500` for Plus | behind the `watchlist` wall |
| A deleted layout's tab hides while the delete waits; a just-picked settings template does not read as edited and keeps its venue choice in the in-use check (`2727568d73`, `9126e3a080`, `fe5e07c89e`) | `src/store/workspace-pending-deletes.ts`, `src/components/dialogs/SettingsTemplatesMenu.vue` | unmapped | live verification pending | layouts need an account; the templates menu was not opened this pass |
| Chrome fixes: a company logo from the shipped set (ANT, SPCX), folded panel buttons that return when the row needs less room, a tip drawn above the menu hosting its row, a dialog above the phone sheet it opens from, a multi-select list opening at its field, a long alert note wrapping in its select (`4029008016`, `6a275445d2`, `0914f492fd`, `f6edfd5fcb`, `ec51acdd84`, `759e396519`) | `src/components/TickerBar/`, `src/utility/dom/native-tip.util.ts`, `src/components/common/Dialog.vue` | unmapped | live verification pending | none attempted this pass; the phone sheet needs a phone viewport and the alert select a signed-in alert form |
| Hiding the candles shows a chip on the price pane that says so, with Show and Dismiss (`c268d045f3`, `b94800d715`) | `src/components/chart/CandlesHiddenCue.vue`, `src/utility/chart/candles-hidden-cue.util.ts` | [indicators](./indicators.md) `ind-candles-hidden` | 2026-11-24, `8cd7ad448e`, a guest JWT: the main row's legend eye put `candles-hidden-cue` (`Candles hidden`, `Show`, a `Dismiss` button, `data-wording` `candle`) over the price pane with `isMainHidden` `true`; `candles-hidden-cue-show` drew the candles again and removed the chip | the Bars, Line and Price wordings for other chart types and a dismiss that holds until the next hide are source only |
| A position drawing's result pill (Open, TP hit, SL hit, No entry on the entry line) and its TP and SL labels show only while the drawing is hovered or selected, or always with `Always show labels`; the `Result label` switch is gone and a saved `showResultLabel` is ignored (`2547783a67`, engine `1329.94`; before it `a62e66e0e4`, `908ee0ff6c`) | `src/components/objects/ToolPositionStatsSection.vue` | [drawing tools](./drawing-tools.md) `dt-position-bar` | 2026-11-25, `ec531568de`, a guest JWT: a Long Position's card, `tool-sizing-more` open, listed `Colors follow the chart`, `Opacity`, `Always show labels` (off) and the `Labels` chips, with no `tool-position-result-label-toggle`; deselected, the drawing drew its zones with no pill and no TP or SL tag; hovered, `SL hit -250.00 R/R 1.00 Qty 0.1214` and both tags returned. Before that: 2026-11-24, `8cd7ad448e`: the then-new switch turned off and on | `Always show labels` on keeping the pill at rest, and its carry to the next position and into templates, not driven |
| Position settings on one line per row, with exits typed in ticks on futures (`cc33f124e1`) | `src/components/objects/ToolPositionSizingSection.vue` | [drawing tools](./drawing-tools.md) `dt-position-bar` | partial, 2026-11-24, `8cd7ad448e`: a crypto Long Position's card listed `tool-sizing-{qty,risk,entry,target-pct,target,stop-pct,stop,rr}` and `tool-sizing-more` in that order | the tick entry needs a futures pane (CME plane unrouted on this seat) |
| US options for signed-out visitors: the plans card, a Super Search data row, the typed OSI contract and contract charts on delayed data (`6b3e077975`) | `src/constants/guest-default-flags.constants.ts`, `src/utility/symbol-search-v2/opra-search-gate.util.ts`, `src/composables/superSearch/providers/featureCommands.ts` | [Super Search](./super-search-and-settings.md) `plans-page`, `ss-long-code`, `ss-opra-data` | partial, 2026-11-24, `8cd7ad448e`, a guest JWT: `isOn('opra')` read `true`; the plans card and `OPRA real-time options data` row showed and both raised `Purchases`; three OSI codes (`AAPL261218C00300000`, `AAPL261218C00250000`, `SPY261218C00600000`) listed only `open-search-btn`, no contract row | the contract row and a contract chart: the OPRA plane is likely unrouted on this seat, as the stocks and CME planes are; the Options panel, chain rows and `us-options` view stay signed-in |
| The TPO chart: a chart type that draws square TPO blocks on a profile axis, on for every signed-in account (`a79242edf5`, `2184793e3a`, `1e985fb090`, `9810bbe423`) | `src/utility/chart/tpo-chart.util.ts`, `src/composables/chart/chartTypePick.ts`, `src/components/TickerBar/TBChartTypeSelector.vue` | [symbol search](./symbol-search-and-ticker-bar.md) Chart type | the guest wall only, 2026-11-24, `8cd7ad448e`: `tb-chart-type-option-tpo-btn` raised `Time Price Opportunity` | a signed-in session; a bounded-history (lite) pane greys the row (source) |
| The legend fold folds the price pane's rows only; sub-pane legend rows stay (`4113a74816`) | `src/utility/chart/legend-fold.util.ts`, `src/utility/chart/legend-fold-refusal.util.ts` | [indicators](./indicators.md) `ind-legend` | live verification pending (the price pane's `1 indicator` fold row was seen on 2026-11-24; a sub-pane row under a fold was not driven) | a guest can drive it with a sub-pane indicator added |
| Bid and ask chips on their own sides of the last-price tag, reference chips at the price tag's decimals, a closed market named on the broker chip (`5a89165cd4`, `49586cbf05`, `92bd2784c3`) | `src/components/chart/SessionFeedChip.vue` | unmapped | live verification pending | a quote chip or a broker session |
| Broker trading round 2026-11-24: the confirm button's 150 ms arming beat in every lane (`6878ef56ea`), a futures order line drawn at the press and draggable again (`ed7a4c84e8`), one Rithmic login per browser (`8b53f56803`, flag `futures-rithmic-shared`, off), NinjaTrader kept through a short drop (`93b390f92c`, kill switch `futures-ninjatrader-resume`, on) and an unknown link reading `Checking` (`708060c8b1`), an unanswered contract lookup or quote no longer read as untradable (`d42b0c85e1`) | `src/composables/trading/useOrderConfirmKeys.ts`, `src/components/trading/ConfirmCard.vue` | unmapped | live verification pending | a signed-in session and a broker account |
| Drawing fixes 2026-11-24: a mistyped short name ranks its tool first in tool search (`36764d311b`), `Escape` on a tools flyout or the font menu stays off the chart (`50540d56f9`), level values open by default (`b88ec34d36`), a pasted drawing keeps its prices on the same market (`f80fe7341a`), the candle layer kept in templates and defaults (`f504d2d6f1`), the Pips stat from the engine and steady under zoom (`2e0fcf6867`, `40cc5ea55a`, `b4b9081d36`), anchored VWAP on every interval (`5c49833f1f`) | `src/composables/toolsSidebar/usePanel.ts`, `src/components/objects/ToolPropertiesEditor.vue`, `src/composables/chart/drawing-paste-coords.ts`, `src/store/tool-style-memory.ts`, `src/indicators/controls/vwap/vwap-seed.util.ts` | [drawing tools](./drawing-tools.md) | live verification pending (source) | none for a guest |
| Every session, signed out included, rides the gateway's `/v3` alone (`1e9c978b51`; a guest since `9d2bbbeaa0`) | `src/services/live-feed-servers.service.ts`, `src/workers/v3/gateway-read-router.ts` | [boot](./chart-boot-and-data-plane.md) Gotchas (the guest's wire) | 2026-11-26, `1d1a3e1410`, a guest JWT: a CDP capture of a reload's sockets over 45 s read `wss://…/v3/?dial=…` at 3.1 s and no `/v2/` socket (see the next row). Before that: 2026-11-25, `ec531568de`, a guest JWT: a CDP capture of a reload's sockets read `wss://…/v3/?dial=…` at 2.5 s, then `wss://…/v2/?dial=…` at 3.6 s; `isOn('gateway-v3')` `true`, `kiyo:gateway-v3` `1`, no `kiyo.flag-overrides` | no flag, mirror or `/v2` fallback is left, so a `/v3` outage has no way around it (source, 2026-12-27) |
| A network past its new-guest limit: a quiet hidden human check, then the `One quick check` card with a Turnstile box, then the `Guest limit` card with a countdown that retries by itself (`8dc63c5c5d`) | `src/components/dialogs/GuestLimitDialog.vue`, `src/composables/auth/useGuestLimit.ts`, `src/utility/auth/guest-check.util.ts`, `src/services/refresh-token.service.ts` | [boot](./chart-boot-and-data-plane.md) `boot-guest-limit` | 2026-11-25, `ec531568de`, a guest JWT, the dev-only preview: `?guest-limit=check` drew `One quick check` (`guest-limit-turnstile`, `guest-limit-or-sign-in`) and fell back to the wait stage within about 20 s with no widget headless; `?guest-limit=wait` drew `Guest limit`, `Too many new guests on this network`, `guest-limit-sign-in`, `Trying again in 23 min` and `guest-limit-support-btn` | the real trigger is a refused guest refresh, which an agent cannot raise; the preview never retries (source) |
| A quoted market (US stock, forex, metal, commodity, index, option) prints its own decimals on the price axis at every zoom (`ec531568de`) | `src/utility/chart/pane-market-decimals.util.ts`, `packages/wrun-chart-host/src/utility/chart/quoted-market-decimals.leaf.ts` | [boot](./chart-boot-and-data-plane.md) `boot-axis-decimals` | 2026-11-25, `ec531568de`, a guest JWT on INDEX DXY 1h: the axis read two decimals at rest (`104.80` … `101.60`), zoomed out (`112.00` … `94.00`) and zoomed deep in (`103.15`, `103.14`) | forex, metals and stocks not driven; Value Precision other than `Default`, formula panes and Treasury yields keep their own rules (source); the ticker bar's price is not part of it (it read `103.802`) |
| Interval stars: the dial's favourite intervals carry a star that shows at rest, the rest show one on hover (`3c29470121`) | `src/components/TickerBar/TBIntervalSelector.vue` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-interval-stars` | 2026-11-28, `511ce25e50`, a no-session lane: the big cells on one tray with the star beside the label (`4d40aec14c`); `tb-interval-favorite-4h-btn` `aria-pressed` `false` at opacity 0; before that 2026-11-25, `ec531568de`, a guest JWT: `tb-interval-chevron-btn` opened the dial with `tb-interval-favorite-1m-btn` and `-1h-btn` `aria-pressed` `true` at opacity 1 and the other fourteen at 0; a click on `tb-interval-favorite-4h-btn` raised the `Favorites` sign-in card | a signed-in star toggle and its quick buttons not driven (`FAVORITES`) |
| The Orderbook's Grouping list prints a small step as decimals, never an exponent, down to a millionth (`5554688b43`) | `src/utility/orderbook/grouping-label.util.ts`, `src/components/orderbook/OrderbookSettings.vue` | [panels](./right-side-panels.md) `rp-orderbook` | 2026-11-25, `ec531568de`, a guest JWT: BINANCE.F DOGEUSDT's list read `0.00001`, `0.00002`, `0.00005`, `0.0001`, `0.0002`, `0.0005`, `0.001`, `0.002`; COINBASE BTC-USD's read `5` to `1000` | a step below a millionth keeps the exponent (source); BINANCE PEPEUSDT spot read `Order book is unavailable for this symbol` |
| Drag a selection of drawings onto an Objects folder (all of them move, one undo step) (`da7e64929c`) | `src/composables/objects/useObjectsPanel.ts` | [panels](./right-side-panels.md) `rp-objects` | live verification pending | Shift-click on a second row did not extend the selection on 2026-11-25 (the bulk bar read `1`); the multi-select gesture is not mapped |
| Set a ticket price from the chart with a crosshair pick (`0ca1b3a6aa`) | `src/components/hyperliquid/trade/HLTicketPickButton.vue`, `src/composables/hyperliquid/useTicketFieldPick.ts` | unmapped | live verification pending | a trading session (`hl-ticket-pick`, `hl-ticket-trigger-pick`, `Pick the price on the chart`, source) |
| The ticket shows a venue refusal's checks and the request IP with Copy (`dbf76bedb5`) | `src/components/hyperliquid/trade/HLTradeTicketPanel.vue` | unmapped | live verification pending | a signed-in exchange account whose key the venue refuses; the connect sheet's refusal card in the ticket was reverted (`c3fec847eb`) |
| Broker connect cards with a first-connect picture for NinjaTrader and Rithmic (`2994fc9844`) | `src/components/broker-connect/BrokerConnectPicture.vue`, `src/composables/dialogs/useConnectCard.ts`, `src/utility/trading/connect-seen.util.ts` | unmapped | live verification pending | a signed-in session opening a broker connect sheet from the Trading Hub or Connections |
| Broker futures round 2026-11-25: NinjaTrader charts below a minute live at connect and staying live on a market left, a Rithmic order checking its order connection, a held connection retried until the hold ends, `No answer` on the chart chip | `src/session-feed/`, `src/store/ninjatrader-trading.ts`, `src/store/rithmic-trading.ts`, `src/composables/futures/useSessionGapLine.ts` | unmapped (extends the NinjaTrader and Rithmic rows) | live verification pending | flags `futures-trading`, `futures-ninjatrader`, `futures-ninjatrader-seconds`, `futures-rithmic-order-life`, kill switch `futures-seconds-from-connect`, a broker account |
| Replay round 2026-11-25: the replay time kept across an interval change and Resume, the legend reading the bar at the replay point, each bar's own footprint (`8e9447a2f5`, `507347a755`, `8c7d307873`) | `src/replay/replayContinue.ts`, `src/replay/replayLaneLegend.ts`, `src/utility/replay/replay-clock.util.ts` | [panels](./right-side-panels.md) `rp-walled` (the wall only) | live verification pending | Replay is a guest wall (`chart-actions`) |
| Pulse round 2026-11-25 (its page is removed since `8393f7bc43`; what is left runs on a memecoin chart): ladders end on a second zero holdings read, a limit buy's hourly cap counts real attempts, Autopilot refuses a coin not priced in SOL, a running quick buy says so | `src/composables/pulse/` | unmapped (extends the Pulse row) | live verification pending | a signed-in session (a memecoin chart) and a Pulse wallet |
| The cart return page says plainly when a card was declined (`0d46716e6d`) | `src/pages/PaymentStatus.vue` (`?product=md-bag`) | unmapped | live verification pending | route `authorized: true`, a checkout (`market-data-bag-return`, `-bank-said`, `-try-again`, `-other-card`, source) |
| The OAuth consent page headlines the redirect host (`b126b1e391`) | `src/pages/auth/authorize.page.vue` | unmapped | live verification pending | `/auth/authorize` sends a guest to `/auth`; testids `cli-auth-oauth-host`, `cli-auth-oauth-verified`, `cli-auth-oauth-unverified` (source) |
| The support reply card's outreach note kind (`4efc13c8f1`) | `src/components/dialogs/SupportInboxDialog.vue` | unmapped | live verification pending | a signed-in session with an outreach message |
| GPU shapes drawer switch, dark for everyone (`79359ce196`) | `src/utility/chart/shape-drawer-arm.util.ts` | unmapped | live verification pending | flag `gpu-shapes` unminted and refused for a guest; engine arm at rate 0; no visible change, a debug-dump read only; since `c69cba1720` guests read the flag on (`GUEST_DEFAULT_FLAGS`), so this refusal is history (source, 2026-12-08) |
| The page opens no `/v2` socket for anything (`1e9c978b51`), and it hands its login to the worker every 30 s (`ddfe3af943`, `0d2da5f7c1`) | `src/services/v2.service.ts`, `src/workers/worker-manager.ts` | [boot](./chart-boot-and-data-plane.md) Gotchas (the guest's wire) | 2026-11-26, `1d1a3e1410`, a guest JWT: a reload's CDP capture over 45 s read the `/v3/` dial at 3.1 s and no `/v2/` socket | the 30 s login hand-off is source |
| The `/v3` host is discovered from orange's `/v3-endpoint` on a production build, kept 1 h as `kiyotaka:v3-endpoint` (`4f44df83b8`) | `src/services/v2.service.ts`, `src/utility/boot/v2-endpoint-contract.ts` | [boot](./chart-boot-and-data-plane.md) Gotchas (the guest's wire) | partial, 2026-11-26, `1d1a3e1410`: on the dev lane `kiyotaka:v3-endpoint` read `null` and `/v3` rode the v2 host's twin | discovery runs on production builds only (`import.meta.env.DEV` skips it) |
| Custom candle sizes on every signed-in plan, Free included, with the `4.61.0` note (`7248dba544`); Order Book Heatmap at seven custom sizes on crypto and CME, the volume profiles at custom sizes on CME and US stock sessions, and a refused candle-derived indicator holding no rows (`3cacf4483d`, `e3aacfcdd0`, `6141fce90d`) | `packages/wrun-chart-host/src/constants/feature-limits.constants.ts` (`typedIntervalWidths`), `src/components/TickerBar/TBIntervalCustomMoment.vue`, `src/indicators/controls/orderbook-heatmap/index.ts` | [ticker](./symbol-search-and-ticker-bar.md) `tb-interval` | partial, 2026-11-26, `1d1a3e1410`, a guest JWT under the `typed-interval-widths` override: `20` read `20 minutes` with `data-verdict="use"` and `Use 20m`; the press drew no 20m: the gateway answered `not entitled to [TRADE_SIDE_AGNOSTIC_AGG TRADE_AGG] at CUSTOM: requires the free tier` and the chart sat on 15m. Without the override the dial has no `Custom` | a signed-in Free account; a guest reads the flag off (`GUEST_DEFAULT_FLAGS` does not list it) |
| The plans page states the strategy backtest's reach: a `Strategy backtest` compare row and a `candles per backtest` line on each paid column (`9bb0a4f8f7`, `c81044a554`) | `src/pages/console/ConsoleSubscription.vue`, `src/utility/plan/plan-rows.util.ts`, `src/utility/plan/plan-cards.util.ts`, `src/constants/strategy-deep-run.constants.ts` | [settings](./super-search-and-settings.md) `plans-page` | 2026-11-26, `1d1a3e1410`, a guest JWT: `console-subscription-compare-backtestCandles` read `Strategy backtest` / `How far back one test goes on a 1m chart, for a strategy added from Indicators.` / `50,000 candles`, and `console-subscription-plus-point-backtestCandles` `50,000 candles per backtest`; the guest page has one Plus column and no `Custom intervals` line | the Ultimate column (`100,000`) and the `Custom intervals` row need a signed-in viewer (source) |
| A Shift+click Ruler starts at the clicked price, not the price where Shift went down (`424010ef40`, engine `1329.103`) | engine pin `tests/utility/chart/shift-click-ruler-start-price.pin.spec.ts` | [drawing tools](./drawing-tools.md) `dt-ruler-shift` | 2026-11-26, `1d1a3e1410`, a guest JWT: Shift down at y 300, a click at y 520: first point `59342.43`, equal to a plain Ruler click at y 520 (y 300 read `63256.81`) | none for a guest; the gesture needs a held key (raw CDP input) |
| A locked position paints no TP, SL or entry labels on a click inside it, and a stop or target close to the entry clears the entry label (`b8f014ae47`, engine `1329.101`) | engine pin `tests/utility/chart/position-locked-click-and-label-stack.pin.spec.ts` | [drawing tools](./drawing-tools.md) `dt-position-lock` | partial, 2026-11-26, `1d1a3e1410`, a guest JWT: Lock all (`lockTools` `true`), a click inside a Long Position's body and a move away left no labels, no quick bar and no selection | the close-stop label stack not driven |
| A heatmap switched off and on comes back as it was, with its typed size handle; a switch it never set comes back off; the sensitivity bar's labels never overlap (`97c5eb846e`, `377e6d5d68`, `6c66014290`, `9822a86129`, `0263b9eef0`) | `src/components/TickerBar/TBHeatmapPanel.vue`, `src/components/TickerBar/TBSensitivityBar.vue` | [panels](./right-side-panels.md) `rp-heatmap` | live verification pending | the switch is a guest wall (`Order Book Heatmap`, re-driven 2026-11-26); since `1d6da8cd63` the pane also keeps its unit, tier and venues, and the Denomination and Resolution rows follow what the venue offers (source, walled `orderbook-heatmap` on every door, 2026-11-27) |
| The first frame holds a saved layout's native lines and package panes with a stand-in picture, and the price fit glides when a late line lands (`1a07d5df8a`, `38f7e54b74`) | `src/utility/chart/native-standin.leaf.ts` (`__disableKiyoNativeStandIn()`) | [boot](./chart-boot-and-data-plane.md) `boot-candles` | live verification pending | a warm reload after a first boot wrote the picture; a frame-by-frame compare against the kill switch |
| An indicator pane keeps its own decimals on every market (RSI `70.00`, not `70.00000` on GBP/JPY) (`d6bfa51f8a`) | `src/utility/chart/pane-market-decimals.util.ts` | [boot](./chart-boot-and-data-plane.md) `boot-axis-decimals` | live verification pending | an added oscillator on a forex pair; a guest's Add is walled |
| A broker-fed pane says what its session is doing while it connects, loads, waits and reconnects (`612b88f1a3`) | `src/components/chart/SessionFeedLine.vue` | unmapped (extends the broker futures row) | live verification pending | a NinjaTrader or Rithmic session; `session-feed-line` renders only while the pane's chip is `filling` |
| Checkout buttons show a busy spinner (`aria-busy`) and, after 1 s, `Taking you to secure checkout` (`9fd6809fe0`) | `src/components/common/BusyLabel.vue`, `src/components/common/CheckoutWaitLine.vue`, `src/components/dialogs/plus-sheet/PlusSheet.vue` | unmapped | live verification pending | a signed-in checkout (the Plus sheet, the bag's Pay, the `/plus` confirm) |
| Index day candles move with every live price (`2e0e62d72f`) and a script reading volume runs on a market with no volume (`0cfe7c8874`); since `5b11ef557e` and `e1b5ee0eea` it draws over volume 0 instead of pausing, with a note that ends `it reads volume 0 on every candle` | `packages/wrun-chart-host/src/utility/chart/index-otc.leaf.ts`, `packages/wrun-chart-host/src/utility/chart/indicator-run-interval.util.ts`, `packages/wrun-chart-host/src/utility/wrun/wrun-source-rows.util.ts` | unmapped | live verification pending | an index at `1D` over a live session; a volume-reading wrun Indicator on an index or forex pane, which a guest cannot add (the Add is walled, and the guest's VWAP is not a wrun: checked 2026-11-26) |
| Forex charts show tick volume: a `Tick vol` pane of quote counts per bar where the gateway serves them, and VWAP and the volume readers accept the chart (`043312f956`, kill switch `fx-tick-volume`) | `src/utility/chart/fx-tick-volume-flag.util.ts`, `src/utility/chart/quote-count.leaf.ts`, `src/services/live-feed.service.ts` | [boot](./chart-boot-and-data-plane.md) `boot-fx-tick-volume` | 2026-11-27, `a79bf68710`, a no-session lane: FX_OTC EUR/USD 5m read `Main`, `Tick vol`, `VWAP`; the last 30 `rawData` rows six wide with a count in `[5]`, the forming bar's count rising 55 to 105; legend `Tick vol 115`; `kiyo.fx.quote-counts-seen` `'1'`; a 1m chart held counts too | none for a guest; a gateway that serves no count leaves rows five wide |
| Every 1w bar opens on Monday 00:00 UTC, the forming bar included (`0dabf0e89c`) | `packages/wrun-chart-host/src/utility/chart/calendar-interval.util.ts` | [boot](./chart-boot-and-data-plane.md) `boot-week-monday` | 2026-11-27, `a79bf68710`, a no-session lane: COINBASE BTC-USD 1w, 469 bars, the last 12 opens all Monday 00:00 UTC (2026-11-09, -16, -23) | none |
| Candles draw when the browser gives no WebGL (`e5e707c109`, engine `1329.106`) | `src/instances/titan-charts.ts` (engine pin) | [boot](./chart-boot-and-data-plane.md) `boot-no-webgl` | live verification pending | a browser launched without WebGL (`--disable-webgl`); the wrapper always passes software GL |
| An expanded price pane stays expanded across a tab switch, a reload and a market switch (`5b43233522`) | `src/utility/chart/pane-maximize.util.ts` | [boot](./chart-boot-and-data-plane.md) `boot-pane-expanded` | live verification pending | a saved layout for the reload half (`maximizedPaneId`); not driven |
| A signed-out star on a symbol dialog row raises the `Favorites` wall and sends nothing (`6ea15ccc04`) | `src/components/symbolSelection/SymbolSelectionDialog.vue`, `src/store/user.favorite-tokens-write.util.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-star-wall` | 2026-11-27, `a79bf68710`, a no-session lane: the first `btc` row's `.asset-row__fav` raised `Verify your email to unlock Favorites`, `aria-pressed` stayed `false`, no favorites request | a guest JWT for the `Favorites` sign-in card itself |
| A signed-out `/chart/new?symbol=…` link opens the market on the person's own chart (`a16a420c79`) | `src/router/guards/chart-symbol-link.guard.ts`, `src/utility/chart/landing-workspace.util.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-new-link` | 2026-12-05, `5e29a3a700`, a no-session lane through Aside: `/chart/new?symbol=BINANCE:ETHUSDT` landed on `/chart/` (empty query) with `BINANCE ETHUSDT`, 255 bars. Before that: 2026-11-27, `a79bf68710`, a no-session lane: the same link landed on `/chart/` with `BINANCE ETHUSDT`, 250 bars | none |
| Kind rows: a typed name leads with one row per kind of market with what each gives and its venue count, and the rest under `OTHER MATCHES`; a need typed after the name narrows them (`203418de6d`, `8aee67f057`, `cb69aa2bff`, `db71ecd395`, `28afd877b9`) | `src/utility/symbol-search-v2/kind-rows.util.ts`, `src/utility/symbol-search-v2/need-words.util.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-kind-rows` | 2026-11-30, `51a3af0e08`, a no-session lane, NO override (`91cf8934ea` deleted the flag): btc Perpetual, Spot, Futures; AAPL Stock, Perpetual, Tokenized; xauusd and eurusd Spot `Tick volume, no order book`, Perpetual. Before that: 2026-11-29, `ae816e402e`, a no-session lane: under the override, AAPL read Stock, Perpetual (`8 venues`), Tokenized (`7 venues`); the Stock pane listed Trades and Price only over a `359.25`, `↑ 0.94%`, `Price only · estimated` summary with its line; Price only charted `EQUITIES · PRICE ONLY AAPL`, Enter on Stock `EQUITIES · TRADES AAPL`. Before that: 2026-11-27, `a79bf68710`, a no-session lane, under the dev override: btc Perpetual, Spot, Futures; nvda Stock, Perpetual; gold and eurusd Spot, Perpetual; `gold volume` Perpetual first | every session's since `91cf8934ea` (`kind-rows-gate.util.ts` deleted); one FRONT tag on a merged futures row and a row one lane lists kept (`43534b0c2c`) not driven (CME); the `Real-time` words need a real-time holder and the Options quick view an Options row, which no-session AAPL did not list |
| The day-restart custom sizes 5h, 7h, 9h, 10h and 11h, on by default under `typed-interval-widths` (`0432d8e8c4`, `87c56ef081`) | `packages/wrun-chart-host/src/constants/typed-width.leaf.ts`, `src/utility/chart/typed-width-flag.leaf.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `tb-interval` | 2026-11-27, `a79bf68710`, a no-session lane: partial, under the `typed-interval-widths` override: `Use 7h` offered, the chart landed on `4h` | a signed-in Free account to draw a custom size |
| A US stock's status knows NYSE holidays and early closes (`Closed · Reopens …`) (`1904e61078`) | `src/utility/chart/market-status.util.ts`, `src/composables/chart/useMarketSessionStatus.ts` | [boot](./chart-boot-and-data-plane.md) `boot-nyse-holiday` | 2026-11-27, `a79bf68710`, a no-session lane, at 20:33 UTC on Thanksgiving (2026-11-26 in New York): POLYGON AAPL showed the moon icon, and hovering it read `Closed · Reopens Fri, 9:30 AM EST · in 17h 57m` (`market-closure-note` held the same) | an early close (13:00 ET) not driven; the check only shows on a holiday or early-close date |
| The candle countdown ends at the session close on a session market (MES1! 4h) (`44ecedfbb6`) | `src/utility/chart/market-status.util.ts`, `src/instances/titan-charts.ts` | [boot](./chart-boot-and-data-plane.md) `boot-countdown` | live verification pending | a CME chart near its halt |
| A continuous futures symbol takes its lead contract from the gateway (`64ee686815`) | `src/services/continuous-contracts.service.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-search` | live verification pending | a CME continuous chart (`ES1!`) and its lead chip |
| Shift+Add reads `Add to all` only where the add lands on every chart; a built-in's proven twin mounts on every chart as one undo step (`34904b4ba8`) | `src/composables/chart/useIndicatorCatalogV2.ts`, `src/components/dialogs/indicator-dialog-v2/IndicatorRow.vue` | [indicators](./indicators.md) `ind-shift-all` | 2026-11-28, `511ce25e50`, a no-session lane: a synthetic Shift `keydown` left every `rsi` pill at `Add` on a one-chart layout; before that 2026-11-27, `a79bf68710`, a no-session lane: half: eight registry RSI rows kept `Add` under Shift; the RSI Add raised `Technical Indicators` | the official catalog (backend) for the `Add to all` half; a signed-in multi-chart layout for the mount; since `1f3ae80fb2` a result row's Added menu reads `Add to all charts` under Shift (source; needs an added row, walled for a guest) |
| An indicator whose stored history ends before the candles says `No older history here` (`9454952ad7`) | `src/utility/chart/history-edge-notice-holder.util.ts`, `src/components/chart/LegendDiagnosticCard.vue` | [indicators](./indicators.md) lead | live verification pending | a signed-in TPO or profile row panned past its stored history |
| A refused wrun script names the chart size it needs, the Timeframe menu offers what the run accepts, and a finer pinned interval draws on a bigger chart (`36e74c618f`, `f44891f5f0`, `0c83ab16eb`, `3499a34f03`) | `src/utility/scriptEditor/run-failure-props.util.ts`, `src/utility/wrun/wrun-failure-shown.util.ts` | [indicators](./indicators.md) lead | live verification pending | a signed-in session (a wrun Add is walled) |
| An empty FRVP whose candles hold volume reads `Volume by price is not available for this period` (`8c319c490e`) | `src/utility/chart/frvp-empty-cause.util.ts` | [indicators](./indicators.md) lead | live verification pending | a CME continuous symbol before its first covered era |
| A private or shared registry package offers no `Package page` door (`739d74fa47`) | `src/composables/chart/useIndicatorAccessPrompt.ts`, `src/services/wrun-registry.service.ts` | [indicators](./indicators.md) lead | live verification pending | a signed-in registry session with a private package |
| A Pine conversion silent for 15 minutes ends with `The conversion stopped responding` and Try again (`319ce4e7a0`) | `src/store/pine-convert.ts` | [script editor](./script-editor-and-kscript.md) lead | live verification pending | walled (`KATA`); a signed-in editor and the `kiyo.pine-convert-fixture` dev rig |
| A drawing's bar opens on the first press on another chart, and a drawing's Show on list covers custom sizes with a locked chip between two shown sizes (`238c1cef96`, `acff1e2e3d`) | `src/composables/toolsSidebar/useToolSelection.ts`, `src/components/objects/ToolShowOnSection.vue` | [drawing tools](./drawing-tools.md) lead | live verification pending | two charts (`multi-chart` wall) for the first; a custom size (signed-in) for the second |
| A drawing of any tool type leaves its folder on `Drop here to ungroup` or `Remove folder` (`bd95456a77`) | `src/composables/objects/useObjectsPanel.ts`, `src/store/chart.tool-entries.util.ts` | [panels](./right-side-panels.md) `rp-objects` | attempted 2026-11-27, `a79bf68710`, a no-session lane: a Fibonacci Retracement drawn on the plot did not list in Objects (`Nothing on this chart yet`, through a close and reopen) | a guest JWT (Objects listed trend lines for one on 2026-11-25); why the no-session lane lists nothing is not traced; since `73939fcafa` a drop on the ungroup strip is judged by the pointer's height across the whole row (source; the strip `folder-ungrouped-drop` has no testid) |
| A refused alert line drag toasts `Could not move the alert` (`9117629bac`) | `src/instances/kscript-alert-lines.ts`, `src/store/kscriptAlerts.ts` | [panels](./right-side-panels.md) lead | live verification pending | a signed-in session with an alert line |
| The Tape's price axis labels finer than one book row when zoomed in on CME (`1a33dedaa2`) | `src/composables/chart/useTapeMode.ts` | [panels](./right-side-panels.md) lead | live verification pending | a CME chart on the Tape (guest CME reach not proved) |
| Settings section headings (Position, Style, Labels) use readable ink in light and cream (`a979cf688a`) | `src/components/common/props/PropsSectionHeader.vue` | [drawing tools](./drawing-tools.md) lead | 2026-11-27, `a79bf68710`, a no-session lane: partial: `body--light`, a Long Position's `Position` heading computed `rgb(61, 63, 66)` on white; the frame showed the card body blank | a frame with the heading visible; cream is walled (`light-mode`) |
| Sign-up: a failed username lookup never reads free, and an expired sign-up code sends a new one and keeps the name (`2140ce66cf`) | `src/components/dialogs/LoginCodePanel.vue` | [Super Search](./super-search-and-settings.md) shared wall | live verification pending | a real email to pass the code step |
| A link to a whole om feed (`?symbol=OM:feed:<scope>/<name>`) opens the feed's saved layout (`184d1731ab`) | `src/composables/chart/useChartSymbolLaunch.ts` | [feed views](./feed-views-and-candles.md) lead | live verification pending | a relay rig with a published feed |
| Chart settings has pages (Appearance, Scales and spacing, Trading hours, On screen, Trading where listed, then Indicators) with a search across every page; less used rows sit in Advanced folds (`1607afdb85`); on desktop the pages are a side list since `81e127a8e7` (`settings-page-list`: icon and name from 608 px of panel, an icon band named by `aria-label` below it, `chart-settings-page-heading`) with a glyph Reset in the head (`3ee2abb6b8`, `52840504c1`, `9a42f868bc`) | `src/components/dialogs/ChartSettingsPages.vue`, `src/components/dialogs/OverlaySettingsDialog.vue`, `src/utility/chart/chart-settings-pages.util.ts`, `src/components/common/SettingsAdvancedFold.vue`, `src/composables/settings/useSettingsSearch.ts` | [Super Search and settings](./super-search-and-settings.md) `set-pages` | 2026-12-06, `f3e42e8cc2`, a no-session lane: `chart-ctx-settings` (`Chart settings…`) opened on Appearance with the page buttons as tabs (`Appearance` selected, `Scales and spacing`, `Trading hours`, `On screen`, `Indicators`), `settings-page-menu-btn` listing the same five, `Trading hours` showing its page, and `overlay-settings-reset-defaults-btn` a glyph named `Reset to defaults`; `chart-settings-root` stays hidden. Before that: 2026-11-28, `511ce25e50`, a no-session lane: `chart-ctx-settings` opened `chart-settings-root` with the four pages and `Indicators 1 indicator`; `chart-settings-page-scales-btn` and `chart-settings-back-btn` moved in and out; the search found `scale mode`, `tooltips`, `highlights` and showed `settings-search-empty` for `zzqqxx`; `chart-source-fold-toggle` opened `Value Precision` | product gap: a searched row inside a closed fold shows blank (`.saf:not(.saf--open) .saf__rows` outranks the searching rule); the Trading page (an account that draws on a chart), the Events rows (`market-events`), the theme tiles and `Save as theme` not driven; the side list is source only (2026-12-11, `61e5181b22`): the 2026-12-06 drive's tab strip and `settings-page-menu-btn` no longer hold for the chart's own pages |
| My layouts: Select and the sort in the list head, a bottom action bar in select mode, one date format, hover-only star and more, `Clear search` on an empty search (`6f7a1e7619`) | `src/components/layouts/my-layouts/MyLayoutsPane.vue` | [Super Search and settings](./super-search-and-settings.md) `set-layouts` | partial, 2026-11-28, `511ce25e50`: Shift+T opened `layouts-my-layouts-pane` with no wall; `layouts-select-btn` disabled with only the active layout; `zzqqxx` showed `layouts-my-layouts-empty` and `layouts-clear-search-btn` restored the row | select mode and its bar need a second, inactive layout (a signed-in session) |
| US100 and US500 draw older candles from their Hyperliquid perpetuals for everyone (US100 from 2025-12-03, US500 from 2026-03-20); `index-stand-in` is a kill switch (`61cd4089d2`, `c4b7be56ae`, `d01360ddd9`) | `packages/wrun-chart-host/src/utility/chart/index-otc.leaf.ts` (`INDEX_OTC_STAND_INS`), `src/utility/exchange-visibility.util.ts` | [boot](./chart-boot-and-data-plane.md) `boot-index-stand-in` | live verification pending; attempted 2026-11-28, `511ce25e50`, a no-session lane: no index tile (the guest flag table does not load without a session; under the override the Indices tab answered `Network issue`), and `/chart/new?symbol=INDICES_OTC:US500` kept BTC-USD | a guest JWT or a signed-in lane with the index venue listed |
| `net drift` finds the official Net Flow; kit `0.123.6` describes Net Flow as net drift, with a `Calls minus puts` line and a `0DTE only` setting (`2a95b44953`, `be790f1b62`) | `src/constants/indicator-names.ts` | [indicators](./indicators.md) `ind-trader-names` | 2026-11-28, `511ce25e50`, a no-session lane: `net drift` listed `official-indicator-net-flow-openmarket` (`matched net drift`) first under `Official` | the template's new text and setting show after an add (walled) |
| Bar Statistics wears the chart's own candle colours after a colour pick, Reset style, a theme switch and a reload (`40cf036e2c`, `d72a424ca7`) | `src/utility/chart/stats-strip-candle-pair.util.ts` (`paintedCandlePair`) | [indicators](./indicators.md) lead | live verification pending; 2026-11-28 `chartStore.addIndicator('BAR_STATISTICS')` threw `no indicatorControl registered` (a script indicator) and the dialog's Add is walled | a signed-in session to add it; compare `settings.colors` with `window.tc[0].theme` `bullishCandleColor` / `bearishCandleColor` |
| An alert line takes a Solid, Dashed or Dotted style from the alert's settings sheet (`e1b0b75496`), and a 1 to 3 px Thickness since `0dbfcddd80` | `src/components/alert/AlertSettingsView.vue` (`alert-settings-line-style-row`) | [panels](./right-side-panels.md) `rp-alerts` | wall only, 2026-11-28, `511ce25e50`: `alert-list-settings-btn` raised `Verify your email to unlock Price Alerts` (`Price alerts` since the copy round, source) | a signed-in session with an alert; the dash is in pixels only |
| The weak drawing magnet reaches 50 px and snaps to the levels a plot type draws; Draw by holding uses the same magnet (`43dcbc8c86`, `b98d359e53`) | `src/utility/chart/ink-magnet.util.ts`, engine `1329.112` (pin bump `43dcbc8c86`) | [drawing tools](./drawing-tools.md) lead | live verification pending | a guest can drive it: magnet weak, a click 40 px and 60 px from a high |
| Engine `1329.113` to `.116`: a Line with Markers dot stays on its line off the pane, a hand-set price range holds on a body zoom, a long Path grabs handle 10 and up, a script's text placed by location stays out of the auto-scale (`fefc732864`, `e3c5830e16`, `cd95a8f4f9`) | engine pins `tests/utility/chart/*.pin.spec.ts` | [drawing tools](./drawing-tools.md) lead | live verification pending | source only |
| A chart cell's nav bar yields to a card's buttons; a hand-set view survives a tab switch after a scroll past the first loaded candle (`53cd0f94e4`, `759414bfc2`) | `src/components/chart/ChartNavOverlay.vue` (`chart-nav-*`) | unmapped | live verification pending | a short cell with a card up; a second workspace tab |
| A locked-on Show on chip in Objects keeps its full look (`33bb897862`) | `src/components/objects/ToolShowOnSection.vue` (`tool-show-on-chip-<label>`) | [panels](./right-side-panels.md) lead | live verification pending | a drawing listed in Objects (a guest JWT) |
| Put/Call Ratio's coin and the IV and Skew Deribit pins follow a symbol switch only onto BTC or ETH; pane failure and timeout texts are translated (`8437179436`, `a1d94cfa5d`) | `src/indicators/controls/binance-put-call-ratio/BinancePutCallRatioSettings.vue`, `src/indicators/controls/skew-ticker/SkewTickerSettings.vue` (`DERIBIT_OPTIONS_COINS`), `src/composables/chart/useIndicatorCatalog.ts` (`INDICATOR_ERROR_MESSAGES`) | [indicators](./indicators.md) lead | live verification pending | the options indicators' mount (walled from the dialog) |
| The day-restart sizes count, merge and wake on the chart's own bar rule: a short bar before a session restart is kept, polls wake after the real close, VWAP custom periods restart with the grid (`93e89dd337`, `58ba2975fa`, `fcbecc32e6` and 40 more) | `packages/wrun-chart-host/src/constants/typed-width.leaf.ts` (`isDayRestartMs`), `packages/wrun-chart-host/src/utility/chart/bar-slots.util.ts`, `packages/wrun-chart-host/src/utility/chart/calendar-interval.util.ts` (`barBoundsOf`) | [ticker](./symbol-search-and-ticker-bar.md) `tb-interval` | live verification pending | `typed-interval-widths` (a guest's 7h landed on 4h on 2026-11-27); check BTC 7h bars at 21:00 and 00:00 |
| Ask answers from the questions people ask, and `Show me` rings the control an answer names (`511ce25e50`, flag `ask-show-me`) | `src/composables/ask/useShowMeFlag.ts`, `src/composables/superSearch/useSuperSearch.ts`, `src/components/superSearch/ask/AskGuideCard.vue` (`super-search-ask-guide-show-btn`), `src/components/dialogs/ask/AskAnswerList.vue` (`ask-answer-show-btn`) | unmapped | live verification pending | signed-in and the `ask-show-me` flag (reads off unminted and for a guest) |
| The profile menu pages to Notifications in place, with an unread dot on the avatar; the notification inbox is restyled and holds its settings (`ea250e00dc`) | `src/components/GlobalNav/ProfileButton.vue` (`profile-notifications`, `profile-avatar-unread-badge`), `src/components/GlobalNav/NotificationPanel.vue` (`profile-notifications-back-btn`) | unmapped | live verification pending | signed-in (a guest's avatar opens the sign-in dialog) |
| One look across the app: a round seat for every symbol picture, pills and round controls, raised selected plates, toasts that follow the theme, Light venue logos, a wider security info dialog (`fd937453aa`, `18a36f4759`, `5924f54618`, `0a0a430a9c`, `31a4ad313c` and 12 more style commits) | `src/components/common/SymbolIcon.vue` and the styled surfaces | unmapped | partial, 2026-11-28, `511ce25e50`: the frames show the pill chrome, the round symbol seat in the ticker and the rounded symbol dialog; 2026-12-02, `2c7f921bfc`: in Light the Views rail and exchange filter drew Bybit's flat mark, Gate's and BitMEX's coloured files (`5aff40ff00`; [symbol search](./symbol-search-and-ticker-bar.md) `sym-light-logos`) | style only; no per-surface comparison; the security info dialog at 480 px (`4d7737604b`) and the favourite star lighting only its glyph (`b236ef436b`) not driven |
| Broker round: Rithmic `Stay connected` across a browser quit and sockets only to a Rithmic gateway; NinjaTrader candles live before order flow history and a sign-in pause that names who and how long; Variational funding and open interest; the Hyperliquid ticket's Value field after a deleted group (`efd7b15b56`, `b7342da924`, `3bc4d5ed82`, `ac91429ffd`, `905e807ca8`, `8982fab699`) | `src/rithmic/stay-connected.ts`, `src/workers/rithmic/rithmic-plant.worker.service.ts`, `src/session-feed/providers/ninjatrader.provider.ts`, `src/ninjatrader/link-window.ts`, `src/components/broker-wait/BrokerWaitLoader.vue`, `src/utility/exchange-visibility.util.ts` (`SIGNED_IN_EXCHANGES`), `src/utility/trading/usd-amount-text.util.ts` | [panels](./right-side-panels.md) lead | live verification pending | broker accounts; Variational is a signed-in venue |
| The CME wall names the way out per lane: Browser under Run on, or Compiled or Open source for a Protected script (`b3dc63472c`) | `packages/wrun-chart-host/src/utility/wrun/wrun-refusal.util.ts` (`pinRefusedCloud`, `pinRefusedProtected`), `src/components/sharing/CodeMenu.vue` (`sharing-code-hosted-cme-line`) | [script editor](./script-editor-and-kscript.md) lead | live verification pending | a signed-in author with a Cloud or Protected script on a CME chart |
| Options data: a Deribit chain reads live dealer positions every 5 minutes, a coin's nearest expiry is asked at once, a continuous lead's start comes from the gateway, the chain picker reads one expiry (`e6a40b8063`, `303c954351`, `e6fed34f37`, `0d96eb7735`) | `src/utility/indicators/options-dealer-inventory.util.ts`, `src/services/crypto-option-chain.service.ts`, `packages/wrun-chart-host/src/utility/chart/continuous-contracts.util.ts`, `src/components/options/OptionChainView.vue` | [indicators](./indicators.md) lead, [panels](./right-side-panels.md) `rp-options` | live verification pending | signed-in (Heatmap, GEX, Options panel); CME data for the lead |
| Plans: a one-time holder (gift code or crypto) who pays by card buys a plan at the sale price and is told what happens to the days left (`4520b6821a`) | `src/pages/console/ConsoleSubscription.vue` (`console-subscription-one-time-ends`) | [Super Search and settings](./super-search-and-settings.md) `plans-page` | live verification pending | a signed-in one-time holder |
| A symbol search's `No results` line hides under an option contract row, a formula row or a broker's own matches (`30e71b1432`) | `src/components/symbolSelection/component/AssetList.vue` (`asset-list-empty`) | [symbol search](./symbol-search-and-ticker-bar.md) `sym-empty-copy` | partial, 2026-11-28, `511ce25e50`: `zzqqxxvv` read `No results for "ZZQQXXVV"`; `SPY261218C00600000` listed no contract row (`opra` off without a session) | a lane where the OPRA contract row lists |
| The empty Super Search box's directory puts Build your own in the right column, Convert from Pine first, so a new account sees it with no scroll (`917261f149`) | `src/constants/superSearchDirectory.constants.ts`, `src/components/superSearch/SuperSearchDialog.vue` (`super-search-directory-<id>`) | [Super Search](./super-search-and-settings.md) `ss-open` | 2026-11-29, `ae816e402e`, a no-session lane: left `market`, `orderflow`; right `automate`, `build` (`Convert from Pine`, `Ask Kata`, `New indicator in wrun`), `learn` | the first-run Ask step's folded box (two rows a section, `first-run-ask-directory-more-btn`) needs a new account, not driven |
| `Zoom price with time`: an account switch that makes a body zoom also stretch a Manual price range (`879b97fd8c`) | `src/components/dialogs/PaneSettingsComponent.vue` (`pane-zoom-price-with-time`), `src/composables/superSearch/providers/settings.ts` (`toggle:zoom-price-with-time`), `src/utility/chart/zoom-price-with-time.util.ts` | [Super Search](./super-search-and-settings.md) `set-zoom-price` | 2026-11-29, `ae816e402e`, a no-session lane: the palette row and the Scales & Spacing row flipped `settings.zoomPriceWithTime` and `tc[0].settings.bodyZoomScalesManualPrice` with no wall; on Manual a synthetic body zoom kept the price ticks off and narrowed them by the bars' factor on | a trackpad pinch and a signed-in account's sync across devices not driven |
| Sign-in takes a password of 8 to 60 characters, checked untrimmed (`058bc8ccc3`) | `src/helpers/inputRules.ts`, `src/components/dialogs/login-signup-dialog/AuthFormView.vue` (`login-signup-field-message`) | [Super Search](./super-search-and-settings.md) `guest-refusal` | 2026-11-29, `ae816e402e`, a no-session lane (card opened through `openAuthenticationDialog`): 7 read `Minimum password length is 8 characters` (`Use at least 8 characters` since the copy round, source), 61 `Maximum password length is 60 characters`, 60 enabled `Log In` | a real sign-in with a long password needs an account |
| A US stock's venue pane lists Trades and Price only over a price, change and price line summary; its timing words say `Real-time` for a real-time holder (`7a55075b59`, `bd9ba8efbe`, `fed2376bd6`) | `src/components/symbolSelection/component/VenueMarketSummary.vue` (`venue-panel-market-summary-*`), `src/components/symbolSelection/component/VenueRow.vue` (`venue-row-feed-{trades,live}-btn`), `src/utility/symbol-search-v2/stock-feed-search.util.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-kind-rows` | partial, 2026-11-30, `51a3af0e08`, a no-session lane with no override: the pane, `Live price · No volume or order flow` on Price only and `Live price · estimated` on the summary. Before that: 2026-11-29, `ae816e402e`, under the `search-kind-rows` override: AAPL's pane, summary and both rows; Price only charted Price only, Enter on Stock charted Trades | no flag since `91cf8934ea`; `Real-time` needs a holder; the Price only chart still drew a volume pane (`Vol 23.76K`) under a row saying `No volume or order flow`, not traced; since `bdac63e2d7` the feed is named `Live price` everywhere and is the home for every session without the real-time add-on (source, 2026-12-19) |
| The Options row's quick view is a snapshot read once a minute with no live channels, shown at once when a copy under a minute old is held (`190ea5d8e4`, `bb730fc88d`) | `src/composables/options/useOptionChainSummaryBrowser.ts`, `src/utility/options/option-chain-snapshot-cache.util.ts`, `src/components/symbolSelection/component/OptionsQuickViewChain.vue` (`venue-panel-quick-view`) | [symbol search](./symbol-search-and-ticker-bar.md) `sym-kind-rows` | live verification pending | an Options row (`opra`): no-session AAPL listed none on 2026-11-29; a coin's crypto Options row needs a session and since `9c7cd90dc5` adds an exchange strip (source) |
| Engine `1329.117`: the size pill no longer covers a range or forecast drawing's readout; a wheel rolled under a held middle, back, forward or eraser button does not zoom (`d081839077`) | engine pins `tests/utility/chart/size-pill-clears-readouts.pin.spec.ts`, `tests/utility/chart/wheel-under-held-button.pin.spec.ts` | [drawing tools](./drawing-tools.md) lead | partial, 2026-11-29, `ae816e402e`: synthetic middle-held wheels left the span at 659.81 bars, plain wheels took it to 481 | the size pill over a Price Range's readout not driven; real hardware wheel events not used |
| A new fib keeps its levels look after a remembered style edit; the fib card's sections are COLOR, TEXT, LEVELS, LEVEL VALUES, LINES, MORE, POSITION, SHOW ON (`ee458f5c74`) | `src/store/tool-style-memory.ts`, `src/components/objects/tool-prop-sections.ts` (`tool-props-section-<id>`) | [drawing tools](./drawing-tools.md) the fib log-scale note | partial, 2026-11-29, `ae816e402e`: fib B matched fib A's `levelsInk` and colours after A's log-scale flip, from a clean profile | the red state needs a style saved before the levels look (no `levelsInk`), never present on a clean profile |
| A press on another chart clears a finished Ruler (`d54dcb00ac`) | `src/utility/chart/sibling-chart-release.util.ts`, `src/components/chart/ChartArea.vue` | [drawing tools](./drawing-tools.md) `dt-multi` | live verification pending | two charts, walled by `multi-chart`; the perf-sentinel scenario `multichart/ruler-sibling-press-clears` |
| An alert needs at least one delivery option: the create button names why, defaults force Toast on, an Academy card locks its last box (`bfd23576e4`) | `src/components/alert/AlertCreateForm.vue`, `src/components/alert/AlertDialog.vue`, `src/components/academy/AcademyAttachmentCard.vue` | [panels](./right-side-panels.md) `Set Alert` notes | live verification pending | signed-in alert creation |
| An Indicator may charge up to its plan's per-chart slots, and Publish notes a charge only Max charts can run (`ae816e402e`) | `src/components/scriptEditor/shell/IndicatorPublishDialog.vue` (`indicator-publish-top-plan-note`), `src/store/chart.add-indicator.ts` | [script editor](./script-editor-and-kscript.md) lead | live verification pending | an account with a draft charging more than the Plus limit |
| A Pine conversion counts its fix attempts out of 6 (`eed00d4473`) | `src/components/footer/FooterPineConvert.vue` (`footer-pine-convert-btn`), `src/utility/kata/pine-convert-status.ts` | [script editor](./script-editor-and-kscript.md) lead | live verification pending | `KATA` (signed in); the `kiyo.pine-convert-fixture` rig |
| Two windows of one account keep the layout in step: a window with no unsaved changes takes the other's update, one that skipped the newest copy waits for it (`dc0491cb88`, `f56e6b174b`) | `src/collab-sync/own-tabs.ts`, `src/collab-sync/digest.ts`, `src/store/workspace.ts` | unmapped | live verification pending | signed in as the workspace owner in two windows (a guest is refused) |
| A wrun Indicator's far-back source pieces follow the measured link, a source read that still answers is not cut at 45 s, and a failed rebuild is retried (`33f971b47e`, `acabcc2eac`) | `src/utility/chart/kscript-source-chunks.util.ts`, `packages/wrun-chart-host/src/utility/wrun/wrun-deadline.util.ts`, `packages/wrun-chart-host/src/utility/wrun/wrun-overlay-recovery.util.ts` | [indicators](./indicators.md) lead | live verification pending | a slow-answering wrun source; no handle to force it |
| The options flow lane reads DTE and moneyness from a select setting (`af132d909e`) | `packages/wrun-chart-host/src/utility/wrun/sources/lanes/options_flow.ts`, `packages/wrun-chart-host/src/utility/wrun/sources/wrun-poll-lanes.util.ts` | [indicators](./indicators.md) lead | live verification pending | an option-capable lane (signed in) |
| A US stock's pane, quick search and classic search list its exchanges: the pane's `Trades by exchange` cells and the quick search's doors chart Trades and set the Time and sales filter to that exchange (`1ce29b03b6`, `86d40b251d`) | `src/components/symbolSelection/component/VenuePanel.vue` (`venue-panel-exchange-<code>-btn`), `src/components/TickerBar/QuickSymbolSearchDropdown.vue` (`quick-search-v2-stock-feed-stock:<T>-<id>-btn`), `src/components/symbolSelection/component/StockFeedBlock.vue`, `src/components/symbolSearchV2/ScopeFilterMenu.vue`, `src/store/stock-tape-venue.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-kind-rows`, `sym-stock`; [panels](./right-side-panels.md) `rp-stock-tape` | partial, 2026-11-30, `51a3af0e08`, a no-session lane: 17 cells listed; IEX charted `EQUITIES · TRADES AAPL` and stored `stockTape.venuePicks` IEX; the quick search's NYSE door stored NYSE | the stock Tape itself (the tape lookup fails with the backend down, the crypto tape shows); the classic dialog's feed block and the Refine `US STOCK FEED` heading not driven |
| A benchmark's own ticker shows its group (`xauusd`, `gc`, `es`), its non-USD pairs read `<Subject> in other currencies`, and a forex Spot row reads `Tick volume, no order book` (`b08dd61de1`) | `src/utility/symbol-search-v2/kind-rows.util.ts`, `src/utility/symbol-search-v2/benchmark-search.util.ts`, `src/components/symbolSelection/component/AssetRow.vue` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-kind-rows` | partial, 2026-11-30, `51a3af0e08`, a no-session lane: xauusd and eurusd Spot `Tick volume, no order book`; `XAU Gold in other currencies` listed | `gc` and `es` listed no rows (CME unrouted) |
| The OM social network: the Board, oms, likes, a rail beside the chart, an inbox, messages, pages under `/chart/home` (`/chart/home/post/:id`, `/chart/@handle`; `/chart/om` and `/chart/u/:handle` before `1175653aff`), and Super Search rows (`e5425d5a72`; Vibe removed by `ffc0e633ed`) | `src/composables/academy/useOmSocialFlag.ts`, `src/composables/superSearch/providers/social.ts`, `src/router/routes.ts` | [Super Search](./super-search-and-settings.md) `ss-social` | partial, 2026-12-02, `2c7f921bfc`, the same override: Board settings' Notifications page has From and the four push groups and no `Trading focus` (`5c2b30d0a9` removed it with the feed digest card and focus capsule); before, 2026-12-01, `336a641123`, a no-session lane under the `om-social-network` override: the Super Search rows with `Clans` and `Articles` and no `My vibes`; before, 2026-11-30, `51a3af0e08`: the Super Search rows | the flag is off unless minted (a dev override for a guest); the Board feed, posting, messages and the pages need a session and the backend |
| Board settings: grouped rows with a search and folded notification groups (`eae248b745`); a push click marks the Board row and each card note reads its own sentence (`b3befadb13`) | `src/components/academy/social/settings/` (`social-settings-dialog`, `social-settings-notify-group-<id>`), `src/composables/academy/social/social-push.ts`, `public/push-handler.js` | [Super Search](./super-search-and-settings.md) `ss-social` | partial, 2026-12-01, `336a641123`, under the override: seven pages (Vibes gone, `ffc0e633ed`), four folded groups (Conversations `3 of 4 on` with `Links to your articles`, Reactions `2 of 3 on`, People `Off`, From OpenMarket `2 of 4 on`); before, 2026-11-30, `51a3af0e08`: eight pages, Reactions opened | the dialog's search, saving with the backend down, and the push click (signed in, a real push) not driven |
| The closed-market note folds to its glyph with a click and back; one choice per device (`5a92804bea`) | `src/components/chart/MarketClosureNote.vue` (`market-closure-note`), `src/utility/chart/market-closure-note-collapse.util.ts` | [boot](./chart-boot-and-data-plane.md) `boot-closure-fold` | 2026-11-30, `51a3af0e08`, a no-session lane, AAPL on a Sunday: fold and unfold, `kiyo:chart:closure-note-collapsed` `1` then removed | the tooltip words and a reload not driven |
| Chart settings set the crosshair's style and width (`6e0a09a8f2`) | `src/components/dialogs/MainChartSettingsComponent.vue` (`chart-style-crosshair-{style,width}`), `src/utility/chart/chart-chrome-colors.util.ts` | [Super Search](./super-search-and-settings.md) `set-crosshair` | 2026-11-30, `51a3af0e08`, a no-session lane: Dotted 3 px stored and drawn, Solid and Dashed read back | Reset style not driven |
| Session break lines take a colour, style and width (`74c76cdca6`) | `src/components/dialogs/TimeAxisSettingsComponent.vue` (`time-axis-session-break-*`), `src/composables/chart/useSessionBreaks.ts` | [Super Search](./super-search-and-settings.md) `set-session-breaks` | 2026-11-30, `51a3af0e08`, a no-session lane: the three rows under Session breaks, Solid 3 px stored and drawn | the colour pick not driven |
| An indicator's legend can hide its settings and its values; built-in scripts get the name switch (`63978d90d1`) | `src/utility/chart/legend-show.util.ts`, `src/components/settings/ChartDataSettings.vue` (`chart-data-settings-legend-{name,args,values}-toggle`) | [indicators](./indicators.md) `ind-legend-show` | partial, 2026-11-30, `51a3af0e08`, a no-session lane: VWAP's values switch, `legendShow` `{values:false}` then `{values:true}` | the settings (args) switch on an indicator with arguments not driven |
| Remove N Tools, Remove All, the chart menu and voice leave locked and read-only drawings, and the item says how many stay (`da013453eb`) | `src/utility/objects/tool-delete.util.ts` (`bulkRemovableTools`), `src/composables/toolsSidebar/useDrawingControls.ts` (`dropdown-item-removealltools`, `floating-dropdown-RemoveAllTools-btn`) | [drawing tools](./drawing-tools.md) `dt-remove-all-locked` | live verification pending | on a no-session lane the drawings never reach `toolsByChart`, so the item reads `Remove 0 Tools`; needs a lane whose tools reach the store |
| A position's labels can count the move in Pips (FX) or Ticks (a pane with a known tick) (`cc3d9534c0`) | `src/components/objects/ToolPositionStatsSection.vue` (`tool-position-stats-chip-ticks`), `src/components/objects/position-look.util.ts` | [drawing tools](./drawing-tools.md) `dt-position-step` | partial, 2026-11-30, `51a3af0e08`: `Pips` on FX OTC EUR/USD, none on COINBASE BTC-USD; on, `positionStats` gains `ticks` | the Ticks chip on a futures pane (CME unrouted) and the drawn label not driven |
| Engine `1329.121` to `.126`: Fib Circles follow the time and price scales; a drawing past the last candle keeps its shape when dragged; `Extend left / right` on Rectangle, Parallel Line and the fib tools (`fca9af78ee`, `51a3af0e08`, `7917d5a3a6`) | the engine pins in `package.json`; `extendSides` in `@orangecharts/chart-schema` `0.10.2` | [drawing tools](./drawing-tools.md) lead | live verification pending | not driven (source only) |
| Treasury futures print handle and 32nds on the legend, axis, top bar, right-click card and alert field; a precision switch repaints the legend (`448c97a689`, `240cf357fd`, `82f3dc81fa`) | `src/utility/titan-charts/chart-init-config.util.ts` (`MAIN_SERIES_UNIT_KINDS`), `src/utility/chart/market-price-text.util.ts`, `src/utility/alert/alert-price-tick.util.ts` | unmapped | live verification pending | 2026-11-30: `ZN` listed no futures row on a no-session lane (CME unrouted); since `0bd31a80b8` and `92c036bdd6` watchlist rows, venue rows, every order book view and the Tape print the same 32nds (`105'30.5`), and a CME trade's Tape price sits on its market's tick (`src/utility/orderbook/book-price-text.util.ts`, `src/components/trades/tape-format.util.ts`; source, 2026-12-09) |
| TPO Chart session follows a future's regular hours on an RTH chart (`a6566e9150`) | `packages/wrun-chart-host/src/indicators/controls/tpo-session.util.ts` | [indicators](./indicators.md) the TPO session note | live verification pending | a CME chart and a TPO (CME unrouted) |
| The Indicators list keeps its rows, dimmed, while a search waits (`36606be2b5`) | `src/components/dialogs/indicator-dialog-v2/IndicatorList.vue` (`il-scroll--dim`, `indicator-list-searching`) | [indicators](./indicators.md) `ind-search-held` | live verification pending | 2026-11-30: the registry answered in 140 ms, so nothing waited; needs a slow store read |
| A wrun Indicator's folded settings section creates its rows at its first open (`11635ca8d0`) | `src/indicators/controls/technical-script/inputs/WrunLayoutPanel.vue` (`wrun-fold-<id>-btn`) | [indicators](./indicators.md) `ind-wrun-fold-rows` | 2026-11-30, `51a3af0e08`, the `typed-inputs-tour` dev fixture: Session 0 rows, then 2, kept hidden on refold | none |
| The GPU shapes drawer: script drawings on the chart's WebGL canvas under the `gpu-shapes` flag on Chrome with a hardware GPU (`4c4e68689d`, `7056ee96ba`, `1f151e2f49`, `9def63908c`) | `src/utility/chart/shape-drawer-arm.util.ts`, `src/instances/titan-charts.ts` | [indicators](./indicators.md) `ind-gpu-shapes` | live verification pending | 2026-11-30: a guest read `source: flag`; the `gl` force key read `source: gpuClass` under SwiftShader; needs the real-GPU lane; since `c69cba1720` a guest has the flag on, so the guest read should move from `flag` to `gpuClass` under SwiftShader, and Firefox has its own `gecko-gpu-shapes` arm (`d0a07a57b3`; source, 2026-12-08) |
| One wrun script draws a dashboard in one cell: a `panel_layout` grid, wrapped cells, filled tiles (`448b829081`) | `packages/wrun-chart-host/src/utility/wrun/wrun-panel-layout.leaf.ts`, `wrun-panel-mount.util.ts` | [indicators](./indicators.md) `ind-wrun-panels` | live verification pending | no fixture carries a `panel_layout`; authoring needs an account |
| Kit `0.125.0`: wrong-number `WRUN_DECL_*` warnings, `Profile run` and `Profile this script`, `log.*` lines; kit `0.127.0`: up to 1,024 settings (`54af54be91`, `9d8d66742e`) | `src/workers/wrun/wrun-compile-pipeline.ts`, `src/utility/wrun/wrun-compile-diagnostics.util.ts` | [script editor](./script-editor-and-kscript.md) `ks-decl-warnings` | live verification pending | the editor's write paths need an account |
| Saved pane heights come back beside a Clean strip or a side chart (`9546e1dab8`) | `src/utility/chart/offchart-grid-heights.util.ts`, `src/instances/titan-charts.ts` | [indicators](./indicators.md) `ind-pane-sides` | live verification pending | the `pane-sides` override and a reload |
| The Order Book Heatmap refetches the bars a silent live book stream skipped (`4107ad23b2`) | `src/utility/chart/book-live-continuity.util.ts`, `src/services/live-feed.service.ts` | [panels](./right-side-panels.md) `rp-heatmap-live-hole` | live verification pending | a silenced book stream; perf-sentinel `dataload/heatmap-hole-after-feed-break` (`book-silent`) |
| Release Notes `4.62.0`; the pane starts with the row title (`2987c6990e`) | `src/constants/releases.constant.ts`, `src/pages/settings/ReleaseNotes.vue`, `src/components/dialogs/ReleaseNotesDialog.vue` | [Super Search](./super-search-and-settings.md) `set-notes` | 2026-11-30, `51a3af0e08`, a no-session lane: 87 rows led by `4.62.0 Latest`, the pane opening on its title | the per-release dialog's rail not driven; since `eeb8dd81d9` the catalog's latest is `4.63.0` (source, 2026-12-07 on `a9e024b20f`), not yet driven |
| A window that is behind takes the newer copy first, with the heal chip held while it arrives (`d76246499c`) | `src/collab-sync/own-tabs-take-copy.ts`, `src/collab-sync/heal-chip.ts` | unmapped | live verification pending | signed in as the workspace owner in two windows |
| After a typed Indicators search, the first ArrowDown moves off the top row (drawn as picked) to the second (`3b2f5d8b03`) | `src/composables/chart/useIndicatorCatalogV2.ts`, `src/components/dialogs/indicator-dialog-v2/IndicatorSearchBar.vue` | [indicators](./indicators.md) `ind-dialog-arrow` | 2026-12-01, `336a641123`, a no-session lane: `rsi`, highlight row 0 then row 1 (`RSI Pro`) | none |
| Motion rest: 30 s after the last input a desktop page holds its endless CSS animations until the next input; decoration (Streams bars, Black Friday mascot, panel live dots, the ticker price roll, the watchlist flash) is still (`336a641123`) | `src/utility/motion/motion-rest.util.ts`, `src/main.ts`, `src/components/TickerBar/TBMarketStats.vue` | [chart boot](./chart-boot-and-data-plane.md) `boot-motion-rest` | 2026-12-01, `336a641123`, a no-session lane: `__kiyoMotionRest.state()` `resting:true`, `held:2` after 45 s idle, `false` after a click | the off key `kiyo:motionRest.off`, `[data-motion-keep]` and the stilled decoration not driven |
| A pair on a venue that settles it in another currency reads once (Lighter USDCAD reads `USD/CAD`) (`9c3b8355aa`) | `src/utility/symbol-selection/row-display.util.ts`, `src/utility/stocks/stock-display.util.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-pair-once` | 2026-12-01, `336a641123`, a no-session lane: the venue row read `USD` `CAD` `LIGHTER.F` `PERP` | the current-symbol chip, quick rows, the phone header and alert text not checked |
| A typed exchange word (`aapl iex`) opens under the first live US stock, and Enter opens it there, past pinned recents, favourites and dimmed groups (`3127d5f8c8`) | `src/utility/symbol-search-v2/quick-render-list.util.ts`, `src/components/TickerBar/QuickSymbolSearchDropdown.vue` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-stock` | partial, 2026-12-01, `336a641123`, a no-session lane: IEX cell pressed, Enter charted `EQUITIES · TRADES AAPL` on IEX | the past-a-pinned-row case: no pinned AAPL recent resolved on this lane; a signed-in favourite |
| A prediction venue's word on the top bar and pane header uses the quiet venue ink (`09f2b79523`) | `src/components/TickerBar/TBSymbolButton.vue`, `src/components/chart/ChartArea.vue` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-predict` | 2026-12-01, `336a641123`, a no-session lane: Polymarket, grey on both, not violet | Kalshi not driven |
| The shared sound picker: 44 sounds in 7 groups, used by the Tape's sound lines, the alert settings sheet, the alert dialog and the indicator Sounds tab (`0dbfcddd80`) | `src/components/common/SoundPicker.vue`, `src/components/common/SoundPickerField.vue`, `src/constants/alert-sound-catalog.ts`, `src/components/trades/TapeSoundPicker.vue` | [panels](./right-side-panels.md) `rp-tape-sound` | partial, 2026-12-01, `336a641123`, a no-session lane: the Polymarket Tape's Buy line, 7 tabs, 44 tiles, a fixed 401x299, a pick kept the picker open | the crypto Tape's `Tape settings` menu, the alert sheet and dialog (signed in) and the indicator Sounds tab not driven; sound not heard (headless) |
| Alert settings: Ring for, Get louder, Hover pop-up, Add-alert button and Thickness rows; the chart menu's Alert lines submenu and the `alerts:look:*` rows; a ring that lasts with a Stop on the toast; a per-alert sound (`0dbfcddd80`, `b54ff724c6` engine `1329.131`) | `src/components/alert/AlertSettingsView.vue`, `src/store/alertPreferences.ts`, `src/components/chart/ChartContextMenu.vue`, `src/utility/audio/alert-ring.util.ts`, `src/utility/alert/alert-own-sound.util.ts` | [panels](./right-side-panels.md) `rp-alerts`; [Super Search](./super-search-and-settings.md) `ss-alert-look` | live verification pending | a signed-in session with an alert; the chart menu's submenu is gone since `ea00ce5ff0`; the look rows are hidden for a guest |
| Engine `1329.128` and `.130`: an extended Rectangle keeps its text on screen after a coarse-to-fine timeframe switch; a drawing placed ahead of the last candle on a market that closes stays on its candle (`f11bf8d93d`, `cac547e818`) | the engine pins in `package.json` | [drawing tools](./drawing-tools.md) lead | live verification pending | not driven (source only); canvas-only, the perf-sentinel scenarios pin them |
| A broker TP/SL line states the exit's projected P&L (`+$177.50`) in the contract's currency, following a drag (`8cc0142882`) | `src/composables/hyperliquid/useHLOrderLines.ts` | unmapped | live verification pending | a Rithmic or NinjaTrader account with an open position and a bracket |
| A coin's Options row covers every crypto option exchange, with an exchange strip in the pane (`9c7cd90dc5`) | `src/components/options/OptionPickTabStrip.vue`, `src/components/symbolSelection/component/VenuePanel.vue`, `src/utility/options/crypto-option-directory.util.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-kind-rows` | live verification pending | a session (`crypto-options-gate.util.ts`) |
| The options flow 5m tier reads back as far as the gateway answers (about 52 days, 15,000 bars) (`444d357436`) | `packages/wrun-chart-host/src/utility/wrun/wrun-opra-flow.leaf.ts`, `src/workers/indicators/options-flow-tables.worker.util.ts` | [indicators](./indicators.md) (Net Flow) | live verification pending | OPRA data and a pan past 30 days |
| Variational: a quote-priced swap's coin is read from its raw symbol (`US2K-SWAP` reads `US2K`), its funding line reads `long, per payment`, and a scroll-back crosses a closure in one pan (`7949fad7df`, `835dcd4f3a`) | `packages/wrun-chart-host/src/utility/chart/quote-perp.leaf.ts`, `src/utility/chart/session-gap-lazy-probe.util.ts` | [panels](./right-side-panels.md) (Variational panes) | live verification pending | a Variational swap chart restored with a Funding Rate pane |
| The closed-market stock Tape reads its days from the session table (holidays skipped, early close at 17:00), and an empty tape's exchange menu ticks the held pick (`a00f9f8cd9`) | `src/utility/trades/stock-tape-history.util.ts`, `src/components/trades/StockTapePanel.vue`, `src/components/trades/StockTapeVenueMenu.vue` | [panels](./right-side-panels.md) `rp-stock-tape` | live verification pending | the stock tape lookup (the backend) |
| FRED revised values, prediction OI/TPO/trade flow/books, option contracts and venue categories, and stock 30m to 4h candles read from `/v3` (`9cf426d186`, `b704b667af`, `8e65de6c42`, `9717e3a07b`, `12aae0ef92`) | `src/workers/constants/gateway-routes.ts`, `src/workers/v3/v3-instruments.ts`, `src/workers/series/v3-series-adapter.ts` | [chart boot](./chart-boot-and-data-plane.md) (Gateway v3) | source; wire only, no new UI | a CDP socket capture per read; every read rides `/v3` since `1b7d80fd72` |
| Home addresses: the social section at `/chart/home`, `/@handle`, `/clan/<slug>`, posts copied as `/@handle/post/<id>`, old `/board/...` addresses rewritten; the root addresses behind `root-addresses` (`1175653aff`, `0654a60cb7`) | `src/router/home-address.ts`, `src/router/home-address-host.ts`, `build/vite-plugins/home-root-lanes.ts`, `src/router/routes.ts` | [Super Search](./super-search-and-settings.md) `ss-social` | partial, 2026-12-01, `336a641123`, a no-session lane, under the `om-social-network` override: `/chart/board/saved` became `/chart/home/bookmarks` | the root addresses, `/@handle` and the public-page guard not driven; `/clan/<slug>` now opens the clan guest page for a visitor without a Home session (`db95a641a1`; see `omg-clan`, source 2026-12-08) |
| Clans: a Clans tab and place on Home, a clan page, the Start, Find, Invite and Settings sheets, clan chat, and the `social:clans` row (`8ada088371`) | `src/components/academy/social/clans/`, `src/store/social/clans.ts`, `src/composables/superSearch/providers/social.ts` | [Super Search](./super-search-and-settings.md) `ss-social` | partial, 2026-12-01, `336a641123`, a no-session lane, under the override: `social:clans` listed, the Clans tab selected, `/chart/clan/test` showed its failed state | the tab's skeleton never clears without a viewer; sheets and chat need a session and the backend; since `dafe9923e2`, `9446bcdd65`, `db95a641a1` and `c2e9d838ae` the place is one wide page for everyone with Today's three, a Lobby window, a clan dock beside the list, several clans a person, invitations, drops and codes, a waitlist and the Look panel, and `/chart/clan/test` on a no-session lane goes to `ClanGuest` (source, 2026-12-08); since `8db1e6c56e` drops and codes are gone and only a full Open clan has a waitlist (source, 2026-12-09) |
| Articles: the Articles place, the reader, collections, the editor, and the `socialArticles` rows (`3ba685cc84`, `5075ddd46b`) | `src/components/academy/social/articles/`, `src/composables/superSearch/providers/socialArticles.ts` | [Super Search](./super-search-and-settings.md) `ss-social` | partial, 2026-12-01, `336a641123`, a no-session lane, under the override: `socialArticles:place` listed, `/chart/home/articles` showed `articles-place-failed` | a real guest gets no rows (`!isGuest`); the content needs a session and the backend |
| Kit `0.127.1`: a published Indicator may carry up to 128 inputs (was 32); an alert still reads 32 (`a4365b6c3f`) | `package.json`, `tests/workers/wrun/wrun-compile-pipeline.inputs-cap.spec.ts` | [script editor](./script-editor-and-kscript.md) lead | live verification pending | publishing needs an account and the registry |
| The Session Volume Profile's `Levels only` display mode: POC, VAH and VAL lines and no bars, and the `Session VP: levels only mode` palette row (`ef04c4bd61`) | `src/indicators/controls/session-volume-profile/SessionVolumeProfileSettings.vue`, `src/utility/chart/profile-look.util.ts`, `src/composables/superSearch/providers/featureCommands.ts` | [indicators](./indicators.md) `ind-svp-levels-only` | 2026-12-02, `2c7f921bfc`, a no-session lane: a store-added Session VP on COINBASE BTC-USD 1h; `Display mode` `Levels only` wrote `displayMode` `levels-only`, `showDelta` `false`, kept `barWidth` and dropped `Behind candles` and `Hollow bars`; `svp-mode-total` and `svp-mode-levels-only` switched it back and forth | the Aggregated twin, the D and W label letters (canvas) and a reopened card not driven |
| The phone app's sign-in link `/chart/handoff#c=<code>&to=<target>`: `Signing you in`, the fragment stripped, a redeem with a short 404 retry, then the target or `/chart` (`432323b6c3`) | `src/pages/handoff.page.vue`, `src/utility/auth/handoff-target.util.ts`, `src/utility/auth/web-handoff.util.ts`, `src/router/routes.ts` | [boot](./chart-boot-and-data-plane.md) `boot-handoff` | partial, 2026-12-02, `2c7f921bfc`, a no-session lane: a bogus 43-character code showed `handoff-title` `Signing you in`, stripped `#c=` from the address bar and `history.state`, and left for the `to` path; `to=//evil.example` left for `/chart`; no token stored | a real redeem needs auth-service and a phone app code; the `/chart` fallback hits vite's base-URL page on a dev lane |
| A Trend Angle's stats box switches off with its last stat chip and on with any chip (`a0a973d0ea`, engine `1329.136`) | `src/components/objects/ToolStatsSection.vue`, `packages/wrun-chart-host/src/settings-templates/tool-rules.ts` | [drawings](./drawing-tools.md) `dt-trend-angle-stats` | 2026-12-02, `2c7f921bfc`, a no-session lane: four chips off left `showStats` `false`, `stats` `[]` and `tool-stats-off-hint`; `Angle` turned it back on | Reset, templates and a saved drawing without the key not driven |
| Drawings keep their real bars through a history trim, and a trim keeps the bars a chart mounted for its scripts (`a0a973d0ea`, `62dcafdb31`) | `src/composables/chart/useDataRetention.ts`, `src/utility/chart/local-kscript-warmup-backfill.util.ts`, `src/utility/chart/panback-shed.util.ts` | unmapped | live verification pending | needs a long pan past the retention window and, for the script floor, a signed-in script |
| A 24h volume in its own unit: a prediction market in shares, a CME market in contracts, none on an order book ticker that mixes units (`05874cb8c7`, `76a6a99fd7`) | `src/utility/markets/volume-24h-unit.util.ts`, `src/components/TickerBar/TBMarketStats.vue`, `src/components/orderbook/Orderbook.vue` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-predict` | partial, 2026-12-02, `2c7f921bfc`: the Market stats popover on a Polymarket market read `24h Volume 231.0K shares` | CME `contracts` and the phone order book ticker not driven; the popover titles itself with the raw `0x` outcome id |
| The Tape's newest liquidations read from `/v3` (`0a945b08de`) | `src/utility/trades/tape-liquidations-read.util.ts`, `src/utility/trades/tape-liquidations.util.ts` | [panels](./right-side-panels.md) `rp-tape-liq-v3` | 2026-12-02, `2c7f921bfc`, a no-session lane: BINANCE.F BTCUSDT's docked Liquidations listed the day's rows within 5 s | the `/v3` frames not captured |
| Futures broker stops: Breakeven moves every stop short of the entry with a per-stop confirm; the positions row reads every stop and target (`27050.00 +1`) and keeps one whose change is on its way; attached exits follow the position on Rithmic and NinjaTrader, with the Hub Preferences row and `trade:futures-exits-follow` (`9c17e9a5ad`, `2c7f921bfc`, `3ab48c4786`, `3a45653424`, `7865db4491`) | `src/components/dialogs/HLBrokerConfirmHost.vue`, `src/components/futures/phone/FuturesPhoneConfirm.vue`, `src/components/hyperliquid/account-panel/HLPositionsTab.vue`, `src/futures/exit-guard-host.ts` (its rules moved to `@orangecharts/trading-core`), `src/components/trading-hub/HubPreferences.vue` | unmapped | live verification pending; 2026-12-02: `attached exits` lists no palette row for a guest | a signed-in session with a connected futures broker |
| A broker session pane's CME delay card on hover; Rithmic keeps the market left last streaming, two at most (`962ac9e973`, `d90e3ac6ea`); the `Order flow in {mins} min` legend tag is removed (`02344e2515`, `OrderFlowGapTag.vue` deleted) | `src/components/dialogs/cme/CmeDelayHoverCard.vue`, `src/session-feed/providers/rithmic.provider.ts`, `src/session-feed/session-feed.service.ts` | unmapped | live verification pending | a connected NinjaTrader or Rithmic session; since `9b10d283b2` the card opens under its tag (`cme-delay-badge`), clear of the contract chip (source, 2026-12-09) |
| A workspace save with no answer shows one capsule: a mark at 2 minutes, `Can't reach OpenMarket` and Retry at 5, `Saved` when it lands; on a phone it sits above the Home and Terminal tabs (`5d65ece5d0`, `cad4ce45f2`) | `src/components/banners/SaveStatusCapsule.vue`, `src/components/banners/WorkspaceSaveBanner.vue` | unmapped | live verification pending | a signed-in workspace and a save left unanswered; testids `save-status-capsule`, `-mark`, `-title`, `-retry-btn`, `-saved` |
| Plus is no longer offered for Hyperliquid volume: the rail's earn strip and the connect dialog's earn line are gone; the Portfolio card stays only for an account still holding a reward (`4b7fafc3f4`) | `src/components/hyperliquid/account-panel/HLEarnPlusCard.vue`, `src/components/dialogs/HLConnectDialog.vue` | unmapped | live verification pending | a signed-in session with a Hyperliquid wallet |
| The Seller Hub and purchases scroll their cards, and narrow listing rows fold to two lines (`c9505f3b62`) | `src/components/marketplace/sellerHub/SellerHubLayout.vue`, `src/components/marketplace/hub/HubListingsView.vue` | unmapped | live verification pending | the signed-in marketplace |
| TPO hides its volume controls on markets that carry no volume; a capped volume profile draws coarser rows and a TPO without volume none; a TPO session that just opened draws at its neighbour's letter size (`2ed72daac8`, engine `1329.134`, `1329.135`) | `src/indicators/controls/time-price-opportunity/TimePriceOpportunitySettings.vue`, `packages/wrun-chart-host/src/constants/marketCapabilities.constants.ts` | unmapped | live verification pending | a guest's TPO pick walls; canvas for the engine parts |
| The legend's loading dots stay still at rest and in a drag; a synced pane's legend holds while the leading pane's pointer drags (`9a80684850`, `bce05f35cc`, `116fd35166`) | `src/utility/chart/multichart-crosshair-sync.util.ts` | unmapped | live verification pending | the synced hold needs a multi-chart layout (walled for a guest) |
| An indicator whose data the account lacks says `This data is not available for your account.` and stops re-asking (`385ba79985`) | `src/components/chart/LegendDiagnosticCard.vue`, `packages/wrun-chart-host/src/utility/v2/gateway-error-code.util.ts` | unmapped | live verification pending | a gateway `DATA_NOT_ENTITLED` answer |
| wrun: a failure names its gateway, network or access cause (`Sign in to run {name}.`, `You do not have access to {name}...`); an add refused for a missing token offers no Buy or Request; a dead sandbox fails only its Indicator; the hover card keeps its line; kit `0.128.0` refuses a colour cast to an integer (`3012bc5379`, `f4e35b1c7b`, `3132412cf1`, `1de6105adb`, `4894a345f3`) | `packages/wrun-chart-host/src/utility/wrun/wrun-refusal.util.ts`, `packages/wrun-chart-host/src/utility/wrun/wrun-host.service.ts`, `src/composables/chart/useIndicatorCatalogV2.ts`, `src/utility/wrun/wrun-legend-hover.ts` | unmapped | live verification pending | a seeded catalog and a session; ring `wrun_failure_shown` |
| A chart reaches its remembered wrun warm-up depth in one step on the next load, and held installs land between drag strokes (`5348dc31af`, `799ad34aad` and the rest of that run) | `packages/wrun-chart-host/src/utility/wrun/wrun-first-run-depth.util.ts`, `packages/wrun-chart-host/src/host-env.ts` | unmapped | live verification pending | wrun Indicators in a restore; ring lines `wrun-probe-chain-ended` and `indicator-restore-loop` |
| Moving a chart that carries a fixed range profile to another cell keeps it (`8b247b1cb1`) | `src/store/chart.tools-persist.ts`, `src/store/workspace-save-debounce.ts` | unmapped | live verification pending | a multi-chart layout (walled for a guest) |
| Engine `1329.133`, `.137` and `.138`: a chart the app moves holds its work like a dragged one, repaints that change no pixel are skipped, and heatmap rows sit on their price on a log axis (`4a1a3348d7`, `f0e7cdf4d4`, `453a445f05`) | `package.json` | unmapped | live verification pending | canvas and perf only; the heatmap is signed-in |
| `/v3` reads of 2026-12-02: CME and crypto large prints as a series metric, stock TPO, dealer positions, a publisher's newest economic rows and FRED watchlists, OPRA chains, block sizes and markets, BYBIT and DERIBIT by symbol, the normalized pairs and the prediction catalog; chart reads wait until the worker holds a session token (`758a0df7e4`, `65098325fc`, `09db89d299`, `ce199d6160`, `48c6ac6d29`, `62be62731c`, `1837804a64`, `2885f54eb3`, `8ca9951933`) | `src/workers/services/request-token.leaf.ts`, `src/workers/indicators/queue-manager.worker.ts` | unmapped | live verification pending | wire only; a no-session lane drew candles, the Orderbook and the Tape that night |
| Market events poll fast on one loop, only while a major print is due, one URL per asset class (`d30eea5ff7`) | `src/services/market-events.service.ts`, `src/store/market-events.ts` | unmapped | live verification pending | a signed-in session (the backend proxy) |
| The connected ladder sizes each row by its own price edges on a log axis (`5b85e628ae`) | `src/composables/orderbook/useConnectedDom.ts`, `src/utility/chart/connected-dom.util.ts` | [panels](./right-side-panels.md) `rp-orderbook` | live verification pending | tape mode with a standalone DOM and a log scale; testids `ob-dom-connected-row`, `ob-dom-connected-stack` |
| The v2 socket's client tag names the build, `kiyotaka-frontend/<version>-<sha>` (`3c3b334e8c`) | `src/utility/v2/auth-frame.util.ts` | unmapped | live verification pending | wire only (the worker's auth frame) |
| The favourite tools bar shows the selected tool in every theme (`e84843bb4f`) | `src/components/toolsSidebar/toolsWidget/ToolsItemWidget.vue` | [drawings](./drawing-tools.md) | live verification pending | a guest's favourite writes wall; contrast only |
| A pinned `manual` price pane refits on the new market's first rows after a symbol or interval switch, whatever identity they load under, and stays `manual` (`88e0568593`) | `src/utility/chart/domain-switch-scale.util.ts`, `src/store/chart.symbol-pipeline.ts` | [boot](./chart-boot-and-data-plane.md) `boot-scale-refit` | 2026-12-03, `9bee4fa4a1`, a no-session lane: COINBASE BTC-USD 1h pinned `manual` (pane 56,107.8 to 63,433.6), then the AAPL Stock kind row: the pane read 325.6 to 360.7 around 352.07 within 4 s, still `manual` | the tape-identity flip (needs `VITE_STOCKS_V2_WEB_SOCKET_DOMAIN`), a broker session, the index stand-in, an empty first reply and a price-axis gesture cancelling it were not driven |
| The down page Cloudflare serves when any page of the site answers 502 or higher, or a `/chart` page any 5xx: a still notice that keeps checking and reloads the same address (`b797934290`, `6119c4a7f2`, `535cf0dd01`) | `public/down.html` | [boot](./chart-boot-and-data-plane.md) `boot-down-page` | 2026-12-03, `9bee4fa4a1`: `/chart/down.html` read `OpenMarket is not loading right now`, `Reload`, `Checking again in 13…`, `Updates on X` and `Discord`; it stayed put after its first check | the 2026-12-27 words and drawing are source only; the reload on recovery needs a route answering 5xx then the app; the Cloudflare rule lives outside the repo |
| Convert from Pine says `Expect a partial result` for a paste over 200 settings, and such a script waits at the paste (`d32f61c0b7`) | `src/components/scriptEditor/shell/PineConvertDialog.vue`, `src/utility/scriptEditor/pine-source.util.ts`, `src/store/pine-convert.ts` | [editor](./script-editor-and-kscript.md) `ks-pine-large-note` | 2026-12-03, `9bee4fa4a1`, a no-session lane, the dialog opened through `pineConvert.openDialog()`: the note at 201 settings, none at 200 | the user's doors are signed-in and Convert needs Kata; the hold at the paste and the `largeNoteShown` event not driven |
| VWAP and Anchored VWAP seed reads keep the market id's case, so a Polymarket or HIP-4 market's first period is seeded (`d269552908`, `43b97b4e27`) | `src/indicators/controls/vwap/vwap-seed.util.ts`, `packages/wrun-chart-host/src/utility/pool-symbol.leaf.ts` | [indicators](./indicators.md) `ind-vwap-seed-case` | 2026-12-03, `9bee4fa4a1`, a no-session lane: a Polymarket market's first VWAP row centred near 0.63 against a first-bar typical price of 0.53 (the session opened 11 h earlier) | no RED run on the old tree; HIP-4 and Anchored VWAP not driven |
| VWAP reads each formula leg on its own session in the seed (`3d3367f346`) | `src/indicators/controls/vwap/vwap-seed.util.ts` | [indicators](./indicators.md) `ind-vwap-seed-case` | live verification pending | a formula chart with legs on different sessions (a stock and a coin) |
| A formula stored with legs in capitals re-saves when its listed row is picked, and a reopened Polymarket slug is respelt for submit (`43b97b4e27`, `d269552908`) | `src/utility/symbol-selection/formula-entry.util.ts`, `src/components/symbolSelection/SymbolSelectionDialog.vue` | [Super Search](./super-search-and-settings.md) `ss-formula` | live verification pending | a saved formula with capital legs or a Polymarket leg; Polymarket search in a formula needs a session |
| The CFD venue (dark, `cfd-otc`): 204 broker CFDs named `BlackBull` with its icon, the broker CFD row leading index, commodity and pair groups (`b82994d52c`, `71e5fcc063`, `108fbf1572`) | `src/constants/exchange-label-map.constants.ts`, `src/constants/cfd-otc-mark.constants.ts`, `src/components/symbolSelection/SymbolSelectionDialog.vue` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-cfd` | 2026-12-03, `9bee4fa4a1`, a no-session lane under the override: `isOn('cfd-otc')` true, and `blackbull`, `us500` and `xauusd` listed no BlackBull row | live verification pending for the rows, icon and labels: a guest reads the venue flags off; the 2026-12-03 reason (the gateway lists the venue to internal roles only) no longer holds, since 2026-12-07 the gateway serves the venue to every signed-in account (`docs/features/data/cfd-otc.md`; source, 2026-12-09); the product's `AGENTS.md` still says never to name the broker |
| Variational Omni perpetuals and swaps trade on its testnet: ticket menu, account panel, chart lines, connect sheet, Trading Hub tile, cancel and close sheets (`92785ff743`) | `src/composables/superSearch/providers/cexTrading.ts`, `src/utility/cex/cex-venue-network.util.ts`, `src/environment/build-config.ts` | [Super Search](./super-search-and-settings.md) (the Polymarket row) | 2026-12-03, `9bee4fa4a1`: a guest's `variational` and `link variational` list only `symbols:open-search-btn` | live verification pending: needs a session, `variational-execution` and a `VITE_CEX_TESTNET=true` build, plus Ed25519 keys |
| A cancel or replace is asked for by what it takes on every venue; the confirm shows the order, and a venue that cannot change an order says so (`b2ee13e4f1`) | `src/store/hyperliquid-orders.ts`, `src/utility/hyperliquid/cancel-preview.util.ts`, `src/composables/hyperliquid/useHLOrderConfirm.ts` | unmapped | live verification pending | a session with a connected venue (Hyperliquid or a futures broker) |
| Exchange order-history rows show the venue's order id and fill figures (`dda058599b`) | `src/utility/cex/cex-venue-order-id.util.ts`, `src/services/cex-overlay-bridge.service.ts` | unmapped | live verification pending | a session with an exchange account that has history |
| A NinjaTrader partial close lowers the attached stop and target as one linked pair (`50886a0760`) | `src/store/futures-session.ts`, `src/futures/exit-guard-host.ts`, `src/ninjatrader/entity-fold.ts` | unmapped | live verification pending | a NinjaTrader account with `futures-ninjatrader` |
| Paper: a quiet market stays tradable while its session is open and its feed is up, and a refusal names its cause (`1b9fc19f72`) | `src/services/paper-feed.service.ts`, `src/utility/cex/paper/paper-price-state.util.ts` | unmapped | live verification pending | a signed-in session with paper on |
| Follow and publish toasts keep their button labels on one line (`5d19f394df`) | `src/components/notification/primitives/PillButton.vue`, `src/components/notification/content/FollowContent.vue` | unmapped | live verification pending | a session that receives a follow or publish toast |
| wrun: a live poll asks no lane the market does not serve, and a settings run slower than the retry window spends its retries and reads `Not applied` (`42a3cd91ad`, `1bc35f3402`) | `packages/wrun-chart-host/src/utility/wrun/wrun-live-tick.util.ts`, `src/store/chart.indicator-mgmt.ts` | [indicators](./indicators.md) | live verification pending | wire only for the poll; a hosted settings run that times out |
| CRYPTOCAP dominance at 10m, 45m, 2h and 3d reads one series' closed range from `/v3` (`7a06b67c0d`) | `src/workers/series/v3-series-adapter.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-cryptocap` | live verification pending (attempted 2026-12-03 on `9bee4fa4a1`: not on a guest's dial; the Custom moment read `10m is not available on this chart`, and the same for the other three) | a session whose dial carries the four sizes, plus the debug ring for the `/v3` lane |
| US stock candles at every fixed size from 1m to 1Y, stock raw and large prints, OPRA contract candles, strike and expiry flow, option leaders and contract card, CME option and per-order prints and dealer positions, and Variational's closed ranges read `/v3` (`51057c4090`, `1f20e44e15`, `9bee4fa4a1`, `ca3025ab83`, `b6471de8c1`, `8a8ab06b44`, `47a1fd1e80`, `cf368af9e3`, `6bd0f8df13`) | `src/workers/series/v3-series-adapter.ts`, `src/services/v2.service.ts` | [boot](./chart-boot-and-data-plane.md) (table reads on v3) | live verification pending | wire only, paired equal to v2; the stocks, OPRA and CME planes need their gate hosts and entitlements |
| A background history load lands as one commit, held while a hand moves any chart of the page and folded only while a person is on it; restore slices paced the same way; pane-sides reads from one index; heatmap probes skipped on venues without the data; small value fades held still; engine `1329.140` and `1329.141` (`fd6f418fca`, `0ff57920cb`, `a6eea6f9f9`, `c937d2662e`, `2d64eebfe6`, `f1d3216c96`, `6d4f1527b6`, `458465263b`, `b17b5d2267`, `5f6a4c4307`, `26295a6889`, `c962553a4b`, `ccc0793cc1`, `1a6857c499`) | `src/utility/chart/background-history-hold.util.ts`, `src/utility/chart/lazy-load-range.util.ts`, `src/composables/chart/usePaneValueWait.ts` | [boot](./chart-boot-and-data-plane.md) | live verification pending | perf and frame-time only; the debug ring or the perf-sentinel harness |
| A broker session feed whose history load fails says `Load failed · {source}` on the symbol button; pressing it asks again and stops there (it no longer opens search), and a failure at an interval out of reach reads `Delayed at this interval · {source}` (`d122e12426`, `395a5ed78f`) | `src/components/chart/SessionFeedChip.vue` (`session-feed-chip`), `src/session-feed/session-candle-chip.util.ts`, `src/session-feed/session-feed.service.ts` | unmapped | live verification pending | a connected Rithmic session whose history replay fails; no QA seam forces the failure |
| A wheel over a chart cell's card (the watermark, the pane action bar, the closed-market note, the CME real-time card) zooms the chart; the interval switch overlay keeps its wheel (`08f4371f40`) | `src/composables/chart/useChartCellCard.ts`, `src/composables/chart/useChartWheelZoomBridge.ts`, `src/components/chart/ChartWatermark.vue` | [boot](./chart-boot-and-data-plane.md) `boot-wheel-card` | 2026-12-04, `395a5ed78f`, a no-session lane: `.tc-watermark` and `.chart-pane-action-bar` carry `data-wheel-zoom-bridge="cell"`; three synthetic `WheelEvent`s (`deltaY` -240) on each took the viewport from `0`-`254` to `68.8`-`254` to `119.0`-`254` | the CME card and the closed-market note need a CME account or a closed market; a trusted wheel through the harness does not zoom the chart at all (boot gotcha) |
| A trusted wheel streak of three or more zoom steps over a plot that moves nothing logs one `chart-wheel-dead` ring entry and one `chart:wheel-dead` event, three per page load (`05453e01c6`) | `src/composables/chart/useChartWheelDeadProbe.ts`, `src/utility/chart/wheel-dead-probe.util.ts` | [boot](./chart-boot-and-data-plane.md) `boot-wheel-card` | live verification pending (attempted 2026-12-04 on `395a5ed78f`: synthetic wheels at the zoom floor logged nothing because the probe drops `!isTrusted` events, and per-call `mouse wheel` arrives slower than its 400 ms streak gap) | a trusted wheel burst inside 400 ms gaps, then `__dumpKiyoLazyLoadDebug()` |
| A Fibonacci Retracement, Fib Trend, Fib Time Zone or Fib Trend Time has a `Show trend line` switch in its settings' Lines fold, off while the diagonal's colour is see-through (`f402212c28`, engine `1329.143`) | `src/components/objects/tool-prop-sections.ts`, `packages/wrun-chart-host/src/settings-templates/tool-rules.ts` | [drawing](./drawing-tools.md) `dt-fib-trend-line` | 2026-12-04, `395a5ed78f`, a no-session lane on FX OTC EUR/USD 1h: `tool-props-showTrendLine-toggle` read `aria-checked` `true`, one click set it and `settings.showTrendLine` to `false` and the diagonal left the chart, a second click drew it again | the see-through-colour reading, templates, Save as default, Reset, and the other three types not driven |
| A typed major currency (`eur`, `yen`, `gbp`, `chf` ...) opens its dollar pair's group, Enter opening its first row; in a pair's group Spot sits second, after a CFD when one is listed (`701ff501d2`) | `src/utility/symbol-search-v2/forex-spot.util.ts`, `src/utility/symbol-search-v2/kind-rows.util.ts`, `src/utility/symbol-search-v2/dialog-benchmark.util.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-forex` | 2026-12-04, `395a5ed78f`, a no-session lane: `EUR` headed `EUR/USD` with Spot, Perpetual (4 venues) and Exchange spot (KRAKEN); `yen` and `JPY` headed `USD/JPY`; `eur` then Enter charted FX OTC EUR/USD (252 bars); `usd` and `sek` stayed flat | the CFD-first order needs the CFD venue released for the session |
| Bitget is retired for every session: hidden from the rail, scope words and filters, its reads refused (`exchange BITGET is retired`), and saved Bitget watchlist rows pruned (`0c58be282c`) | `src/constants/hidden-exchanges.leaf.ts`, `src/utility/exchange-visibility.util.ts`, `src/workers/series/unreleased-venues.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-forex` | 2026-12-04, `395a5ed78f`, a no-session lane: `bitget` listed only the BGB and BGB.D token rows, and the exchange filter's search read `No exchanges match` | a guest never saw Bitget; the watchlist prune needs a session with a saved Bitget row |
| The Options root list keeps a stock's option root apart from a futures root of the same letters (`ES` Eversource beside the E-mini) (`34b4b46575`) | `src/utility/options/optionable-groups.util.ts`, `src/services/any-venue-option-chain.service.ts` | [right-side panels](./right-side-panels.md) (Options) | live verification pending | the Options panel stops at the sign-in wall for a guest |
| The phone chart's pull-up sheet gains Trade (the pane's own ticket, every lane) and Positions (broker accounts or the Hyperliquid account) tabs, and a quick trade pill that fits a phone (`00155ee4e6`, `7eca5c8882`, `baf6a39b14`, `c41fc2548a`) | `src/components/mobile/MobileChartPullUpSheet.vue`, `src/components/hyperliquid/trade/PaneTradeTicket.vue`, `src/components/hyperliquid/HLQuickTradePill.vue` | unmapped | 2026-12-04, `395a5ed78f`, a no-session lane under `set device "iPhone 14"`, guest absence only: the grab read `Pull up for order book and stats`; a tap raised `Verify your email to unlock Order Book Data`; `mobile-chart-pullup-trade-btn`, `-positions-btn` and `hl-quick-trade` counted 0 | the tabs are signed-in only (`useTradingHubOn`); the ticket needs a pane lane (paper, exchange, wallet or broker); a narrow viewport alone does not reach the phone shell, it needs a mobile UA |
| Rithmic: a dropped live quote is said over the chart and a stalled one hidden, and a plainly closed quote comes back with the session's retry; Rithmic capture notices draw beside the marks as one paragraph (`50d4871f61`, `d5547964e7`, `d5aed23f51`) | `src/components/banners/BrokerQuoteCapsule.vue`, `src/composables/futures/useBrokerQuoteCapsule.ts`, `src/workers/rithmic/rithmic-quote.worker.service.ts`, `src/utility/capture-footnote.util.ts` | unmapped | live verification pending | a connected Rithmic session |
| Broker ticket round 2026-12-03: a refusal names the market, not the wire coin; a broker exit survives a dollars-to-ticks unit switch with no price; a market order with dollar TP/SL sends when no quote is live; an order press that only fills the ticket says `Not sent: finish this order on the trade ticket` (`7ffa949160`, `b64795c651`, `b5c7ef12a1`, `f9329e7303`) | `src/utility/trading/venue-words/index.ts`, `src/components/hyperliquid/trade/HLTradeTicketPanel.vue`, `src/utility/trading/broker-leg-ticks.util.ts`, `src/utility/hyperliquid/ticket-handoff.util.ts`, `src/components/chart/ChartMenuOrderCard.vue` | unmapped | live verification pending | a signed-in session with a paper, exchange or futures broker lane |
| An unanswered entitlement is never read as not owned: the stock feed chip, CME delay badge and real-time cards sell only on a confirmed answer (`917908b3a6`) | `src/components/chart/StockFeedChip.vue`, `src/components/chart/CmeDelayBadge.vue`, `src/components/dialogs/market-data/MarketDataRealtimeCard.vue` | unmapped | live verification pending | a signed-in session whose entitlement records are still loading |
| The symbol dialog's Yours list shows YOUR SERIES rows with a newest value and change, All / Mine / Following filters, followed feeds and the om watch mascot; a change too small to round reads `<0.01%` (`67ef6a6015`, `f2c49828bb`) | `src/components/symbolSelection/component/YoursSeriesList.vue`, `src/components/symbolSelection/component/YoursFeedPanel.vue`, `src/utility/chart/feed-latest-reading.util.ts` | [feed views](./feed-views-and-candles.md) | live verification pending | a signed-in session with `feeds`, a relay with a published or followed feed |
| A kScript that reads candles opens on a seconds chart instead of `Unsupported interval` (`e15dc2efb8`) | `src/utility/chart/pane-interval.util.ts` | [editor](./script-editor-and-kscript.md) | live verification pending | kScript is retired on this tree for a guest; a seconds chart and a candle-reading script |
| Twelve templates keep the space between two values (`1 contract 27257.75`, `Platform fee 1%`) (`e463a136ef`) | `src/components/dialogs/HLCancelConfirmDialog.vue` and eleven other templates | unmapped | live verification pending | most need a session (broker confirm, layout publish); the scanner, earnings and pulse rows are untried |
| A saved candle hole is not adopted after an absence on session markets (`94d2a607c1`); a cloud wrun Indicator computes its history in one run, not 900-bar pages (`c87636fe5f`) | `src/services/ohlcv-cache.service.ts`, `src/utility/chart/data-fetching.util.ts`, `packages/wrun-chart-host/src/utility/wrun/wrun-socket-row-source.ts` | [boot](./chart-boot-and-data-plane.md) | live verification pending | a CME contract reloaded after an absence; a cloud-lane wrun Indicator |
| Book, profile and TPO block sizes from `COIN_BLOCK_SIZES`; CME expiry directories and strikes, OPRA lookups, registries and chain folds, Deribit and options dealer positions grouped, paired crypto liquidation, print and pool shapes, stock trade bars, seconds and custom candles, and saved-list tape rows by wire venue read `/v3`; OPRA flow sessions keyed on their anchor (`f2f01c9854`, `d03ac49aed`, `c514d41b7b`, `376f9400a5`, `563a921935`, `0521cf98f0`, `0a668237f7`, `2119b2a581`, `dede425a27`, `93c46572f7`) | `src/workers/v3/v3-instruments.ts`, `src/workers/v3/v3-one-off.ts`, `src/workers/series/v3-series-adapter.ts` | [boot](./chart-boot-and-data-plane.md) (table reads on v3) | live verification pending | wire only; the CME, OPRA and stocks planes need their gate hosts and entitlements |
| A wrun Indicator docks up to four side tables or tile sets in a strip at the chart's right edge (cells 480 px or wider, desktop), and a click on a table row picks which row group draws, saved without a rerun; kit `0.130.0`, engine `1329.145` (`99a972b2e7`) | `packages/wrun-chart-host/src/utility/wrun/wrun-panel-mount.util.ts`, `packages/wrun-chart-host/src/utility/wrun/wrun-panel-select.util.ts`, `src/utility/wrun/wrun-panel-select-apply.util.ts`, `dev-fixtures/wrun-fixtures/sma-dock-select/` | [indicators](./indicators.md) `ind-wrun-dock-select` | 2026-12-05, `5e29a3a700`, a no-session lane through Aside on the dev fixture: the `Averages` strip (`SMA 20`, `SMA 50`, `SMA 200`, `From close`) moved the price scale from x 1360 to x 1120; clicks moved the pill to SMA 50 and SMA 200 with only that line drawn and `computes` `0` | the strip is canvas (click by position); the saved pick row, undo, a narrow cell, the phone and the cloud lane not driven |
| A row the price or time axis menu greys out shows no check mark (`76e87ad4f6`) | `src/components/chart/PriceAxisContextMenu.vue`, `src/components/chart/TimeAxisContextMenu.vue` | [boot](./chart-boot-and-data-plane.md) `boot-axis-menu-held` | 2026-12-05, `5e29a3a700`, a no-session lane through Aside: on BTC-USD 1h `labels-pre-post-market` carried `menu-item--disabled` and no `.menu-item__leading-check` | the `1d` holds (`labels-symbol-prev-close`, the time-axis session rows) not driven |
| The guest button reads `Guest mode` as plain text with no pill, border or icon, and the screenshot button draws a Lucide camera (`784f86a727`) | `src/components/GlobalNav/ProfileButton.vue` (`profile-guest-mode-btn`) | [boot](./chart-boot-and-data-plane.md) `boot-guest-mode-btn` | 2026-12-05, `5e29a3a700`, a no-session lane: the screenshot button's `aria-label` `Screenshot` with `svg.lucide-camera`; `profile-guest-mode-btn` absent | live verification pending for `Guest mode`: since `31d378fdfb` any signed-out lane shows it, so it needs no backend (source, 2026-12-24) |
| A pane keeps its hours choice per session family: a stock on ETH stays ETH after a CME future and back, and a future on RTH stays RTH after a stock (`6efae00f82`) | `src/components/footer/FooterChartSessionMenu.vue`, `src/utility/chart/session-memory.util.ts`, `src/utility/chart/rth-session.util.ts` | [boot](./chart-boot-and-data-plane.md) `boot-footer-session` | live verification pending (attempted 2026-12-05 on `5e29a3a700`: AAPL took ETH, but `es` listed no CME row on this seat) | a seat with CME futures in search |
| A tab never erases another tab's kept pane choices (session hours, back-adjust, last heatmap, Tape venue, closed panels, Board tile marks) (`909d7b5c46`) | `src/utility/common/keyed-memory.util.ts`, `src/utility/chart/session-memory.util.ts`, `src/utility/chart/back-adjust-memory.util.ts`, `src/utility/chart/heatmap-last-type.util.ts` | [boot](./chart-boot-and-data-plane.md) `boot-footer-session` | live verification pending | two tabs writing different pane choices, then a reload |
| A live stream that stalls with its socket open re-reads the bars it missed, at most 2 reads on a seconds chart, at most 250 bars, and nothing across a scheduled closure (`1e6c8a6343`, `e5e24ac222`) | `src/utility/chart/main-forming-fold.util.ts`, `src/utility/chart/data-fetching.util.ts`, `src/utility/chart/market-status.util.ts` | [boot](./chart-boot-and-data-plane.md) | live verification pending | a real stream stall; the perf-sentinel scenario `dataload/live-stall-closed-reread`, ring `main-live-stall` |
| A trades read on FX, an index, CRYPTOCAP, a quote-priced perpetual or a CFD fails before the wire (`invalid request (not sent): FX venues publish no trades`) (`0ebe0838b3`) | `src/workers/series/read-series.ts` | [boot](./chart-boot-and-data-plane.md) | live verification pending | a trades surface on a quote-only market; which guest surface asks one is unconfirmed |
| A starred typed interval width gets its own cell in its unit row, so its star can be cleared from any interval (`c65e5c96de`) | `src/components/TickerBar/TBIntervalSelector.vue`, `src/utility/chart/interval-picker.util.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `tb-interval` | live verification pending | `typed-interval-widths` (default off) and a session: a guest's star raises the `Favorites` wall |
| The footprint hover card's delta takes the footprint's own Buy and Sell colours; a footprint or TPO carried to another market drops its row block, row height and GEX chain pick (`4d6368641e`, `1f41fa4534`) | `src/components/chart/ProfileCellHoverInspector.vue`, `src/utility/chart/chart-type-settings-memory.util.ts`, `src/utility/chart/indicator-market-key.util.ts` | [indicators](./indicators.md) | live verification pending | footprint and TPO are walled for a guest (`VOLUME_FOOTPRINT`, `TIME_PRICE_OPPORTUNITY`) |
| A published Indicator's rename reaches the chart rows still carrying its first name, and a restore never undoes it; the editor's Run keeps a saved Indicator; a refused publish shows its way out in the publish dialog (`db14de4bde`, `af997869a5`, `b77f98ad3f`, `016240d0a4`) | `src/store/chart.add-indicator.ts`, `src/components/scriptEditor/shell/IndicatorPublishDialog.vue` (`registry-refusal-action-*`) | [editor](./script-editor-and-kscript.md) | live verification pending | a signed-in author with the editor and a published Indicator |
| Watchlist round 2026-12-04: a folded symbol panel stays folded when a row opens, the list's own open ends at its landing, the highlight follows the chart's market, a US stock shows its regular close and extended-hours move (`Extended hours`: `Column` or `Second line`), and a tick tints only the digits it moved (`814ea53bc6`, `44539b0648`, `c0d24d40fa`, `c02abdb9f2`, `4b52c72eb0`) | `src/components/watchlist/Watchlist.vue`, `src/components/watchlist/WatchlistRow.vue`, `src/composables/watchlist/useWatchlistSymbolPanelHost.ts` | [watchlist](./watchlist.md) | live verification pending | behind the Watchlist wall |
| The options search lists the exact root first (`AAPL` before `AAPB`); the OPRA chain summary reads the gate's `/v3`; OPRA trade units read in lists of 1,000 contracts (`e2375cbfe9`, `4075838b27`, `ee8905f332`) | `src/utility/options/option-root-order.util.ts`, `src/services/any-venue-option-chain.service.ts` | [right-side panels](./right-side-panels.md) (Options) | live verification pending (attempted 2026-12-05 on `5e29a3a700`: a guest's `aapl` in the symbol dialog lists no options row) | the Options panel stops at the wall for a guest |
| Ask answers with the one guide its judge names instead of listing the closest ones (`7c40d53bea`) | `src/ask/kb/rerank.ts`, `src/ask/decide/index.ts` | [Super Search](./super-search-and-settings.md) | live verification pending | a how-to question in Ask; whether a no-session lane can ask was not checked |
| A signed-in `/chart/new?symbol=` link opens a temporary workspace, outside the plan's cap, cleared unless kept (`9270815433`) | `src/composables/chart/useWorkspaceInitialization.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-new-link` | live verification pending | a session; the signed-out link never reaches the `/new` boot |
| The symbol row's chips yield whole from the end when the row is too narrow (the stock feed and CME delay chips never yield, the session feed chip last), and the broker chip's card names Rithmic in its contract limit and its wait (`{source} allows {count} at a time`, `{source} goes live at {time}`) (`f2fbe5c95b`) | `src/composables/chart/useLegendChipFit.ts`, `src/components/chart/ChartSymbolButton.vue`, `src/components/chart/SessionFeedChipCard.vue` (`session-feed-chip-card`) | unmapped | live verification pending (attempted 2026-12-05 on `5e29a3a700`: a guest AAPL pane carried one chip, `stock-feed` `Trades`, at 1440, 900, 700 and 600 px, never yielded) | two or more chips on one narrow pane (a CME future, Light charts or a split); the card needs a connected Rithmic session |
| Broker round 2026-12-04: a NinjaTrader quote socket closed on its first frame counts as lost; Rithmic re-asks a subscribe refused after a stream check, keeps a contract subscribed through an unanswered unsubscribe, records which layer holds a stale quote, starts the fill when the CME tier confirms and tells a joined tab the session is live; an exchange refusal reads in the app language; every filled order says a fill line and Variational states its own facts (`5e29a3a700`, `84c656fbfb`, `39f0d66a88`, `df5bf1e741`, `09822c2a1f`, `e7cbdd44b1`, `92654e9be5`, `932fec6149`, `8f300992b8`, `5f474195e8`) | `src/workers/ninjatrader/ninjatrader-quote.worker.service.ts`, `src/session-feed/session-candle-wake.ts`, `src/composables/hyperliquid/useQuickTradePillPane.ts`, `src/workers/rithmic/rithmic-quote.worker.service.ts`, `src/futures/quote-mismatch.ts`, `src/utility/cex/cex-refusal-text.util.ts`, `src/components/chart/ChartMenuOrderCard.vue` | unmapped | live verification pending | a session with the matching broker or exchange account |
| Variational candles and open interest, crypto COIN option flow, CBOT, NYMEX and COMEX floored option prints, the Options Flow print poll's OPRA shapes, the stock tape heatmap and tape aggregated volume, and CRYPTOCAP at every paired size read `/v3` (`65c73ab503`, `2faa56217f`, `dff3b47d40`, `0127ea24a1`, `9e59e4797a`, `bcaeec23ba`, `8426f9802f`) | `src/workers/series/v3-series-adapter.ts`, `src/workers/constants/gateway-routes.ts` | [boot](./chart-boot-and-data-plane.md) (table reads on v3) | live verification pending | wire only, paired equal to v2; the Variational, CME, OPRA and stocks planes need a session or their gate hosts, and a CRYPTOCAP dial with 10m, 45m, 2h and 3d |
| A time-synced follower chart asks for a frame instead of a forced paint; the engine pins `1329.144`, then `1329.145`, so a drag on a heavy chart stalls less (`624c72a496`, `1672ee033d`, `99a972b2e7`) | `src/utility/chart/multichart-time-sync.util.ts`, `package.json` | [boot](./chart-boot-and-data-plane.md) | live verification pending | perf only; multi-chart is walled for a guest; the perf-sentinel harness |
| The gear opens a drawing's settings as a tabbed window beside the drawing (never over it, its dragged place remembered on the device), with `Reset` and `Advanced…` in its foot; `Advanced…` opens the Objects detail page; a closed section row shows its values (`c0a0a98b58`, `67010bc33e`, `fe7ce76c9d`, `3108f7dad6`) | `src/components/chart/ToolQuickBar.vue`, `src/components/toolsSidebar/toolsWidget/ToolSettingsWindowFrame.vue`, `src/utility/chart/tool-settings-window-placement.util.ts` | [drawing](./drawing-tools.md) `dt-settings`, `dt-settings-advanced` | 2026-12-06, `f3e42e8cc2`, a no-session lane: a Fib's `tool-settings-window` (`role=dialog`, `Fibonacci Retracement`) at `811,190` beside the drawing ending at `800`, tabs Style, Text, Levels, Position, Show on; the closed `Lines` row read `2 · Solid · Dotted · 2`; `Advanced…` closed it and opened `objects-detail-page` with the drawing still selected | the window's `Escape` (source: closes it and keeps the selection), its dragged place across a reopen, an FRVP's own tabs and the phone card not driven |
| A level list ends in `Add level`: a typed value appends an enabled level, and only an added level has a remove button (`04fe475af0`) | `src/components/objects/LevelsGrid.vue` | [drawing](./drawing-tools.md) `dt-add-level` | 2026-12-06, `f3e42e8cc2`, a no-session lane: a Fib's `levels-add`, `3`, `Return` took `fibLevels` from 24 to 25 and added one `levels-remove` (`Remove level`) | horizontal, vertical and Parallel Line lists, and the refused values, not driven |
| A single Long or Short Position reverses to the other side under a new id, target and stop mirrored, from its more menu or right-click menu; with linked alerts a confirm asks first (`0fef576951`) | `src/utility/chart/drawing-selection-actions.util.ts`, `src/components/chart/ToolQuickBar.vue`, `src/components/chart/ChartContextMenu.vue` | [drawing](./drawing-tools.md) `dt-position-reverse` | 2026-12-06, `f3e42e8cc2`, a no-session lane: `tqb-menu-reverse` turned `LongPosition` into `ShortPosition` with a new id, SL above and TP below; undo not read | `chart-ctx-drawing-reverse` and the linked-alert confirm (alerts are walled) not driven |
| A drawing's Clone reads `Duplicate` in the floating bar's menu and the right-click menu (`09115d0ec9`) | `src/locales/en.json` (`toolsSidebar.toolWidget.clone`, `chart.contextMenu.clone`) | [drawing](./drawing-tools.md) `dt-context` | 2026-12-06, `f3e42e8cc2`, a no-session lane: `tqb-menu-clone` and `chart-ctx-drawing-clone` read `Duplicate`; the right-click one made a second trend line | none |
| The Settings nav is grouped (`ACCOUNT`, `APP`, `HELP`); Appearance is its own desktop page and the old Preferences page is `Language` (`6b1bb8f138`, which also drops Appearance's phone-only mark in `src/composables/superSearch/providers/settings.ts`) | `src/components/dialogs/SettingsPagesDialog.vue` | [Super Search and settings](./super-search-and-settings.md) `set-appearance` | 2026-12-06, `f3e42e8cc2`, a no-session lane: `settings-pages-nav-appearance-btn` showed `Mode` and `Chart colors` (four `appearance-mode-*`, eight `preferences-theme-*`); `-language-btn` showed only the 13 `language-option-*` | a guest JWT's shorter nav not seen; the phone drawer (`Preferences`, `Release Notes`) not driven |
| Cmd or Ctrl 1 to 8 bring the layout tab at that position to the front and 9 the last one; the strip takes the key even where no tab moves (`defcf26546`) | `src/composables/workspace/useLayoutTabNumberKeys.ts`, `src/utility/workspace/tabs/tab-number-key.util.ts` | [Super Search and settings](./super-search-and-settings.md) `set-layout-tab-keys` | partial, 2026-12-06, `f3e42e8cc2`, a no-session lane with one tab: a `Meta+1` `keydown` on `window` came back `defaultPrevented` | product gap: the two shortcut rows the commit adds (`Go to layout tab 1 to 8`, `Go to the last layout tab`) are not on the Keyboard shortcuts page (its search for `layout tab` found nothing; the page lists keymap commands only); a real switch needs two tabs (signed in) |
| The copy round: names and titles in sentence case, `…` for three dots, `Couldn't` errors, no `please` or `successfully`, wall titles sentence-cased (`a5918421ea`, `c00f65c3c5`, `767d914a46`, `66215dda9f`, `e3ace34f3b`, about 1,050 changed English strings) | `src/locales/en.json` | every guide (copy notes in each) | partial, 2026-12-06, `f3e42e8cc2`, a no-session lane: `Verify your email to unlock Indicator editor`, `Keyboard shortcuts`, `Release notes`, `Language`, `Scales and spacing`, `Trading hours`, `On screen`, `Up color`, `Duplicate`, `Connection lost. Reconnecting…` | older drive records in the guides quote the old words; the signup modal's `Create free account` (`guest-signup-modal-cta-btn`) needs a guest token, which a no-session lane lacks |
| A plain toast is an action message at the bottom centre above the footer; a notification (`notification: true`) is a card in a top-right stack of three under the top bar (`21c7823700`, `5fcf321aa0`, `a7ea04f3c7`, `fd584e7867`, `1be6adbb86`) | `src/components/notification/ToastContainer.vue`, `src/components/notification/ToastActionMessage.vue`, `src/components/notification/ToastBannerStack.vue`, `src/components/notification/ToastBanner.vue` | [Super Search and settings](./super-search-and-settings.md) `set-lite` | partial, 2026-12-06, `f3e42e8cc2`: `toast-action` `Lite charts off. Change it anytime in Settings. Undo` at `570,794`, 299 by 58 | a `toast-banner` (the Lite auto-on notice on a weak device, order cards) not raised on this lane |
| A signed-out reader opening a shared om gets a public page: the post, its author, replies, Sign in and Create account; not-available and failed states (`a89421094f`, `f3e42e8cc2`) | `src/pages/OmGuestPage.vue`, `src/router/om-guest-routes.ts`, `src/composables/om-guest/om-guest-head.ts` | [om guest page](./om-guest-page.md) `omg-private`, `omg-failed` | 2026-12-18, `e807755591`, a no-session lane through Aside (backend unreachable): `/home/post/not-a-real-id` read `This post is not available` with `Sign in` and `Open the chart`. Before that: 2026-12-06, `f3e42e8cc2`, a no-session lane: `/chart/home/post/not-a-real-id` moved to `/home/post/…` and read `This post is not available` with `noindex`; a 24-hex id read `The post did not load.` with `Try again` | `omg-om` and the canonical link need an API serving a public om; the card addresses (`/@<handle>/…`) not driven |
| A chart whose live prices stopped while its socket stays open greys over 2 s under a `Your connection dropped` / `Reconnecting…` capsule (`b70a161c1e`, flag `live-stopped-sign`, on) | `src/components/banners/LiveStoppedCapsule.vue`, `src/composables/live/useLiveStoppedSign.ts`, `src/utility/live/live-stopped.util.ts` | [boot](./chart-boot-and-data-plane.md) `boot-live-stopped` | live verification pending; attempted 2026-12-06, `f3e42e8cc2`: a lane whose feed never ticked raised the connection strip and the grey `Connection lost` banner instead, and no `live-stopped-capsule` mounted (the strip outranks it) | a socket that stays open and silent without a strip; no window seam |
| The OM Board has no button in the top bar since `b15dc1ca37` (added in `97f48efae4`) nor in the footer, and opens from Super Search; Global, clan chats and messages are one Chat place (the 2026-12-11 hiding of person-to-person messages and the phone's Board slot are reverted by `49e7a4c6dd`); one clan a person, Lobbies, joining by approval and roles (`97f48efae4`, `7a0abe3131`, `7c9a4c4a5b`, `5f74ee90fd`) | `src/composables/superSearch/providers/academy.ts`, `src/components/GlobalNav/Navbar.vue` | unmapped | live verification pending; source re-read 2026-12-22 | a signed-in session with `om-social-network` on |
| The house dialog: a 64 px head with the X last, a 64 px footer split in halves on a phone, one way out (no drag, no scroll-to-top), alert, small and medium tiers, and a confirm that defaults to the safe answer (`eba6c79de5`, `818699c66d`, `a5412a84d8`, `fa1b5f4ac5`, `bfbe298ca6`, `a9b330a238`) | `src/components/common/Dialog.vue`, `src/components/common/ConfirmDialog.vue` | unmapped | live verification pending | a guest reaches few house dialogs; a confirm needs a signed-in delete or reset |
| The CFD venue Fusion Markets (`CFD_OTC_2`) and the CFD quote ladder in the Book and DOM tabs (`9a8ab8c924`) | `docs/features/data/cfd-quote-ladder.md`, `packages/wrun-chart-host/src/constants/feature-flags.constants.ts` (`cfd-fusion`, `cfd-otc-book`, `cfd-fusion-book`) | [symbol search](./symbol-search-and-ticker-bar.md) (the CFD rows) | live verification pending | three dark flags, none in `GUEST_DEFAULT_FLAGS` |
| The GEX profile's Abs GEX levels and count (Net GEX), weekly and monthly expiry picks with Cumulative or Selected, every series of the named day kept (`99d4289a3d`, `dd5104bf26`) | `src/indicators/controls/options-gex/OptionsGexSettings.vue`, `src/indicators/controls/options-gex/index.ts` | unmapped | live verification pending | a signed-in session with OPRA options |
| A volume profile's `Other side` row (`Volume only` or `Delta`, delta on the far side of the line) with its own buy and sell colours, and the Super Search row `svp-other-side-delta` (`fad81524e4`, `fcf610dc8e`) | `src/composables/superSearch/providers/featureCommands.ts`, `docs/features/indicators/profiles.md` | [indicators](./indicators.md) (profiles) | live verification pending | the palette row shows only where `profileOtherSideEngineAvailable()`; a profile add is walled |
| The Super Search settings row `trade:one-click-ladder-orders` (aliases `dom`, `ladder orders`) opens the Trade page's DOM trade mode row | `src/composables/superSearch/providers/settings.ts` | [Super Search](./super-search-and-settings.md) | live verification pending | the Trade page needs a signed-in trading context |
| An ended or resolved Polymarket market loads its last candles with `Market ended` / `Market resolved` notes instead of a blank pane (`6e0d73e78c`) | `src/components/chart/EndedMarketLegendNote.vue`, `src/components/chart/ChartEmptySeriesOverlay.vue` | unmapped | live verification pending | an ended market's id; the backend for prediction search |
| A wide cell's profile hover card opens beside the pointer, and a symbol switch shows no candle of the previous market (`b60f23d0a2`, `78d498507b`) | `src/utility/chart/profile-cell-hover-inspector.util.ts`, `src/utility/chart/data-fetching.util.ts` | unmapped | live verification pending | a profile indicator (walled add) and a frame-by-frame switch read |
| wrun round of the night: a lane row reads identical only on cloud evidence, a cloud answer's wire text reads as a sentence, a restored Indicator runs on the pane it mounted on, the docked strip keeps its dragged width per chart; kit `0.130.1` (`bbca84fadc`, `8bedb1db45`, `3a13b3a965`, `4c75d962dd`, `0b89482d07`) | `packages/wrun-chart-host/src/`, `package.json` | [indicators](./indicators.md) (wrun) | live verification pending | the cloud lane and a saved wrun row need a signed-in session |
| Engine and perf work of the night: the engine pins `1329.146`, `.148`, `.149`, `.150` (hover-only alert lines, footprint cell borders on the GPU drawer), fewer PostHog rows, a raised entry ceiling and two helpers moved out of the entry (`2cf43cda0a`, `18bb0a169e`, `166375cfd5`, `fcf610dc8e`, `7687e97c4e`, `619ef0aa95`, `70e666add2`, `9e053305a3`) | `package.json`, `src/composables/usePostHog.ts`, `src/utils/analyticsBundle.ts` | unmapped | no user surface beyond the canvas | perf-sentinel or a hardware-GPU lane |
| The What's new window: a list of the release's changes beside the selected change with its clip, Try it, Read more and Play again, a More pane, and Share on X to `x.com/intent/tweet` with `openmarket.xyz/new/<slug>`; opened by `?whatsnew=<slug\|latest>` for any visitor (`eeb8dd81d9`) | `src/components/dialogs/ReleaseNotesDialog.vue`, `src/utility/dialogs/whats-new-link.util.ts`, `src/utility/dialogs/whats-new-share.util.ts` | [Super Search](./super-search-and-settings.md) `set-whats-new` | live verification pending; 2026-12-07 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | a release whose changes carry clips as the latest one: on `27d9246f9e` `?whatsnew=latest` opens the weekly roundup instead (source, 2026-12-25); Settings > Release notes is not this window |
| A ticker-shaped word is never a bare alias of a settings or axis row: `eth` leads with Ethereum, and the aliases read `eth session`, `rth session`, `mnq limit`, `mes limit` (`8f0f28b377`) | `src/composables/superSearch/providers/axis.ts`, `src/composables/superSearch/providers/settings.ts` | [Super Search](./super-search-and-settings.md) `ss-settings` | live verification pending; 2026-12-07 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | the shading row shows only on an intraday chart with session shading; the `mes` row needs a futures account |
| A search whose kinds are not all in holds a row-tall slot under the kind rows; a late kind takes it in place and files after the painted kinds; an idle slot stays empty until the next key (`e4f9f31fe7`) | `src/components/symbolSelection/component/AssetList.vue` (`asset-list-kind-rows-pending`), `src/components/symbolSelection/SymbolSelectionDialog.vue` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-kind-rows` | live verification pending; 2026-12-07 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | none for a guest; the v2 gateway answers the kinds |
| The list's shape: a cleared box paints the landing at once on the legacy picker, price columns size from one figure track, and a typed list on the phone and comparison pickers keeps one flat shape with auto expand closed on a query change (`4a0c90493f`, `7acea6beb0`, `6aaa69f60e`) | `src/components/symbolSelection/component/AssetRow.vue`, `src/components/symbolSelection/component/VenueRow.vue`, `src/styles/symbol-selection.scss` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-list-shape` | live verification pending; 2026-12-07 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | the legacy picker needs a phone viewport or a comparison chart |
| An availability probe from a closed palette open never re-runs the palette, so reopening never storms from indicators (`abccc8cc77`) | `src/composables/superSearch/useSuperSearch.ts` | unmapped | no user surface unless the probe hangs; pinned by a spec | a hanging availability probe; no exposed counter |
| Ask round: answers from the Help Center's live index behind `ask-live-index`, how-to questions get their guide and a lit control scrolls whole, Show me walks reach their last step (`a0c65903b7`, `b59da1857c`, `690e798db0`) | `src/ask/kb/source.ts`, `src/ask/kb/hidden-guides.ts`, `src/ask/show/siblings.ts`, `src/components/ask/show/ShowMeLayer.vue` | unmapped | live verification pending | a signed-in Ask lane with `ask-live-index` and `ask-show-me` on; a local build serves no `/learn` |
| The five Elliott waves carry a `Line` switch: off hides the lines and keeps the labels, Reset turns them on (`d4fa6c4716`) | `src/components/objects/tool-prop-sections.ts`, `packages/wrun-chart-host/src/settings-templates/tool-rules.ts` | [drawing](./drawing-tools.md) `dt-elliott-line` | live verification pending; 2026-12-07 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | none for a guest; an Impulse takes six clicks from a toolbar submenu |
| The drawing settings window sits under its own Templates menu, its tooltips and the quick bar's menus (`--z-settings-window`, 980; `1e9eed53bf`) | `src/components/toolsSidebar/toolsWidget/ToolSettingsWindowFrame.vue`, `src/styles/base.scss` | [drawing](./drawing-tools.md) `dt-settings` | live verification pending; 2026-12-07 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | none for a guest |
| A Long or Short Position's `Price labels` switch keeps its tags on the price axis while deselected (`6cc5affe6c`) | `src/components/objects/ToolPositionStatsSection.vue` (`tool-position-price-labels-toggle`) | [drawing](./drawing-tools.md) `dt-position-bar` | live verification pending; 2026-12-07 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | none for a guest |
| A deleted Journal note stays deleted after a reload, and drawings save from memory when browser storage is broken (`5561d3ee67`) | `src/components/journal/JournalLayout.vue`, `src/services/tools-outbox.service.ts`, `src/store/chart.tools-delta-flush.ts` | [panels](./right-side-panels.md) `rp-journal` | live verification pending | a saved workspace: a guest's Journal never fills |
| The Board and om rows are gone from the drawing and chart right-click menus, the legend menu, the watchlist menus, the Layout picker (`tb-layout-board-tile`), the script editor and My layouts (`38a9636766`) | `src/components/chart/ChartContextMenu.vue`, `src/components/chart/IndicatorMenu.vue`, `src/components/TickerBar/TBLayoutPicker.vue` | unmapped (the rows were never mapped) | live verification pending; 2026-12-07 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | a negative check needs the `om-social-network` override to mean anything |
| Accounts on the new charting engine get an early access toast, `New charting engine` with `Report an issue`, once its words are loaded (`4a34fba9e7`, `c74c142674`; kill switch `gpu-shapes-notice`) | `src/utility/chart/new-engine-notice.util.ts`, `src/components/notification/ToastBanner.vue` | unmapped | live verification pending | a signed-in account with `gpu-shapes` on, a hardware-GPU Chrome or Mac Safari page, not a phone |
| A formula chart adds to a watchlist as one row (`FORMULA\|<formula>`) with price and 24h change (`eb104af059`) | `src/composables/watchlist/useWatchlist.ts`, `src/utility/watchlist/market-key.util.ts` | [watchlist](./watchlist.md) `wl-formula-row` | live verification pending | every add door is behind the Watchlist wall for a guest |
| Social round: an om's picture opens whole in a viewer, four pictures and a words-only count, a picture-only om, a cashtag shown as its ticker, two markets of one venue told apart in the `$` list, Copy link always the public address (`public-om-pages` deleted), and articles written on a full page (`/home/write/<draftId>`) or beside the chart with Range figures and a With chart view (`7fa7578f6b`, `ec392ce77f`, `c9ec0e31e3`, `f0d5874f9e`, `e7c24cb1d5`, `841ba4b35a`, `69ad0343d3`, `4bd10ffafd`) | `src/components/academy/social/kit/SocialPictureViewer.vue`, `src/pages/academy/social/BoardArticleWritePage.vue`, `src/router/routes.ts` | [om page](./om-guest-page.md) (the flag note); otherwise unmapped | live verification pending | a signed-in session with `om-social-network` on; a guest on the write route goes to Home |
| Broker and account round: paper trades kept when another device saves first, a quiet Polymarket book kept live and the builder fee in every order figure, the Fusion Markets icon on its CFD venue marks, the registry session dropped on an account rename (`dd2e52ea01`, `a9e024b20f`, `838a218c0d`, `70805292a0`, `f1abb2f1fe`) | `src/utility/cex/paper/paper-book-conflict.util.ts`, `src/components/polymarket/trade/PredictionTicketPanel.vue`, `src/constants/cfd-otc-mark.constants.ts`, `src/services/registry-session.service.ts` | unmapped | live verification pending | a signed-in session; a Polymarket account; the dark `cfd-otc` and `cfd-fusion` flags |
| The footprint bid and ask labels name the selling and buying side right in zh, ko and tr (`1504ac4820`) | `src/locales/cn.json`, `src/locales/ko.json`, `src/locales/tr.json` | [indicators](./indicators.md) (footprint) | live verification pending | a footprint add is walled for a guest; pinned by `tests/locales/footprint-trade-side-words.spec.ts` |
| Engine and perf work of the night: the engine pins `1329.151` to `.155` (no backwards range, a drawing's text and more plot types on the GPU drawer, a switched plot type drops its old shapes), candles an anchor's history demand bought kept from the trims on every market, the request gate's hold times in the dump, a shown tab holding the plan's whole request allowance, the rollup's gate wait and drawer fallback (`660bfb48d8`, `4732e7b24a`, `7ac44dee3e`, `b07b378c9c`, `b11a796cf8`, `e9719454dc`, `6bb943f0a1`, `9f0dc6c941`) | `package.json`, `src/composables/chart/useDataRetention.ts`, `src/utility/chart/anchor-history-demand.util.ts` | unmapped | no user surface beyond the canvas and the dump | perf-sentinel or a hardware-GPU lane; the dump's `worker.gates[<wsType>].heldMsBy`, `longestWait`, `slowWaits` and `latencyByScope[<scope>].maxGateMs` are readable on a guest lane |
| The clan guest page: a signed-out visitor at `/clan/<slug>` sees the clan from outside with Sign in, Create account and the clan's About block; an invitation's `?via=&i=` opens the invitation page instead (`social-clan-invitation`: the kick line, `How you get in`, one seat button `social-clan-invitation-go` and `Not now`, then an account step); a failed read shows the state page `The clan did not load` with `Try again`; an old `?drop=` is removed from the address, and `/clan/<slug>/settings` lands on `/clan/<slug>` (`db95a641a1`, `8db1e6c56e`, `291ca4544d`, `aaadba5fda`, `f50530df4d`, `f4bb7f889b`) | `src/router/clan-guest-routes.ts`, `src/pages/ClanGuestPage.vue`, `src/services/clan-guest.service.ts`, `src/components/academy/social/clans/invite/SocialClanInvitationCard.vue` | [om page](./om-guest-page.md) `omg-clan` | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): the failed state only: `/clan/nope` read `The clan did not load` with `Try again`. | none for the failed state, the dropped `?drop=` and the settings redirect (a bogus slug on a lane with no backend); a real clan needs the API's public clan read; the drop code field (`clan-guest-code-field`) is removed (source, 2026-12-09); the pass handles `clan-guest-take-seat-btn` and `clan-guest-not-now-btn` are removed (source, 2026-12-10); a bogus slug with `?via=@x&i=abc` should show `social-clan-invitation-retry` |
| Clans and Board round: one Clans place for everyone with Today's three and a Lobby window, a clan dock beside the list, several clans a person with tags after names, invitations, drops, a waitlist and the Look panel; on the Board a person's calls and watchlists, what they made beside their posts (`social-made-widget`), the call player and the Explore place with its Super Search row `Explore the Board` (`dafe9923e2`, `9446bcdd65`, `db95a641a1`, `c2e9d838ae`, `9da27b8478`, `2ff56b8b35`); since `3f3ed5918c` the Explore place and its Super Search row are removed (`/home/explore` opens Home) and the Board's left menu lists the viewer's clans (source, 2026-12-10) | `src/pages/academy/social/SocialClansPage.vue`, `src/components/academy/social/clans/`, `src/composables/superSearch/providers/social.ts`, `src/router/routes.ts` | [Super Search](./super-search-and-settings.md) `ss-social` (the Explore row); otherwise unmapped | live verification pending | a signed-in session with `om-social-network` on; a no-session lane under the override never clears the skeletons; since `8db1e6c56e` drops are gone and only a full Open clan has a waitlist (source, 2026-12-09) |
| Hiding the favourite tools bar raises `Favorite tools bar hidden` with `Undo` for 8 s, and a new star brings the bar back (`eac33352c0`) | `src/store/user.ts`, `src/store/common.ts`, `src/components/toolsSidebar/toolsWidget/ToolsItemWidget.vue` | [drawing](./drawing-tools.md) `dt-favorites-hide` | live verification pending; 2026-12-08 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | the star may wall a guest (`FAVORITES`); `Alt+Shift+F` hides the bar |
| A paste, Duplicate and Reverse select their copies, even while the selection helper loads (`16ca46cf4a`, `a6cdae553a`); dragging in a drawing's text editor selects text (engine `1329.159`, `82c2cbf0bd`) | `src/composables/chart/useChartClipboard.ts`, `package.json` | [drawing](./drawing-tools.md) `dt-paste-select` | live verification pending; 2026-12-08 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | none for a guest |
| Every unsent drawing change is kept on disk in order and sent again after a reload; a change that can never land is set aside with a toast (`fe4421c75d`, kill flag `tools-durable-chain`, on for guests) | `src/services/tools-outbox.service.ts`, `src/store/chart.tools-delta-flush.ts` | [drawing](./drawing-tools.md) `dt-save-chain` | live verification pending | a guest reload keeps a line; the set-aside toasts need an oversized or refused save |
| Space plays and pauses a replay, the Keyboard shortcuts page no longer marks the Space pair as a clash, and the watchlist step keys rest while a replay session is on the chart (`d605846eee`, `7e0e1cb83b`) | `src/constants/keymap.constants.ts`, `src/utility/keyboard/keybindingContext.ts`, `src/pages/settings/KeyboardShortcuts.vue` | [settings](./super-search-and-settings.md) `set-shortcuts` | live verification pending | Bar Replay walls a guest (`chart-actions`); the clash mark is a guest check on the shortcuts page |
| A layout tab's hover card: name and number key (`workspace-tab-tooltip-key`), market and interval, `N charts`, `Edited <when>` (`dd353bf81c`) | `src/components/GlobalNav/workspace-tabs/WorkspaceTab.vue`, `src/utility/workspace/tabs/tab-number-key.util.ts` | [settings](./super-search-and-settings.md) `set-layout-tab-keys` | live verification pending; 2026-12-08 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | none for a guest's single tab |
| The search box takes letters of any script typed key by key (`6238c0b110`); the chart's market chip hides in the watchlist and Scanner pickers (`7e11d59cd3`); the favourites list prints real prices (`0c457ea5a8`) | `src/utility/symbol-search/search-keypress-allow.util.ts`, `src/components/symbolSelection/SymbolSelectionDialog.vue`, `src/utility/symbol-selection/symbol-row-numbers.util.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-script-keys`, `sym-picker-chip`, `sym-favourites-prices` | live verification pending; 2026-12-08 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | none for typed keys (press them, never `fill`); the pickers and favourites wall a guest |
| Watchlist figures never cut to an ellipsis (a floor at the widest figure, following late decimals, broker quotes and second lines), and a down live socket lets the poll write prices (`f297654831`, `2712945150`, `f98cf39773`) | `src/utility/watchlist/figure-floor.util.ts`, `src/components/watchlist/WatchlistTable.vue`, `src/store/marketTable.ts` | [watchlist](./watchlist.md) `wl-figure-floor`, `wl-socket-down-poll` | live verification pending | the Watchlist walls a guest |
| A crypto market's change from 24h ago or from 00:00 UTC: `Crypto change window` in Table settings and the chart Display page, a Super Search row, and the ticker pill's hover (`61e5181b22`); the step keys follow the shown order with the panel closed (`e9e99d1e1e`) | `src/components/watchlist/TableSettingsDialog.vue`, `src/components/TickerBar/TBMarketStats.vue` | [watchlist](./watchlist.md) `wl-crypto-change` | live verification pending; 2026-12-11 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | the watchlist rows need a signed-in session; the ticker pill and the `Crypto change from 00:00 UTC` Super Search row are the guest-side checks |
| A formula row from the Add symbol search or the empty list's `Add BTC/ETH`, with a pair mark, Rename, a venue line, a Trend line and the legs in the symbol panel (`c410d7656c`, `8dbc0d92e7`) | `src/components/watchlist/Watchlist.vue`, `src/utility/watchlist/watchlist-formula-key.util.ts`, `src/components/common/PairMark.vue` | [watchlist](./watchlist.md) `wl-formula-row` | live verification pending | the Watchlist walls a guest |
| CFD charts take price alerts, and since `3cb7a82fa0` registry Indicator alerts (`CFD charts take price and Indicator alerts only.`; source, 2026-12-09), behind `cfd-alerts`; the US stock ETH alert hint names the overnight session; a rules write built on an older copy keeps the other device's edit (`5affe8a380`, `c655d2b89c`, `4123e08cf9`, `e908906adc`) | `src/utility/alert/venue-alerts.util.ts`, `src/components/alert/AlertCreateForm.vue` | [panels](./right-side-panels.md) `rp-alerts` | live verification pending | a signed-in session; CFDs need an internal role and the dark `cfd-otc` and `cfd-alerts` flags; the conflict needs two devices |
| A stored layout edit the server cannot take shows the conflict bar; a settings save on a 5xx or no network is kept and resent (`Your change is not saved yet. We keep trying.`); my-theme saves survive another device's write (`6a3d5d5fa1`, `1534db6583`, `7f618e53f6`, `149374b07b`, `decb249960`, `a74f390e3c`) | `src/store/workspace-unacked-replay.lazy.ts`, `src/store/user.ts`, `src/store/my-themes.ts` | [boot](./chart-boot-and-data-plane.md) `boot-stored-edit-conflict` | live verification pending | a signed-in session with a server layout and a blocked save |
| CVD, Funding Rate, Skew and Margin Rates hovers name a venue once (`Bybit` for a spot leg) (`2aec28dc23`) | `src/indicators/` legend icons | [indicators](./indicators.md) `ind-venue-hover` | live verification pending | an add of those indicators; the Indicators dialog's Add may wall a guest |
| The Plus card's backtest line reads `50,000 candles per strategy backtest` (`09696bf8e3`) | `src/locales/en.json` (`plans.*.backtest`) | [settings](./super-search-and-settings.md) `plans-page` | live verification pending; 2026-12-08 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | none for a guest at `/chart/plans` |
| Candles and drawings hold through a background history page and a timeframe round trip on a session market (`58b65e37a4`, `b88ed5cd45`) | `src/utility/chart/data-fetching.util.ts`, `src/utility/chart/cached-paint-mount.util.ts` | [boot](./chart-boot-and-data-plane.md) `boot-history-window` | live verification pending | a frame-by-frame read or perf-sentinel; the ring's `leftPrependFill` is readable on a guest lane |
| A Rithmic exit refused because its order ended is no longer a failure warning (`2f4dfbed33`); the phone stats hide market cap where it does not apply (`e08a6d9ba4`) | `src/futures/exit-guard-host.ts`, `src/components/mobile/MobileChartBelowFold.vue` | unmapped | live verification pending | a Rithmic account; a phone viewport on a stock |
| The night's `/v3` reads (Variational spans and funding, option trade bars and print card, CFD candles, crypto index pages, the dominance stats bar, a Hyperliquid slash pair's catalog row, the stock tape heatmap) meant to change nothing a user sees (`082c2a73ce`, `b6239ca7c5`, `d71daa662a`, `5009e45a53`, `192e9e9c6a`, `c502041264`, `0361e1e1b0`, `9e5c5079e8`, `27d6385e4c`, `dd3dc96e3e`, `25606b63a5`, `32f9e31fdd`, `2b0fc201a2`, `4d71c6fd62`, `f6391decf9`, `c85a350ef3`) | `src/workers/`, `src/utility/tokens/fetchAndProcessTokens.util.ts` | [boot](./chart-boot-and-data-plane.md) | live verification pending | a guest can load BTC.D (stats bar), a Variational perp, a Hyperliquid slash pair and a US stock's tape heatmap as no-regression reads |
| Engine and perf work of the night: pins `1329.157` to `.160` (thin stacked bar parts and candle overlays on the GPU, row-local built-in readers, the main window re-derived, script marks sized), guests and Firefox on the GPU shapes drawer (`194d6231c7`, `83c4f55cfb`, `82c2cbf0bd`, `2c4578af22`, `c69cba1720`, `d0a07a57b3`) | `package.json`, `src/utility/chart/shape-drawer-arm.util.ts`, `src/utility/chart/engine-policy/engine-arms.registry.ts` | [indicators](./indicators.md) `ind-gpu-shapes` | no user surface beyond the canvas and the dump | perf-sentinel or a hardware-GPU lane; a guest's dump `shapeDrawer.source` is readable |
| The Alerts panel tells a signed-out viewer `Sign in to see your alerts` with a `Sign in` button on both tabs; signed in, a failed read shows `Couldn't load your alerts` or `Couldn't load alert history` with `Retry` (`a6271752c0`) | `src/components/alert/AlertListView.vue`, `src/store/kscriptAlerts.docs.ts` | [panels](./right-side-panels.md) `rp-alerts` | live verification pending; 2026-12-09 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | none for the signed-out state (`alert-list-signed-out`, `alert-list-sign-in-btn`); the failed states need a signed-in session whose read fails |
| A fired alert shows its toast in every visible tab and rings once; with every tab hidden one tab presents it, and a fire read elsewhere stops a waiting tab (`085405b9f6`, `4abf8d8003`) | `src/utility/kscript-alert-event-ledger.util.ts`, `src/services/kscript-alert-streaming.service.ts` | [panels](./right-side-panels.md) `rp-alerts` | live verification pending | a signed-in session, a live alert fire and two tabs |
| The Board's call tools `Target`, `Range` and `Path`: Super Search rows beside the drawing tools while the Board is open; a press on the price pane draws the claim and opens its card, and the post box's call maker (`2afd8b6cc6`, `d47501a4a0`: the Call form is gone, a Path holds up to six points, call words in the post box offer a call, `893d9ed5d3`) | `src/composables/superSearch/providers/tools.ts`, `src/constants/tools.constants.ts`, `src/components/academy/social/cards/make/SocialCallCard.vue`, `src/components/academy/social/cards/make/maker/SocialCallMaker.vue` | [Super Search](./super-search-and-settings.md) `ss-social` | live verification pending; 2026-12-11 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | a no-session lane under the `om-social-network` override can only check that `call target` lists no such row (the door reads `guest`); the rows, the card (`social-call-card`) and the maker (`social-call-maker`, `social-composer-call`) need a signed-in session and the backend |
| A member's clan page as a board (the wall, the room, what the clan made; since `b3419a5439` a set of rooms that opens in the Lobby: the clan's card `social-clans-head` and the places `clan-nav-<id>` on the left, the open place in the centre, search on the right, source 2026-12-24), a new clan's Start card (`n of 3`), `You: <role>` on the band (on the clan's card since `97acaaaa8a`), a clan settings page at `/clan/<slug>/settings`, the clan's own picture, an invite link that asks to join, Chat always offered in the docked clan, and the Lobby fixes (`560245c07b`, `291ca4544d`, `8db1e6c56e`, `ea8c297d84`, `2fcaba0c22`, `79f203492d`) | `src/components/academy/social/clans/board/SocialClanBoard.vue`, `src/pages/academy/BoardClanSettingsRoute.vue`, `src/components/academy/social/clans/settings/SocialClanSetNav.vue`, `src/components/academy/social/clans/start/SocialClanInviteSheet.vue`, `src/store/social/clan-lobby.ts` | unmapped (the visitor's settings redirect is in the [om page](./om-guest-page.md) `omg-clan`) | live verification pending | a signed-in clan member with `om-social-network` on and the backend; the board needs a window 1,100 px wide or wider; handles `social-clans-board`, `social-clan-start`, `social-clans-set-nav` |
| A clan's shared things: Add (`social-clan-add-menu`: indicators, layouts, watchlists and, since `b54ff468d4`, a published article), Manage with sections (`social-clan-manage-page`, `New section`), the share card (`social-clan-share-card`, `What is it for?`) and a thing's menu (`Write a guide`); the `Start a clan` tile for a member who owns no clan (`social-clans-place-start-tile`); the typing row, the redrawn join request card; the `$` picker answering what Search answers (`508e85e9bc`, `8887e19dca`, `6423f5a87a`, `ebc911ec91`, `56612b0e6d`, `f3a3c3ae8a`) | `src/components/academy/social/clans/board/add/SocialClanAddMenu.vue`, `src/components/academy/social/clans/board/manage/SocialClanManagePage.vue`, `src/components/academy/social/clans/board/card/SocialClanShareCard.vue`, `src/components/academy/social/clans/place/SocialClansYours.vue` | unmapped | live verification pending; 2026-12-11 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | a signed-in clan member with `om-social-network` on and the backend; Manage needs the Edit the clan right |
| The GEX Profile: Abs GEX lines numbered `G1` down past the drawn walls, a count of own lines only, `Expected move` and `1σ range` lines around the prior close, a `Label background` switch for the Words look, and the newest answer kept and priced again when the candles land (`e86b5bebe9`, `4ce0cca51c`, `e52641f1f7`, `e60682ff3c`, `61aad924c4`) | `src/indicators/controls/options-gex/OptionsGexSettings.vue`, `src/utility/indicators/options-gex.util.ts`, `src/utility/options/options-snapshot-row.util.ts` | [indicators](./indicators.md) `ind-gex-lines` | live verification pending | a signed-in session with options data; no lines on forex, CFD, indices or a back-adjusted continuous contract |
| `Reset to original settings` on a built-in script writes the colours a new one gets (`cf4c8d7c2c`) | `src/utility/chart/indicator-factory-settings.util.ts`, `src/utility/chart/builtin-script-theme-palette.util.ts` | [indicators](./indicators.md) `ind-reset-colours` | live verification pending; 2026-12-09 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | a lane whose official catalog serves, so Parabolic SAR can be added (the nightly lane's `/scripts/query` answers `502`) |
| Ticking `Always draw everything` resumes a script the chart paused for being slow; an indicator pane zoomed by hand keeps its picture when its values re-base (`0b27f01bd9`, `cf0d2b10bd`, engine `1329.165`) | `src/utility/chart/kscript-perf-shed.util.ts`, `src/components/chart/LegendDiagnosticCard.vue` | [indicators](./indicators.md) `ind-slow-pause-draw-all` | live verification pending | a script slow enough for the chart to pause, or a running-total Indicator in a hand-zoomed pane; no simple guest recipe |
| A drawing older than the loaded candles on a market that closes sits at its real candle time and stays as history loads; a Cypher pattern prints its own ratios (`75224eea19`, `09d2b113b3`, `a8c1cfaabb`, `5d96d77b94`; kill flag `drawings-known-bars`) | `src/utility/chart/known-bar-times.util.ts`, `packages/wrun-chart-host/src/constants/feature-flags.constants.ts` | [drawing](./drawing-tools.md) `dt-known-bars`, `dt-cypher-ratios` | live verification pending; 2026-12-09 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | none for a guest on a US stock chart; the far-back case needs a market with long closed history (gold 5m, 56 days back) |
| A chart keeps its rows and its window when a broker's live candles join, change or hand back (`e9ebff8bf3`) | `src/utility/chart/main-flip-hold.util.ts` | unmapped | live verification pending | a connected NinjaTrader or Rithmic session |
| A reload with an indicator pane expanded no longer draws the market name row over it, and an expanded pane draws under the GPU drawer (`13e8b82c89`, engine `1329.163`) | `src/utility/chart/pane-maximize.util.ts`, `src/instances/titan-charts.ts` | [boot](./chart-boot-and-data-plane.md) `boot-pane-expanded` | live verification pending; 2026-12-09 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | none for a guest with one indicator pane (Volume), double-clicked, then a reload |
| The CME `Real-time access is activating` card's `Check again` asks the gateway again, reads `Checking…` while it runs and then `Checked just now: access is still activating. If prices stay delayed, contact support.` (`0b0aa4c5d6`) | `src/components/dialogs/cme/CmeDelayInfo.vue`, `src/utility/market-data/realtime-access-check.util.ts` | unmapped | live verification pending | a signed-in account whose CME plan is bought but still served delayed (`cme-intro-check-again-btn`, `cme-intro-check-result`) |
| A Variational swap chart whose feed is quiet for 10 minutes while BTC-PERP still prints reads a bare `Closed` (`8e93502f54`) | `src/utility/chart/market-status.util.ts`, `src/services/quote-swap-canary.service.ts` | unmapped | live verification pending | a signed-in session with the Variational venue and a swap that is quiet; a guest's Super Search lists no Variational row |
| A US stock's `Pre` or `After` price line shows the watchlist row's price (the market table's row figure) in the pre and after phases, clears in the regular session and holds its last value at night; the tape seed is deleted; the `Pre/post market price label` row is enabled only on NYSE, NASDAQ and CBOE venues (`6b1fd0c349`, `059d755b43`, `0d95ccc187`) | `src/services/extended-hours-tag.service.ts`, `src/utility/watchlist/stock-row-view.util.ts`, `src/composables/chart/usePriceAxisSettings.ts` | [boot](./chart-boot-and-data-plane.md) `boot-extended-label-seed` | live verification pending; 2026-12-10 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | New York pre-market or after hours, a regular-session US stock chart, and the stocks gate routed on the lane |
| A pop-up that opens by itself (the guest signup prompt, the weekly question banner, the release announcement) waits while a menu is open (`05378fba32`) | `src/store/dialog.ts` (`autoOpenHeldBy`), `src/composables/useOneOpenMenu.ts`, `src/composables/dialogs/useGuestSignupPrompt.ts` | [boot](./chart-boot-and-data-plane.md) `boot-popups-wait-menu` | live verification pending; 2026-12-09 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | none for a guest's signup prompt: hold the interval menu open past its moment |
| Settings and dialog polish: a number field's box fills its row, every titled dialog body stands on the 24 px inset, and the chart and scale menus close one another with a `More settings…` row on the two scale menus (`14456d4217`, `41502c8857`, `97e3ce8dd8`) | `src/components/common/ScrubNumber.vue`, `src/components/chart/ChartContextMenus.vue` | [boot](./chart-boot-and-data-plane.md) `boot-axis-ratio-zoom` (the menus); otherwise unmapped | live verification pending; 2026-12-09 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | none for a guest (Chart settings' number rows, the price scale menu); the measurements are visual |
| Show me walks follow the person's own presses: a lit control that leaves sends the walk back a step, and a press elsewhere ends it (`97e3ce8dd8`) | `src/components/ask/show/ShowMeLayer.vue` | unmapped | live verification pending | flag `ask-show-me`, off unless minted, and an Ask answer with a `Show me` button |
| The accounts menu lists every account of a futures broker login, and a press trades as that account; the trading hub's broker page lists them too (`08e7a85203`) | `src/utility/trading/broker-login-accounts.util.ts`, `src/components/hyperliquid/account-panel/parts/HLAccountPanelHeader.vue`, `src/components/trading-hub/AccountPage.vue` | unmapped | live verification pending | a NinjaTrader or Rithmic login with two or more accounts (`hl-account-scope-held`, `trading-hub-login-accounts`) |
| Lighter round: the close sheet's `Est. P&L at close` and its consequence line, a close of any size, agent trading with a Lighter API key and its late-loss note, `Use a wallet on your phone` (`22b11ec723`, trading-core `0.16.0`) | `src/components/dialogs/HLCloseSheet.vue`, `src/components/hyperliquid/agent/HLAgentArmCard.vue` | unmapped | live verification pending | a linked Lighter account with a position or an API key (`hl-close-consequence`, `hl-agent-arm-max-loss-late`) |
| A refused watchlist key leaves no key text in the error ring; a newer pane setting survives an older save's late answer; the `Density` and `Coin logos` pills sit on their labels (`7fb9c79473`, `935692eb18`, `0a2eee3c86`, `a5a3658e7b`) | `src/store/watchlist-meta.ts`, `src/store/watchlist-pane.ts`, `src/components/watchlist/TableSettingsDialog.vue` | [watchlist](./watchlist.md) `wl-settings-order` | live verification pending | a signed-in session (the wall) |
| The server's venue list: a known broker's new CFD market lists with no release, and a new broker venue shows with the server's label and a letters disc (`9e8de286e9`, `6cdc49fe96`, `63ce2f53cd`) | `src/services/venue-catalog.service.ts`, `src/utility/venue-catalog/venue-catalog-store.util.ts`, `docs/features/data/cfd-otc.md` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-cfd` | live verification pending | a signed-in session with `cfd-otc` (a guest never asks for the list); the stored record is `localStorage['kiyo:venue-catalog:v1']`; a new venue needs a server entry |
| A live feed lane whose server goes silent dials the region's other host, and a dial still connecting at 20 s is dropped (`dfefe8bc6d`) | `src/services/live-feed.service.ts`, `src/services/live-feed-servers.service.ts` | [boot](./chart-boot-and-data-plane.md) `boot-live-redial` | live verification pending | the `qa/socket-kill` rig and a region with two hosts; ring rows `socket:silence-kill`, `livefeed-socket-redial`, `livefeed-slow-recovery` |
| The night's `/v3` reads (Deribit daily strike rows, Bundesbank daily bars and FRED history before 1970, a NASDAQ dollar profile's forming window and a stock tape's dollar profile, crypto and OPRA option flow at 1m and 5m with low-floor prints, CME and OPRA contract open interest, Cboe prints, Variational open interest at 15m, the second broker venue's candles and newest-bars count) meant to change nothing a user sees (`51b2f87696`, `09489977d6`, `088d714249`, `6682d16053`, `b800eb06a6`, `1df1382a60`, `f4b74de3bd`, `48d60eb348`, `7de6b4abaa`, `449ce017df`, `929bd87a89`, `6d7ef335fe`, `0a893f8d04`, `c510936471`, `5f11c93ab8`, `b7eb917412`, `86328e372c`, `1654d4b388`) | `src/workers/series/v3-series-adapter.ts`, `docs/features/data/gateway-v3.md` | [boot](./chart-boot-and-data-plane.md) | live verification pending | a guest has `gateway-v3` on and can load a US stock's volume profile with Unit USD, Options Flow on AAPL and an economic chart (FRED, Bundesbank) as no-regression reads; the second broker venue needs `cfd-fusion` |
| Engine and perf work of the night: pins `1329.161` to `.167` (known candle times, ratio zoom on a scale drag, one number locale, an expanded pane under the GPU drawer, a hand-zoomed pane's range follow, the profile live cadence, a level name with no box); a volume profile takes live trades at most four times a second (arm `profile-live-cadence`); the agent bridge passes OpenMarket anchor shapes through (`75224eea19`, `5d96d77b94`, `c29931b17b`, `a8c1cfaabb`, `cf0d2b10bd`, `df0946beb7`, `e60682ff3c`, `3ed17c3fd4`, `890324f618`) | `package.json`, `src/utility/chart/profile-live-cadence.util.ts`, `src/utility/chart/engine-policy/engine-arms.registry.ts`, `src/agent-bridge/decomposer/drawing/tool-identity.ts` | [boot](./chart-boot-and-data-plane.md) `boot-axis-ratio-zoom` (the scale drag); otherwise unmapped | no user surface beyond the canvas; the scale drag is live verification pending | perf-sentinel or a hardware-GPU lane for the cadence; a real pointer drag for the scale zoom; the agent bridge has no browser surface |
| Alerts from typed words: the Alerts panel's `Alert me when...` box, the quick alert window's box and the `Type an alert in your own words` Super Search row read a sentence into a card with a `Preview` line, a refusal or `Could not read that just now`; `Suggested for this chart` on an empty list; the already-met hint; a fired alert names what it measured, its note on its own line, a coin amount in the market's coin, the fired value kept in view on a History row, a named indicator with several lines read (`90d42f7944`, `ce5bbfce69`, `40e6117d25`, `a6f655b023`, `8a945fbd3f`, `77a6c21179`, `46f0281b53`, `c7b66619e6`) | `src/components/alert/sentence/AlertSentenceBox.vue`, `src/components/alert/AlertListView.vue`, `src/composables/superSearch/providers/panels.ts` | [panels](./right-side-panels.md) `rp-alert-sentence` | live verification pending | a signed-in session with Ask's `pick` lane open and a live `/ask/judge`; fired-alert text needs a fired alert; the guest half (no `Type an alert` row, no `alert-sentence-box` beside `alert-list-signed-out`) is reachable on a guest lane |
| Chart settings parity: one-line rows on every group, rows per chart type on Appearance (`Color by`, `HLC bars`, `Price source`, `Base level` and the rest), `Grid style`, `Axis text size`, `Axis lines`, the price axis extras and their colour dots, `Date format`, `Day of week`, held rows with `chart-settings-held-tip`, the legend and scale button rows, a Super Search row per new row, and Reset that resets every row of the page on four pages; engine `1329.170` names the rows it can draw (`3f6a42a157`, `c1a5606ddd`) | `src/components/dialogs/ChartSettingsPages.vue`, `src/composables/superSearch/providers/chartStyleKeys.ts`, `src/utility/titan-charts/titan-capabilities.util.ts` | [settings](./super-search-and-settings.md) `set-parity-rows`, `set-pages` | live verification pending; 2026-12-10 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | none for a guest: open Chart settings, switch the chart type, search `grid style` or `bid color`, change an Advanced row and press `overlay-settings-reset-defaults-btn`; the Trading page's `P&L in` and `Reverse button` rows need a signed-in session |
| A missing, failed or empty page is one state page: an unknown address shows `This page is not here` with `Open the chart` (`error-404`), and the post, clip and clan guest pages share it (`f4bb7f889b`) | `src/components/common/StatePage.vue`, `src/pages/Error404.vue` | [settings](./super-search-and-settings.md) `set-state-pages` | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): the post, clip and clan failure pages; `/chart/zzz-nope` not driven. | none for a guest at `/chart/zzz-nope` |
| Sign-in: the retired password fallback is dropped (an old password-only account reads `This account signs in with a code, a passkey, or a linked provider.`), `/auth` on a lapsed account session waits behind the start screen, and pages that will leave (registry sign-in, authorize, the desktop sign-in, handoff, Board and Console routes) hold the start screen instead of painting first (`92ca064cb7`, `f07dc9b132`, `b81c907799`) | `src/components/dialogs/login-signup-dialog/AuthFormView.vue`, `src/router/routes.ts` (`holdBootLoader`) | [settings](./super-search-and-settings.md) `auth-password-fallback` | live verification pending | an old password-only account; a signed-in browser whose token has lapsed; the password pane itself is reachable for a guest |
| Deriv broker venues behind `cfd-deriv`: `Deriv` (`CFD_OTC_3`, 46 forex, metal and index markets) and `Deriv Synthetics` (`CFD_OTC_4`, 47 synthetic indices on every day), the `DERIV` and `SYNTHETICS` scopes, a third broker line on the benchmark index rows, the `DE` and `DS` discs, each market's own decimals; the CFD quote channel classed (`1046bfab78`, `5f553d3209`) | `packages/wrun-chart-host/src/utility/chart/cfd-otc.leaf.ts`, `docs/features/data/cfd-otc.md` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-cfd` | live verification pending | a signed-in tester session with `cfd-deriv` on (the gateway hides both venues from everyone else until their release; a non-tester is refused with `venue is not released yet`); a guest reads the flag off |
| A late, out-of-order quote keeps the forming candle's close (`6879b49183`); a left pan that exposes several history buckets asks for them in one round, and a prefetch a pan joins is kept (`50a0de5e4c`, `b1eee3fc80`; experiment `user-pages`) | `src/utility/chart/live-tick-order.util.ts`, `src/utility/chart/data-fetching.util.ts` | [boot](./chart-boot-and-data-plane.md) `boot-late-tick-close`, `boot-history-buckets` | live verification pending | perf-sentinel through `verify-chart-fix` for the late tick; the lazy-load dump on a guest lane for the bucket round |
| A hidden indicator keeps its legend row and eye when a mode gate sets and lifts (`a0f6a6a5ff`) | `src/utility/chart/chart-mode.util.ts` | [indicators](./indicators.md) `ind-legend-row-mode-gate` | live verification pending; 2026-12-10 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | none for a guest: hide Volume, move to a seconds interval or a spot pair that gates it, move back |
| Copying one Image drawing writes the picture and one text drawing writes its words, for other apps to paste; a fixed-range profile's colours keep their theme owner in templates and saved defaults (`667dba7c55`, `2c61456cf8`) | `src/composables/chart/useChartClipboard.ts`, `src/utility/chart/image-src-png.util.ts`, `src/composables/settings/useFrvpProfileDoor.ts` | [drawing](./drawing-tools.md) `dt-copy-forms` | live verification pending; 2026-12-10 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | none for a guest with a Text drawing and a clipboard read; the Image case needs an uploaded Image drawing |
| A NinjaTrader or Rithmic order the broker took but has not placed yet names the broker for the wait (`NinjaTrader (Tradovate) accepted your order but has not placed it yet`) and a late-listed bracket keeps its line; forgetting a wallet Lighter connection revokes its key with one signature (`Your wallet asks for one signature to revoke the key on {venue}.`) (`11666aac67`, `6a89003b9f`, trading-core `0.17.0`) | `src/locales/en.json`, `src/components/settings/` (`connections-cex-forget-<venue>`) | unmapped | live verification pending | a NinjaTrader or Rithmic account; a wallet-made Lighter connection |
| The Board and clans round: an invited signed-in person's invitation (`Enter <name>`, `Request sent`), the left menu's clans (`social-page-clans`) with the Explore place removed, the member roster with who is here, one chat line with a clan role's colour and icon, a call drawn on the chart and confirmed on the drawing, Post as a centred dialog that asks before a written post is discarded, every market in the `$` list, a dropped picture anywhere on a post box, and about 90 Board read and hold fixes (`f50530df4d`, `3f3ed5918c`, `af7b028618`, `1acd0c5e3d`, `e28801193a`, `177d86f99a`, `79ab1e7b98`, `674d7a16a5`, `e8f6b1aaf8`, `d0df15c1ac`, `6c1dd92ebd`, `882eee70b5`, `aaadba5fda`, `f8f3de3712`, `9e84a32146`, `3b87a5653e`, `ad9a5410e7`, `4a908f0449`, `71075a057d`) | `src/components/academy/social/clans/invite/SocialClanInvitation.vue`, `src/components/academy/social/page/SocialPlaces.vue`, `src/components/academy/social/clans/manage/SocialClanMembers.vue`, `src/components/academy/social/cards/make/SocialCallCard.vue`, `src/components/academy/social/composer/SocialPostModal.vue` | unmapped (the Explore row's removal is in [Super Search](./super-search-and-settings.md) `ss-social`) | live verification pending | a signed-in session with `om-social-network` on; a no-session lane under the override never clears the skeletons |
| Home addresses: `/home/explore` opens Home; `/home/learn/<path>` leaves for the guide site unless signed in with Home and an importable guide; `/user/<name>` opens `/@<handle>` when signed in with Home; an old made-feed link on Home opens the feed's page; a narrow window's clan settings address opens the clan with its settings sheet; the clip wall opens Home with clips off (`3f3ed5918c`, `src/router/routes.ts` guards) | `src/router/routes.ts`, `src/router/clan-guest-routes.ts` | unmapped | live verification pending; 2026-12-10 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | a guest can check `/chart/home/explore` (lands on the chart home) and `/chart/home/learn/<path>` (leaves for the guide site when one is configured); the rest need a signed-in session with Home on |
| A file dropped by mistake on the page no longer navigates away from the app, and a popped-out draft leaves no empty dock (`6c9d78cc43`) | `src/utility/dom/stray-file-drop.util.ts`, `src/main.ts` | unmapped | live verification pending | a synthetic file drop on the page; a guest can do it, but a headless file drop needs a dispatched `DataTransfer` |
| The night's `/v3` reads (CME option USD open interest by settlement, the live tape profile sizes and size-bucket spans, delayed OPRA contract trades, a coin's trade, liquidation and OI venues and BYBIT's funding categories, NYSE tape profile sizes, the crypto prints same-day cap, the picker's raw-symbol resolve, stock tape 1w profiles and quoted bars at 10m to 1M, crypto strike, expiry and prints flow, coin venues by metric, coin flow bars and daily macro history, paired prints flow caps and CME group bars, the second broker CFD venue's windows, OPRA and CME capped prints and contract bars, stock tape size buckets) meant to change nothing a user sees (`c615631b82`, `1aac0d7c73`, `b62e714df8`, `19a128adfc`, `45c70e3e7c`, `3d93627ebe`, `fc7ebb912f`, `5647ea0e38`, `60d66a1e65`, `daa9e2231f`, `7c67cec306`, `06642b7223`, `9b6daefab2`, `4b5b214443`, `fe093847f1`, `ac58b2928b`) | `src/workers/series/v3-series-adapter.ts`, `src/workers/v3/` | [boot](./chart-boot-and-data-plane.md) | live verification pending | no-regression loads: a stock tape profile, Options Flow on a stock, a CME option chain |
| Engine and perf work of the night: pins `1329.167` to `.170` (a resting footprint redraws only its newest bar, profiles, anchored VWAP and span tools fold only the forming bar, the chart settings parity manifest), the tapes fold new prints into kept rows, a watchlist price flush touches only changed rows, the drawing tutorial's wait backs off, a CVD's live-frame stop is counted, state rules end on a class, a page that will leave never paints, Board pages paint their final frame first, and Board dialogs that move after they are drawn are reported (`464e49da8d`, `8bc53eaabc`, `6dcadb40ce`, `4d31f5d7dc`, `b7a0467478`, `e3e77ae1d0`, `bf129a8550`, `b81c907799`, `71075a057d`, `a9cf45306c`) | `package.json`, `src/components/trades/`, `src/composables/watchlist/flushGate.ts` | [indicators](./indicators.md) `ind-gpu-shapes` | no user surface beyond the canvas and the dump | perf-sentinel or a hardware-GPU lane |
| The build id is the app's only version: the grey connection banner's `Version:` and support reports name `<pipeline-iid>-<shortsha>` (a lane reads `local-<id>`) (`6da97b450d`) | `src/utility/chunk-recovery.util.ts`, `src/components/banners/GrayscaleNotificationBanner.vue`, `build/vite-plugins/build-identity.ts` | [boot](./chart-boot-and-data-plane.md) (the connection strip entry) | partial, 2026-12-12, `4feda540a8`: the lane's HTML set `__kiyoBuildId="local-mxjq1s2u"` (an HTTP read, no browser); the banner itself not driven | a socket that stays silent for 12 s raises the banner (guest) |
| A saved view in Objects brings back a drawing deleted after it was saved, on the view's own market only (`6bc0927ec0`) | `src/utility/objects/object-tree.util.ts`, `src/store/chart.ts` | [panels](./right-side-panels.md) `rp-objects` | live verification pending; 2026-12-12 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | guest: draw, save a view, delete, pick the view, reload; then pick it on another market |
| Main-series style rows (candle, bar, area, HLC area, baseline) and their Super Search rows only where the engine draws them; `Thin bars` defaults on and off draws thick bars (`84f77f5f9e`, `3b427187e6`, engine `1329.179`) | `src/utility/chart/main-series-style-capabilities.util.ts`, `src/components/dialogs/MainChartSettingsComponent.vue`, `src/composables/superSearch/providers/chartStyleKeys.ts` | [Super Search](./super-search-and-settings.md) `set-parity-rows` | live verification pending; 2026-12-12 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | guest: a Bars chart, Chart settings > Appearance, a frame with `Thin bars` off |
| The night's smaller fixes: a kind row takes its lead venue's exchange mark, not a bare letter (`d9c3e26fe5`); an in-app symbol link kept Back until `49e7a4c6dd` took it out with the Board redesign (every press replaces the entry again); Replay's start pick and its cancel keep script drawings (`039aae24b5`); time sync never moves a pane hidden under an expanded cell (`b111fb35a5`); forex 2h to 12h bars at the rollover keep their real low (`9479f27bf0`, `3cd6cfaf31`); a script's volume profile reads open on CME seconds charts (`9d95dd0f42`); footprint imbalance colours keep their opacity (`f8c45920f2`); stock screener columns come from the backend field catalog (`1d6ac7ac0c`); the Deriv venues wear the Deriv icon (`bd20b5dd0e`); a keyed workspace save takes a revision-only answer (`22a5e9be49`) | `src/components/symbolSelection/`, `src/router/guards/chart-symbol-link.guard.ts`, `src/replay/useChartReplay.ts`, `src/utility/chart/multichart-time-sync.util.ts`, `src/constants/screener/stocks.columns.ts`, `src/constants/cfd-otc-mark.constants.ts`, `src/store/workspace.ts` | unmapped (the Deriv mark is in [symbol search](./symbol-search-and-ticker-bar.md)) | live verification pending; 2026-12-12 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | guest for the kind row (`US500`), Replay's cancel (stops at the wall past the pick), time sync and the forex low; CME seconds need sign-in; the stock screener needs `screener-all-markets`; the Deriv venues need a tester session with `cfd-deriv` |
| The night's `/v3` reads (stock TPO custom ranges, crypto profile hours and DTE splits, crypto option prints with a size floor, every OPRA print venue and contract daily candles, POLYGON buy and sell bars, named-book option stats, option rows by copy, 3M and pre-1970 economic bars, Bybit TPO, Derive and Deribit coin flow, CFD counts bounded by bar span, side-agnostic candle categories and the book depth listing, quote-perp open interest, paired stock tape trade bars and dollar profiles, CME USD candles) meant to change nothing a user sees (`e690f3a067`, `b94939a048`, `30a8943ab4`, `e58a8df49c`, `fa18ad9066`, `e6195ffb8a`, `834995a200`, `a0a0188085`, `6b8c1637b6`, `c8cf2468dc`, `299ae6c63e`, `1dab2bbdb4`, `e299fb1d45`, `73a4c18b2b`, `34b2d85853`, `218a81d139`, `aca92a330a`, `757d584777`, `b5bc9f78ca`, `f43c994d0c`, `ab175e8ce7`, `e3d5ef0343`, `2755956bc7`, `ae7296bed6`) | `src/workers/series/v3-series-adapter.ts`, `src/workers/v3/` | [boot](./chart-boot-and-data-plane.md) | live verification pending | no-regression loads: a stock TPO custom range, a crypto profile, Options Flow on a stock |
| Engine and perf work of the night: pins `1329.174` to `.179` (GPU drawer audit fixes, finished footprint columns kept in a drag, a default footprint column on its candle's pixel grid, thick bars), the GPU drawer pack starting when the engine arrives with the device's own class, the recovery reload without a cache bust (`298951837b`, `d6dd392b60`, `980746d6c0`, `ced6b78f16`, `557b13ba88`, `739b2b36a8`) | `package.json`, `src/utility/chart/shape-drawer-fallback.leaf.ts`, `src/utility/chunk-recovery.util.ts` | [indicators](./indicators.md) `ind-gpu-shapes` | no user surface beyond the canvas and the dump | perf-sentinel or a hardware-GPU lane |
| World (the Markets page until `e97965bf28`) and one page per country (no flag): `/world` with the globe hero, its six measures and country list, then Economy, Indices, Forex, Crypto and Futures (never a guest); `/world/<slug>` a country page of parts (Today, This week, Economy with Compare and `All <n> numbers`, Stocks, Rates and currency, ETFs and futures); `/markets...` and `/economy...` redirect there; no Back button (`c24cb30786`); answers kept on the device; doors in the Products menu (`nav-products-markets-btn`, reads `World`) and Super Search (`open-markets`, `open-economy` to `/world#economy`) | `src/pages/markets/MarketsPage.vue`, `src/components/world/`, `src/pages/markets/CountryPage.vue`, `src/components/country-page/`, `src/router/guards/market-pages.guard.ts`, `src/router/home-address.ts`, `src/composables/superSearch/providers/markets-pages.ts` | [panels](./right-side-panels.md) `rp-markets-pages` | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): `/world` drew its frame and failure state, with Forex rows loaded. Before that: partial, 2026-12-18, `e807755591`, a no-session lane through Aside (backend unreachable): `/world` drew `markets-page`, `world-hero`, `world-measure` and `world-list`, then `Couldn’t load the markets` with `mp-state-retry`; no row data. Before that: live verification pending; 2026-12-16 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; the backend and catalog were also down | guest, desktop: `/chart/world` (address `/world`, `world-hero`, `world-row`, `world-selection-open`), `/chart/markets/us` to `/world/usa`, `/chart/economy` to `/world/usa#cp-economy`; a phone width lands on `/` |
| The 2026-12-11 Board redesign taken back out (`49e7a4c6dd`, `93a78bd12d`); on `d6a48d4bcd` what stays out is the desktop X-frame groups, hidden messages and the one messenger window (the menu look, right column and phone Board slot came back, see the 2026-12-14 row): the left menu (`social-page-places-list`, `social-page-place-<id>`, `social-page-clans`) beside the 600 px column, the right column gone below 1100 px, messages in Chat, the phone's `mobile-nav-btn-Chat` while `om-social-network` is off, one messenger window per chat (`social-messenger-window-<id>`); the Board's pickers, menus and sheets hold still from their first frame (`12faa0d93b`, `dae39d3c1b`) | `src/components/academy/social/page/SocialPlaces.vue`, `src/components/academy/social/page/SocialBoardShell.vue`, `src/components/academy/social/messages/SocialMessengerHost.vue`, `src/components/mobile/MobileBottomTabBar.vue` | [Super Search](./super-search-and-settings.md) `ss-social` | live verification pending; 2026-12-13 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | a signed-in session with `om-social-network` on (`kiyo.flag-overrides`, dev build or internal role) and the backend: `/chart/home` at 1300 px for the flat menu and the side column, below 1100 px for no side column, a phone width for `mobile-nav-btn-Chat` |
| US ETF indicators (`28395b3118`, `9535c6bbeb`): ETF Flows reads daily US flows (monthly from SEC filings where a fund has no daily figures, as the picker now says), ETF Premium Rate gains a US lane with `This chart: <TICKER>` in its Asset choice and NAV readouts, ETF Holdings gains a Unit row (USD or Shares) for a US fund | `src/indicators/controls/etf-premium-rate/index.ts`, `src/indicators/controls/etf-holding/EtfHoldingSettings.vue`, `src/utility/chart/etf-flow-daily.util.ts`, `src/services/etf-fund.service.ts` | unmapped | live verification pending; 2026-12-13 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | a US ETF chart (SPY) with the backend's `/api/v1/etf/:ticker/daily`; a guest may meet the indicator wall |
| The night's smaller fixes of 2026-12-13: the alert Trigger keeps arrow keys inside its list (`57d44cb438`); the watchlist import takes our formula rows and TradingView spreads (`8667c8367d`); a continuous future's live data waits for the gateway's contract, up to 3 s near a roll (`0ad8f62732`, `d6abbc7f9d`); a chart scrolled back keeps its view through a session flip, back-adjust, simple mode or a tier flip (`1806e78411`, `994f6ec37b`); a redial re-reads the live-feed server list (`6b1c7391e7`); a save never files a drawing still being placed (`74df8d552d`) | `src/components/alert/PanelSelect.vue`, `src/utility/watchlist/import/tradingview-list.util.ts`, `src/utility/chart/`, `src/workers/` | [drawing tools](./drawing-tools.md) (the Trigger keys), [watchlist](./watchlist.md) `wl-import`; the rest unmapped | live verification pending; 2026-12-13 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | the Trigger needs a signed-in session (the alert wall); the import sheet may meet the guest wall; the future and view fixes on a guest NQ chart: scroll back, flip RTH/ETH and expect the view to stay |
| The ETFs page (`e8b78589ed`, redrawn `c2f42f95b6`, non-US colours and flags `bddefa8de1`, no flag): `/etfs` for US funds and `/etfs?country=<code>` for nine other markets, full-width pieces (hero with the figure held, moves, a wall of tiles, money, companies, ready screens, countries; a non-US page coloured by NAV change with Largest funds and Lowest fees tables), `Open the Screener` (US only), a plain country menu, one-minute re-reads in US hours; doors are the Products menu's first row (`nav-products-etfs-btn`) and Super Search `ETFs` (`open-etfs`); on a lane the address reads `/etfs` without `/chart` (`da2279b2ee`); the 4.66.0 launch window `etf-launch-hero` opens only from `Watch` in Settings > Release notes, for a desktop guest too (`9c8bdac054`) | `src/pages/etfs/EtfPage.vue`, `src/router/routes.ts`, `src/router/guards/market-pages.guard.ts`, `src/components/GlobalNav/NavProductsMenu.vue`, `src/composables/superSearch/providers/markets-pages.ts` | [panels](./right-side-panels.md) `rp-markets-pages` (the ETFs page) | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): `/etfs` drew its failure state with Retry. Before that: partial, 2026-12-18, `e807755591`, a no-session lane through Aside (backend unreachable): `/etfs` drew `etf-page` with `ep-fund-search-input` and `ep-open-screener`, then `Couldn't load ETFs` with `mp-state-retry`. Before that: live verification pending; 2026-12-17 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; the backend and catalog were also down | guest, desktop: `/chart/etfs` (`etf-page`, `ep-hero`, `ep-wall`, `ep-open-screener`), Canada in `mp-country-button` (`?country=ca`, `ep-hero` in CAD, `ep-open-table`, no `ep-open-screener`), `?country=CA` rewritten; a phone width lands on `/`; reads `/etf/page` and `/etf-intl/page`; since `687680df06` a US fund opens `/etfs/<TICKER>` and See all opens `/screener/etfs`, not the chart |
| Parts of the Board redesign back behind `om-social-network` (`dba70240ab`, `c3a852a8a1`, `b040142ad4`, `6fba52a537`, `6dc854d61d`, `eed9257279`, `60b5f09dd1`, `200d93119b`, `9443dbd9a9`, `58260eaacb`): the desktop menu's look with Home, Notifications, Clans and Saved and a Settings and Chart foot (`social-page-logo`, no Log out); Settings as one list with a search (`board-settings-page`); the two-pane Articles place (`articles-place`); the right column's News, Talking, Charting, Indicators and pill Follow boxes, scrolling by itself only when it overflows; the clan chat wider; `Replying to @handle` on Replies rows | `src/components/academy/social/page/SocialPlaces.vue`, `src/pages/academy/social/BoardSettingsPage.vue`, `src/components/academy/social/page/SocialBoardShell.vue`, `src/components/academy/social/articles/` | [Super Search](./super-search-and-settings.md) `ss-social` (the 2026-12-14 list) | live verification pending; 2026-12-14 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | a signed-in session with the `om-social-network` override and the backend: `/chart/home` at 1440 (four `social-page-place-*` rows, `social-page-side-news`), at 1000 (no side), `/chart/home/settings`, `/chart/home/articles` |
| The Board on a phone, back behind `om-social-network` (`2845fa90bf`, `095fd30c97`, `8e01371a30`, `b1c39b747d`, `7f0dd40b2a`, `93caca0b91`): the bottom bar's Chat slot becomes `Board` (`mobile-nav-btn-Board`, `mobile-nav-btn-badge`), phone Home's head with the Places face and search, inbox and messages doors, a round write button and a full-height post sheet, `/home/places` and `/home/search` (phone only), Log out on Places, Chat doors opening the Board's Chat place, sheets closing by the handle (no corner X) | `src/components/mobile/MobileBottomTabBar.vue`, `src/composables/mobile/useBoardSlot.ts`, `src/components/academy/social/page/home/SocialHomeFace.vue`, `src/pages/academy/social/BoardPlacesPage.vue`, `src/pages/academy/social/BoardSearchPage.vue`, `src/components/mobile/MobilePopupSheet.vue` | [Super Search](./super-search-and-settings.md) `ss-social` (Phone) | live verification pending; 2026-12-14 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | 390x844 touch with the override: signed in, `mobile-nav-btn-Board`, `social-home-face` to `/chart/home/places`, `social-page-account-logout`; a guest expects `social-home-sign-in` and `social-page-guest-sign-in` |
| One phone notification center for the Board and the chart (`caa219ab6e`): the Board head bell, the Places Notifications row and the app Home bell open `mobile-notification-center` with Board, Alerts, Orders and Other tabs, Mark all read, settings and a filter acting on the visible tab | `src/components/mobile/MobileNotificationDrawer.vue` | [Super Search](./super-search-and-settings.md) `ss-social` (Phone notification center) | live verification pending; 2026-12-14 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | a signed-in phone with `om-social-network` on; `social-home-door-inbox` or `mobile-insights-notifications-btn` |
| Options doors and desk changes: every Options door carries the origin chart so Back returns there (`b29b14ac17`); the Strike heading reverses the chain (`option-chain-strike-sort-btn`, kept in `kiyotaka:option-chain:strike-order`) (`2460bbfe71`); the Volatility curve shows its put and call sides and its y labels stand clear (`bf03bf9b1e`, `4cd1aa2a35`); one fixed green and red on the Options pages (`29300463c8`); the Options launch window is gone (`72e93371a2`) | `src/composables/superSearch/providers/options-desk.ts`, `src/components/options/OptionChainStrikeHeading.vue`, `src/components/options/desk/DeskCurveChart.vue`, `src/constants/releases.constant.ts` | [panels](./right-side-panels.md) `rp-options` | live verification pending; 2026-12-14 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | a signed-in session; release 4.65.0 is text only |
| Bold and Italic on every drawing with text, and a narrow Long or Short pill keeps its R/R (`221a211eda`, `85be1f88df`, engine `1329.180`) | `src/components/objects/ToolTextSection.vue`, `src/components/objects/tool-prop-sections.ts`, `packages/wrun-chart-host/src/settings-templates/tool-rules.ts`, `package.json` | [drawing tools](./drawing-tools.md) `dt-text-bold-italic` | live verification pending; 2026-12-14 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | guest: draw a Price Note, open its settings card, `tool-props-bold`, reload |
| `Alt+Shift+E` switches trading hours with a toast; Super Search's RTH and ETH rows also show on a stock with extended hours (`09872d78a8`) | `src/composables/chart/useKeyboardShortcuts.ts`, `src/constants/keymap.constants.ts`, `src/utility/chart/chart-data-session-controls.util.ts`, `src/composables/superSearch/providers/featureCommands.ts` | [Super Search](./super-search-and-settings.md) `set-shortcuts` | live verification pending; 2026-12-14 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | guest on a CME futures root or AAPL with extended hours on; `footer-session-toggle-btn` label and the toast |
| The clock stays on screen in full chart mode (`cb3374bd95`) | `src/components/chart/FullChartClock.vue`, `src/utility/chart/full-chart-mode.util.ts` | [ticker bar](./symbol-search-and-ticker-bar.md) `tb-full-chart` | live verification pending; 2026-12-14 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | guest, desktop: enter Full chart, expect `full-chart-clock` |
| An indicator's settings window on one ground with even rows; a dimmed row's reason in the name's card on desktop (`0ef5a6db58`) | `src/components/dialogs/OverlaySettingsDialog.vue` (`.osd--one-ground`) | [indicators](./indicators.md) `ind-settings-one-ground` | live verification pending; 2026-12-14 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | guest: an RSI's settings, floating and docked in Objects |
| A range chart's interval undo keeps Phantom bars, a Phantom flip keeps the view without a `1s` refetch, one plan per fixed-range box (`ce8e3d9076`) | `src/utility/undo/chart-interval.undo.ts`, `src/utility/chart/range-chart-actions.util.ts` | [ticker bar](./symbol-search-and-ticker-bar.md) (range charts) | live verification pending; 2026-12-14 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | guest with `range-charts` on: `100R`, Phantom on, `5m`, undo |
| The strategy tester's mini charts size their left edge to the widest y label (44 px floor) (`4ae909dbf4`) | `src/utility/chart/strategy-overview-viewmodel.util.ts` | unmapped | live verification pending; 2026-12-14 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call | a signed-in session with a server-side strategy run (Overview and Compare) |
| Clan trades on the Board (`ba35e31903`, `3ef45bec88`): a member shares live positions with chosen clans; the Board menu's `Clan trades` panel, a read-only chart layer with faces and a legend, the clan page's Trades block, Board settings' Trades `Choose clans`, the sharing sheet with Hyperliquid, NinjaTrader, Bybit and Binance doors (and Lighter, a read-only token, since `0cb1d866a5`), Super Search `clan-trades` and `clan-trades-share` | `src/components/academy/social/trades/`, `src/store/social/clan-trades.ts`, `src/services/social-clan-trades.service.ts`, `src/composables/superSearch/providers/social.ts` | [Super Search](./super-search-and-settings.md) `ss-social` (Clan trades) | live verification pending; 2026-12-15 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; `doctor` also failed (load 48 on 10 cores, backend and catalog down) | a signed-in desktop session with the `om-social-network` override, a clan, and a second member sharing; a venue connection or read-only key to share; `social-rail-menu-trades`, `clan-trades-panel`, `clan-trade-legend`, `clan-trade-sheet` |
| The Post dialog's Article and Call tools, the call maker's bar sizes and candles on every chartable market, and the people-only `@` list with its sign-in row (`533ad50725`, `a470e7a7d1`, `abb753c1f4`) | `src/components/academy/social/cards/make/maker/SocialCallMakerSizes.vue`, `src/composables/academy/academy-mention-access.ts`, `src/components/academy/editor/AcademyMentionSignIn.vue` | [Super Search](./super-search-and-settings.md) `ss-social` (Post dialog and call maker) | live verification pending; 2026-12-15 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; `doctor` also failed (load 48 on 10 cores, backend and catalog down) | signed in with the override: the Post dialog's `social-composer-call`, `social-call-maker-size-1h` on a stock; a guest typing `@` expects `academy-mention-sign-in` |
| Tick charts on crypto, CME futures and US stocks on Trades: stored history up to 40,000 bars on all three (`1T` on crypto only), the previous contract before the roll on a continuous CME chart, VWAP, the volume profiles, CVD, Volume Delta and Buy/Sell Volume Ratio, Volume candles, a person's own Indicator, the Price only refusal and the empty-plot line (`0f6b362f74`, `d380965baf`, `2811b0c3d6`, `98573ceb6a`, `5e161cc8cd`, `22b674fa7c`, `043361b6eb`) | `src/utility/chart/trade-count-market.util.ts`, `src/utility/chart/trade-count-stored.util.ts`, `src/utility/chart/trade-count-side-rows.util.ts`, `src/utility/chart/range-chart-gates.util.ts`, `src/components/dialogs/EndOfDataInfoToast.vue` | [ticker bar](./symbol-search-and-ticker-bar.md) `int-range-charts`, [indicators](./indicators.md) `ind-built-bars` | live verification pending; 2026-12-17 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; the backend and catalog were also down | `tick-charts` via `kiyo.flag-overrides` on a dev build: `100T` on BTCUSDT with VWAP, Volume Delta and VRVP (all draw), on AAPL Trades panned to the left wall, on a Price only stock for the refusal; `NQ1!` `100T` with back-adjustment off needs the CME feed; since `5e2b9c8d91` and `fc4fa9a148` the three delta rows draw on CME (in contracts) and US stocks too, and a row it cannot draw keeps its pane (`e2b779214c`) |
| The Visible Range Volume Profile on range charts, and the range chart's cover, price-scale landing and Manual refit through a market switch (`2fccc35cf0`, `eb24274710`, `0772df9ab7`, `ab4c60a861`), and a seconds range chart's first screen filling in one round with the cover lowering as soon as a screen of bars is drawn (`65577a2cc8`, `91bdc99a14`, `f1d6eb935a`) | `src/indicators/controls/visible-range-volume-profile/range-chart-window.ts`, `src/utility/chart/built-bars-profile-engine.util.ts`, `src/utility/chart/range-source-door.leaf.ts` | [ticker bar](./symbol-search-and-ticker-bar.md) `int-range-charts`, [indicators](./indicators.md) `ind-built-bars` | live verification pending; 2026-12-16 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; the backend and catalog were also down | `range-charts` via the override: BTCUSDT `100R`, add VRVP and expect no refusal chip; NVDA then MSFT at `100R` with a dragged price scale |
| The Options desk's chain width, drag line and Close for the views (`5bb4b10984`); a reload or Back keeps the views as that page showed them, a linked contract opens them in place, and the whole price cell adds a leg (`8b24ad3ad9`, `88bf3053a8`, `fc2f192d7a`) | `src/pages/options/OptionsDeskPage.vue`, `src/utility/options/desk/desk-pane-width.util.ts`, `src/utility/options/desk/options-desk-route.util.ts` | [panels](./right-side-panels.md) `rp-options` | live verification pending; 2026-12-17 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; the backend and catalog were also down | signed in with `{"options-desk":true}` at 1440 px; clear `kiyotaka:options-desk:chain-width` and `:views-closed`; `options-desk-split`, `options-desk-views-close`, `views=closed` |
| A locked-on `Show on` chip in Objects at full opacity (`1580a3087f`, the fix `33bb897862` never reached the screen) | `src/components/objects/tool-prop-rows.scss`, `src/components/objects/ToolShowOnSection.vue` | [panels](./right-side-panels.md) (Objects) | live verification pending; 2026-12-15 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; `doctor` also failed (load 48 on 10 cores, backend and catalog down) | guest: a drawing on a typed interval such as `90m`, Objects, the tool's `Show on` row; computed opacity `1` locked-on, `0.5` off and disabled |
| Extended-hours Price only stock bars on the gateway's 04:00 New York grid, and an RTH/ETH flip on a count market keeping both edges of the view (`1b8df52a32`, `bb12009d56`, `4dcc1bdc1d`) | `packages/wrun-chart-host/src/utility/chart/session-lattice.util.ts`, `packages/wrun-chart-host/src/utility/chart/live-bucket.util.ts`, `src/services/ohlcv-cache.service.ts` | [boot](./chart-boot-and-data-plane.md) `boot-footer-session` | live verification pending; 2026-12-15 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; `doctor` also failed (load 48 on 10 cores, backend and catalog down) | guest: AAPL 4h Price only with ETH, bar opens at 04:00, 08:00 New York; flip RTH and compare the first and last visible bar times |
| The Calendar page (`ee79749bba`, no flag): `/calendar` Economic, Earnings, Dividends and IPOs tabs, a week strip and a searchable list; doors in the Products menu, a country page's `Calendar` and four Super Search rows for a reader without the Calendars panel | `src/pages/calendar/CalendarPage.vue`, `src/components/calendar-page/`, `src/composables/superSearch/providers/markets-pages.ts` | [panels](./right-side-panels.md) `rp-markets-pages` (the Calendar page) | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): `/calendar` drew its frame, `Couldn’t load this week` and Retry. Before that: partial, 2026-12-18, `e807755591`, a no-session lane through Aside (backend unreachable): `/calendar` drew `calendar-page` (`cal-tab-econ` current, `cal-week` `Dec 14 to 20`, `cal-list-seg-<h\|mh\|all>`) but no `cal-list-row` and no `mp-state-retry` in 15 s; `cal-tab-earn` went to `/calendar/earnings`; `/chart/calendar` and `/calendar/xyz` landed on `/calendar`. Before that: live verification pending; 2026-12-16 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; the backend and catalog were also down | guest, desktop: `nav-products-calendar-btn`, `cal-tab-earn` to `/calendar/earnings` (a root address since `b5470a23de`; `/chart/calendar` redirects there), no `cal-week` on IPOs; since `30352a127c` the search and the `High`, `Medium`, `Low` level (`cal-list-seg-<h\|mh\|all>`, Medium the default) sit on the week line in `cal-week-controls`, and on the list line on IPOs (source, 2026-12-19); a phone width lands on `/`; the rows, the ratings (hidden by `c6a535695d`, shown again by `4d68cb07a0`) and the loading skeleton need the backend's calendar read |
| Someone else's shared chart says so in a capsule over the chart, with Share, Save a copy and, since `a9d04d20f7`, an X that closes it until the page reloads; a phone keeps the strip (`85999a0769`) | `src/components/banners/SharedChartCapsule.vue`, `src/utility/workspace/shared-chart-notice.util.ts` | [boot](./chart-boot-and-data-plane.md) `boot-shared-capsule` | live verification pending; 2026-12-17 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; the backend and catalog were also down | the address of a workspace another account shared; then a guest at 1440x900 reads `shared-chart-capsule` |
| A shut market prints `Closed`, `Pre-market`, `After-hours` or `Overnight` where the candle countdown sits (`2f7aae880a`, `0998786c45`, engine `1329.190`) | `src/components/chart/MarketClosureNote.vue`, `src/utility/titan-charts/titan-capabilities.util.ts` | [boot](./chart-boot-and-data-plane.md) `boot-countdown` | live verification pending; 2026-12-16 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; the backend and catalog were also down | guest: AAPL while its market is shut, a crop of the price axis |
| Every key typed on the chart reaches the symbol dialog's box, and typing returns to an open Super Search (`6bd744e918`) | `src/utility/keyboard/typeAhead.ts`, `src/store/dialog.ts` | [ticker bar](./symbol-search-and-ticker-bar.md) `sym-type-ahead` | live verification pending; 2026-12-16 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; the backend and catalog were also down | guest: type `apple` quickly on the focused chart |
| A text of your own on a fib level; a text box's words kept in its template, filling an empty box only (`a23b56bd31`, `5a904571bb`, `8c8d1348ab`) | `src/components/objects/LevelsGrid.vue`, `src/components/objects/level-text.util.ts`, `packages/wrun-chart-host/src/settings-templates/index.ts` | [drawing](./drawing-tools.md) `dt-fib-level-text`, `dt-template-words` | live verification pending; 2026-12-16 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; the backend and catalog were also down | guest: a Fib Retracement's `levels-text-3`; the template half needs a lane where saving a template is allowed |
| The Ruler measures while drawings stay hidden (`c3751e407f`, `c0415b77c4`) | `src/instances/titan-charts.ts`, `src/utility/titan-charts/titan-capabilities.util.ts` | [drawing](./drawing-tools.md) `dt-ruler-under-hide` | live verification pending; 2026-12-16 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; the backend and catalog were also down | guest: one line, hide all drawings, measure, compare frames |
| On the Board a call its author posts alone is the post itself (Market, price and time fields), Track is done in place (the pill reads `Notify me` and `Notifying` since `4d1dcbe8d7`), a passed target reads `at the target`, join requests show whole, and stale clan trades dim (`2762bc20a6`, `c0e33905be`, `fb1c953f3c`, `c52a47a845`, `e29b1d0d99`, `e5fb725516`, `0126466a5e`) | `src/components/academy/social/row/SocialOmRow.vue`, `src/components/academy/social/cards/blocks/market/SocialCallBlock.vue`, `src/components/academy/social/clans/manage/members/SocialClanRequestRow.vue` | [Super Search](./super-search-and-settings.md) `ss-social` (The call is the post) | live verification pending; 2026-12-16 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; the backend and catalog were also down | a signed-in session with the `om-social-network` override, a call post, and a clan with open join requests |
| The notice that real-time data moved to another device picks its words by market and only says real-time once a frame proves it (`7d6be16512`, `09bedb2ae2`) | `src/composables/cme/useCmeSessionHandoff.ts`, `src/constants/gate-rule.constants.ts`, `src/components/chart/CmeSessionHandoffPaneNotice.vue` | [boot](./chart-boot-and-data-plane.md) `boot-session-notice` | live verification pending; 2026-12-16 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; the backend and catalog were also down | one account with CME, OPRA or US stocks data on two devices |
| Smaller fixes: indicators follow back-adjustment on a continuous future (`6cbf5a27cf`); cut screener headings show their full name on hover (`f94dc856ec`); the Add columns list carries `Crypto change from 00:00 UTC` (`bfc7a6c611`) | `src/utility/chart/chart-back-adjust-read.util.ts`, `src/components/common/CutLabel.vue`, `src/components/watchlist/TableSettingsDialog.vue` | [indicators](./indicators.md) `ind-back-adjust`, [panels](./right-side-panels.md) (Screener), [watchlist](./watchlist.md) `wl-crypto-change` | live verification pending; 2026-12-16 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; the backend and catalog were also down | CME history across a roll; a signed-in watchlist; for the heading, a narrow ETF screener column |
| Chart drawing fixes with no guide of their own: the picked Axis lines colour shows in every appearance (`13202ffe13`), a Head and Shoulders neckline stays inside its pattern (`28a340d608`), and a zoomed-in log price axis steps by one value (`094f20c79b`) | `src/styles/chart.scss`, `package.json` (engine `1329.190`) | unmapped | live verification pending; 2026-12-16 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; the backend and catalog were also down | guest: frames of the price axis and the pattern before and after a zoom |
| Charts Wrapped 2026 (`a83c4345a8`, dark behind `charts-wrapped`, never a guest): a banner, footer seat, account menu card and Super Search row play the story of up to 13 cards over the chart (`820006d325`; `/wrapped` is a link that opens it and lands on the chart), ending in a booster pack and one Share button that opens a share studio (`e7fc0c4fe6`) | `src/components/wrapped/WrappedStoryHost.vue`, `src/components/wrapped/`, `src/utility/wrapped/wrapped-doors.util.ts`, `src/composables/superSearch/providers/wrapped.ts` | [boot](./chart-boot-and-data-plane.md) `boot-wrapped` | partial, 2026-12-18, `e807755591`, a no-session lane through Aside (backend unreachable): `/chart/wrapped` landed on `/chart/` with no `wrapped-story`, `wrapped-banner` or `wrapped-page`. Before that: live verification pending; 2026-12-17 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; the backend and catalog were also down | a signed-in account with a stored 2026 report and `{"charts-wrapped":true}` on a dev build; posting on X or the Board publishes, so a check stops before it; a guest proves only that `/chart/wrapped` lands on the chart; since `5a2b102121` a watched account reopens on the share card with `wrapped-rewind`, and the studio's Copy link, Share, X and Board save or publish the person's one `share.openmarket.xyz/w/<id>` link (`fe551cda80`), so a check stops before them (source, 2026-12-22); it deserves a guide of its own once driven |
| A US fund's page at `/etfs/<TICKER>` with a fund search, and the ETF table as a page at `/screener/etfs` for everyone, its search kept in `?q=` (`687680df06`, no flag) | `src/pages/etfs/EtfFundPage.vue`, `src/components/etf-fund/`, `src/components/etf-page/EpFundSearch.vue`, `src/pages/screener/ScreenerPage.vue`, `src/router/guards/screener-page.guard.ts` | [panels](./right-side-panels.md) `rp-markets-pages` (A US fund's page), `rp-etf` | partial, 2026-12-18, `e807755591`, a no-session lane through Aside (backend unreachable): `/etfs/SPY` drew `etf-fund-page` with `ef-back`, `ef-head-ticker` `SPY` and `ef-open-chart`, then `Couldn't load SPY` with `ef-state-retry`. Before that: live verification pending; 2026-12-17 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; the backend and catalog were also down | guest, desktop: `/chart/etfs/IVV`, `/etfs/ZZZZ`, `/etfs/IVV/holdings`, the search's See all, `/screener/etfs` and `/screener/stocks`; a phone width lands on `/` |
| The market pages keep their place on Back, the Calendar strip names a forecast, a country page waits for a due number and offers the CME terms (`fb99f29da6`, `95d9480c7d`, `af36d8ff43`) | `src/composables/market-pages/useKeptView.ts`, `src/components/market-pages/MpCmeTermsDoor.vue` | [panels](./right-side-panels.md) `rp-markets-pages` | live verification pending; 2026-12-17 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; the backend and catalog were also down | guest, desktop: pick a week and words on `/chart/calendar`, open a country, press Back; the CME door needs a signed-in account that owes the terms |
| The Screener's other markets: bounded reads that fill row by row, DEX prices from one main pool, coin groups, and a heatmap that fails with Retry (`a214ece1b1`) | `src/utility/screener/bounded-read.ts`, `src/utility/screener/sources/dex-token-pool.ts`, `src/constants/screener/coin-groups.ts`, `src/composables/screener/heatmapReader.ts` | unmapped | live verification pending; 2026-12-17 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; the backend and catalog were also down | `screener-all-markets` by override on a dev build; read from the product guide and the commit, not traced line by line |
| The tick charts launch window (4.67.0), the loading words until the first tick bars, Go to date on a tick chart, Compare's refusal and the `Tick charts` entry in Show on (`0e1a4cbc19`, `843e3ba7da`, `2b560d0369`) | `src/components/banners/TickChartsLaunchHero.vue`, `src/utility/chart/tick-charts-launch.util.ts`, `src/utility/chart/trade-count-history-jump.util.ts` | [ticker bar](./symbol-search-and-ticker-bar.md) `int-range-charts` | live verification pending; 2026-12-17 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; the backend and catalog were also down | `tick-charts` by override on a dev build: BTCUSDT `1000T`, Go to date far back and expect the reach sentence; the window opens only from `Watch` on 4.67.0 in Settings > Release notes |
| A person's own Indicator on a range or tick chart when it reads the bar, its open time or closed coarser candles (wider since `68dfd1e4db`, source 2026-12-25), with its refusal sentences, and VWAP from the first bar (`9f67ad7197`, `e051e50da6`) | `packages/wrun-chart-host/src/utility/wrun/wrun-range-sheet-rule.util.ts` | [ticker bar](./symbol-search-and-ticker-bar.md) `int-range-charts`, [indicators](./indicators.md) `ind-built-bars` | live verification pending; 2026-12-17 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; the backend and catalog were also down | `range-charts` by override; the editor needs a signed-in session for a draft, one with a `time` input for the refusal |
| A greyed Super Search row says why on its second line (`fe17468c83`) | `src/components/superSearch/SuperSearchResultRow.vue`, `src/composables/superSearch/types.ts` | [Super Search](./super-search-and-settings.md) `ss-grey-reason` | live verification pending; 2026-12-17 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; the backend and catalog were also down | guest: search a chart type or indicator the active chart refuses, read `.ss-row-reason` |
| The Options ladder never cuts a figure, sheets open in the visible pane, Recent keeps only listed markets, one delayed statement, crude and gold tiles priced, the market list's head and keys (`d805512e50`, `a8d29cf24a`, `90e3ff98a6`, `3bdd7dec52`, `f216d071af`, `f3efe1c631`, `efe0f7cb39`, `043a1b085b`) | `src/components/options/desk/desk-ladder-widths.util.ts`, `src/pages/options/OptionsMainPage.vue`, `src/utility/options/option-list-words.util.ts`, `src/components/symbolSelection/OptionExpiryBrowser.vue` | [panels](./right-side-panels.md) `rp-options` | live verification pending; 2026-12-17 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; the backend and catalog were also down | signed in with `{"options-desk":true}`; an account on delayed CME data for the delay line and the tiles |
| Board fixes: a call shared in a message is the call post, the waiting-oms pill, words kept on a refused send, Saved past hidden rows, tooltips on the folded menu (`39fbfd4aa6`, `d980b72f8c`, `a32d5f0363`, `fb3567f6f8`, `f1dc62b3b0`) | `src/components/academy/social/row/SocialOmRow.vue`, `src/components/academy/social/page/SocialHomeColumn.vue`, `src/store/social/feed.ts`, `src/components/academy/social/page/SocialPlaces.vue` | [Super Search](./super-search-and-settings.md) `ss-social` | live verification pending; 2026-12-17 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; the backend and catalog were also down | a signed-in session with the `om-social-network` override and Board data |
| Delayed CME rows in the watchlist, and reordering a Section list with no sections (`295456a584`, `8710ef6d45`, `f17faeb4ea`) | `src/composables/watchlist/marketTablePoll.ts`, `src/utility/watchlist/group.util.ts` | [watchlist](./watchlist.md) `wl-cme-delayed`, `wl-reorder` | live verification pending; 2026-12-17 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; the backend and catalog were also down | a signed-in watchlist; the first half an account on delayed CME data |
| Replay and tickets: the start bar fits its words, a replay ticket opens on a size the market accepts, a refused replay lane blanks its row, and the live ticket's chart preview follows the side button under the pointer (`b9d41b47ad`, `b2f825589a`, `0de927c192`, `73feddd4e0`) | `src/components/replay/ReplayOverlay.vue`, `src/replay/trading/replay-sizing.util.ts`, `src/replay/replayLaneCoverage.ts`, `src/components/hyperliquid/trade/HLTradeTicketPanel.vue` | unmapped | live verification pending; 2026-12-17 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; the backend and catalog were also down | a signed-in session with Paper on; `replay-ticket-size` on `MES1!`; hover `hl-ticket-sell` on a two-button ticket and expect the short's lines with the form unchanged |
| Chart fixes: Go to date centres on a loaded day, a session switch keeps the view on futures, the smaller live dot, forex candles as stored, hidden drawings leave the selection, Momentum arrows held on a line chart (`e4593c3e05`, `3eb970c8b4`, `b37473a166`, `6ce116b34c`, `d00841e0a6`, `d1183880b5`, `cc6b0e86d4`) | `src/utility/chart/data-fetching/history-jump-camera.util.ts`, `src/utility/chart/initial-view.util.ts`, `src/utility/chart/momentum-arrows.util.ts`, `package.json` (engine `1329.205`) | [boot](./chart-boot-and-data-plane.md) `boot-go-to-date`, `boot-footer-session`, `boot-live-dot`, [drawing](./drawing-tools.md) `dt-hide-releases-selection`, [indicators](./indicators.md) `ind-momentum-arrows-line` | live verification pending; 2026-12-17 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; the backend and catalog were also down | guest: NVDA 1d Go to date; one line, then Hide all; Line chart type and the settings hint; `ES1!` needs the CME feed |
| Smaller chart fixes with no guide of their own: second bars close on the last real trade (`dc25fd8d84`), an indicator line keeps drawing on Volume Bars (`a47c307645`), an emptied pane's value pill leaves the price axis (`33bcbea600`), footprint stats in the footprint's own colours (`ddb70f51ac`), a script runs over candles loaded after Go to date (`0003a9fc36`), and Safari paints each chart cell as one layer (`184ddfaa0d`) | `package.json` (engine `1329.205`), `src/utility/chart/line-fill.util.ts`, `src/utility/chart/engine-policy/chart-one-layer-arm.ts` | unmapped | live verification pending; 2026-12-17 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; the backend and catalog were also down | guest, frames before and after; the Safari one needs WebKit (`data-one-layer` on the chart) |
| Dialog and dock restyle (about 20 commits, 2026-12-16): the forgot password page, the forced username and Terms dialogs, the indicator settings cards and the dock panels on the design system's controls; the Alerts settings' Line Style is now the shared ComboBox, and a failed Events or Earnings read offers Retry | `src/components/common/SidebarDialog.vue`, `src/components/alert/AlertSettingsView.vue`, `src/components/dockview/EventsPanel.vue`, `src/components/earnings/EarningsPanel.vue` | [panels](./right-side-panels.md) (Alerts settings, `rp-calendars`) | live verification pending; 2026-12-17 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; the backend and catalog were also down | signed in for the Alerts sheet and both panels; only their handles and words were compared, not every page's look |
| A link opens a market with a watch's events on it: `/chart/new?symbol=<EX>:<SYM>&interval=<iv>&feedEvents=@scope/name` adds the feed's `FEED` row on the chart the link created only, signed out with no prompt; the Add event form says who sees an event (!15695, `8121989d`) | `src/utility/chart/feed-events-link.util.ts`, `src/composables/chart/useChartSymbolLaunch.ts`, `src/utility/wrun/wrun-ref-link.util.ts`, `src/components/chart/FeedEventForm.vue` | [watch events](./feed-events.md) `events-link`, `events-owner` | 2026-12-17, branch `0586d7748f` before the merge, Aside signed out against a relay rig: the row and marks, a private, missing and bad address adding nothing, the registry button end to end | production (pick !15710 open on 2026-12-17), a signed-in viewer, the existing-chart case and the form line in a browser |
| Government bond yields (`e807755591`, dark behind `bonds-otc`, not a guest default): 262 yields on `BONDS_OTC` in 30 countries, a `Bonds` tab in the full symbol dialog and (since `2850fee8e1`) the quick dropdown, a Bonds chip and the typed word `bonds`; since `2850fee8e1` one row per yield with its yield and bp day move, the index twin hidden on All, and the quick tab opening on six countries' 10-year yields with no gateway request; prices are `sym-bond-price` | `src/utility/symbol-search-v2/bond-search-gate.util.ts`, `src/components/symbolSearchV2/CategoryStrip.vue`, `packages/wrun-chart-host/src/utility/chart/bonds-otc.leaf.ts`, `src/utility/tickerBar/quickSymbolSearchDropdown.ts`, `src/utility/symbol-selection/bond-day-values.util.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-bonds` | live verification pending; 2026-12-18 not driven: attempted on `e807755591` with `{"bonds-otc":true}` in `kiyo.flag-overrides`: no `search-v2-category-bonds-btn`, because the gate stays dark until the flags fetch answers and the backend was unreachable | a lane whose flags fetch answers, plus the override; history starts 2026-12-17 |
| Big Trades on tick charts (`27e89644ee`): one bubble per order on the bar of its first trade; every add door asks the built-bars rule and a refused package mounts nothing (`27e122317b`); a refused Timeframe Matrix drops its small charts (`960819b900`) | `packages/wrun-chart-host/src/utility/wrun/wrun-tick-tape.leaf.ts`, `src/utility/wrun/wrun-registry-catalog.util.ts`, `packages/wrun-chart-host/src/utility/wrun/wrun-refusal-surface.util.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `int-range-charts` (built-ins on a tick chart) | live verification pending; 2026-12-18 not driven: `tick-charts` is dark and its override needs the flags fetch to answer | a lane whose flags fetch answers, `{"tick-charts":true}`, a tick chart on a busy market; range charts still refuse Big Trades |
| Tick and range chart fixes: a reload that leaves the chart empty is covered, one loading cover from a market switch, a range size pick kept, never a thin-market line, Show on chart lands on drawn bars, undo brings back the size, an indicator's points past the last candle beside a tint (`e66f716362`, `9acdc18094`, `248f9ca14c`, `e62aeac09a`, `d50f8c15ee`, `36181cae9e`, `719dfe871e`) | `src/utility/chart/main-reload-cover.util.ts`, `src/composables/chart/useThinMarketView.ts`, `src/utility/chart-actions.util.ts`, `src/utility/undo/chart-symbol.undo.ts` | [boot](./chart-boot-and-data-plane.md) (the 2026-12-18 pass note), [symbol search](./symbol-search-and-ticker-bar.md) `int-range-charts` | live verification pending; 2026-12-18 not driven: both flags dark | as the row above; ES1! for the thin-market case |
| Back-adjusted CME charts: drawings and candles follow a contract roll, and a roll gap is measured on one gateway zero or not at all (`422e50233e`, `375c47fcd2`); Symbol sync moves the other charts once the main switch registers (`0c40959f11`) | `src/store/chart.tools-price-era.ts`, `src/utility/chart/back-adjust-roll-offset.util.ts`, `src/store/chart-target-transaction.ts` | [boot](./chart-boot-and-data-plane.md), [drawing tools](./drawing-tools.md) (the 2026-12-18 pass notes) | live verification pending; 2026-12-18 not driven: needs a CME continuous contract across a roll and a multi-chart layout, which a guest cannot open | a signed-in session for multi-chart; a back-adjusted ES1! with a drawing before the roll |
| The Visible Range Volume Profile in `Number of rows` layout: about 24 rows of one size on the bars in view, a held row height between 0.65x and 1.6x (`a33a9e951a`) | `src/indicators/controls/visible-range-volume-profile/rows-grid-height.ts` | [indicators](./indicators.md) (the 2026-12-18 pass note) | live verification pending; 2026-12-18 not driven: a guest's dialog Add is walled and no programmatic mount was tried | a signed-in session, or a programmatic mount on the guest lane |
| Favourites and Recents keep one row per market (`c8acb10384`): `BINANCE_FUTURES\|BTCUSDT` and `BINANCE.F\|BTCUSDT` are one; a typed full pair opens that venue in Super Search | `src/utility/symbol-selection/local-symbol-index.util.ts`, `src/utility/symbol-search-v2/quick-render-list.util.ts`, `src/composables/superSearch/providers/symbols.ts` | [symbol search](./symbol-search-and-ticker-bar.md) (the 2026-12-18 pass note) | live verification pending; 2026-12-18 not driven | guest: pick one market from the dialog and the quick search, then expect one `recentTokens` entry and one Recents row |
| The Screener's label search matches inside a word from four letters and across a change of script; number cells shorten with the full text on hover; a study reads the chart's session hours; the CEX pairs list reads past the USD-suffix run (`27e122317b`, `b5db930176`, `126ef50db4`) | `src/utility/screener/label-search.ts`, `src/composables/screener/useScreenerIndicators.ts` | [panels](./right-side-panels.md) `rp-etf` (the 2026-12-18 pass note) | live verification pending; 2026-12-18 not driven: the Screener is dark behind `screener-all-markets` | a lane whose flags fetch answers, plus the override |
| The Options desk prices a strategy on its own expiry; a quote that may be old is drawn faded with its time on hover, and a leg built from one reads `may be old` (`2e92ca042d`, `f05598420c`, `7c6e44767a`) | `src/pages/options/OptionsDeskPage.vue`, `src/utility/options/desk/strategy-payoff.util.ts`, `src/utility/options/desk/desk-leg-quote.util.ts` | [panels](./right-side-panels.md) (the 2026-12-18 pass note) | live verification pending; 2026-12-18 not driven: `options-desk` is dark and `/options` signed-in only | a signed-in session, the flag, delayed OPRA |
| Board and social: Board search says when it fails (`social-search-failed`, `social-search-retry`) and finds `$` markets; a rate-limited clan line says why and waits, and failed lines survive a reload; the mod queue shows reply reports; post pictures shrink on the device; no one sees a share's use count (`fa31bd89c5`, `9004e92af3`, `183b85427a`, `e24f75fa95`, `1a8f37e4d5`, `d0623a59f3`) | `src/components/academy/social/`, `src/components/academy/editor/academy-mention-search.ts`, `src/store/social/chat-unsent.ts`, `src/components/sharing/` | [settings](./super-search-and-settings.md) (the 2026-12-18 pass note) | live verification pending; 2026-12-18 not driven: signed-in only, behind `om-social-network` | a signed-in account on the Board; a moderator for the queue |
| A live stream shows one health capsule at a time, dropped or catching up, with smoother cursor and camera playout (`dcb587443d`) | `src/components/banners/StreamHealthCapsule.vue` | [settings](./super-search-and-settings.md) (the 2026-12-18 pass note) | live verification pending; 2026-12-18 not driven | a live stream with two participants |
| The Breadth page (`f1aa7c7d8e`, `989bb98e74`, dark behind `market-breadth`): `/breadth` a US-stock hero percent, groups and periods kept in the address, a trend table with charts in place, a sortable sector table; doors `nav-products-breadth-btn` and Super Search `open-breadth` | `src/pages/breadth/BreadthPage.vue`, `src/router/guards/breadth-page.guard.ts`, `src/services/breadth.service.ts` | [panels](./right-side-panels.md) `rp-breadth` | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): the frame only, at `/chart/breadth`: `Couldn't load` with Retry. | `{"market-breadth":true}` on a dev build and the backend's `/breadth` read for the numbers |
| The Positioning page and the COT pane on futures (`0dfcf27725`, `a83b8b4c4b`, `4e13f88e71`, `38a646b5eb`, `5d6133a36e`, dark behind `positioning`): `/positioning` a CFTC wall by trader group, lookback and order; a row opens the front contract; the CFTC COT Net Position indicator takes CME-family futures, a `Trader group` setting and an Index view | `src/pages/positioning/PositioningPage.vue`, `src/router/guards/positioning-page.guard.ts`, `src/indicators/controls/cftc-cot-net-position/index.ts` | [panels](./right-side-panels.md) `rp-positioning` | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): the frame only, at `/chart/positioning`: `Couldn't load` with Retry. | `{"positioning":true}` on a dev build and the backend's positioning read; the COT pane also needs the indicator catalog |
| Insider and Congress trade marks on US stock charts and the Ownership panel (`580aa25070`, `f1d1823102`, dark behind `stock-ownership`): Events settings rows `Insider trades` and `Congress trades`, a hover card per mark, Insiders, Congress and Funds tabs | `src/components/ownership/OwnershipPanel.vue`, `src/composables/chart/useMarketEvents.ts`, `src/constants/panels.constants.ts` | [panels](./right-side-panels.md) `rp-ownership` | live verification pending; 2026-12-19 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; the machine load was 32.9 on 10 cores and the backend unreachable | `{"stock-ownership":true}` on a dev build, a US stock chart and the backend's ownership read |
| The Portfolio page (`4e53810f39`, `154ce55f4b`, dark behind `portfolio-page`): `/portfolio` one Hyperliquid or paper account's closed trades, stats, a month calendar and a Breakdown; doors the account panel's `Open as a page` and Super Search `open-portfolio` | `src/pages/portfolio/PortfolioPage.vue`, `src/router/guards/portfolio-page.guard.ts`, `src/components/hyperliquid/account-panel/HLPortfolioTab.vue` | [panels](./right-side-panels.md) `rp-portfolio` | live verification pending; 2026-12-19 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; the machine load was 32.9 on 10 cores and the backend unreachable | `{"portfolio-page":true}` and a paper or Hyperliquid account with closed trades; a guest has no account |
| The Options desk's payoff table and strategy link (`5f858490b4`, behind `options-payoff-table`; `options-desk` graduated in `c9cdc86e7f`): a Chart / Table switch and `Copy link` whose `legs` key restores the strategy; the finder lists only rows that make money inside the move (`3e7f67e95b`) | `src/components/options/desk/DeskPayoffTable.vue`, `src/utility/options/desk/strategy-link.util.ts`, `src/utility/options/desk/strategy-finder.util.ts` | [panels](./right-side-panels.md) `rp-options-payoff` | live verification pending; 2026-12-19 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; the machine load was 32.9 on 10 cores and the backend unreachable | a signed-in session with `options-payoff-table`; a guest at `/options` lands on sign-in; since `4e1c3a33c8` a narrow table keeps every sign (`+588` at about 1000 px; source, 2026-12-21) |
| The CME futures Screener and the redesigned Screener page (`d4c92d3cc1`, `b1649d9320`, `47442ec8b3`, `b466f4499d`, `5645e4378b`, behind `screener-all-markets`): `/screener/futures` one front month per outright CME product (`0207881f27`), locked for a guest, opening on `Popular` beside `Gainers` and `Losers` with a `Contracts` chip, Overview Last, Chg %, 1W, 1M, 3M, Expiry (`f67fcdb339`, `544eb39f85`) and, since `38b24349f1`, a More button, a failed load retried at least 5 s apart (`c0ccc2a7db`); market and view switches, kept rows with `Updating`, stock minute and hour columns, no DEX holders tab; Screener and heatmap addresses at a root host's root | `src/constants/screener/futures.market.ts`, `src/pages/screener/ScreenerPage.vue`, `src/components/screener/ScreenerPageControls.vue`, `src/utility/screener/row-cache.ts`, `src/router/home-address.ts` | [panels](./right-side-panels.md) `rp-screener-futures` | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): the redesigned page drove on coins, cex and dex; futures read `Sign in to see CME prices`. | `{"screener-all-markets":true}` on a dev build; CME prices need a signed-in session with the CME terms |
| A typed formula of three to five symbols in every search, and a sixth refused by name (`6c72ba88c1`, `948593bc85`, `6ff6ea14ba`) | `src/utility/symbol-selection/typed-formula-parse.util.ts`, `src/utility/symbol-selection/typed-formula.util.ts`, `src/composables/superSearch/providers/formulas.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-formula-chain`, [Super Search](./super-search-and-settings.md) `ss-formula` | live verification pending; 2026-12-19 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; the machine load was 32.9 on 10 cores and the backend unreachable | guest: type `SPY / GLD / TLT` in Super Search; the multi-term row id is not read live |
| A US stock opens on `Live price` without the real-time add-on, guests included, and `Price only` is `Live price` everywhere (`bdac63e2d7`) | `src/utility/stocks/stock-feed.util.ts`, `src/components/chart/StockFeedChip.vue`, `src/constants/releases.constant.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-stock-live-home` | live verification pending; 2026-12-19 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; the machine load was 32.9 on 10 cores and the backend unreachable | guest: search `aapl`, Enter, read `stock-feed-chip` |
| Footer date ranges and the range dial (`9c5f94aba1`, `4a47c81eef`, no flag): starred ranges beside the calendar, one press shows that span on the interval it prefers, the dial lists nine ranges with stars and Go to date, Super Search `Date range` rows (since `2b1b116845` they no longer throw when built outside a component, which took the search's other local rows down with them) | `src/components/footer/FooterDateRangeShortcuts.vue`, `src/components/footer/FooterDateRangeDial.vue`, `src/utility/chart/date-range.util.ts`, `src/composables/superSearch/providers/dateRanges.ts` | [boot](./chart-boot-and-data-plane.md) `boot-date-ranges` | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): `1D` landed on 5m, `1M` on 4h, `1Y` on 1d; the dial listed nine ranges. | guest: candles from the v2 gateway; a star press is walled |
| Tools on engines `1329.209` and `1329.210`: a new measure replaces the last one so the chart no longer darkens (`5991f32f05`), no time tag past the newest tick or range bar (`1933c0df9f`); the zoom and scroll buttons stay off the engine's hover card (`0b746677ca`); lines drawn past the last bar stay put on a range chart (`ebe0a65d13`) | `package.json` (engine `1329.210`), `src/components/chart/ChartNavOverlay.vue`, `packages/wrun-chart-host/src/utility/chart/rows-past-run-end.leaf.ts` | [drawing tools](./drawing-tools.md) (the 2026-12-19 pass note) | live verification pending; 2026-12-19 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; the machine load was 32.9 on 10 cores and the backend unreachable | guest for the measure and the hover card; the time tag and range lines need `tick-charts` or `range-charts` |
| The held countdown says why, a layout share link opens its detail, footprint rows by tick (`f7398d136e`); a template writes every size it holds (`e896a745fb`); the range profile panel shows Follow chart set by another writer (`226535d679`) | `src/composables/chart/usePriceAxisSettings.ts`, `src/utility/layouts/layout-share-link.util.ts`, `packages/wrun-chart-host/src/utility/chart/footprint-band.util.ts`, `src/components/dialogs/SettingsTemplatesMenu.vue`, `src/composables/settings/useFrvpProfileDoor.ts` | [boot](./chart-boot-and-data-plane.md) `boot-countdown`; the rest unmapped | live verification pending; 2026-12-19 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; the machine load was 32.9 on 10 cores and the backend unreachable | guest for the countdown hint (pick `1M`); layout links need the layouts API; footprint rows and Follow chart from another writer not traced to a recipe |
| Calendar and country pages: no-time releases on their day, a printed release never named as to come, the Earnings pager reaching as far as Dividends (`25d80968f3`, `67046dbaff`, `13e710c439`); a country page's next release, importance bar titles, revised previous and tentative time (`567724c7b5`, `c87bf71ec9`, `d21e7e1f53`); a calendar press frames candles and the market events words renamed (`4ea4fb1ad8`, `ea68d44544`) | `src/components/calendar-page/CalControls.vue`, `src/utility/market-events/market-events.util.ts`, `src/components/country-page/CpWeek.vue`, `src/composables/calendars/useFrameOnChart.ts` | [panels](./right-side-panels.md) `rp-markets-pages` | live verification pending; 2026-12-19 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; the machine load was 32.9 on 10 cores and the backend unreachable | the backend's calendar and country reads; the controls on the week line draw without rows |
| The holiday hat and start-screen snow (`def98424f0`, `f8afb722e4`, no flag): from 18 to 26 December 2026 the start screen's mascot wears a hat with snow behind it, and the top bar's and market pages' mascots wear the hat | `index.html` (`om-holiday`), `src/components/common/OmMarkLoader.vue`, `src/components/GlobalNav/Navbar.vue`, `docs/features/ui/theming.md` | unmapped | live verification pending; 2026-12-19 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; the machine load was 32.9 on 10 cores and the backend unreachable | guest: load `/chart/` between 18 and 26 December 2026 and read `document.documentElement.classList` for `om-holiday`; the window reads the device clock |
| Stream and voice: a silent collab line reported in seconds (`ed255f2cd1`); a stream visit is not a share link visit (`ee01072727`); the end window when the server ended the stream (`698ca68591`); viewer counts without the host (`8ed4a1752f`); a voice call ends with its stream (`a19846ea6b`) | `src/services/collab-websocket.service.ts`, `src/utility/collab/live-rejoin.util.ts`, `src/components/collab/StreamRecapHost.vue`, `src/utility/collab/audience-count.util.ts`, `src/store/voice.ts` | [settings](./super-search-and-settings.md) (stream capsule), [voice](./voice-control.md) | live verification pending; 2026-12-19 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; the machine load was 32.9 on 10 cores and the backend unreachable | a live stream with two signed-in participants |
| Board fixes: the Board and desktop Home's message dock paint without the chart, the dock's `+` menu waits for its code and drops on Tab, a press elsewhere or Escape, a failed market poll shows its error in about 40 s, a failed apply engine keeps the queue (about 25 commits, `babe821643`, `04ea4b8474`, `b28cca0f7e`) | `src/components/academy/social/`, `src/store/social/` | [Super Search](./super-search-and-settings.md) `ss-social` | live verification pending; 2026-12-19 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; the machine load was 32.9 on 10 cores and the backend unreachable | `om-social-network` and a signed-in Board |
| A watch's feed card lists the whole stack newest first in one list, and the owner edits and removes only their own events (`b797773dd1`) | `src/components/chart/FeedEventCard.vue`, `docs/features/indicators/feeds.md` | [watch events](./feed-events.md) `events-card`, `events-owner` | live verification pending; 2026-12-19 not driven: Aside, the browser driver, reported a newer CLI and its update is the operator's call; the machine load was 32.9 on 10 cores and the backend unreachable | a local relay rig with a stack of events |
| The Screener's wrun table as a Plus row (`1a3ea7849d`, `89b92f8c8b`, behind `screener-all-markets`): Free 0 symbols per run, Plus 20, Max 50; a viewer at 0 gets `Available on Plus` with Upgrade and no wrun body, the wrun doors show a lock, and the upgrade sheet and USDC checkout open on the Screener page | `src/components/screener/ScreenerPanel.vue`, `src/composables/screener/wrunScreenerPlan.ts`, `src/components/screener/ScreenerPageDialogs.vue` | [panels](./right-side-panels.md) `rp-screener-wrun-plus` | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): the lock only: `Available on Plus`. | `{"screener-all-markets":true}` on a dev build; the unlocked body needs a Plus account |
| Screener page rows on one 40 px line with the figures beside the name, the ETF page table too (`544eb39f85`); the testers' round: multi-sector coins, Any / Yes / No pattern filters, whole share counts, a CSV cap of 10,000 rows, Arrow-key rows, no DEX 5M column (`88cc15695f`); Escape closes a screener menu wherever the focus is (`c7ee3fb6a5`) | `src/components/screener/ScreenerTable.vue`, `src/utility/screener/page-table.ts`, `src/components/etf-screener/EtfScreenerTable.vue`, `src/composables/screener/useOutsideDismiss.ts` | [panels](./right-side-panels.md) `rp-screener-page-rows` | live verification pending; 2026-12-20 not driven: Aside, the browser driver, reported a newer CLI (`2.26.1218.1125` over `2.26.1215.1717`) and its update is the operator's call, so no lane was started | guest on `/chart/screener/etfs`; the other markets need `screener-all-markets` and the backend |
| A forex or metal pair typed whole and entered before its row arrives opens that pair, not the venue remembered for its asset (`754e9e34d6`) | `src/utility/symbol-search-v2/default-venue.util.ts`, `src/utility/symbol-search-v2/enter-target.util.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-forex` | live verification pending; 2026-12-20 not driven: Aside, the browser driver, reported a newer CLI (`2.26.1218.1125` over `2.26.1215.1717`) and its update is the operator's call, so no lane was started | guest; the FX search rows need the backend |
| The Watchlist button, its Panels row and the panel's empty and error states draw a list glyph, not an eye (`e7270b7782`) | `src/constants/panels.constants.ts` (`WatchlistGlyph`), `src/components/watchlist/Watchlist.vue` | [watchlist](./watchlist.md) (How to get to it) | live verification pending; 2026-12-20 not driven: Aside, the browser driver, reported a newer CLI (`2.26.1218.1125` over `2.26.1215.1717`) and its update is the operator's call, so no lane was started | guest for the button; the panel's states sit behind the wall |
| A failed read of the account's market-data records is retried with backoff (2 s base, 300 s cap) while the page is visible and online, so a CME, OPRA or stock card no longer stays on the failure (`df74e288c6`) | `src/utility/market-data/venue-ownership.util.ts` | unmapped (no handle; the venue cards' ownership read) | live verification pending; 2026-12-20 not driven: Aside, the browser driver, reported a newer CLI (`2.26.1218.1125` over `2.26.1215.1717`) and its update is the operator's call, so no lane was started | a signed-in session and a forced 5xx on the records read |
| Engine `1329.211` (`b35a0036e4`): the footprint's Shift lens labels a row by its first tick (`6852.00`, not `6851.88`), a month chart places slots past the last bar by calendar, and a hover card keeps clear of boxes the app hands it; Replay hands it its bar, so a mark's card near the bottom opens clear of the Replay bar (`05209501ae`) | `package.json` (engine `1329.211`), `src/components/replay/ReplayOverlay.vue` (`tooltipAvoidBoxes`) | [boot](./chart-boot-and-data-plane.md) (the 2026-12-20 source note) | live verification pending; 2026-12-20 not driven: Aside, the browser driver, reported a newer CLI (`2.26.1218.1125` over `2.26.1215.1717`) and its update is the operator's call, so no lane was started | guest; the lens needs a footprint with Shift held, the card a replay with a mark under its bar |
| A held countdown row takes no click: the price axis menu's `labels-countdown` is greyed with `aria-disabled` and a press on it or the axis corner writes nothing and leaves the menu open (`933199b3e8`) | `src/composables/chart/usePriceAxisSettings.ts` (`flipUnlessHeld`), `src/components/chart/PriceAxisContextMenu.vue` | [boot](./chart-boot-and-data-plane.md) `boot-countdown` | live verification pending; 2026-12-20 not driven: Aside, the browser driver, reported a newer CLI (`2.26.1218.1125` over `2.26.1215.1717`) and its update is the operator's call, so no lane was started | guest; a `1M` chart or the last price label off |
| An alert edit opens on its stored level with every stored digit and an untouched Save keeps it; a number field left with no typing writes nothing (`3d5d27de25`) | `src/utility/alert/alert-price-tick.util.ts`, `src/components/alert/AlertCreateForm.vue`, `src/components/common/props/PropsNumberField.vue` | [panels](./right-side-panels.md) `rp-alert-fired-row` | live verification pending; 2026-12-20 not driven: Aside, the browser driver, reported a newer CLI (`2.26.1218.1125` over `2.26.1215.1717`) and its update is the operator's call, so no lane was started | a signed-in session with an alert on a low-priced market; never press Set against production |
| A no-time economy release pressed onto a daily or longer chart frames its own publisher date's candle, not the one before for a viewer east of UTC (`29013f211c`) | `src/composables/chart/useMarketEvents.ts`, `src/composables/calendars/useFrameOnChart.ts` | [panels](./right-side-panels.md) `rp-markets-pages` | live verification pending; 2026-12-20 not driven: Aside, the browser driver, reported a newer CLI (`2.26.1218.1125` over `2.26.1215.1717`) and its update is the operator's call, so no lane was started | guest in a browser zone east of UTC; Calendar rows need the backend |
| The Ownership panel's Congress tab lists by trade date, newest first (`e887d04ff6`) | `src/components/ownership/OwnershipCongress.vue` | [panels](./right-side-panels.md) `rp-ownership` | live verification pending; 2026-12-20 not driven: Aside, the browser driver, reported a newer CLI (`2.26.1218.1125` over `2.26.1215.1717`) and its update is the operator's call, so no lane was started | `{"stock-ownership":true}`, a US stock and the backend |
| A Board call's `Notify me` pill (`Notifying` once pressed, gone once graded), one named notice per graded call, and a call chart on every market through the shared route or the reader's own series (`4d1dcbe8d7`); the right column follows the feed with no scroller of its own (`5070983efa`) | `src/components/academy/social/cards/blocks/market/call/SocialCallTrackPill.vue`, `src/composables/academy/social/cards/call/social-call-bars-lane.ts`, `src/components/academy/social/page/SocialBoardShell.vue` | [Super Search](./super-search-and-settings.md) `ss-social` (The call is the post, Right column) | live verification pending; 2026-12-20 not driven: Aside, the browser driver, reported a newer CLI (`2.26.1218.1125` over `2.26.1215.1717`) and its update is the operator's call, so no lane was started | `om-social-network` and a signed-in Board with calls; the right column also shows for a guest with the flag at more than 1099 px |
| The Elliott waves' `Degree` select (nine degrees, label notation only, `Primary` by default) and the `Fill` switch on Fib Retracement and Trend-Based Fib Extension, engine `1329.212` (`8d80efd68d`) | `package.json` (engine `1329.212`), `src/components/objects/tool-prop-sections.ts` | [drawing tools](./drawing-tools.md) `dt-elliott-degree`, `dt-fib-fill` | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): `Minor` changed the labels; `Fill` off removed the bands and `Opacity`. | guest: place an Elliott Impulse Wave, open its settings, pick `Minor`; on a Fib Retracement switch `Fill` off and expect `Opacity` gone |
| The drawing toolbar's more menu ends with `Hide` (`tqb-menu-hide`), and no toolbar shows over a hidden drawing (`597d8a15a9`); a typed level equal to another row's keeps `Color each level` off (`ee4f3fcbfe`) | `src/components/chart/ToolQuickBar.vue`, `src/utility/chart/drawing-selection-actions.util.ts` | [drawing tools](./drawing-tools.md) (the more menu, `Color each level`) | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): `Hide` removed the line and its toolbar, and `Meta+z` brought it back. | guest: place a trend line, `tqb-more-btn`, `tqb-menu-hide`, then Ctrl+Z |
| The security info card redrawn: the company as its title, one row per fact with units, copy buttons with a check, a New York session line and bar (`86b4f51ab7`) | `src/components/dialogs/SecurityInfoDialog.vue` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-security-info` | live verification pending; 2026-12-21 not driven: Aside, the browser driver, reported a newer CLI (`2.26.1218.1125` over `2.26.1215.1717`) and its update is the operator's call, so no lane was started | guest: open AAPL, press `chart-security-info-btn` |
| An extended-hours stock keeps its saved candles on screen and trusted on a reload or interval switch (`bf2f6b1f7b`) | `src/services/ohlcv-cache.service.ts`, `src/utility/chart/main-cache-reserve.util.ts` | [boot](./chart-boot-and-data-plane.md) `boot-footer-session` | live verification pending; 2026-12-21 not driven: Aside, the browser driver, reported a newer CLI (`2.26.1218.1125` over `2.26.1215.1717`) and its update is the operator's call, so no lane was started | guest: AAPL on ETH, wait for candles, reload, expect no gap and no blank loader |
| A date range press lights at once and a range seen before repaints from the saved candles with no loader (`dde7698750`), landing on its newest candle, an older copy dimmed with `Updating` (`553d1209ff`) | `src/components/footer/FooterDateRangeShortcuts.vue`, `src/composables/chart/useDateRanges.ts` | [boot](./chart-boot-and-data-plane.md) `boot-date-ranges` | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): `aria-pressed` followed each press; the no-loader repaint was not timed. | guest: press `footer-date-range-btn[data-range="1M"]`, read `aria-pressed` at once, then `1Y` and `1M` again |
| Replay's hover cards read the Replay bar's box on each card, so they stay clear after the bar moves with its pane (`a05e318a56`) | `src/components/replay/ReplayOverlay.vue` | [boot](./chart-boot-and-data-plane.md) (the 2026-12-21 source note) | live verification pending; 2026-12-21 not driven: Aside, the browser driver, reported a newer CLI (`2.26.1218.1125` over `2.26.1215.1717`) and its update is the operator's call, so no lane was started | guest Replay stops at the sign-in wall; a signed-in session with Replay |
| Impossible Screener figures draw `—` in the table, heatmap and CSV (`5f7282683d`); Memecoins prices name their quote token and the Cryptocurrencies table lists no stock tickers (`94fbb87bd2`) | `src/utility/screener/format.ts`, `src/utility/screener/sources/dex.source.ts`, `src/utility/screener/sources/coins.source.ts` | [panels](./right-side-panels.md) `rp-etf` | live verification pending; 2026-12-21 not driven: Aside, the browser driver, reported a newer CLI (`2.26.1218.1125` over `2.26.1215.1717`) and its update is the operator's call, so no lane was started | `{"screener-all-markets":true}` and the gateway; open `screener-market-dex-btn` and expect a Price cell ending in ` SOL` |
| Ownership: the hover card of a mark at a shared spot lists every mark there, and a Congress card reads `Filed <day>, N days later` or `Last filed <day>, …` (`730f4b0100`) | `src/composables/chart/useMarketEvents.ts`, `src/utility/ownership/congress-marks.ts` | [panels](./right-side-panels.md) `rp-ownership` | live verification pending; 2026-12-21 not driven: Aside, the browser driver, reported a newer CLI (`2.26.1218.1125` over `2.26.1215.1717`) and its update is the operator's call, so no lane was started | `{"stock-ownership":true}`, a US stock with a Congress mark on an earnings candle, the backend |
| Portfolio: a direct open shows the skeleton until accounts answer, day boxes read cents under $100 and whole dollars above, and the weekday Breakdown always lists seven days (`291e92806d`) | `src/pages/portfolio/PortfolioPage.vue`, `src/composables/portfolio/usePortfolioAccountSources.ts`, `src/utility/portfolio/portfolio-format.util.ts` | [panels](./right-side-panels.md) `rp-portfolio` | live verification pending; 2026-12-21 not driven: Aside, the browser driver, reported a newer CLI (`2.26.1218.1125` over `2.26.1215.1717`) and its update is the operator's call, so no lane was started | `{"portfolio-page":true}` and a paper account with closed trades |
| An alert form's rule summary prints its level the way the saved row does, by the market's own digits (`f3928324d9`) | `src/utility/alert/format.util.ts`, `src/components/alert/AlertCreateForm.vue` | [panels](./right-side-panels.md) `rp-alert-fired-row` | live verification pending; 2026-12-21 not driven: Aside, the browser driver, reported a newer CLI (`2.26.1218.1125` over `2.26.1215.1717`) and its update is the operator's call, so no lane was started | a signed-in session on a low-priced market; read `alert-create-condition-summary`, never press Set against production |
| The order book's grouping memory saves a broker symbol with a dot under a key the gateway accepts, so the workspace keeps saving (`da51ded45e`) | `src/utility/chart/dom-grouping.util.ts`, `src/components/orderbook/OrderbookDOM.vue` | unmapped (no visible change beyond saves that succeed) | live verification pending; 2026-12-21 not driven: Aside, the browser driver, reported a newer CLI (`2.26.1218.1125` over `2.26.1215.1717`) and its update is the operator's call, so no lane was started | a venue with a dotted symbol; its one known case, cTrader's `DXY.cash`, left with cTrader (`69b4a850d9`), so there may be nothing left to drive |
| A footprint saved on a smaller interval re-derives its session, so it keeps per-bar profiles with no POC, VAH or VAL labels (`2e082d96e9`) | `src/utility/chart/footprint-derived-keys.util.ts`, `src/utility/chart/settings-save-stamps.util.ts` | [indicators](./indicators.md) (the 2026-12-21 source note) | live verification pending; 2026-12-21 not driven: Aside, the browser driver, reported a newer CLI (`2.26.1218.1125` over `2.26.1215.1717`) and its update is the operator's call, so no lane was started | guest: add Volume Footprint on 1h, switch to 1m, open its settings, Save |
| An article's cards draw in one frame through the Board's card blocks (`a1b305f9da`), and the block menu chooses every card on a page inside the menu (`124e2c98c0`) | `src/components/academy/social/articles/blocks/ArticleCardSlot.vue`, `src/components/academy/social/articles/blocks/ArticleSlashMenu.vue` | [Super Search](./super-search-and-settings.md) `ss-social` (Articles) | live verification pending; 2026-12-21 not driven: Aside, the browser driver, reported a newer CLI (`2.26.1218.1125` over `2.26.1215.1717`) and its update is the operator's call, so no lane was started | a signed-in session with `om-social-network`, the article editor; `/` then `article-slash-card-watchlist` |
| The clan trades sheet keeps a shared account's row, `Not connected`, while its broker is not connected (`d05498c61e`) | `src/components/academy/social/trades/sheet/ClanTradeSheet.vue` | [Super Search](./super-search-and-settings.md) `ss-social` (Clan trades) | live verification pending; 2026-12-21 not driven: Aside, the browser driver, reported a newer CLI (`2.26.1218.1125` over `2.26.1215.1717`) and its update is the operator's call, so no lane was started | a signed-in clan member with a NinjaTrader share, then NinjaTrader disconnected |
| A feed pane keeps its history on the device and paints it first, reading only the tail (`d83775f995`) | `src/services/feed-history-cache.service.ts`, `src/indicators/controls/feed/feed-session-core.ts` | [feed views](./feed-views-and-candles.md) `feed-history-kept` | live verification pending; 2026-12-21 not driven: Aside, the browser driver, reported a newer CLI (`2.26.1218.1125` over `2.26.1215.1717`) and its update is the operator's call, so no lane was started | `{"feeds":true}`, a relay feed with history; reload the chart |
| A feed shows its on-time record, its source notice and a Report button in the Indicators dialog (`db3b3ede03`), on the feed's own page since `d501e0be2c` | `src/components/dialogs/indicator-dialog-v2/IndicatorDetailPanel.vue`, `src/components/dialogs/indicator-dialog-v2/FeedReportDialog.vue` | [feed views](./feed-views-and-candles.md) `feed-record` | live verification pending; 2026-12-21 not driven: Aside, the browser driver, reported a newer CLI (`2.26.1218.1125` over `2.26.1215.1717`) and its update is the operator's call, so no lane was started | `{"feeds":true}` and the relay's record; Send files a real report |
| A chart capture that fails on a foreign abort toasts `Failed to take screenshot` and closes the dialog (`95397b1cc0`); the picture is handed out through a plain canvas context (`d1b84679ea`) | `src/components/dialogs/ScreenshotDialog.vue`, `src/utility/screenshot/capture-cancel.leaf.ts` | [Super Search](./super-search-and-settings.md) (the 2026-12-21 source note) | live verification pending; 2026-12-21 not driven: Aside, the browser driver, reported a newer CLI (`2.26.1218.1125` over `2.26.1215.1717`) and its update is the operator's call, so no lane was started | a signed-in session (a guest's camera is walled); the failure cannot be raised by hand |
| The plans door in the top bar, the dialog it opens (also behind the footer's Free chip; a menu until `41ad78a27b`) and the `/pricing` address (`ae883e3e11`, `cdc5f46082`) | `src/components/GlobalNav/NavPlansDoor.vue`, `src/components/dialogs/PlansDialog.vue` | [Super Search](./super-search-and-settings.md) `plans-page` | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): `/chart/pricing` landed on `/pricing` with its plans; the door was absent and the Free chip opened nothing. | a guest token or a free account for `nav-plans-door`; do not start a checkout |
| The top bar and footer hold their late buttons' seats on a reload (`7cf8c603d2`, `435b390d63`) | `src/utility/boot/bar-seat.util.ts` | [boot](./chart-boot-and-data-plane.md) `boot-bar-seats` | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): partial: the seats were stored and none stayed held after a reload; first-frame positions not compared. | guest: reload twice at one width |
| Pushed chart items draw only on their own market and a removed backtest stays removed (`2288584ac9`) | `src/components/strategy-tester/StrategyTesterPanel.vue` | [boot](./chart-boot-and-data-plane.md) `boot-pushed-items` | live verification pending; 2026-12-22 not driven: Aside, the browser driver, reported a newer CLI (`2.26.1220.1820` over `2.26.1215.1717`) and its update is the operator's call, so no lane was started | an agent or `om` push to the lane's session |
| A stock listing on Trades keeps its tape across a reload (`1a2ea8cba7`) | `src/components/chart/StockFeedChip.vue` | [boot](./chart-boot-and-data-plane.md) `boot-tape-reload` | live verification pending; 2026-12-22 not driven: Aside, the browser driver, reported a newer CLI (`2.26.1220.1820` over `2.26.1215.1717`) and its update is the operator's call, so no lane was started | a built site; a dev lane does not show the old fault |
| A regular-hours stock drops saved rows of other sessions (`f77b726b42`) and stops live candles at an early close (`d8d7169d67`) | `src/services/ohlcv-cache.service.ts` | [boot](./chart-boot-and-data-plane.md) `boot-footer-session`, `boot-nyse-holiday` | live verification pending; 2026-12-22 not driven: Aside, the browser driver, reported a newer CLI (`2.26.1220.1820` over `2.26.1215.1717`) and its update is the operator's call, so no lane was started | an NYSE early-close day |
| `Escape` clears a finished measure, engine `1329.213` (`5eedd0c164`) | `package.json` (engine `1329.213`) | [drawing tools](./drawing-tools.md) `dt-measure-escape` | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): `Escape` removed a two-click measure and the chart undimmed. | guest: measure with two clicks, press Escape |
| Settings list only what applies: Aggregated CVD anchors, Margin Rates VIP levels, ETF Premium Rate's Asset, Sector Volume's exchanges (`5222566c4f`, `dd5e63e520`, `685c5147ec`, `265fe2a164`, `4ed7d2908a`) | `src/indicators/controls/margin-rates/MarginRatesSettings.vue`, `src/indicators/controls/sector-volume/SectorVolumeSettings.vue` | [indicators](./indicators.md) `ind-settings-only-what-applies` | live verification pending; 2026-12-22 not driven: Aside, the browser driver, reported a newer CLI (`2.26.1220.1820` over `2.26.1215.1717`) and its update is the operator's call, so no lane was started | a seeded catalog; add each one and open its settings |
| Both add-alert menus list Indicators that cannot take an alert, disabled, with the reason; since `38c204fabe` an unpublished script is listed too (`32e80f0a78`) | `src/components/alert/AddAlertMenu.vue`, `src/utility/chart/alert-menu-indicators.util.ts` | [panels](./right-side-panels.md) `rp-alerts` | live verification pending; 2026-12-22 not driven: Aside, the browser driver, reported a newer CLI (`2.26.1220.1820` over `2.26.1215.1717`) and its update is the operator's call, so no lane was started | a wrun Indicator that alerts refuse on the chart |
| The Screener's watchlist limit and symbol search (`38b24349f1`) | `src/components/screener/ScreenerWatchlistMenu.vue`, `src/components/screener/ScreenerFilters.vue` | [panels](./right-side-panels.md) `rp-screener-watchlist` | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): the sign-in line `Sign in to use your watchlists.`, and `HYPE` found on cex. | a list needs a signed-in session and a backend that serves the limit |
| The Screener page's row selection, row menu and column drag (`38b24349f1`) | `src/components/screener/ScreenerRowMenu.vue`, `src/components/screener/ScreenerTable.vue` | [panels](./right-side-panels.md) `rp-screener-row-menu` | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): two rows selected and the row menu's `Open chart`; the column drag not driven. | `{"screener-all-markets":true}` and the backend |
| The Screener's More tools: Undo, Redo, Refresh now, Rename, Duplicate, Copy link, Save results as a watchlist (`38b24349f1`) | `src/components/screener/ScreenerScreenMenu.vue` | [panels](./right-side-panels.md) `rp-screener-more` | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): Undo put a sort back; the other tools not driven. | `{"screener-all-markets":true}` and the backend; saving needs a signed-in session |
| The wrun Screener scan with inputs, output filters, alert columns and intervals to 1M (`38b24349f1`) | `src/components/screener/ScreenerWrunInputs.vue`, `src/components/screener/ScreenerWrunPickers.vue` | [panels](./right-side-panels.md) `rp-screener-wrun-scan` | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): not reached: the market shows `Available on Plus`. | the flag, a Plus account and a watchlist |
| The Screeners launch window, release 4.68.0 (`2402b0f061`) | `src/components/banners/ScreenersLaunchHero.vue`, `src/utility/screener/screeners-launch.util.ts` | [panels](./right-side-panels.md) `rp-screeners-launch` | live verification pending; 2026-12-22 not driven: Aside, the browser driver, reported a newer CLI (`2.26.1220.1820` over `2.26.1215.1717`) and its update is the operator's call, so no lane was started | the flag; the window opens only from `Watch` on 4.68.0 in Settings > Release notes |
| A bond chart's Yield and Price switch, benchmark marks, prices on search rows and the `US10` short name (`8c87591f85`, `c99bdf29cf`, `d8a111cb15`) | `src/components/TickerBar/TBBondValueSwitch.vue`, `src/components/chart/BondBenchmarkLane.vue` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-bond-price` | live verification pending; 2026-12-22 not driven: Aside, the browser driver, reported a newer CLI (`2.26.1220.1820` over `2.26.1215.1717`) and its update is the operator's call, so no lane was started | `{"bonds-otc":true}` and a signed-in lane whose flags fetch answers |
| Security info for a bond with a price (`e976b2f033`) | `src/components/dialogs/BondSecurityFacts.vue` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-security-info` | live verification pending; 2026-12-22 not driven: Aside, the browser driver, reported a newer CLI (`2.26.1220.1820` over `2.26.1215.1717`) and its update is the operator's call, so no lane was started | as the bond row above; press `chart-security-info-btn` |
| The feeds catalogue in the Indicators dialog and three Super Search rows (`d501e0be2c`) | `src/components/dialogs/indicator-dialog-v2/feed-catalogue/FeedCatalogueSide.vue`, `src/composables/superSearch/providers/feedCommands.ts` | [feed views](./feed-views-and-candles.md) `feed-catalogue` | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): the Feeds side, its five orders, `No feeds here yet.` and the `Follow feeds` wall; the Super Search rows not driven. | a dev lane (the `feeds` flag is forced on) and the registry |
| A feed's page with ranges, Follow, record and arrival, and its one-press alert (`d501e0be2c`) | `src/components/dialogs/indicator-dialog-v2/feed-page/FeedPage.vue`, `src/components/dialogs/indicator-dialog-v2/feed-page/FeedAlertCard.vue` | [feed views](./feed-views-and-candles.md) `feed-page`, `feed-alert` | live verification pending; 2026-12-22 not driven: Aside, the browser driver, reported a newer CLI (`2.26.1220.1820` over `2.26.1215.1717`) and its update is the operator's call, so no lane was started | the registry; the alert needs a signed-in session |
| Selling a feed: the wizard's agreement, readers and data doors, the Seller hub's feeds and earnings, creator notices (`d501e0be2c`) | `src/components/dialogs/sellWizard/doors/FeedDoors.vue`, `src/components/marketplace/sellerHub/feeds/SellerHubFeeds.vue` | [feed views](./feed-views-and-candles.md) `feed-sell` | live verification pending; 2026-12-22 not driven: Aside, the browser driver, reported a newer CLI (`2.26.1220.1820` over `2.26.1215.1717`) and its update is the operator's call, so no lane was started | a signed-in seller account; publishing is public, so a check stops before it |
| The Screener's Chart view: a screen's results as cards with a 1 day line and a sort band (`72172c934b`) | `src/components/screener/ScreenerCards.vue`, `src/components/screener/ScreenerSortBand.vue` | [panels](./right-side-panels.md) `rp-screener-chart` | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): coins cards drew and sorted by `Chg 24h` | `{"screener-all-markets":true}` on a dev build |
| The shorter left rail: Emoji in the Text group and a Drawing options menu (`ea00ce5ff0`) | `src/components/toolsSidebar/ToolsSidebar.vue` | [drawing tools](./drawing-tools.md) (Driving, the rail order) | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): the new order, the menu and three flyouts | none |
| Market, Volume and Liquidity stats as tabs of one panel (`ea00ce5ff0`) | `src/components/tradingVolume/StatsPanel.vue` | [panels](./right-side-panels.md) `rp-stats-tabs` | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): all three tabs | none |
| Shorter axis menus: `Sessions` and `Labels and lines` (`ea00ce5ff0`) | `src/components/chart/TimeAxisContextMenu.vue`, `src/components/chart/PriceAxisContextMenu.vue` | [boot](./chart-boot-and-data-plane.md) `boot-axis-menu-held` | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): both submenus | none |
| A mouse wheel over a control on the chart zooms the chart (`71aea2b1df`) | `src/utility/chart/wheel-plot-chrome.util.ts` | [boot](./chart-boot-and-data-plane.md) `boot-wheel-card` | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): synthetic wheels on `chart-nav-zoom-in` | a trusted wheel not driven |
| A date range draws at most 450 candles and gives the earlier zoom back (`7290859ff1`) | `src/utility/chart/date-range.util.ts`, `src/utility/chart/interval-view.util.ts` | [boot](./chart-boot-and-data-plane.md) `boot-date-ranges` | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): the cap; the zoom handed back is source only | guest: zoom, press `1M`, then change the interval |
| A range or tick chart returns after a reload from the device, on the view it was left with (`bfc95dcc6f`, `97c8e3e70c`) | `src/services/cache/built-bars-cache.service.ts`, `src/utility/chart/built-bars-landing.util.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `int-range-charts` | live verification pending; source, 2026-12-23 | both flags and a session that keeps its interval |
| A reload right after a change opens on that change (`be62323078`) | `src/services/workspace-outbox.service.ts` | unmapped | live verification pending; source, 2026-12-23 | a signed-in session |
| The PM Signal door in Super Search | `src/composables/superSearch/providers/pmSignal.ts` | [Super Search](./super-search-and-settings.md) (palette rows) | 2026-12-23, `be62323078`, a no-session lane through agent-browser (backend unreachable): the row only, not pressed | none |
| A Price view for bonds with their own stored price and 78 government-published yields, and prices for Greece and Thailand (`1923d28fa3`, `414ef29f5b`, `e7c8e1ec87`, `74706be544`) | `src/components/TickerBar/TBBondValueSwitch.vue` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-bond-price` | live verification pending; source, 2026-12-23; the search listed no bond row on this lane | `bonds-otc`, signed in |
| Every clan has an open Lobby, and Invite only no longer hides a clan (`74a36594e2`) | `src/components/academy/social/clans/page/SocialClanPoster.vue` | [om page](./om-guest-page.md) `omg-clan` | live verification pending; source, 2026-12-23 | a public clan read from the API |
| Share an Indicator or layout with a clan from the share sheet, and use a shared one in one press (`37bebfeba8`, `b150f1ec07`, `efc76bc7ad`) | `src/components/sharing/share-sheet/ShareClans.vue`, `src/components/academy/social/cards/try/SocialCardTryBar.vue` | unmapped (`share-sheet-clans`, `social-cards-try-bar`) | live verification pending; source, 2026-12-23 | a signed-in clan member with `om-social-network` |
| Board posts read in one order on phones and narrow columns, a reply showing what it answers (`5d5325d8c5`); Cancel drops a picture still uploading (`8f895ecad4`) | `src/components/academy/social/composer/SocialAnswered.vue` | unmapped (`social-composer-answered`) | live verification pending; source, 2026-12-23 | signed in with `om-social-network` |
| The Screener's crypto change follows the account's change window (`a1d387518e`) | `src/composables/screener/useScreener.ts`, `src/constants/screener/coins.market.ts` | [watchlist](./watchlist.md) `wl-crypto-change` | live verification pending; source, 2026-12-23 | pick `UTC day`, then read the coins table heading |
| Add OpenMarket to ChatGPT (`f4c603b92c`); since `5b87f8ca73` ChatGPT is its own choice in Connect your AI | `src/components/dialogs/ConnectAgentDialog.vue` | [Super Search](./super-search-and-settings.md) `connect-ai-window` | live verification pending; source, 2026-12-29 | signed in; pressing it leaves for an outside account |
| A pasted chart link shows its chart (`e05df2d32b`) | `src/services/chart-link-picture.service.ts` | unmapped | live verification pending; source, 2026-12-23 | an outside app that reads the link preview |
| A payer who still owes the market data subscriber form is told so (`d6497b4a91`) | `src/utility/market-data/owed-step-words.util.ts` | unmapped | live verification pending; source, 2026-12-23 | a paid account that owes the form |
| A change made before a person's other tabs reconnect reaches them (`770e65c591`) | `src/collab-sync/own-tabs-held-changes.ts` | unmapped | live verification pending; source, 2026-12-23 | a signed-in session in two tabs |
| The session line on a US stock sits on the market open in every time zone (`d14acba92f`) | `src/composables/chart/useSessionBreaks.ts` | unmapped | live verification pending; source, 2026-12-23 | a stock chart at a non-New York time zone |
| The 24 hour change is the same at every bar size on markets that close (`b7b51dc1b2`), and the ticker price holds its width (`6cb9d4c75f`) | `src/utility/markets/day-before-value.util.ts`, `src/components/TickerBar/TBMarketStats.vue` | unmapped | live verification pending; source, 2026-12-23 | guest: AAPL at 1h, then 1d, with the same change |
| A CME candle at 1D and longer closes on settlement, with a `SET` button in the footer (`21ad123169`) | `src/components/footer/FooterChartSessionFace.vue`, `packages/wrun-chart-host/src/utility/chart/settlement-close.leaf.ts` | [boot](./chart-boot-and-data-plane.md) `boot-settlement-close` | live verification pending; source, 2026-12-24 | a CME chart at 1D; the guest snapshot may be enough |
| The footer's session words stand in the bar's open space (`0eb6a77d3a`) | `src/components/footer/Footer.vue` | [boot](./chart-boot-and-data-plane.md) `boot-footer-open-space` | live verification pending; source, 2026-12-24 | guest |
| The top bar starts from the last price it showed, and a number on its way is a soft bar (`e52405104f`, `8ce66b4624`) | `src/components/TickerBar/TBMarketStats.vue` | [boot](./chart-boot-and-data-plane.md) `boot-stat-wait` | live verification pending; source, 2026-12-24 | guest |
| A closed swap names its reopening (`0027e1963e`) | `src/utility/chart/market-status.util.ts` | [boot](./chart-boot-and-data-plane.md) `boot-swap-reopen` | live verification pending; source, 2026-12-24 | a Variational swap while its market is shut |
| A chart keeps its zoom while history loads and through a quick coin and interval change (`31e93367c6`, `d55e0775cc`) | `src/utility/chart/interval-view.util.ts` | [boot](./chart-boot-and-data-plane.md) `boot-zoom-kept` | live verification pending; source, 2026-12-24 | guest |
| The dot that follows the pointer on a line chart can be switched off (`9404c0acf7`) | `src/components/dialogs/MainChartSettingsComponent.vue` | [boot](./chart-boot-and-data-plane.md) `boot-line-cursor-dot` | live verification pending; source, 2026-12-24 | guest, chart type Line |
| `Add alert on` lists every indicator and says why one takes no alert (`d46c7a509c`) | `src/components/chart/ChartContextMenu.vue` | [panels](./right-side-panels.md) `rp-add-alert-on` | live verification pending; source, 2026-12-24 | guest, with an indicator that can alert |
| One close X in every dock panel head (`f5e36a8626`) | `src/components/panels/PanelCloseButton.vue` | [panels](./right-side-panels.md) `rp-close-x` | live verification pending; source, 2026-12-24 | guest |
| An order that only reduces a position goes without the kept stop and target, and nothing is sent before positions are read (`7f13ca7494`, `4a73ee1809`) | `src/components/hyperliquid/trade/HLTradeTicketPanel.vue` | [panels](./right-side-panels.md) `rp-ticket-exits` | live verification pending; source, 2026-12-24 | a connected trading account; never send a real order |
| 24 hour volume on back-adjusted CME charts, and `unavailable` on token-priced pools (`7d97a00f15`, `07e301bff7`) | `src/composables/markets/useMarketStatsData.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `tb-volume-24h` | live verification pending; source, 2026-12-24 | a CME chart with `B-ADJ`, and an on-chain pool |
| Post to Discord from the share dialog, the screenshot dialog, the layout menus and Super Search (`754f2671d2`) | `src/components/dialogs/share/PostToChat.vue` | [Super Search](./super-search-and-settings.md) `share-discord` | live verification pending; source, 2026-12-24 | signed in with `integrations` on (since `d2f0f11d71`), a saved chart, and a test channel |
| Connect Discord for the bot at `/connect/discord` (`754f2671d2`) | `src/pages/connect/discord.page.vue` | [Super Search](./super-search-and-settings.md) `connect-discord` | live verification pending; source, 2026-12-24 | signed out: the hop to sign-in; signed in: a Discord account |
| A guest on a profile link gets the sign-in card over the chart and returns to the profile (`30c3cc0638`) | `src/utility/auth/guest-return.util.ts` | [Super Search](./super-search-and-settings.md) `guest-profile-link` | live verification pending; source, 2026-12-24 | signed out |
| Clan rooms, Library and Remove clan; Board post words, reply box, article foot and new-tab presses (`b3419a5439`, `795485cb74`, `5975771915`, `c2b34df209`, `70046ff3f7`, `aab6b3b01b`, `b035b71a12`) | `src/components/academy/social/clans/board/head/SocialClanNav.vue`, `src/components/academy/social/clans/board/centre/SocialClanRoomFrame.vue` | [Super Search](./super-search-and-settings.md) `ss-social` | live verification pending; source, 2026-12-24 | signed in, `om-social-network`, a clan member |
| A clan link says when clans are not open to the account, and works typed in capitals (`a99bd5d126`, `36e2e3222d`) | `src/pages/ClanGuestPage.vue`, `src/router/clan-guest-routes.ts` | [om page](./om-guest-page.md) `omg-clan-beta`, `omg-clan-case` | live verification pending; source, 2026-12-24 | signed out for the capitals; signed in without the flag for the words |
| An indicator on screen waits at most 5 s for hidden history (`f8c62fa04d`), and a private layout can hold an indicator only some can use (`b234bd4594`) | `src/components/dialogs/LayoutPublishDialog.vue` | [indicators](./indicators.md) `ind-history-wait`, `ind-private-layout` | live verification pending; source, 2026-12-24 | signed in for the layout; a slow history read for the wait |
| An unsaved script the user hid stays hidden (`acc2cee0da`) | `src/utility/chart/draft-overlay-hide.leaf.ts` | [script editor](./script-editor-and-kscript.md) `ks-draft-hidden` | live verification pending; source, 2026-12-24 | signed in |
| Two tabs on one layout: a size picked just before a reload survives, and an empty style setting no longer redraws the other tab (`6db85b2efe`, `427539d0ae`); a stored language the website lacks is kept (`0756b0b13c`) | `src/store/user.ts` | unmapped | live verification pending; source, 2026-12-24 | a signed-in session in two tabs; an account with such a language |
| A chart link's picture covers forex and free-feed stocks, never licensed data (`fd203f5d63`) | `src/utility/sharing/public-picture-venues.util.ts` | unmapped | live verification pending; source, 2026-12-24 | signed in, own chart, and an outside app that reads the link preview |
| Make a dashboard: a layout that opens as a page of widgets, from the tab bar's `+` menu (`workspace-new-tab-menu-dashboard`) or Super Search `New dashboard`; it has no route; since `8dcdffd9e9` it is behind the `wrun-dashboards` flag, and with the flag off there is no `+` menu item, no Super Search row and no page (`isDashboardsEnabled`) (`fb4999bb2f`) | `src/dashboards/dashboards-flag.ts`, `src/dashboards/create-dashboard.ts`, `src/components/GlobalNav/workspace-tabs/WorkspaceNewTabMenu.vue` | unmapped | live verification pending; source, 2026-12-26 | the `wrun-dashboards` flag (on by itself on a dev lane and the internal site); signed in with a verified email, on a computer, one free tab; delete the test layout after. Signed out on a dev lane the Super Search row should raise the sign-in card; with `{"wrun-dashboards":false}` in `kiyo.flag-overrides` and a reload the row should be gone |
| Start a dashboard from a ready page, a sentence Kata plans, a pasted page or nothing (`dashboard-start-field`, `dashboard-plan-build-btn`; `fb4999bb2f`) | `src/components/dashboards/start/DashboardStart.vue` | unmapped | live verification pending; source, 2026-12-26 | the `wrun-dashboards` flag (on by itself on a dev lane and the internal site); signed in with a verified email, on a computer, one free tab; delete the test layout after; a Kata plan spends credits |
| Add, move, set up and undo widgets, and find own or published Indicators by name (`dashboard-add-btn`, `dashboard-add-search`, `dashboard-widget-menu-btn`, `dashboard-undo-btn`; `fb4999bb2f`, `229a7e3c4a`) | `src/components/dashboards/page/AddWidgetMenu.vue`, `src/components/dashboards/page/WidgetSettings.vue` | unmapped | live verification pending; source, 2026-12-26 | the `wrun-dashboards` flag (on by itself on a dev lane and the internal site); signed in with a verified email, on a computer, one free tab; delete the test layout after |
| A dashboard draws the plan's number of widgets for its owner (6, 20 on Plus, 40 on Max) and all of them for a visitor; each widget says when it is loading, failed or not allowed (`dashboard-widget-state`) | `packages/wrun-chart-host/src/constants/feature-limits.constants.ts` (`widgetsPerDashboard`), `src/components/dashboards/page/WidgetState.vue` | unmapped | live verification pending; source, 2026-12-26 | the `wrun-dashboards` flag (on by itself on a dev lane and the internal site); signed in with a verified email, on a computer, one free tab; delete the test layout after; a free account for the limit |
| Restyle a dashboard, edit it as code, paste a page over it and put an earlier version back (`dashboard-style-btn`, `dashboard-more-btn`, `dashboard-code-editor`, `dashboard-paste-replace-btn`, `dashboard-version-btn`; `fb4999bb2f`, `2aa25dc854`) | `src/components/dashboards/page/StylePanel.vue`, `src/components/dashboards/code/DashboardCode.vue` | unmapped | live verification pending; source, 2026-12-26 | the `wrun-dashboards` flag (on by itself on a dev lane and the internal site); signed in with a verified email, on a computer, one free tab; delete the test layout after |
| Share a dashboard by link; a visitor reads it, can open the chart under it and come back (`dashboard-return-btn`), and `Make a copy` (`dashboard-copy-btn`) asks a guest to sign in (`fb4999bb2f`) | `src/components/dialogs/ShareWorkspaceDialog.vue`, `src/dashboards/copy-dashboard.ts`, `src/components/dashboards/shell/DashboardBackCapsule.vue` | unmapped | live verification pending; source, 2026-12-25 | a dashboard link made by a signed-in account; then signed out on a dev lane: `dashboard-page` and `dashboard-copy-btn`, with no `dashboard-add-btn`. Where the flag is off (a signed-out visitor on the public site), only the chart under the page shows (`src/dashboards/use-dashboard-front.ts`, source 2026-12-26) |
| The weekly roundup, release 4.69.0, and its notice card at boot (`9c8bdac054`, `024bdfdc32`) | `src/components/releaseNotes/WeeklyRoundup.vue`, `src/components/releaseNotes/ReleaseNoticeCard.vue` | [Super Search](./super-search-and-settings.md) `set-weekly-roundup` | live verification pending; source, 2026-12-25 | signed out through `?whatsnew=latest`; the card needs an account older than a week |
| Integrations: one door in the Products menu, search and Connections (`60dfadd485`) | `src/utility/integrations/integrations.util.ts`, `src/pages/settings/Connections.vue` | [Super Search](./super-search-and-settings.md) `integrations-door` | live verification pending; source, 2026-12-25 | `integrations` by override; signed out for the menu row |
| The CME Non-Professional contract form and its receipt (`beabfbcd5e`) | `src/components/dialogs/market-data/MarketDataContractForm.vue` | [Super Search](./super-search-and-settings.md) `cme-contract-form` | live verification pending; source, 2026-12-25 | a test account in the CME flow; never confirm |
| Clans and the Board: calls that settle, readable call charts, trades closed today, offered seats, cancelled invites, live clan pages, no People audience (`50e1c41cf8`, `9262a0e8e3`, `9ced881cf6`, `69147d6849`, `06b51d3f45`, `3850bdab89`) | `src/components/academy/social/trades/panel/ClanTradesClosed.vue`, `src/components/academy/social/clans/page/clan-way.ts` | [Super Search](./super-search-and-settings.md) `ss-social-1225` | live verification pending; source, 2026-12-25 | two signed-in accounts with `om-social-network`, one clan |
| A clan's picked paid Indicator on its public page, and another account from the beta line (`510d68c7c3`, `a22a7a5778`) | `src/components/academy/social/clans/about/SocialClanPickedAdd.vue`, `src/pages/ClanGuestPage.vue` | [om page](./om-guest-page.md) `omg-clan-picked`, `omg-clan-beta` | live verification pending; source, 2026-12-25 | a reachable backend and a clan that picked one |
| Creator feeds home at `/console/feeds` (`b6d92ae3ea`) | `src/pages/console/ConsoleFeeds.vue` | [feeds](./feed-views-and-candles.md) `feed-creator-home` | live verification pending; source, 2026-12-25 | signed in with `feeds` on, an account that owns a feed |
| Creator plan feed counts, feeds closed to an account, a full live audience and a tab over the limit (`a4e22c64e8`, `c184307252`, `394ed0efdc`, `c3245c4fd8`) | `src/utility/chart/feed-status.util.ts`, `src/services/feed-stream.service.ts` | [feeds](./feed-views-and-candles.md) `feed-limits` | live verification pending; source, 2026-12-25 | a relay rig; an account that may not create feeds |
| An Indicator is charged only for the data feeds it has switched on, shown in its settings and under Run in the editor (`677581cb0c`, `3d109a2ac1`, `4c4ebbe65f`) | `src/indicators/controls/technical-script/inputs/WrunFeedMark.vue`, `src/components/scriptEditor/shell/EditorFeedRow.vue` | [indicators](./indicators.md) `ind-feed-slots`, [script editor](./script-editor-and-kscript.md) `ks-feed-row` | live verification pending; source, 2026-12-25 | an Indicator with a feed behind a switch; signed in for the editor |
| Script settings on one line, and sections that leave with their switch (`c6181b9add`) | `src/indicators/controls/technical-script/inputs/WrunLayoutPanel.vue` | [indicators](./indicators.md) `ind-settings-rows` | live verification pending; source, 2026-12-25 | signed out on a dev lane with `?wrunDev=1` |
| Feedback, reports and public labels on a community Indicator, and private stats for its author (`86ccec308c`) | `src/components/dialogs/indicator-dialog-v2/IndicatorDetailPanel.vue`, `src/components/dialogs/indicator-dialog-v2/author/IndicatorAuthorScreens.vue` | [indicators](./indicators.md) `ind-feedback`, `ind-author-stats` | live verification pending; source, 2026-12-25 | the registry; an author with a published Indicator; never send a report |
| An AI agent writes an Indicator on the open chart (`9859977279`) | `src/components/scriptEditor/shell/AgentDraftRow.vue`, `src/agent-bridge/indicator-draft/handle-indicator-request.ts` | [script editor](./script-editor-and-kscript.md) `ks-agent-draft` | live verification pending; source, 2026-12-25 | signed in, a connected agent |
| What a script can read: the economic calendar, and one coin's volume profile over every major exchange (`f71629e360`, `1c9c4818ec`; from the commit messages) | `packages/wrun-chart-host/src/utility/wrun/wrun-calendar.util.ts`, `packages/wrun-chart-host/src/utility/wrun/wrun-volume-profile-lane.util.ts` | unmapped | live verification pending; source, 2026-12-25 | a script that declares the feed; no dev fixture was found |
| A US stock's 24 hour volume in the top bar (`371f27bd35`) | `src/components/TickerBar/TBMarketStats.vue` | [symbol search](./symbol-search-and-ticker-bar.md) `tb-stock-volume` | live verification pending; source, 2026-12-25 | guest |
| The Screener keeps its last numbers and says when a list stops updating; undo anywhere on its page (`5bfd1c9833`, `a22a7a5778`) | `src/components/screener/ScreenerBody.vue`, `src/utility/screener/kept-cells.ts` | [panels](./right-side-panels.md) `rp-screener-stale`, `rp-screener-undo-page` | live verification pending; source, 2026-12-25 | `screener-all-markets` by override; signed out |
| Trade and share a Hyperliquid wallet's sub-accounts (`593ab5cd88`) | `src/components/hyperliquid/account-panel/parts/HLAccountPanelHeader.vue` | [panels](./right-side-panels.md) `rp-hl-sub-accounts` | live verification pending; source, 2026-12-25 | a wallet with sub-accounts; never place an order |
| A paper position settles when its futures contract expires (`489d0eea02`) | `src/components/hyperliquid/account-panel/HLPositionsTab.vue` | [panels](./right-side-panels.md) `rp-paper-expiry` | live verification pending; source, 2026-12-25 | a paper position held past an expiry |
| A strategy's trades go to your own bot by webhook (`4ca1c17647`) | `src/utility/alert/alert-message-template.util.ts` | [panels](./right-side-panels.md) `rp-alert-webhook` | live verification pending; source, 2026-12-25 | signed in, a strategy; stop before Set |
| The drawing bar follows the drawing picked last (`f9c38506b4`, `a22a7a5778`) | `src/composables/toolsSidebar/useToolSelection.ts` | [drawing tools](./drawing-tools.md) `dt-bar-follows` | live verification pending; source, 2026-12-25 | guest |
| Buy and Sell words stay readable on every candle colour (`e09669f432`; from the commit message) | `docs/features/ui/theming.md` | unmapped | live verification pending; source, 2026-12-25 | a hollow or very light candle theme and an order ticket |
| A dashboard's price widget reads any bar size (`bars: 4h`; setting `dashboard-option-bars`), and a dashboard's page is no indicator in the alert menus or Ask (`56fc8f8e44`, `8e32346237`) | `src/dashboards/feeds/bar-sizes.ts`, `src/dashboards/widgets/price-options.ts` | unmapped | live verification pending; source, 2026-12-26 | the `wrun-dashboards` flag (on by itself on a dev lane and the internal site); signed in with a verified email, on a computer, one free tab; delete the test layout after |
| `New in wrun`: a tab before the script tabs in the editor and a page of what changed, with the Super Search and settings rows that open it, and a chart card for a script's author (`70400d8c9b`) | `src/components/wrun/news/WrunNewsPage.vue`, `src/utility/wrun/wrun-news.util.ts` | [script editor](./script-editor-and-kscript.md) `ks-news` | live verification pending; source, 2026-12-26 | signed out through the read-only drawer; the card needs an established account with a saved script |
| The Resources tab says which part of a script is costly (`e2ae17d6b8`) | `src/utility/scriptEditor/wrun-cost-tips.util.ts`, `src/components/scriptEditor/shell/ConsoleResources.vue` | [script editor](./script-editor-and-kscript.md) `ks-cost-tips` | live verification pending; source, 2026-12-26 | an authoring session and a costly script, for example 150 drawings |
| A script's table takes a look in one word, and a table with none draws as Clear (`0e1b514b61`) | `packages/wrun-chart-host/src/utility/wrun/wrun-named-table-look.util.ts` | [indicators](./indicators.md) `ind-table-looks` | live verification pending; source, 2026-12-26 | an Indicator that draws a table; authoring for the look words |
| The address of an article or a Collection opened with no account: what the link opens, Sign in and the chart (`e2bd17140c`) | `src/pages/ArticleGuestPage.vue`, `src/router/om-guest-routes.ts` | [om page](./om-guest-page.md) `omg-article` | live verification pending; source, 2026-12-26 | signed out; no backend needed for the state page |
| Coming back signed out from paying for a clan seat (`52cefc2f05`) | `src/pages/ClanGuestPage.vue` | [om page](./om-guest-page.md) `omg-clan-paid` | live verification pending; source, 2026-12-26 | signed out; no backend needed |
| Paid clans: a monthly price on the clan page, the pay sheet, Membership, a failed renewal, the owner's Paid membership settings, the admin's Paid clans tab, and the seat among Purchases (`52cefc2f05`) | `src/components/academy/social/clans/join/SocialClanJoinPay.vue`, `src/components/academy/social/clans/settings/SocialClanSetPaid.vue`, `src/components/marketplace/purchases/ClanPurchaseRow.vue` | [Super Search](./super-search-and-settings.md) `ss-clan-paid` | live verification pending; source, 2026-12-26 | signed in with `om-social-network`, a gateway with clan memberships on; never pay, cancel or remove |
| Add an article you already published to a clan's Library, and edit who can view an article (`b54ff468d4`, `d2f6c7bd7d`) | `src/components/academy/social/clans/board/add/SocialClanAddMenu.vue`, `src/components/academy/social/articles/publish/ArticlePublishDialog.vue` | [Super Search](./super-search-and-settings.md) `ss-clan-article` | live verification pending; source, 2026-12-26 | a signed-in writer, a published article, a test clan; stop before sharing |
| Copy the active chart's indicators to the layout's other charts, with a line for each one that cannot go (`copy-indicators-open-btn` in the layout picker, or Super Search `Copy indicators to other splits`; `copy-indicators-apply-btn`) | `src/components/dialogs/CopyIndicatorsDialog.vue`, `src/components/TickerBar/TBLayoutPicker.vue` | unmapped | live verification pending; source, 2026-12-26; an older screen this table had missed | a layout with two or more charts, which a guest cannot make |
| Cluster search: scan a footprint's cells by rules, go to a match, save a preset (`cluster-search-dialog`, `cluster-run`, `cluster-result-row`) | `src/components/dialogs/ClusterSearchDialog.vue`, `src/composables/chart/useClusterSearch.ts` | unmapped | live verification pending; source, 2026-12-26; an older screen this table had missed | signed out: add Volume Footprint, then Super Search `Cluster search` or the chart menu's `chart-ctx-cluster-search`; without a footprint expect `cluster-no-footprint-hint` |
| Set margin mode and leverage on the Hyperliquid ticket (`hl-ticket-position`, `hl-ticket-leverage-slider`), and add margin to an isolated position (`hl-isolated-margin-confirm`) | `src/components/hyperliquid/trade/HLTradeTicketPanel.vue`, `src/components/dialogs/HLIsolatedMarginDialog.vue` | unmapped | live verification pending; source, 2026-12-26; an older screen this table had missed | a connected wallet; open and read, never apply |
| Convert outcome balances on a HIP-4 market (split, merge) from the ticket's order menu (`hl-ticket-convert`, `hl-convert-amount`) | `src/components/dialogs/HLConvertOutcomesDialog.vue` | unmapped | live verification pending; source, 2026-12-26; an older screen this table had missed | a connected wallet on an outcome market; never confirm |
| A liquidation notice, and a notice when the trading key has expired, with a way to turn trading back on (`hl-liquidated-dialog`, `hl-key-expired-dialog`) | `src/components/dialogs/HLLiquidatedDialog.vue`, `src/components/dialogs/HLKeyExpiredDialog.vue`, `src/composables/hyperliquid/useHLSessionEvents.ts` | unmapped | live verification pending; source, 2026-12-26; an older screen this table had missed | a wallet in that state; cannot be staged on a real account |
| A market data agreement on its own page, with Print where the venue lists it: `/market-data/<venue>/agreement`, for `cme`, `opra` and `stocks` (`market-data-agreement-page`) | `src/pages/MarketDataAgreementPage.vue`, `src/utility/market-data/agreement-page.util.ts` | unmapped | live verification pending; source, 2026-12-26; an older screen this table had missed | signed out: open `/chart/market-data/cme/agreement` and expect `market-data-agreement-page-sign-in`; the text needs a session |
| A free account on a CME ladder sees what order-by-order depth would add and is offered Plus (`ob-dom-l3-teaser`, `l3-plus-gate-dialog`) | `src/components/orderbook/OrderbookDOM.vue`, `src/components/dialogs/L3PlusGateDialog.vue` | unmapped | live verification pending; source, 2026-12-26; an older screen this table had missed | a session without the entitlement on a CME book |
| A viewer of a live stream asks to draw, and sends drawings to the host for review (`ask-to-draw-prompt`, `collab-annotation-draft-submit-btn`) | `src/components/collab/AskToDrawPrompt.vue`, `src/components/collab/CollabAnnotationDraftPanel.vue` | unmapped | live verification pending; source, 2026-12-26; an older screen this table had missed | two signed-in accounts, one live |
| Staff list of every live stream, with End stream (`/streams/operator`, `collab-operator-page`) | `src/pages/CollabOperator.vue`, `src/utility/collab/collab-operator-gate.util.ts` | unmapped | live verification pending; source, 2026-12-26; an older screen this table had missed | the `admin` role; anyone else gets the not-found page; never end a stream |
| Stop an AI agent, with a choice to cancel its resting orders (`stop-agent-dialog`, `hl-agent-stop-dialog`) | `src/components/agent-bridge/StopAgentDialog.vue`, `src/components/hyperliquid/agent/HLAgentStopDialog.vue` | unmapped | live verification pending; source, 2026-12-26; an older screen this table had missed | a connected agent; the second needs agent trading armed |
| A link out of chat, a message, an article or a guide notice warns first, with Copy and Continue (`external-link-continue-btn`) | `src/components/dialogs/ExternalLinkWarningDialog.vue` | unmapped | live verification pending; source, 2026-12-26; an older screen this table had missed | signed in, a message or article with an outside link |
| A layout over the plan's limits: choose what shows, and the `Trim this workspace?` question; a plan limit no longer stops a save (`8ba76942d2`) (`choose-what-shows-list`, `tier-clamp-blocked-dialog`) | `src/components/banners/ChooseWhatShowsList.vue`, `src/components/dialogs/TierClampBlockedDialog.vue` | unmapped | live verification pending; source, 2026-12-26; an older screen this table had missed | an account whose layout holds more than its plan |
| A paid Indicator the viewer may no longer run asks to buy or remove it (`marketplace-access-lost-dialog`) | `src/components/dialogs/MarketplaceAccessLostDialog.vue`, `src/composables/chart/useMarketplaceAccessPrompt.ts` | unmapped | live verification pending; source, 2026-12-26; an older screen this table had missed | a signed-in account whose access ended |
| A Polymarket chart's Stats strip, and the card of one prediction signal with `View on Chart` (`chart-polymarket-stats-toggle-btn`, `pm-bet-view-on-chart-btn`) | `src/components/chart/PolymarketStatsPanel.vue`, `src/components/chart/PMSignalBetDialog.vue` | unmapped | live verification pending; source, 2026-12-26; an older screen this table had missed | signed out on a Polymarket chart for the strip; the signal card is not drawn for a guest |
| The editor's list of own scripts: open, rename, pick an icon, delete (`script-explorer-script-<id>`, `explorer-delete-<id>`) | `src/components/scriptEditor/shell/panels/ScriptExplorerPanel.vue` | unmapped | live verification pending; source, 2026-12-26; an older screen this table had missed | a signed-in author with a saved script; delete only a test script |
| The footer's market sessions strip on a crypto, on-chain or prediction chart, by choice (`b9d1aee772`) | `src/composables/chart/useChartDisplay.ts`, `src/components/footer/sessions/SessionStripChip.vue` | [boot](./chart-boot-and-data-plane.md) `boot-sessions-strip` | live verification pending; source, 2026-12-26 | signed out |
| A phone opens a link to somebody else's layout on the chart tab, and the legend's day change is empty with no live price (`adffcccab6`, `4a1894be7c`) | `src/composables/chart/useWorkspaceInitialization.ts` | [boot](./chart-boot-and-data-plane.md) `boot-phone-shared-layout`, `boot-day-change-past` | live verification pending; source, 2026-12-26 | signed out; a real public layout for the first |
| The watchlist's symbol panel closes where it opens and comes back from View; CME markets on the phone list; no figure on a withheld row; widgets follow the shown list (`f956ab0442`, `7abe31e6fe`, `acd53d3a20`) | `src/components/watchlist/WatchlistSymbolPanel.vue`, `src/utility/watchlist/row-figures.util.ts` | [watchlist](./watchlist.md) `wl-symbol-panel-switch`, `wl-cme-phone`, `wl-followed-list` | live verification pending; source, 2026-12-26 | a signed-in session, a phone one for the second |
| The Options desk's leg editor (typed size, listed strikes), Gamma from the mark's volatility, and its phone Filter (`4608d417dc`, `acb0a1dd5b`, `9613a900f2`, `b735a7c8d6`) | `src/components/options/desk/DeskLegsTable.vue`, `src/utility/options/desk/desk-levels.util.ts` | [panels](./right-side-panels.md) `rp-desk-legs` | live verification pending; source, 2026-12-26 | signed in |
| A strategy alert says its sizes can differ from the Strategy Tester, and an unconfirmed calendar time carries `~` (`e2bd17140c`) | `src/utility/alert/strategy-size-note.util.ts`, `src/utility/calendar-page/model.ts` | [panels](./right-side-panels.md) `rp-alert-size-note`, `rp-cal-guessed-time` | live verification pending; source, 2026-12-26 | signed in with a strategy for the first; signed out with calendar data for the second |
| Order amounts typed with thousands marks or a decimal comma read as the person writes them (`953f025d8f`, `43a9f5d403`) | `src/utility/dom/typed-number-input.util.ts` | [panels](./right-side-panels.md) `rp-typed-amount` | live verification pending; source, 2026-12-26 | a trade ticket; never send an order |
| A drawing's price label beside the live price, and the drawing rail staying open in full chart mode (`0e32d9c1f5`, `f14e7d6c61`) | `src/styles/full-chart-mode.scss` | [drawing tools](./drawing-tools.md) `dt-price-label-beside`, `dt-rail-full-chart` | live verification pending; source, 2026-12-26 | signed out |
| Long pickers open at the current choice (`583d48445e`) | `src/components/common/ComboBox.vue` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-picker-at-choice` | live verification pending; source, 2026-12-26 | signed out |
| Ask opens the Options desk, Connections buttons wait while they load, the bell's list closes for another menu, and Undo names a pane move (`3922254b51`, `6b60a2972c`, `37b56b0218`, `817cee3e6d`) | `src/ask/registry/coverage.ts`, `src/pages/settings/Connections.vue`, `src/components/GlobalNav/NotificationBell.vue` | [Super Search](./super-search-and-settings.md) `ss-small-1226` | live verification pending; source, 2026-12-26 | signed in, except Undo |
| A script reads another root's options money by strike on a futures chart (`7c3efb95d1`) | `packages/wrun-chart-host/src/utility/wrun/wrun-option-strike-flow.util.ts` | unmapped | live verification pending; source, 2026-12-26 | a script that asks for it, and options data |
| cTrader has ended: one card and a statement for a browser that had linked it and for listed accounts, a grey broker row until 2027-01-05, and a saved cTrader chart (`cb8ef91419`, `b4429d0d51`, `c204454979`) | `src/components/ctrader/CTraderEndNotice.vue`, `src/utility/ctrader/ctrader-end-notice.leaf.ts` | [panels](./right-side-panels.md) `rp-ctrader-ended` | live verification pending; source, 2026-12-27 | signed out: set `kiyo.ctrader.session` and reload |
| A saved chart on a retired venue reads `Market delisted` and asks for no data; a saved watchlist row there is not drawn (`9b975f9c5f`, `69b4a850d9`) | `src/utility/retired-venues.util.ts`, `src/utility/chart/delisted-market.util.ts` | [boot](./chart-boot-and-data-plane.md) `boot-retired-venue`; [watchlist](./watchlist.md) `wl-retired-row` | live verification pending; source, 2026-12-27 | a saved pane or list row on such a venue |
| A stop or take dragged through the price is refused, and a replay stop the price has passed is refused (`246c175287`, `27900a4f1a`) | `src/store/hyperliquid-orders.ts`, `src/components/replay/trading/ReplayTradeTicketPanel.vue` | [panels](./right-side-panels.md) `rp-moved-trigger`, `rp-replay-stop` | live verification pending; source, 2026-12-27 | signed in, paper account only |
| Close and algo wording: an amount with two readings, the realised figure at a limit price, and algo orders that stay live (`ecfa5bf49c`, `6408d4614f`) | `src/components/dialogs/HLCloseSheet.vue`, `src/components/dialogs/HLAlgoConfirmDialog.vue` | [panels](./right-side-panels.md) `rp-close-figures`, `rp-algo-keep-open` | live verification pending; source, 2026-12-27 | signed in with a position; never send |
| An Options link with no venue opens on US options, and the Options Heatmap loads across a half day (`ecfa5bf49c`, `1dbfb9a1ab`) | `src/composables/options/desk/useDeskBareLinkVenue.ts` | [panels](./right-side-panels.md) `rp-options-bare-link` | live verification pending; source, 2026-12-27 | signed in; the half day needs one in the window |
| An indicator's `Show on` takes custom intervals, and `Only` means that interval alone (`b32576f9e6`) | `src/components/dialogs/IndicatorVisibilitySection.vue`, `src/components/objects/tool-interval-visibility.util.ts` | [indicators](./indicators.md) `ind-show-on-exact` | live verification pending; source, 2026-12-27 | signed out |
| A settings template's row size draws on the chart it lands on (`df8b539054`) | `src/utility/chart/profile-row-size-stamp.util.ts` | [indicators](./indicators.md) `ind-template-row-size` | live verification pending; source, 2026-12-27 | signed in for the footprint |
| A script's legend shows values on a quiet market, and a new lower pane takes its height from the price pane (`82b076218c`, `cad8840307`) | `docs/features/chart/legend-content.md`, `docs/features/ui/pane-expand.md` | [indicators](./indicators.md) `ind-legend-quiet-value`, `ind-pane-height` | live verification pending; source, 2026-12-27 | signed out; read from the guides, the engine was not read |
| Script and footprint corrections: marks from a short first run, hidden parts, stuck stock footprint columns (`9ba696da18`, `24796e94b5`, `88f4aa3b0f`) | `src/utility/chart/saved-plot-type.util.ts`, `packages/wrun-chart-host/src/utility/chart/computed-bars.leaf.ts` | [indicators](./indicators.md) `ind-script-corrections` | live verification pending; source, 2026-12-27 | no handle; the footprint needs a live stock session |
| An unpublished script is listed in the alert menus with the reason it cannot take one (`38c204fabe`) | `src/utility/chart/alert-overlay-target.util.ts` | [script editor](./script-editor-and-kscript.md) `ks-draft-alert-row` | live verification pending; source, 2026-12-27 | signed in with an unpublished draft on the chart |
| A sloped-line alert keeps the same limits on both alert screens (`760f1f1b5c`) | `src/composables/alerts/useAlertDraft.ts` | [drawing tools](./drawing-tools.md) `dt-alert-sloped-locks` | live verification pending; source, 2026-12-27 | signed in |
| Government yields published once a day draw candles from 1w up (`a0d137c1c8`) | `src/utility/chart/bond-yield-candles.util.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-bond-candles` | live verification pending; source, 2026-12-27 | `bonds-otc`, on a lane whose flags fetch answers |
| The short symbol pickers agree on names and venues, and an economic bar closes on its last value (`7c176e50bd`, `767dab6e85`) | `src/composables/symbolSelection/useFlatPicker.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-flat-picker-rows`, `sym-economy-bar-close` | live verification pending; source, 2026-12-27 | not checked for a guest |
| An undone delete stays undone, and a slow reload raises no false conflict bar (`8e3bd4a532`, `007711c4f1`) | `src/store/chart.tools-delta-flush.ts`, `src/store/workspace.ts` | [drawing tools](./drawing-tools.md) `dt-undo-slow-delete`; [boot](./chart-boot-and-data-plane.md) `boot-unsent-edit` | live verification pending; source, 2026-12-27 | signed in, with the save slowed |
| A desktop browser can open a release up to a day old from the device (`016b7a9188`) | `src/utility/boot/held-version.leaf.ts` | [boot](./chart-boot-and-data-plane.md) `boot-held-version` | live verification pending; source, 2026-12-27 | a built site with a service worker, never a dev lane |
| CME charts read closed on the full exchange holidays and paint from the device that day (`f8b6199698`) | `packages/wrun-chart-host/src/utility/chart/cme-trade-calendar.util.ts` | [boot](./chart-boot-and-data-plane.md) `boot-cme-holiday` | live verification pending; source, 2026-12-27 | such a day (next: 2027-01-01) and a CME chart |
| `Cancel anytime. Terms apply.` beside every pay button (`ea099a95d4`, `cdd07c997f`) | `src/components/common/TermsApplyLink.vue`, `src/components/dialogs/plus-sheet/PlusSheet.vue` | [Super Search](./super-search-and-settings.md) `plans-pay-terms` | live verification pending; source, 2026-12-27 | a guest token: a no-session lane draws no plans door |
| A clan bell: a member picks what to be told about (`0e1619c019`) | `src/components/academy/social/clans/board/head/SocialClanHearTray.vue` | [Super Search](./super-search-and-settings.md) `ss-clan-bell` | live verification pending; source, 2026-12-27 | a member's session on a test clan |
| Hide a member's clan post, a question before a Library section is deleted, Undo on a removal (`7263cc1da2`, `ecfa5bf49c`) | `src/components/academy/social/row/SocialOmMenu.vue`, `src/components/academy/social/clans/board/manage/SocialClanManageSection.vue` | [Super Search](./super-search-and-settings.md) `ss-clan-moderate` | live verification pending; source, 2026-12-27 | an owner or moderator on a test clan |
| Smaller Board and clan changes: a shared watchlist's copy date and Update, Decline on an invitation, an edit to a published article that reads as an update, a blocked person's page, the CME call terms, the Look sheet on a phone (`7263cc1da2`, `ecfa5bf49c`, `7cdfd6845b`) | `src/components/academy/social/clans/board/thing/SocialClanCopyLine.vue`, `src/components/academy/social/clans/manage/look/SocialClanLookBody.vue` | [Super Search](./super-search-and-settings.md) `ss-clan-1227` | live verification pending; source, 2026-12-27 | a signed-in session with the Board |
| See what each indicator costs, and pause or resume one (`indicator-cost-popover`, `indicator-cost-pause`) | `src/components/chart/IndicatorCostPopover.vue`, `src/components/chart/LegendDiagnosticCard.vue` | unmapped | live verification pending; source, 2026-12-27; an older screen this table had missed | an indicator slow enough to raise the legend's card, then `All indicator costs` (`legend-diagnostic-card-footer-link`) |
| A chart address that opens no layout reads `This chart is not available`, with leave, retry or reload (`workspace-init-error`, `workspace-init-leave-btn`, `workspace-init-retry-btn`) | `src/components/chart/WorkspaceInitErrorCard.vue`, `src/pages/chart.vue` | unmapped | live verification pending; source, 2026-12-27; an older screen this table had missed | a `/chart/<id>` that is missing or forbidden; signed-out reach not checked |
| A start that stalls raises `This is taking longer than expected`, with support and Discord (`loading-timeout-dialog`, `loading-timeout-support-btn`) | `src/pages/chart.vue`, `src/layouts/MobileLayout.vue` | unmapped | live verification pending; source, 2026-12-27; an older screen this table had missed | a start slowed on purpose |
| A browser with no hardware rendering is told how to turn it on (`enable-acceleration-guide-link`, `enable-acceleration-recheck-btn`) | `src/components/dialogs/EnableAccelerationDialog.vue`, `src/components/chart/ChartArea.vue` | unmapped | live verification pending; source, 2026-12-27; an older screen this table had missed | a browser with WebGL off |
| A prediction market's info button shows its description and where the result comes from (`chart-polymarket-info-btn`, `market-description-resolution-btn`) | `src/components/chart/ChartArea.vue` | unmapped | live verification pending; source, 2026-12-27; an older screen this table had missed | a Polymarket chart |
| The end of a trial and the trial offer card (`trial-chip-btn`, `trial-cliff-keep`, `trial-offer-card`) | `src/store/dialog.ts` | unmapped | live verification pending; source, 2026-12-27; an older screen this table had missed | a verified account whose trial has ended or that may take one |
| Settings > API: the plan and the API use, with a refresh (`api-settings-plan-name`, `api-settings-refresh-btn`) | `src/pages/settings/ApiSettings.vue` | unmapped | live verification pending; source, 2026-12-27; an older screen this table had missed | a signed-in session; a separate page from `/console/keys` |
| On a phone, pick the data region (`latency-region-picker-btn`) | `src/pages/settings/LatencySettings.vue` | unmapped | live verification pending; source, 2026-12-27; an older screen this table had missed | a phone width; the Menu's latency row |
| On a phone, the Terminal tab holds Watchlist, Orderbook, News and Alerts (`mobile-nav-btn-Terminal`) | `src/components/mobile/MobileBottomTabBar.vue` | unmapped | live verification pending; source, 2026-12-27; an older screen this table had missed | a phone width; a guest gets the sign-in wall |
| On a phone, the chart's More sheet and Objects button (`mobile-chart-more-btn`, `mobile-chart-objects-btn`) | `src/components/mobile/MobileSubHeaderMoreSheet.vue`, `src/components/mobile/objects/` | unmapped | live verification pending; source, 2026-12-27; an older screen this table had missed | a phone width; the press to the sheet was not traced |
| A clip's setup page: the setup and the clips that use it (`/home/setup/:key`, `academy-setup-page`) | `src/pages/academy/AcademySetupPage.vue`, `src/router/routes.ts` | unmapped | live verification pending; source, 2026-12-27; an older screen this table had missed | a real setup key; the route has no guard of its own |
| Board: why a post is shown, and tuning what you see (`social-why`, `social-rail-tune`, `social-tune-panel`) | `src/components/academy/social/why/SocialWhyPopover.vue` | unmapped | live verification pending; source, 2026-12-27; an older screen this table had missed | a signed-in session with the Board |
| Board: report a post or a person, and appeal a decision (`social-appeal-dialog`; moderators at `/home/mod`) | `src/components/academy/social/` | unmapped | live verification pending; source, 2026-12-27; an older screen this table had missed | a signed-in session with the Board; stop before Send |
| The internal console page, for picking featured scripts (`/console/internal`) | `src/pages/console/ConsoleInternal.vue` | unmapped | live verification pending; source, 2026-12-27; an older screen this table had missed | an internal role; everyone else gets the 404 page |
| A guest and a new account start with `5m`, `15m` and `1h`, and an account's own buttons paint at once (`d21b2f239b`, `1e4173fab6`) | `src/utility/chart/favorite-intervals.util.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `int-starting-row` | live verification pending; source, 2026-12-28 | signed out, cleared site data |
| A press on an interval or a market shows its answer before the chart switches (`51adabb614`) | `src/utility/chart/press-first.util.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `int-press-first` | live verification pending; source, 2026-12-28 | one browser in five; pin the side |
| Gold, silver, the main currency pairs and some indices say when they are closed and when they reopen (`212a29486a`) | `src/utility/chart/known-market-hours.util.ts` | [boot](./chart-boot-and-data-plane.md) `boot-known-hours`, [watchlist](./watchlist.md) `wl-known-hours` | live verification pending; source, 2026-12-28 | a weekend, or 17:00 to 18:00 New York for gold; the watchlist row needs a sign-in |
| A TPO chart on a short interval loads older sessions (`f0c3e857f6`) | `src/utility/chart/tpo-chart-history.util.ts` | [boot](./chart-boot-and-data-plane.md) `boot-tpo-older-sessions` | live verification pending; source, 2026-12-28 | a signed-in session |
| A failed start-up read is asked again, and the inbox loads after the candles (`373548a5a5`, `81ccf2bba4`, `412ff5a934`) | `src/utility/boot/ask-until-answered.util.ts`, `src/components/GlobalNav/NotificationBell.vue` | [boot](./chart-boot-and-data-plane.md) `boot-reads-ask-again`, `boot-bell-after-candles` | live verification pending; source, 2026-12-28 | mostly a signed-in session |
| A mouse wheel click deletes a drawing (`b7a4e16361`) | `src/composables/chart/useMiddleClickDelete.ts` | [drawing tools](./drawing-tools.md) `dt-wheel-click-delete` | live verification pending; source, 2026-12-28 | signed out; a driver that can send the middle button |
| Lower panes keep their order after a reload (`c924d7e28d`, `02d1b41126`) | `docs/features/chart/rowless-pane-heights.md` | [indicators](./indicators.md) `ind-pane-order` | live verification pending; source, 2026-12-28 | a chart that is saved; read from the product doc |
| Indicator corrections: an exact name leads the search, official descriptions follow the language, `Retry` loads a package that never downloaded, a readable legend colour, no old value shown as `now` (`a239c7abdb`, `6db999e8ae`, `f7ea03186e`, `1ef9adfac6`, `f62b1ac493`) | `src/composables/chart/useIndicatorCatalogV2.ts`, `src/utility/wrun/official-description.util.ts`, `src/utility/wrun/wrun-user-rerun.util.ts` | [indicators](./indicators.md) `ind-search-exact`, `ind-official-language`, `ind-retry-download`, `ind-legend-saved-colour`, `ind-alert-now` | live verification pending; source, 2026-12-28 | the registry for the first three; a sign-in for alerts |
| The close sheet puts each complaint under its own field, and Paper says why a shut market has no price (`39759c1cea`, `348b598011`) | `src/components/dialogs/HLCloseSheet.vue`, `src/components/hyperliquid/trade/HLTradeTicketPanel.vue` | [panels](./right-side-panels.md) `rp-close-notes`, `rp-paper-no-price` | live verification pending; source, 2026-12-28 | a signed-in session with Paper on |
| Phone and tablet futures screens on the shared futures code, and a list the broker did not send (`f1df78862f`, `89f6c86775`) | `src/components/futures/phone/FuturesPhoneTicket.vue`, `src/components/futures/phone/FuturesPhoneAccount.vue`, `src/utility/trading/broker-unlisted.util.ts` | [panels](./right-side-panels.md) `rp-futures-phone`, `rp-broker-unlisted` | live verification pending; source, 2026-12-28 | `futures-trading` and a connected futures account |
| Order lines stay where they are dropped, and a confirmed change survives a press on another chart (`fbfb067963`, `743aa5ceb6`, `fbb690aae0`, `99152265e6`) | `src/composables/hyperliquid/useHLOrderLines.ts` | [panels](./right-side-panels.md) `rp-order-lines-hold` | live verification pending; source, 2026-12-28 | a signed-in session with Paper on; read from the commit messages and docs |
| Connect Telegram: the bot's page and the Connections row (`3ee7d834e0`) | `src/pages/connect/telegram.page.vue`, `src/pages/settings/Connections.vue` | [Super Search](./super-search-and-settings.md) `connect-telegram`, `connections-telegram` | live verification pending; source, 2026-12-28 | signed out for the redirect; the rest needs a sign-in and `telegram-bot` |
| Post to Telegram from the share dialog, the screenshot dialog, the layout menus and Super Search (`3ee7d834e0`) | `src/components/dialogs/share/PostToChat.vue` | [Super Search](./super-search-and-settings.md) `share-telegram` | live verification pending; source, 2026-12-28 | a sign-in, `telegram-bot` and a saved chart; stop before Post |
| A launch flag reaches signed-out visitors (`dc37aee901`) | `src/store/feature-flags.ts` | [Super Search](./super-search-and-settings.md) `guest-launch-flags` | live verification pending; source, 2026-12-28 | a guest token; the server's list is not in this repo |
| Smaller Board, clan and theme changes: the wait after sending too fast, `Update available`, a call's candle size, Board from an article, a saved theme's background (`bb05fd79e6`, `4c2e30ad58`, `a60dd29e69`, `cd43461649`, `7e0e524653`) | `src/components/academy/social/clans/board/thing/SocialClanCopyLine.vue`, `src/constants/chart.theme.ts` | [Super Search](./super-search-and-settings.md) `ss-clan-chat-wait`, `ss-clan-library-news`, `ss-call-size`, `ss-board-from-article`, `set-theme-saved-background` | live verification pending; source, 2026-12-28 | a signed-in session with the Board |
| Board: mute or block a person, and undo it (`social-person-menu-mute`, `social-person-menu-block`) | `src/components/academy/social/people/SocialPersonMenu.vue` | unmapped | live verification pending; source, 2026-12-28; an older screen this table had missed | a signed-in session with the Board, on somebody else's profile |
| Board: lists of people (`social-lists`, `social-lists-new`; also `/home/lists`) | `src/components/academy/social/people/SocialListsPanel.vue` | unmapped | live verification pending; source, 2026-12-28; an older screen this table had missed | a signed-in session with the Board |
| Board: edit your own profile and pinned items (`social-wall-edit`) | `src/components/academy/social/wall/SocialWallEditDialog.vue` | unmapped | live verification pending; source, 2026-12-28; an older screen this table had missed | a signed-in session with the Board; stop before Save |
| Board: share a trade or a session once a position closes (`Share the whole session`, `Share the best trade`) | `src/components/academy/social/trust/moments/`, `src/components/academy/social/trust/share/`, `src/pages/chart.vue` | unmapped | live verification pending; source, 2026-12-28; an older screen this table had missed | the Board and a position that has just closed; never share |
| Board posts on the chart, and the account dock's `Board` tab (`social-tape-mode`: `Off`, `People you follow`, `Everyone`) | `src/components/academy/social/tape/`, `src/components/hyperliquid/account-panel/HLAccountPanel.vue` | unmapped | live verification pending; source, 2026-12-28; an older screen this table had missed | the Board; the dock tab is on a computer only |
| Board: start a message to a person or a group, and answer requests (`social-messages-new`) | `src/components/academy/social/messages/new/`, `src/components/academy/social/messages/SocialMessagesPage.vue` | unmapped | live verification pending; source, 2026-12-28; an older screen this table had missed | a signed-in session with the Board; stop before Send |
| The Global chat room, and chat safety: report a message, blocked users (`chat-context-report-btn`, `chat-reports-queue`) | `src/components/academy/social/messages/room/SocialGlobalThread.vue`, `src/components/chat/ChatSafetySettings.vue` | unmapped | live verification pending; source, 2026-12-28; an older screen this table had missed | a signed-in session; who sees the queue was not traced |
| Share a chart into the chat with a caption (`chat-nav-share-chart-btn`, `share-chart-share-btn`) | `src/components/chat/ShareChartModal.vue` | unmapped | live verification pending; source, 2026-12-28; an older screen this table had missed | a signed-in session where the Board's messenger has not replaced the friends chat |
| Phone: the Home tab, with sign-in, search and top moves (`mobile-insights-signin-btn`, `mobile-insights-super-search-btn`) | `src/components/mobile/overlays/MobileInsightsOverlay.vue` | unmapped | live verification pending; source, 2026-12-28; an older screen this table had missed | a phone width |
| Phone: the chart settings drawer | `src/components/mobile/MobileChartSettingsDrawer.vue` | unmapped | live verification pending; source, 2026-12-28; an older screen this table had missed | a phone width; from the chart's More sheet |
| Phone: the layouts sheet (`mobile-sub-header-more-layouts-btn`, `lbs-search-input`) | `src/components/mobile/LayoutsBottomSheet.vue` | unmapped | live verification pending; source, 2026-12-28; an older screen this table had missed | a phone width; from the chart's More sheet |
| Phone: the heatmap sheet | `src/components/TickerBar/TBHeatmapPanelMobile.vue` | unmapped | live verification pending; source, 2026-12-28; an older screen this table had missed | a phone width |
| Phone: the Chat tab and its share sheet (`mobile-chat-share-copy-link-btn`) | `src/components/mobile/chat/MobileCommunityChat.vue`, `src/components/mobile/chat/MobileChatShareSheet.vue` | unmapped | live verification pending; source, 2026-12-28; an older screen this table had missed | a phone width with the Board off; with it on the tab is Board |
| Share a live stream (`session-bar-share-btn`, `session-bar-announce-btn`, `stream-share-sheet`) | `src/components/collab/StreamShareSheet.vue`, `src/components/collab/SessionBar.vue` | unmapped | live verification pending; source, 2026-12-28; an older screen this table had missed | a signed-in host who is live; never announce |
| The clip wall's share sheet: send to a person or repost (`clip-wall-share`, `clip-wall-repost`) | `src/components/clips/wall/ClipWallShare.vue` | unmapped | live verification pending; source, 2026-12-28; an older screen this table had missed | a clip playing on the wall; stop before either |
| A failed payment: the banner and the notice (`payment-overdue-banner`, `past-due-notice`) | `src/components/banners/PaymentOverdueBanner.vue`, `src/components/subscription/PastDueNotice.vue` | unmapped | live verification pending; source, 2026-12-28; an older screen this table had missed | an account with a past-due invoice |
| Cancel a plan, with a reason (`console-subscription-manage-btn`, `subscription-plus-cancel-confirm-btn`) | `src/pages/console/components/ManageSubscriptionDialogPlus.vue`, `src/pages/console/components/plans/PlansToolbar.vue` | unmapped | live verification pending; source, 2026-12-28; an older screen this table had missed | a paid plan; never confirm |
| The USDC subscription card: cancel, resume, change wallet (`onchain-billing-card`) | `src/components/subscription/OnchainBillingCard.vue` | unmapped | live verification pending; source, 2026-12-28; an older screen this table had missed | an account that paid in USDC |
| Turn free trial offers off or on (`trial-plans-opt-out`, `trial-plans-reenable`) | `src/components/console/TrialPlansPanel.vue` | unmapped | live verification pending; source, 2026-12-28; an older screen this table had missed | a signed-in session; who sees it was not traced |
| Let Discord or Whop members use your Indicators (`sharing-nav-discord`, `sharing-nav-whop`) | `src/components/sharing/connections/`, `src/components/sharing/window/WindowSidebar.vue` | unmapped | live verification pending; source, 2026-12-28; an older screen this table had missed | a signed-in author with the sharing hub |
| Choose who can use an Indicator you published: people, an invite link, an access key, an imported list (`share-sheet-root`, `invite-link-copy`, `access-key-create`) | `src/components/sharing/share-sheet/`, `src/components/dialogs/indicator-dialog-v2/IndicatorDetailPanel.vue` | unmapped | live verification pending; source, 2026-12-28; an older screen this table had missed | a published Indicator you own; every action is real |
| Account security: two-factor, passkeys, sign out everywhere, delete the account (`security-signout-all-btn`, `security-delete-account-btn`) | `src/pages/settings/components/tabs/SecurityTab.vue` | unmapped | live verification pending; source, 2026-12-28; an older screen this table had missed | a signed-in session; open the dialogs, never confirm |
| Buyer verdicts on a marketplace listing (`verdict-compose`) | `src/components/marketplace/store/VerdictSection.vue` | unmapped | live verification pending; source, 2026-12-28; an older screen this table had missed | writing one needs a purchase |
| A seller pauses or removes a listing (`hub-detail-toggle-btn`, `hub-detail-remove-btn`) | `src/components/marketplace/hub/HubListingDetailView.vue` | unmapped | live verification pending; source, 2026-12-28; an older screen this table had missed | a seller account with a listing; never confirm |
| A buyer stops a renewal or a trial (`marketplace-panel-tab-purchases`, `marketplace-purchase-stop-confirm-btn`) | `src/components/marketplace/purchases/BuyerPurchasesView.vue` | unmapped | live verification pending; source, 2026-12-28; an older screen this table had missed | a purchase; never confirm |
| A feed seller's extras: embed a feed, appeal a hold, notices (`creator-feed-notice`) | `src/components/marketplace/sellerHub/feeds/SellerHubFeeds.vue`, `src/components/banners/CreatorFeedNoticeCard.vue` | unmapped | live verification pending; source, 2026-12-28; an older screen this table had missed | flag `feeds` and a feed you sell |
| Volume Footprint on range and tick charts, with its own settings (`644b804a54`, `032d8ccdc8`, `a63cfa4202`) | `src/utility/chart/range-chart-gates.util.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-footprint-built-bars`, [indicators](./indicators.md) `ind-footprint-built-bars` | live verification pending; source, 2026-12-29 | a signed-in session with `range-charts` or `tick-charts` |
| A market link opens a temporary chart, and what happens at the limit of temporary layouts (`b597a87261`, `fb3ae4d100`) | `src/router/guards/chart-symbol-link.guard.ts`, `src/utility/workspace/temporary-layout-limit.util.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-bot-link`, `sym-temp-layout-cap` | live verification pending; source, 2026-12-29 | signed out for the link; the rest needs a sign-in, and the limit needs 50 temporary layouts |
| A US stock named by its ticker alone opens its chart (`aa96b9d5c5`) | `src/utility/chart/chart-symbol-launch.util.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-us-ticker-link` | live verification pending; source, 2026-12-29 | signed out |
| Open interest, funding and the funding clock follow each venue, and `PERP` or `SPOT` on a phone (`c45917baa3`, `bb721571b1`) | `src/components/TickerBar/TBMarketStats.vue`, `src/utility/markets/funding-interval.read.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `tb-oi-funding-by-venue`, `tb-funding-countdown`, `tb-phone-spot-perp` | live verification pending; source, 2026-12-29 | signed out, live data |
| Published yields draw only published days and begin on their first shown day (`e657ee9b05`, `7e5ba883d2`, `93419404a9`) | `src/utility/chart/bond-yield-candles.util.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-bond-published-days`, `sym-bond-first-shown-day` | live verification pending; source, 2026-12-29 | `bonds-otc` |
| Smaller market corrections: volume by side pickers, liquidation markers, outcome names, Tape mode, watchlist rows (`c45917baa3`) | `src/utility/symbol-selection/trade-based-picker.util.ts`, `src/utility/alert/prediction-alert.util.ts` | [symbol search](./symbol-search-and-ticker-bar.md) `sym-side-volume-pickers`, [indicators](./indicators.md) `ind-liq-venues`, [panels](./right-side-panels.md) `rp-outcome-names`, `rp-tape-needs-book`, [watchlist](./watchlist.md) `wl-row-fixes` | live verification pending; source, 2026-12-29 | mostly a signed-in session |
| A Time Price Opportunity chart opens on its sessions (`db82fb2e7c`, `fd9656986d`) | `src/utility/chart/tpo-chart-history.util.ts` | [boot](./chart-boot-and-data-plane.md) `boot-tpo-opening` | live verification pending; source, 2026-12-29 | a signed-in session |
| The newest-candle button stays in reach, and a closing menu does not open the one under it (`6cca641010`, `d5d7413613`) | `src/components/chart/ChartNavOverlay.vue`, `src/utility/dom/pointer-arrival.util.ts` | [boot](./chart-boot-and-data-plane.md) `boot-latest-button-reach`, [symbol search](./symbol-search-and-ticker-bar.md) `tb-hover-uncovered` | live verification pending; source, 2026-12-29 | signed out, a real pointer |
| A page that could not load tries again by itself (`3ba10957d5`) | `build/vite-plugins/sw-navigation-error.ts` | [boot](./chart-boot-and-data-plane.md) `boot-load-error-page` | live verification pending; source, 2026-12-29 | a built site with its service worker |
| CME before the terms are answered, and broker daily candles after a holiday (`75bd32b387`, `13d012b466`) | `src/utility/chart/indicator.util.ts`, `src/session-feed/session-fill-window.ts` | [boot](./chart-boot-and-data-plane.md) `boot-cme-unanswered-interval`, `boot-broker-daily-after-holiday` | live verification pending; source, 2026-12-29 | a signed-in session; the second also needs a futures broker |
| Theme colours are not saved as picks, pane double-click, and tabs that hold still (`6cca641010`, `861b32398b`, `d5d7413613`) | `src/composables/chart/useChartTheme.ts`, `src/composables/chart/useIndicatorCatalogV2.ts` | [indicators](./indicators.md) `ind-theme-default-colours`, `ind-pane-dblclick-hidden-drawing`, `ind-tabs-still` | live verification pending; source, 2026-12-29 | mostly signed out; the pane fix is read from the product doc |
| The Strategy Tester shows trade dates, an agent waits for the chart it changed, and a selection stays in its script (`7a983ec2cf`, `05087530dd`, `e44a85e631`) | `src/components/strategy-tester/parts/StrategyTradesTab.vue`, `src/agent-bridge/chart-settled.ts` | [script editor](./script-editor-and-kscript.md) `ks-tester-trade-dates`, `ks-agent-waits-for-chart`, `ks-tab-switch-selection` | live verification pending; source, 2026-12-29 | a signed-in session with a strategy; an agent for the second |
| Paper starts at the first use of the ticket, and a refusal clears when its cause changes (`c9d303e1a4`, `b2ad9617b7`) | `src/components/hyperliquid/trade/HLTradeTicketPanel.vue` | [panels](./right-side-panels.md) `rp-paper-start-on-use`, `rp-ticket-error-clears` | live verification pending; source, 2026-12-29 | a signed-in session with Paper on |
| The futures exit guard cuts only the exits of the trade that closed and says when a stop is missing (`a26f556e66`) | `src/futures/exit-guard-words.ts` | [panels](./right-side-panels.md) `rp-exit-guard-words`, `rp-phone-positions-no-x` | live verification pending; source, 2026-12-29 | a futures broker account; never force it live |
| Alerts to Discord and Telegram, and alert times on the chart's clock (`d2f0f11d71`, `b2ad9617b7`) | `src/composables/alerts/useAlertChatApps.ts`, `src/utility/alert/alert-time.util.ts` | [panels](./right-side-panels.md) `rp-alert-chat-apps`, `rp-alert-chart-clock` | live verification pending; source, 2026-12-29 | signed in; `integrations` or `telegram-bot` |
| Volume Stats keeps its rows when you come back to a market (`3ba10957d5`) | `src/store/volumeStats.ts` | [panels](./right-side-panels.md) `rp-volume-stats-return` | live verification pending; source, 2026-12-29 | none known |
| The 4.70.0 launch window with a demo (`d4b53d05ee`) | `src/components/releaseNotes/AiRelease.vue` | [Super Search](./super-search-and-settings.md) `release-ai-window` | live verification pending; source, 2026-12-29 | signed out through `?whatsnew=latest`; the card needs a sign-in |
| The picture before a post to Discord or Telegram (`d2f0f11d71`) | `src/components/dialogs/share/PostToChat.vue` | [Super Search](./super-search-and-settings.md) `share-post-picture` | live verification pending; source, 2026-12-29 | a sign-in, a flag and a saved chart; stop before Post |
| Each account keeps its own device copies; ages follow the language; two Ask fixes (`3ba10957d5`, `d5d7413613`, `7a97137f54`, `487e4ccf21`) | `src/utility/auth/account-copy-keys.leaf.ts`, `src/utility/i18n/age-format.util.ts`, `src/ask/starters.ts` | [Super Search](./super-search-and-settings.md) `set-account-device-copies`, `set-ages-language`, `ss-ask-starters` | live verification pending; source, 2026-12-29 | two accounts for the first |
| A clan's trade history, and a picked member's past trades on the chart (`6cd18b752d`) | `src/components/academy/social/clans/board/trades/history/SocialClanTradeHistory.vue` | [Super Search](./super-search-and-settings.md) `ss-clan-trade-history` | live verification pending; source, 2026-12-29 | the Board and a clan whose members share trades |
| Board changes: a shared layout opens as a try, the post menu, steadier chats, kept posts on Home (`4c62a2ac63`, `3e8c2f0dfe`, `647f87a027`, `ae6c8ee7ab`) | `src/composables/academy/social/cards/social-made-card.ts`, `src/store/social/feed-kept.ts` | [Super Search](./super-search-and-settings.md) `ss-layout-try`, `ss-post-menu`, `ss-chat-steady`, `ss-home-kept` | live verification pending; source, 2026-12-29 | a signed-in session with the Board |
| Clan settings, roles, members, starting, inviting and leaving | `src/pages/academy/social/SocialClanSettingsPage.vue`, `src/components/academy/social/clans/manage/` | [Super Search](./super-search-and-settings.md) `ss-clan-settings`, `ss-clan-roles-members`, `ss-clan-start-invite-leave` | live verification pending; source, 2026-12-29; an older screen this table had missed | a test clan; never confirm Delete, Leave or Hand over |
| Board settings: privacy, your posts, feed, blocked and messages | `src/components/academy/social/settings/` | [Super Search](./super-search-and-settings.md) `ss-board-settings-controls` | live verification pending; source, 2026-12-29; an older screen this table had missed | a signed-in session with the Board; never confirm the delete |
| Super Search rows with no recipe yet | `src/composables/superSearch/providers/` | [Super Search](./super-search-and-settings.md) `ss-unmapped-rows` | live verification pending; source, 2026-12-29; an older screen this table had missed | each row still needs its own check; never press a futures order row |
| Marketplace: a full shelf (`storefront-top-paid-show-all`, `storefront-collection`) and a seller's page (`storefront-product-author-link`, `storefront-seller-page`) | `src/components/marketplace/store/StoreCollectionPage.vue`, `src/components/marketplace/store/StoreSellerPage.vue` | unmapped | live verification pending; source, 2026-12-29; an older screen this table had missed | signed in; read only |
| Marketplace: checkout (`storefront-checkout`, the policies box `storefront-checkout-agree`, `storefront-checkout-pay`), the payment window (`embedded-checkout-dialog`) and the page after paying (`/marketplace/checkout/result`) | `src/components/marketplace/store/StoreCheckoutPage.vue`, `src/components/dialogs/marketplace/EmbeddedCheckoutDialog.vue`, `src/pages/MarketplaceCheckoutResult.vue` | unmapped | live verification pending; source, 2026-12-29; an older screen this table had missed | signed in; stop before Pay with the box ticked, which starts a real payment session |
| Marketplace: sell an Indicator step by step: pick, price and trial, payouts, review (`sell-wizard-screen-pick`, `-price`, `-payouts`, `-review`, `sell-wizard-publish-btn`) | `src/components/dialogs/sellWizard/screens/` | unmapped | live verification pending; source, 2026-12-29; an older screen this table had missed | signed in with a Protected Indicator; stop before `List it`, which is public |
| Marketplace: set up payouts and read them (`sell-wizard-payouts-panel`, `seller-hub-payouts`, `seller-hub-open-stripe-btn`) | `src/components/marketplace/sellerHub/SellerHubPayouts.vue` | unmapped | live verification pending; source, 2026-12-29; an older screen this table had missed | a seller account; never press Connect Stripe or Start over |
| Marketplace: a seller edits a listing's trial and preview or relists it (`hub-detail-view`, `hub-detail-relist-btn`), and reads sales activity (`hub-activity-view`) | `src/components/marketplace/hub/HubListingDetailView.vue`, `src/components/marketplace/hub/HubActivityView.vue` | unmapped | live verification pending; source, 2026-12-29; an older screen this table had missed | a seller account with a listing; saving changes a live listing |
| Marketplace terms (`/marketplace/terms`) | `src/pages/MarketplaceTerms.vue` | unmapped | live verification pending; source, 2026-12-29; an older screen this table had missed | signed out; the easiest of these to drive |
