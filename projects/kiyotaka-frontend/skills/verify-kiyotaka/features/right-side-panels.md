# Right-side panels

The right-hand cluster of the ticker bar and its `Panels` menu open market
panels to the right of the chart: Orderbook, the Tape with its docked
Liquidations, Alerts, Objects, the ETF screener, the heatmap switch and Options,
among others. Some open for a guest and some stop at the sign-in wall, and a
panel can open with no data when the backend has none. Created 2026-10-27.
Source re-read 2026-12-29 on `origin/main` `93419404a9` (51 commits past
`51adabb614`), not driven (Aside reported a newer CLI again): the first use of
an untouched ticket starts Paper (`rp-paper-start-on-use`); the futures exit
guard has new words (`rp-exit-guard-words`); alerts can go to Discord and
Telegram (`rp-alert-chat-apps`); cTrader keeps a grey row among the brokers
until 2027-01-05 (`rp-ctrader-ended`).
Source re-read 2026-12-28 on `origin/main` `51adabb614` (81 commits past
`9ba696da18`), not driven (Aside reported a newer CLI again): the close
sheet puts a complaint under its own field (`rp-close-notes`); Paper says why
a shut market has no price (`rp-paper-no-price`); desktop futures use the
shared ticket and panel, and phones keep their own (`rp-futures-phone`).
Source re-read 2026-12-27 on `origin/main` `9ba696da18` (231 commits past
`66d0505d53`), not driven (Aside reported a newer CLI again): cTrader
has ended (`rp-ctrader-ended`), so the cTrader notes below are history; a
stop dragged through the price is refused (`rp-moved-trigger`); the Options
launch window is gone.
Source re-read 2026-12-26 on `origin/main` `66d0505d53` (124 commits past
`27d9246f9e`), not driven (Aside reported a newer CLI again): the Options
desk's leg size is typed and its strike is a list (`rp-desk-legs`); a
strategy alert warns that its sizes can differ (`rp-alert-size-note`); a
calendar time the publisher has not confirmed carries `~`
(`rp-cal-guessed-time`).
Source re-read 2026-12-25 on `origin/main` `27d9246f9e` (67 commits past
`f8c62fa04d`), not driven (Aside reported a newer CLI again): the Screener
keeps its last numbers and stops saying it is live when a list stops
updating (`rp-screener-stale`); Hyperliquid sub-accounts
(`rp-hl-sub-accounts`); an expired futures contract settles its paper
position (`rp-paper-expiry`); strategy alerts can post to a webhook
(`rp-alert-webhook`).
Source re-read 2026-12-24 on `origin/main` `f8c62fa04d` (82 commits past
`be62323078`), not driven (Aside reported a newer CLI again): every
panel head has one close X; Objects glyphs take their object's colour
(`rp-objects`); `Add alert on` lists every indicator (`rp-add-alert-on`);
order tickets drop kept exits on a reducing order (`rp-ticket-exits`).
Driven 2026-12-23 on `be62323078`, lane `18150`, a no-session lane
driven with agent-browser (Aside would not connect), backend
unreachable: the Screener page with `{"screener-all-markets":true}` and
its new Chart view (`rp-screener-chart`), the Stats panel, Orderbook,
Tape, Alerts, Objects and Journal, and the frames of World, ETFs,
Calendar, Breadth and Positioning.
Source re-read 2026-12-22 on `origin/main` `38b24349f1` (43 commits past
`bf2f6b1f7b`), not driven (Aside again reported a newer CLI): a Screener
table can be limited to a watchlist, searched, and acted on by row
(`rp-screener-watchlist`, `rp-screener-row-menu`, `rp-screener-more`); the
wrun scan gains inputs and filters (`rp-screener-wrun-scan`); the Screeners
launch window (`rp-screeners-launch`); Futures lists outright contracts
only and has a More button (`rp-screener-futures`); the add-alert menu
lists refused Indicators with a reason (`rp-alerts`); the Options arrow no
longer waits for flags (`rp-options`); the top bar has no Board door.
Source re-read 2026-12-21 on `origin/main` `bf2f6b1f7b` (29 commits past
`05209501ae`), not driven (Aside again reported a newer CLI): the
`options-desk` flag graduated, so the desk and the main Options page open
for any signed-in session once its flag answers are in (`rp-options`);
the crypto Screener markets read `Cryptocurrencies`, `Perps & spot` and
`Memecoins` (`rp-etf`); an impossible Screener figure is `—`; Memecoins
prices name their quote token; Ownership hover cards list every mark at
a shared spot; the payoff table keeps its sign when narrow; Portfolio
waits for accounts on a direct open; an alert summary prints its level
as the saved row does.
Source re-read 2026-12-20 on `origin/main` `05209501ae` (20 commits past
`1933c0df9f`), not driven (Aside again reported a newer CLI): the futures
Screener opens on `Popular` with `Gainers` and `Losers` and wider
Overview columns (`rp-screener-futures`), the wrun table is a Plus row
(`rp-screener-wrun-plus`), page rows are one line (`rp-screener-page-rows`),
an alert edit keeps its stored level (`rp-alert-fired-row`), a no-time
release frames its own date's candle (`rp-markets-pages`) and Congress
trades list by trade date (`rp-ownership`).
Source re-read 2026-12-19 on `origin/main` `1933c0df9f`, not driven (Aside
reported a newer CLI; load 32.9 on 10 cores): the Calendar page's search
and importance levels moved onto the week line (`rp-markets-pages`), the
Screener adds a CME futures table and a redesigned page
(`rp-screener-futures`), and five flagged pages and panels are new:
`rp-breadth`, `rp-positioning`, `rp-ownership`, `rp-portfolio` and
`rp-options-payoff`. Last
DRIVEN on 2026-12-18 against product tree `e807755591` (`origin/main`, 72
commits past `a3d2fa60f4`), lane `18140`, a no-session lane with the
backend unreachable, through Aside's REPL: the ticker's `Orderbook` opened
`Book` on COINBASE BTC-USD with a live ladder (`orderbook-canvas`,
`orderbook-source-btn`, `segmented-<book|delta|dom>-btn`, `Imbalance 51.8%
bid`); the Panels menu held its 17 rows plus `tb-panels-row-orderbook-on`;
the pinned `tb-tape-toggle-btn` opened `Tape` (`crypto-tape-panel`,
`tape-group-row`, the docked `tape-liquidations`); `/calendar`, `/world`,
`/etfs` and `/etfs/SPY` drew their frames, and World, ETFs and the fund
page their `mp-state-retry` or `ef-state-retry` failures (`Couldn't load
...`) with the backend down. Source, not driven: screener number cells
shorten with the full text on hover, a study reads the chart's session
hours, the label search matches inside a word from four letters
(`27e122317b`), and the CEX pairs list reads past the USD-suffix run
(`126ef50db4`); on the Options desk a strategy prices on its own expiry
(`2e92ca042d`) and a quote that may be old is drawn faded with
`options-desk-leg-old` on its leg. Before that, DRIVEN on 2026-12-02
against product tree `2c7f921bfc` (`origin/main`, 101
commits past `336a641123`), lane `18121`, a no-session lane: the
Orderbook's Book, Delta and DOM as a pill switch with a 14 px gear (see
`rp-orderbook`), and the Tape's docked Liquidations listing the day's rows on
BINANCE.F BTCUSDT now that they read from `/v3` (see `rp-tape-liq-v3`).
Source, not driven: the connected ladder's rows sized by their price edges on
a log axis (`5b85e628ae`) and the redrawn order book glyph (`be69be84f3`).
Before that, DRIVEN on 2026-12-01 against product tree `336a641123`
(`origin/main`, 32
commits past `51a3af0e08`), lane `18113`, a no-session lane: on a
Polymarket market the Tape's settings drawer carries the sound control,
whose Buy and Sell lines now open the shared 44-sound picker (see
`rp-tape-sound`). Source, signed-in only: the alert settings sheet's new
Ring for, Get louder, Hover pop-up, Add-alert button and Thickness rows,
the chart menu's Alert lines submenu, a ring that lasts with a Stop on the
toast, and a per-alert sound (see `rp-alerts`); the stock tape's last
prints read by the session table (see `rp-stock-tape`). Before that, last
DRIVEN on 2026-11-30 against product tree `51a3af0e08` (`origin/main`, 40
commits past `ae816e402e`), lane `18112`, a no-session lane: a search
pick of one US exchange (the venue pane's `Trades by exchange` cell or a
quick search door) opened the Tape and stored that exchange as the
filter, but with the backend down the stock tape lookup failed and the
crypto tape took the panel (`AAPL/USD`, `No trades for this market`; see
`rp-stock-tape`); on BINANCE.F BTCUSDT the Tape showed live trades and the
docked Liquidations. Source, not driven: the Order Book Heatmap refetches
the bars a silent live book stream skipped (`4107ad23b2`). Before that, last
DRIVEN on 2026-11-29 against product tree `ae816e402e` (`origin/main`, 25
commits past `511ce25e50`), lane `18111`, a no-session lane: the Orderbook
filled COINBASE BTC-USD levels (`Book`, `Delta`, `DOM`, an imbalance line)
after one vite re-optimise reload on its first open, and
`tb-watchlist-toggle-btn` raised `Verify your email to unlock Watchlist`
(the `Watchlist` and `Editor` buttons leave the bar while a panel is open,
so close it first). Source, signed-in only: an alert now needs a delivery
option (see the `Set Alert` notes). Before that, last
DRIVEN on 2026-11-28 against product tree `511ce25e50` (`origin/main`, 125
commits past `a79bf68710`), lane `18110`, a no-session lane: the Alerts
panel's `alert-list-settings-btn` raised `Verify your email to unlock Price
Alerts` (see `rp-alerts`). Source, not driven (signed-in, walled or a
broker account): the alert line's new `Line Style` row (Solid, Dashed,
Dotted; `e1b0b75496`); a locked-on `Show on` chip in Objects drawn at full
strength (`33bb897862`; it reached the screen only with `1580a3087f`,
which beats Quasar's `!important` disabled opacity of 0.6: a locked-on
chip reads opacity `1`, an off disabled chip `0.5`; source, 2026-12-15)
and a row dropped on `Drop here to ungroup` judged
by the pointer's height across the whole row (`73939fcafa`); Rithmic's
`Stay connected` login kept across a browser quit (`efd7b15b56`) and its
worker opening a socket only to a Rithmic gateway (`b7342da924`);
NinjaTrader candles going live before the order flow history lands
(`3bc4d5ed82`) and its sign-in pause naming who paused it and for how long
with the button held until then (`ac91429ffd`); the cTrader pane naming
the broker while a kept session opens (`6ecf98e491`, `fx-ctrader` dark);
Variational funding and open interest panes on `BTC-PERP` and `US500-PERP`
(`905e807ca8`, a signed-in venue); the Hyperliquid ticket's Value field
reading `,500` as `500` (`8982fab699`). Before that, last
DRIVEN on 2026-11-27 against product tree `a79bf68710` (`origin/main`, 78
commits past `1d1a3e1410`), lane `18109`, a no-session lane: the Orderbook
opened beside the chart with `Book`, `Delta` and `DOM`, a live ladder and
its `Imbalance` line; while a side panel is open the ticker folds its
Heatmap, Watchlist, Orderbook, News and Alerts buttons into `Panels` and
shows `Market stats`, so `tb-orderbook-toggle-btn` is absent until the
panel closes (`Close panel`). **Objects listed nothing after a drawing:** a
Fibonacci Retracement drawn on the plot left `Nothing on this chart yet`
through a close and reopen (not traced; a guest JWT listed trend lines on
2026-11-25), so the folder fix (`bd95456a77`: `Drop here to ungroup` and
`Remove folder` take every tool type out of its folder) is not driven.
Source, walled for a guest (`orderbook-heatmap` on every door): the heatmap
keeping its unit, tier and venues across off and on (`1d6da8cd63`), its
refill on a session flip at a custom size (`ad2acacdc1`), the 1w heatmap's
newest closed week and 2w to 8w (`80ca567e25`) and five custom day sizes on
crypto (`36c844cae3`). Source, not driven: the Tape axis finer than one
book row on CME (`1a33dedaa2`), a refused alert line drag toasting `Could
not move the alert` (`9117629bac`) and a broker book loading only before
its first frame (`923318edc3`). Before that, last
DRIVEN on 2026-11-26 against product tree `1d1a3e1410` (`origin/main`, 76
commits past `ec531568de`), lane `18108`, a guest JWT: `tb-panels-row-heatmap`
opened the heatmap popover (switch `aria-checked="false"`, `Order Book` and
`Options` unpressed) and the switch raised `Order Book Heatmap`; the
`Watchlist` button raised its wall (see `rp-heatmap`). Not driven: the
heatmap's off-and-on look (walled for a guest) and the cTrader dock section
(signed-in). Before that, last
DRIVEN on 2026-11-25 against product tree `ec531568de` (`origin/main`, 142
commits past `8cd7ad448e`), lane `18107`, a guest JWT: the Orderbook's
Grouping list on COINBASE BTC-USD (`5` to `1000`) and on BINANCE.F
DOGEUSDT (`0.00001` to `0.002`, decimals, no exponent; see
`rp-orderbook`), BINANCE PEPEUSDT spot reading `Order book is unavailable
for this symbol`, and an Objects folder on INDEX DXY made from a selected
row, renamed, collapsed and still folded after the panel closed and
reopened (see `rp-objects`). While a right panel is open the ticker bar's
panel toggles fold into `Panels`, so `tb-orderbook-toggle-btn` is absent:
close the panel with its `Close panel` button or use `Panels`. Not driven:
dragging a multi-selection onto a folder, the fold across a reload, and the
ticket's price pick. Before that, last DRIVEN on 2026-11-24 against product tree `8cd7ad448e` (`origin/main`, 269
commits past `92f4a841ef`), lane `18106`, a guest JWT: the Panels menu's 17
rows (`replay`, `heatmap`, `watchlist`, `scanner`, `etfScreener`, `news`,
`chat`, `orderbook`, `tape`, `footprint`, `alerts`, `objects`, `journal`,
`editor`, `marketStatsPanel`, `volumeStats`, `liquidityStats`), the
Orderbook from `tb-panels-row-orderbook` on COINBASE BTC-USD (`Book`,
`Delta`, `DOM`, a live ladder with its imbalance line), the walls from the
`watchlist` (`Watchlist`), `editor` (`Indicator Editor`) and `news` (`Stay
Ahead of the Market`) rows, and no `tb-options-btn` (Options stays
signed-in although `opra` now reads on for a guest). Source only that
night: trading inside a bar replay is on for every signed-in account with
paper trading (`f0bbaf3ecb`; the `replay-trading` flag is gone; handles
`replay-dock`, `replay-account-summary`, `replay-account-positions`,
`replay-account-orders`, `replay-session-pnl`, `replay-bar-trade`), the
cTrader relay sessions, symbol tab, Trade history tab, hub card and
account page (still dark, `fx-ctrader`), a futures order line drawn at
the press, one Rithmic login per browser (`futures-rithmic-shared`, off),
NinjaTrader kept through a short drop (`futures-ninjatrader-resume`, on)
and the confirm button's 150 ms arming beat in every lane. Before that, last
DRIVEN on 2026-11-21 against product tree `92f4a841ef` (`origin/main`, 103 commits past `7c937b0a1f`),
lane `18104`, a guest JWT with the backend answering: the Orderbook on BINANCE.F
ETHUSDT (`panel-header-title` `Orderbook`, `orderbook-canvas`,
`orderbook-source-btn`; its first open made vite re-optimise and reload
the page once, see the README's Baseline preconditions); the Tape on the
same market from Super Search's `panels:Tape` row, grouped by `1s`
(`tape-group-row`, `Bought · Sold`, `Largest`) with its docked
Liquidations printing (`Prints`, `Levels`, `Today`); the Alerts panel
(`alert-list-create-btn` opening `alert-add-menu`, whose
`alert-add-menu-price-btn` raised the `Price Alerts` wall,
`guestLoginFeatureId` `alert`); the `news` wall from
`tb-news-toggle-btn` (`Stay Ahead of the Market`); the heatmap popover's
kind buttons (`tb-heatmap-kind-book-btn`, `-options-btn`); and no Options
door. Close a panel with `panel-header-close-btn`: three later presses on
`tb-alerts-toggle-btn` each left the Alerts panel in the DOM on this drive
(the cause was not looked into).
Source only, not driven (all need a signed-in trading session, and
cTrader its dark flag): a cTrader account traded from the chart behind
`fx-ctrader` (`249761fa12`; since `1134e7ccb7` the account sits in the
shared account dock as `ctrader-dock-section` with `hl-account-scope-ctrader`
and a `ctrader-scope-*` face on the header, behind the `one-account-dock`
kill switch, on for a signed-in desktop session; doors `trading-hub-card-ctrader`,
`connections-ctrader-card`, `ctrader-connect-dialog` and a `Link cTrader`
palette row, all absent for a guest, whose flag read `false`); the broker
ticket saying why the live quote is down with a `Resume` for a closed or
taken session (`1c308dd401`, `hl-ticket-quote-note`,
`hl-ticket-quote-resume`); a dollar size from the chart menu or the quick
pill reaching the Hyperliquid ticket as dollars (`47cb20cf14`); the
One-click switch reading the focused pane's own account, with
`hl-accounts-menu-one-click-hint` where that pane cannot trade
(`2611ca559d`); the heatmap keeping a typed sensitivity range across a
symbol or interval visit and its last exchange chip (`bc05d3e13a`,
`2373f3fc0b`); the Scanner following the list the Watchlist pane shows
(`fa0c8875cb`); and a replay kept, with the toast `{interval} isn't
available this far back in replay`, when the new interval's candles do
not reach the anchor (`671529a5bb`; Replay stops at a guest's
`chart-actions` wall, re-driven tonight from `Start Bar Replay`). Before
that, last
DRIVEN on 2026-11-20 against product tree `7c937b0a1f` (`origin/main`, 82
commits past `413f86e5af`), lane `18104`, a no-session lane with the backend
unreachable: the Panels menu's 17 rows; the Orderbook on HYPERLIQUID.F BTC
(`Book`, `Delta` and `DOM`, `62247.50`, `Imbalance 58.1% bid`, after the tab,
drifted hidden, was brought back); the Tape on the same market grouped by
`1s` with its docked Liquidations (`Prints`, `Levels`); no Options door; the
Watchlist row's verify-email card. Not driven: the alert delay row, CME
dollar figures and every trading surface (source only, see below). Before
that, last
DRIVEN on 2026-11-19 against product tree `413f86e5af` (`origin/main`, 184
commits past `cff04f9a01`), lane `18103`, a guest JWT with the backend
answering: the Orderbook ladder on COINBASE BTC-USD (`Imbalance 54.4% bid`,
once the tab, drifted hidden, was brought back), AAPL's Tape falling back to
`AAPL/USD` `No trades for this market`, the crypto Tape's settings holding
its per-print lines while rows are grouped (see the Tape's held settings),
and no Options door. Before that, last DRIVEN on 2026-11-18 against product tree `cff04f9a01` (`origin/main`, 79 commits past `60b7e6b190`), lane
`18103`, a guest JWT on the internal gateway: the Orderbook's Book ladder
with its imbalance line on COINBASE BTC-USD (once the tab, drifted hidden,
was brought back), NVDA's Tape falling back to `No trades for this market`,
and no Options door for a guest (see `rp-options`). Before that, DRIVEN on
2026-11-17 against product tree `60b7e6b190` (`origin/main`, 60
commits past `6bfc742bc8`), lane `18103`, a no-session lane on the internal
gateway (the backend unreachable, so no guest token; see the README's
Baseline preconditions): the Tape on COINBASE BTC-USD opening grouped by
`1s` with no preset row in `Tape settings` (see `rp-tape`), the Orderbook's
Delta with the `5 Minutes` window (see `rp-orderbook`), the Panels menu's 17
rows, Objects, and the Watchlist row raising `Verify your email to unlock
Watchlist` instead of the wall. Before that, last DRIVEN on 2026-11-16
against product tree `6bfc742bc8` (`origin/main`, 187
commits past `c7d4eccfac`), lane `18103`, a guest-JWT lane on the internal
gateway: the Tape on BINANCE.F ETHUSDT in its one grid with Group by and the
hover cards (see `rp-tape`), the Orderbook's Book and Delta on COINBASE
BTC-USD (see `rp-orderbook`), the `watchlist` wall from `Watchlist`, and the
price alert box seeded on the live price (see `rp-alerts`). Before that, last
DRIVEN on 2026-11-14 against product tree `c7d4eccfac` (`origin/main`, 62
commits past `963af59de1`), lane `18103`, a guest-JWT lane with the v2 gateway pointed at the public `wss://api.chart.ore.openmarket.xyz/v2/` (see the README's Baseline preconditions): the Panels menu's 17 rows, the Orderbook
(`orderbook-canvas`) and the Tape that took its seat printing on COINBASE
BTC-USD (`69,022.79▲`, `No liquidation feed for these markets`), and the
`watchlist` wall from its row. The first Orderbook open made vite reload the
page (see the README). Source since `963af59de1`: CME, options and US stock
books, the DOM, the delta, the Tape and the Footprint panel now print a whole
size under 1,000 with no decimals (`12`, not `12.00`), and the Delta drawer
locks its USD segment on a CME book (`aria-disabled`, tooltip `USD sizing
isn't available for CME futures. This book is served in contracts.`); the
crypto default shows neither. Before that, last DRIVEN on 2026-11-13 against product tree `963af59de1` (`origin/main`, 87
commits past `74ccd3cdcc`), lane `18103`, a guest-JWT lane: the Tape on
COINBASE BTC-USD printing with its Liquidations dock reading `No liquidation
feed for these markets`, on BINANCE.F SOLUSDT printing liquidation rows, and on
CRYPTOCAP TOTAL showing `No trades for this market` (see `rp-tape`); a Tape
closed by its `×` that a Trades pick of AAPL left closed, and the Panels row
that opened it again (see `rp-tape-closed`). Before that, last
DRIVEN on 2026-11-12 against product tree `74ccd3cdcc` (`origin/main`, 113
commits past `c2c02b7b42`), lane `18103`, a guest-JWT lane: the Orderbook on
COINBASE BTC-USD (`Imbalance 50.1% bid · 49.9% ask`, grouped at 5, no
Spread), the Tape opened on BINANCE.F ETHUSDT from Super Search's
`Liquidations` section row with its Liquidations dock shown (see `rp-tape`),
and the Alerts, Journal and Objects panels from the Panels menu with no wall.
Before that, last DRIVEN on 2026-11-10 against product tree `c2c02b7b42` (`origin/main`, 60
commits past `32dd0c6354`), lane `18103`, a guest-JWT lane. Driven that day:
the Panels menu's 17 rows plus `tb-panels-row-orderbook-on`; Tape, Alerts,
Objects, Journal, ETF screener and Market Stats open with no wall; the walls
`watchlist`, `terminal` (Scanner), `chart-actions` (Replay), `news`,
`community-chat` and `script-editor` (Editor); the Orderbook's new Spread rule
on BINANCE.F BTCUSDT, ETHUSDT and SOLUSDT (see `rp-orderbook`); the Tape with
its docked Liquidations printing on SOLUSDT. Before that, last
DRIVEN on 2026-11-09 against product tree `32dd0c6354` (`origin/main`, 60
commits past `943281a2eb`), lane `18103`, a guest-JWT lane. Driven that day: the
same seven walls (`chart-actions`, `watchlist`, `terminal`, `news`,
`community-chat`, `volume-footprint`, `script-editor`) and `tb-options-btn`'s
`terminal` wall; the Orderbook (`orderbook-canvas`, `orderbook-source-btn`),
Alerts, the ETF screener, Market Stats, Journal and Objects with no wall; the
Tape on COINBASE BTC-USD (`crypto-tape-last-price`, `tape-liquidations`, no
`tape-delay-notice`); and the heatmap popover's pills (see `rp-heatmap`).
Before that, DRIVEN on 2026-11-08 against product tree `943281a2eb` (`origin/main`, 59
commits past `dced88e06a`), lane `18103`, a guest-JWT lane. Driven that day
on BINANCE.F BTCUSDT: the Panels menu's 17 rows plus `tb-panels-row-tape-on`,
the heatmap popover's new kind pills and their `orderbook-heatmap` wall (see
`rp-heatmap`), the `watchlist` and `script-editor` walls, the Orderbook
(`orderbook-source-btn`, `orderbook-canvas`) and Market Stats with no wall.
Before that, DRIVEN on 2026-11-07 against product tree `dced88e06a` (`origin/main`, 81
commits past `8bcd72f8f5`), lane `18103`, a guest-JWT lane with the gateway
name mapped in the browser. Driven that day on COINBASE BTC-USD: the Panels
menu's 17 rows plus a `tb-panels-row-tape-on` node while the Tape was open
(see Gotchas), the seven walls unchanged (`chart-actions`, `watchlist`,
`terminal`, `news`, `community-chat`, `volume-footprint`, `script-editor`),
the rows that open with no wall (`orderbook`, `etfScreener`, `journal`,
`alerts`, `marketStatsPanel`, `volumeStats`, `liquidityStats`, `heatmap`),
the Orderbook's DOM ladder drawing live with no delay notice, and the crypto
Tape printing (`crypto-tape-last-price` `75,755.95▼`, `tape-liquidations`,
no `tape-delay-notice`). On POLYGON AAPL the Tape fell back to `AAPL/USD`
`No trades match filters` (stocks gate unrouted). Before that, DRIVEN on
2026-11-06 against product tree `8bcd72f8f5` (`origin/main`, 119
commits past `87a325f4ab`), lane `18103`, a guest-JWT lane with the gateway
name mapped in the browser. Driven that day: the guest stock Tape on POLYGON
AAPL (see `rp-stock-tape`; it mounts only with the stocks gate routed, and no
print arrived), the Panels menu on AAPL (16 rows, no `orderbook`), the crypto
Tape on COINBASE BTC-USD printing with its docked Liquidations, the Orderbook
there (`orderbook-canvas`), the `watchlist` wall from its row, and Alerts from
its seat with no wall. Before that, DRIVEN on 2026-11-05 against product tree `87a325f4ab` (`origin/main`, 123
commits past `8436920004`), lane `18103`, a guest-JWT lane. Driven that day:
the Panels menu's 17 rows on COINBASE BTC-USD, the same seven walls
(`chart-actions`, `watchlist`, `terminal`, `news`, `community-chat`,
`volume-footprint`, `script-editor`) and `tb-options-btn`'s `terminal` wall,
the rows that open with no wall (`heatmap`, `etfScreener`, `objects`,
`journal`, `marketStatsPanel`, `volumeStats`, `liquidityStats`), the Orderbook
and the Tape on BINANCE.F ETHUSDT (`orderbook-canvas`; `crypto-tape-last-price`
`2,418.50▲` with `tape-liquidations`; the Tape row took the Orderbook's place),
and Alerts from `tb-panels-row-alerts` with its History tab (no
`alert-history-undelivered` row). Before that, DRIVEN on 2026-11-04 against product tree `8436920004` (`origin/main`), lane
`18103`, a guest-JWT lane with the gateway resolving. Driven that day: the
Panels menu's 17 rows on COINBASE BTC-USD (`replay`, `heatmap`, `watchlist`,
`scanner`, `etfScreener`, `news`, `chat`, `orderbook`, `tape`, `footprint`,
`alerts`, `objects`, `journal`, `editor`, `marketStatsPanel`, `volumeStats`,
`liquidityStats`), the Orderbook on BINANCE.F ETHUSDT (`orderbook-source-btn`,
`orderbook-canvas`), the Tape printing there (`2,287.17▼`) with its docked
Liquidations (13 `tape-liquidations-row`, `Prints` and `Levels`), and the
alert create wall (`alert`). The panel source in
`215896e614..8436920004` changed no testid. Before that,
DRIVEN on 2026-11-03 against product tree `215896e614` (`origin/main`), lane
`18103`, a guest-JWT lane with the gateway name mapped in the browser (see the
README). Driven that day: every Panels row on BINANCE.F ETHUSDT (17 rows; 16
on the NYSE `SPY / GLD` formula, which offers no `orderbook` row), the same
seven walls and ten opening rows, the Orderbook ladder live on ETHUSDT, the
Tape printing (`crypto-tape-last-price` `2,251.54▼`) with its docked
Liquidations list, the markets menu's `tape-markets-follow-btn` (`Follow the
chart · Binance Futures ETHUSDT`) and its size floor with `aria-pressed`
(`all` true), and the alert create wall (`alert`). Not driven that day: the
heatmap switch's wall, the Options button, the ETF rows and the Tape's
Heatmap view. Before that, DRIVEN on 2026-11-02 against product tree
`a4488341f6` (`origin/main`), lane `18103`, a guest lane with no JWT, on a quiet machine (load 2 to 5 on 10
cores). Driven: the Panels menu's **17** rows (the Trades and Liquidations panel
is retired, `ad67d47c62`; its saved rows load as Tapes), the same seven walls
(Replay `chart-actions`, Watchlist `watchlist`, Scanner `terminal`, News
`news`, Chat `community-chat`, Footprint `volume-footprint`, Editor
`script-editor`), the ten rows that open (`ETF screener`, `Orderbook`, `Tape`,
`Alerts`, `Journal`, `Market Stats`, `Volume Stats`, `Liquidity Stats`, and
Objects without a title), the rebuilt Tape (`crypto-tape-panel`) printing on
BINANCE.F ETHUSDT (2 rows at 6 s) and on BINANCE.F SOLUSDT (25 rows at 4 s)
with its Trades and Heatmap views, its markets menu and its docked Liquidations
in both the Prints and Levels views, the Orderbook ladder on ETHUSDT and on
SOLUSDT (within 5 s, but only once the tab was visible; see Gotchas), the
`heatmap` row opening the popover whose switch raised `orderbook-heatmap`, the
Options button's `terminal` wall, the alert create wall
(`alert-list-create-btn`, `alert-add-menu`, `alert-add-menu-price-btn` raising
`alert`), the ETF screener (0 rows again) and the Objects panel's handles.
Not proven: the Tape's sound control (the panel DOM carried no `tape-sound-*`
for a guest; Super Search lists the `Tape sounds` row), and anything signed
in. Earlier, 2026-11-01 on `120d5d5d32` (`origin/main`, lane `18103`, no JWT):
every one of the then 18 guest Panels rows with the same split as before (Replay
`chart-actions`, Watchlist `watchlist`, Scanner `terminal`, News `news`, Chat
`community-chat`, Footprint `volume-footprint`, Editor `script-editor`; the
other eleven open with their `panel-header-title`, Objects without one), Tape
prints on BINANCE.F ETHUSDT (`2,253.00 SWEEP 4.5 21:46:23` rows), Orderbook
live levels on BINANCE.F ETHUSDT (`2253.18 ▲ Spread 0.20 · 0.009%`), the
heatmap popover's `role=switch` and its `orderbook-heatmap` wall, the Options
button's `terminal` wall, the alert create wall (`alert-list-create-btn` opens
`alert-add-menu`, then `alert-add-menu-price-btn` raises `alert`), and the ETF
screener (0 rows again). Not proven: Tape and Orderbook on BINANCE.F SOLUSDT
(both empty after 30 s, first with the tab hidden and then visible, before the
gateway outage below), Trades and Liquidations prints (`Waiting for trades` and
`Waiting for liquidations` after 15 s on ETHUSDT while the Tape printed). Earlier,
2026-10-29 on `78ec9625d9` (`origin/main`, lane `18103`, no JWT): every one of
the 18 guest Panels rows, with the same split as 2026-10-28. ETF
screener, Orderbook, Tape, Trades and Liquidations, Alerts, Objects, Journal,
Market Stats, Volume Stats and Liquidity Stats open with no wall. Replay,
Watchlist, Scanner, News, Chat, Footprint and Editor raise the wall, and the
`heatmap` row opens nothing. Also driven: Tape prints on BINANCE.F ETHUSDT,
Orderbook live levels on BINANCE.F SOLUSDT, the heatmap popover's new switch
and its wall, the Options button's wall, and the alert create wall. Not
driven: any panel's signed-in content, Trades and Liquidations prints (none in
10 s), and the Markets, Events, Earnings, Options flow tape and Polymarket
panels, which a guest is not offered.

## Sub-features

- `rp-orderbook` the Orderbook panel opens with Book, Delta and DOM tabs,
  shown since `72ec6f6682` as a pill switch (a 24 px track, 18 px buttons
  that keep weight 500 on or off) beside a 14 px settings gear
  (`43500825ed`).
- `rp-alerts` the Alerts panel opens, and its create menu walls a guest.
  Since `32e80f0a78` an Indicator on the chart that cannot take an alert is
  listed in the add menu as a disabled row with its reason
  (`alert-add-menu-refused-<overlayId>`; the phone sheet
  `mobile-add-alert-refused-<overlayId>-btn`), where it was left out before
  (source only, 2026-12-22). Since `38c204fabe` an unpublished script is
  listed the same way (`ks-draft-alert-row` in the script editor guide).
  Since `0dbfcddd80` and `b54ff724c6` (engine `1329.131`), signed in: the
  settings sheet adds `Ring for` (Once, 10 s, 30 s, 1 min, Until stopped),
  `Get louder` (off while Ring for is Once), `Hover pop-up`, `Add-alert
  button` and line `Thickness` (1 to 3 px), all kept on this device
  (`localStorage['alert-preferences:v1:<account id>']`, one per
  account since `3ba10957d5`); its sound field opens the
  shared sound picker. The chart menu's `Alert lines`
  submenu is gone since `ea00ce5ff0`. A fired alert's
  toast keeps ringing with a Stop button
  (`notification-alert-stop-ringing-btn`), and an alert may carry its own
  sound on this device (`alert-own-sound-field`). All source; a guest gets
  the sign-in card before any of it.
  Source, 2026-12-08 on `5affe8a380`, all signed in: a broker CFD chart
  (BlackBull, Fusion) takes alerts only behind the dark `cfd-alerts`
  flag (unminted, not a guest default; `5affe8a380`), and reads `Alerts
  aren't available on CFD charts yet.` without it; the same gate runs at
  arm, delete Undo, restore, resume and refire. Since `3cb7a82fa0`
  (source, 2026-12-09) the flag admits price alerts and alerts on a
  registry Indicator; a raw series, a script or a built-in reads `CFD
  charts take price and Indicator alerts only.` (the 2026-12-08 wording
  `CFD charts take price alerts only.` is gone), and an Indicator that
  reads volume reads `This Indicator reads volume data, which CFD_OTC
  does not provide.` On a US
  stock the ETH session hint reads `Evaluate every print, overnight,
  pre-market and after-hours included.` (`c655d2b89c`). A rules write
  carries the version it was built on; when another device changed the
  alert and this change no longer applies, the toast reads `This alert
  was changed on another device. Your change was not saved.`
  (`4123e08cf9`, `e908906adc`).
  Source, 2026-12-09 on `e86b5bebe9`: a signed-out viewer (a guest token
  counts as signed out) no longer reads `No alerts yet`. Both tabs show
  `Sign in to see your alerts` with `Your alerts are saved to your
  account.` (`alert-list-signed-out`) and a `Sign in` button
  (`alert-list-sign-in-btn`) that raises the `alert` wall, and no alert
  read goes out (`a6271752c0`, `src/components/alert/AlertListView.vue`).
  Signed in, a failed first read shows `Couldn't load your alerts` with
  `Retry` (`alert-list-load-failed`, `alert-list-retry-btn`), and a
  failed first History page `Couldn't load alert history`
  (`alert-list-history-load-failed`, `alert-list-history-retry-btn`); a
  loaded empty list still reads `No alerts yet`. A fired alert shows its
  toast in every visible tab while the fire is under 10 s old and rings
  in one tab only; when every tab is hidden one tab presents it, and a
  fire read elsewhere stops a waiting tab (`085405b9f6`, `4abf8d8003`,
  `src/utility/kscript-alert-event-ledger.util.ts`).
- `rp-tape-sound` a Tape's sound control (the prediction Tape's settings
  drawer; the `Tape settings` menu that the crypto and stock Tapes share,
  `StockTapeSettingsMenu` behind `stock-tape-view-btn`; the fallback
  `CEXTradesStream`) opens the shared
  `SoundPicker` for a line: 44 sounds in 7 group tabs, a 3x2 tile grid
  with page dots, an extras footer, and a fixed size (`0dbfcddd80`).
- `rp-alert-fired-row` signed in, every fired alert is one two-line row
  with a leading mark (up, down, channel inside, channel outside, or a
  check for a joined rule; `src/components/alert/FiredAlertMark.vue`,
  `8cfa22873e`) in the bell, the toast and History (`alert-history-row`);
  a fired crossing reads `Crossed above` or `Dropped below`, keeps its
  interval, and a re-arm opens on the fired condition (`680cc5eb50`); a
  row fired the instant it was set is named by its alert (`5c8b87510d`);
  with several chart tabs open an alert rings once (`bd3e20dce0`). Enter
  in a one-line field of the quick alert window or the create form presses
  Set alert (`alert-dialog-set-btn`; `7412fb99a4`). Source only
  (2026-12-11, `61e5181b22`); never press Set against production.
  Since `3d5d27de25` an alert edit opens on its stored level, with every
  stored digit when the form's own print would round it (`0.01216`, not
  `0.0122`; a prediction market in chance points), and a Save with no
  change keeps the stored number; a number field focused and left with
  no typing writes nothing (`storedAlertLevelText` in
  `src/utility/alert/alert-price-tick.util.ts`, `PropsNumberField.vue`;
  source only, 2026-12-20).
- `rp-alert-sentence` (`90d42f7944`, `ce5bbfce69`) signed in with Ask's
  `pick` lane open, the Alerts panel has a box `Alert me when...`
  (`alert-sentence-box`, `alert-sentence-input`) above its search, the
  quick alert window has one under its `Alert me when` lead
  (`alert-dialog-sentence`), and Super Search lists `Type an alert in
  your own words`. A read shows a card (`alert-sentence-card`: `Alert:
  <what>`, the terms line, `Set alert` `alert-sentence-set-btn`,
  `alert-sentence-edit-btn`, `Create manually`) with a `Preview` line on
  the chart, a refusal (`There is no alert for that yet` and others), or
  `Could not read that just now` with `Try again`. An empty list shows
  `Suggested for this chart` (`alert-suggested`) in place of `No alerts
  yet`. Since `40e6117d25` a single level that already holds shows
  `<condition> now, so this alert fires as soon as it is set.`
  (`alert-create-already-met-hint`, `alert-dialog-already-met-hint`).
  Since `a6f655b023`, `8a945fbd3f`, `77a6c21179` and `46f0281b53` a fired
  alert names what it measured (`RSI crosses above 32.84`), its note sits
  on a line of its own in the toast, a coin amount names the market's
  coin (`95,210.12 BTC`), and a fired History row keeps its value in view.
  Source only (2026-12-10, `bf129a8550`; `src/components/alert/sentence/`;
  product doc `docs/features/alerts/alert-sentences.md`). A guest gets
  none of it: a check that `type an alert` lists no such row and that
  `alert-list-signed-out` shows with no `alert-sentence-box` is the guest
  half. Never press `Set alert` against production.
- `rp-objects` the Objects panel opens for a guest; a guest can put drawings
  in a folder, and a collapsed folder stays folded across a panel close, a
  tab switch and a reload. Since `6bc0927ec0` picking a saved view
  (`objects-views-trigger-btn`) brings back a drawing deleted after the
  view was saved, under a new id, on the market the view was saved on
  only; a view saved before the change takes its market at the first
  pick that restores something. Source only (2026-12-12, `4feda540a8`;
  `src/utility/objects/object-tree.util.ts`): draw, save a view, delete
  the drawing, pick the view and reload, then pick it on another market
  and expect no copy.
  Since `a49b9d54eb` a visible drawing's or indicator's glyph takes that
  object's own colour, in the list and the detail rail; hidden objects,
  heatmaps and sources stay grey. Since `dd9d4762f8` rows glide only during
  a drag; a chart switch swaps the list at once. Source only (2026-12-24).
  Guest recipe: draw a line, colour it, open Objects, then hide the line.
- `rp-close-x` (`f5e36a8626`) every dock panel head ends in the same 16 px
  close X: `panel-header-close-btn`, `objects-close-btn`,
  `watchlist-pane-close-btn`, `journal-close-btn`, `topic-feed-close-btn`.
  Source only (2026-12-24, `src/components/panels/PanelCloseButton.vue`).
- `rp-add-alert-on` (`d46c7a509c`) the price pane's right-click menu row
  `Add alert on` (`chart-ctx-add-alert-on`) opens a list of `Price`
  (`chart-ctx-add-alert-on-price`) and every indicator on the chart, the
  ones in lower panes too (`chart-ctx-onchart-alert-<id>`). One that takes
  no alert is greyed (`aria-disabled`) with the reason in its `title`. The
  row is still absent when nothing on the chart can alert. Source only
  (2026-12-24, `src/components/chart/ChartContextMenu.vue`). Guest recipe:
  add EMA and RSI beside VWAP, open the submenu, and expect VWAP greyed.
- `rp-ticket-exits` (`7f13ca7494`, `4a73ee1809`; a connected trading
  account) an order that only reduces a position goes out without the stop
  and target kept from the last trade, and the ticket says so; exits typed
  for this order still go, except on CME brokers. While positions are still
  loading the button reads `Loading positions…`, and an order from the
  chart's right-click menu opens the ticket and sends nothing. Source only
  (2026-12-24, `src/components/hyperliquid/trade/HLTradeTicketPanel.vue`).
- `rp-etf` the ETF screener opens with its column sets. Since `961829dda2`
  and `2a86fdf129` it is the Screener, one panel for every market (stocks,
  ETFs, crypto coins, CEX pairs, DEX pairs and wrun, plus heatmaps of
  stocks, ETFs and coins). Since `411fa4741d` the three crypto markets
  read `Cryptocurrencies`, `Perps & spot` and `Memecoins`; the ids
  `coins`, `cex` and `dex` in `screener-market-<id>-btn` are unchanged, and Super
  Search still finds them by the old names (`crypto coins`, `cex pairs`,
  `dex pairs`, `solana tokens`). Since `94fbb87bd2` a Memecoins price
  names its quote token (`0.0₇2991 SOL`; a USDC or USDT pool reads a bare
  dollar price), a pair under a day old shows its change since launch
  (`+1.2M%`, the whole figure on hover), and the Cryptocurrencies table
  lists no stock tickers. Since `fae20a1456` a coin's price comes from
  its busy market, not a barely traded USD pair (source only,
  2026-12-22). Since `5f7282683d` a figure that cannot be true
  (past its ceiling, or not a number) is `—` in the table, the heatmap
  and the CSV, and Futures drop a return of -99% or less. Source only
  (2026-12-21, `bf2f6b1f7b`); recipe: with `{"screener-all-markets":true}`, open `screener-market-dex-btn`, expect
  `Memecoins` and a Price cell ending in ` SOL`, then type `dex pairs` in
  Super Search and expect `Screener: Memecoins`. The stored type, the pin and the Panels row
  keep their names (`EtfScreener`, `tb-panels-row-etfScreener`), but the
  title reads `Screener` and the panel opens on the last view
  (`localStorage['kiyo.screener.view.v1:guest']`, or the account id
  signed in, since `3ba10957d5`), so `etf-screener-panel` shows
  only on the ETFs market. Other markets use `screener-panel`,
  `screener-body`, `screener-filters-btn`, `screener-columns-btn`,
  `screener-interval-btn`, `screener-tab-<id>-btn`,
  `screener-screen-<id>-btn`, `screener-sort-<key>-btn`,
  `screener-row-<id>`, `screener-count`, and the heatmap
  `screener-heatmap` with `screener-heatmap-tile-<id>`. A guest opens it
  (`available: always`). New doors: the top bar's `Products` button
  (`nav-products-door`, desktop only) opens `nav-products-menu` with
  `ETFs`, `World` and `Calendar` for every reader, guests included
  (`nav-products-etfs-btn`, `nav-products-markets-btn`, which kept its id
  when the row was renamed from `Markets` in `e97965bf28`, and
  `nav-products-calendar-btn` since `ee79749bba`; they open full pages, see
  `rp-markets-pages`), then, signed in only, `Options`
  (`nav-products-options-btn`; since `d541356d07` there is no `Tools`
  head; a rule follows a row only when another row comes after it,
  `NavProductsMenu.vue`), then `Screeners`
  (`screener-market-<market>-btn`) and `Heatmaps`
  (`screener-heatmap-<market>-btn`); Super Search lists `Screener:
  <market>`, `Heatmap: <market>` and each ready-made screen (desktop
  only). With the `integrations` flag on, `Integrations`
  (`nav-products-integrations-btn`) is the menu's last row, see
  [Super Search](./super-search-and-settings.md) `integrations-door`. The
  docked header's `Open as a page` (`screener-open-page-btn`)
  opens `/screener/<market>` or `/heatmap/<market>` (`screener-page`,
  `screener-page-back`); bare `/screener` opens the last view, bare
  `/heatmap` opens `/heatmap/coins`, any other tail its bare form, and a
  phone goes to `/`. A row on the page opens the chart with the panel
  docked. Source only (2026-12-10, `bf129a8550`;
  `src/components/screener/`, `src/pages/screener/ScreenerPage.vue`,
  `src/components/GlobalNav/NavProductsDoor.vue`; product doc
  `docs/features/search/screener.md`). The page routes carry
  `authorized: true`; the guard source lets a guest stay, but that is not
  driven. **Since `5b6ec31b69` every market beyond ETFs is dark behind
  `screener-all-markets`** (unminted, absent and guest read off). With it
  off the panel still reads `Screener` but always shows
  `etf-screener-panel` (the saved view is kept, not shown;
  `src/components/screener/ScreenerPanel.vue`); there is no
  `screener-market-btn`, no heatmap and no `screener-open-page-btn`;
  Super Search lists no `Screener: <market>` or `Heatmap: <market>` row
  (the bare `Screener` row and the ETF screens stay); every `/heatmap/*`
  and every `/screener/<market>` but one ends on `/`. **Since
  `687680df06` `/screener/etfs` opens for everyone with the flag off, a
  guest included** (`src/router/guards/screener-page.guard.ts`; any letter
  case is rewritten to lower, a phone still goes to `/`). That page shows
  the ETF table alone, keeps its search text in the address
  (`etf-screener-search-input`, `?q=<text>`), opens a row's fund page
  (`/etfs/<TICKER>`), while a row in the docked panel still opens the
  chart, and its `screener-page-back` returns to the ETF page it came
  from. Bare `/screener` opens the last view, so a saved view other than
  ETFs ends on `/`; and `nav-products-door`
  holds `ETFs`, `World`, `Calendar` and, signed in, `Options`. Since `f8cc061254`
  the door shows for every desktop reader (`offered` is only the panel's
  `canOffer`, `NavProductsDoor.vue`), so a guest gets a `Products`
  button with `ETFs`, `World` and `Calendar` (source, 2026-12-16,
  `435636987f`; before `f8cc061254` a guest had no door). Since
  `f94dc856ec` a column heading or a Columns row too narrow for its name
  shows the whole name in a tooltip on hover or focus, and one that fits
  shows none (`src/components/common/CutLabel.vue`).
  To see the markets, set `localStorage['kiyo.flag-overrides']` to
  `{"screener-all-markets":true}` and reload; the override is read only
  on a dev build or for an internal role (`src/store/feature-flags.ts`),
  so it works on a `control-kiyotaka` lane. Since `f62193e7f4` the ETF
  table's daily fund columns stay hidden until daily data exists. Source
  only (2026-12-11, `61e5181b22`). Since `c7de00e060` the ETF screener's
  foot reads `Prices as of <day>` with no delayed note, and the ETF
  screener and the ETFs heatmap re-read every minute (every 5 minutes
  past 500 loaded rows; stocks stay at 5) between 09:45 and 17:30 New
  York on NYSE session days (`src/utility/screener/us-snapshot-refresh.ts`,
  `src/utility/screener/format.ts`). Source only (2026-12-13,
  `597a708095`); the cadence shows only as a network read in that window.
- `rp-markets-pages` (`f8cc061254`, no flag) full pages (World, one page
  per country, ETFs and the Calendar page, the last two below) open to
  every desktop reader, guests included (`meta.authorized` gives a guest
  the guest pass its reads need; a phone is sent to `/`;
  `src/router/guards/market-pages.guard.ts`). **Since `e97965bf28` the
  Markets page is World at `/world`** (the route is still named `Markets`,
  the root testid is still `markets-page`, the title reads `World`), and a
  country is `/world/<slug>`. Gone with it: the heat-map hero
  (`mh-hero-map`) and the US stocks, US Treasury yields and ETFs sections.
  The page reads, in order:
  - the globe hero (`world-hero`): six measure buttons (`world-measure`
    with `data-measure` and `aria-pressed`, group `Measures`: `Growth`,
    the default, `Inflation`, `Interest rate`, `Unemployment`, `Debt`,
    `Stocks today`), the scale `world-scale`, and the globe, a
    `<canvas role="img">` named `The world, coloured by <measure>`. A
    country cannot be picked through the canvas by handle: use the list
    (`world-list`, `world-row` with `data-country` and `aria-pressed`, ten
    largest economies, or the index countries under Stocks today).
    Pointing at a row turns the globe and shows the hover card, which has
    no testid (`.world-globe__tip`); a press picks the country, a second
    press clears it. The picked country's line is `world-selection`
    (`world-selection-name`, `world-selection-open` `Open <country>`);
    with none picked its door is `world-selection-all` `All <n>
    countries`.
  - Economy (`markets-section-economy`, rows `economy-hub-row`, door `All
    <n> countries`, open `Fewer countries`), then `markets-section` with
    `data-sec` `indices`, `forex`, `crypto` and `futures` (never for a
    guest). The jump row is `markets-jumps` (`markets-jump`, `data-jump`)
    and names only the sections drawn. `#economy` lands on Economy closed,
    `#countries` open; a row opens that country's page at `#cp-economy`.
    `All indices`, `All futures` and `All pairs` open the chart with
    `?symbolSearch=indices|futures|forex`.

  A country page (`src/pages/markets/CountryPage.vue`, `country-page`,
  part bar `cp-part-nav`, parts `cp-part-<part>`) has a hero (`cp-hero`,
  `cp-hero-period`, `cp-hero-exchange`, `cp-hero-decision`, `cp-glance`),
  Since `567724c7b5`, `c87bf71ec9` and `d21e7e1f53` (source) the hero names
  the next importance-3 release still to come (else importance 2, else the
  newest past one), an importance bar carries a hover title equal to its
  label (`Importance {n} of 3`), and a row shows a revised previous figure
  and a tentative release's time.
  Today (`cp-part-today`, element id `cp-today`), This week (`cp-part-week`,
  `cp-week-tab`, `cp-week-day`, `cp-week-more`, and the door `cp-week-door`
  `Calendar`, which opens the Calendars panel for a reader who has it and
  the Calendar page for everyone else), Economy (`cp-part-economy` holding
  `cp-economy`: six figures, a history with Compare `cp-compare-button`
  and `cp-compare-menu`, `cp-line-chart`, `cp-pick-row`, the tables
  `economy-tab-strip`, `economy-country-numbers`, `economy-table-row`, and
  `All <n> numbers` `cp-economy-door` opening a list with
  `cp-economy-find`), Stocks (US only, `cp-part-stocks`, `cp-stocks-map`),
  Rates and currency (`cp-part-rates`, `cp-yield-curve`) and ETFs and
  futures (US only, `cp-part-funds`); the address hash is the element id
  (`#cp-economy`); a part with nothing to show folds away, and a country
  with nothing at all goes to `/world`. Economy row names are in title
  case with the country cut off the front (`cbbf245227`), and a number is
  matched by any code of its series, so a euro-area member shows the euro
  rate (`1058c01798`).

  The shared frame's bar (`MpPageFrame`) is the OpenMarket logo
  (`mp-page-logo`, a link to the landing site in a new tab), the title and
  the country button (`mp-country-button`, `mp-country-menu` with
  `mp-country-search`, `mp-country-row`). **There is no Back button since
  `c24cb30786`** (`mp-page-back` is gone): the browser's own Back leaves a
  page and returns to the place it was scrolled to. The chart a page was
  opened from, where a market press opens, rides in the history entry's
  state (`mpOrigin`), so the address no longer carries `workspace` and
  `chart`; an old link's keys are read once and dropped. Every old address
  redirects in one hop: `/markets` to `/world`, `/markets/us` to
  `/world/usa`, `/markets/world` or an unknown word to `/world`,
  `/economy` to `/world/usa#cp-economy`, `/economy/<slug>` to
  `/world/<slug>#cp-economy` (an unknown word to the US one),
  `/economy/countries` and `/economy/world` to `/world#countries`.
  **On a lane the address loses `/chart`:** `127.0.0.1` and `localhost`
  are root hosts like `openmarket.xyz`, so World, country and ETFs
  addresses are rewritten to `/world`, `/world/<slug>` and `/etfs` (off
  only if the `root-addresses` flag is minted off;
  `src/router/home-address.ts`). Both forms open; assert the pathname
  without the base. Since `b5470a23de` the Calendar page is a root
  address too: `/calendar` and its tabs, and `/chart/calendar` redirects
  to `/calendar` (driven 2026-12-18 on `e807755591`).

  Doors: the Products menu's `World` row (the testid is still
  `nav-products-markets-btn`) and Super Search's `World` (`open-markets`,
  still found by `markets`) and `Economy` (`open-economy`, to
  `/world#economy`), desktop only. The pages keep their last answers on
  the device (IndexedDB `kiyo-market-pages`), so a second visit paints at
  once. Source only (2026-12-16, `435636987f`; product doc
  `docs/features/search/markets-pages.md`). Guest recipe at 1440x900: open
  `/chart/world`, expect `/world`, `markets-page`, `world-hero`, `Growth`
  pressed, ten `world-row`, no `mp-page-back` and no Futures section;
  press `world-row[data-country=US]` and expect `world-selection-open`
  `Open United States`; press `world-measure[data-measure=stocks]` and
  expect the list to change; press `world-selection-open` and expect
  `/world/usa` with `country-page`. Then open `/chart/markets/us` and
  expect `/world/usa`, `/chart/economy` and expect
  `/world/usa#cp-economy`, `/chart/economy/countries` and expect
  `/world#countries` reading `Fewer countries`; at a phone width expect
  `/`.

  **The Calendar page** (`ee79749bba`, no flag, route `Calendar`) is
  `/calendar` (Economic), `/calendar/earnings`, `/calendar/dividends` and
  `/calendar/ipos`; any other tail goes to `/calendar`. It is open to a
  guest, unlike the Calendars panel (`rp-calendars`). Root
  `calendar-page`; tabs `cal-tabs` with `cal-tab-<econ|earn|div|ipo>`
  (`Economic`, `Earnings`, `Dividends`, `IPOs`, the current one
  `aria-current="page"`); a country menu on Economic only
  (`calendar-page-country`, `?country=jp`); a lead (`cal-lead`); a week
  strip on every tab but IPOs (`cal-week`, `cal-week-prev`,
  `cal-week-next`, `cal-week-day` with `data-day`, `cal-week-more`); and
  the list (`cal-list`, `cal-list-search` reading `Search events` or
  `Search companies`, `cal-list-count`, `cal-list-row`, the filters
  `cal-list-seg-<id>`: High, Medium and high (the default) and All on
  Economic, Large companies and All on Dividends, Upcoming and Listed on
  IPOs; nothing found reads `cal-list-empty`). Loading and failure are
  `mp-state` and `mp-state-retry`. **Since `30352a127c` the search and the
  one segment sit on the week's head line** (`cal-controls` inside
  `cal-week-controls`, between the title and the pager; IPOs, which has no
  week, keeps them on the list line with the search first, and under
  820 px they take their own line), and Economic importance is a level:
  `cal-list-seg-h`, `cal-list-seg-mh` and `cal-list-seg-all` read `High`,
  `Medium` and `Low`, each lighting its level and every one before it as
  one pill (`aria-pressed`), `Medium` (`mh`) the default
  (`src/components/calendar-page/CalControls.vue`, source only,
  2026-12-19). Releases with no time of day are drawn on their day and
  listed first, a printed release is never named as still to come, and
  the Earnings pager steps as far forward as Dividends (`25d80968f3`,
  `67046dbaff`, `13e710c439`, source; they need rows); since
  `29013f211c` a release with no time of day pressed onto a daily or
  longer chart frames the candle of its own publisher date (14:30 UTC of
  that date), where a viewer east of UTC used to get the candle before,
  and its pop-up date is the UTC date; intraday charts are unchanged
  (`drawnInstant` in `market-events.util.ts`, source only, 2026-12-20).
  The ids
  `cal-list-seg-<id>` and `mp-state-retry` are built from props, so a
  plain source grep for them finds nothing. Doors: the Products menu's `Calendar`
  row (`nav-products-calendar-btn`), a country page's `cp-week-door`, and
  Super Search: a reader without the Calendars panel, a guest included,
  gets four rows (`open-calendar-<econ|earn|div|ipo>`: `Economic
  calendar`, `Earnings calendar`, `Dividend calendar`, `IPO calendar`)
  that open the page on that tab; a reader with the panel gets one row
  `Calendar` (`open-calendar`) beside the panel's own four. Source only (2026-12-16, `435636987f`;
  `src/pages/calendar/CalendarPage.vue`, product doc
  `docs/features/search/calendar-page.md`). Guest recipe: Products, then
  `Calendar`, expect `calendar-page` with `cal-tab-econ` current; press
  `cal-tab-earn` and expect `/calendar/earnings`; press `cal-tab-ipo` and
  expect no `cal-week`; open `/calendar/xyz` or `/chart/calendar` and
  expect `/calendar`; type `calendar` in Super Search and expect the four
  rows. Driven 2026-12-18 on `e807755591`, a no-session lane with the
  backend unreachable: `/calendar` drew `calendar-page` with `cal-tab-econ`
  `aria-current="page"`, `cal-week` (`Dec 14 to 20`) and the three
  `cal-list-seg-<h|mh|all>` filters, but no `cal-list-row`, no week rows
  and no `mp-state-retry` after 15 s; `cal-tab-earn` went to
  `/calendar/earnings`; `/chart/calendar` and `/calendar/xyz` landed on
  `/calendar`. A cold load draws skeleton bars at filled sizes while the
  read is out, and a copy of the same week up to 7 days old is drawn until
  the fresh answer lands (`b5470a23de`, source). The economic and
  central-bank ratings on `cal-week` and the rows were hidden by
  `c6a535695d` and shown again by `4d68cb07a0`, so they show as before
  (source; not seen tonight, the rows never loaded).

  **The ETFs page** (`e8b78589ed`, no flag, route `Etfs`) is a third
  page under the same guard and frame: `/etfs` (`etf-page`, body
  `ep-body`) is the US page, `/etfs?country=<eu|ca|jp|au|in|tw|cn|hk|kr>`
  a non-US market; an empty, unknown or upper-case code and `us` are
  rewritten in place; since `c24cb30786` an old link's `workspace` and
  `chart` keys move into the history entry's state. Since
  `c2f42f95b6` the page is a few full-width pieces with no boxed cards,
  one shape for every market, and the `d6a48d4bcd` handles (`ep-us-hero`,
  `ep-heat-map`, `ep-breadth`, `ep-net-flow`, `ep-top-gainer`,
  `ep-bar-cards`, `ep-fund-table`, `ep-intl-hero`, `ep-largest-fund`,
  `ep-median-fee` and the rest) are gone. The US page reads, in order:
  the bar's `Open the Screener` (`ep-open-screener`), the hero (`ep-hero`:
  a round flag, `Held in US ETFs` and the figure `ep-figure`,
  `ep-hero-fig`), the day's moves (`ep-moves`, `ep-moves-down`,
  `ep-moves-up`), the wall of tiles (`ep-wall`, `ep-wall-group`,
  `ep-tile`, See all `ep-wall-door`; a hover shows `ep-hover-card`), the
  money (`ep-money`, `ep-bubbles`), companies (`ep-companies`,
  `ep-company`, `ep-company-segment`), ready screens (`ep-screens`,
  `ep-screen`, `ep-pane`, `ep-pane-row`, `ep-pane-door`) and countries
  (`ep-countries`, `ep-country`). A non-US page (`bddefa8de1`) carries
  its flag beside `Held in <country> ETFs` and a figure in its own
  currency (`… CAD`), the same moves and wall coloured by the funds' NAV
  change, no See all and tiles that open nothing, companies, and two
  tables (`ep-open-table`, `ep-open-row`: Largest funds and Lowest fees);
  it has no `ep-open-screener`. China, India and Taiwan have no fund
  sizes, so their hero reads `<country> ETFs` over a fund count. The bar
  line is `<n> funds · Prices as of <day>` (US) or `· NAV as of <day>`.
  The country menu here is the plain one (no `mp-country-search`). Since
  `687680df06` a US fund opens its own page (`/etfs/<TICKER>`, below), and
  See all, a screen and `Open the Screener` open `/screener/etfs`; before,
  all of them opened the chart. Reads are `GET
  /etf/page` and `/etf-intl/page?market=XX`; the US page re-reads every
  minute in US market hours while the tab is visible. Loading reads
  `Loading ETFs…`, a failure `Couldn't load ETFs` (`mp-state`
  `data-state="failed"`, `mp-state-retry`). Doors: the Products menu's
  first row and Super Search `ETFs` (`open-etfs`, aliases `etfs`, `etf
  page`, `funds`, desktop only). This is not the ETF screener panel. Since
  `84441433a5` release 4.66.0 has a launch window, which opened once on a
  computer for a signed-in account older than a week, and since release
  4.69.0 opens only from `release-notes-watch-btn` on 4.66.0 in Settings >
  Release notes, on a computer, signed out too
  (`etf-launch-hero`, `Over <n> ETFs across nine markets.`,
  `release-spotlight-etf-page-open-btn` `Open ETFs`,
  `release-spotlight-etf-page-not-now-btn` `Not now`); it also stays in
  the Release notes page. Source only (2026-12-16, `435636987f`;
  `src/pages/etfs/EtfPage.vue`, product doc
  `docs/features/search/etf-page.md`). Guest recipe at 1440x900: open
  `/chart/etfs`, expect the address `/etfs`, `etf-page`, `ep-hero` reading
  `Held in US ETFs`,
  `ep-wall`, `ep-money` and `ep-open-screener`; pick Canada in
  `mp-country-button` and expect `?country=ca`, `ep-hero` with a `CAD`
  figure, `ep-wall` with no `ep-wall-door`, `ep-open-table` and no
  `ep-open-screener`; open `?country=CA` and expect `?country=ca`; at a
  phone width expect `/`.

  **A US fund's page** (`687680df06`, no flag, route `EtfFund`) is
  `/etfs/<TICKER>` (1 to 12 letters, digits, dots or dashes; `/etfs/ivv`
  reads as IVV and keeps its address; any other tail goes to `/etfs`),
  for a guest and a signed-in reader on a desktop; a phone goes to `/`.
  The bar has `ef-back`, the fund search and `ep-open-screener`. The
  search (`ep-fund-search-input`, placeholder `Search funds`, also on
  `/etfs`) drops `ep-fund-search-results` with `ep-fund-search-row` rows
  and `ep-fund-search-all` (`See all <n> in the Screener`, to
  `/screener/etfs?q=<text>`); a miss reads `No fund matches “<text>”`
  (`ep-fund-search-none`), a failure `Search did not load`
  (`ep-fund-search-failed`, `ep-fund-search-retry`). The page reads, in
  order: the head (`ef-head`, `ef-head-ticker`, `ef-head-name`,
  `ef-head-fig`, and `ef-open-chart` `Open chart`; a figure it does not
  know is left out), the price (`ef-price`, the `ef-range` pills,
  `ef-price-change`, `ef-line`), returns (`ef-returns`), holdings
  (`ef-holdings`, `ef-holding`, `ef-holdings-more`, `ef-holdings-next`
  `Show 50 more`, with Assets and Countries as `ef-split-row`), `Money in
  and out` (`ef-money`, `ef-flows`), dividends (`ef-dividends`,
  `ef-payout`) and About (`ef-about`, `ef-fact`). States sit in
  `ef-state`: `Loading <TICKER>…`, `Couldn't load <TICKER>` with
  `ef-state-retry`, and `No fund with the ticker <TICKER>` with no chart
  button. A failed price read alone shows `ef-price-failed` and
  `ef-price-retry`. Doors in: a fund on the US ETFs page, a search result,
  a row on the Screener page. Source only (2026-12-17, `a3d2fa60f4`;
  `src/pages/etfs/EtfFundPage.vue`, product doc
  `docs/features/search/etf-fund-page.md`). Guest recipe at 1440x900: open
  `/chart/etfs/IVV`, expect `/etfs/IVV` with `ef-head`, `ef-price`,
  `ef-holdings` and `ef-about`; open `/etfs/ZZZZ` and expect `No fund with
  the ticker ZZZZ` and no `ef-open-chart`; open `/etfs/IVV/holdings` and
  expect `/etfs`; type `gold` in `ep-fund-search-input`, press
  `ep-fund-search-all`, expect `/screener/etfs?q=gold`, then
  `screener-page-back` and expect the fund page; open `/screener/stocks`
  and expect `/`.

  **The pages keep their place** (`fb99f29da6`): Back returns to the same
  Economy list, words and tab on a country page, the same screen on the
  ETFs page, and the same week, words and filter on the Calendar page. The
  Calendar's week strip names a forecast (`Forecast 4.9%`, `95d9480c7d`).
  On a country page a release due now reads `Waiting for the number` until
  its figure lands, and a signed-in reader who still owes the CME terms
  gets `mp-cme-terms-door` with `mp-cme-terms-accept` where Futures go
  (`af36d8ff43`). Source only (2026-12-17, `a3d2fa60f4`).
- `rp-heatmap` the heatmap seat opens an on and off switch.
- `rp-options` the Options button opens the Options panel (signed-in).
  Since `2d36de9553` and `dbb88b9bd5` an arrow beside it,
  `tb-options-desk-arrow` (`Open the Options page`, not in compact mode),
  opens the Options desk. `/options` (alias `/options/chain`, route
  `OptionsChain`) is now the Options main page with no `symbol` in the
  query (`options-main-page`: `Search a stock, a future or a coin`, the
  chips All, Stocks and ETFs, Futures and Crypto, `Recent` and `Popular`
  tiles `options-main-tile-<venue>-<root>`) and the desk with one
  (`options-desk-page`: Strategy, Levels, Volatility and Flow,
  `options-desk-back`, `options-desk-see-on-chart`). The old full chain
  moved to `/options/all-expiries` (`OptionsChainAll`). Super Search adds
  `Options` (signed in) and `Options desk` (while the chart's market has
  options). A guest at `/options` meets the route guard, which reads the
  signed-in session (the sign-in page since `d541356d07`, see below), and
  the guest gate from the arrow. Source
  only (2026-12-10, `bf129a8550`; `src/pages/options/OptionsEntryPage.vue`,
  `src/router/guards/option-chain.guard.ts`; product doc
  `docs/features/search/options-desk.md`). **Since `c9cdc86e7f` the
  `options-desk` flag is graduated and gone:** the desk and the main
  page open for a signed-in session once its flag answers (`opra`,
  `options-payoff-table`) are in (`isOptionsDeskEnabled`,
  `src/utility/options/desk/options-desk-gate.util.ts`); a guest never
  sees them. Until the map lands, or after a failed flag fetch, Super
  Search lists neither `Options` nor `Options desk`; since `7cf8c603d2`
  `tb-options-desk-arrow` is there for every signed-in session from the
  first frame and its press meets the route guard (source only,
  2026-12-22) (`src/composables/superSearch/providers/options-desk.ts`;
  the panels provider's `Options` panel row stays for a signed-in
  session). The route guard waits for the map, so `/options` opens the
  desk; only after a failed fetch do `/options` and `/options/chain` move
  to `/options/all-expiries` with the same query
  (`src/router/guards/options-desk.guard.ts`), the every-expiry chain page
  with no link to the desk. Source only (2026-12-21, `bf2f6b1f7b`). A guest at `/options`, `/options/chain` or
  `/options/all-expiries` is sent, whatever the flag, to the sign-in page
  (`Auth`, replacing the entry) with `redirect` set to the full address,
  so signing in opens the link with every key it carried; before
  `d541356d07` that guest got Error404. The session guard runs first
  (`beforeEnter: [optionChainRouteGuard, optionsDeskRouteGuard]` in
  `src/router/routes.ts`). Since `d541356d07` a desk link may carry
  `?move=` (`down-10-5`, `down-5-2`, `flat-2`, `up-2-5` or `up-5-10`):
  the desk opens its Strategy finder on that zone and drops the key from
  the address, and a value outside the list marks the link repaired
  (`src/constants/options-desk.constants.ts`). The desk recipe
  needs only a signed-in session since `c9cdc86e7f`: no override, and a
  local override answers only its own key. Since `4a210346c3` the Options pages' search covers every
  exchange. Since `18619218fb` each main-page tile is 222 px high in
  every state with a logo, the price, a triangle and percent, a day line
  on a dotted baseline with a dot, and one expected-move sentence
  (`options-main-tile-logo`, `-price`, `-change`, `-spark`, `-dot`,
  `-move`; shelves `options-main-recent` and `options-main-popular`;
  `src/components/options/main/OptionsMarketTile.vue`); a refresh paints
  the account's kept copy dimmed and firms each part in place (a guest
  has none). Source only (2026-12-13, `597a708095`). Source only (2026-12-11, `61e5181b22`; the sign-in redirect,
  `move` and the Products order 2026-12-12, `4feda540a8`).
  Since `b29b14ac17` every Options door carries the chart it came from
  (`workspace` and `chart` keys): the Products `Options` row, both
  Super Search rows and the links between the desk and the
  every-expiry page, so `options-desk-back`, See on chart and the
  every-expiry page's Back (`options-chain-page`) return to that chart,
  not `/`, and switching the underlying keeps it. Super Search's
  `Options` row needs a signed-in session and both rows need the desk's
  flag answers in.
  Since `2460bbfe71` the chain's Strike heading is a button
  (`option-chain-strike-sort-btn`, `Reverse strike order`, with an arrow
  and `aria-sort`) that reverses the strikes in the Options panel and on
  `/options/all-expiries`, kept in
  `localStorage['kiyotaka:option-chain:strike-order']`; the desk ladder
  is not touched. Since `bf03bf9b1e` the desk's Volatility By strike
  curve (`options-desk-curve-chart`) is the put colour left of the
  forward and the call colour right of it, with `Puts` and `Calls` words
  (`options-desk-curve-side-<id>`) dropped where they would leave the
  plot; since `4cd1aa2a35` its y labels stand in their own column. Since
  `29300463c8` the desk, the main page and their panels use one fixed
  green and red (`--market-up-ink`, `--market-down-ink`), not the chart
  theme's candles; the Options panel keeps the theme's pair. The Options
  launch window is gone (`72e93371a2`; source, 2026-12-27) and release 4.65.0
  is text only. Source only
  (2026-12-14, `d6a48d4bcd`); all of it needs a signed-in session, and
  the flag for the desk parts.
  Since `5bb4b10984` the desk's chain takes the width its shown columns
  need (at rest still `clamp(560px, 48.5%, 660px)`), and a drag line
  (`options-desk-split`, a `role="separator"` strip on the views' left
  edge) resizes it live, stopping at 560 px for the chain and 700 px for
  the views; a double click resets it. The width is kept in
  `localStorage['kiyotaka:options-desk:chain-width']`. The views
  toolbar's last control is Close (`options-desk-views-close`, an X named
  `Close`): it removes `options-desk-lens-body`, lights no view name, lets
  the ladder span both toolbars and writes `views=closed` to the address
  and `localStorage['kiyotaka:options-desk:views-closed']` (`1`). A press
  on Close, or on a view name, a price in the chain (Strategy) or a strike
  that reopens the views, is a history step, so Back undoes a close; only
  such a press writes or removes the key. Since `8b24ad3ad9` a contract
  the page shows by itself (a link's `option`, a search pick) opens the
  views in place with no step. Any other `views` value is dropped and
  marks the link repaired. A new visit by a link with no `views`, `move`,
  `option` or non-default view opens the way the browser last left it, so
  clear both keys before a desk recipe; a reload, or Back onto an entry the
  desk already showed, follows that entry's address instead (`88bf3053a8`).
  Since `fc2f192d7a` the whole price cell
  (`options-desk-ladder-<call|put>-<bid|ask>`) is the press that adds a
  leg, not only the number; a side with no quote is disabled.
  The line is absent while the views are closed, when the panes stack
  (under 1000 px) and under about 1260 px. Source only (2026-12-16,
  `435636987f`; `src/pages/options/OptionsDeskPage.vue`,
  `src/utility/options/desk/desk-pane-width.util.ts`). Recipe: signed in
  at 1440 px, open
  `/chart/options?symbol=SPY&venue=opra&lens=strategy`, drag
  `options-desk-split` to both stops, press `options-desk-views-close`,
  expect `views=closed` and no `options-desk-lens-body`; reload and expect
  them still closed; press Back and expect the views open again; press the
  empty edge of an `options-desk-ladder-call-ask` cell and expect a leg.
  **Since 2026-12-16** (source only, `a3d2fa60f4`; all signed in; the
  `options-desk` flag graduated in `c9cdc86e7f`):
  - Each ladder column is at least as wide as its longest figure and does
    not shrink while one chain is on screen, so a narrow pane scrolls
    sideways and never cuts a number (`d805512e50`, `a8d29cf24a`). The
    open interest head reads `Open interest`, or `OI` where the words do
    not fit or more than four fields a side are on (`90e3ff98a6`).
  - On a long desk the Flow filters and a contract card open inside the
    visible pane, not below the window (`3bdd7dec52`, `9789fcb67c`).
  - `/options` drops a market the venue does not list from
    `options-main-recent` (`f216d071af`), states a delayed CME feed once,
    in `options-main-served` (`CME · Delayed 10 min`, `f3efe1c631`), and
    its crude oil and gold tiles, which list on NYMEX and COMEX, take
    their price from that venue where they read a dash (`efe0f7cb39`).
  - The market list is headed `Optionable futures` only where it can hold
    nothing else, else `Optionable markets`; ArrowUp and ArrowDown move one
    highlight and Enter opens it (`043a1b085b`). The symbol dialog's
    Options tab has the same list; there Enter picks the first contract.
    The rows have no testid (`.option-future-row`).
  Recipe: the desk recipe above at 560 px and 660 px of chain, reading the
  heads and looking for a cut figure; `/options?symbol=AAPL` with no
  venue, back to `/options`, and no new Recent tile; the delayed line and
  the crude and gold tiles need an account on delayed CME data.
- `rp-calendars` (`4688168592`) the `Events` panel is now `Calendars`, one
  panel with `Economic`, `Earnings`, `Dividends` and `IPOs` tabs
  (`calendars-panel`, `calendars-tab-<econ|earn|div|ipo>`, `calendars-list`,
  `calendars-row`, `calendars-search` (`Search events`),
  `calendars-filter-btn`, `calendars-week-prev` and `-next`). The old
  Earnings panel and its `earnings` seat are gone. Super Search rows
  `Economic calendar`, `Earnings calendar`, `Dividend calendar` and `IPO
  calendar` open the panel on their tab. Signed in only: a guest is not
  offered it (a guest's four rows of the same names open the Calendar page,
  `rp-markets-pages`). Source only (2026-12-10, `bf129a8550`;
  `src/components/calendars/CalendarsPanel.vue`; product doc
  `docs/features/news/calendars.md`). **Since `b28f92ec26` the Calendars
  panel is dark behind `calendars-panel`, and the Events and Earnings
  panels are back** (`src/components/dockview/EventsPanel.vue`,
  `src/components/earnings/EarningsPanel.vue`). With the flag off the
  `Events` stored type reads `Events`, a separate `Earnings` panel is
  offered (`available: marketEventsOn() && !calendarsPanelOn()` in
  `src/constants/panels.constants.ts`) with its seat and Super Search row,
  and the panel's four calendar rows are absent (Super Search lists
  `Events`; since `ee79749bba` four rows of the same names open the
  Calendar page instead).
  With it on the title reads `Calendars`, the testids above render, and
  Earnings is no longer offered (a saved Earnings row opens the Calendars
  panel on its Earnings tab). Since `d748dacee1` and `9495f8c77f` a failed
  read in the Events or Earnings panel offers `Retry`
  (`market-events-unavailable`, `market-events-retry-btn`;
  `earnings-unavailable`, `earnings-retry-btn`), and their range pickers
  are `market-events-scope` and `earnings-scope` (source, 2026-12-17,
  `a3d2fa60f4`). Both states need a signed-in session; the
  flag-on state also needs `{"calendars-panel":true}` in
  `localStorage['kiyo.flag-overrides']` on a dev build or an internal
  role. Source only (2026-12-11, `61e5181b22`).
- `rp-tape` the Tape opens on the chart's market: live prints with a venue
  glyph and a tag icon, a Heatmap view, a markets menu, and a docked
  Liquidations section with Prints and Levels views. It is the one tape for
  every market; the Trades and Liquidations panel is retired (`ad67d47c62`).
  Since `4572edeb1a` heads and rows share one grid and the markets menu can
  group prints by time; since `e1d1eed6a1` every row has a hand cursor and a
  hover card. Since `24a1b4b7d6` the Tape has one look with no presets and
  opens grouped by the second (`1s`); single prints are a pick.
- `rp-tape-closed` a Tape the person closed stays closed when they pick a
  market that would open it; their own open clears that.
- `rp-stock-tape` on a US stock the Tape is the stock Tape, open to guests
  since `bda0563ab1` on the 15-minute delayed lane: Time and sales with an
  exchange pick, docked Dark pool and Option flow sections that resize, and a
  detail card beside a Dark pool, Option flow or Heatmap row. Since
  `1ce29b03b6` and `86d40b251d` a search pick of one exchange opens the Tape
  following the chart with its filter on that exchange; the chart stays on
  Trades. The filter is this device's own, per chart pane
  (`localStorage['stockTape.venuePicks']`, keyed `<workspace>/<pane>`).
  When the ticker's tape lookup fails on Trades, the crypto tape takes the
  panel; on Live price (`Price only` before `bdac63e2d7`) the stock panel stays, empty, with its switch to
  Trades (source). **Driven 2026-11-30 on `51a3af0e08` (no-session lane):** the IEX
  cell, then the quick search's NYSE door, stored `IEX` then `NYSE` under
  `guest-workspace/guest-workspace` and opened the Tape, which showed the
  crypto tape (`AAPL/USD`, `No trades for this market`) because the lookup
  failed with the backend down. `stock-tape-panel` and its
  `stock-tape-venue-selector-btn` did not mount: the filter on the stock
  tape is live verification pending. Since `a00f9f8cd9` (source) the
  closed-market stock Tape (last prints, the Heatmap session, Dark pool
  Today and Yesterday) reads its days from the session table, so it skips
  holidays and an early close ends at 17:00; with no print kept, the
  exchange menu names the held pick and ticks it beside All venues.
- `rp-heatmap-live-hole` a live book stream that goes silent while candles
  keep coming (60 s of bars or more past the last accounted bar) arms
  coverage recovery, so blank heatmap columns refill within minutes with no
  reload; the ring logs `book-live-continuity-arm` (`4107ad23b2`, source;
  the repo's rig is perf-sentinel `dataload/heatmap-hole-after-feed-break`,
  variant `book-silent`).
- `rp-stats` the Market, Volume and Liquidity Stats panels open.
- `rp-journal` the Journal panel opens.
- `rp-walled` the Scanner, Footprint, Chat, News, Watchlist, Editor and Replay
  rows wall a guest with their own feature id.
- `rp-tape-liq-v3` the Tape's docked Liquidations read their newest rows
  from `/v3` (`0a945b08de`); a spot market reads `No liquidation feed for
  these markets` (`tape-liquidations-unavailable`).
- `rp-screener-watchlist` (`38b24349f1`) a table can show only the symbols
  of one watchlist. On the page `screener-watchlist-btn` opens
  `screener-watchlist-menu` (`All symbols`, `screener-watchlist-<listId>-btn`);
  in the dock the limit is a row in Filters
  (`screener-filter-watchlist-row`, on the ETF table
  `etf-screener-filter-watchlist-row`) with a `screener-chip-watchlist`
  chip. A guest gets `screener-watchlist-sign-in`. Stocks and ETFs also need
  the backend to serve it, else `Limiting this table to a watchlist is not
  available yet.` The page also gets `Search symbols`
  (`screener-page-search-input`). `screener-all-markets` gates every market
  but ETFs, which open for a guest with the flag off. Source only (2026-12-22, `38b24349f1`); guest
  recipe: `/chart/screener/etfs`, press `screener-watchlist-btn`, expect the
  sign-in line.
- `rp-screener-row-menu` (`38b24349f1`, `screener-all-markets`, the page
  only, not the ETF table) Cmd, Ctrl or Shift click selects rows
  (`aria-selected`); a right click or Shift+F10 opens `screener-row-menu`:
  Open chart, Add to watchlist and New watchlist from this symbol, with a
  sign-in row for a guest. A column head drags to a new place, or moves with
  Alt+Left and Alt+Right. Source only (2026-12-22, `38b24349f1`); recipe: `/chart/screener/coins`,
  Cmd-click two rows, right-click one.
- `rp-screener-more` (`38b24349f1`, `screener-all-markets`) the screens menu
  (`screener-more-btn` on the page, `screener-screen-btn` in the dock) has
  `screener-menu-undo-btn`, `screener-menu-redo-btn` and
  `screener-menu-refresh-btn` (`Refresh now`, on wrun `Scan again`), Rename
  and Duplicate on a saved screen, `screener-menu-copy-link-btn` (a
  `?share=v1.` address for Stocks, Cryptocurrencies, Perps & spot and
  Memecoins) and `screener-menu-save-list-btn` (signed in, not Futures).
  Source only (2026-12-22, `38b24349f1`); recipe: sort a column, open More, press Undo, expect the old
  sort.
- `rp-screener-wrun-scan` (`38b24349f1`, `screener-all-markets` and a plan
  that includes it, else `screener-wrun-locked`) the wrun market scans a
  watchlist with one Indicator: `screener-wrun-inputs-btn` opens its inputs
  (`screener-wrun-input-<name>`, `screener-wrun-inputs-apply-btn`), Filters
  work on the scan's outputs, columns add the script's alert conditions and
  `Bar time`, intervals reach 1w and 1M, and an Indicator that cannot scan is
  listed disabled with its reason. Source only (2026-12-22, `38b24349f1`).
- `rp-screeners-launch` (`2402b0f061`, release 4.68.0, behind
  `screener-all-markets`) a computer with a signed-in account older than a
  week gets one `Screeners are here.` window (`screeners-launch-hero`) with
  `release-spotlight-screeners-open-btn` (the Stocks page) and
  `release-spotlight-screeners-not-now-btn`; since release 4.69.0
  (`9c8bdac054`) it no longer opens by itself. Press `release-notes-watch-btn`
  on 4.68.0 in Settings > Release notes to see it (source, 2026-12-27). Source only (2026-12-22, `38b24349f1`).
- `rp-screener-futures` (`d4c92d3cc1`, behind `screener-all-markets`)
  `/screener/futures` lists one front-month CME contract per outright
  product (no TAS or BTIC rows since `0207881f27`)
  (Overview Last, Chg %, 1W, 1M, 3M, Expiry since `544eb39f85`; performance
  and technicals tabs; no save, CSV or heatmap; 1h by default; footer `CME
  Group`). Since `f67fcdb339` it opens on the ready-made `Popular` screen
  (42 products), beside `Gainers` and `Losers`, which carry a clearable
  `Contracts` = Popular chip (the `Contracts` filter offers Popular and
  Others); rows wear the exchange's logo and the gateway's product name
  where it has one; a view kept from before opens on Popular. Since
  `38b24349f1` `screener-more-btn` is drawn on Futures too (Undo, Redo,
  Refresh now) and names an open screen that is not ready-made, and since
  `0207881f27` a blank return cell's hover says `Blank when we hold no
  confirmed price for this contract at the start of this window.` (source
  only, 2026-12-22). After a failed load the retry
  waits at least 5 s (`FUTURES_RETRY_GAP_MS`, `c0ccc2a7db`), a closed
  sign-in or terms door waits nothing, and a slow head read no longer holds
  the list.
  A guest or a session with no token sees `screener-locked` (`Sign in to
  see CME prices`) and `screener-locked-door-btn` raises the sign-in card;
  a signed-in account without the CME data terms gets `Accept the CME data
  terms to see prices`. The market button is `screener-market-futures-btn`
  (`Futures`). The same tree redesigns the page (`b1649d9320`): a market
  switch (`screener-market-switch`, `screener-market-<id>-btn`), a view
  switch (`screener-view-table-btn`, `screener-view-heatmap-btn`), the
  controls row (`screener-page-controls`, `screener-page-search-input`,
  `screener-page-interval-btn`, `screener-page-filters-btn`,
  `screener-page-columns-btn`, `screener-more-btn`, `screener-set-menu`),
  and rows kept on the device for every market but wrun and futures, read
  back only for the same query, interval, tab and columns, with the page
  reading `Updating`. Stock technicals follow the interval, now `1m` to
  `4h` too, under `Minute and hour figures through {time}` (`47442ec8b3`).
  The DEX market (`Memecoins` since `411fa4741d`) has no holders tab, holders filters or lower-risk screen
  any more (`b466f4499d`), and since `88cc15695f` no 5M column either. Column heads show whole (`ea68d44544`). On a
  root host (`openmarket.xyz`, `localhost`, `127.0.0.1`) the address bar
  shows `/screener/...` and `/heatmap/...` at the host root
  (`5645e4378b`, `isScreenerLanePath` in `src/router/home-address.ts`).
  Source only (2026-12-19, `1933c0df9f`; `src/constants/screener/futures.market.ts`,
  `src/pages/screener/ScreenerPage.vue`, `src/components/screener/ScreenerPageControls.vue`).
  Guest recipe: set `{"screener-all-markets":true}` in
  `kiyo.flag-overrides` (a dev build reads it), open
  `/chart/screener/futures`, expect `screener-locked` and the sign-in card
  from `screener-locked-door-btn`; open `/chart/screener/coins`, press
  `screener-view-heatmap-btn`, expect `/heatmap/coins`, and read
  `location.pathname` for the root form.
  Since `bb0ecf20b9` the futures cards and the Watchlist's Trend column draw
  their 1 day line on an account with real-time CME data too; before, the
  line was missing there (source, 2026-12-24).
- `rp-screener-wrun-plus` (`1a3ea7849d`, behind `screener-all-markets`)
  the Screener's wrun table (one of your indicators run across a list) is
  a plan row: Free 0 symbols per run, Plus 20, Max 50
  (`FEATURE_LIMITS.wrunScreenerSymbols`). A viewer whose limit is 0, a
  guest included, gets `screener-wrun-locked` (`Available on Plus`, hint
  `Run one of your indicators across a list: up to 20 symbols on Plus, 50
  on Max.`) with `screener-wrun-upgrade-btn` (`Upgrade`) in place of the
  wrun body; no wrun code loads and no run starts. The page's market
  switch and the docked market menu show a lock on the wrun door. Upgrade
  opens the upgrade sheet on the Screener page itself (`Indicator scans
  are part of Plus`; since `89b92f8c8b` its USDC choice opens the USDC
  checkout there, behind `plus-usdc-autopay`); a guest is asked to sign
  in. Wrun indicators on charts, in the editor and in alerts are not
  gated. Plan cards gain `Indicator scans (symbols per run)` while the
  wrun tab is on for the viewer. Source only (2026-12-20, `05209501ae`;
  `src/components/screener/ScreenerPanel.vue`,
  `src/composables/screener/wrunScreenerPlan.ts`,
  `src/components/screener/ScreenerPageDialogs.vue`). Guest recipe: set
  `{"screener-all-markets":true}`, open `/chart/screener/wrun`, expect
  `screener-wrun-locked` and the lock on the market switch's wrun door,
  press `screener-wrun-upgrade-btn` and expect the sign-in card.
- `rp-screener-chart` (`72172c934b`, behind `screener-all-markets`) the
  Screener page has a third view, Chart (`screener-view-chart-btn`, address
  `/screener/<market>/chart`, Super Search `Chart: <market>`): the screen's
  results as cards (`screener-cards`, `screener-card-<id>`) with the last
  price, the sorted figure and a 1 day line, under a sort band
  (`screener-cards-sort-btn`, `screener-cards-sort-<field>-btn`). The
  docked panel never draws cards. Driven 2026-12-23: `/screener/coins/chart` drew
  cards, a sort by `Chg 24h` reordered them, and the table took the same
  order.
- **The Screener with the backend down, driven 2026-12-23.** Coins, cex and dex
  loaded 100 rows each; stocks and ETFs showed the load failure; futures
  read `Sign in to see CME prices`; wrun read `Available on Plus`. More's
  Undo put the sort back, the watchlist menu read `Sign in to use your
  watchlists.`, a row's menu offered `Open chart` with two rows selected,
  and `HYPE` on cex listed Hyperliquid's perp and spot. Not driven: Copy
  link, Redo, Refresh and the column drag.
- `rp-screener-page-rows` (`544eb39f85`, `88cc15695f`, `c7ee3fb6a5`) on
  the Screener page (not the dock) a row is one 40 px line: a 24 px seat,
  the ticker in a plate with the name beside it (a long name is cut
  before the ticker, each with its own `title`), the figures straight
  after the name, a 32 px header, a symbol column of 1.9 dock widths but
  at least 340 px that narrows to 240 px before the table scrolls
  sideways, and an 18-row first-load skeleton; the ETF screener's page
  table follows. The testers' round (`88cc15695f`): a coin in several
  sectors is listed under each in the Sector pick list, stock
  candle-pattern filters are Any / Yes / No picks, share counts are
  whole, a column row shows its whole label with the timeframe words in
  muted ink, Exchange name and Mini-Russell 2000 filters are hidden
  unless a screen already uses them, CSV is capped at 10,000 rows with a
  toast when cut, and Down, Up, Home and End walk the rows without
  opening them while Enter opens the focused row (every panel host but
  the Watchlist's).
  Escape closes a screen, filters or columns menu (Screener and ETF
  screener) even after the focused control left the page, a search field
  with text clearing first (`c7ee3fb6a5`). Source only (2026-12-20).
  Recipe: open `/chart/screener/etfs` (no flag) at a wide viewport,
  expect ticker and name on one line with the figures beside the name;
  open a screener menu, remove a filter chip, press Escape and expect the
  menu closed.
- **The market pages with the backend down, driven 2026-12-23.** On a dev lane
  open them under `/chart/` (`/chart/breadth` with
  `{"market-breadth":true}`, `/chart/positioning` with
  `{"positioning":true}`): each drew its page with `Couldn't load` and
  Retry. `/calendar` read `Couldn’t load this week` with Retry, `/etfs`
  its failure with Retry, and `/world` its failure with Forex rows loaded.
  `/chart/options` sent a signed-out visitor to
  `/chart/auth?redirect=/options`.
- `rp-stats-tabs` (`ea00ce5ff0`) Market, Volume and Liquidity stats are one
  panel, `stats-panel`, with tabs `stats-panel-tab-market-btn`, `-volume-btn`
  and `-liquidity-btn`. Driven 2026-12-23: all three tabs opened with no wall.
- `rp-breadth` (`f1aa7c7d8e`, `989bb98e74`, dark behind `market-breadth`)
  `/breadth` is a US-stock breadth page: a hero percent
  (`breadth-hero-figure`, `breadth-hero-label` such as `of US stocks
  rose`), groups `breadth-group-<all|large|mid|small>-btn` and periods
  `breadth-period-<day|week|month|quarter>-btn` kept in the address
  (`?group=`, `?period=`), a trend table whose rows open a chart in place
  (`breadth-trend-<key>-chart-btn`, `breadth-chart-svg`, `Close chart`),
  and a sortable sector table (`breadth-sectors-row`,
  `breadth-sectors-sort-<col>-btn`); `Breadth is not ready yet` or
  `Couldn’t load breadth` (`breadth-state`, `breadth-state-retry`). Doors:
  `nav-products-breadth-btn` after `Calendar` in the Products menu, and
  Super Search `open-breadth`. Flag off, a guest included, the address
  lands on `/`; a phone goes to the chart. Reads `/api/v1/breadth`, so the
  backend must answer. Source only (2026-12-19, `1933c0df9f`;
  `src/pages/breadth/BreadthPage.vue`,
  `src/router/guards/breadth-page.guard.ts`). Guest recipe: set
  `{"market-breadth":true}` in `kiyo.flag-overrides`, open
  `/chart/breadth`, expect the `Breadth` title and a percent in
  `breadth-hero-figure`, press `breadth-group-large-btn` and expect
  `group=large`; without the override expect `/`.
- `rp-positioning` (`0dfcf27725`, `a83b8b4c4b`, `4e13f88e71`,
  `38a646b5eb`, `5d6133a36e`, dark behind `positioning`) `/positioning` is
  a CFTC weekly positioning wall by trader group (`Large speculators`,
  `Commercials`, `Small traders`), lookback (`1 year`, `3 years`, `5
  years`) and order (`By group`, `Most long`, `Most short`), in sections
  from Indices to Crypto (`positioning-hero`, `positioning-wall`,
  `positioning-row`, `positioning-cell`, `positioning-every-market`); a row
  or the hero opens the front contract (`COMEX:GC1!`), ICE and CFE rows
  are not pressable. With the flag on, the CFTC COT Net Position indicator
  also takes CME-family futures, a `Trader group` setting and an Index
  view, waits for the flag's answer before it reads, and follows a theme
  switch. Doors: `nav-products-positioning-btn`, Super Search
  `open-positioning` (`cftc`, `speculators`). Flag off, the address lands
  on `/` and the indicator is what it was. Source only (2026-12-19;
  `src/pages/positioning/PositioningPage.vue`,
  `src/indicators/controls/cftc-cot-net-position/index.ts`). Guest recipe:
  set `{"positioning":true}`, open `/chart/positioning`, expect rows in
  `positioning-wall`, press `Most long`, press a GC row and expect the
  chart on `COMEX:GC1!`.
- `rp-ownership` (`580aa25070`, `f1d1823102`, dark behind
  `stock-ownership`) insider and Congress trade marks on US stock charts,
  each with a hover card, switched in Events settings
  (`market-events-insiders-row` `Insider trades`,
  `market-events-congress-row` `Congress trades`, both on by default and
  held while the event layer is off), and an `Ownership` panel
  (`ownership-panel`, `ownership-tab-<insiders|congress|funds>-btn`,
  `ownership-insider-row`, `ownership-congress-row` with `data-side`,
  `ownership-fund-row`; off a stock, `ownership-not-stock` `Ownership
  covers US stocks`). Doors: the Panels picker and Super Search
  (`ownership`, `insider trades`, `13f`, `congress trades`). Not a route,
  so flag off means no marks, no rows and no panel. Reads are
  guest-readable but need the backend. Source only (2026-12-19;
  `src/components/ownership/OwnershipPanel.vue`,
  `src/composables/chart/useMarketEvents.ts`). Guest recipe: set
  `{"stock-ownership":true}`, open AAPL, type `ownership` in Super Search,
  expect the three tabs; on BTC expect `ownership-not-stock`. Since
  `e887d04ff6` the Congress tab lists by trade date, newest first, the
  day its Date column shows (ties keep the server's order), not by filing
  date: read the Date column down `ownership-congress-row` and expect it
  never to rise (source only, 2026-12-20). Since `730f4b0100` the hover
  card of a mark that shares its candle and level with another (an
  earnings, dividend or insider mark) lists every mark there in drawn
  order, and a Congress card says when it was filed: `Filed <day>, N days
  later`, or `Last filed <day>, N days later` when one day's trades were
  filed on different days. Source only (2026-12-21); recipe: with the
  override, hover a Congress mark on an earnings candle and expect both
  sections and the filed line.
- `rp-portfolio` (`4e53810f39`, `154ce55f4b`, dark behind
  `portfolio-page`) `/portfolio` shows one Hyperliquid or paper account's
  closed trades: net (`portfolio-hero-net`), six stats
  (`portfolio-stat-<key>`), a running line, a month calendar
  (`portfolio-calendar-day-btn`, `portfolio-day`) and a Breakdown by
  weekday, hour or symbol; `?period=quarter|year`. Doors: the account
  panel's Portfolio tab `Open as a page`
  (`hl-account-portfolio-open-page-btn`, shown at rest), Super Search
  `open-portfolio`; not the Products menu. Flag off, `/`; with no account
  on the device, `Portfolio covers Hyperliquid and paper accounts`. Source
  only (2026-12-19; `src/pages/portfolio/PortfolioPage.vue`). Needs a
  paper or Hyperliquid account with closed trades. Since `291e92806d` a
  direct open or refresh of `/portfolio` shows the skeleton until the
  device's accounts answer, so the no-account line no longer flashes; a
  day box reads cents under $100 (`-$0.66`) and whole dollars from $100
  (`-$310`); the weekday Breakdown always lists Monday to Sunday; the bar
  shares the content column's width. Source only (2026-12-21).
- `rp-options-payoff` (`5f858490b4`, behind `options-payoff-table`,
  signed in; `options-desk` graduated in `c9cdc86e7f`) the Options desk's Strategy view gains a
  `Chart` / `Table` switch (`options-desk-payoff-view-<id>`,
  `options-desk-payoff-table` with `Today`, whole days and `Expiry`
  columns) and `Copy link` (`options-desk-strategy-link-copied`, `Link
  copied`), whose `legs` key restores the strategy. The finder lists only
  rows that make money inside the move (`3e7f67e95b`). Source only
  (2026-12-19; `src/components/options/desk/DeskPayoffTable.vue`). Needs a
  signed-in session with `options-payoff-table`. Since `4e1c3a33c8` a
  narrow table writes one money form that fits every cell, so the sign
  survives (`+588` at about 1000 px, `+$588.15` wide), and date heads fall
  back from `Jan 5` to `1/5`. Source only (2026-12-21).

- `rp-screener-stale` (`5bfd1c9833`) a reopened Screener list keeps its last
  numbers until each is read again, and after a failed refresh the foot
  (`screener-footer-line`) stops saying the list is live. Source only
  (2026-12-25, `27d9246f9e`), `src/components/screener/ScreenerBody.vue`.
  Recipe, signed out with `{"screener-all-markets":true}`: open
  `/chart/screener/coins`, block its data requests, wait for a refresh,
  expect the numbers to stay and the live words to go.
- `rp-screener-undo-page` (`a22a7a5778`) on the Screener page undo and redo
  work wherever the focus is, but not in a text field or under a dialog;
  docked, the focus must be inside the Screener. Since `6f96aa5143` they
  follow the keys the person set in Keyboard shortcuts (source, 2026-12-26). The wrun scan no longer
  lists an Indicator's internal outputs as columns, filters or CSV fields.
  Source only (2026-12-25, `27d9246f9e`). Recipe, signed out with the same
  flag: sort by `screener-sort-<key>-btn`, click empty page space, press
  Cmd+Z.
- `rp-hl-sub-accounts` (`593ab5cd88`) a connected Hyperliquid wallet's
  sub-accounts sit beside `Main` in the account switchers
  (`hl-account-scope-account-<id>`); the order confirmation and the wallet
  menu name the account in use (`hl-order-confirm-account`,
  `hl-wallet-menu-account`), the link step says they come with it
  (`hl-link-sub-accounts`), and a transfer needs `Main` (`Switch to Main to
  transfer.`). Source only (2026-12-25, `27d9246f9e`). Needs a wallet with
  sub-accounts; switch and read, never place an order.
- `rp-paper-expiry` (`489d0eea02`) a paper position in a dated futures
  contract reads `Expired <date>, settling` after expiry and then settles at
  the last trade; with no price it can be removed
  (`hl-positions-remove-expired`). A new order on it is refused: `This
  contract has expired: it takes no new orders.` The history says how it
  ended (`paper-history-ended`, `paper-trade-sheet-expired`). Source only
  (2026-12-25, `27d9246f9e`),
  `src/components/hyperliquid/account-panel/HLPositionsTab.vue`. Needs a
  paper position held past an expiry.
- `rp-alert-webhook` (`4ca1c17647`) signed in, an alert on a strategy can
  send each trade to the person's own bot: Insert > Variables offers
  `{{strategy.*}}`, and with Webhook on a hint under the message says what
  the bot receives (`alert-create-webhook-body-hint`,
  `alert-dialog-webhook-body-hint`, for example `Your webhook receives only
  this JSON, with the values filled in.`). The alert history says when a
  message was not sent or not confirmed (`alert-history-not-sent`, `Delivery
  not confirmed: <channels>`). Source only (2026-12-25, `27d9246f9e`),
  `src/utility/alert/alert-message-template.util.ts`. Recipe: type JSON in
  the message and read the hint; do not press Set.
- `rp-desk-legs` (`4608d417dc`, `acb0a1dd5b`, `9613a900f2`, `b735a7c8d6`) in
  the Options desk's Strategy view a leg's size is typed
  (`options-desk-leg-size`) and its strike is picked from a searchable list
  (`options-desk-leg-strike`); the up and down buttons are gone. In Levels,
  Gamma comes from the mark's implied volatility, so a contract with no mark
  shows no figure (`options-desk-levels-measure`). On a phone the finder's
  Filter stays open after a list pick (`options-desk-finder-filter-panel`).
  Source only (2026-12-26, `66d0505d53`), `src/components/options/desk/DeskLegsTable.vue`.
  Needs a signed-in session.
- `rp-alert-size-note` (`e2bd17140c`) an alert on a strategy that sizes its
  orders from equity says `Sizes can differ from the Strategy Tester. The
  alert's test account starts on a different bar.`
  (`alert-create-strategy-size-note`, `alert-dialog-strategy-size-note`).
  Source only (2026-12-26, `66d0505d53`), `src/utility/alert/strategy-size-note.util.ts`.
  Needs a signed-in session and a strategy that has run; do not press Set.
- `rp-cal-guessed-time` (`e2bd17140c`) on `/calendar` a release whose time is
  not confirmed reads `~10:00 AM` in the Time column, and its tooltip says
  `around`. Source only (2026-12-26, `66d0505d53`),
  `src/utility/calendar-page/model.ts`. Signed-out recipe: open
  `/chart/calendar` and look for `~` in a `cal-list-row`; it needs a day with
  such a release.
- `rp-typed-amount` (`953f025d8f`, `43a9f5d403`) an order amount typed as
  `1,000,000` stays one million while it is typed, and a decimal comma is
  read the way the person writes numbers. Source only (2026-12-26, `66d0505d53`),
  `src/utility/dom/typed-number-input.util.ts`. Needs a ticket; read the
  order value and never send.

- `rp-ctrader-ended` (`cb8ef91419`, `b4429d0d51`) cTrader is gone from the
  app: no connect, ticket, dock, chart lines or broker candles. A browser that
  had linked it, or an account on the server's list (`c204454979`), gets one
  card (`ctrader-end-notice`, `cTrader trading
  has ended`) with `ctrader-end-notice-open` (`What happened`), which opens
  `ctrader-end-dialog` (a statement in English in every language, closed by
  `ctrader-end-dialog-done`, `Got it`). Any close clears what cTrader left on
  the device and is remembered for that account there. Until 2027-01-05 the
  Brokers list keeps a grey row (`trading-hub-ctrader-ended`) with `What
  happened` (`trading-hub-ctrader-what-happened`), also found by typing
  `ctrader` in `trading-hub-search`. A saved chart on a cTrader broker says
  `cTrader trading has ended` with the same button
  (`chart-ctrader-what-happened`). Source only (2026-12-29, `93419404a9`),
  `src/components/ctrader/CTraderEndNotice.vue`,
  `src/components/ctrader/CTraderEndedRow.vue`. Signed-out recipe: set
  `localStorage['kiyo.ctrader.session']` to `1`, reload, expect the card,
  press `What happened`, then `Got it`; expect the key gone and no card after
  a reload.
- `rp-moved-trigger` (`246c175287`, `fa1fb5a6ba`, `7c0bfb6011`) a stop or
  take dragged through the current price is refused before the old order is
  cancelled (`A <side> trigger of this kind fires <relation> the current
  price. …`). With no price inside 10 s, or a row that only guesses its side,
  the venue decides. Source only (2026-12-27, `9ba696da18`), `src/store/hyperliquid-orders.ts`. Signed-in
  recipe, on a paper account only: place a buy stop, drag it below the
  price, expect the refusal and the order unchanged.
- `rp-replay-stop` (`27900a4f1a`) the replay ticket refuses a stop entry the
  replay's price has already passed (`replay-ticket-trigger`,
  `replay-ticket-refusal`). Source only (2026-12-27, `9ba696da18`),
  `src/components/replay/trading/ReplayTradeTicketPanel.vue`. Needs a
  signed-in session with Paper on.
- `rp-close-figures` (`ecfa5bf49c`) an amount that can be read two ways says
  so (`<typed> can mean two numbers. Type <whole> or <decimal>.`), and the
  close sheet's limit price (`hl-close-limit-px`) moves the realised figure
  (`hl-close-realised`). Source only (2026-12-27, `9ba696da18`), `src/components/dialogs/HLCloseSheet.vue`.
  Needs a position; never send.
- `rp-algo-keep-open` (`6408d4614f`) the algo confirmation's tip
  (`hl-algo-confirm-keep-open-tip`) and the lost-signer message say an algo's
  open orders stay live on Hyperliquid when it stops. Source only (2026-12-27, `9ba696da18`),
  `src/components/dialogs/HLAlgoConfirmDialog.vue`. Needs a trading session;
  never confirm.
- `rp-options-bare-link` (`ecfa5bf49c`, `1dbfb9a1ab`) `/options?symbol=SPY`
  with no venue opens on US options instead of an empty CME page, and the
  Options Heatmap loads across a half trading day. Source only (2026-12-27, `9ba696da18`),
  `src/composables/options/desk/useDeskBareLinkVenue.ts`; the half day is
  from the commit message. Needs a signed-in session.
- `rp-close-notes` (`39759c1cea`) the close sheet says what is wrong with a
  number under that number's own field: the size (`hl-close-size-note`) or
  the price (`hl-close-price-note`). `hl-close-note` keeps only what blocks
  the whole sheet. Source only (2026-12-28, `51adabb614`), `src/components/dialogs/HLCloseSheet.vue`. Needs a
  position (Paper will do): type an amount that reads two ways and never send.
- `rp-paper-no-price` (`348b598011`) on a shut market the Paper ticket says
  `No market price for <coin>: the market is closed.` (`hl-ticket-hold`). Source only (2026-12-28, `51adabb614`),
  `src/components/hyperliquid/trade/HLTradeTicketPanel.vue`. Needs a
  signed-in session with Paper on and a closed market.
- `rp-futures-phone` (`f1df78862f`) the futures-only desktop ticket, account
  panel and confirm cards are gone: a computer uses the shared `hl-` ticket
  and panel. A phone or tablet keeps its own look, with `futures-trade-ticket`,
  `futures-positions`, `futures-orders`, `futures-fills` and
  `futures-balances`. Source only (2026-12-28, `51adabb614`), `src/components/futures/phone/`. Needs
  `futures-trading` and a connected futures account.
- `rp-broker-unlisted` (`89f6c86775`) when Rithmic or NinjaTrader does not
  send a list, the panel says so (`Rithmic did not list this account's
  positions.`) instead of showing none. Source only (2026-12-28, `51adabb614`),
  `src/utility/trading/broker-unlisted.util.ts`. Cannot be forced from the
  app.
- `rp-order-lines-hold` (`fbfb067963`, `743aa5ceb6`, `fbb690aae0`,
  `99152265e6`) a dragged order or TP/SL line stays where it was dropped, a
  confirmed change goes out even if another chart is pressed next, and a
  Paper stop can be moved while its market is shut. Read from the commit
  messages and docs (2026-12-28). Needs a signed-in session: use Paper only.
- `rp-paper-start-on-use` (`c9d303e1a4`) with no Paper position or order on
  the market, an untouched ticket reads `Type an amount to start {venue}.` in
  `hl-ticket-hold`. Any press or typing in the ticket, the draw pen
  (`hl-ticket-draw`) or a drawing sent to the ticket starts Paper; opening the
  ticket alone does not. Source only (2026-12-29, `93419404a9`),
  `src/components/hyperliquid/trade/HLTradeTicketPanel.vue`. Needs a signed-in
  session with Paper on.
- `rp-ticket-error-clears` (`b2ad9617b7`) the ticket's refusal
  (`hl-ticket-error`) goes once the side, price, size kind, market or account
  behind it changes. Source only (2026-12-29, `93419404a9`),
  `src/components/hyperliquid/trade/HLTradeTicketPanel.vue`. Signed in, Paper
  only.
- `rp-exit-guard-words` (`a26f556e66`) when a futures position changes, the
  guard lowers only the exits of the trade that closed, never enlarges one,
  and says what is missing: `{symbol}: your position has no stop`, `{symbol}:
  your stop may have been cancelled`, or that the exits cover part of the
  position, with `Place a stop for the rest.` Source only (2026-12-29,
  `93419404a9`), `src/futures/exit-guard-words.ts`. Needs a Rithmic or
  NinjaTrader account. Never force it on a live account.
- `rp-alert-chat-apps` (`d2f0f11d71`) an alert can also go to Discord or
  Telegram: chips in the quick box (`alert-dialog-notify-discord-btn`,
  `alert-dialog-notify-telegram-btn`) and rows in the full form
  (`alert-create-notify-discord-row`, `alert-create-notify-telegram-row`) with
  Connect. Only a plain price alert on some crypto venues qualifies; otherwise
  the row reads `Crypto price alerts only`. Source only (2026-12-29,
  `93419404a9`), `src/composables/alerts/useAlertChatApps.ts`. Signed in;
  Discord needs `integrations`, Telegram needs `telegram-bot`.
- `rp-alert-chart-clock` (`b2ad9617b7`) dates and times in alert cards,
  History (`alert-history-row`) and the create form follow the chart's time
  zone and its 12 or 24 hour clock. Source only (2026-12-29, `93419404a9`),
  `src/utility/alert/alert-time.util.ts`. Signed in: change the chart's time
  zone and read a row.
- `rp-outcome-names` (`c45917baa3`) an alert or a data source on a Hyperliquid
  outcome market shows the outcome's name, not a number such as `#36000`.
  Source only (2026-12-29, `93419404a9`),
  `src/utility/alert/prediction-alert.util.ts`,
  `src/utility/objects/chart-sources.util.ts`.
- `rp-tape-needs-book` (`c45917baa3`) Tape mode is offered only where the
  venue has an order book, so not on Bitget. Source only (2026-12-29,
  `93419404a9`), `src/utility/chart/tape-mode.util.ts`. Signed in.
- `rp-volume-stats-return` (`3ba10957d5`) in Volume Stats, going to another
  market and back shows the earlier rows at once while the new read runs.
  Source only (2026-12-29, `93419404a9`), `src/store/volumeStats.ts`.
- `rp-phone-positions-no-x` (`b2ad9617b7`) on a phone the Positions part of
  the pull-up sheet (`mobile-chart-pullup-positions-pane`) has no X of its
  own; the sheet's handle closes it. Source only (2026-12-29, `93419404a9`),
  `src/components/mobile/MobileChartPullUpSheet.vue`. Needs a connected
  futures account.

## How to get to it (user POV)

- Click a seat in the ticker bar (Heatmap, Orderbook, Alerts), or open `Panels`
  and pick a row (Objects, ETF screener and the rest).
- Close a panel with the `×` in its header, or by its seat or row again.

## Driving it with control-kiyotaka

Preconditions: baseline from [chart boot](./chart-boot-and-data-plane.md), with
the top overlay cleared. Use the `DS` store read from
[Super Search and settings](./super-search-and-settings.md) to tell a wall from
an open panel.

- **Open by seat or row.** `find testid tb-<id>-toggle-btn click` for a pinned
  seat, or `find testid tb-panels-trigger-btn click` then
  `find testid tb-panels-row-<id> click`. Read the open panel's header text: the
  panel title (`Orderbook`, `Alerts`, `Objects`, `Screener`; `ETF screener`
  before `961829dda2`) is the first text in the right-side header.
- **An open panel adds a `-on` node to its row (driven 2026-11-07).** With
  the Tape open, `[data-testid^=tb-panels-row-]` matched 18 nodes: the 17 rows
  and `tb-panels-row-tape-on` inside the Tape row (`TBPanelsMenu.vue` marks
  any `row.isOn`). Count rows with `:not([data-testid$=-on])`.
- **Delay notices on panels are per screen (source, `63c1fa257a`).** The
  Orderbook (`orderbook-delay-notice`, `orderbook-dom-delay-notice`,
  `orderbook-delta-delay-notice`), the fallback trades stream
  (`tape-delay-notice`) and the alert forms show their own delay line only
  for a delayed CME, stock-tape or OPRA plane that no chart on screen already
  labels, and always on mobile. Crypto shows none (driven 2026-11-07). The
  DOM ladder also caps each side at 5000 rows and starts governed CME
  groupings at the finest served size (`9d09f1365d`, source).
  **The alert forms' delay line is one row on a delayed CME market
  (`70ca7763c6`; source, not driven: the CME plane is unrouted here).** A
  clock, the delay in bold (`10 min`), a sentence (`Fires with your chart,
  10 min behind the market`) and `Get real-time` at the right
  (`alert-create-cme-delay-notice`, `alert-dialog-cme-delay-notice`, action
  `<id>-get-realtime`); hover or focus opens a card with the reason. Where
  the plan sells no real-time data the row has no action, and a US stock
  tape with no live chart keeps the older paragraph.
- **CME dollar figures use the contract's point value (`974097bcb2`,
  `d2bede84fe`; source, not driven).** Volume Delta, Volume Stats, Market
  Stats, the Scanner and DOM big lots price a live CME figure at the point
  value (ES 50, MNQ 2); a market with no priced point value shows contracts
  with no `$`. Needs a routed CME pane.
- **Signed-in trading doors added on `7c937b0a1f` (source, not driven).**
  The Trading Hub account menu's Trade menu has a foot row
  `trading-hub-account-menu-one-click` (an on/off switch, shown only while
  one-click can be armed), with a Super Search row `one-click-trading`; a
  right-click on a routed futures pane sends an order without the ticket
  (`chart-ctx-size`, `chart-ctx-order-buy`, `chart-ctx-order-sell`,
  `chart-ctx-open-ticket`; `18843c8e4d`); the Hyperliquid ticket fills its
  size from the chosen size (`2426af0110`).
- **The row count follows the chart's market (driven 2026-11-03).** On
  BINANCE.F ETHUSDT the menu listed 17 `tb-panels-row-*`; on the NYSE `SPY /
  GLD` formula it listed 16, without `orderbook`. Count on a crypto perp
  before reading a missing row as drift.
- **A DOM read for every panel (driven 2026-11-02).** Read the open panels as
  the `panel-header-title` texts
  (`[...document.querySelectorAll('[data-testid=panel-header-title]')].map(e=>e.textContent.trim())`)
  beside the dialog store's `isAuthenticationDialogOpen` and
  `guestLoginFeatureId`. The header's `×` is `panel-header-close-btn`; Objects
  has no `panel-header-title` (its handles are `objects-views-trigger-btn`,
  `objects-collapse-all-btn`, `objects-search-toggle-btn` and
  `objects-docked-settings`). A walled row opens nothing and sets
  `isAuthenticationDialogOpen`. The Pinia `panels` store's `$state` holds only
  `lastUsedId` on `a4488341f6`; its `items` getter, which earlier passes read,
  was not re-read.
- **`rp-orderbook`.** `tb-orderbook-toggle-btn` opened `Orderbook` with
  `Book / Delta / DOM` and no wall. **Grouping prints decimals (driven
  2026-11-25 on `ec531568de`; `5554688b43`).** `ob-sidebar-toggle-settings-btn`
  opens `Order book settings`; its Grouping control is an unnamed
  `combobox` (take its ref from the snapshot under that region). On
  BINANCE.F DOGEUSDT the list read `0.00001`, `0.00002`, `0.00005`,
  `0.0001`, `0.0002`, `0.0005`, `0.001`, `0.002`; on COINBASE BTC-USD `5`,
  `10`, `25`, `50`, `100`, `250`, `500`, `1000`. A step below a millionth
  keeps the exponent form (`1e-7`, source). BINANCE PEPEUSDT spot read
  `Order book is unavailable for this symbol` and kept the BTC list, so pick
  a perp with a live book. **Driven 2026-11-16 on `6bfc742bc8`:**
  on COINBASE BTC-USD `orderbook-canvas` mounted within 3 s of the open on a
  freshly loaded, visible tab, and `segmented-delta-btn` drew live rows under
  `PRICE ADDED SUBTRACTED` with the mid price between them and no wall (the
  Delta view draws its own canvas, so `orderbook-canvas` reads absent there;
  `01a68ae4c0` keeps the rows live after the open and lists only real size
  changes; a window where no shared price changed reads `No size changed at
  shared prices`, source). **The Delta window list has `5 Minutes` (driven
  2026-11-17 on `60b7e6b190`; `35bc1a10ef`).** With Delta drawing,
  `ob-sidebar-toggle-settings-btn` opened `OB Delta settings`, and
  `ob-delta-time-window-open-btn` (`1 Hour`) listed five
  `ob-delta-select-time-window-btn`: `5 Minutes`, `1 Hour` (active), `4
  Hours`, `12 Hours`, `1 Day`. Picking `5 Minutes` set the trigger to it and
  the ladder redrew. The settings button toggles the drawer: a second press
  slides it closed (its `.ws-drawer-panel` reads `translateY(187px)`) while
  the trigger stays in the DOM, so a click on it then lands on the ladder
  and opens nothing. Read the panel's transform, or press the settings
  button once, before the dropdown. On 2026-10-28 (`tb-panels-row-orderbook`,
  COINBASE BTC-USD) it drew live levels on both sides and an imbalance line
  (`48.1% bid · 51.9% ask`). Re-driven 2026-10-29 on BINANCE.F SOLUSDT with
  `tb-orderbook-toggle-btn`: live asks and bids on both sides with amount and
  total columns, and the mid price with `Spread 0.01 · 0.010%`. Re-driven
  2026-11-01 on BINANCE.F ETHUSDT (`tb-panels-row-orderbook`): asks and bids
  with amount and total, `2253.18 ▲`, `Spread 0.20 · 0.009%`. **The book is a
  canvas**: the panel's handles are `orderbook-source-btn` (the venue picker,
  `22a2ad32d4`) and `orderbook-canvas`, so `innerText` holds no levels; prove
  it from the frame. Re-driven 2026-11-02 on `a4488341f6`, ETHUSDT and
  SOLUSDT: the panel opens with `segmented-{book,delta,dom}-btn`,
  `orderbook-source-btn` (its `aria-label` reads `Source: Binance Futures`;
  its text is empty), `ob-sidebar-collapse-btn` and
  `ob-sidebar-toggle-settings-btn`, and `orderbook-canvas` mounted within 5 s
  with asks and bids on both sides; the mid row is painted in the canvas too
  and read the price with `Imbalance 44.7% bid · 55.3% ask` on 2026-11-02 (a
  `/Spread/` match on `innerText` finds nothing). On 2026-11-03 the frame of
  the same ETHUSDT ladder showed `2251.09 ▲` over `Spread 0.20 · 0.009%`
  instead, with no imbalance line. **That `Spread 0.20` was the grouping
  step, not the market's spread, and since `e1ce349c4a` it is gone
  (driven 2026-11-10 on `c2c02b7b42`).** The Spread line prints only when the
  served book is no coarser than the instrument's tick (with no tick known,
  the ticker's printed decimals); otherwise the mid row shows the price over
  the Imbalance line alone and does not cycle. Driven: BINANCE.F BTCUSDT
  (5-dollar levels) and ETHUSDT (0.2 levels) read `Imbalance 51.4% bid ·
  48.6% ask` and `50.4% bid · 49.6% ask` with no Spread in frames 4 s apart;
  SOLUSDT (0.01 levels, the tick) read `86.62 ▲` over `Spread 0.01 · 0.012%`.
  On Polymarket and HIP-4 books the spread is never shown and LAST leads the
  second row (source). So assert Spread only on a book served at its tick,
  and read the mid row off the frame. **The ladder does not mount
  while the tab is hidden**: the same open with `document.visibilityState`
  `hidden` showed the header and the tabs but no `orderbook-canvas` for 40 s on
  ETHUSDT and 24 s on SOLUSDT, and `tab t1` plus a reopen drew it in 5 s both
  times. The 2026-11-01 "blank SOL book" was that, not the gateway. Read
  `visibilityState` before any Orderbook assertion.
- **`rp-alerts`.** `tb-alerts-toggle-btn` opened `Alerts` (`Active` and
  `History` tabs, `No alerts yet`). Since `a6271752c0` (source,
  2026-12-09, not driven) a guest or no-session lane should read `Sign in
  to see your alerts` there instead, on both tabs: assert
  `[data-testid=alert-list-signed-out]`, no `No alerts yet` text, and
  that `alert-list-sign-in-btn` raises the `alert` wall. Its handles are `alert-list-search-input`,
  `alert-list-create-btn`, `alert-list-select-mode-btn`,
  `alert-list-settings-btn` and `alert-list-tab-{active,history}-btn`.
  `alert-list-create-btn` opens an `ALERT ON` menu. Its `Price` item is
  `alert-add-menu-price-btn`, and for a guest that click raises the `alert` wall.
  The menu item has no accessible role. Click it with
  `eval "document.querySelector('[data-testid=alert-add-menu-price-btn]').click()"`,
  because `find text "Price"` matches a covered element.
  **`alert-list-settings-btn` is walled for a guest (driven 2026-11-28 on
  `511ce25e50`, a no-session lane):** its click raised `Verify your email
  to unlock Price Alerts` (a guest JWT gets the `alert` sign-in card) and
  no settings sheet. Behind it, since `e1b0b75496`, the sheet has a `Line
  Style` row (`alert-settings-line-style-row`) saved by
  `alert-settings-save-btn`. Since `9f83a9c9b8` its control is the shared
  ComboBox on every width: inside the row press `combo-box-trigger-btn`,
  then `combo-box-option-<value>`; the old
  `alert-settings-line-style-dropdown-btn` is now only a CSS class and its
  `-{solid,dashed,dotted}-btn` options are gone (source, 2026-12-17). An alert line keeps drawing
  Solid until a person picks a style. It stayed 1 px until `0dbfcddd80`,
  which adds a `Thickness` row (`alert-settings-thickness-row`, 1 to 3 px,
  default 1, this device only). The dash is only in
  the pixels (signed-in, source; live verification pending).
  **The price box opens on the live price (driven 2026-11-16 on `6bfc742bc8`;
  `9674fb0847`, `e3687fbe7a`).** `Alt+A` on BINANCE.F ETHUSDT (pointer over
  the chart, no layer up) opened the dialog with
  `alert-dialog-custom-price-input` already holding `1822.02`, beside a Tape
  print of `1,822.26`, and `alert-dialog-set-btn` enabled; the panel's `+`, a
  re-arm and the price card's `chart-ctx-add-alert` seed it the same way, and
  a chart with no price yet opens empty and takes the live price when it
  lands (source). `alert-dialog-blocked-reason` now shows from the open on,
  except while a live price is about to fill an empty box. `Alt+A` stands
  down under any `aria-modal` layer, such as a data-terms wall. For a guest
  `Set Alert` still put a raw `Unauthenticated` in
  `alert-dialog-status-error` and raised no wall (product gap).
  **An alert needs at least one delivery option (source, `bfd23576e4`;
  live verification pending, signed-in only).** With every way off the create
  button stays disabled and says `Turn on at least one way to get this alert.`
  (its words since `d2f0f11d71`) (`dialogs.alertCreate.blocked.noChannel`);
  `Add a webhook URL, or turn Webhook off.` still wins when Webhook is on
  with no URL. Saved defaults with no email and no webhook force Toast on,
  the one-click drawing alert reads the same defaults, and an Academy card
  (`academy-attachment-notify-toast`, `-email`) disables the last box
  still on.
  **A failed delivery now shows (source, `1d48f6b088`).** A fired alert that
  could not reach Telegram raises a `kscript-alert-delivery-failed-content`
  notice (toast, notification panel and compact row), its History card reads
  `Not delivered to Telegram` (`alert-history-undelivered`), and opening the
  History tab re-reads the rows. A Telegram or webhook save can be refused
  with a named reason. A guest cannot fire an alert, so on 2026-11-05 the
  History tab opened (`aria-selected` `true`) with no undelivered row; the
  notice itself is not driven.
- **A US stock's Tape docks an Option flow section (source, `4a1cce27a2`,
  `bd1ad5dff9`, `7441f653fd`).** Under Dark pool the stock Tape now docks
  option trades of $1M premium or more in their own section with its own dock
  setting (`Option flow section` in the Tape's settings menu; the old `Opts`
  toggle is gone). In a short panel every docked section keeps its head and
  two rows and the live rows give way first. Late-report prints no longer
  enter Dark pool or the Tape's last price. The Option flow section shows by
  default (`496e83f2ed`). A guest read `us-equities-full` ON from
  `bda0563ab1` (`GUEST_DEFAULT_FLAGS`), and since `06e62c10c2` the flag is
  gone, so every session gets the stock Tape; see `rp-stock-tape` below.
- **`rp-stock-tape` (driven 2026-11-06 on `8bcd72f8f5`, chrome only).** Chart
  POLYGON AAPL from its one search row (`asset-row-AAPL|4-btn`), then open
  `Panels` → `tb-panels-row-tape`. **The stock Tape needs the stocks gate
  routed, and the operator's `.env.local` does not route it.** Without
  `VITE_STOCKS_V2_WEB_SOCKET_DOMAIN` the Tape's market lookup fails at once
  (the dump's `stock-tape-lookup` line: `outcome failed`, `v2 streaming
  websocket connection failed`) and the panel falls back to the old trades
  stream: an `AAPL/USD` head over `No trades match filters` (since
  `754f3871c0`, `tape-no-trade-feed` `No trades for this market`, driven
  2026-11-13, and on NVDA, whose pick opened the Tape, 2026-11-18 on
  `cff04f9a01`), with no
  `stock-tape-*` handle. To see the stock Tape, export the two stocks lines
  from the product's `.env.sample`
  (`VITE_STOCKS_V2_WEB_SOCKET_DOMAIN=wss://stream.stocks.openmarket.xyz/v2/`,
  `VITE_STOCKS_LIVE_FEED_URL=wss://stream.stocks.openmarket.xyz/ws`) before
  `up`; the process env wins over `.env.local`. With them the panel mounted:
  `stock-tape-panel`, `stock-tape-ticker` `AAPL`, `stock-tape-delay-line`
  `Delayed 15 minutes · Real-time` (`stock-tape-get-realtime-btn`),
  `stock-tape-venue-selector-btn` `All venues`, `stock-tape-waiting`
  `Waiting for trades...`, `stock-tape-dark-pool` (`Today`, `Prints` and
  `Levels`, `stock-tape-dark-pool-resize-handle`), and
  `stock-tape-option-flow` (`No option trades of $1M premium or more`,
  `stock-tape-option-flow-resize-handle`). Since `2a551574a0` both sections
  carry a size chip (`stock-tape-dark-pool-size-btn`, default `$1M+`) whose
  `role=menu` list of six sizes is teleported to `body`; the empty line names
  the size picked, the Dark pool floor can go under $1M (kept from
  2026-11-16, older days show `stock-tape-dark-pool-not-kept`), and a day
  holds up to 40,000 prints (source; live verification pending, the stocks
  gate is unrouted on this seat). The venue menu
  (`stock-tape-venue-menu`) held only `stock-tape-venue-menu-all-btn` (checked):
  the venues come from the prints. **No print arrived**: the gate answered
  nothing for this guest (`StreamMarkets timed out after 15000ms`), the Dark
  pool read `Dark pool prints did not load`, and the AAPL chart itself stalled
  on `Still loading... slow network` at 0 bars, so relaunch without the two
  exports for the rest of a pass. Not driven: a venue pick
  (`localStorage['stockTape.venuePicks']`, kept per pane), the row cards
  (`stock-tape-dark-pool-card`, `stock-tape-option-flow-card`,
  `stock-tape-heatmap-card`), a resize, and the off-exchange no-side rule.
  The crypto Tape shares the `stock-tape-row*` handles (`stock-tape-list`,
  `stock-tape-row-price`), so a `stock-tape-row` count is not a stock proof:
  read `stock-tape-panel` or `stock-tape-ticker`.
  **Dark pool prints on the followed chart (source, `c106437eb7`,
  `841ea60455`; not driven).** While the stock Tape is in Trades view with
  its Dark pool section open and the gate armed, the chart the Tape follows
  gets an auto-mounted `Dark pool prints` layer that is not in the
  Indicators list. Its legend row (`.is-wrun-app-layer`) carries only an eye,
  always shown; hiding it adds `.is-wrun-app-layer-hidden` and writes the
  panel setting `darkPoolOnChart` (default on). Collapsing the section, the
  Heatmap view or Dark pool off remove the layer; since `04f374a678` it stays
  on the chart when the panel is out of sight (full chart, a collapsed dock,
  another tab; source). A capped
  day reads `stock-tape-dark-pool-cut` (`Not every print of this day is
  shown: …`). Needs a printing stocks gate, which this lane lacks.
  **Since `183e61b6ee` the row also carries a settings gear (source, not
  driven).** On hover it opens a settings box with two cutoffs, `Smallest
  print` (default and floor $1M) and `Smallest flag` ($10M), kept in the
  Tape's `darkPoolChartSettings`
  (`src/utility/trades/dark-pool-chart-settings.util.ts`); still no close
  and no more menu. Price only (`Live price` since `bdac63e2d7`) now names this layer among what it pauses
  (`b7ffd40d4b`).
- **`rp-objects`.** `tb-panels-row-objects` opened `Objects`
  (`Nothing on this chart yet`) with no wall. **Folders (driven 2026-11-25
  on `ec531568de`, INDEX DXY 1h; `4cc722ac07`, `da7e64929c`).** With two
  trend lines drawn, the panel listed `Sources` and `Drawings` with a
  `Trend Line` row each (rows have no testid; click them by snapshot ref).
  A clicked row raised the bulk bar (count `1`) and
  `objects-bulk-create-folder-btn` (`New folder`) made a folder holding it,
  with a `Folder name` textbox (`Folder`) and `Remove folder`. Fill the
  textbox (`find role textbox fill "F" --name "Folder name"`, `Enter`) and
  click the folder's chevron to collapse it. `Close panel`, then `Panels` →
  `tb-panels-row-objects`, reopened it with `F` still folded, and
  `localStorage['kiyotaka.objects-panel.folders.v1']` read
  `{"guest-workspace|INDICES_OTC|DXY":{"folders":["F"],...}}` (folded names
  per workspace and market). Shift-click on a second row did not extend the
  selection, so dropping a multi-selection onto a folder (all selected move,
  one undo step) is not driven.
- **`rp-etf`.** `tb-panels-row-etfScreener` opened `etf-screener-panel` with
  `etf-screener-screen-btn` (`Largest ETFs`), `-filters-btn`, `-columns-btn`,
  `etf-screener-tab-{overview,performance,flows,dividends,holdings,risk,technicals}-btn`,
  `-add-filter-btn` and `etf-screener-sort-<column>-btn`. The rows come from
  `POST /api/v1/etf/screener`.
- **`rp-heatmap`: open it from the Panels row on a fresh boot (driven
  2026-11-26 on `1d1a3e1410`).** After a boot the ticker bar held only the
  lazy frame `tb-panel-standin-heatmap-btn`, and `find testid
  tb-heatmap-trigger-btn` found nothing; `Panels` then
  `tb-panels-row-heatmap` mounted the real `tb-heatmap-trigger-btn` and
  opened the popover. The switch raised `Order Book Heatmap`. **Off and on
  keeps the look (source, `97c5eb846e`, `377e6d5d68`, `6c66014290`,
  `9822a86129`; signed-in).** A heatmap switched off and on comes back as it
  was (its look, `lastHeatmapLook`), its size handle returns, and a switch
  the heatmap never set comes back off; the guest-only persist flag
  (`heatmapShouldPersist`) is gone. The sensitivity bar's value labels never
  print over each other: two handles close together share one row, or one
  label when the text matches (`0263b9eef0`). The TP/SL heatmap follows a
  symbol switch (`3747d6ac5a`, Hyperliquid).
- **`rp-heatmap`.** `tb-heatmap-trigger-btn` opens a `Heatmap` popover. Since
  `8b8b211759` its `tb-heatmap-toggle-btn` is the app-wide pill: a
  `<button role="switch">` read by `aria-checked` (`false`, text `OFF`, driven
  2026-10-29), and a symbol with no heatmap marks it `aria-disabled="true"`
  rather than `disabled`. Turning it on as a guest raised the
  `orderbook-heatmap` wall. **The heatmap is picked by kind (`50075ec0bd`,
  `72f6560bd3`; driven 2026-11-09 on `32dd0c6354`).** Under the switch sits
  `tb-heatmap-kinds`, the kind pills, on any market whose popover opens:
  Order Book and Options always, Hyperliquid where the market has it. A kind
  this market lacks holds dimmed (`aria-disabled="true"`, `data-held`), a
  click does nothing and its reason is an app Tooltip, not a `title` (source;
  no held pill was seen on COINBASE BTC-USD or BINANCE.F BTCUSDT),
  `tb-heatmap-kind-{book,hyperliquid,options}-btn` read by `aria-pressed`
  (pressed only for the kind that is on). With the heatmap off, a pill turns
  its kind on; with it on, a pill swaps to it. While a heatmap is on and its
  kind has two types, `tb-heatmap-variant-row` shows `Exchanges` (Single |
  Aggregate) or `Levels` (Liquidations | TP/SL) as
  `tb-heatmap-variant-{single,aggregate,liquidations,tpsl}-btn`. The old
  Source dropdown is gone (`TBSourceDropdown.vue` deleted); the aggregated
  book is the Order Book kind's `Aggregate` variant. On BINANCE.F BTCUSDT, opened from
  `tb-panels-row-heatmap`, the popover showed the switch `OFF` and two pills,
  `Order Book` and `Options`, both `aria-pressed="false"`; a click on
  `tb-heatmap-kind-options-btn` raised the `orderbook-heatmap` wall. On a US
  stock (AAPL) the `tb-panels-row-heatmap` row is listed but `aria-disabled="true"`
  (`is-disabled`), and its click opens nothing (driven 2026-11-09). Turning the
  switch on brings back the pane's last kind, kept in `localStorage`
  `heatmap.lastTypes` (source, `heatmap-last-type.util.ts`; a guest cannot
  turn it on, so not driven); a prediction market never offers or restores
  the aggregated book. A signed-in popover also carries explainer terms
  and `-denomination-<d>-btn`,
  `-resolution-{hd,4k}-btn`, `-scheme-*`, `-display-*` and `-shape-*` (source,
  not driven). Since `72f6560bd3` the Options kind's knobs live in the popover
  (`tb-heatmap-options-{metric,expiry,basis,palette}-<v>-btn`, `-style-bead-btn`,
  `-style-tile-btn`, `-magnifier-btn`, `-nodes-btn`, `-flip-contour-btn`,
  `-opacity-preset-<v>-btn`, `-sensitivity-reset-btn`,
  `-all-settings-btn`), replacing `tb-heatmap-options-settings-btn` (source,
  signed-in with OPRA data).
- **`rp-options`.** Since `b1f10f1e3b` the Options gate is the signed-in
  session (the `options-panel` flag graduated), so a guest has no door: on
  2026-11-18 on `cff04f9a01` the ticker bar had no `tb-options-btn`, the
  Panels menu no options row, and Super Search's `options chain` listed
  nothing. Before that `tb-options-btn` (`Options`) was visible to the guest
  and a click raised the `terminal` wall.
  **The head reads every futures month on a continuous CME chart
  (`685c96d6ba`, source; signed-in with CME data).** On `ES1!` the head's
  all-expiry figures (P/C, GEX, RR, expected move) come from the fold across
  every futures month, the Dashboard's own number, not the lead month (the
  commit cites `ES1!` P/C `2.17` against the Dashboard's `1.79` before). A
  refused fold shows no figures; a passing failure keeps the last ones. Check:
  the head's P/C equals the Dashboard tab's.
  **A broker session's heatmap is live from its own book (`c2c02b7b42`,
  source; needs a connected Rithmic lane).** When an order-flow session owns
  the chart's heatmap, its newest columns come live from that session's book
  and the CME delay notice gives way to `Live · {source}` in the legend; the
  session chip's hint says the columns between fill in within the delay.
  Not reachable from an agent lane.
- **A Tape section from Super Search (driven 2026-11-12, `ef5ee8b229`).** On a
  crypto chart a `liquidations` query lists
  `super-search-result-tape:tape-section:liquidations-btn` (`Liquidations`,
  `Tape: open the Tape with this section shown`) beside `panels:Tape`. Its
  click opened the Tape with `tape-liquidations` docked
  (`crypto-tape-liquidations-host`). `Dark pool` and `Option flow` are listed
  only where a stock Tape docks them; `dark pool` on a crypto chart listed
  nothing.
- **The CME depth cap line (source, `ada90837d8`).** A CME chart on a plan
  without full depth shows `cme-book-depth-line` under the Orderbook, DOM and
  Delta headers: `Your CME plan shows the top of the book. Full depth is in
  the depth plan.` with `cme-book-depth-line-door` (`See depth plan`). Not
  guest-reachable.
- **`rp-tape`, rebuilt as one tape (`ad67d47c62`, `4dae9e6136`,
  `ba8e2cc280`; driven 2026-11-02 on `a4488341f6`).** `tb-panels-row-tape`
  opens `Tape` (`src/components/trades/Trades.vue` mounts
  `CryptoTapePanel.vue` for a crypto market): `crypto-tape-panel` with
  `crypto-tape-name`, `crypto-tape-last-price` (`2,263.61▼`),
  `crypto-tape-markets-line`, and `crypto-tape-waiting` (`Waiting for
  trades...`) or `crypto-tape-failed` while it has nothing. Rows are
  `stock-tape-row` with `stock-tape-row-time`, `-price`, `-size` and a venue
  glyph; the **`SWEEP` text is gone**: `stock-tape-row-tag` is an icon whose
  `aria-label` reads `Sweep ×N`, `Block` or `N fills`, and the old rate
  readout (`2.0/s`) is gone too. On BINANCE.F ETHUSDT 2 rows printed within
  6 s; on BINANCE.F SOLUSDT 25 rows within 4 s (last `94.43▼`), so the
  2026-11-01 "empty SOL tape" was the gateway outage. The head carries the
  view tabs `stock-tape-tab-trades-btn` and `stock-tape-tab-heatmap-btn`
  (`aria-pressed`; the Heatmap view fills `crypto-tape-heatmap-host`) and
  `tape-markets-btn`, which opens `tape-markets-menu`: a size floor
  (`tape-markets-show-{all,10k,50k,100k}-btn`, `Show All trades / $10K+ /
  $50K+ / $100K+`), `tape-markets-follow-btn` (`Follow the chart`),
  `tape-markets-chart-market` (`Binance Futures ETHUSDT`) and
  `tape-markets-add-btn` (`Add a market (10 at most)`).
  **One grid, Group by and the hover cards (driven 2026-11-16 on
  `6bfc742bc8`; `4572edeb1a`, `e1d1eed6a1`).** On BINANCE.F ETHUSDT the head
  `stock-tape-columns` read `TIME PRICE SIZE` over rows on the same grid; under
  300 px the size bar and the tag drop out (source). The markets menu now
  carries `tape-markets-group`: `tape-group-by-{each,chart,1s,1m,5m,15m}-btn`
  (`Each trade`, `Match chart`, `1s` … `15m`; `aria-pressed`; `1s` by
  default since `24a1b4b7d6`, see below) and `tape-group-rows-{split,net}-btn` (`Bought and sold`,
  `Net`). `tape-group-by-1m-btn` filled `tape-groups-list` with 120
  `tape-group-row` (time, the bought and sold sums with bars, the largest
  print), the newest carrying `data-forming`; the markets line read `Binance
  Futures · 1m`, and a hovered row raised `tape-group-card` (`+$561.9K net
  02:54 to 02:55 Binance Futures`). The menu's backdrop
  (`.tape-markets__backdrop`) answers agent-browser's hit test over the
  chips once the menu has been reopened, so `find testid … click` reports
  `covered by <div.tape-markets__backdrop>`; click the chip by its
  coordinates with `mouse move` and `mouse down`/`mouse up`, then `Escape`.
  **One look, grouped by the second (driven 2026-11-17 on `60b7e6b190`;
  `24a1b4b7d6`).** A fresh Tape on COINBASE BTC-USD opened with
  `tape-group-by-1s-btn` `aria-pressed=true` (the other five `false`), 120
  `tape-group-row` in `tape-groups-list` before any pick, and the markets line
  `Coinbase · 1s`. `stock-tape-view-btn` opened `Tape settings` with no
  preset row and no `Custom` badge (`stock-tape-preset-*` and
  `stock-tape-settings-custom` count 0): Row color `Size bar`, Fade small
  prints OFF, Emphasize big prints ON, Block and Sweep tags ON, Size in
  `Coins`, Venue `Logo`, Time `Clock`, Hide prints under `All`,
  Liquidations section `Bottom`, Sound OFF. A Tape saved before this change
  with no version moves once: an old Vanilla or Flow look takes the one look
  and a stored `Each trade` reads as `1s`; a later `Each trade` pick sticks
  (source, `stock-tape-settings.util.ts`).
  **Held while grouped (driven 2026-11-19 on `413f86e5af`; `f373fcd41e`).**
  On the grouped crypto Tape the settings lines a grouped row does not read
  are disabled with the title `Applies to Each trade`:
  `stock-tape-setting-fade-small-toggle`, `-bigger-type-toggle`,
  `-tags-toggle`, the `-size-in-*`, `-venue-*` and `-time-*` buttons, and the
  `-hide-under-*` buttons (held while the sounds are off). Row color, the
  Liquidations section and Sound stayed live. Row color is held only while
  no docked section shows, and a docked section's place is never held
  (source, `STOCK_TAPE_LINE_READERS` in `stock-tape-settings.util.ts`).
  Picking `Each trade` makes the lines live again (source).
  Back on `Each trade`, a print's rows carry `cursor: pointer` and no
  `title`, and a mouse at rest on one raised `tape-trade-card` (`$231 Bought
  0.127 ETH at 1,822.02 Binance Futures 02:57:22.130`; the sentence is
  `tape-trade-card-words`) while the list froze behind `stock-tape-hold-chip`
  (`47 new`). A click pins the card and `Escape` lets go (source). On a stock
  Tape the option flow's day button `stock-tape-option-flow-range-btn` opens a
  calendar of kept days from 2026-09-04 (`f18d30947c`) and a one-share print
  says `1 share` (`ed3f299184`), both source. Docked below the
  prints is `tape-liquidations` with `tape-liquidations-head`
  (`Liquidations Today Prints Levels`), `-range-btn` (`Today`),
  `-view-prints-btn` and `-view-levels-btn`, `-collapse-btn`, `-list`, `-row`
  (with `-row-time`, `-row-price`, `-row-icon`, `-row-value`; 13 rows on
  ETHUSDT, 16 on SOLUSDT) and, in the Levels view, `-level` (16). The Super
  Search row answers `liquidations`, `trades and liquidations` and the former
  name `Trade & Liquidations` (`providers/panels.ts`). The sound control
  (`tape-sound-settings`, `-toggle`, `-picker`, `-volume`, `-option-*`) was not
  in the panel DOM for a guest; its palette row is `tape-toggle:sound` (`Tape
  sounds`, see [Super Search](./super-search-and-settings.md)). The old
  `CEXTradesStream.vue` (with `tape-pace-rate`) is now only the fallback for
  markets the new Tape cannot read: CME, OPRA, formulas and on-chain pools
  (source). **Since `754f3871c0` (driven 2026-11-13 on `963af59de1`) a
  market that publishes no trades shows `tape-no-trade-feed`, `No trades for
  this market`, never `Waiting for trades...`**: CRYPTOCAP TOTAL did, and so
  did AAPL with the stocks gate unrouted (the fallback that read `No trades
  match filters` before). **A spot venue carries no liquidation feed**: on
  COINBASE BTC-USD the dock reads `tape-liquidations-unavailable`, `No
  liquidation feed for these markets` (it read `No liquidations today` on
  2026-11-06), while on BINANCE.F SOLUSDT it printed rows. The Tape also
  matches trades under either market name, so Hyperliquid spot (`@107`, HYPE)
  should print (source). `src/components/tradeAndLiquidations/` is deleted; a stored
  `tradeAndLiquidations` pin seats the Tape (`TOOLBAR_RETIRED_PIN_SUCCESSORS`
  in `src/constants/toolbar-panels.constants.ts`) and a saved row converts
  through `src/utility/panels/trade-liquidations-to-tape.util.ts`. The earlier
  history follows.
  **Driven 2026-10-28.** `tb-panels-row-tape` opened `Tape` on
  COINBASE BTC-USD with a rate readout (`1.6/s`, `4.5/s`) and `PRICE / SIZE /
  TIME` heads, but its body still read `Waiting for trades...` after 20 s.
  `tb-panels-row-tradeAndLiquidations` opened `Trade & Liquidations` on BINANCE
  BTCUSDT, not the chart's COINBASE market, reading `Waiting for trades...` and
  `Waiting for liquidations...` at 5 s. The panels open; prints were not proved.
  **Re-driven 2026-10-29 on BINANCE.F ETHUSDT: Tape prints arrived.** Within
  5 s the Tape read `ETHUSDT 132/s` with rows such as `2,361.39 SWEEP 7.2
  20:18:06`, green and red by side, `SWEEP` tags on aggressive fills. So the
  empty Tape of 2026-10-28 was the COINBASE BTC-USD market, not the panel.
  Trades and Liquidations on the same market still read `Waiting for trades...`
  and `Waiting for liquidations...` after 10 s. Its settings show size
  thresholds (`TRADES VOLUME 50%`, `THRESHOLDS 4`), so it may list only prints
  above them. Not proved either way. Re-driven 2026-11-01 on BINANCE.F ETHUSDT
  (`120d5d5d32`): the Tape printed within 20 s (`SWEEP` rows, header `2.0/s`)
  while Trades and Liquidations still read both `Waiting for …` lines after
  15 s. Source on `849fb08e95` and `120d5d5d32`: the panel filters by its own
  size thresholds times its multiplier, unchanged. On BINANCE.F SOLUSDT the
  Tape read `Waiting for trades...` for 30 s (tab hidden, then fronted); on
  2026-10-29 it printed there, so re-drive SOL on a healthy gateway before
  calling it. Read `document.body.innerText` for the `Waiting for` lines: the
  `panel-header-title`'s container text is only the title.
- **The whole order-flow family goes quiet in a gateway outage (seen
  2026-11-01, ~21:55 UTC on).** When `tsdb-gateway.int.ore.kiyotaka.ai` stops
  resolving, Tape, Orderbook and Trades and Liquidations all sit on their
  waiting states, `connection-status-chip` reads `Reconnecting…`, and the
  console carries `v2 Orderbook socket error` and `v2 Streaming socket error`.
  `doctor`'s `v2 gateway` line says `UNREACHABLE`; check it before reading an
  empty panel as a regression. See [chart boot](./chart-boot-and-data-plane.md)
  Gotchas for the DNS detail.
- **`rp-stats`, driven 2026-10-28.** `tb-panels-row-marketStatsPanel`,
  `-volumeStats` and `-liquidityStats` opened `Market Stats`, `Volume Stats` and
  `Liquidity Stats` with no wall. Liquidity Stats drew data
  (`BOOK LIQUIDITY $27.3M`, bid and ask volume, a two-line chart). It can show
  `liquidity-stats-retry-btn` on a data failure.
- **`rp-journal`, driven 2026-10-28.** `tb-panels-row-journal` opened `Journal`
  with no wall. Source gates its writes on a guest session, so expect a
  read-only or empty list.
- **`rp-walled`, driven 2026-10-28.** The Panels rows and the ids they raise:
  `scanner` → `terminal`, `footprint` → `volume-footprint`, `chat` →
  `community-chat`, `news` → `news`, `watchlist` → `watchlist`, `editor` →
  `script-editor`, `replay` → `chart-actions`. A guest's Replay row raises the
  sign-in wall, not the upgrade dialog, and there is no `tb-replay-toggle-btn`
  or `tb-replay-locked` until Replay is pinned. Since `ad02e480b1` a fresh
  bar pins Replay, so a guest on a clean profile should see
  `tb-replay-toggle-btn` in the bar (source only, 2026-12-11,
  `61e5181b22`). Re-driven 2026-11-02 on
  `a4488341f6` with the same seven ids. The `heatmap` row opened nothing
  visible on 2026-10-28; on 2026-11-02 `tb-panels-row-heatmap` opened the
  heatmap popover (`tb-heatmap-toggle-btn`, `role=switch`,
  `aria-checked="false"`) and the switch's click raised `orderbook-heatmap`,
  the same as `tb-heatmap-trigger-btn`.
- **`rp-tape-closed`: a closed Tape stays closed on a pick (driven 2026-11-13
  on `963af59de1`; `0823ecf9b5`).** Open the Tape (`Panels` →
  `tb-panels-row-tape`), close it with `panel-header-close-btn`, and read
  `localStorage['panels.closedByUser']`: `["Tape"]`. Then make a pick that
  opens the Tape (a US stock on Trades: the AAPL `Equities` row with Enter,
  or the `&feed=trades` link): the chart moved to AAPL on `Trades` and no
  Tape opened. `tb-panels-row-tape` opened it again and wrote `[]`. The key
  is per browser and never rides the layout. The rule covers a pick's open
  only (`open('Tape', { as: 'pick' })` in `src/store/stock-tape-venue.ts`);
  the person's own Panels row and Super Search rows always open. A pick
  with the key empty opening the stock Tape is not driven (the stocks gate is
  unrouted on this seat).
- **Proof.** The panel header, the store read showing no wall (or the walled
  id), and a screenshot. Close each panel before opening the next.

- **`rp-tape-sound` (driven 2026-12-01 on `336a641123`, a no-session
  lane).** On the crypto Tape the sound lines sit in the `Tape settings`
  menu that `stock-tape-view-btn` opens (its `Sound` line), not in the
  panel body, which is why earlier passes found no `tape-sound-*` in the
  BTCUSDT panel; that menu was not driven tonight. The prediction Tape
  shows them in its drawer. Open a Polymarket market: in the
  symbol dialog fill `bitcoin`, click the `Predict` tab
  (`search-v2-category-predictions-btn`, by `find role tab --name`), focus
  the input and press `Enter` on the first event. The Tape shows `Waiting
  for trades...`; its gear is `widget-toolbar-settings-btn`. The drawer
  holds `tape-sound-settings` (`Sound OFF`); `tape-sound-toggle` turns it
  on and shows `tape-sound-over-{all,10k,50k,100k,1m}-btn`,
  `tape-sound-buy-select` (`Buy | Tick`), `tape-sound-sell-select` (`Sell
  | Tock`) and `tape-sound-volume`. `tape-sound-buy-select` opens
  `sound-picker` (401x299 on every tab): tabs `sound-picker-tab-<group>`
  classic, horns, sirens, bells, fun, anime, calm with 6, 6, 5, 6, 6, 12
  (two pages, `sound-picker-page-<n>`) and 3 tiles, 44 in all; extras
  `sound-picker-extra-{tape-buy,tape-sell,off}`. A press on
  `sound-picker-tile-train-horn.mp3` marked that tile and left the picker
  open; `Escape` closed only the picker, and the Buy line read `Buy |
  Train horn`. Sound itself is not checked (headless). The alert sheet,
  alert dialog and indicator Sounds tab use the same picker (source).
- **`rp-orderbook` pill switch (driven 2026-12-02 on `2c7f921bfc`, a
  no-session lane).** `Panels`, then `tb-panels-row-orderbook` on COINBASE
  BTC-USD, on a VISIBLE tab: `orderbook-canvas` and a live ladder with its
  imbalance line. `getComputedStyle` read `.orderbook-panel__views` height
  `24px`, padding `3px`, radius `12px`; each `segmented-{book,delta,dom}-btn`
  height `18px` and font weight `500`, the active one with
  `segmented-control__button--active`; the
  `ob-sidebar-toggle-settings-btn` svg `14px` square. `segmented-delta-btn`
  moved the active class and the thumb to Delta (white then; since
  `281c88f7a3` the switch takes the shared segment tones, so the thumb is
  grey in a dark theme; source). On a Polymarket
  market the same panel shows the Yes book in cents with `MID`.
- **`rp-tape-liq-v3` (driven 2026-12-02 on `2c7f921bfc`, a no-session
  lane).** Chart BINANCE.F BTCUSDT (symbol dialog: fill `BTCUSDT`, click
  the visible `asset-row-grp_...` BTC row, which charted
  `BINANCE_FUTURES BTCUSDT`; a `?symbol=BINANCE.F:BTCUSDT` link was
  stripped and left COINBASE BTC-USD), then `tb-panels-row-tape`. Within
  5 s `tape-liquidations` read `Liquidations Today Prints Levels` over
  rows (`20:24 60,638.6 $364`, `20:24 60,618.0 $14.2K`, ...). On COINBASE
  BTC-USD it reads `No liquidation feed for these markets`. The `/v3`
  frames themselves were not captured.

## Gotchas

- **The panel words changed case on 2026-12-02 to 12-05 (source, the
  design-system and copy rounds on `f3e42e8cc2`).** The drive records
  below quote the old words. Now: `Waiting for trades…` (one `…`
  character, not three dots) in the Tape, the stock tape and the
  Polymarket trades; `Set alert` and `Alert set`; `Line style` and the
  other alert settings labels in sentence case; the sidebar title `Order
  book`; the walls `Price alerts`, `Order book data` and `Notification
  center`. Dock empty states centre in their own list box, and the
  failed and filtered ones on the Options flow, CEX trades, dark pool,
  liquidations and Hyperliquid outcomes tapes offer Retry and `Clear
  filters` (`ea50cf64d5`, `efab0b457d`). A signed-in session also gets a
  notification bell in the top bar (`notification-bell`, its popover
  `notification-popover` with `notification-view-all-btn`; `08578e202d`);
  the footer Board seat is gone (`7a0abe3131`), and so is the top bar's
  Board door since `b15dc1ca37` (source, 2026-12-22): with
  `om-social-network` the Board opens from Super Search (`board`). On
  2026-12-06 a no-session lane had neither. Since `1937e00b59` the bell's
  popover opens only once its list code and rows are in: the bell reads
  pressed with `aria-busy` meanwhile, hover or focus prefetches the code,
  and a second press while it waits cancels the open (source, 2026-12-07
  on `a9e024b20f`).

- **An open panel width-folds the ticker bar.** With any of these panels open,
  every panel seat leaves the bar and `find testid tb-alerts-toggle-btn` fails.
  Use `tb-panels-row-<id>`, or close the panel first. With no panel open the
  seats are back: on 2026-11-01 `[data-testid$="-toggle-btn"]` listed
  `tb-watchlist-`, `tb-orderbook-`, `tb-news-`, `tb-alerts-` and
  `tb-editor-toggle-btn` (plus the unrelated `chart-symbol-interval-toggle-btn`
  and `footer-chat-toggle-btn`), and `tb-watchlist-toggle-btn` raised the
  `watchlist` wall.
- **Read the wall through the store, and unescape it.** `browser eval` returns
  the dialog store's JSON with escaped quotes; a shell `case` on `"open":true`
  never matches and the Escape is skipped, after which every later row click
  lands on the previous wall and reads as walled by the wrong id. Strip the
  backslashes before matching. One 2026-11-01 pass misread six rows that way.
- **The ETF screener can open empty for a data reason.** On 2026-10-27 and
  again on 2026-10-28 the
  proxied dev backend answered `{"total":0,"universe":0,...}`, and the panel read
  `No ETFs match this screen / 0 of 0 ETFs`. That is the backend's data, not the
  panel. Probe the endpoint before reporting it.
- **The Orderbook book was blank on 2026-10-27 and drew levels on 2026-10-28.**
  Same lane and backend, so the blank frame was not a headless limit. Wait a few
  seconds after the open and read the frame before claiming book data either way.
- **`tb-heatmap-trigger-btn` needs a click.** On 2026-10-28 a `hover` did not
  render `tb-heatmap-toggle-btn`; a click opened the popover. On 2026-11-08,
  with the Tape open at `1440`, the trigger was not in the bar at all (folded
  into Panels); `tb-panels-row-heatmap` opened the same popover.
- **A guest is offered 17 Panels rows** (driven 2026-11-02 on `a4488341f6`):
  `replay, heatmap, watchlist, scanner, etfScreener, news, chat, orderbook, tape,
  footprint, alerts, objects, journal, editor, marketStatsPanel, volumeStats,
  liquidityStats`. `tradeAndLiquidations` left the list with `ad67d47c62`
  (18 rows from 2026-10-27 to 2026-11-01); `markets`, `events`, `earnings`,
  `options` and `optionsFlowTape` are not offered.
- **The Orderbook is the hidden-tab canary (driven 2026-11-02).** The headless
  tab drifted to `visibilityState: hidden` right after `browser open` and
  again mid-pass; the Tape kept printing and every `eval` answered, but the
  Orderbook ladder never mounted its canvas until the tab was fronted. When
  `orderbook-canvas` is absent, read `document.visibilityState` before anything
  else, run `browser tab` and then `browser tab t1`, read it again, and reopen
  the panel. **On 2026-11-16 that was not enough:** with the tab fronted
  (`visible`) and the panel toggled closed and open, the canvas stayed absent
  for 21 s; a full `browser open` of the chart URL, then the Orderbook on the
  visible tab, mounted it within 3 s.
- **The US options alert lane is retired (source, `b059e70852`).** An alert on
  a US option or a US stocks tape is refused with one flat sentence
  (`dialogs.alertCreate.blocked.opra`) and no way out; `opraAlertDoorVerdict`
  answers `opra-closed` for every tier while the `opra-lanes` flag is dark
  (`a6b1b28fe1` opens the door when it is lit, source), and the `opra-alerts` flag and
  the `alert-create-opra-way-out` / `alert-dialog-opra-way-out` handles are
  gone. A guest meets the `alert` wall first, so it is not guest-driven.
- **The `Panels` row list is the full catalog.** It lists pinned panels too, so a
  row being there says nothing about the bar.
- **The Options button's visibility is a runtime flag.** Source puts it behind
  `isOptionsPanelOn()`. It rendered for a guest on this lane, but expect it to be
  absent where that flag is off.
