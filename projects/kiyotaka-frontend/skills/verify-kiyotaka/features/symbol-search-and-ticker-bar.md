# Symbol search and the ticker bar

The ticker bar is the chart's primary control strip: the symbol picker, a variant
chip, quick-interval buttons, the interval chevron, the chart-type picker, and the
layout picker. Changing any of them re-drives the whole data plane, so each proof
must show the chart actually reloaded — not just that a menu opened.
Source re-read 2026-12-29 on `origin/main` `93419404a9` (51 commits past
`51adabb614`), not driven (Aside reported a newer CLI again): Volume Footprint
now draws on tick charts and on some range charts
(`sym-footprint-built-bars`); a market link with `fresh=1` opens a temporary
chart (`sym-bot-link`); open interest, funding and the funding clock follow
each venue (`tb-oi-funding-by-venue`, `tb-funding-countdown`); published
yields draw only the days they were published (`sym-bond-published-days`).
Source re-read 2026-12-28 on `origin/main` `51adabb614` (81 commits past
`9ba696da18`), not driven (Aside reported a newer CLI again): a guest and a
new account start with the `5m`, `15m` and `1h` buttons, so `1m` has no
quick button (`int-starting-row`); a press can light its button before the
chart changes (`int-press-first`).
Source re-read 2026-12-27 on `origin/main` `9ba696da18` (231 commits past
`66d0505d53`), not driven (Aside reported a newer CLI again): published
government yields draw candles from 1w up (`sym-bond-candles`); the short
pickers agree (`sym-flat-picker-rows`).
Source re-read 2026-12-25 on `origin/main` `27d9246f9e` (67 commits past
`f8c62fa04d`), not driven (Aside reported a newer CLI again): a US stock
shows its 24 hour volume in the top bar (`tb-stock-volume`); range and tick
charts take more scripts (`int-range-charts`).
Source re-read 2026-12-24 on `origin/main` `f8c62fa04d` (82 commits past
`be62323078`), not driven (Aside reported a newer CLI again): bond
prices past a bond's last vouched day (`sym-bond-price`), range and tick
chart loading (`int-range-charts`), and 24 hour volume on back-adjusted
and on-chain markets (`tb-volume-24h`).
Driven 2026-12-23 on `be62323078`, lane `18150`, a no-session lane
driven with agent-browser (Aside would not connect), backend
unreachable: an interval switch, Heikin Ashi, an `ETHUSDT` search, the
multi-chart wall, the 14-row Panels menu, and a `100R` and a `1000T`
chart (`int-range-charts`).
Source re-read 2026-12-22 on `origin/main` `38b24349f1` (43 commits past
`bf2f6b1f7b`), not driven (Aside again reported a newer CLI): a bond chart
switches between Yield and Price, search rows show a bond's price, and
`US10` finds `US10Y` (`sym-bond-price`); a priced bond has a security info
card (`sym-security-info`); the Pulse page and its search row are gone
(`sym-memecoins`); the engine pin is `1329.213`.
Source re-read 2026-12-21 on `origin/main` `bf2f6b1f7b` (29 commits past
`05209501ae`), not driven (Aside again reported a newer CLI): the engine
pin is `1329.212`; the security info card is redrawn (`sym-security-info`).
Source re-read 2026-12-20 on `origin/main` `05209501ae` (20 commits past
`1933c0df9f`), not driven (Aside again reported a newer CLI): bond search
lists one row per yield with its yield and bp move, and the quick
dropdown has a Bonds tab (`2850fee8e1`, see `sym-bonds`); a pair typed
whole opens itself before the remembered venue (`754e9e34d6`, see
`sym-forex`); the engine pin is `1329.211`.
Source re-read 2026-12-19 on `origin/main` `1933c0df9f`, not driven (Aside
reported a newer CLI; load 32.9 on 10 cores): US stocks open on `Live
price` for everyone without the real-time add-on, guests included, and
`Price only` is `Live price` everywhere (`bdac63e2d7`, see `sym-stock-live-home`);
a typed formula takes three to five symbols in every search
(`6c72ba88c1`, `948593bc85`, see `sym-formula-chain`); the bond venue
reads `ICE` (`7b617ebcf0`, see `sym-bonds`); the engine pin is
`1329.210`. This entry
was last DRIVEN on 2026-12-18 against product tree `e807755591`
(`origin/main`, 72 commits past `a3d2fa60f4`), lane `18140`, a no-session
lane through Aside's REPL with the backend unreachable:
`tb-symbol-info-btn` opened the V2 dialog (`v2` 20, `legacy` 0: All,
Equities, Futures, Crypto, Forex, Commodities, Indices, Predict,
Economy); `ETHUSDT` in `symbol-selection-search-input` showed skeleton
rows for about 3 s, then the `ETH Ethereum · Crypto · 5 venues` asset row
(`asset-row-<id>-btn`) over BINANCE.F, OKX.F, GATE_IO.F and BYBIT.F PERP
and BINANCE SPOT. `US10Y` with `{"bonds-otc":true}` in
`kiyo.flag-overrides` showed no `search-v2-category-bonds-btn` and only a
LIGHTER.F perp row: bond search stays dark until the flags fetch answers,
and with the backend down it never does (see `sym-bonds`). Source, not
driven: Favourites and Recents keep one row per market, so
`BINANCE_FUTURES|BTCUSDT` and `BINANCE.F|BTCUSDT` are one (`c8acb10384`,
`recentTokens`; since `3ba10957d5` the key ends in the owner,
`recentTokens:guest` signed out); a typed full pair opens that venue in Super
Search, and
a crypto row's subtitle reads `SYMBOL · Venue`. Before that, last DRIVEN
on 2026-12-05 against product tree `5e29a3a700` (`origin/main`,
48 commits past `395a5ed78f`), lane `18124`, a no-session lane through
Aside's REPL: a signed-out `/chart/new?symbol=BINANCE:ETHUSDT` link still
lands on `/chart/` with that market (see `sym-new-link`), and a guest's
`aapl` lists the Stock row (`Volume, trades`, `Delayed 15 minutes`) over
`OTHER MATCHES` with no options row. Source, not driven: the dialog builds
its asset list and venue panel once per open (`31c566e668`, no visible
change); the options search lists the exact root first (`e2375cbfe9`,
behind the Options wall); a starred typed width gets its own cell so its
star can be cleared from any interval (`c65e5c96de`, behind
`typed-interval-widths` and the `Favorites` wall); a signed-in `/new` link
opens a temporary workspace (`9270815433`). Before that, it was last DRIVEN on
2026-12-04 against product tree `395a5ed78f` (`origin/main`,
41 commits past `9bee4fa4a1`), lane `18120`, a no-session lane: a typed
currency opens its dollar pair's group and Enter charts its first row, and
Bitget is gone from search and the exchange filter (see `sym-forex`).
Before that, it was last DRIVEN on 2026-12-03 against product tree `9bee4fa4a1` (`origin/main`,
53 commits past `2c7f921bfc`), lane `18123`, a no-session lane: under the
`cfd-otc` override a guest's dialog lists no BlackBull CFD row (see
`sym-cfd`), and on BTC.D the four sizes that now read `/v3` (10m, 45m, 2h,
3d) are not on a guest's dial and the Custom moment calls them not
available (see `sym-cryptocap`). Before that, it was last DRIVEN on
2026-12-02 against product tree `2c7f921bfc` (`origin/main`,
101 commits past `336a641123`), lane `18121`, a no-session lane: a Polymarket
market's 24h volume reads in shares (see `sym-predict`), and in Light the
Views rail and the exchange filter draw readable venue logos (see
`sym-light-logos`). Before that, it was last DRIVEN on 2026-12-01 against
product tree `336a641123` (`origin/main`,
32 commits past `51a3af0e08`), lane `18113`, a no-session lane: Lighter's
USDCAD perpetual reads its pair once, `USD` `CAD` (see `sym-pair-once`);
`aapl iex` in the quick search pressed the IEX cell under AAPL and Enter
charted `EQUITIES · TRADES AAPL` with the Tape's filter on IEX (see
`sym-stock`); a Polymarket market names its venue in the quiet grey ink on
the top bar and the pane header (see `sym-predict`). Not reached: the
same word past a pinned favourite or recent (no pinned row resolved on
this lane). Source, signed-in only: a coin's Options row now covers every
crypto option exchange with an exchange strip in its pane (see
`sym-kind-rows`). Before that, this entry
was last DRIVEN on 2026-11-30 against product tree `51a3af0e08` (`origin/main`,
40 commits past `ae816e402e`), lane `18112`, a no-session lane, with **no
flag override**: since `91cf8934ea` the `search-kind-rows` flag is deleted and
kind rows are every session's (see `sym-kind-rows`). A US stock's pane adds a
`Trades by exchange` group and Price only now reads `Live price`
(`1ce29b03b6`); the quick search lists a US stock's exchange doors
(`86d40b251d`, see `sym-stock`); a forex Spot row reads `Tick volume, no
order book` and `xauusd` lists `Gold in other currencies` (`b08dd61de1`).
Not reached: the stock Time and sales exchange filter (the stock tape
lookup fails with the backend down, so the crypto tape takes the panel),
`gc` (no rows), and the Refine menu's `US STOCK FEED` heading. Before that,
this entry
was last DRIVEN on 2026-11-29 against product tree `ae816e402e` (`origin/main`,
25 commits past `511ce25e50`), lane `18111`, a no-session lane, under the
`search-kind-rows` override: a US stock's pane lists Trades and Price only
over a price, change and price line summary, a click on Price only charts
the stock on Price only, and Enter on the Stock row still opens Trades (see
`sym-kind-rows`). Not reached: the Options quick view (no Options row
without a session) and the `Real-time` words (a real-time holder). Before
that, this entry
was last DRIVEN on 2026-11-28 against product tree `511ce25e50` (`origin/main`,
125 commits past `a79bf68710`), lane `18110`, a no-session lane: the interval
dial's one tray (see `tb-interval`), the empty-search line (see
`sym-empty-copy`), and the price precision row's new home in Chart
settings (see `tb-price-precision`). Not reached: the index venue (no guest
flag table loads without a session, so `indices-otc` read off; under the
`kiyo.flag-overrides` override `us500` still listed crypto rows only, its
Indices tab answered `Network issue. Results may be out of date.` with the
backend down, and `/chart/new?symbol=INDICES_OTC:US500` left BTC-USD open).
Before that, this entry
was last DRIVEN on 2026-11-27 against product tree `a79bf68710` (`origin/main`,
78 commits past `1d1a3e1410`), lane `18109`, a no-session lane (the backend
unreachable): the symbol dialog's star raises the `Favorites` wall and sends
nothing (see `sym-star-wall`); a signed-out `/chart/new?symbol=` link opens
the market on `/chart/` (see `sym-new-link`); under the dev override the
`search-kind-rows` flag lists one row per kind of market (see
`sym-kind-rows`); and under the `typed-interval-widths` override the Custom
moment offers `Use 7h`, a day-restart size now on by default, while the
signed-out chart landed on `4h` (see `tb-interval`). Before that, this entry
was last DRIVEN on 2026-11-26 against product tree `1d1a3e1410` (`origin/main`,
76 commits past `ec531568de`), lane `18108`, a guest JWT: the interval dial
held 17 options and no `Custom` for a guest; under the `typed-interval-widths`
override a guest's Custom moment read `Use 20m` with no plan sentence (custom
sizes are free on every plan since `7248dba544`), and the gateway refused the
size (see `tb-interval`). Not driven: the Yours tab's feed groups and Apply
(signed-in owners only). Before that, this entry
was last DRIVEN on 2026-11-25 against product tree `ec531568de` (`origin/main`,
142 commits past `8cd7ad448e`), lane `18107`, a guest JWT: the V2 dialog
(`v2` 20, `legacy` 0) took `PEPE` (assets left, `32 venues` right; picked
`venue-row-BINANCE|PEPEUSDT-btn`), `DOGE` (picked
`venue-row-BINANCE_FUTURES|DOGEUSDT-btn`, 265 bars) and `dxy` (INDEX DXY,
252 bars). **The `asset-row-*` handle changed:** its suffix is the server's
group id, so `dxy` led with `asset-row-grp_c31dc40108a52533…-btn` (text
`DXY USD Index Indices 103.805`), not `asset-row-USD Index|7-btn`; the
testid template (`asset-row-${asset.id}-btn`) did not change, the id did.
Match an asset row by its text, and treat every `asset-row-<name>|<n>-btn`
below as history. The interval dial's stars (see `tb-interval-stars`) and
the seat (`tb-symbol-seat`, now 180 by 36) were measured. Not driven: a
signed-in star toggle. Before that, this entry
was last DRIVEN on 2026-11-24 against product tree `8cd7ad448e` (`origin/main`,
269 commits past `92f4a841ef`), lane `18106`, a guest JWT: `tb-symbol-info-btn`
opened the V2 dialog (`v2` 20, `legacy` 0, no `search-v2-view-us-options-btn`)
and an `ETHUSDT` fill listed rows; the chart type menu listed its 15 options
and a guest's `tpo` pick raised the `Time Price Opportunity` wall (see Chart
type); the layout picker's `tb-layout-entry-2V-btn` raised the multi-chart
wall. Source only: `2M` and `4M` sizes, custom sizes on index and formula
charts, and server-read US stock sizes under a day (see the custom size
notes). Before that, last DRIVEN on 2026-11-21 against product tree `92f4a841ef` (`origin/main`, 103 commits past `7c937b0a1f`),
lane `18104`, a guest JWT with the backend answering: the V2 dialog read `v2` 20,
`legacy` 0; a bare `T` over the plot opened it with `T` typed; switches to
BINANCE.F BTCUSDT, COINBASE BTC-USD, BINANCE.F ETHUSDT, HYPERLIQUID.F BTC
and AAPL on Trades each kept `tb-symbol-info-btn` 178 px wide (see
`tb-symbol-seat`); digits now type an interval through Super Search (see
`tb-digit-keys`, corrected); `Escape` closed the interval dial; and under
the `typed-interval-widths` override the dial's `Custom` moment read
`Custom sizes are part of Plus and Max` (see `tb-interval`). The venue
list opened on the Perp pill each time (see Gotchas). Not driven: `Alt`
and `Shift` digits, the index venue, the footer session menu, day and
week custom sizes. Before that, this entry
was last DRIVEN on 2026-11-20 against product tree `7c937b0a1f` (`origin/main`,
82 commits past `413f86e5af`), lane `18104`, a no-session lane with the
backend unreachable: the V2 dialog read `v2` 20, `legacy` 0; `ETHUSDT` listed
`ETH`, `STETH` and `WBETH` and a press on the `ETH` row opened BINANCE.F
ETHUSDT (395 bars; the row had been warmed under the pointer, see the chart
boot guide's `boot-intent-warm`); `BTC` listed 101 venues at the right and a
click on its `BTCUSD HYPERLIQUID.F PERP` row opened HYPERLIQUID.F BTC; the
interval dial listed `1m` to `1w`, the seconds row, `1M` to `1Y` and `Tape`
with no `tb-interval-custom-btn`, and `1M` drew 26 bars. Not driven: the
custom size's plan sentence, the index venue and the footer session menu
(driven 2026-11-19). Before that, this entry
was last DRIVEN on 2026-11-19 against product tree `413f86e5af` (`origin/main`,
184 commits past `cff04f9a01`), lane `18103`, a guest JWT with the backend
answering: the V2 dialog's `dxy` led with `asset-row-USD Index|7-btn` (DXY
`Indices`), the pick opened `INDEX DXY` 1h with 252 bars, `us2000` led with
two `Indices` tiles and `us10y` with `US 10Y Yield` (see `sym-index`), AAPL
opened on Trades (252 bars), and at a 900 x 700 window the speed dial
`tb-interval-dial-big` stayed inside it (x 25 to 268). Before that, last
DRIVEN on 2026-11-18 against product tree `cff04f9a01` (`origin/main`, 79 commits past `60b7e6b190`),
lane `18103`, a guest JWT on the internal gateway: the V2 dialog (`v2` 20,
`legacy` 0), `btc.d` leading with `asset-row-CRYPTOCAP|BTC.D-btn`, `us2000`
listing IWM and a GATE_IO.F `US2000` perp (no index venue that night:
`indices-otc` was dark for a guest until `03b9fb5888`), `asset-row-NVDA|4-btn` to NVDA on Trades (252 bars), a bare `5`
switching `1h` to `30m` while `Alt+5` left it (see `tb-digit-keys`), and no
`tb-options-btn`. Before that, last DRIVEN on 2026-11-17 against product tree `60b7e6b190` (`origin/main`,
60 commits past `6bfc742bc8`), lane `18103`, a no-session lane on the
internal gateway (the backend unreachable; see the README's Baseline
preconditions): the V2 dialog (`v2` 20, `legacy` 0), an `ETHUSDT` fill (ETH,
`5 of 115 venues`) and its BINANCE.F row to BINANCE.F ETHUSDT, the speed
dial's `tb-interval-option-4h-btn` to `4h` (394 bars), and the header price
following Value Precision (see `tb-price-precision`). Before that, last
DRIVEN on 2026-11-16 against product tree `6bfc742bc8` (`origin/main`,
187 commits past `c7d4eccfac`), lane `18103`, a guest-JWT lane on the internal
gateway: the interval speed dial (`tb-interval-dial-big`, the `s` and `d`
rows, `Tape` in the foot, no `Custom…`) and `tb-interval-option-4h-btn` to
`4h` (389 bars) with `4h` joining the quick buttons, an `ETHUSDT` fill in the
V2 dialog and the BINANCE.F row, and the `Economy` tab (see `sym-economy`).
Before that, last DRIVEN on 2026-11-14 against product tree `c7d4eccfac`
(`origin/main`, 62 commits past `963af59de1`), lane `18103`, a guest-JWT lane with the v2 gateway pointed at the public `wss://api.chart.ore.openmarket.xyz/v2/` (see the README's Baseline preconditions): the V2 dialog (`v2` 20,
`legacy` 0), `venue-row-BINANCE_FUTURES|SOLUSDT-btn` and `-ETHUSDT-btn`, the
quick intervals, the interval menu with no `Custom…` row for a guest, and a
`GC1!` search that found nothing on this lane. Before that, last DRIVEN on
2026-11-13 against product tree `963af59de1`
(`origin/main`, 87 commits past `74ccd3cdcc`), lane `18103`, a guest-JWT lane.
Driven that day: `venue-row-BINANCE_FUTURES|BTCUSDT-btn`, `-ETHUSDT-btn` and
`-SOLUSDT-btn`; `tb-interval-pinned-1m-btn` to `1m` (586 bars on SOLUSDT);
`asset-row-CRYPTOCAP|TOTAL-btn` to CRYPTOCAP TOTAL; the AAPL `Equities` row,
whose Enter charted AAPL on Trades while a click before the row's figures
loaded charted BINANCE.F AAPLUSDT (open product gap, see `sym-stock`); and the
`&feed=trades` link to NVDA on Trades (see `sym-stock-link`). Before that, last
DRIVEN on 2026-11-12 against product tree `74ccd3cdcc`
(`origin/main`, 113 commits past `c2c02b7b42`), lane `18103`, a guest-JWT lane.
Driven that day: a `BTCUSDT` fill that listed NO bare
`asset-row-BTCUSDT|1-btn` (the option-row gap is closed by `7d837c752a`),
whose `asset-row-Bitcoin|1-btn` charted BINANCE.F BTCUSDT; Line kept from
BTCUSDT to BINANCE.F ETHUSDT (see `tb-plot-kept`); the Predict tab's
Polymarket event reading a chance in percent (see `sym-predict`); and
`tb-layout-entry-2H-btn` raising the multi-chart wall. Before that, last DRIVEN on 2026-11-10 against product tree `c2c02b7b42` (`origin/main`,
60 commits past `32dd0c6354`), lane `18103`, a guest-JWT lane. Driven that day:
the V2 dialog (v2 20, legacy 0, the same placeholder, no
`search-v2-category-yours-btn`); a `BTCUSDT` fill whose bare
`asset-row-BTCUSDT|1-btn` STILL charted a Binance option, now `BINANCE.O
BTC/USDT 25 Dec 2026 74,000 Call` (345 bars; open product gap); then
`venue-row-BINANCE_FUTURES|BTCUSDT-btn` (405 bars), `-ETHUSDT-btn` and
`-SOLUSDT-btn`; `tb-interval-pinned-1m-btn` to `1m` (499 bars) and `1h` back;
and Full chart from the palette with no pointer (see `tb-full-chart`). Before
that, last DRIVEN on 2026-11-09 against product tree `32dd0c6354` (`origin/main`,
60 commits past `943281a2eb`), lane `18103`, a guest-JWT lane. Driven that day:
the V2 dialog (v2 20, legacy 0, placeholder `Search markets, or type a ratio like
SPY/GLD`); the renamed strip and rail with the new Exchanges section (see
`sym-rail`); `venue-row-BINANCE_FUTURES|BTCUSDT-btn` to BINANCE.F BTCUSDT (381
bars); `asset-row-AAPL|4-btn` to AAPL (252 bars, the head reading `EQUITIES ·
TRADES · ALL US EXCHANGES` with no vendor code, `stock-feed-chip` `Trades`);
`venue-row-BINANCE_FUTURES|ETHUSDT-btn` to BINANCE.F ETHUSDT (250 bars); the bare
`asset-row-BTCUSDT|1-btn` STILL charting `BINANCE.O BTC/USDT 25 Dec 2026 80,000
Put` (open product gap); and Full chart's exit (see `tb-full-chart`). Before
that, DRIVEN on 2026-11-08 against product tree `943281a2eb` (`origin/main`,
59 commits past `dced88e06a`), lane `18103`, a guest-JWT lane with the gateway
name resolving through the system resolver again. Driven that day: the V2
dialog (v2 20, legacy 0); an `ETHUSDT` fill that listed ten asset rows and NO
bare `asset-row-ETHUSDT|1-btn`, whose `asset-row-Ethereum|1-btn` charted
DERIBIT.F ETH_USDC-PERPETUAL (356 bars), not BINANCE.F ETHUSDT; a `BTCUSDT`
fill whose bare `asset-row-BTCUSDT|1-btn` charted `BINANCE.O BTC/USDT 27 Nov
2026 77,000 Put` (the product gap, now on this pair) and whose
`venue-row-BINANCE_FUTURES|BTCUSDT-btn` charted BINANCE.F BTCUSDT (357 bars);
AAPL from `asset-row-AAPL|4-btn` (252 bars) with the merged feed chip
reading `Trades` and its menu (see `sym-stock`). Before that, DRIVEN on
2026-11-07 against product tree `dced88e06a` (`origin/main`,
81 commits past `8bcd72f8f5`), lane `18103`, a guest-JWT lane with the gateway
name mapped in the browser. Driven that day: the V2 dialog (v2 20, legacy 0,
no `search-v2-category-yours-btn` on a pane with no om series); an `ETHUSDT`
fill whose `venue-row-BINANCE_FUTURES|ETHUSDT-btn` charted BINANCE.F ETHUSDT
(333 bars) and whose bare `asset-row-ETHUSDT|1-btn` STILL charted a Binance
option, a call this time (`BINANCE_OPTIONS` `ETH-261109-2275-C`, 11 bars,
`BINANCE.O ETH/USDT 9 Nov 2026 2,275 Call`); `footer-undo-btn` (`Undo Change
symbol`) back from it; an `AAPL` fill whose `asset-row-AAPL|4-btn` still
showed its price (`342.96 ↓ 0.36%`, see Gotchas) and charted POLYGON
`AAPL/USD` (252 bars, `343.59 ▼ AAPL`); and `tb-interval-pinned-1m-btn` to
`1m` (431 bars) with `Undo Change interval` back to `1h`. Before that, DRIVEN
on 2026-11-06 against product tree `8bcd72f8f5` (`origin/main`,
119 commits past `87a325f4ab`), lane `18103`, a guest-JWT lane with the gateway
name mapped in the browser. Driven that day: the V2 dialog (v2 20, legacy 0);
an `AAPL` fill listing ONE stock row (`asset-row-AAPL|4-btn`, `AAPL Apple Inc.
Equities`) whose click charted POLYGON `AAPL/USD` (252 bars) with the bare
ticker everywhere a user reads it (`EQUITIES · TRADES · ALL US EXCHANGES AAPL`
on the symbol button, `344.99 ▲ AAPL` as the tab title, `Trades · All US
exchanges` in the legend) (see `sym-stock`); the chevron interval menu on AAPL
with no seconds section against BTC's `tape`, `1s` … `30s`; and an `ETHUSDT`
fill whose bare `ETHUSDT` row STILL charted a Binance option put
(`BINANCE_OPTIONS` `ETH-261113-2250-P`, title `ETH - 261113 - 2250 - P`).
Before that, DRIVEN on 2026-11-05 against product tree `87a325f4ab` (`origin/main`,
123 commits past `8436920004`), lane `18103`, a guest-JWT lane. Driven that
day: the V2 dialog (v2 20, legacy 0), an `ETHUSDT` fill whose bare `ETHUSDT`
row STILL charted a Binance option put (`BINANCE_OPTIONS`
`ETH-261113-2275-P`, 252 bars) and whose `Ethereum` row went to BINANCE.F
ETHUSDT, `footer-undo-btn` (`Undo Change symbol`) and `footer-redo-btn` back
and forth, the new dollar-pair lead for a typed currency (`JPY`, `eur`) with
the `EUR/USD` row charting FX_OTC `EUR/USD`, and the quick search's typed
`XAUUSD` row (see `sym-forex`). Before that, DRIVEN on 2026-11-04 against product tree `8436920004` (`origin/main`),
lane `18103`, a guest-JWT lane with the gateway resolving. Driven that day: the
V2 dialog (v2 20, legacy 0), an `ETHUSDT` fill whose bare `ETHUSDT` row STILL
charted a BINANCE.O put (now `29 Jan 2027 3,200 Put`, 127 bars) and whose
`Ethereum` row went to BINANCE.F ETHUSDT, the footer's `Undo Change symbol`
back to COINBASE BTC-USD, `tb-interval-pinned-1m-btn` and its `Undo Change
interval` back to `1h`, and the `CME` tab, which failed for the guest (see
Gotchas). Before that, DRIVEN on 2026-11-03 against product tree `215896e614` (`origin/main`),
lane `18103`, a guest-JWT lane with the gateway name mapped in the browser
(see the README). Driven that day: the V2 dialog (v2 20, legacy 0), an
`ETHUSDT` fill whose bare `ETHUSDT` row STILL charted a BINANCE.O put
(`5 Nov 2026 2,275 Put`, 13 bars) and whose `Ethereum` row went to BINANCE.F
ETHUSDT (488 bars, `2252.19 −0.545%`), the footer's `Undo Change symbol`
back from the put to COINBASE BTC-USD, `BTC.D` through
`asset-row-CRYPTOCAP|BTC.D-btn` (250 bars, `60.30% ▲ BTC.D`), the restyled
chart-type menu (15 options in five `role=group` families) with Heikin Ashi
and its `Undo Change chart type`, `tb-interval-pinned-1m-btn` and `Undo
Change interval` back to `1h`, the layout picker's `tb-layout-entry-2H-btn`
raising the `multi-chart` wall, and the hover quick search's `SOLUSDT` pick
to BINANCE.F SOLUSDT. Not driven that day: the Predict tab, the input-method
guard, the hover peeks and a narrow viewport. Before that, DRIVEN on
2026-11-02 against product tree `a4488341f6` (`origin/main`), lane `18103`, a
guest lane with no JWT, on a quiet machine (load 2 to 5 on 10
cores). Driven: the V2 dialog (v2 20 testids, legacy 0), an `ETHUSDT` search
whose `Ethereum` row went to BINANCE.F ETHUSDT (464 bars, OI `$5.36B`,
funding `+0.0017%`) and whose bare `ETHUSDT` row STILL charted a BINANCE.O
put (`2 Nov 2026 2,250 Put`, 60 bars; the row arrives in a second batch about
8 s after the fill, a 3 s read listed the `Ethereum` row alone), `BTC.D` (250
bars, `60.36% ▼ BTC.D`), the Predict list through the Browse rail's
`search-v2-view-predictions-btn` (chips `all` pressed, `polymarket`,
`hyperliquid`; 22 rows; the Senate event charted, 143 bars, `25.5¢`) after
the tab's own click was `covered by <div.dialog-style.dialog-overlay>`, the
hover quick search to BINANCE.F SOLUSDT (`quick-search-v2-group-Solana|1-btn`,
250 bars), the `1m` pin (318 bars), the chevron to `5m`, the in-chart menu
back to `1h` (`Undo Change interval`), Heikin Ashi (`plotType=heikinAshi`,
the trigger's label `Heikin Ashi`, `Undo Change chart type`) and its undo,
the one-menu rule (15 chart-type options to 0 when the layout picker opened,
16 cells, four `role=switch` sync rows), the matrix cell's `multi-chart`
wall, the Panels menu (**17** rows, the Trades and Liquidations row gone),
the Options button's `terminal` wall, the footer undo and redo around the
option-put switch (`Undo Change symbol` back to BTC.D, `Redo Change symbol`
to the put, undo again), and the symbol button's logo (`f08ff46099`:
`LogoImage` is `aria-hidden`, so the accessible name is still `COINBASE
BTC-USD` while `textContent` now starts with the logo's letters,
`BTCOINBASEBTC-USD`). Not driven: the Equities tab, the input-method guard
(`ime-key-filter.util.ts` unchanged), the hover peeks, and the quick search
on a Polymarket chart, where `SOLUSDT` listed no `quick-search-v2-group-*`
in 12 s (it listed them at once on BTC.D). Earlier, 2026-11-01 on
`120d5d5d32` (`origin/main`, lane `18103`, no JWT, load 3 on 10 cores).
Driven: the V2 dialog (v2 20 testids, legacy 0, the same nine tabs), an
`ETHUSDT` search whose `Ethereum` row went to BINANCE.F ETHUSDT (440 bars, OI
`$5.31B`, funding) and whose bare `ETHUSDT` row STILL charted a BINANCE.O put
(the gap is not fixed, see below), the Equities tab narrowing `ETH` to 24 ETF
rows, `BTC.D` (250 bars), the Predict tab (chips `all` pressed, a Polymarket
Senate event charted, 119 bars), the hover quick search to BINANCE.F SOLUSDT,
the `1m` pin, the chevron to `5m` (17 options under four sections), the in-chart
interval menu back to `1h` (its `chart-symbol-interval-*` testids), Heikin Ashi
and back, the layout picker (four `role=switch` sync rows, the matrix cell's
`multi-chart` wall), the Panels menu (18 rows, no `tb-panels-reason-*`), the
Options button's `terminal` wall, the input-method guard, and, for the first
time, **the footer undo and redo** (`Undo Change symbol` put COINBASE BTC-USD
back and `Redo Change symbol` re-charted ETHUSDT; an interval step read `Undo
Change interval`) and **the one-menu rule** (opening the layout picker closed a
click-pinned chart-type menu). Earlier, 2026-10-29 on `78ec9625d9` (`origin/main`,
lane `18103`, no JWT): the V2 dialog (v2 20 testids,
legacy 0, nine visible tabs with no `HIP-4`), the new Predict tab with its
venue chips and a Polymarket event picked onto the chart, an `ETHUSDT` search
and a one-click switch to BINANCE.F ETHUSDT (367 bars, OI and funding), the
`1m` and `1h` pinned buttons, Heikin Ashi and back to candle, the layout hover
peek (its sync toggles are now switches) and its `multi-chart` wall, a CRYPTOCAP
`BTC.D` main series, the hover quick-search list (a pick switched to BINANCE.F
SOLUSDT), and the input-method guard, whose composing `Escape` no longer closes
the dialog. Earlier: 2026-10-28 on `29c9cda0a2` (the interval chevron to `5m`,
the in-chart interval menu beside the legend, the Equities tab). Not driven:
the memecoin rows (signed-in only) and the third interval menu in
`ChartArea`.

## Sub-features

- `sym-search` the symbol dialog opens, searches, and switches symbol.
- `sym-rail` the left rail: the kinds All, Stocks, Futures, Options (signed-in
  only; `opra` itself reads on for a guest since `6b3e077975`), Predictions, and an Exchanges section that narrows the
  dialog to one exchange family.
- `tb-full-chart` the pane's Full chart button hides the bars around the chart;
  its Exit control sits below the hover toolbar and `Escape` also leaves.
  Since `cb3374bd95` the clock stays on screen in full chart mode
  (`full-chart-clock`, the timezone tooltip's name;
  `src/components/chart/FullChartClock.vue`): one per grid, at the bottom
  right of the time axis left of the price axis, on the expanded cell or
  else the bottom-right cell; a narrow cell drops the zone label, then the
  clock (`full-chart-clock--<fit>`). It takes no pointer, stays out of
  captures, never shows on a phone, and leaves the DOM outside the mode.
  Source only (2026-12-14, `d6a48d4bcd`); a guest enters Full chart and
  expects `full-chart-clock` reading the footer's time.
- `sym-scope` the scope chips filter results (`search-v2`).
- `sym-memecoins` the gated memecoin lane, liquidity-floor refinement, and
  memecoin rows load or report their explicit warning/empty state. Since
  `8393f7bc43` the Pulse page and its doors are gone (the footer button, the
  new-tab row, the Super Search row, the closing row in search, the token
  panel's back button): `/chart/pulse` lands on the chart, while
  `/chart/pulse/<mint>` still opens the token for a signed-in session. The
  compact board (`pulse-compact-board`) stays in the Markets panel while the
  focused chart holds a memecoin. Source only (2026-12-22, `38b24349f1`);
  guest recipe: open `/chart/pulse` and expect it to land on
  `/chart/`.
- `tb-interval` quick buttons, the interval chevron and the in-chart interval
  menu beside the legend change interval. Since `8eb725bd17` the chevron opens
  the speed dial for every desktop user (the `interval-menu-short` flag is
  gone): eight standing sizes large, one row per unit led by its sign, `Tape`
  in the foot.
- `sym-economy` the dialog's `Economy` tab lists only economic publishers
  (`e12e19a764`): driven 2026-11-16, `find role tab click --name "Economy"
  --exact` listed economic series (India Foreign Exchange Reserves first) and
  no FINRA short-volume rows.
- `sym-stock-live-home` (`bdac63e2d7`) a US stock opens on `Live price`
  for everyone without the real-time add-on, guests included, and on
  `Trades` for an add-on holder; a chart already on Live price keeps it,
  and a chart holding a trades tool opens Trades. `stock-feed-home`'s star
  follows the tier, and the words are `Live price`, `Live price ·
  estimated price, no trades`, `Keep Live price` (`stockFeedHome` in
  `src/utility/stocks/stock-feed.util.ts`). Guest recipe: search `aapl`,
  press Enter, expect `stock-feed-chip` reading `Live price`. Source only
  (2026-12-19, `1933c0df9f`). This replaces the older line that Enter on
  the Stock row opens Trades.
- `sym-formula-chain` (`6c72ba88c1`, `948593bc85`, no flag) a typed
  formula of three to five symbols (`BTC + ETH + SOL`, `SPY / GLD / TLT`)
  offers a Plot row in Super Search, the ticker's quick search, the symbol
  dialog and the phone's add-symbol sheet; legs share an asset class where
  they can. A sixth symbol is refused by name: the Super Search row stays,
  greyed with the cap sentence, and the dialog shows `A formula can hold up
  to 5 symbols` and keeps the typed words (`MAX_FORMULA_SYMBOLS`,
  `src/utility/symbol-selection/typed-formula-parse.util.ts`). The search
  card grows with a formula's wrapped rows (`6ff6ea14ba`). Guest recipe:
  type `SPY / GLD / TLT` in Super Search, expect a `Plot` row, press it
  and expect three legs in the chart title; type six and expect the greyed
  row. Source only (2026-12-19).
- `sym-bonds` (`e807755591`, dark behind `bonds-otc`, not a guest default)
  government bond yields on the venue `BONDS_OTC`: 262 instruments in 30
  countries (`US10Y`, `DE02Y`, `GB10YIL`), a `Bonds` tab
  (`search-v2-category-bonds-btn`) in the full dialog and, since
  `2850fee8e1`, in the quick dropdown's compact strip too, a Bonds class
  chip and the typed word `bonds` as a scope token. Since `2850fee8e1`
  search lists one row per yield: a bond row hides its index twin
  (`US02Y`, `US05Y`, `US10Y`, `US30Y` on `INDICES_OTC`) and its publisher
  twins on the All scope, while the Indices tab keeps the four index rows;
  a bond row prints its yield (`4.980%`) and its day move in basis points
  (`↑ 1.2 bp`, `↓ 1.2 bp`, `0.0 bp`). The quick dropdown's Bonds tab sends
  no gateway request and opens on each lead country's 10-year yield (US,
  DE, GB, JP, FR, IT), cut at five rows with a `See all Bonds` tail; its
  figures are `quick-search-v2-bond-figure`; a typed tenor (`10y`) or the
  venue word (`ice us10y`) lists bonds there too (`bondLanePolicy` in
  `src/utility/tickerBar/quickSymbolSearchDropdown.ts`).
  Since `7b617ebcf0` the venue label reads `ICE`, not `Bond`
  (`BONDS_OTC_VENUE_LABEL`), and a token saved as `BOND|...` still reads
  back as ICE. The gate reads the venue's flag and stays dark until the flags fetch
  answers, so the dev override alone does not light it on a lane whose
  backend is down. Recipe: a lane whose flags fetch answers, set
  `{"bonds-otc":true}` in `kiyo.flag-overrides`, reload, open the dialog,
  type `US10Y` and expect the Bonds tab and one `US10Y` bond row with its
  yield and bp move (the Indices tab still lists the index row); open the
  quick dropdown's Bonds tab and expect five 10-year rows with
  `quick-search-v2-bond-figure`; remove the override and expect no tab.
  Source only for the yield rows and the quick tab (2026-12-20,
  `05209501ae`). History starts 2026-12-17, so the candles are thin.
  Attempted 2026-12-18 on `e807755591` with the backend unreachable: no
  tab, a LIGHTER.F perp row only. Source: `src/utility/symbol-search-v2/bond-search-gate.util.ts`,
  `src/components/symbolSearchV2/CategoryStrip.vue`, product doc
  `docs/features/data/bonds-otc.md`.
- `sym-bond-price` (`8c87591f85`, `c99bdf29cf`, `d8a111cb15`, behind
  `bonds-otc`, signed in, only yields with a reference bond) a bond chart
  gets `tb-bond-value-switch` with `tb-bond-value-yield-btn` (the default)
  and `tb-bond-value-price-btn`.
  Since `1923d28fa3`, `414ef29f5b` and `e7c8e1ec87` the switch also
  shows on a bond whose own price the server stores and on 78 yields a
  government publishes once a day; those draw as a line or area at 1d, name no
  bond and carry no benchmark marks. Since `a0d137c1c8` they draw as candles
  at 1w, 1M, 3M and 1Y, made from the published days (`sym-bond-candles`). Greece and Thailand have prices
  (`74706be544`). An alert is refused in Price. Source only
  (2026-12-23): with the `bonds-otc` override this lane's `US10Y` search
  still listed no bond row. Price redraws the candles per 100 of face
  value with two decimals and names the bond in the legend (`5.000% Nov
  2036`); it is saved with the chart, undoes, and Reset style returns to
  Yield. In Price, marks on the time axis show where the benchmark bond
  changed (`bond-benchmark-mark-<key>`, hover card `bond-benchmark-tip`).
  Search rows print the price beside the yield (`asset-row-bond-price`,
  `venue-row-bond-price`, `single-row-bond-price`,
  `quick-search-v2-bond-price`), and `US10` finds `US10Y` unless a real
  ticker is named that. Desktop only, one symbol, not a formula. Source only
  (2026-12-22, `38b24349f1`;
  `src/components/TickerBar/TBBondValueSwitch.vue`); recipe: on a lane whose
  flags fetch answers, open `US10Y` on ICE, press Price, expect values near
  100, undo, expect the yield.
  Since `daaa018fb6` the bonds behind each yield come from a published file,
  so they can change with no release. Past the last day the file vouches
  for, Price draws no new candles and the legend and search show no bond
  or price. Since `ad0ae52725` a bond with ICE's own price shows it from
  the first load (source, 2026-12-24).
- `tb-volume-24h` (`7d97a00f15`, `07e301bff7`) `24H VOLUME` stays on a CME
  chart with `B-ADJ` on, where it used to disappear. An on-chain pool priced
  in another token (BONK/JUP, for one) shows its 24 hour volume as
  unavailable. Source only (2026-12-24,
  `src/composables/markets/useMarketStatsData.ts`,
  `src/services/market-metrics.service.ts`).
- `tb-price-precision` the header price, its popover and the tab title print
  at the chart's Value Precision (Integer or Manual N) on every symbol,
  crypto indices such as BTC.D included (`8683fb99d7`, `8733808579`).
- `tb-digit-keys` a number-row or Numpad digit opens Super Search with the
  digit typed, and `Enter` switches the interval (`30e7cf86f1`); no bare
  digit switches by itself any more. Ctrl, Cmd and Alt with a digit go to
  the browser (`f0e506ecaf`).
- `tb-symbol-seat` the symbol button keeps one width for every market, so
  the interval buttons do not slide on a symbol change (`9c5a2b92b4`).
- `tb-interval-stars` in the interval dial, the favourite intervals show a
  star at rest and the others show one on hover; a star click adds or
  removes a quick button (a guest gets the `Favorites` wall) (`3c29470121`).
- `int-range-charts` range bars (`NR`, `56e978d6bb`) and tick bars (`NT`,
  `cad1a5fc1a`), both dark behind `range-charts` and `tick-charts`
  (unminted, absent and guest read off; desktop only; an engine that
  cannot draw range bars reads them off). Lit, the interval dial gains a
  range row `tb-interval-dial-row-R` with `1R`, `10R`, `100R` and `1000R`
  (`tb-interval-option-100R-btn`, labelled `100R: <size times the price
  step> range`) and a tick row `tb-interval-dial-row-T` with `1T`, `10T`,
  `100T` and `1000T` (`100T: 100 trades per bar`, `1T: 1 trade per bar`;
  `1T` and `10T` since `e64e7c9dff`, `TRADE_COUNT_SIZES` in
  `packages/wrun-chart-host/src/utility/chart/trade-count-bars.leaf.ts`); since `730e188264` a single
  refused size shows its reason in that size's own hover title, and
  `tb-interval-range-refusal` carries only a refusal of the whole row; a starred or active size becomes
  a rung (`tb-interval-pinned-100R-btn`), and a guest's star press meets
  the signup wall. The chart keeps a `1m` or `1s` label and holds the size
  in `axis.rangeBars` (tick bars in `axis.tradeCountBars`). Since
  `0507e9fa04` and `f83a1bc943` the source rule is
  (`src/utility/chart/range-source-rule.util.ts`): a size a minute
  spans at most once folds 1-minute candles; a smaller one folds
  1-second candles where the viewer may load seconds, else is refused
  (`seconds-need-plan` or `seconds-need-sign-in`); a market with no
  seconds at all (US stocks, forex, indices, CFD brokers) folds 1-minute
  candles while a minute spans at most 3 sizes, else `size-too-small`.
  History reaches back through the held minute and hour tiers rather
  than about 10 days, a chart shorter than a screen keeps filling from
  the hours (`42eb5cf528`), and a symbol change keeps the size and refits
  the price scale (`10d2ef639d`). On Custom, `R` typed before the number
  is kept (`76abdd10c4`). Source only (2026-12-12, `4feda540a8`).
  Since `597a708095` a `1s`-source range chart attaches older minutes,
  then hours, under its seconds once they run out (the end-of-data toast
  names the tier), and since `830514d408` a stock's first-screen loader
  lowers once its fast history is in. A chart type on built bars: a tick
  chart takes Heikin Ashi and keeps it entering or leaving (`0869bef008`),
  and since `98573ceb6a` Volume candles too; a range chart refuses both
  and lands on candles, and TPO stays greyed on both (Volume Footprint runs
  since `644b804a54`, see `sym-footprint-built-bars`)
  (`builtBarsWearPlotType`, `src/utility/chart/range-chart-gates.util.ts`).
  Indicators on a range chart (`241de83955`, `597a708095`): besides the
  10 built-ins cleared before (SMA, EMA, WMA, HMA, VWMA, Bollinger Bands,
  MACD, ATR, Stochastic, OBV), RSI, Stochastic RSI, Volume, CCI,
  MFI, ADX, Aroon, Keltner, Donchian, Momentum, Rate of Change, Williams
  %R, ADL, Awesome Oscillator, Chaikin Money Flow, Parabolic SAR and
  Supertrend run (`WRUN_RANGE_BUILTIN_KEYS`,
  `packages/wrun-chart-host/src/utility/wrun/wrun-range-builtins.leaf.ts`),
  and VWAP runs unless its anchor is `Custom` (since `e051e50da6` its line
  draws from the first bar). Since `9f67ad7197` an own, community or store
  package, or an editor draft, runs on a range chart too when it reads
  what a range bar can answer. Since `68dfd1e4db` that is the bar's own
  prices, volume and their blends, the time facts of its open
  (`bar_open_sec`, `trade_date`, `session`), and closed candles of a
  coarser interval of the chart's market. A refused feed is named: `<name>
  reads <feed>, which a range chart cannot give. Pick a time interval to
  use it.` The older sentences, `<name> works with bar times, and range
  bars have no time of their own. …` and `<name> is off on a range chart.
  …`, remain for the other refusals (source, 2026-12-25)
  (`packages/wrun-chart-host/src/utility/wrun/wrun-range-sheet-rule.util.ts`);
  a strategy, another series, Ichimoku, Pivot Points, Zig Zag, Bar
  Statistics, heatmaps, the Aggregated footprint, TPO, hosted runs and
  indicator alerts stay refused. The Fixed Range Volume Profile tool draws on
  a range
  chart and, since `98573ceb6a`, on a tick chart. Since `2fccc35cf0` the Visible
  Range Volume Profile runs on a range chart at its plain visible-range
  scope: its window is the bars in view, from the source candle of the
  left-edge bar to one source candle past the next drawn bar (or to now
  when the newest bar is in view), and it needs the engine's
  `builtBarsProfileWindowLevel` 2, which the engine reports since
  `1329.185` (pinned now: `1329.208`) (`src/utility/chart/built-bars-profile-engine.util.ts`,
  `src/indicators/controls/visible-range-volume-profile/range-chart-window.ts`).
  The session profiles, the Aggregated profile and footprint, heatmaps and TPO
  stay refused on both. **Built-ins on a tick chart** (`98573ceb6a`,
  `5e161cc8cd`; `TRADE_COUNT_ROW_RULES`,
  `src/utility/chart/range-chart-gates.util.ts`): VWAP on every anchor but
  `Custom`, the Visible Range Volume Profile at its visible-range scope
  (zoomed too far out it reads `Zoom in to see the profile. …`), and
  Cumulative Volume Delta, Volume Delta and Buy/Sell Volume Ratio for the
  chart's own market. Since `5e2b9c8d91` and `fc4fa9a148` they draw on CME
  (in contracts, also for a row saved in USD) and on US stocks. A delta
  row on another or several venues, a CVD drawn as candles or over a
  rolling window, and a market whose volume units are not proven (OKX
  swaps, inverse books) keep an empty pane with the legend row and its
  settings (`e2b779214c`): the chip reads `Off on a tick chart`, its hover
  `Off on a tick chart. Pick a time interval to use it.` Bar
  Statistics, CVD Flow Dominance, Pivot Points and Volume Bubbles are
  refused in the Indicators list (`wrun-tick-builtins.leaf.ts`). Since
  `27e89644ee` Big Trades draws on a tick chart at every size: one order
  is one bubble, on the bar that holds its first trade, at the order's
  average price (`WRUN_TICK_TAPE_PACKAGES`,
  `packages/wrun-chart-host/src/utility/wrun/wrun-tick-tape.leaf.ts`); a
  range chart still refuses it. Since `27e122317b` every add door (the
  dialog, the Super Search registry row and the window door) asks the
  same built-bars rule before mounting, and a refused package mounts
  nothing; since `960819b900` a refused Timeframe Matrix drops its small
  charts with the `Off on a tick chart` chip. Source only (2026-12-18,
  `e807755591`): `tick-charts` is still dark and not a guest default, and
  on a lane whose flags fetch fails the override cannot light it. Since `2811b0c3d6` a tick chart runs a person's own browser
  Indicator (an own, community or store package, or an editor draft)
  when it asks for plain `ohlcv` and `time` inputs (`bar_open_sec`,
  `trade_date`, `session`) and, since `68dfd1e4db`, closed candles of a
  coarser interval of the chart's market or `trades` volume by side: a
  strategy, `bar_close_sec` or `session_last`, a still-forming coarser
  candle, any other feed (`<name> reads <feed>, which a tick chart cannot
  give. …`), a hosted run or a row budget below the drawn bars refuse
  after the add with a parked legend line
  (`packages/wrun-chart-host/src/utility/wrun/wrun-tick-run.util.ts`). A
  range chart has its own rule for those packages, above.
  Range fixes since `eb24274710`, `0772df9ab7` and `ab4c60a861`: the price
  scale lands under the loading cover with no glide after the first
  screen, the cover stays up through a market switch and the time tiers
  redraw once, and a dragged (Manual) price scale refits until the new
  market's first screen is complete (debug ring `range-first-screen`).
  Since `65577a2cc8`, `91bdc99a14` and `f1d6eb935a` a seconds range chart
  fills its first screen in one round of requests and the cover lowers as
  soon as a screen of bars is drawn. Since `12c848c7d1` the price under a
  range size in the interval menu holds its place from the moment the menu
  opens (`.tb-dial__range-price`, `.is-out` until it is known). Source only
  (2026-12-16, `435636987f`). A range chart
  also gains `Phantom bars` in Chart settings (`phantom-bars-setting-row`,
  title `Fill price gaps with empty bars`; `axis.rangeBars.phantomBars`),
  one undo step per flip (`Phantom bars on` / `off`), and a Super Search
  toggle row `Phantom bars` (`toggle:phantom-bars`; `phantom`, `range
  gaps`, `empty bars`) only while the active chart is a range chart.
  Since `ce8e3d9076` an interval step's undo carries Phantom bars too
  (`100R` with Phantom on, then `5m`, then Undo is `100R` with Phantom on;
  a tick chart entered from a range chart returns the same way), a flip
  by any writer (the person, a peer's frame, undo or redo) keeps the
  view and does not refetch a `1s` chart, and each fixed-range box has
  one plan (`src/utility/undo/chart-interval.undo.ts`,
  `src/utility/chart/range-chart-actions.util.ts`; source, 2026-12-14,
  `d6a48d4bcd`).
  Source only (2026-12-13, `597a708095`; product docs
  `docs/features/chart/range-charts.md`, `tick-charts.md`).
  Tick bars are crypto, CME futures and, since `0f6b362f74`, US stocks on
  the Trades feed (built in the browser from the consolidated tape: the
  EQUITIES tape read, then the stocks gate's per-print TRADE). A stock on
  Price only refuses with `Price only has no trades to count. Switch the
  chart to Trades for a tick chart.` (`stock-price-feed`; since
  `bdac63e2d7` the words read `Live price has no trades to count. Switch
  the chart to Trades for a tick chart.`). Without the
  real-time add-on a stock's tape is 905 s late, so its bars are about 15
  minutes late. `NYSE` names no tape, so the door waits up to 15 s on the
  tape lookup (a size pick 3 s) and keeps the saved size on a miss; a
  failed wait draws an empty series with `history-unavailable`
  (`8475611680`). A Regular chart never reads past the last 16:00 close
  (13:00 on an early close), and the count restarts at 09:30 New York
  (Regular) or 20:00 (Extended). A tick chart scrolls back through stored
  bars, up to 40,000, on crypto (`crypto`, `hip3`; since `d380965baf`, and
  at `1T` too since `98573ceb6a`) and, since `98573ceb6a`, on a CME
  contract and a US stock on Trades at `10T`, `100T` and `1000T`, where the
  read reaches back 2, 14 and 90 days and the stored bars are drawn only
  when the browser's own trades rebuild them. The left wall card then
  reads `Tick charts go back up to 40,000 bars. Pick a time interval to
  see further.`; `1T` on CME and stocks has no stored bars and keeps the
  `historyReach` card (`On a tick chart, bars are built from recent trades
  only. Older history comes later.`)
  (`src/utility/chart/trade-count-stored.util.ts`,
  `src/components/dialogs/EndOfDataInfoToast.vue`). The store began
  keeping these bars only days ago on CME and stocks, so a short history
  there is not a regression by itself. Since
  `22b674fa7c` a continuous CME tick chart (`NQ1!`) with back-adjustment
  off draws the previous contract's stored bars before the roll, one
  contract back at most, also after that contract expired (`043361b6eb`);
  back-adjusted it draws the lead contract only, and where the store
  cannot prove the join it draws nothing before the roll. A tick bar that
  shares its second with a neighbour prints milliseconds on the time axis.
  A market with no recent trades says so over the empty plot
  (`tick-chart-empty-line`). Source only (2026-12-16, `435636987f`). Super Search finds `100R`,
  `range 100`, `100T`, `tick 100`, `1 tick` and `1 trade per bar`
  (`rangeSizes.ts`, `tradeCountSizes.ts`); a bare `1` or `10` names no
  tick size. Refusals are toasts such as `This symbol has no
  listed price step yet, so it has no range sizes.`, `This size needs
  1-second candles. Sign in, or pick a larger size.` and `Tick charts are
  on crypto, CME futures and US stocks on the Trades feed.` The 4.64.0 `Range
  charts.` launch window is gone (`72e93371a2`). Since
  `0e1a4cbc19` release 4.67.0 `Tick charts.` has its own window
  (`tick-charts-launch-hero`, `Tick charts are here.`, tabs
  `tick-charts-launch-hero-tab-<size>`, buttons
  `release-spotlight-tick-charts-try-btn` `Try a tick chart`, which opens
  the dial at the tick row and picks nothing, and
  `release-spotlight-tick-charts-not-now-btn`). Since
  `9c8bdac054` it no longer opens by itself: press `release-notes-watch-btn`
  on 4.67.0 in Settings > Release notes. **Also new on 2026-12-16** (source only, `a3d2fa60f4`): a tick
  pane keeps `Loading candles…` until its first bars draw
  (`843e3ba7da`); Go to date works on a tick chart, centring a time inside
  the drawn bars, reading stored pages for an older one, and past its
  reach leaving the chart in place with the reach sentence
  (`2b560d0369`); Compare reads `Compare is off on a tick chart. Pick a
  time interval to compare.`; an indicator's `Show on` list has a `Tick
  charts` entry; and a six digit custom range size fits the menu
  (`14d2218167`). Guest recipe on
  a lane: set `localStorage['kiyo.flag-overrides']` to
  `{"range-charts":true,"tick-charts":true}` (honoured only on a dev build
  or an internal role, `src/store/feature-flags.ts`), reload, open
  `tb-interval-chevron-btn`, press `tb-interval-option-100R-btn`, then
  `tb-interval-option-100T-btn`, and read the engine's axis. Source only
  (2026-12-11, `61e5181b22`; `src/components/TickerBar/TBIntervalSelector.vue`,
  `src/utility/chart/range-chart.util.ts`,
  `packages/wrun-chart-host/src/utility/chart/range-bars.leaf.ts`; product
  docs `docs/features/chart/range-charts.md` and `tick-charts.md`).
  **Driven 2026-12-23 on `be62323078`** with
  `{"range-charts":true,"tick-charts":true}`: the dial showed the `R`
  and `T` rows, `100R` drew 3,025 bars and `1000T` drew 1,901. A reload
  came back on `1h`: a no-session lane keeps no interval.
  Since `9844abefc1` a range or tick chart with a saved footprint opened at
  its own candle width after a reload (since `644b804a54` only where the
  footprint cannot run; where it runs the footprint keeps its own room), and
  since `c787c867cb` a range size
  picked on a tick chart (`100T`, then `100R`) loads its older history.
  Source only (2026-12-24).
- `tb-type-symbol` a bare `T` over the chart opens the symbol dialog with
  `T` typed; the trade rail's key moved to `Alt+Shift+T` (`ef98d427d4`).
- `tb-plot` the chart-type picker changes plot type.
- `tb-plot-kept` a picked chart type survives a symbol switch.
- `tb-layout` the layout picker changes the grid.
- `tb-hover` the pickers peek on hover and pin on click.
- `tb-more` the `Panels` menu (`tb-panels-trigger-btn`) is the bar's only
  overflow: every seat the bar folds away is reached as a `tb-panels-row-<id>`
  row there. There is no `⋯` button.
- `tb-bar-toggles` the right-hand cluster toggles its panels and drawers
  (Heatmap, Watchlist, Orderbook, News, Alerts, Editor by default; the rest
  through Panels). What each panel shows is in
  [right-side panels](./right-side-panels.md).
- `tb-one-menu` only one chrome menu is open at a time (`1082148171`,
  `src/composables/useOneOpenMenu.ts`): chart type, layout, interval, Panels,
  heatmap, quick search and the top-bar menus register, and the one that opens
  closes the rest.
- `sym-ime` an input-method composition (pinyin, romaji, an accent popup) in the
  search field is left alone until it commits.
- `sym-cryptocap` a CRYPTOCAP index (`BTC.D`, `TOTAL2`, ...) loads as the main
  series. Since `7a06b67c0d` one series' closed range at 10m, 45m, 2h and
  3d reads `/v3` (a page, an open or `latest` window and every other size
  stay on v2); a guest cannot reach those sizes (driven 2026-12-03, see
  below).
- `sym-predict` the Predict tab lists Polymarket and Hyperliquid HIP-4
  prediction markets behind venue chips, and a pick charts the event.
  Since `09f2b79523` the venue word (`POLYMARKET`) on the top bar and the
  pane header uses the quiet venue ink of any exchange, no longer violet.
  Since `05874cb8c7` its 24h volume reads in shares (`231.0K shares`), not
  dollars, on the ticker bar, the phone stats page, the Sources tab and
  the phone order book ticker; a CME market reads `contracts`, and an order
  book ticker mixing units shows no 24h volume (`76a6a99fd7`).
- `sym-quick` hovering the symbol button opens a quick-search list, and a pick
  switches the symbol without the full dialog.
- `sym-forex` a typed currency opens its dollar pair's group (since
  `701ff501d2`), and a typed metal or forex pair is listed at once. Since
  `754e9e34d6` a pair typed whole (`GBPJPY`, `GBP/JPY`, `gbp jpy`,
  `XAUEUR`) and Enter pressed before its own row arrives opens that pair's
  spot market, not the venue remembered for its asset's group (GBP/CHF);
  memory decides only among the markets the text names, so a bare `GBP`
  still opens the remembered pair, and Enter reads the text the field
  shows (`src/utility/symbol-search-v2/default-venue.util.ts`,
  `enter-target.util.ts`). Source only (2026-12-20). Guest recipe: type
  `GBPJPY` in `symbol-selection-search-input` and press Enter at once;
  expect the symbol button to read GBP/JPY.
- `sym-pair-once` a currency pair on a venue that settles it in another
  currency (Lighter's USDCAD perpetual, settled in USD) reads as the pair,
  `USD/CAD`, not `USDCAD` plus `USD`, in search rows, the current-symbol
  chip, quick list rows, the phone header and alert text (`9c3b8355aa`).
- `sym-stock` a typed US stock lists one row, opens on its Trades feed across
  all US exchanges, reads as the bare ticker, and offers no seconds intervals.
  A typed exchange word (`aapl iex`) opens its cells under the first live
  US stock group and Enter opens that stock on that exchange, past a
  pinned recent or favourite and any dimmed group (`3127d5f8c8`).
- `sym-stock-link` a link with `?symbol=<a US stock>&feed=trades` opens that
  stock on its Trades feed.
- `sym-index` a typed index, the dollar index or a Treasury yield (`DXY`,
  `US2000`, `US10Y`) leads with its `Indices` tile for every session, guest
  included, and the pick opens the index chart.
- `sym-om-series` a pane holding the operator's own om series (`OM`
  `series:<id>`, pushed by the om daemon) lists it under `YOUR SERIES` in both
  pickers, and a pick switches back and repaints it with no daemon push.

- **`sym-om-series`, driven 2026-11-05 on branch `daryl/om-series-picker`
  (`c2dbec6f8d`, unmerged), guest lane `18111` with the gateway unreachable.**
  A guest lane has no collab socket, so seed the store the way
  `collab.applySetSeries` would: export a real frame from the om DB
  (`collab_sticky_payloads.payload_json`, `kind='series'`), then in the page
  `import('/chart/src/utility/chart/om-series.util.ts')`, `parseSetSeriesData`
  it, `useOmSeriesStore().clearSession(<selectedWorkspace shortId or id,
  guest-workspace>)` and `apply` it. Skip the `clearSession` and the painter
  stays off (`OmSeriesHost` `selectionMatchesSession`), so the pane switches
  and reads 0 rows. Seeded on `COINBASE BTC-USD` the frame applies as
  `consumed`. A click on the symbol button opens the full dialog with
  `asset-list-section-om-series` above Assets and
  `asset-list-om-series-series:<id>-btn` (accessible name = the series title);
  a resting pointer opens the quick list with the same `YOUR SERIES` row.
  Either pick: pane `OM series:<id>`, `mainOwner[0]` set, main `rawData` 1900
  rows, last value equal to the frame's. `footer-undo-btn` back to the market
  and a second pick repainted all 1900 rows. A typed `claude` kept the block,
  `zzzq` hid it. Dialog rows are click-only.
  The branch landed on `main` as `cadb450cdb` (source-checked on `dced88e06a`:
  same testids, `YOUR SERIES` heading, and the `feeds` gate), so the two
  hashes below name the branch commits. Not re-driven on `main`: a guest
  lane has no om series to list, so the tab is absent until the store is
  seeded as above (absent on 2026-11-07). While Yours is active, arrow keys do
  not move through rows, and an om pick writes no recent venue (source).
  Since `fcf9538dda` and `103270ee3c` Yours also lists every registry feed the
  viewer owns, on any symbol: the tab shows when the pane holds a pushed series
  OR the viewer owns a feed (the owned list loads on every dialog open), a
  multi-column feed gives one row per column titled `Title: column`, and a
  feed row's pick writes the target `feed:<scope>/<name>:<column>` (source).
  Since `f12d6cbe15` and `5655645375` a feed with two or more columns is one
  group row (`YoursFeedGroup`: title, column count and a chevron over its
  column rows), a column search hit opens its group, and a main chart pick
  offers **Apply** (the feed's saved layout: its main column and up to 8
  panes, one undo step, `Panes added: 2 of 3` when slots run out) and
  **Save as watch layout**; since `bff3fb1f94` Apply first removes the
  FEED panes of your own feeds that the layout does not hold (source,
  `docs/features/indicators/feeds.md`; signed-in owners only).
  The plain All view still lists only pushed series. A guest owns no feed
  (`viewerFeedScope` is empty for a guest), so the guest lane still shows no
  tab (driven 2026-11-10); proving an owned feed row needs a signed-in owner.
  Since `37f68474f3` the dialog's strip ends with a `yours` view tab
  (`search-v2-category-yours-btn`) whenever the pane holds a series: on
  Crypto the block is gone and the tab stays; Yours hides the rail and the
  market list and shows the series full width under a `YOUR SERIES` heading;
  the pick drew 1900 rows. Drive strip tabs by a pointer at the VISIBLE tab's
  centre: the quick dropdown carries a hidden strip with the same testids, so
  `find testid ... click` can land on the dialog overlay and close the dialog.
  Since `53959f6178` every entry point (Yours tab, All block, quick-list
  section) sits behind the `feeds` flag (`isFeedsSurfaceEnabled`). A local
  lane forces `feeds` on (`DEV_FORCED_FLAGS`); prove the off state with
  `localStorage.setItem('kiyo.flag-overrides','{"feeds":false}')` and a reload
  (the flag store reads overrides at load). Driven 2026-11-06: on, tab and
  section shown; off, both gone with the series still in the store. With the
  gateway reachable a guest gets the signup modal that blocks the hover
  (its button read "Join for free" then; `Create free account`,
  `guest-signup-modal-cta-btn`, since the copy round, source); close it
  first with `guest-signup-modal-close-btn`.
- **`sym-om-series` titles and bound watch, driven 2026-11-17 on branch
  `daryl/series-title-watch` (`435edbfe2d`), guest lane `18113`; landed on
  `main` as `3c942b94dd` (one naming source, `om-target-name.ts`), not
  re-driven there.** Seeded as above with the real `significant-wave-height` frame
  exported from `collab_sticky_payloads` (retitled `Current wave height`) plus
  a metric-sourced main frame. A picked series target names itself by its
  title everywhere: `.tb-symbol__name`, the legend `.csb__coin`,
  `document.title` (`0.36000 ▼ Current wave height`) and the current-symbol
  chip in both pickers; before, all four read `series:<id>`. A watch-sourced
  row (`source.kind` watch, ref `watch/<slug>/<key>`) shows the slug muted:
  dialog `asset-list-om-series-<symbol>-watch` after the title
  (`--symbol-dialog-text-sub`), quick list `quick-search-om-series-watch` in
  the caption after `OM ·`. A metric-sourced row shows none. Dark mode is
  `document.body.classList.add('body--dark')` for a dialog check.

- **`sym-forex`: a typed major currency opens its dollar pair's group
  (`701ff501d2`, driven 2026-12-04 on `395a5ed78f`).** `eur`, `euro`,
  `gbp`, `pound`, `sterling`, `jpy`, `yen`, `aud`, `nzd`, `cad`, `chf` and
  `franc` name a major (`majorDollarPairNamedBy`). In the dialog, `EUR` read
  `search-v2-assets-heading` and `search-v2-assets-subject` `EUR/USD`, and
  the list led with `asset-row-kind:pair:EUR/USD:spot-btn` (`Spot · Tick
  volume, no order book`, FX_OTC), `...:perpetual-btn` (`4 venues`) and
  `...:exchangeSpot-btn` (KRAKEN), then `asset-list-other-matches`. `yen`
  and `JPY` led with `USD/JPY` the same way (`2 venues` for Perpetual).
  `eur` then `press Enter` charted FX OTC `EUR/USD` (252 bars). `usd` and
  `sek` form no group: the old flat list (`asset-row-spot-forex:EUR/USD-btn`
  first for `usd`, `USDSEK` first for `sek`). In a pair's group the order
  is CFD, Spot, Futures, Perpetual, Exchange spot; the CFD row needs the
  CFD venue released for the session, so a guest's group starts at Spot.
  The group appears once the names directory has loaded.
- **Bitget is retired (`0c58be282c`, driven 2026-12-04 on `395a5ed78f`).**
  It moved to `HIDDEN_EXCHANGES` for every session and its reads are
  refused (`exchange BITGET is retired`). `BITGET` in the dialog listed only
  `BGB Bitget Token` and `BGB.D Bitget Token Dominance` (venue KRAKEN), and
  `Any exchange` (`search-v2-refine-exchange-btn`) with
  `search-v2-refine-exchange-filter-input` `bitget` read `No exchanges
  match`. A guest never saw Bitget, so this is the absence only; saved
  Bitget watchlist rows being pruned needs a session.
- **`sym-forex`, driven 2026-11-05 on `87a325f4ab` (`105356d766`,
  `0b49c541a9`, `6ff6849f09`).** The search no longer asks the gateway for
  forex pairs by symbol. In the dialog, `JPY` listed
  `asset-row-spot-forex:USD/JPY-btn` (`USDJPY`) first and `eur` listed
  `asset-row-spot-forex:EUR/USD-btn` first: EUR, GBP, AUD and NZD lead the
  dollar, every other currency follows it. Clicking the EUR/USD row charted
  `FX_OTC` `EUR/USD` (252 bars, metadata `Main` only). In the quick search,
  `fill "XAUUSD"` listed `quick-search-v2-group-unresolved:forex:XAU-btn`
  (`XAUUSD Gold (one troy ounce)`) within 1.5 s, with no network wait.
- **`sym-stock`: one search row per US stock, open to guests (driven
  2026-11-06 on `8bcd72f8f5`).** Since `a743605d03` the dialog and the quick
  search list ONE row per stock, captioned `<Name> · Equities`. Enter or a
  click opens the listing on `All US exchanges`, the Trades feed. **Since
  `86d40b251d` the stock row carries its exchange doors again (driven
  2026-11-30 on `51a3af0e08`).** In the quick search, `fill "aapl"` listed
  `quick-search-v2-group-stock:AAPL-btn` (`AAPL Apple Inc. · Equities`),
  its expander `quick-search-v2-expander-stock:AAPL-btn`, and the doors
  `quick-search-v2-stock-feed-stock:AAPL-<id>-btn`: `trades` (`All US
  exchanges`), then `NASDAQ`, `NASDAQ_BX`, `NASDAQ_PSX`, `NYSE`, ... in the
  pane's order. A click on the `NYSE` door kept the chart on `EQUITIES ·
  TRADES AAPL` (chip `Trades`, 252 bars) and stored the Time and sales
  filter, `localStorage['stockTape.venuePicks']` `{"guest-workspace/guest-workspace":"NYSE"}`:
  a door picks the Tape's exchange, never the chart's feed. The quick list
  stayed open after the pick. Source only: the classic dialog's
  `asset-list-stock-feeds-<id>` block and the Refine `Exchange` menu's `US
  STOCK FEED` heading (`search-v2-refine-stock-feeds-head`, chip
  `search-v2-chip-stockFeed-<code>`). The full dialog's venue pane lists
  Trades and Price only plus the exchange group (see `sym-kind-rows`). **Open product gap (driven 2026-11-13 on
  `963af59de1`): a click on `asset-row-AAPL|4-btn` while the row's price and
  change are still grey placeholders charted BINANCE.F AAPLUSDT, three times
  in three (from COINBASE BTC-USD, BINANCE.F AAPLUSDT and CRYPTOFACILITIES.F
  PF_AAPLXUSD).** The row's venue panel led with `AAPL All US exchanges`, no
  venue was remembered (`symbolSearchLastVenueByAsset` `{}`), and Enter on
  the same highlighted row charted AAPL on Trades. A click after the figures
  loaded (`AAPL Apple Inc. Equities 355.60`) charted AAPL. So wait for the
  row's price before a click, or use Enter, and read the symbol button
  (`EQUITIES · TRADES · ALL US EXCHANGES AAPL`) after every stock pick. The exchange pick moved into the Tape's Time
  and sales (see the right-side panels guide, `rp-stock-tape`). A guest
  read `us-equities-full` ON from `bda0563ab1` (`GUEST_DEFAULT_FLAGS`), and
  since `06e62c10c2` the flag is gone and the stocks surfaces are every
  session's, so this is guest-reachable: `fill "AAPL"` listed `asset-row-AAPL|4-btn` first,
  then a tokenized `Apple Inc. · Crypto` row and the AAPL ETFs, and the click
  charted POLYGON `AAPL/USD`. **The display is the bare ticker** (`8bcf77ee46`):
  read the symbol button, the tab title or the legend, never
  `window.tc[0].metadata[0].symbol`, which stays `AAPL/USD`. **The feed
  chip and the delay tag are one control (`f8eff0c288`, `688e9254cc`).**
  `stock-feed-chip` reads the feed name alone (`Trades` or `Price only`,
  `Live price` since `bdac63e2d7`),
  then one timing span: `stock-feed-chip-delay` (`· Delayed 15 minutes`)
  while the tape is delayed, or `stock-feed-chip-realtime` (`· Real-time`);
  `cme-delay-badge` stays hidden while the chip carries the words. Go live is
  `stock-feed-add-realtime-btn`, reading `Live ›`, which opens
  `stock-go-live-card` (not driven). `All US exchanges` is now only the
  menu's row (`stock-feed-row-trades-all`). Driven 2026-11-08 on
  `943281a2eb`: on this lane, with no stocks gate routed, the chip read
  `Trades` with NO timing span and no `Live ›`, because both wait on the gate
  plane (`gateProviderForExchange` is `stocks`); a chip click opened the
  menu: header `Trades · Delayed 15 min · every print + order flow`,
  `stock-feed-row-trades-all` (`All US exchanges`, `★ home`, checked),
  `stock-feed-addon-row` (`Trades in real-time`, `$19/mo`) and the Price only
  group (`stock-feed-row-live-all`, `stock-feed-live-note`). Read the rows
  by `[data-testid^=stock-feed-]` across the page: the menu is teleported,
  so a `.sfc-menu` scoped read came back empty. **A US stock offers no seconds intervals** (`8465b1e6fb`): on
  AAPL (2026-11-06, before the speed dial) the chevron menu had no seconds
  section, where BTC also showed `tape`, `1s`, `5s`, `15s` and `30s`; a saved
  seconds interval lands on `1m`. In the speed dial the seconds are the
  `tb-interval-dial-row-s` row (source: a market without seconds drops the
  row; not re-driven on a stock).
- `tb-undo` the footer's undo and redo buttons (`footer-undo-btn`,
  `footer-redo-btn`; there is no `tb-undo` testid) put back a symbol switch, a
  compare, an interval, a chart type, a chart setting, the session, the price
  scale or the Volume row, and name the step they will undo. Driven 2026-11-01
  and 2026-11-02 for symbol, interval and chart type; see Gotchas.
- `sym-star-wall` a signed-out star on a symbol dialog row (asset, venue or
  list row) raises the `Favorites` wall and sends no request (`6ea15ccc04`;
  before, it sent an account write that answered `401`).
- `sym-empty-copy` a search that finds nothing reads `No results for
  "<query>"`; since `30e71b1432` the line hides while an option contract
  row, a formula row or a broker's own matches answer the typed words, and a
  failed search still shows its error.
- `sym-new-link` a signed-out `/chart/new?symbol=<EXCHANGE:SYMBOL>` link
  lands on the person's own chart at `/chart/` with that market open
  (`a16a420c79`; before, the market was dropped). Any other layout id stays
  in the path. Signed in, the `/new` boot opens a temporary workspace that
  is cleared after its time unless the person keeps it, outside the plan's
  workspace cap (`9270815433`; source).
- `sym-kind-rows` for every session since `91cf8934ea` (the
  `search-kind-rows` flag and its gate are deleted), a typed name leads
  with one row per kind of market (Perpetual, Spot, Futures, Stock, ...),
  each saying what it gives (`Volume, order book, 24/7`) and how many
  venues, and every other result sits under `OTHER MATCHES`; a need typed
  after the name (`gold volume`) narrows the rows (`203418de6d`,
  `8aee67f057`). A benchmark's own ticker (`xauusd`, `es`) ranks by its
  benchmark name, its non-USD pairs read `<Subject> in other currencies`,
  and a forex Spot row reads `Tick volume, no order book` where the chart
  draws tick volume (`b08dd61de1`). A US stock's venue pane lists two
  feed rows, Trades (the home star) and Price only (`Live price · No
  volume or order flow` since `1ce29b03b6`), over a summary with
  the price, the day's change and a price line (`7a55075b59`,
  `bd9ba8efbe`), then a `Trades by exchange` group: one cell per US
  exchange and an `Off-exchange` cell (`FINRA reports`); a cell charts
  Trades and sets the Time and sales filter to that exchange
  (`1ce29b03b6`); the Stock row and the Trades row say `Real-time` for a
  holder of the real-time add-on and `Delayed 15 minutes` otherwise
  (`fed2376bd6`); and the Options row's pane shows a one-expiry chain as a
  snapshot read once a minute, shown at once when a copy under a minute
  old is held (`190ea5d8e4`, `bb730fc88d`). Since `9c7cd90dc5` a coin's
  Options row covers Deribit, Binance, OKX, Bybit, Bullish and Derive (its
  caption `N venues` or the one exchange's name), so DOGE, BNB, ADA and MNT
  get one too; with two or more, the pane shows an exchange strip
  (`venue-panel-option-venues`, `role=tab` with `data-tab` `deribit`,
  `binance-options`, `okx-options`, `bybit`, `bullish`, `derive`), and Full
  chain, Enter and a row click open the picked exchange. Crypto options
  need a session (`crypto-options-gate.util.ts`); source only. Since
  `e4f9f31fe7` a search whose kinds are not all in holds one row-tall slot
  under the kind rows (`asset-list-kind-rows-pending`, `aria-hidden`, no
  keyboard stop): a late kind (ETH's Spot row) takes the slot in place and
  files after the kinds already painted, so the block can read Perpetual,
  Futures, Spot; when nothing more comes the slot stays as an empty row
  with no skeleton until the next key. A first frame that was already
  complete gets no slot. This replaces the 2026-11-27 advice to re-read the
  rows after the Spot row lands (source, 2026-12-07 on `a9e024b20f`).
- `sym-list-shape` clearing the box paints the landing list at that
  keystroke on the legacy picker too, with no stale typed rows under it
  (`4a0c90493f`; v2 already did); every row's price column sizes from one
  figure track, so sparklines line up on one x (`7acea6beb0`); on the phone
  and comparison pickers a typed All list is one flat run from the first
  key, with no capped class preview, no `See all` and no regrouping when
  the answer lands, and a query change closes a row that auto expand
  opened (`6aaa69f60e`). Source, 2026-12-07 on `a9e024b20f`; the legacy
  picker needs a phone viewport or a comparison chart.
- `sym-light-logos` in Light, the symbol dialog's Views rail and exchange
  scope filter draw coloured files for Gate.io Futures, BitMEX, Binance
  Delivery and Binance Options, and Bybit draws its flat mark in both
  themes (`5aff40ff00`).
- `sym-cfd` the CFD venue (dark, flag `cfd-otc`; 204 broker CFD
  instruments, the 27 crypto CFDs not charted) is named `BlackBull`
  everywhere a venue is named, wears BlackBull's icon, and its broker CFD
  row leads an index, commodity or pair group (`b82994d52c`,
  `71e5fcc063`, `108fbf1572`). A guest sees nothing even with the flag
  on (driven 2026-12-03). The reason given then, that the gateway lists
  the venue only to internal roles, no longer holds: since 2026-12-07 the
  gateway serves the broker venues' search rows and prices to every
  signed-in account (`docs/features/data/cfd-otc.md`; source, 2026-12-09),
  and a guest still reads both venue flags off. The 204 and 27 counts are
  the built-in tables only: since `9e8de286e9` and `6cdc49fe96` a
  signed-in session reads the server's venue list (`GET /v3/venue-catalog`,
  kept in `localStorage['kiyo:venue-catalog:v1']`, applied at the next
  boot; `src/utility/venue-catalog/venue-catalog-store.util.ts`), so a
  known broker's new market lists with no release, and a new broker venue
  shows with the server's label and a letters disc. A failed read is
  silent, a guest never asks, and no flag gates the read. Source only
  (2026-12-09, `e86b5bebe9`). The product's `AGENTS.md` still says never
  to name the broker; `cfd-otc.md` and the code name it. Since
  `1046bfab78` a third flag, `cfd-deriv`, opens two more broker venues:
  `CFD_OTC_3` (`Deriv`, 46 markets: forex pairs, metals and indices on the
  forex session day) and `CFD_OTC_4` (`Deriv Synthetics`, 47 synthetic
  indices on UTC days with weekend bars, such as `VOLATILITY75` and
  `BOOM1000`). Search takes the `DERIV` and `SYNTHETICS` scopes, the venues
  wear the Deriv icon on both marks (the letter discs `DE` and `DS` until
  `bd20b5dd0e`; source 2026-12-12, `4feda540a8`), serve no Book or DOM, print each
  market's own decimals, and take alerts only with `cfd-alerts` too. Unlike BlackBull and Fusion,
  the gateway hides both from anyone but testers until their release, and
  a non-tester with the flag on is refused with `venue is not released
  yet`. A guest reads all three flags off. Source only (2026-12-10,
  `bf129a8550`; `packages/wrun-chart-host/src/utility/chart/cfd-otc.leaf.ts`).
- `sym-type-ahead` (`6bd744e918`) letters typed on the chart open the
  symbol dialog, and every key typed before its box takes focus is kept
  and lands in the box in order (before, all but the first were lost and a
  second key could shut the dialog). With Super Search open and its box
  out of focus, typing returns to that box and opens no symbol dialog.
  Guest recipe: with the chart focused and no dialog open, type `apple`
  quickly and expect the whole word in `input[data-search-box]`. Source
  only (2026-12-16, `435636987f`; `src/utility/keyboard/typeAhead.ts`).
- `sym-script-keys` the search box takes letters of any script, digits and
  combining marks typed key by key (`Привет`, `ú`), besides the operators
  and `_ : . ! |`; before `6238c0b110` a non-Latin key was dropped
  (`src/utility/symbol-search/search-keypress-allow.util.ts`). A driver
  must press or type the keys: a `fill` skips the key filter. Source only
  (2026-12-08, `5affe8a380`); reachable for a guest through
  `symbol-selection-search-input`.
- `sym-picker-chip` the chart's market chip shows only in the chart's own
  search; the watchlist's Add symbol and the Scanner pickers hide it
  (`7e11d59cd3`). Source only (2026-12-08); a guest can check the chart
  search's chip, the pickers are walled.
- `sym-favourites-prices` the favourites list prints each row's real
  price (Bitcoin `47,285.9`, not `47.0`) from raw numbers
  (`0c457ea5a8`, `src/utility/symbol-selection/symbol-row-numbers.util.ts`).
  Source only (2026-12-08): a guest's star walls, so a guest has no
  favourites to read.
- `sym-security-info` a stock pane's legend (i) button
  (`chart-security-info-btn`, Polygon venues, and since `e976b2f033` a bond
  with a price while `bonds-otc` is on) opens the security info
  card (`security-info-dialog`). A bond's card lists its name, coupon (none
  on a bill), maturity, price basis and source (`security-info-bond-name`,
  `-coupon`, `-matures`, `-basis`, `-source`; source only, 2026-12-22). Since `86b4f51ab7` its title is the
  company name with the ticker and exchange muted (`security-info-name`,
  `security-info-listing`), then the description, then one row per fact:
  `security-info-sector`, `-industry`, `-website-btn`, `-tick-size`,
  `-round-lot`, `-point-value`, `-copy-cik-btn` and `-copy-figi-btn`. Tick
  size and point value carry the currency (`0.01 USD`), round lot reads
  `<n> shares`, and an empty fact has no row. A copy shows a check glyph
  and no toast. A session line (`security-info-session-state`, `-now`,
  `-next`) reads `Closed` or `Regular hours` in New York time over a bar
  of `Pre-market`, `Regular hours` and `After-hours`
  (`security-info-hours`). A failed read toasts `Failed to load security
  information` and closes the card. Source only (2026-12-21,
  `bf2f6b1f7b`; `src/components/dialogs/SecurityInfoDialog.vue`); guest
  recipe: open AAPL, press `chart-security-info-btn`, expect the company
  title, the fact rows with units and the session line, then press
  `security-info-copy-cik-btn` and expect a check and no toast.

- `sym-feeds-category` (Unmerged branch `daryl/feeds-as-symbols` at `305ba2736a`, driven 2026-12-22 on a local relay with sample feeds): Feeds is its own category (`search-v2-category-feeds-btn`) on every opener that reads a feed: main chart, formula, compare and watchlist add, on desktop and mobile web. All and every market list hold no feed. Signed in, `yours-list` lists your feeds once each, private ones included; a second account sees the public ones only. Arrows move the highlight and its details; a click only shows details, Enter opens or adds.

- `tb-stock-volume` (`371f27bd35`) a US stock's top bar shows `24h Volume`
  in dollars (`tb-ms-volume`) with no open interest or funding beside it; a
  narrow bar can fold it away. Source only (2026-12-25, `27d9246f9e`),
  `src/components/TickerBar/TBMarketStats.vue`. Guest recipe: open POLYGON
  `AAPL/USD` at 1,440 px or wider and read `tb-ms-volume`.
- `sym-picker-at-choice` (`583d48445e`) a long picker list opens scrolled to
  its current choice, on a computer and in the phone's drawer. Source only (2026-12-26, `66d0505d53`),
  `src/components/common/ComboBox.vue`. Check any long
  settings list with a value far down.

- `sym-bond-candles` (`a0d137c1c8`, behind `bonds-otc`) a government yield
  published once a day draws candles at 1w, 1M, 3M and 1Y, in Yield and in
  Price; at 1d it stays an area. Footprint, TPO and volume candles stay
  refused. Source only (2026-12-27, `9ba696da18`), `src/utility/chart/bond-yield-candles.util.ts`. Recipe:
  with the flag on, open a published yield at 1w and expect candles, then 1d
  and expect an area; it needs a lane whose flags fetch answers.
- `sym-flat-picker-rows` (`7c176e50bd`) the short symbol pickers agree: a CME
  contract is named by its code, an economic series by its short title, no
  venue list shows Pyth, and an indicator's own market picker (Funding Rate)
  offers no FRED or Equities. Source only (2026-12-27, `9ba696da18`),
  `src/composables/symbolSelection/useFlatPicker.ts`. Recipe: add Funding
  Rate, open its settings, press
  `indicator-funding-rate-exchange-icon-row-btn` and read the venues; not
  checked for a guest.
- `sym-economy-bar-close` (`767dab6e85`) a week or month bar of an economic
  series closes on its last value where two history loads meet. Source only
  (2026-12-27, from the guide's own change); no handle.
- `int-starting-row` (`d21b2f239b`, `1e4173fab6`) a guest and a new account
  start with three interval buttons, `5m`, `15m` and `1h`, and the chart opens
  on `1h`. An account that already had a list keeps it, and its next load on
  the same device paints that list at once. Source only (2026-12-28, `51adabb614`),
  `src/utility/chart/favorite-intervals.util.ts`. Signed-out recipe: clear the
  site data, load, and list `[data-testid^=tb-interval-pinned-]`.
- `int-press-first` (`51adabb614`) a press on an interval, a watchlist row or a
  search result shows its answer first (the button lights with `is-active`,
  the row is marked, search closes) and the chart switches a frame later. One
  browser in five has it. Source only (2026-12-28, `51adabb614`), `src/utility/chart/press-first.util.ts`. Pin
  the side (README, Baseline preconditions) and read the interval in a later
  call, never in the same `eval` as the press.
- `sym-footprint-built-bars` (`644b804a54`, `032d8ccdc8`) on a range or tick
  chart, `tb-chart-type-trigger-btn` then `tb-chart-type-option-footprint-btn`
  (`Volume Footprint`) draws one footprint column per bar. Tick charts take it
  on every market they run on, except `1T`. Range charts take it on crypto,
  and on CME futures where the plan includes one-second data. Elsewhere it
  stays greyed with `Off on a range chart. Pick a time interval to use this
  chart type.` Range columns are approximate. Source only (2026-12-29,
  `93419404a9`), `src/utility/chart/range-chart-gates.util.ts`. Needs a
  signed-in session (a guest's pick stops at the wall) and `range-charts` or
  `tick-charts`.
- `sym-bot-link` (`b597a87261`) `/chart/?symbol=BINANCE:BTCUSDT&fresh=1`
  (optional `&interval=1w`) works like `/chart/new?symbol=`: signed in, the
  market opens on a temporary chart and no saved layout changes. A guest lands
  on their own chart with that market. A layout named in the path wins over
  `fresh`. Source only (2026-12-29, `93419404a9`),
  `src/router/guards/chart-symbol-link.guard.ts`. Signed-out recipe: open the
  address, wait for candles, and expect that symbol and no `fresh` left in
  `location.search`.
- `sym-temp-layout-cap` (`fb3ae4d100`) at the limit of temporary layouts (50,
  from the product doc), a market link reuses the newest temporary layout this
  device holds. It never takes the one on screen, an agent's, or a saved one.
  With none to reuse, the chart stays as it is and a toast says `No new chart:
  you're at the limit of {limit} temporary layouts.` Source only (2026-12-29,
  `93419404a9`), `src/utility/workspace/temporary-layout-limit.util.ts`. Needs a
  signed-in session at the limit.
- `sym-us-ticker-link` (`aa96b9d5c5`) a US stock named by its ticker alone
  opens its chart: `/chart/?symbol=POLYGON:AAPL` lands on `AAPL/USD`. The same
  holds for table rows, cards and dashboards. Source only (2026-12-29,
  `93419404a9`), `src/utility/chart/chart-symbol-launch.util.ts`. Signed out
  is enough.
- `tb-oi-funding-by-venue` (`c45917baa3`) the bar shows `Open Interest` and
  funding only where the venue has them. Deribit, Lighter and Variational
  perpetuals show both, CME futures show open interest alone, and spot, BitMEX
  and Kraken futures show neither. Source only (2026-12-29, `93419404a9`),
  `packages/wrun-chart-host/src/utility/exchange/derivative-venue.leaf.ts`,
  `src/components/TickerBar/TBMarketStats.vue`. Signed out: chart one market
  per venue at a wide window and read the strip.
- `tb-funding-countdown` (`c45917baa3`, `bb721571b1`) the funding clock counts
  to that market's own next payment. Hyperliquid and Lighter count to the next
  hour, Bitfinex derivatives to 00, 08 or 16 UTC, and Binance, Bybit, OKX
  swaps and Gate to the interval of the market itself. A venue with no known
  interval (Deribit) reads `Funding Rate` with no clock. A rate on a clock
  other than 8 hours ends in `/8h`. Source only (2026-12-29, `93419404a9`),
  `src/utility/markets/funding-countdown.util.ts`,
  `src/utility/markets/funding-interval.read.ts`. Signed out: compare a
  Hyperliquid and a Binance perpetual.
- `tb-phone-spot-perp` (`c45917baa3`) at a phone width the header
  (`mobile-chart-header__instrument`) says `PERP` or `SPOT` by what the market
  is, so BitMEX, Deribit and Variational perpetuals read `PERP`. Stocks,
  indices, yields, currencies, futures, options and prediction markets carry
  no word. Source only (2026-12-29, `93419404a9`),
  `src/utility/exchange/instrument-badge.util.ts`.
- `tb-hover-uncovered` (`d5d7413613`) when a menu closes over a control that
  opens on hover, that control stays shut until the pointer moves. Source only
  (2026-12-29, `93419404a9`), `src/utility/dom/pointer-arrival.util.ts`. Needs
  a real pointer, not a synthetic click.
- `sym-bond-published-days` (`e657ee9b05`, `7e5ba883d2`) a published
  government yield draws a bar only for days it was published, from 1d up.
  Weekends, holidays and long pauses take no space, and scrolling left goes on
  past a pause. Arrow keys and replay step from bar to bar. Source only
  (2026-12-29, `93419404a9`), `src/utility/chart/bond-yield-candles.util.ts`.
  Behind `bonds-otc`.
- `sym-bond-first-shown-day` (`93419404a9`) some yields begin on a set day and
  hide the stray older prints: `ECONOMICS` `AT_ATOEBFA_30Y` begins on
  2007-01-10. Scrolling left stops there, and a go-to date before it lands on
  the first bar. Source only (2026-12-29, `93419404a9`),
  `src/utility/chart/bond-yield-candles.util.ts`. Behind `bonds-otc`.
- `sym-side-volume-pickers` (`c45917baa3`) the market pickers of Cumulative
  Volume Delta, Volume Delta and Buy/Sell Volume Ratio leave out markets with
  no trades by side: crypto indices, indices, yields and Variational, as they
  already did forex and CFDs. Source only (2026-12-29, `93419404a9`),
  `src/utility/symbol-selection/trade-based-picker.util.ts`.

## How to get to it (user POV)

- Click the symbol button (`tb-symbol-info-btn`; it reads the current market,
  `COINBASE BTC-USD` on a default guest boot), type, pick a result.
- Click `1m` / `1h` directly, or hover the interval chevron for the full list.
- Hover or click `Candle` for chart type, `Layout` for the grid.
- Click a right-cluster button (Heatmap, Watchlist, Orderbook, News, Alerts,
  Editor) directly. Everything else, and anything that no longer fits, is in the
  `Panels` menu; there is no `⋯` overflow button.
- Type `BTC.D`, `TOTAL2` or `dominance` in the symbol dialog for a CRYPTOCAP
  index.
- Open the symbol dialog, click `Predict`, pick a venue chip (All, Polymarket,
  Hyperliquid) and a market to chart a prediction market.
- Hover the visible symbol control to open `quick-search-dropdown`; its stable
  input is `quick-search-input` and its full-dialog hand-off is
  `quick-search-advanced-button`. The memecoin lane answers only a pasted
  Solana mint there (signed-in; see Gotchas), and a failed search shows
  `quick-search-failed` with `quick-search-retry-btn`.

## Driving it with control-kiyotaka

Preconditions:

- Baseline from [chart boot](./chart-boot-and-data-plane.md), guest modal dismissed.

- **Open symbol search.** Run
  `./control-kiyotaka browser find testid tb-symbol-info-btn click`; its
  accessible name is the current market, so a `--name` handle breaks on every
  switch. On the guest lane this is the V2 dialog (see Gotchas): a category tab
  strip (`All`, `Equities`, `Futures`, `Crypto`, `Forex`, `Commodities`,
  `Indices`, `Predict`, `Economy`, driven 2026-11-09 on `32dd0c6354`; the `HIP-4`
  tab is gone since `93b3a757c0` and HIP-4 lives under `Predict`), a Browse
  rail (`All`, `Stocks`, `Futures`, `Predictions`; see `sym-rail`), Refine
  (Exchange, Quote),
  `Compare on chart`, and an Assets column with a Favorites tab
  (`search-v2-assets-tab-favorites-btn`).
- **Drive the search field by its testid, `symbol-selection-search-input`.** The
  placeholder is not stable and is CONDITIONAL on context: the ratio hint
  (`Search markets, or type a ratio like SPY/GLD`, driven 2026-11-09) renders only
  on the main-chart path with formulas available, while other contexts read
  `Search markets` (since `ee1fae1b4d`),
  `Search prediction markets`, or an options-parent string. Never match on it. The field also carries no `aria-label`, so its computed accessible
  name is the **current symbol** — it snapshots as `textbox "BTCUSDT"`, then `textbox "BTCUSDT Clear"`
  once it has content, and it changes every time the symbol does. Nothing about
  it is a stable handle. The placeholder is:

  ```bash
  ./control-kiyotaka browser find testid symbol-selection-search-input fill "ETHUSDT"
  ```

  The hover quick search is a separate surface: `navbar.quickSymbolSearch.searchPlaceholder`
  (now `Search markets`, source) belongs to `QuickSymbolSearchDropdown.vue`, which
  opens when you HOVER the symbol button rather than click it. Do not match
  placeholder text to tell them apart; read the testid.
- **Read the result shape.** Results group by asset class, each group capped with a
  `See all <Class>` row; the right-hand rail previews the highlighted symbol and
  its venues. Picking a symbol takes two steps when the venue matters: the row,
  then the venue in the rail (`ETHTetherBINANCE.FPERP2,482.68↓ 1.44%`, a `generic`
  node — click it by ref).
  **On the v2 dialog one click can be enough.** Clicking an asset row for a
  single-venue match switches the symbol and closes the dialog outright — the
  venue rail is a second step only when the match spans venues. Proven live:
  `asset-row-ethereum|eth-btn` took the chart to ETHUSDT with no rail click.

  **The result rows themselves do not need refs.** The asset column carries
  `asset-row-<asset.id>-btn`, where the id is usually
  `<name>|<ticker>` lowercased (`asset-row-ethereum|eth-btn`) but NOT always —
  predictions use `pred:<rawSymbol>`, economics `fred:<symbol>` or
  `econ:<exchange>:<symbol>`, and a single-asset path falls back to the bare coin.
  Read the testid off the DOM rather than composing it and its symbol
  rows carry `symbol-row-<EXCHANGE>|<SYMBOL>-btn`
  (`symbol-row-BINANCE|WBETHUSDT-btn`), both stable across re-renders. Only the
  venue rail is ref-driven, so re-snapshot before that click alone rather than
  before every one.

  **Drift, driven 2026-10-12 on tree `1570b59d69` (the desktop parity sweep's `sym-results` and `sym-switch`, in the
  shell and in Chromium):** searching `ETH` listed `asset-row-Ethereum|1-btn`, `asset-row-ETH|3-btn`,
  `asset-row-Ether Continuous|1-btn` and `asset-row-Ether.fi|1-btn`. Each id kept the name's case and carried a number
  after the bar; none had the lowercased `<name>|<ticker>` form composed above. Click by prefix,
  `[data-testid^=asset-row-Ethereum]`, and fall back to the first `venue-row-` in the rail when the dialog stays open.
  **Driven 2026-10-29 on `78ec9625d9`:** an `ETHUSDT` query listed
  `asset-row-Ethereum|1-btn` (`ETH Ethereum · Crypto 2,369.10`) and, second, a
  bare `asset-row-ETHUSDT|1-btn` (`ETHUSDT ETHUSDT · Crypto`, no price). That
  second row is NOT the perp: its click charted `BINANCE.O ETH/USDT 31 Oct 2026
  2,300 Put` (13 bars). Take the `Ethereum` row, which went straight to
  BINANCE.F ETHUSDT (367 bars) with no rail step, and assert the ticker text
  after every pick. **Likely fixed by `50d301f61f` (source, read on
  `849fb08e95`):** option contracts are never venues of an asset now. Every
  scoped request carries the venue include-list (`VENUE_CATEGORIES` in
  `src/utility/symbol-selection/venue-categories.util.ts`, every wire category
  minus OPTION, COMBO and UTA), and `transformMarketAssets` drops an option row
  where rows become venues. Options enter through the Options tab. **Re-driven
  2026-11-01 on `120d5d5d32`: NOT fixed.** The same `ETHUSDT` query listed the
  same two rows, and the bare `asset-row-ETHUSDT|1-btn` click charted
  `BINANCE.O ETH/USDT 2 Nov 2026 2,250 Put` (36 bars after 60 s, title
  `16.4000 ▲ ETH - 261102 - 2250 - P`). `50d301f61f` guards the venue lists, but
  this bare-ticker asset id resolves through another path. Product gap, open;
  take the `Ethereum` row and assert the ticker text after every pick.
  **Re-driven 2026-11-08 on `943281a2eb`:** an `ETHUSDT` query listed no bare
  row at all, but `BTCUSDT` listed `asset-row-Bitcoin|1-btn` and a bare
  `asset-row-BTCUSDT|1-btn` (`BTCUSDT BTCUSDT Crypto`, no price), and the bare
  row charted `BINANCE.O BTC/USDT 27 Nov 2026 77,000 Put` (352 bars). The gap
  is still open; which pairs show a bare row varies by day. The `Ethereum`
  row itself charted DERIBIT.F ETH_USDC-PERPETUAL that day, so a recipe that
  needs a given venue takes its `venue-row-<EXCHANGE>|<SYMBOL>-btn`
  (`venue-row-BINANCE_FUTURES|BTCUSDT-btn` charted BINANCE.F BTCUSDT).
  **Re-driven 2026-11-12 on `74ccd3cdcc`: fixed.** The `BTCUSDT` fill listed
  `asset-row-Bitcoin|1-btn`, `-Tether|1-btn`, `-Wrapped Bitcoin|1-btn`,
  `-ETHBTC|1-btn`, `-GTBTC|1-btn` and `-pumpBTC|1-btn` and no bare
  `asset-row-BTCUSDT|1-btn`, and the `Bitcoin` row charted BINANCE.F BTCUSDT
  (title `73,792.8 ▲ BTCUSDT`). `7d837c752a` drops every contract whose
  category is not a venue category from the directory, so a group made only
  of options is gone; the directory cache moved to v11, so the first open
  after the upgrade re-reads it cold. The directory also draws a group's
  logo and finds it by an alias typed whole (`google` for GOOGL,
  `7054f0b502`, source).
- **The dialog opens through a loading frame (source, `4ee72fc314`,
  `dd3daa34c6`).** While the dialog's code loads, a `symbol-selection-frame`
  (`aria-busy="true"`) stands in and grows into the dialog, and presses made
  then are queued and answered. A `find testid symbol-selection-search-input`
  sent at once can meet the frame. Wait until the frame is gone or a
  `search-v2-category-*` tab exists, then fill.
- **Prove the switch reached the engine**, not just the label: poll the candle
  predicate again and read
  `./control-kiyotaka browser eval "(()=>JSON.stringify({title:document.title,bars:window.tc[0].metadata[0].rawData.length}))()"`.
  `document.title` follows the symbol. Bars must climb back above 50 — a label
  change with an empty chart is a failed switch.
- **Interval.** Run `./control-kiyotaka browser find role button click --name "1h"`
  for a quick button, or drive the pinned testids directly —
  a guest has `tb-interval-pinned-5m-btn`, `-15m-btn` and `-1h-btn` since
  `d21b2f239b` (source, 2026-12-28). There is no `1m` quick button any more: open
  `tb-interval-chevron-btn` and press `tb-interval-option-1m-btn`. Older dated
  notes in this map that press `tb-interval-pinned-1m-btn` need the same
  change. For the full list use `button "Interval"` — that is the
  chevron, and interval binds hover-open to the chevron only, so a snapshot after
  a plain click on the label proves nothing.
  **The chevron opens the speed dial (driven 2026-11-16 on `6bfc742bc8`;
  `b39d19d457`, `361f95fc68`, `8eb725bd17`).** `tb-interval-chevron-btn`
  opens `tb-interval-dial-big` (`1m 5m 15m 30m 1h 4h 1d 1w`), then one row
  per unit, `tb-interval-dial-row-{s,m,h,d}`, led by its sign with bare
  numbers in the cells (a guest on BTC-USD saw `s` `1 5 15 30` and `d`
  `1M 3M 6M 1Y`), and `tb-interval-option-tape-btn` (`Tape`) in the foot.
  Every cell is `tb-interval-option-<interval>-btn` (its `aria-label` the long
  name) beside a `tb-interval-favorite-<interval>-btn` star. There are no
  `tb-interval-section-*` heads or toggles any more (only the phone sheet keeps
  `tb-interval-mobile-section-*`). `tb-interval-option-4h-btn` closed the
  dial, gave `4h` (389 bars) and added `4h` to the quick buttons (then `1m`
  and `1h`; now `5m`, `15m` and `1h`, source, 2026-12-28).
  **Stars at rest (`3c29470121`; driven 2026-11-25 on `ec531568de`).** The
  star (`tb-interval-favorite-<interval>-btn`, no `aria-label`, `aria-pressed`
  says starred) of a favourite shows at rest; the rest are hidden until the
  cell is hovered. A guest's dial read
  `[...document.querySelectorAll('[data-testid^=tb-interval-favorite-]')].map(b=>[b.dataset.testid,b.getAttribute('aria-pressed'),getComputedStyle(b).opacity])`
  as `1m` and `1h` pressed at opacity `1` and the other fourteen at `0` (since
  `d21b2f239b` expect `5m`, `15m` and `1h` pressed; source, 2026-12-28). A
  click on `tb-interval-favorite-4h-btn` raised the sign-in card headed
  `Favorites` (`guestLoginFeatureId` `favorites`) and left `4h` unstarred:
  a guest's star is a wall, not a toggle. **Since `4d40aec14c` (driven
  2026-11-28 on `511ce25e50`)** the big cells share one neutral tray and the
  star sits beside the label (`1m ★`, `1h ★` in the frame), outlined on
  hover and filled when starred; the read above still gave `4h`
  `aria-pressed` `false` at opacity `0`. The same commit made the cells
  taller (`tb-interval-option-1h-btn` measured 44.6 px), the rail 53 px wide
  with a 36 by 28 `toolbar-hide-btn`, and a one-chart pane drew no box
  (`.tc-container::before` border `0px`).
  **A custom size sits in the dial's foot behind a dark flag (source).** With
  `typed-interval-widths` on, the foot carries `tb-interval-custom-btn`, which
  opens `TBIntervalCustomMoment` (`tb-interval-custom-input`, `-say`, `-act`,
  `-use-btn`, `-plus-btn`, `-back-btn`, `-near-<iv>-btn`, `-unit-<u>-btn`; no
  hint testid). Since `5d17f30a99` and `8c98010383` custom sizes reach every
  round-the-clock market and, under a day, CME, US stocks, options and forex.
  Since `f459aa7d5f` those session markets also take day and week sizes
  (`2d` to `20d` less `3d`, `7d` and `14d`, and `2w` to `20w`), folded
  from the market's own daily and weekly candles, and the candle countdown
  is held off on them (source, `docs/features/chart/custom-intervals.md`;
  needs the CME or stocks plane and Plus). Since `7721017841` `2M` and `4M`
  are sizes too (typed into the Custom moment; the dial has no month rung
  and the moment shows no chosen unit for a month). Since `e02bbb3468` and
  `06d827e300` custom sizes reach index charts and formula charts of listed
  crypto venues, since `17c10f5af0` US stock sizes under a day are read
  from the server, and since `4d40ed4705` and `7a670b0397` the size menu
  judges a server-run script by the server's own cap and stops naming one
  the server runs at that size (all source, 2026-11-24; a guest still meets
  the plan sentence). Since `ed79f240c9` and
  `3d85243e66` script feeds, a script's buy and sell volume, futures open
  interest and the Big Trades tape are served at custom sizes, and the
  interval menu names a script whose ask is refused (source).
  A guest reads the flag off: on 2026-11-16 the dial had no
  `tb-interval-custom-btn`, and neither did a no-session lane on 2026-11-20
  or a guest on 2026-11-21.
  **The plan sentence names both plans (`0870a5906c`, `c66b95bc2c`; driven
  2026-11-21 on `92f4a841ef` under the override).** Set localStorage
  `kiyo.flag-overrides` to `{"typed-interval-widths":true}` and reload
  (the `feature-flags` store's `isOn('typed-interval-widths')` read
  `true`; remove the key and reload after). The dial's foot then held
  `tb-interval-custom-btn` (`Custom`), which opened
  `tb-interval-custom-moment` with `tb-interval-custom-input`, the unit
  buttons `tb-interval-custom-unit-{m,h,d,w}-btn`, `-say` (`Type a
  number`, `data-verdict="empty"` on `-act`) and `-use-btn`. Filling
  `20` made a guest's say line (`tb-interval-custom-say`, with
  `data-verdict="plan"` on `tb-interval-custom-act`) read `Custom sizes
  are part of Plus and Max` (the top plan's name since `0ebf5de381`; it
  read `Plus and Ultimate` before) and swapped `-use-btn` for
  `tb-interval-custom-plus-btn` (`See Plus`). `Enter` raised a guest's
  sign-in card headed `Premium Features` (`guestLoginFeatureId`
  `default`) and the interval stayed `1h`. With the override, digits `2`
  then `0` listed `customIntervals:typed-width` (`Switch to 20m
  Interval`) first in Super Search.
  **Custom sizes are on every plan now (`7248dba544`; driven 2026-11-26 on
  `1d1a3e1410` under the override).** `FEATURE_LIMITS.typedIntervalWidths`
  is free and the plan wall is gone, so the sentence above is history: the
  same override and `20` read `tb-interval-custom-say` `20 minutes`, `-act`
  `data-verdict="use"` `Use 20m`, and `-use-btn` (no `-plus-btn`). Pressing
  it as a guest drew no 20m: the console read `Backend error: not entitled
  to [TRADE_SIDE_AGNOSTIC_AGG TRADE_AGG] at CUSTOM: requires the free tier`
  four times and the chart sat on 15m (404 bars, 900000 ms apart); `1h`
  and removing the override put it back. A guest without the override
  still has no `Custom`. A signed-in Free account is the lane that proves
  a custom size now. Since `3cacf4483d` the Order Book Heatmap runs at
  `4m`, `6m`, `8m`, `20m`, `40m`, `90m` and `3h` on crypto and CME, and since
  `e3aacfcdd0` the six volume profiles run at custom sizes on CME and US
  stock sessions; a refused candle-derived indicator (VWAP) holds no rows
  at a custom size (`6141fce90d`), all source. Not driven: the Plus popup's title
  for a signed-in free account (the same sentence, source), not `More
  Intervals`. A futures custom size no longer falls back to a history the
  browser builds: the server builds it, and a refusal keeps the market on
  its standard size (`fc471acb6b`, source). A long window is read in pieces
  (`87c02566ac`, nothing to see).
  **The day-restart sizes 5h, 7h, 9h, 10h and 11h are on by default
  (`0432d8e8c4`, `87c56ef081`; driven 2026-11-27 on `a79bf68710`, a
  no-session lane, under the `typed-interval-widths` override only).** Their
  own kill switch `typed-interval-odd-hours` reads on unless minted off. In
  the Custom moment, fill `7` and press `tb-interval-custom-unit-h-btn`:
  `-say` read `7 hours`, `-act` `data-verdict="use"`, `Use 7h`. Pressing it
  left the chart on `4h` (454 bars, 4 h apart, no toast and no console
  line), the rung below, as the guest's `20m` sat on `15m` the night
  before. These bars restart at 00:00 UTC with a short last bar (source).
  **The venue list opens on the Perp pill (driven 2026-11-21).** After a
  fill of `BTC-USD` or `BTCUSDT` the right-hand venue list held perp rows
  only (`venue-row-BINANCE_FUTURES|BTCUSDT-btn`, `-OKEX_SWAP|…`, 16 rows),
  on a spot chart and on a perp chart alike, with
  `search-v2-product-perp-pill` carrying `active`. A spot pair's row
  (`venue-row-COINBASE|BTC-USD-btn`) existed only after `find testid
  search-v2-product-spot-pill click`. A helper that waits for a spot
  venue row without that click times out and leaves the dialog open over
  the chart. The pills are `search-v2-product-{spot,perp,future}-pill`.
  **A fill sent straight after a page reload can land in an empty field
  (driven 2026-11-21):** read `symbol-selection-search-input`'s value
  back before waiting on rows.
  **The rail's exchange buttons can be covered (driven 2026-11-20).** `find
  testid search-v2-rail-exchange-hyperliquid-btn click` failed as `covered
  by <div.views-rail__heading>`: the row sat under the `Compare on chart`
  heading at 1440x900. Pick the venue from the right-hand venue list
  instead (hover an asset row, then click the venue row by coordinates).
- **Chart type.** `button "Candle"` peeks on hover and pins on click; the entries
  (`Hollow Candle`, `Heikin Ashi`, `Line`, `Line with Markers`, `Step Line`,
  `HLC Area`, `Area`, `Baseline`) do snapshot, so `hover` then `snapshot` proves
  the peek. **Click them by testid, not by their text.** Every entry carries
  `tb-chart-type-option-<value>-btn` — `candle`, `hollowCandle`, `heikinAshi`,
  `ohlcBar`, `volumeCandle`, `columns`, `highLow`, `spline`, `markerLine`,
  `stepLine`, `hlcArea`, `area`, `baseline`, `footprint`, `tpo` (fifteen, well
  past the eight the a11y names suggest). **The two Pro types wall a guest
  (driven 2026-11-24 on `8cd7ad448e`).** A guest's click on
  `tb-chart-type-option-tpo-btn` raised the sign-in card headed `Time Price
  Opportunity` and mounted nothing (`chartTypePick.ts` calls
  `handleGuestAccess` with `TIME_PRICE_OPPORTUNITY` for `tpo` and
  `VOLUME_FOOTPRINT` for `footprint`); `Escape` clears it. For a signed-in
  account `tpo` is now the TPO chart, on with no flag since `2184793e3a`:
  square TPO blocks on a profile axis, marked `settings.__tpoChart` on its
  `TIME_PRICE_OPPORTUNITY` row, with the bottom axis counting profiles
  (source; a bounded-history lite pane greys the row). If the click is
  `covered by <div.dialog-style.dialog-overlay>`, the `Draw by holding`
  tutorial sheet is up: `Escape` closes it. Use the stable option testid rather than
  text matching; the entries are generic nodes and a text click can race the
  popover closing. Pair the hover with the option testid.

  ```bash
  ./control-kiyotaka browser find testid tb-chart-type-trigger-btn hover
  ./control-kiyotaka browser find testid tb-chart-type-option-heikinAshi-btn click
  ```

  **The menu was regrouped on `5a110f76b3` (driven 2026-11-03).** The
  per-family header text (`.tb-chart-type__category-header`) is gone: the
  families are `.tb-chart-type__group[role=group]` with an `aria-label`
  (`Candles`, `Bars`, `Lines`, `Areas`, `Pro`) separated by hairlines, the
  glyphs no longer wear the up and down colours, and `Hide bars` is a
  `button.tb-chart-type__row[role=switch][aria-checked]` with a check mark
  (source: it shows only under the Pro types, and none showed on a candle
  chart). The option testids did not change.

  The engine read is `chartStore.mergedAllCharts[0].metadata.plotType` —
  picking `Line` makes it `"spline"`, Heikin Ashi `"heikinAshi"` (driven
  2026-11-02; `chartStore.plotTypeForChart` is not a function on
  `a4488341f6`) — and the trigger's `aria-label` follows the pick (`Heikin
  Ashi`), which is the cheaper of the two reads. The pick records `Undo Change
  chart type` in the footer.
- **Layout.** `button "Layout"` peeks on hover and pins on click, same as chart
  type — a click-only drive forfeits the `tb-hover` half of the proof. Its contents are invisible to the
  a11y tree: the grid groups (1, 2, 3, 4, 5, 6, 8, 9, 12, 16), the custom N×N
  matrix and the SYNC toggles all snapshot as unnamed `generic` nodes. Drive them
  by `data-testid` instead — `tb-layout-entry-2H-btn`, `tb-layout-entry-3x3-btn`,
  `tb-layout-matrix-cell-<col>-<row>-btn`, and up to five sync toggles —
  `tb-layout-sync-{symbol,interval,crosshair,time,drawings}-btn`, which since
  `8b8b211759` are `role=switch` pills read by `aria-checked` (driven
  2026-10-29: `crosshair` `true`, the rest `false`), beside a
  `tb-layout-sync-one-chart-hint` reading `Sync takes effect once the layout has
  two or more charts.`; `drawings`
  renders only for a sub-workspace, so a default single-chart boot shows four (the full set is built in
  `src/composables/chart/useMonitorPicker.ts`). The matrix key is
  `${col}-${row}`, zero-indexed and **column-first**: the first row of cells reads
  `0-0`, `1-0`, `2-0`, `3-0`:

  ```bash
  ./control-kiyotaka browser find testid tb-layout-entry-2H-btn click
  ```

  **As a guest the grid never applies** — see Gotchas.
- **Two independent fold mechanisms decide what is in the bar, and the Panels
  button is permanent again.** `TBPanelsMenu` renders unconditionally
  (`TickerBar.vue`), so `tb-panels-trigger-btn` is always present — the earlier
  `v-if="hasFolded"` rule is gone. What lives beside it is decided by:

  1. **Pin-fold**, independent of viewport: only `TOOLBAR_DEFAULT_PINS` —
     `heatmap`, `watchlist`, `orderbook`, `news`, `alerts`, `editor` — sit
     directly in the bar by default. Everything else pinnable starts folded into
     the Panels menu (`src/store/toolbar-panels.ts`, `isInBar()`). Pins persist as
     DEPARTURES from that default set, so a stored map picks up new defaults.
     Since `ad02e480b1` a bar that never saved a pin change (a guest's fresh
     bar included, or a saved list equal to the defaults) also pins Replay
     (`TOOLBAR_FRESH_BAR_PINS` in `src/constants/toolbar-panels.constants.ts`);
     a saved list keeps exactly what it names. Source only (2026-12-11,
     `61e5181b22`).
  2. **Width-fold**, the ladder in `src/composables/chart/useTickerBarFit.ts`,
     which sheds further rungs as the bar narrows.

  Driven live at `1440 900` on 2026-10-27 (guest), the complete bar was as
  below; the pinned intervals are `5m`, `15m` and `1h` now (source, 2026-12-28):

  ```
  tb-symbol-info-btn         tb-interval-pinned-1m-btn  tb-interval-pinned-1h-btn
  tb-interval-chevron-btn    tb-chart-type-trigger-btn  tb-layout-trigger-btn
  tb-indicators-btn          tb-options-btn             tb-heatmap-trigger-btn
  tb-watchlist-toggle-btn    tb-orderbook-toggle-btn    tb-news-toggle-btn
  tb-alerts-toggle-btn       tb-editor-toggle-btn       tb-panels-trigger-btn
  ```

  **`tb-super-search-btn` is gone** (`TBSuperSearchButton.vue` was deleted). Super
  Search now opens from the top navbar capsule `global-nav-search-btn`
  (`Search or ask anything ⌘K`); the ticker bar keeps only `tb-super-search-full-btn`, and
  only in full-chart mode. `tb-options-btn` (`Options`) sits after Indicators for a
  signed-in session only since `b1f10f1e3b` (absent for a guest on
  2026-11-18; before that it was visible to a guest on this lane). `tb-terminal-*` and
  `tb-tweet-caller-trigger-btn` are gone. `tb-objects-toggle-btn`,
  `tb-journal-toggle-btn` exist only once pinned; by default they are
  `tb-panels-row-{objects,journal}`. `tb-replay-toggle-btn` is in the bar on a
  fresh bar since `ad02e480b1` (source only, 2026-12-11), and only once pinned
  on a bar whose saved list does not name it. Panel seats are
  generated by one component (`TBPanelToggle.vue`), so the pattern is
  `tb-<id>-toggle-btn` and the ids never appear as literals in source.

  **Opening a right-side panel narrows the bar and width-folds the toggles.**
  Driven 2026-10-27: with Orderbook, Alerts, Objects or the ETF screener open,
  the bar dropped every panel seat (`tb-heatmap-trigger-btn` through
  `tb-editor-toggle-btn`) and kept only symbol, intervals, chart type, layout,
  Indicators, Options and Panels. A `find testid tb-alerts-toggle-btn` then fails
  with `No element found`. Close the panel, or use `tb-panels-row-<id>`.

    `ToolbarPanelId` is **29 ids** on `a4488341f6` (`tradeAndLiquidations` left
  with `ad67d47c62`; `etfScreener` had joined — guest-reachable, no gate)
  (`src/constants/toolbar-panels.constants.ts`),
  most of them grid panels: `watchlist, scanner, markets, options, orderbook, tape,
  footprint, marketStatsPanel, volumeStats, liquidityStats,
  optionsFlowTape, news, events, earnings, alerts, objects, journal` plus
  `marketStats, splits, chartType, replay, heatmap, hlView, calls, goLive, editor,
  chat, trade`. `terminal` is gone. `hlView` and `calls` are door-only: no row, no
  seat, no pin — they mount headless and open from Super Search or a command.
  A stored `tradeAndLiquidations` pin seats the Tape
  (`TOOLBAR_RETIRED_PIN_SUCCESSORS`).

  A pin persists to user settings plus a localStorage mirror and survives a
  reload even for a guest, so a recipe that pins must unpin.

  **Only heatmap has a stand-in now.** `tb-panel-standin-heatmap-btn` holds the
  seat until its real host arms; a click that early arms the host and replays itself, so an
  immediate assertion after the first click can read as a no-op.

  **Driven and confirmed 2026-10-27**: a guest boot at `1440 900` carried
  `tb-panels-trigger-btn`, and the menu held `tb-panels-menu` plus 18 rows:
  `replay, heatmap, watchlist, scanner, etfScreener, news, chat, orderbook, tape,
  footprint, tradeAndLiquidations, alerts, objects, journal, editor,
  marketStatsPanel, volumeStats, liquidityStats`, alongside `tb-panels-customize-btn` (gone since `ea00ce5ff0`). No `tb-panels-reason-*` rendered. (The 2026-10-23
  pass listed `hlView` and `calls` rows; they were absent this time.)
  **Driven 2026-11-02 on `a4488341f6`: 17 rows**, the same list without
  `tradeAndLiquidations` (`replay, heatmap, watchlist, scanner, etfScreener,
  news, chat, orderbook, tape, footprint, alerts, objects, journal, editor,
  marketStatsPanel, volumeStats, liquidityStats`), each row with a
  `tb-panels-pin-<id>-btn` beside it.
  **Driven 2026-12-23 on `be62323078`: 14 rows** (`replay, heatmap, watchlist,
  etfScreener, news, chat, orderbook, tape, footprint, alerts, objects,
  journal, editor, marketStatsPanel`). Scanner, options, volumeStats and
  liquidityStats show only when pinned (`ea00ce5ff0`).
  `goLive` was absent, as it is for any guest. Note the menu lists PINNED entries
  too — it is the full catalog, not only what was folded — so a row's presence
  says nothing about whether that panel is also in the bar.
  A blocked row carries `tb-panels-reason-<id>` explaining why.
- **The chart-type popover stays mounted and hidden after its first open.**
  Driven 2026-10-27: once opened, every `tb-chart-type-option-*` stays in the DOM
  inside `.tb-panel-dropdown` with `visibility: hidden` and `opacity: 0`, so
  `find testid tb-chart-type-option-candle-btn click` locates it and then fails
  with `covered by <canvas.titan-charts-main-grid>`. A trigger `click` after a
  hover-open TOGGLES it shut.
  **Driven 2026-10-28, the visibility poll is not a reliable gate.** The poll
  read `hidden` while the popover was on screen in the same second's frame, and
  `find testid … click` failed with `covered by` even then. What worked: click
  the trigger until the popover is on screen (take a screenshot), read the
  option's rect, and click its centre with `browser mouse move <x> <y>`,
  `mouse down`, `mouse up`. Then read `chartStore.mergedAllCharts[0].metadata.plotType`. A hover-open
  followed by an immediate `find testid` click did work once (Heikin Ashi), so
  try it first.
- **Chart-type and layout options are EAGER — wait for the hover peek, not a
  chunk.** A one-day-old note here said the bodies were lazy and told you to poll
  for a chunk; that lane was reverted on 2026-10-23 and `tb-chart-type-frame`,
  `tb-layout-frame` and `tb-popover-skeleton` no longer exist. Driven: straight
  after `hover` the option count is `0`, and about two seconds later all **15**
  `tb-chart-type-option-*` testids are present at once. What you are waiting on is
  the popover's hover-peek delay. A `click` on the trigger opens it just as well
  and is the more reliable door for a driver.
- **Guest reach of the bar, driven 2026-10-27:** `global-nav-search-btn` opens
  Super Search with no guest gate (`super-search-overlay` mounted,
  `isAuthenticationDialogOpen` false). `tb-news-toggle-btn` (News) is
  guest-WALLED (`news`), and so are `tb-editor-toggle-btn` (`script-editor`) and
  `tb-options-btn` (`terminal`). `tb-orderbook-toggle-btn` and
  `tb-alerts-toggle-btn` OPEN their panels for a guest. `TBLayersButton`
  (`tb-layers-btn` plus a `tb-layers-*` panel) renders only when `layersEnabled()`
  passes, which is now a COMPOSED gate — the news-fire lane AND a runtime `layers`
  flag, with an anonymous-reader carve-out — so it is absent on a default local
  lane; do not record it missing as drift.
  `TBWatchlistToggle` (`tb-watchlist-toggle-btn`) is guest-WALLED through
  `handleGuestAccess(FeatureId.WATCHLIST)` but IS default-pinned, so it sits in
  the bar on a default boot. **The Objects row is no longer walled.** Driven
  2026-10-27: `tb-panels-row-objects` opened the Objects panel for a guest
  (`Nothing on this chart yet`) with no wall; source dropped its
  `guestFeature: FeatureId.TERMINAL`.
- **Proof.** For each change: the accessible name of the control after the change,
  the engine read showing bars reloaded, and a screenshot. Restore the original
  symbol, interval and plot type afterwards.

- **`sym-predict`, driven 2026-10-29 on `78ec9625d9`.** Open the dialog and
  click the VISIBLE Predict tab (the first DOM match is the hidden twin):
  `eval "[...document.querySelectorAll('[data-testid=search-v2-category-predictions-btn]')].find(e=>e.offsetParent).click()"`.
  The venue chips are `intent-filter-predict-venues` holding
  `intent-filter-predict-venue-{all,polymarket,hyperliquid}-btn` with
  `aria-pressed` (`All` pressed on open). The chips render only when two or more
  venues are offered. Rows are `prediction-row-pred:<slug>-btn` with a
  `prediction-row-favorite-pred:<slug>-btn` star beside each. Polymarket rows
  carry an event slug
  (`prediction-row-pred:what-price-will-ethereum-hit-in-october-2026-btn`),
  HIP-4 rows an outcome id (`prediction-row-pred:o19041-btn`, `ETH above 2,350.9
  by Oct 29, 06:00 UTC`). The Hyperliquid chip pressed `true` and listed only
  `o<id>` rows. A Polymarket row click closed the dialog and charted the event:
  the ticker read `POLYMARKET What price will Ethereum hit in October?`, 101
  bars, the title `71.0¢ Will Ethereum reach $2,400 in October?`, and the plot
  head shows `Event view` plus one outcome chip per strike (`↑ 2,400 71.0¢`,
  `↓ 2,300 46.5¢`, ... `More (10)`). No wall: nothing in the dialog, the row or
  `src/utility/symbol-selection/prediction-preview.util.ts` is gated. A pick
  hydrates the full event (bounded 1.5 s) before the chart switches; the list
  itself comes from the gateway preview (`7d9aa13638`). The query box keeps
  whatever was typed before, so clear it if the rows look narrowed.
- **`sym-quick`, driven 2026-10-29 on `78ec9625d9`.** Hover `tb-symbol-info-btn`
  (with the pointer first moved off it) and `quick-search-dropdown` opens: the
  placeholder `Change symbol…`, the current-symbol pill
  `quick-search-current-pill` (`quick-search-current-pill-clear-btn`), the
  token row `quick-search-token-<id>-btn` (`futures`, `cme`, `usdc`, `forex`,
  `hl`, `binance`, `spot`, `perp`, `stocks`, `usdt`, `commodities`, `bybit`,
  `crypto`, then `quick-search-tokens-more-btn`) and the hand-off to the full
  dialog, `quick-search-advanced-button`. Fill `quick-search-input` and the rows
  are `quick-search-v2-group-<id>-btn` with an expander
  `quick-search-v2-expander-<id>-btn`. On 2026-11-03 the first list, 5 s
  after the fill, held only a provisional
  `quick-search-v2-group-unresolved:crypto:SOL-btn`; 13 s after it the
  groups were `Solana|1`, `RAYSOL|1`, `Binance Staked SOL|1` and `Bybit
  Staked SOL|1`, and `quick-search-v2-group-Solana|1-btn` charted BINANCE.F
  SOLUSDT. Poll for the named group before clicking. Earlier, `SOLUSDT` listed
  `quick-search-v2-group-crypto:SOL-btn` (`SOLUSDT Solana · Perp +1.24% 13
  markets`). Its click switched the chart to BINANCE.F SOLUSDT, 250 bars. The
  dropdown node stays in the DOM after it closes, so assert the switch on the
  engine and the title, not on the node's absence.

- **`sym-rail` (`2d6c7e7894`, `32dd0c6354`; driven 2026-11-09).** With the symbol
  dialog open, a guest's rail lists `search-v2-view-all-btn` (`All`),
  `search-v2-view-us-stocks-btn` (`Stocks`), `search-v2-view-cme-btn` (`Futures`)
  and `search-v2-view-predictions-btn` (`Predictions`), then the Exchanges section
  `search-v2-rail-exchanges`:
  `search-v2-rail-exchange-{cme,nyse,nasdaq,binance,hyperliquid,coinbase,bybit}-btn`.
  `find testid search-v2-rail-exchange-nyse-btn click` set its `aria-pressed` to
  `true` and `search-v2-refine-exchange-btn` read `NYSE`; the `All` kind row lost
  its active class while the exchange held. A second click on the same exchange
  does NOT clear it (`aria-pressed` stayed `true`). A later kind pick does: after
  `NASDAQ`, then `Stocks`, then `All`, a `BTCUSDT` fill listed its crypto rows
  again, while with `Stocks` still held the same fill listed no asset rows at
  all. Pick `search-v2-view-all-btn` before a typed search that must span venues.
  The held exchange also shows as a pill with an `×` in the search field (frame
  only; the `×` was not clicked).
- **`tb-full-chart` (`cd1f34ff89`; driven 2026-11-09).** `find testid
  chart-pane-expand-btn click` (name `Full chart`) enters the mode; the button's
  name becomes `Exit full chart` and it sat at about `(1325, 52)` at 1440 x 900,
  below the hover toolbar. `Escape` left the mode and the name returned to `Full
  chart`. **The palette runs it with no pointer (`e1ce349c4a`; driven
  2026-11-10 on `c2c02b7b42`).** The command now targets the expanded chart,
  then the hovered one (only from a key press), then the active chart, so the
  Super Search row `super-search-result-commands:expandChart-btn` (query
  `expand`, caps `⌥ Enter`) set the chart store's `activeExpandChartIndex` from
  `null` to `0` and drew the pane full frame; `chart-pane-expand-btn` brought
  it back to `null`. While the mode is on, a left-edge hot zone
  (`.full-chart-hotzone--left`) covers `global-nav-search-btn`, so exit first
  before opening the palette again.

- **`sym-stock-link`: a stock on Trades from a link (driven 2026-11-13 on
  `963af59de1`; `2c67c451ee`).** `browser open
  "<lane>/chart/?symbol=POLYGON:NVDA/USD&feed=trades"`, then wait for
  candles. Proof: the symbol button read `EQUITIES · TRADES · ALL US
  EXCHANGES NVDA`, `stock-feed-chip` `Trades`, the chart store's
  `mergedAllCharts[0].metadata.stockFeed` `trades`, and `location.search`
  was empty (the launch strips `symbol` and `feed`). Only `trades` is read;
  another value or a non-stock symbol changes no feed (source). A Tape the
  person closed stays closed (see the panels guide, `rp-tape-closed`). The
  `stock-tape:opened` event (`via: 'link'`) goes to analytics only.
- **`sym-index` (driven 2026-11-19 on `413f86e5af`; `03b9fb5888`).** Since
  `03b9fb5888` the guest table `GUEST_DEFAULT_FLAGS` lists `indices-otc` as
  `true` and the store publishes venue visibility for a guest
  (`applyGuestFlags`), so a guest gets the index and yield venue that
  signed-in accounts have had since 2026-11-17. Open the dialog
  (`tb-symbol-info-btn`) and fill `symbol-selection-search-input`:
  - `dxy`: first row `asset-row-USD Index|7-btn` `DXY USD Index Indices
    103.879`, then the UUP fund. Its click opened `INDEX DXY` (legend `DXY USD
    Index`) on 1h with 252 bars.
  - `us2000`: `asset-row-US 2000|7-btn` (`US 2000 Indices 2,715.56`) and
    `asset-row-US2000|7-btn` (`US2000 Indices 2,720.00`) before IWM. Two
    `Indices` tiles showed for one name; which venue the second is was not
    read.
  - `us10y`: `asset-row-US 10Y Yield|7-btn` (`US10Y US 10Y Yield Indices
    5.07%`) before a crypto `US10Y` and the `econ:us_treasury:us10y` row.
  The `indices-otc` flag row stays the signed-in kill switch.
- **`tb-price-precision` (driven 2026-11-17 on `60b7e6b190`).** Right-click
  the chart (`mouse move 600 400`, `mouse down right`, `mouse up right`) and
  pick `chart-ctx-settings` (`Chart settings…`): the floating `Main` panel
  opens on its list of pages. **Since `1607afdb85` there are no tabs (driven
  2026-11-28 on `511ce25e50`):** click `chart-settings-page-scales-btn`
  (`Scales & Spacing`); the old Source tab is its `Chart data` section
  (`chart-settings-section-source`), and the precision row sits in that
  section's closed fold: click `chart-source-fold-toggle` (`Advanced`, `4
  more`) to show `Detection Mode`, `Value Precision` (`Default`),
  `Non-Live Price Pill` and `Compact Symbol Legend`. The `Value Precision`
  combobox (the values below were driven 2026-11-17 on the old tab) holds
  `Default`, `Integer` and `Manual`. On
  COINBASE BTC-USD `[data-testid=tb-ms] .tb-ms__price` and `document.title`
  read `64,882.08` at Default, `64,882` at Integer, `64,882.1` at Manual (its
  spinbutton starts at 1) and `64,882.0800` at Manual 4. Type the decimals
  into the spinbutton with `Meta+a`, the digit and `Enter`; `fill` did not
  take. Restore `Default` after. The move pill keeps its own decimals and
  list rows are untouched (source). Close the panel with its `X` (top right
  of the panel); `Escape` leaves it open.
- **`sym-star-wall` (driven 2026-11-27 on `a79bf68710`, a no-session
  lane).** Open `tb-symbol-info-btn`, fill `btc`, then `find first
  ".asset-row__fav" click` (the star has `aria-label` `Add to favorites`
  and `aria-pressed`; `find css` is not a locator). The wall `Verify your
  email to unlock Favorites` rose (a guest JWT gets the `Favorites` sign-in
  card), `aria-pressed` stayed `false`, and `browser network requests`
  listed no favorites call, only the `refresh-token` `502`. Press `Escape`
  twice to clear the wall and the dialog.
- **`sym-empty-copy` (driven 2026-11-28 on `511ce25e50`, a no-session
  lane; `30e71b1432`).** In the V2 dialog (`v2` 20, `legacy` 0) fill
  `symbol-selection-search-input` with `zzqqxxvv`: `asset-list-empty` read
  `No results for "ZZQQXXVV"` and `asset-list-empty-error` was absent. The
  head-row case was not reached: `SPY261218C00600000` listed no
  `asset-list-option-contract-btn` for 12 s on this lane (`opra` read off,
  the guest flag table never loaded), so the empty line showed. Prove the
  suppression where a contract row lists: `asset-list-empty` absent while
  `asset-list-option-contract-btn` is present.
- **`sym-new-link` (re-driven 2026-12-05 on `5e29a3a700`, a no-session
  lane through Aside).** `pg.goto('<lane>/chart/new?symbol=BINANCE:ETHUSDT')`:
  `location.pathname` `/chart/`, `location.search` empty, the symbol
  button read `BINANCE ETHUSDT`, 255 bars. The temporary workspace a
  signed-in `/new` boot makes (`9270815433`) has no guest path: the guard
  sends a signed-out link to `/` before any workspace exists.
- **`sym-new-link` (driven 2026-11-27 on `a79bf68710`, a no-session lane).**
  `browser open "<lane>/chart/new?symbol=BINANCE:ETHUSDT"`: the path became
  `/chart/` with no query, the symbol button read `BINANCE ETHUSDT` and
  `metadata[0]` drew 250 bars. One read during the switch showed `COINBASE
  ETHUSDT` on the button; read it again after the candles land.
- **`sym-kind-rows` with no override (driven 2026-11-30 on `51a3af0e08`,
  a no-session lane).** `kiyo.flag-overrides` read `null`. Fill the dialog
  and wait about 8 s: `btc` read Perpetual (`18 venues`), Spot (`81
  venues`) and Futures (`Sun to Fri`) over `asset-list-other-matches`;
  `xauusd` read Spot (`Tick volume, no order book`, `XAU/USD`) and
  Perpetual, with an `XAU Gold in other currencies Forex` row below;
  `eurusd` read Spot (`Tick volume, no order book`, `EUR/USD 1.09355`) and
  Perpetual; `gc` listed no rows after 9 s (CME unrouted on this seat).
  `AAPL` read Stock (`Volume, trades · Delayed 15 minutes`, 358.92),
  Perpetual (`8 venues`) and Tokenized (`7 venues`). The Stock pane's
  Price only row reads `Live price · No volume or order flow` and the
  summary's `-feed` reads `Live price · estimated`. Under the summary,
  `venue-panel-exchanges-head` reads `Trades by exchange` / `The same
  chart. Time and sales shows that exchange only.`, and
  `venue-panel-exchanges` holds `venue-panel-exchange-<code>-btn` for
  NASDAQ, NASDAQ_BX, NASDAQ_PSX, NYSE, NYSE_ARCA, NYSE_AMERICAN,
  NYSE_NATIONAL, NYSE_CHICAGO, CBOE_BZX, CBOE_BYX, CBOE_EDGX, CBOE_EDGA,
  IEX, MEMBERS_EXCHANGE (`MEMX`), MIAX_PEARL, LTSE and OFF_EXCHANGE
  (`Off-exchange FINRA reports`). The group sits below the pane's scroll
  edge at 1440x900: scroll the cell into view first (see Gotchas). A click
  on `venue-panel-exchange-IEX-btn` charted `EQUITIES · TRADES AAPL` (chip
  `Trades`, 252 bars), closed the dialog, opened the Tape and stored
  `stockTape.venuePicks` `{"guest-workspace/guest-workspace":"IEX"}`. With
  the backend down the stock tape lookup fails, so the Tape showed the
  crypto tape (`AAPL/USD`, `No trades for this market`) instead of
  `stock-tape-panel` and its `stock-tape-venue-selector-btn`: the filter
  itself is not proved. **The earlier override recipe below is history:**
  the flag no longer exists. Tonight `btc` and `AAPL` read as it says
  without it, except the forex caption (now `Tick volume, no order book`)
  and the Price only words (now `Live price`); `nvda`, `gold` and `gold
  volume` were not re-driven.
  **Driven 2026-11-27 on `a79bf68710`, under the override.** With
  `{"search-kind-rows":true}` set, fill the
  dialog and wait about 8 s: `btc` read Perpetual (`18 venues`), Spot (`81
  venues`) and Futures (`Sun to Fri`) over `OTHER MATCHES`; `nvda` read
  Stock (`Volume, trades`, `Delayed 15 minutes`) and Perpetual; `gold` read
  Spot (`Price only, no volume`, `XAU/USD`) and Perpetual; `eurusd` read
  Spot (`Price only, no volume`, `EUR/USD`) and Perpetual; `gold volume` put
  Perpetual before Spot. Rows carry `data-kind-row="<kind>"`, captions
  `asset-row-kind-caption`, the bar `asset-list-other-matches`. The Spot
  row of `btc` landed after the first two, so read the rows again before
  counting. Without the override no row carries `data-kind-row`.
  **A US stock's pane (driven 2026-11-29 on `ae816e402e`, under the
  override).** Fill `AAPL` and wait about 10 s for the figures: the kind
  rows read Stock (`Volume, trades · Delayed 15 minutes`, 359.25), Perpetual
  (`8 venues`) and Tokenized (`7 venues`), with
  `asset-row-kind:group:AAPL|4:stock-btn` first. The highlighted Stock
  row's pane (`Stock Apple Inc.`) lists `venue-row-feed-trades-btn`
  (`Trades`, `Volume and order flow · Delayed 15 minutes`, star cell
  `data-star-column="home"`) and `venue-row-feed-live-btn` (`Price only`,
  `No volume or order flow · Current price`, star cell `empty`, a small
  line in `venue-row-price-line-mark`), then `venue-panel-market-summary`:
  `venue-panel-market-summary-price` `359.25`, `-change` `↑ 0.94%`,
  `-feed` `Price only · estimated`, and the smoothed line with an end dot
  (`-line`; read it in the PNG, it has no `path` child). A click on
  `venue-row-feed-live-btn` charted AAPL on Price only: the symbol button
  read `EQUITIES · PRICE ONLY AAPL`, `stock-feed-chip` `Price only`, 252
  bars. That chart still drew volume bars and a legend `Vol 23.76K` under
  a row that says `No volume or order flow`; not traced, so it is an open
  question for the operator, not a recorded gap. `Enter` on the Stock row charted `EQUITIES · TRADES AAPL` (chip
  `Trades`, 254 bars). A guest always reads `Delayed 15 minutes`; the
  `Real-time` words need a real-time holder. No Options row listed for
  AAPL on a no-session lane, so the quick view (`venue-panel-quick-view`,
  `venue-panel-options-full-chain`) is not driven.

- **`sym-pair-once` (driven 2026-12-01 on `336a641123`, a no-session
  lane).** `tb-symbol-info-btn`, then `symbol-selection-search-input` fill
  `usdcad`. Before it settled the list held `symbol-row-LIGHTER|USDCAD-btn`
  under `OTHER MATCHES` reading `USDCAD · Crypto`; settled, the `USD/CAD`
  kind rows were Spot (`Tick volume, no order book · USD/CAD`), Perpetual
  (`asset-row-kind:pair:USD/CAD:perpetual-btn`, `· LIGHTER.F`) and
  Exchange spot (KRAKEN). A hover did not move the pane; `focus` the input
  and `press ArrowDown` instead. The pane then read `Perpetual`, `USDCAD`,
  `1 venue`, and its venue row `USD` `CAD` `LIGHTER.F` `PERP` (the pair
  once, no settle-currency suffix). The chip and alert text were not
  checked.
- **`sym-stock` exchange word (driven 2026-12-01 on `336a641123`).** Move the
  pointer off, `hover [data-testid=tb-symbol-info-btn]`, then `find testid
  quick-search-input fill "aapl iex"` and wait 10 s. AAPL led the matches
  with `quick-search-v2-stock-feed-<grp>-IEX-btn` carrying
  `stock-feed-cell--pressed`; `press Enter` charted `EQUITIES · TRADES AAPL`
  (252 bars) and stored `stockTape.venuePicks`
  `{"guest-workspace/guest-workspace":"IEX"}`. **Not reached:** the
  `3127d5f8c8` case, a pinned recent or favourite ahead of AAPL. Charting
  HYPERLIQUID `@268` (`AAPL-USDC`) put it in `localStorage['recentTokens']`,
  but after a reload `common.recentSymbolResults` held only the current
  market, so no pinned AAPL row showed. A signed-in favourite is the way in.
- **`sym-predict` venue ink (driven 2026-12-01 on `336a641123`).** In the
  symbol dialog fill `bitcoin` and click `Predict` (`find role tab click
  --name "Predict" --exact`; a testid click was covered by the dialog
  overlay); Polymarket events list. `focus` the input and `press Enter`
  charted `POLYMARKET What price will Bitcoin hit in 2026?` (250 bars).
  `getComputedStyle` color read `rgb(112, 117, 129)` on
  `.tb-symbol__exchange` and `rgb(102, 102, 102)` on
  `.polymarket-exchange-name`, both grey, neither the old violet
  `rgb(167, 139, 250)`.
- **`sym-predict` 24h volume (driven 2026-12-02 on `2c7f921bfc`).** Chart
  a Polymarket market as above (it charted `POLYMARKET What price will
  Bitcoin hit in 2026?`, 250 bars). At 1440 px the ticker bar folds the
  stat cells: the `Market stats` button (`tb-ms-price-trigger`) opens the
  popover, which read `24h Change -21.0` and `24h Volume 231.0K shares`.
  A crypto market keeps dollars (COINBASE BTC-USD `24H VOLUME $723.06M`).
  The popover's title showed the raw `0x752fa61c...` outcome id, not the
  market's name. Not driven: a CME market's `contracts` and the phone
  order book ticker.
- **`sym-light-logos` (driven 2026-12-02 on `2c7f921bfc`, Light, the lane's
  default: `body--light`).** Open the symbol dialog from the symbol button
  and read `.views-rail__view-logo` `src`s: Bybit
  (`search-v2-rail-exchange-bybit-btn`) drew `bybit_mark.png`. Then click
  the visible `search-v2-refine-exchange-btn` and read each
  `search-v2-refine-exchange-<family>-btn` image: `gate` `gate_io.png`,
  `bitmex` `bitmex_coloured.png`, `bybit` `bybit_mark.png`, all visibly
  coloured. Binance Delivery and Options were not listed in either that
  night; Dark was not re-driven.
- **`sym-cryptocap` at the `/v3` sizes (driven 2026-12-03 on `9bee4fa4a1`,
  a no-session lane; `7a06b67c0d`).** Fill `btc.d` and wait for
  `asset-row-CRYPTOCAP|BTC.D-btn` (it lists a few seconds after the
  dialog's other rows; a dialog left on the `Predict` tab lists nothing
  until `All` is picked). It charted `BTC.D` (250 bars on 1h). The
  guest's dial (`Interval`) offered `1m 5m 15m 30m 1h 4h 1d 1w 1s 5s 15s
  30s 1M 3M 6M 1Y`, none of the four. Under the `typed-interval-widths`
  override the dial's `Custom` moment (`tb-interval-custom-input`) read
  `10m is not available on this chart`, and the same for `45m`, `2h` and
  `3d`, while `20m` was offered (`VWAP does not run on 20m`). So the
  `/v3` closed-range read stays live verification pending: it needs a
  session whose dial carries those sizes. **Do not switch the interval
  from `eval`:** `chartStore.updateInterval('10m', 0)` left the pane
  empty, and so did a later `updateInterval('1h', 0)`; the `1m` and `1h`
  quick buttons brought the candles back (`1m` is in the dial only now).
- **`sym-cfd` (driven 2026-12-03 on `9bee4fa4a1`, a no-session lane).**
  Set `localStorage['kiyo.flag-overrides']` to `{"cfd-otc":true}` and
  reload (`$pinia._s.get('feature-flags').isOn('cfd-otc')` read `true`).
  In the symbol dialog, `blackbull`, `us500` and `xauusd` listed no row
  carrying `BlackBull` and no `cfd` testid: `us500` led with the S&P 500
  ETF and perpetual kind rows, `xauusd` with the gold spot and perpetual
  kind rows. The venue reaches internal roles only, so its rows, icon and
  `BlackBull CFD` labels stay live verification pending. Remove the key
  and reload afterwards.

## Gotchas

- **A venue pane cell below the pane's scroll edge takes a reported click
  that does nothing (driven 2026-11-30 on `51a3af0e08`).** `find testid
  venue-panel-exchange-IEX-btn click` printed `✓ Done` with the cell at
  `y=885` under a pane ending near `y=733`; the dialog stayed open and the
  chart stayed on BTC-USD. `eval "document.querySelector('[data-testid=venue-panel-exchange-IEX-btn]').scrollIntoView({block:'center'})"`
  first, then the same click charted AAPL. Read the symbol button after
  every pane click.
- **`tb-digit-keys` now types (`30e7cf86f1`; driven 2026-11-21 on
  `92f4a841ef`).** With `document.activeElement` `BODY`, `browser press 5`
  opened Super Search with `5` in `super-search-input` and
  `super-search-result-commands:select5mInterval-btn` (`Select 5m
  interval`) first; the chart store's interval stayed `1h` until `Enter`
  set it to `5m`. `press 1`, `press 5`, `Enter` set `15m` (first row
  `commands:select15mInterval`). So the 2026-11-18 read below, a bare `5`
  switching to `30m`, is stale. The twelve `select<interval>Interval`
  commands carry no default key, and Settings, Keyboard Shortcuts, Time
  Intervals says so under its header (source). Not proved: that `Shift`
  with a digit does nothing. `browser press Shift+1` opened the palette,
  but the synthetic key carries `1` where a keyboard sends `!`, so the
  harness cannot show it. Not driven tonight: `Alt` with a digit.
- **`tb-symbol-seat` (`9c5a2b92b4`; driven 2026-11-21; re-measured
  2026-11-25 on `ec531568de`).** Since `3c29470121` dropped the button's
  1 px border, `tb-symbol-info-btn` and its `.tb-symbol` seat both measure
  180 by 36 (COINBASE BTC-USD); the readings below were 178 wide with the
  border.
  `document.querySelector('[data-testid=tb-symbol-info-btn]').getBoundingClientRect().width`
  read `178` on COINBASE BTC-USD, BINANCE.F BTCUSDT, BINANCE.F ETHUSDT,
  HYPERLIQUID.F BTC and `EQUITIES · TRADES AAPL` (the seat is 180 px in
  `src/styles/ticker-bar.scss`, source), with `tb-symbol-logo` 24 px.
- **`tb-type-symbol` (`ef98d427d4`; driven 2026-11-21).** With the pointer
  over the plot and `activeElement` `BODY`, `browser press t` opened the
  V2 dialog with `T` in `symbol-selection-search-input`. `browser press
  Alt+Shift+T` changed nothing for a guest (no rail, no wall): the chord
  is live only where Trade is offered (`when: 'tradeOffered'` in
  `src/constants/keymap.constants.ts`, source). Super Search's `trade
  panel` still lists `commands:toggleTradePanel` (`Trade panel`, `⌥ ⇧ T`)
  for a guest. The rail itself needs a signed-in trade session.
- **`tb-digit-keys` as driven 2026-11-18 on `cff04f9a01` (stale since
  `30e7cf86f1`, see above).** Click the chart
  once with the cursor tool so the page, not a field, holds the keys
  (`document.activeElement` `BODY`), then `browser press Alt+5`: the chart
  store's interval stayed `1h`. `browser press 5` switched it to
  `30m` (`chart-symbol-interval-toggle-btn` `30m`). Before `f0e506ecaf` an
  Alt digit everywhere, and a Ctrl digit on a Mac, switched the interval;
  Ctrl and Cmd digits are the browser's tab keys, so do not drive them.
- **Undo and redo live in the footer, not the ticker bar. Driven 2026-11-01 on
  `120d5d5d32`, guest, no JWT.** On a fresh boot `footer-undo-btn` read
  `aria-label="Undo"` with `aria-disabled="true"` and the store's `undoStack`
  was empty. After the `Ethereum` row switched COINBASE BTC-USD to BINANCE.F
  ETHUSDT the stack held one `chartSymbol` entry and the label read `Undo
  Change symbol`; the click put the title back to `… BTC - USD` (250 bars) and
  the redo button read `Redo Change symbol` with `aria-disabled="false"`; its
  click re-charted ETHUSDT (440 bars). A `1m` pin then recorded `chartInterval`
  (`Undo Change interval`), and its undo returned `activeInterval` to `1h`. The
  undo of the option-put switch above also restored ETHUSDT. Read the store as
  `document.querySelector('#app').__vue_app__.config.globalProperties.$pinia._s.get('undoRedo')`
  (fields `undoStack`, `redoStack`, `hasUndo`, `canUndo`,
  `isUndoingOrRedoing`). `footer-undo-redo` holds `footer-undo-btn` and
  `footer-redo-btn`; `Footer.vue` mounts them with no guest gate, and since
  `ea00ce5ff0` Redo shows only when there is a step to redo (source). Each button's
  `aria-label` names its step (`Undo <step>`), or reads a bare `Undo` / `Redo`
  while the history is empty or the step namer is still loading; a button that
  cannot act carries `aria-disabled="true"` and stays in the DOM. Keys:
  `Ctrl+Z` / `⌘Z` for undo, the `redo` command for redo (`⌘Y` under the
  TradingView preset), both rebindable. The store is Pinia `undoRedo`
  (`src/store/undo-redo.ts`); the swap steps are `chartSettings`,
  `chartSession`, `chartType`, `chartInterval`, `priceScale`, `volumeRow`,
  `drawingsLocked`, `drawingsHidden` and `chartSymbol`
  (`src/store/undo-redo-swap.ts`); a symbol switch or compare records
  `chartSymbol`. Since `973144b2c7` a window cell drops the interval, session
  and chart-type steps recorded before it became a window (`'lost'`), so the
  next Undo reaches the step under them; a guest never reaches a window. Two interval changes inside 1.5 s merge into one step. A
  `?symbol=` launch and an agent switch record nothing by design. The phone
  drawing bar has its own pair, `mobile-drawing-tools-undo` and
  `mobile-drawing-tools-redo`. Recipe (driven): read `document.title`, switch
  the symbol through the dialog, poll
  `$pinia._s.get('undoRedo').undoStack.at(-1)?.action` for `chartSymbol` and the
  button's label, click `footer-undo-btn`, then poll `document.title` and the
  candle predicate back to the first symbol (about 3 s); then read
  `footer-redo-btn`'s label, click it, and poll the title forward again. Wait
  2 s between interval clicks when counting steps (the 1.5 s merge).
- **One chrome menu at a time, driven 2026-11-01.** A click on
  `tb-chart-type-trigger-btn` showed 15 `tb-chart-type-option-*` rows; a click
  on `tb-layout-trigger-btn` closed them (0 visible) while the 16
  `tb-layout-matrix-cell-*` cells showed. A recipe that opens one picker and
  then hovers or clicks another must re-open the first. The source also says a
  focused quick-search box (`held`) blocks hover-opens elsewhere; on
  2026-11-01 a hover on the chart-type trigger while `quick-search-input` held
  a typed query still showed its options, so that half is not proven; drive
  the dropdown's pick before touching another trigger.
- **The hover quick search stays open and can cover the left toolbar.** After a
  pick from `quick-search-dropdown` the dropdown's `scope-token-line` was still
  in the DOM, and a later `find testid "toolbar-item-trendline:tool-icon-btn"
  click` failed with `covered by <div.scope-token-line.v2-tokens>`. Move the
  pointer onto the chart and press `Escape` before clicking a tool.
- **A row on a gate-governed plane draws no figures (source, `63c1fa257a`).**
  `rowFiguresAllowed(exchange)` (`option-venue-disclosure.util.ts` in
  `packages/wrun-chart-host`) is false for any exchange with a gate provider,
  so an `AssetRow` whose top venue is a CME future or a stock tape, and such
  a `VenueRow`, show no price, change or sparkline, and no placeholder.
  Since `0ce8418e29` the flat list, the quick dropdown and the legs of a
  typed formula follow the same rule, so a formula with a CME leg shows no
  value (source, 2026-12-26). A
  guest's AAPL is not one of them: on 2026-11-07 `asset-row-AAPL|4-btn`
  (top venue POLYGON) still read `342.96 ↓ 0.36%`. Do not read a price on a
  stock row as this rule failing; read the row's exchange first.
- **The bare `ETHUSDT` row still opens an option (driven 2026-11-07 on
  `dced88e06a`).** This time it charted a call, `BINANCE_OPTIONS`
  `ETH-261109-2275-C` (11 bars), so the side moves with the option volumes
  too.
- **The bare `ETHUSDT` row still opens an option put (driven 2026-11-03 on
  `215896e614`).** It listed with the `Ethereum` row 12 s after the fill and
  charted `BINANCE.O ETH/USDT 5 Nov 2026 2,275 Put` (13 bars, title
  `53.8000 ▼ ETH - 261105 - 2275 - P`). Source read: the venue comes from
  `resolveEnterTargetVenue` (`src/utility/symbol-search-v2/enter-target.util.ts`),
  which ranks by remembered venue, then `volume24hUsd`, and filters no
  instrument category; neither it nor `default-venue.util.ts` changed in
  `a4488341f6..215896e614` or `215896e614..8436920004`. Product gap, not doc
  drift. Re-confirmed 2026-11-04 on `8436920004`: the row charted `BINANCE.O
  ETH/USDT 29 Jan 2027 3,200 Put` (127 bars), so which contract it lands on
  moves with the option volumes. Closed by `7d837c752a` (driven 2026-11-12, see the bare-row note under
  `sym-search`): the directory no longer lists option contracts as venues.
- **The `CME` tab can fail for a guest (driven 2026-11-04 on `8436920004`).**
  The tab (`search-v2-category-cme-btn`; a hidden zero-size twin of the strip
  shares the testid, so click it with `find role tab click --name "CME"`)
  listed nothing and read `CME contracts aren’t loading right now` with a
  `Retry` button, twice, and an `NQ1!` fill on `All` listed no row. That copy
  is `cmeDiscoveryFailed` in `SymbolSelectionDialog.vue`: the gate lane's
  discovery failed on both attempts (one silent retry under the skeleton). The
  cause was not traced on the lane (no CME ring line was read), so a CME
  chart, its `cme-delay-badge` and every CME recipe need that tab to list
  contracts first.
- **The bare `ETHUSDT` row arrives in a second batch (driven 2026-11-02 on
  `a4488341f6`).** Three seconds after the fill the list held only
  `asset-row-Ethereum|1-btn`; at eight seconds it held `asset-row-ETHUSDT|1-btn`
  (`ETHUSDT ETHUSDT · Crypto`, no price), `Lido Staked Ether`, `WBETH`,
  `BETH` and `METH` rows too. The bare row's click still charted `BINANCE.O
  ETH/USDT 2 Nov 2026 2,250 Put` (60 bars, title `9.40000 ▼ ETH - 261102 -
  2250 - P`), so the gap is open on this tree as well; nothing under
  `src/utility/symbol-search-v2/` or `symbol-selection/` that resolves an
  asset row changed in `120d5d5d32..a4488341f6`. Wait for the second batch
  before counting rows, and take the `Ethereum` row.
- **The Predict tab's own click can be covered; the Browse rail is the other
  door (driven 2026-11-02).** `find testid search-v2-category-predictions-btn
  click` failed with `covered by <div.dialog-style.dialog-overlay>` while the
  dialog itself was the only overlay (the strip's first DOM copy is the hidden
  twin). `search-v2-view-predictions-btn` (the rail's `Predictions`) opened
  the same list: `intent-filter-predict-venue-{all,polymarket,hyperliquid}-btn`
  with `all` pressed, 22 `prediction-row-pred:*-btn` rows, and a JS `.click()`
  on a Polymarket row charted the event (`POLYMARKET Which Senate Swing
  States will Republicans win?`, 143 bars, `25.5¢`).
- **Prediction prices read as a chance (driven 2026-11-12, `282e26fcb5`).**
  The `¢` readings above predate it. Rows, the top bar, the tab title, the
  outcome chips and the axis now print a percent and a move carries no unit:
  the Polymarket row `Jensen Huang announced resignation or removal by...?`
  charted 78 bars with the top bar `90.0%` and `+73.0`, the title `90.0%
  Jensen Huang announced resignation or removal b...`, chips such as
  `December 31, 2026 90.0%`, and the axis in percent. The trade tape, order
  book and ticket keep cents (source). The VWAP axis pill printed `0.875`
  beside its `87.5%` legend, a product gap.
- **`tb-plot-kept` (driven 2026-11-12, `1f90d20d03`).** Pick `Line` from the
  `Candle` picker (`find text "Line" click --exact`), then switch symbol:
  `metadata[0].plot` read `spline` on BTCUSDT and again on BINANCE.F ETHUSDT.
  Only an economic series or a legacy commodity venue lands on Area, and only
  leaving one restores candles (source). Since `a0d137c1c8` a published
  government yield lands on candles while `bonds-otc` is on (source,
  2026-12-27). Put Candle back with `find text
  "Candle" click --exact`.
- **Typed intervals are in Super Search.** The comma key opens the palette to
  type one; see [Super Search](./super-search-and-settings.md)
  `ss-typed-interval`.
- **Move chart needs a layout a guest cannot open.** A right-click
  `chart-ctx-move-chart` with `-left`, `-right`, `-up` and `-down` swaps two
  charts in a layout and keeps the undo history (`6d36f36a68`, `6522ff8396`,
  source); `tb-layout-entry-2H-btn` raised the `Up to 16 charts, free`
  sign-in card for a guest on 2026-11-12, so it is not guest-driven.
- **Memecoins left the `All` tab and the quick search (source, `9ffb5345bf`,
  `eb1f3b83be`, `89adcfc7d5`; read on `a4488341f6`).** The lane answers only
  to the Memecoins tab (signed-in) or a pasted Solana mint
  (`memecoinLaneAsked` in `QuickSymbolSearchDropdown.vue`,
  `isMemecoinAddressBox` in `SymbolSelectionDialog.vue`; an address pasted
  with text around it is normalised). `quick-search-v2-memecoins-tail-btn`
  and `openMemecoinsInFullDialog` are deleted; the `quick-search-v2-memecoin-*`
  rows this guide's user-POV line names are gone with them. New quick-search
  handles: `quick-search-failed` and `quick-search-retry-btn` when a search
  failed with an empty list, and the full dialog's Retry re-sends with
  `retry: true`. Plain words no longer rewrite to token-catalog venues
  (`matchImplicitExchangesByPrefix`) and carried-over tokenized pools are
  stripped (`withoutTokenCatalogVenues`), so a tokenized stock pool no longer
  shows for a plain ticker.
- **The symbol button wears the market's logo (source, `f08ff46099`; driven
  2026-11-02).** `tb-symbol-info-btn` carries `tb-symbol-logo` (`LogoImage`,
  `aria-hidden="true"`, `alt=""`), so the accessible name is unchanged
  (`COINBASE BTC-USD`, `BINANCE.F ETHUSDT`) while the button's `textContent`
  starts with the logo's fallback letters (`BTCOINBASEBTC-USD`,
  `ETBINANCE.FETHUSDT`). Read the name or `document.title`, never the text.
  `tb-symbol-market-toggle-btn` is gone. The button is wider with the logo
  (134 to 234 px), so the width-fold can shed a rung earlier at `1440`.
- **The top-bar Layouts menu has testids (source, `f4c9e56e82`).**
  `layouts-menu-recent-held`, `-open-tab`, `-layout`, `-search`, `-grid`,
  `-pinned`, `-close-<id>`, `-keep-<id>-btn` and `-scratch` in
  `LayoutsMenu.vue`; the rows keep their first position. It is not the
  ticker-bar `tb-layout-*` picker and is not driven. `global-nav-create-btn`
  (`NavCreateButton.vue`) renders only with the Board flag on; absent for a
  guest (driven). `stock-feed-chip` is no longer absent for a guest: it shows
  in a US stock's legend (driven 2026-11-06; on 2026-11-08 it read `Trades`
  alone, see `sym-stock`).

- **`sym-ime`, driven 2026-10-29 on `78ec9625d9` with synthetic events.** The
  testid sits on the `INPUT` itself, so dispatch on
  `document.querySelector('[data-testid=symbol-selection-search-input]')` (there
  is no inner `input`; a `... input` selector reads `null`). Focus it, dispatch
  `compositionstart`, set the value to `eth` and dispatch an `input` with
  `isComposing: true`: the box stays `eth`. A composing `Escape`
  (`{key:'Escape', code:'Escape', keyCode:229, isComposing:true}`) now leaves the
  dialog OPEN. `compositionend` plus a plain `input` then uppercases the box to
  `ETH` once, and a plain `Escape` (`code:'Escape'`, no `isComposing`) closes it.
  The fix is `f79e403616`: `installImeKeyFilter()` in `src/main.ts` adds a
  capture-phase `window` keydown filter
  (`src/utility/dom/ime-key-filter.util.ts`) that stops a composing key before
  `Dialog.vue`'s `handleDialogKeydown` sees it. **Set `code` on the synthetic
  event.** The filter returns early when `event.code` is empty, so a composing
  `Escape` built without `code` still closes the dialog (driven). A real key
  always carries a `code`, so that is a recipe trap, not a product gap. Earlier:
  2026-10-28 on `29c9cda0a2`, where the composing `Escape` DID close the dialog.
  A real input method was never driven.
- **In-chart interval menu, driven 2026-10-28.** Click the interval chip beside
  the legend symbol (`5m ▾` at about `240,112` on a `1440 900` frame). It opens
  `.csb__dropdown-group` sections (`SECONDS`, `MINUTES`, `HOURS`, `DAYS`) with
  the same heads and row style as the ticker-bar chevron menu. **Driven
  2026-11-01: it has testids after all.** The chip is
  `chart-symbol-interval-toggle-btn`, the sections
  `chart-symbol-interval-section-<id>` and the rows
  `chart-symbol-interval-<interval>-btn` (21 interactive nodes on
  `120d5d5d32`); `chart-symbol-interval-1h-btn` put the interval back to `1h`
  (`chartStore.activeInterval`). The ticker-bar chevron opened the
  same sectioned shape on 2026-11-01; since `8eb725bd17` it opens the speed
  dial instead (see the Interval recipe), while the rows keep their
  `tb-interval-option-<interval>-btn` ids.
  The `ChartArea` menu, a third copy, still uses the `pm-csb__dropdown-group`
  class.
- **A venue-rail row needs a real pointer click.** Driven 2026-10-27: a JS
  `.click()` on a `.venue-row__identity` or `.venue-panel__row` did not commit,
  and a rail row in the virtual list can sit below the dialog's visible bottom,
  where a pointer click lands outside and just closes the dialog. Read the row's
  rect, make sure it is on screen, then `browser mouse move <x> <y>`,
  `mouse down`, `mouse up`. An `asset-row-*` click by JS does commit.
  On 2026-10-28 a JS `.click()` on `venue-row-COINBASE|BTC-USD-btn` did commit,
  so try it first and fall back to the pointer. Which rows a query lists also
  depends on what the dialog last previewed: the same `BTC-USD` query listed
  `venue-row-COINBASE|BTC-USD-btn` once and only `asset-row-Bitcoin|1-btn` the
  next time. Read the rows, never compose them.
- **`sym-cryptocap`, driven 2026-10-27.** Searching `BTC.D` lists
  `symbol-row-CRYPTOCAP|BTC.D-btn` and `asset-row-CRYPTOCAP|BTC.D-btn` (Bitcoin
  Dominance). Clicking the visible asset row switched the chart to `CRYPTOCAP
  BTC.D`: 250 bars, a percent price axis, the title `60.45% ▲ BTC.D`, the VWAP
  legend reading `not on crypto index charts` with a `1 indicator paused on crypto
  index charts` card (`Remove all` / `Show`), and the counter at `0/3`. Source:
  `src/utility/symbol-search-v2/crypto-index-search.util.ts`; the product doc is
  `docs/features/data/cryptocap-indices.md`.
- **A label change is not a symbol change.** The ticker bar updates optimistically;
  the engine reload is the real event. Always re-assert the candle predicate.
- **An empty result list is usually the symbol DIRECTORY, not the search.** The
  dialog can open, accept the fill, and still read `ALL MARKETS 0 results` with
  `Network issue. Results may be out of date. Retry`, because the exchange/coin
  directory rides the v2 websocket and the console carries
  `Failed to fetch exchanges` / `Failed to get exchange info list:
  V2 WebSocket connection timeout`. `doctor`'s `v2 gateway reachable` is a TCP
  probe of the gateway host and passes while those calls time out, so it does not
  clear this. With zero results, `sym-search` — the actual symbol switch — is
  unreachable; report it with the console signature rather than reporting the
  dialog as broken.
- **The chart-type entries DO carry accessible names, as `generic` nodes.** They
  snapshot as `generic "Hollow Candle"`, `generic "Heikin Ashi"`, `generic
  "Step Line"` and so on, so `find role button --name` misses them while the name
  is right there. Click them by their text, not by a button role.
- The pickers are hover-driven. `agent-browser` `click` does not emit the hover
  sequence, so a click-only drive can miss a peek-only state — and touch and the
  agent puppet deliberately never hover-open.
- **Picking a multi-chart grid is guest-unreachable.** The picker opens and the
  cells respond, but the selection raises a `Multi-Chart Layouts / Sign in or
  create an account` wall instead of applying —
  `promptGuestLogin(FeatureId.MULTI_CHART)` in `src/store/dialog.ts`. Only the
  picker opening is provable on the guest lane; report the grid itself as
  unreachable rather than photographing a click that did nothing.
  Two details a recipe trips on. The free multichart limit is **1 for a guest**,
  so every entry above one chart already renders `locked` before the click — but
  that is no longer absolute: under `free-tier-v2` a signed-in free account can
  reach 16. The flag reads off for a guest unless the server lists it as a
  public launch flag (`guest-launch-flags` in the Super Search guide; source,
  2026-12-28). And the 1x1 matrix
  cell (`tb-layout-matrix-cell-0-0-btn`) is the one allowed cell: from the default
  single-chart guest boot it raises **nothing at all** — no wall, no dialog,
  `guestLoginFeatureId` stays `null` — because the layout it selects is the one
  already applied. Do not use it to prove a wall; prove the wall on any multi-cell
  (`tb-layout-matrix-cell-1-1-btn`), which reliably reads `multi-chart`.
  `src/constants/authFeatures.constants.ts` is the registry of every surface that
  behaves this way — read it before mapping something as guest-reachable.
- **The guest lane exercises V2, not the legacy dialog, and no flag decides
  it.** `search-v2` graduated: `GUEST_DEFAULT_FLAGS` is `{}`, and `isSearchV2` is
  `useGroupedMode && !isMobile && !pairMode && screenerTokens === undefined &&
  !isComparisonChart` (`SymbolSelectionDialog.vue`). Proven live 2026-10-27: the
  dialog rendered 22 `search-v2-category-*` testids and **zero**
  `intent-filter-class-*` elements, so `sym-scope` is a guest-lane proof.

  **Tell the dialogs apart by testid, not by category labels.** Legacy renders
  `intent-filter-class-<id>-btn`; v2 renders `search-v2-category-<id>-btn`. Check
  which one you got before trusting either recipe, because this flag has now
  flipped twice:

  ```bash
  ./control-kiyotaka browser eval \
    "JSON.stringify({v2:document.querySelectorAll('[data-testid^=search-v2-category-]').length,legacy:document.querySelectorAll('[data-testid^=intent-filter-class-]').length})"
  ```

  The v2 category tabs are ELEVEN — `all`, `crypto`, `memecoins`, `stocks`,
  `forex`, `commodities`, `indices`, `predictions`, `cme`, `economics`,
  `options` (`CATEGORY_ORDER` in `src/constants/symbol-search-v2.constants.ts`
  plus `cme`, `economics` and `options` pushed in `CategoryStrip.vue`) — but a
  guest sees NINE — driven 2026-11-09 on `32dd0c6354`, in this order: `All,
  Equities, Futures, Crypto, Forex, Commodities, Indices, Predict, Economy`
  (`search-v2-category-cme-btn` is the tab labelled `Futures`, and it follows
  `stocks` since `2d6c7e7894`). `hip4` was removed by
  `93b3a757c0` and its typed prefix with it; `search-v2-category-hip4-btn` reads
  `0`. `memecoins` and `options` are no longer
  flag-gated: both now require a signed-in session, so their absence on a guest
  lane is correct rather than drift. v2 itself is structural, not flag-driven:
  the dialog falls back to legacy only when opened from a comparison chart, in
  pair mode, from the screener, or on mobile.
  The strip's own testid `search-v2-category-strip` appears **twice** in the DOM,
  and so does every category button — **the FIRST match is the hidden copy**
  (zero-size rect). Driven 2026-10-27: `querySelector(...).click()` on
  `search-v2-category-stocks-btn` marked the hidden twin selected and the visible
  strip stayed on `All`. The buttons are `role=tab`, labelled by their text
  (`Equities` for id `stocks`, `Predict` for `predictions`,
  `Economy` for `economics`), so drive them with
  `find role tab click --name "Equities" --exact`. A `--name` lookup with role
  `button` finds nothing. Proof: the visible `[role=tab][aria-selected=true]` and
  the rows (an `ETH` query narrowed to ETHA, ETHU, ETHE and the other ETH ETFs). V2 also carries a views
  rail, `search-v2-view-{all,us-stocks,cme,us-options,predictions}-btn`, which a
  guest can drive (`us-options` is signed-in only: on 2026-11-24 a guest, with
  `opra` on, still had no `search-v2-view-us-options-btn`). The `Hyperliquid`
  and `Tokenized stocks` rows are gone since `32dd0c6354`.

  If you do land on legacy, its ids are not its labels: the `Macro` pill is
  `intent-filter-class-economics-btn`, and `intent-filter-class-macro-btn` does
  not exist. The other seven match (`all`, `equities`, `cme`, `crypto`, `forex`,
  `commodities`, `predict`).
- v2's `ScopeChips` is not a fixed row of category buttons at all. It renders only
  the active, removable filter tokens, so there is no persistent `All` chip to
  match on.
- **`data-ghost-id` and `data-testid` are different attributes, and only one is
  broken.** A guest boot does log `[ghost-id-audit] 11 expected ghost-id(s) NOT
  registered`, so ghost-ids are not a handle — but the ticker bar carries a full,
  stable set of `data-testid`s (`tb-symbol-info-btn`, `tb-interval-pinned-1h-btn`,
  `tb-interval-chevron-btn`, `tb-chart-type-trigger-btn`, `tb-layout-trigger-btn`,
  `tb-indicators-btn`, `tb-editor-toggle-btn`, `tb-orderbook-toggle-btn`, every
  `tb-layout-entry-*`). Prefer ARIA names where they exist; reach for
  `find testid` for the controls that have none, rather than concluding there is
  no handle.
- Switching symbol on the authed lane writes to the account's autosaving
  workspace. Use a throwaway account or restore the original symbol.
- **A US stock's `Options chain` row is signed-in only (source, `9a0149e404`;
  read on `215896e614`, not driven).** Under a US stock's feeds the quick
  search lists `quick-search-v2-stock-options-<groupKey>-btn`, the full
  dialog `asset-list-stock-options-<assetId>-btn`, and the venue panel
  `venue-panel-options-head` and `venue-panel-options-row`; a click routes to
  the `OptionsChain` page (`authorized: true`). `useOptionChainEnabled` is
  `isSignedInSession()` and the rows also need the `opra` flag (which a guest
  reads on since `6b3e077975`), so the sign-in alone keeps a guest lane from
  rendering them: assert a count of `0` there rather than looking
  for a wall.
- **The ticker's 24h change now reads the gateway reference (source,
  `53d871d60a`; driven 2026-11-03).** `useMarketStatsData` takes the market
  table's `refPrice24h`, then one gateway read per market per 60 s, before the
  old candle method, so the pill should match the watchlist and search 24h
  figure. On BINANCE.F ETHUSDT it read `−0.545%` against the `Ethereum`
  search row's `↓ 0.53%` read about a minute earlier. While the tab is
  hidden the price and change slot reads `—` and the funding countdown
  stops; re-front the tab before reading it.
