# Chart boot and the data plane

Opening `/chart/` mounts the chart engine, starts the Web Worker that owns every
websocket, and draws candles for the last-used symbol. Every other proof in this
map depends on this one working, so verify it first and never assume it.
Source re-read 2026-12-29 on `origin/main` `93419404a9` (51 commits past
`51adabb614`), not driven (Aside reported a newer CLI again): a Time Price
Opportunity chart opens on its sessions (`boot-tpo-opening`); the
newest-candle button stays in reach (`boot-latest-button-reach`); the page
shown when a load gets no answer tries again by itself
(`boot-load-error-page`); the engine pin is `1329.256`.
Source re-read 2026-12-28 on `origin/main` `51adabb614` (81 commits past
`9ba696da18`), not driven (Aside reported a newer CLI again): every
desktop browser on the public site can open a day-old release
(`boot-held-version`); a hung live dial gets a backup (`boot-live-redial`);
gold, forex pairs and some indices say when they are closed
(`boot-known-hours`); the engine pin is `1329.249`.
Source re-read 2026-12-27 on `origin/main` `9ba696da18` (231 commits past
`66d0505d53`), not driven (Aside reported a newer CLI again): the page
dials `/v3` only and the `/v2` wire is gone (see Gotchas); the down page
covers the whole site (`boot-down-page`); a browser can open a day-old
release (`boot-held-version`); a retired venue reads as delisted
(`boot-retired-venue`); the engine pin is `1329.243`.
Source re-read 2026-12-26 on `origin/main` `66d0505d53` (124 commits past
`27d9246f9e`), not driven (Aside reported a newer CLI again): the footer's
sessions strip can be turned on for crypto (`boot-sessions-strip`); a phone
opens a shared layout on the chart (`boot-phone-shared-layout`); the engine
pin is `1329.231`.
Source re-read 2026-12-25 on `origin/main` `27d9246f9e` (67 commits past
`f8c62fa04d`), not driven (Aside reported a newer CLI again): the engine pin
is `1329.226`. A release can now send a returning browser its start-up files
as deltas (`835aaff818`, `e2ece1d6ea`); that has no visible handle, and no
boot recipe below changes.
Source re-read 2026-12-24 on `origin/main` `f8c62fa04d` (82 commits past
`be62323078`), not driven (Aside reported a newer CLI again): the
`Guest mode` button now shows on every signed-out lane
(`boot-guest-mode-btn`); a CME daily candle closes on settlement and the
footer has a `SET` button (`boot-settlement-close`); a number on its way
in the top bar is a soft bar (`boot-stat-wait`); a closed swap names its
reopening (`boot-swap-reopen`); the engine pin is `1329.219`.
Driven 2026-12-23 on `be62323078` (81 commits past `38b24349f1`, engine
`1329.215`), lane `18150`, a no-session lane driven with agent-browser
(Aside would not connect), backend unreachable: a cold boot drew 250
bars in 46 s, warm ones in 3 to 5 s. Seen: the date ranges and dial
(`boot-date-ranges`), the kept bar seats (`boot-bar-seats`), a wheel
over a control (`boot-wheel-card`), both axis menus
(`boot-axis-menu-held`), and `/chart/pulse` landing on `/chart/`.
Source re-read on 2026-12-22 against `origin/main` `38b24349f1` (43
commits past `bf2f6b1f7b`), not driven: Aside again reported a newer CLI.
On that tree the engine pin is `1329.213` (`5eedd0c164`, see
`dt-measure-escape` in drawing tools); the bars hold their seats on a
reload (`boot-bar-seats`); a date range lands on its newest candle
(`boot-date-ranges`); a regular-hours stock drops saved rows of other
sessions and stops at an early close (`boot-footer-session`,
`boot-nyse-holiday`); pushed chart items stay on their own market
(`boot-pushed-items`); the Wrapped share row is one button that opens a
studio (`boot-wrapped`).
Source re-read on 2026-12-21 against `origin/main` `bf2f6b1f7b` (29
commits past `05209501ae`), not driven: Aside again reported a newer CLI.
On that tree the engine pin is `1329.212` (`8d80efd68d`: the Elliott
`Degree` and the fib `Fill` switch, see drawing tools); an
extended-hours stock keeps its saved candles on screen and trusted
(`bf2f6b1f7b`, `boot-footer-session`); a date range press lights at once
and a range seen before repaints from the saved candles (`dde7698750`,
`boot-date-ranges`); Replay's hover cards read the bar's box on each
card, so they stay clear after the bar moves with its pane
(`a05e318a56`).
Source re-read on 2026-12-20 against `origin/main` `05209501ae` (20
commits past `1933c0df9f`), not driven: Aside again reported a newer CLI.
On that tree the engine pin is `1329.211` (`b35a0036e4`: the footprint's
Shift lens labels a row by its first tick, month charts place slots past
the last bar by calendar, and hover cards keep clear of the boxes the app
hands the engine, which Replay's bar now does, `05209501ae`); a held
countdown row takes no click (`boot-countdown`).
Source re-read on 2026-12-19 against `origin/main` `1933c0df9f` (111
commits past `e807755591`), not driven: Aside reported a newer CLI and the
machine load was 32.9 on 10 cores. On that tree the engine pin is
`1329.210`; the footer's calendar button is now `Date ranges` and opens the
range dial (`boot-date-ranges`); the countdown corner reads `aria-pressed`
`false` while the countdown is held and says why (`boot-countdown`); and a
watched Wrapped opens on its share card (`boot-wrapped`). This
entry was last DRIVEN on 2026-12-18 against product tree `e807755591`
(`origin/main`, 72 commits past `a3d2fa60f4`), lane `18140`, a no-session
lane through Aside's REPL with the backend unreachable (the tracked
`doctor` failed on its backend and catalog lines only): a cold boot drew
250 bars on COINBASE BTC-USD 1h in 26 s with `Indicators 0/3` and
`__BOOT_ERRORS__` `[]`, and every later boot of the night drew 251 bars
in 3 to 5 s with VWAP mounted (`Indicators 1/3`); no signup modal and no
`Guest Mode` badge; the ticker read `46,062.42 +5.24%` and `24H VOLUME
$714.61M` (spot, so no OI or funding); `/chart/wrapped` landed on the
chart (see `boot-wrapped`). Source, not driven: a reload that leaves the
main chart empty is covered, and one loading cover holds from a market
switch until a range chart is ready (`e66f716362`, `9acdc18094`); a tick
or range chart is never read as a thin market (`248f9ca14c`); on a
back-adjusted CME chart, drawings and candles follow a contract roll
(`422e50233e`, `375c47fcd2`); Symbol sync moves the other charts once the
main switch registers (`0c40959f11`); undo of a symbol change brings back
the tick or range size (`d50f8c15ee`); a pair not quoted in USD keeps its
own prices in the 24h stats (`c1d4fa90e8`); the engine pin is `1329.208`.
Before that, last DRIVEN on 2026-12-06 against product tree `f3e42e8cc2`
(`origin/main`, 475 commits past `5e29a3a700`), lane `18124`, a no-session
lane through Aside's REPL: boot drew 250 bars on COINBASE BTC-USD 1h in
6 s, then the live feed stayed silent (the price held at `48,227.9` for
the whole pass) and the connection strip went `stall` at about 15 s and
`long` at about 30 s under the grey `Connection lost. Reconnecting…`
banner (see `boot-strip`); the new stopped-live capsule did not
show, because the strip outranks it (see `boot-live-stopped`, source); the
email-card walls read the sentence-cased names (`Verify your email to
unlock Indicator editor`). Before that, last DRIVEN on 2026-12-05 against product tree `5e29a3a700`
(`origin/main`, 48 commits past `395a5ed78f`), lane `18124`, a no-session
lane driven through Aside's REPL (the gateway name resolving on the system
resolver; the tracked `doctor` failed on its catalog line only): boot drew
250 bars on COINBASE BTC-USD 1h with VWAP in about 20 s; a greyed axis
menu row shows no check (see `boot-axis-menu-held`); the top bar's
screenshot button reads `Screenshot` with a Lucide camera glyph; a
stock pane's footer took ETH (see `boot-footer-session`). Source, not driven:
the guest button now reads `Guest mode` (see `boot-guest-mode-btn`); a
pane keeps its hours choice across a visit to the other session family
(`6efae00f82`; no CME row on this seat); a tab never erases another tab's
kept pane choices (`909d7b5c46`); a live stream that stalls with its
socket open re-reads the bars it missed, capped and owing nothing across
a closure (`1e6c8a6343`, `e5e24ac222`); a trades read on a quote-only
venue fails before the wire (`0ebe0838b3`). Before that, it was last DRIVEN on 2026-12-04 against product tree `395a5ed78f`
(`origin/main`, 41 commits past `9bee4fa4a1`), lane `18120`, a no-session
lane (the gateway name NXDOMAIN on both resolvers, mapped to `10.1.1.10`;
the tracked `doctor` failed on its catalog line, PR #26's passed): boot
drew 250 bars on COINBASE BTC-USD 1h with VWAP, and a wheel over the
watermark or the pane action bar zooms the chart (see `boot-wheel-card`;
the wheel-dead probe not proved). Before that, it was last DRIVEN on 2026-12-03 against product tree `9bee4fa4a1`
(`origin/main`, 53 commits past `2c7f921bfc`), lane `18123`, a no-session
lane (the gateway name resolving on the system resolver; the tracked
`doctor` failed on its catalog line, PR #26's passed): boot drew 250 bars
on COINBASE BTC-USD 1h with VWAP; a pinned `manual` price pane refits on
the new market after a symbol switch (see `boot-scale-refit`); and
`/chart/down.html` serves the down page (see `boot-down-page`). Before
that, it was last DRIVEN on 2026-12-02 against product tree `2c7f921bfc`
(`origin/main`, 101 commits past `336a641123`), lane `18121`, a no-session
lane (the gateway name NXDOMAIN on both resolvers, the browser mapped to
`10.1.1.10`; the tracked `doctor` failed on its catalog line, PR #26's
passed): boot drew 250 bars on COINBASE BTC-USD 1h with VWAP in about 40 s;
a plain left drag up the body now pins the price scale `manual` (see
`boot-scale-held`); `/chart/handoff` with a bogus code shows `Signing you
in` and leaves for its target (see `boot-handoff`). Before that, it was
DRIVEN on 2026-12-01 against product tree `336a641123`
(`origin/main`, 32 commits past `51a3af0e08`), lane `18113`, a no-session
lane (the tracked `doctor` failed on its catalog line again; PR #26's
passed): boot drew 250 bars on COINBASE BTC-USD 1h with VWAP about 40 s
after `open`, no signup modal. A desktop page left alone for 30 s now
rests its endless decoration and wakes on the next input (see
`boot-motion-rest`). The tab drifted hidden twice more (see Gotchas).
Before that, this entry was last DRIVEN on 2026-11-30 against product tree `51a3af0e08`
(`origin/main`, 40 commits past `ae816e402e`), lane `18112`, a no-session
lane (the tracked `doctor` failed on its catalog line; PR #26's passed):
boot drew 250 bars on COINBASE BTC-USD 1h with VWAP about 45 s after
`open`, no signup modal. The closed-market note on AAPL now folds to its
glyph with a click (see `boot-closure-fold`). The tab drifted hidden
again and again; while hidden, screenshots repeated the last frame and evals saw
stale DOM (see Gotchas). Before that, this
entry was last DRIVEN on 2026-11-29 against product tree `ae816e402e`
(`origin/main`, 25 commits past `511ce25e50`), lane `18111`, a no-session
lane (the backend unreachable, the gateway name resolving on the system
resolver with no override; the tracked `doctor` failed on its catalog
line and PR #26's passed twice): boot drew 250 bars on COINBASE BTC-USD
1h with VWAP 25 s after `open`, no signup modal. The first Orderbook open
reloaded the page once (vite re-optimise), and the reload came back on
COINBASE BTC-USD 1h, not the BINANCE.F BTCUSDT 4h chart open before it.
The wheel gotcha below is new. Before that, this
entry was last DRIVEN on 2026-11-28 against product tree `511ce25e50`
(`origin/main`, 125 commits past `a79bf68710`), lane `18110`, a no-session
lane again (`dboons-nutz` NXDOMAIN, `refresh-token` `502`; the gateway name
failed the system resolver, so the browser ran with
`KIYO_BROWSER_ARGS='--host-resolver-rules=MAP
tsdb-gateway.int.ore.kiyotaka.ai 10.1.1.10'` and PR #26's `doctor` passed
twice). Boot drew 250 bars on COINBASE BTC-USD 1h within 40 s of `open`,
with VWAP (`Indicators 1/3`) and the tab named `Guest Workspace`. **The
candle countdown reads `00:01` in a bar's last second and is gone at the
close** (see `boot-countdown`). Not reached: the US100 and US500 stand-in
history (see `boot-index-stand-in`). Before that, this
entry was last DRIVEN on 2026-11-27 against product tree `a79bf68710`
(`origin/main`, 78 commits past `1d1a3e1410`), lane `18109`, a no-session
lane: the backend host `dboons-nutz` had left the tailnet (NXDOMAIN on both
resolvers, `refresh-token` answered `502`) while the gateway resolved, so
`doctor` passed only on hub PR #26's wrapper. Boot drew 250 bars on COINBASE
BTC-USD 1h 20 s after `open`, with VWAP (`Indicators 1/3`), no `Guest Mode`
badge and no signup modal. **Forex charts now carry tick volume** (see
`boot-fx-tick-volume`) and **a 1w bar opens on Monday 00:00 UTC** (see
`boot-week-monday`), and **a US stock knows NYSE holidays** (see
`boot-nyse-holiday`). Not driven: candles without WebGL, the expanded price
pane across a reload, the reload placeholders' colours and the short-cell
cards (source only). Before that, this
entry was last DRIVEN on 2026-11-26 against product tree `1d1a3e1410`
(`origin/main`, 76 commits past `ec531568de`), lane `18108`, a guest JWT
with the backend answering and the gateway reached through the
`KIYO_BROWSER_ARGS` map to `10.1.1.10` (both resolvers answered NXDOMAIN;
`doctor` passed with the map). Boot drew 250 bars on COINBASE BTC-USD 1h
25 s after `open`, with VWAP (`Indicators 1/3`), `Guest Mode` and the
signup modal. **A guest's `/v3` page now opens no `/v2` socket:** a CDP
capture of a reload over 45 s read the `/v3/` dial at 3.1 s and no `/v2/`
socket (see Gotchas). On this dev lane `kiyotaka:v3-endpoint` read `null`:
the `/v3-endpoint` discovery runs on production builds only. The slow pace
at rest is gone (`887347c37c`). Not driven: the first-frame stand-in for
a saved layout's native lines, the late-line price glide and an indicator
pane's own decimals (see `boot-axis-decimals`). Before that, this
entry was last DRIVEN on 2026-11-25 against product tree `ec531568de`
(`origin/main`, 142 commits past `8cd7ad448e`), lane `18107`, a guest JWT
with the backend answering (`doctor` passed twice in two on the tracked
wrapper). Boot drew 250 bars on COINBASE BTC-USD 1h 15 s after `open`, with
VWAP, `Guest Mode`, the signup modal and the Lite charts notice. **A guest
now rides `/v3`:** a CDP capture of a reload's socket opens read the
gateway's `/v3/` dial at 2.5 s and a `/v2/` socket at 3.6 s (see Gotchas).
Also driven: the guest limit card through its dev preview (see
`boot-guest-limit`) and INDEX DXY's price axis at two decimals at every zoom
(see `boot-axis-decimals`). The first BINANCE.F pick made vite re-optimize
a dependency and reload the page (see the README's Baseline
preconditions). Not driven: slow pace at rest (a fast headless lane never
enters it), the index day candles moving live, Solana pool candles on
`/v3`, and the engine's squeeze and flat-line fixes (`1329.98`, `1329.99`).
Before that, this entry was last DRIVEN on 2026-11-24 against product tree `8cd7ad448e`
(`origin/main`, 269 commits past `92f4a841ef`), lane `18106`, a guest JWT
with the backend answering (`doctor` passed twice in two on the tracked
wrapper). **The cold first boot was slow:** the candle predicate stayed
`0` for the whole two-minute budget, then read 250 bars on COINBASE
BTC-USD 1h with `Indicators 0/3` (VWAP not yet mounted), `Guest Mode`, the
Lite charts notice and `[refresh-token] all retries exhausted` (`timeout of
15000ms exceeded`) in the console. A warm reload drew 251 bars at 11 s and
VWAP at 15 s (`Indicators 1/3`, `__BOOT_ERRORS__` empty). So on a fresh
lane poll for longer than two minutes, or reload once before calling a boot
broken. The guest signup modal was recorded as shown during that cold boot
(the `guest-prompt` store's `modalShownThisSession` `true`, `modalSeenAtMs`
set) and did not rise on the reload: it shows once per device and day,
and a reload the same day gets the bar instead. A `Draw by holding`
tutorial sheet (`.dialog-style.dialog-overlay.backdrop-dim`) covered the
ticker bar after the reload until `Escape`. Not driven: the glides, a wake
heal, the perp ticker, and the 2026-11-24 live-feed and gateway-v3 changes
(no user surface then; guests stayed on v2 until `9d2bbbeaa0`). Before that, this
entry was last DRIVEN on 2026-11-21 against product tree `92f4a841ef` (`origin/main`, 103 commits past `7c937b0a1f`),
lane `18104`, a guest JWT with the backend answering (`doctor` passed twice in two on the
tracked wrapper). Boot drew 250 bars on COINBASE BTC-USD 1h with VWAP
(`Guest Mode`, `Indicators 1/3`, `__BOOT_ERRORS__` empty) about 25 s after
`open`, with the countdown under the price tag; the signup modal rose about
12 s later and Lite charts switched itself on (`Keep` cleared the notice).
Also driven: the hover warm's absence (see `boot-intent-warm`: `a8935a39a2`
removed it), the perp ticker on BINANCE.F BTCUSDT (`24H VOLUME $25.40B`,
`OPEN INTEREST $5.62B`, `FUNDING / COUNTDOWN -0.0043% · 03:15:39`), one
vite re-optimise reload on the first Orderbook open, and the tab drifting
hidden before most steps. Not driven: the glides, the countdown on a
delayed feed or a session day size, and a wake heal. Before that, this
entry was last DRIVEN on 2026-11-20 against product tree `7c937b0a1f`
(`origin/main`, 82 commits past `413f86e5af`), lane `18104`, a no-session
lane: Tailscale was stopped, `dboons-nutz` did not resolve and every
`/api/v1` call answered `502`, while the internal gateway was reachable.
`doctor` failed twice on the tracked wrapper (its catalog line reads a `502`
as a failure even when the backend line says unreachable) and passed twice
with the wrapper from the open hub PR #26. Boot drew 250 bars on COINBASE
BTC-USD 1h with VWAP (`Indicators 1/3`, no `Guest Mode` badge,
`__BOOT_ERRORS__` `[]`) 20 s after `open`, with the countdown under the
price tag. Also driven: the hover warm and its press join (see
`boot-intent-warm`), the `Latest` glide with Lite charts off and its cut with
Lite on (see `boot-glide`), the countdown held off on `1M` (see
`boot-countdown`), the perp ticker on BINANCE.F ETHUSDT (`1761.07 +0.37%`,
`24H VOLUME $8.07B`, `OPEN INTEREST $4.34B`, `FUNDING / COUNTDOWN +0.0030% ·
03:38:23`), and the tab drifting hidden at least seven times. Not driven:
the countdown on a delayed feed (the stocks and CME planes are unrouted
here), a wake heal, and every guest-only state. Before that, this
entry was last DRIVEN on 2026-11-19 against product tree `413f86e5af`
(`origin/main`, 184 commits past `cff04f9a01`), lane `18103`, a guest-JWT
lane with the backend answering (`doctor` passed twice in two): boot drew 250
bars on COINBASE BTC-USD 1h with VWAP (`Indicators 1/3`, `Guest Mode`) and
the candle countdown under the price tag with no stored choice (see
`boot-countdown`), the footer's `RTH` word opened its session menu on AAPL
(see `boot-footer-session`), and the tab drifted hidden once more (see
Gotchas). Before that, last DRIVEN on 2026-11-18 against product tree
`cff04f9a01` (`origin/main`, 79 commits past `60b7e6b190`), lane `18103`, a guest-JWT lane on the internal
gateway with the backend answering again (the lane's refresh-token call
`200`): boot drew 250 bars on COINBASE BTC-USD 1h with VWAP (`Indicators
1/3`, `Guest Mode`, `__BOOT_ERRORS__` `[]`), the signup modal came first and
the ink tutorial after it was closed (see Gotchas), the tab drifted hidden
once and `tab t1` brought it back, and the footer connection card read
`Connected` (see `boot-connection-card`). Before that, last DRIVEN on
2026-11-17 against product tree `60b7e6b190`
(`origin/main`, 60 commits past `6bfc742bc8`), lane `18103`, a no-session
lane on the internal gateway: the backend `dboons-nutz` did not resolve
(Tailscale stopped), so no guest token was issued, yet boot drew 250 bars
on COINBASE BTC-USD 1h with VWAP 10 s after `open`, with no `Guest Mode`
badge and no signup modal (see Gotchas and the README's Baseline
preconditions); Go to date's in-place edit, the chart zone's today and the
`Invalid date` refusal (see `boot-go-to-date`). Before that, last DRIVEN on
2026-11-16 against product tree `6bfc742bc8`
(`origin/main`, 187 commits past `c7d4eccfac`), lane `18103`, a guest-JWT
lane on the internal gateway (`tsdb-gateway.int.ore.kiyotaka.ai` resolving
to `10.1.1.10` again, no export and no resolver map): boot to 250 bars on
COINBASE BTC-USD 1h with VWAP about 10 s after `open`, the `/chart/open`
link (see `boot-open-link`) and the history-reach notice in Go to date (see
`boot-go-to-date`). The signup modal raised only after the first
paint, after a first `guest-signup-modal-close-btn` probe had found nothing,
and the ink tutorial raised later still, after a click; re-read the top
overlay before every click. Before that, last DRIVEN on 2026-11-14 against product tree `c7d4eccfac`
(`origin/main`, 62 commits past `963af59de1`), lane `18103`, a guest-JWT lane with the v2 gateway pointed at the public `wss://api.chart.ore.openmarket.xyz/v2/` (see the README's Baseline preconditions): boot to 250 bars on
COINBASE BTC-USD 1h with VWAP 10 s after `open`, the last bar's close and
volume moving between two reads 20 s apart, and the settle dim's ring on two
light loads (see `boot-settle-dim`). Before that, last DRIVEN on 2026-11-13 against product tree `963af59de1`
(`origin/main`, 87 commits past `74ccd3cdcc`), lane `18103`, a guest-JWT lane
with the gateway name mapped to `10.1.1.10` (`doctor` green with the map):
boot to 250 bars on COINBASE BTC-USD 1h with VWAP 12 s after `open`, the
settle dim on a BINANCE.F SOLUSDT pick (see `boot-settle-dim`), and the price
scale's `held` state after a right-button drag zoom (see `boot-scale-held`).
Before that, last DRIVEN on 2026-11-12 against product tree `74ccd3cdcc`
(`origin/main`, 113 commits past `c2c02b7b42`), lane `18103`, a guest-JWT lane
(`doctor` green twice, load 15 on 10 cores): boot to 250 bars on COINBASE
BTC-USD 1h with `__BOOT_ERRORS__` `[]` on a warm reopen (the cold open, while
vite was still optimizing, held one `Failed to fetch dynamically imported
module` entry), the perp live edge on BINANCE.F ETHUSDT (`24H VOLUME $6.21B`,
`OPEN INTEREST $4.74B`, `FUNDING / COUNTDOWN +0.0072% · 05:44:31`), and Go to
date with its history window (see `boot-go-to-date`). Before that, last DRIVEN on 2026-11-10 against product tree `c2c02b7b42`
(`origin/main`, 60 commits past `32dd0c6354`), lane `18103`, a guest-JWT lane
(the gateway on the system resolver, `doctor` green twice, load 8 to 12 on 10
cores): boot to 250 bars on COINBASE BTC-USD 1h within 10 s of `open`,
`Indicators 1/3`, the signup modal on top, and the Lite charts notice reading
its words; then BINANCE.F BTCUSDT, ETHUSDT and SOLUSDT at 1m (405 to 500
bars) and a navigation back from the clip page to 250 bars. Before that, last
DRIVEN on 2026-11-09 against product tree `32dd0c6354`
(`origin/main`, 60 commits past `943281a2eb`), lane `18103`, a guest-JWT lane
(the gateway on the system resolver, `doctor` green three times): boot to 250
bars on COINBASE BTC-USD 1h at 14 s cold (251 at 3.4 s on a warm reload),
`Indicators 1/3`, `__BOOT_ERRORS__` `[]`, no strip or chip. Before that, last
DRIVEN on 2026-11-08 against product tree `943281a2eb`
(`origin/main`, 59 commits past `dced88e06a`), lane `18103`, a guest-JWT lane
with the gateway name resolving through the system resolver again
(`10.1.1.10`, no browser map; `doctor` green on both runs). Proven that day:
boot to 250 candles on COINBASE BTC-USD 1h on the second poll after `open`,
with VWAP, `Vol` and `Indicators 1/3`, `__BOOT_ERRORS__` `[]`, and live
candles on DERIBIT.F ETH_USDC-PERPETUAL, AAPL and BINANCE.F BTCUSDT after
switches. Source since `dced88e06a`, not driven: the worker now pings an idle
crypto feed socket itself after 15 s (`feedIdlePing`), so a hidden tab whose
price title holds still keeps its socket instead of losing it to the feed's
60 s read deadline every few minutes, and a socket up 60 s that drops
redials within 250 to 1,500 ms (`77b44cfcc1`); a close the page makes is
echoed at once (`9ca7ecdd6c`); and a connection-stall episode reports who
ended the socket, with no new text on the strip (`5fb893d920`). Before that,
DRIVEN on 2026-11-07 against product tree `dced88e06a`
(`origin/main`, 81 commits past `8bcd72f8f5`), lane `18103`, a guest-JWT lane
with the gateway name mapped to `10.1.1.10` in the browser (both resolvers
answered NXDOMAIN). Proven that day: boot to 250 candles on COINBASE BTC-USD
1h within about 10 s of `open`, with VWAP and `Indicators 1/3`; the perp live
edge on BINANCE.F ETHUSDT (`24H VOLUME $7.97B`, `OPEN INTEREST $5.29B`,
`FUNDING / COUNTDOWN +0.0058% · 03:39:28`); the strip's `offline` and `back`,
with `back` parked while the tab was hidden (see `boot-strip`); and a Dark to
Light flip. Before that, DRIVEN on 2026-11-06 against product tree `8bcd72f8f5`
(`origin/main`, 119 commits past `87a325f4ab`), lane `18103`, a guest-JWT lane
(`gateway-v3` `false`, `us-equities-full` `true`) with the gateway name mapped
to `10.1.1.10` in the browser (both resolvers answered NXDOMAIN; see the
README). Proven that day: boot to 250 candles on COINBASE BTC-USD 1h within
about 10 s of `open`, with VWAP on the chart; the strip's `offline` and `back`
under the new waits; and the new service notices from an injected notice
(see `boot-strip` and `boot-notices`). Before that, DRIVEN on 2026-11-05 against product tree `87a325f4ab`
(`origin/main`, 123 commits past `8436920004`), lane `18103`, a guest-JWT lane
(`feature-flags` `gateway-v3` read `false`). Proven that day: boot to 250
candles on COINBASE BTC-USD 1h (`window.__BOOT_ERRORS__` `[]`, metadata
`Main, Vol`, `Indicators 0/3`: the VWAP the 2026-11-04 boot drew within 10 s
was missing at first candles and through the first indicator drives, and was
on the chart after a symbol undo and on every reload after it; whether it is a
late guest default or came back with the undo was not traced), the new desktop connection strip through the
browser's offline switch (`offline`, then `back`, then gone; no
`connection-status-chip`), the strip's `long` state with its Reload button when
the gateway name dropped off the system resolver at about 20:33 UTC, and the
perp live edge on BINANCE.F ETHUSDT (`2,417.84 +5.66%`, `24H VOLUME $12.92B`,
`OPEN INTEREST $5.75B`, `FUNDING / COUNTDOWN +0.0055% · 03:16:35`) after a
relaunch with the resolver map. Not driven that day: the wake heal, the ring
dump and the left-pan floor. Before that, DRIVEN on 2026-11-04 against product tree `8436920004`
(`origin/main`, 80 commits past `215896e614`), lane `18103`, a guest-JWT lane
with the gateway name resolving through the system resolver all pass (load 3
at the start, 13 at `doctor`). Proven that day: boot to 250 candles on
COINBASE BTC-USD 1h with VWAP in about 10 s (`activeInterval` `1h`,
`window.__BOOT_ERRORS__` `[]`, no `connection-status-chip`, `Indicators 1/3`)
and the perp live edge on BINANCE.F ETHUSDT (`2289.72 +1.71%`, `24H VOLUME
$5.57B`, `OPEN INTEREST $5.44B`, `FUNDING / COUNTDOWN +0.0100% · 03:14:32`).
Not driven that day: the wake heal, the ring dump and the left-pan floor.
Before that, DRIVEN on 2026-11-03 against product tree `215896e614`
(`origin/main`, 131 commits past `a4488341f6`), lane `18103`, a guest lane
carrying a guest JWT (`jwtStore.isGuest` true), with the browser launched
with a `--host-resolver-rules` map for the gateway name (see Gotchas). Proven
that day: boot to 250 candles on COINBASE BTC-USD 1h with VWAP
(`activeInterval` `1h`, `window.__BOOT_ERRORS__` `[]`, `#skeleton-loader`
gone, no `connection-status-chip`, `Indicators 1/3`) and the perp live edge on
BINANCE.F ETHUSDT (`2252.19 −0.545%`, `24H VOLUME $7.62B`, `OPEN INTEREST
$5.27B`, `FUNDING +0.0033%`). Not driven that day: the wake heal, the ring
dump and the left-pan floor. Before that, DRIVEN on 2026-11-02 against product
tree `a4488341f6` (`origin/main`), lane `18103`, a guest lane with the
operator's `.env.local` linked in and no JWT, on a quiet machine (load 2 to 5 on 10 cores; `pnpm
install --frozen-lockfile` in the fresh worktree took 8 s from the shared
store, the lane answered `up` at once and drew 250 candles in 12 s). Proven:
boot to 250 candles on COINBASE BTC-USD 1h with VWAP (`#skeleton-loader` up
before the candles and gone with them, no `chart-loading-overlay`,
`window.__BOOT_ERRORS__` `[]`, `__kiyoBuildId` `local-…`, a 79-line console
with zero worker-death matches), the spot live edge (`24H VOLUME $190.53M`,
no OI), the perp live edge on BINANCE.F ETHUSDT (`OPEN INTEREST $5.36B`,
`FUNDING / COUNTDOWN +0.0017% · 02:45:36`), the ring after boot
(`v2-socket-route` twice with `route: other, reason: custom, host:
tsdb-gateway.int.ore.kiyotaka.ai`, `ohlcv-cache-read` 3,
`main-cache-painted-marked` 1, no `main-fetch-reserve-*`), no
`connection-status-chip` on the healthy lane, and **the wake heal** on
BINANCE.F SOLUSDT 1m from a 392 s visibility override (5 synthesized blank
slots to 0, the full chain through `main-heal-commit`; see Driving the wake
heal, including the recipe artifact it exposed). Not driven: the left-pan
floor, the Reconnect button (it renders only on a degraded socket), a real
sleep and the process-suspend lane. Earlier, 2026-11-01 on `120d5d5d32`
(`origin/main`, lane `18103`, no JWT, load 3 on 10 cores). Proven: boot to 250
candles on COINBASE BTC-USD 1h with VWAP, `#skeleton-loader` gone and no
`chart-loading-overlay` once candles existed, `window.__BOOT_ERRORS__` `[]`, a
worker console with zero death matches, the spot live edge (`24H VOLUME
$201.58M`, no OI) and the perp live edge on BINANCE.F ETHUSDT (`OPEN INTEREST
$5.31B`, `FUNDING / COUNTDOWN -0.0104% · 02:41:46`). NOT driven this pass: the
wake heal, because the v2 gateway name stopped resolving on the machine at
about 21:55 UTC, before the heal's turn (see Gotchas); the heal's last proof
is 2026-10-29. Earlier, 2026-10-29 on `78ec9625d9` (`origin/main`, lane
`18103`, no JWT): boot to 250 candles on COINBASE BTC-USD 1h with
VWAP, a worker console with zero worker-death matches, the spot live edge, the
perp live edge on BINANCE.F ETHUSDT (`24H VOLUME $6.27B`, `OPEN INTEREST
$5.65B`, `FUNDING +0.0100%`), and the lone-bar wake heal from a 405 s visibility
override on BINANCE.F SOLUSDT 1m: 5 synthesized blank slots at the wake, 0 after
it. Earlier: the same heal on 2026-10-28 on `29c9cda0a2` (COINBASE BTC-USD, 414
s). NOT driven: the process-suspend lane and a real machine sleep.

## Sub-features

- `boot-wheel-card` a wheel over a chart cell's card zooms the chart
  (`08f4371f40`), and a dead wheel streak is reported (`05453e01c6`).
- `boot-mount` the engine mounts and the ticker bar renders.
- `boot-candles` candles reach the engine and draw.
- `boot-live` the live edge updates (price, 24h volume, open interest, funding).
- `boot-live-stopped` a desktop chart whose live prices have stopped while
  its socket stays open greys out over 2 s, and `live-stopped-capsule`
  (`role=status`) says `Your connection dropped` / `Reconnecting…`; a cell
  carries `.tc-container.live-stopped`, and every shown cell stopped sets
  `.main-chart[data-live-stopped="all"]`. Hidden during replay, a broker
  feed, a hidden page, offline, or while the connection strip or save
  capsule shows. Flag `live-stopped-sign`, on unless minted off
  (`b70a161c1e`, source).
- `boot-worker` the worker is alive, so websockets can open at all.
- `boot-strip` on desktop, a degraded or lost connection raises one yellow
  strip above the ticker bar that says what is wrong and when it is back.
- `boot-connection-card` the footer's connection button opens a card that
  says in words whether orders and prices arrive on time, slow or offline.
- `boot-countdown` a chart with no stored choice shows the candle countdown
  under the last price; a chart where it was switched off stays off, and a
  calendar interval shows none. It reads `00:01` through a bar's last
  second and disappears at the close, never `00:00` (`67ecabd28f`). Since
  `0998786c45` (engine `1329.190`) a shut market prints its status word in
  that place instead: `Closed`, `Pre-market`, `After-hours` or
  `Overnight`, the same word that leads `market-closure-note`. It shows
  only with the countdown and Market status both on and the newest bar
  stale, never on a range or tick chart. It is drawn on the canvas, so the
  proof is a crop of the price axis. Guest recipe: AAPL on a weekend, 1h,
  expect `Closed` under the last price. Source only (2026-12-16,
  `435636987f`; `src/components/chart/MarketClosureNote.vue`).
- `boot-bar-seats` (`7cf8c603d2`, `435b390d63`) a reload draws the top bar's
  and footer's late buttons in the first frame as stand-ins, so no button
  moves when the real one lands. A stand-in has the real testid plus
  `data-bar-seat-held`, and a press on it is replayed once the real button
  lands, if that takes under 5 s. The seats are kept in
  `localStorage['kiyo.barSeats.v1']`. **Wait until no
  `[data-bar-seat-held]` is left before reading a bar button's state.**
  Partly driven 2026-12-23: the key held `nav-products`, `ticker-price`,
  `footer-bar`, `footer-chat` and `footer-date-ranges`, and no held seat
  was left after a reload; first-frame positions were not compared
  (`src/utility/boot/bar-seat.util.ts`). Guest recipe: load, reload at the
  same width, and compare the x of `nav-products-door` and
  `footer-date-range-btn` in the first frame and after the candles.
- `boot-pushed-items` (`2288584ac9`) an item an agent or `om` pushes (a
  backtest, metric or levels series, a drawings card, a price ladder) draws
  only on its own `EXCHANGE:SYMBOL`; one with no market stamp is not drawn.
  Removing a pushed backtest (`strategy-source-tab-remove-<index>`,
  `strategy-strip-remove-all-menu-item`) survives a reload; when the server
  clear fails the toast says `Removed from this chart only. It may come
  back when the agent sends it again.` Source only (2026-12-22,
  `38b24349f1`); needs a push to the lane's session.
- `boot-tape-reload` (`1a2ea8cba7`) a stock listing on Trades starts on the
  tape at a reload, with no `Loading chart` wipe about 2 s in
  (`stock-feed-chip`). Source only (2026-12-22, `38b24349f1`); the old
  fault showed only on a built site, so a dev lane cannot prove the fix.
- `boot-shared-capsule` (`85999a0769`, no flag) on a desktop, someone
  else's chart says so in a capsule over the top of the chart that takes no
  row (`shared-chart-capsule`, `role=status`): `Shared chart` (or `@<name>'s
  chart` when the API names the owner), what the viewer's plan locks, `your
  changes are not saved`, then `Share` (`shared-chart-capsule-share-btn`)
  and `Save a copy` (`shared-chart-capsule-save-copy-btn`). Since
  `a9d04d20f7` an X (`shared-chart-capsule-close-btn`) closes it for that
  chart until the page reloads; another shared chart still shows its own.
  It stands down
  while the save, broker quote or stopped-prices capsule shows, and full
  chart mode hides it. A phone keeps the strip
  (`tier-clamp-banner-save-copy-btn`) with no Share. A guest can reach it, but needs the address of a
  workspace someone else shared. Source only (2026-12-16, `435636987f`;
  `src/components/banners/SharedChartCapsule.vue`, product doc
  `docs/features/account/tier-clamp.md`).
- `boot-session-notice` when real-time data moves to another device, the
  notice over the pane (`cme-pane-handoff`, `cme-pane-handoff-resume-btn`
  `Resume here`), or a dialog when no chart of that market is on screen
  (`cme-handoff-resume-btn`, `cme-handoff-dismiss-btn`), picks its words by
  market and by what is proven (`7d6be16512`, `09bedb2ae2`): only after a
  real-time frame does it say `Real-time CME is active on another device`
  (or `Real-time OPRA …`, `Real-time US stocks data …`) with the
  exchange's licensing terms; otherwise `CME data is active on another
  device` and `Your plan covers CME data on one device at a time.` The
  underlined term (`gate-rule-term`) opens `gate-rule-card`, which has a
  link to the exchange's document only in the real-time case. Source only
  (2026-12-16, `435636987f`; `src/composables/cme/useCmeSessionHandoff.ts`);
  it needs one account with that data on two devices.
- `boot-index-stand-in` US100 and US500 on the index venue draw older
  candles than the vendor's 2026-09-24 intraday start, built from their
  Hyperliquid perpetuals (`xyz:XYZ100` from trade date 2025-12-03,
  `xyz:SP500` from 2026-03-20), for everyone, a guest included
  (`61cd4089d2`, `c4b7be56ae`; `index-stand-in` is a kill switch that reads
  on unless minted off).
- `boot-footer-session` on a market with extended hours, the footer's `RTH` /
  `ETH` word opens a menu of both sessions with their hours. A pane keeps
  its choice per session family: a stock left on ETH is still ETH after a
  CME future and back (`6efae00f82`). Since `df2f515abb` US stocks trade
  23/5 (Sunday 21:00 to Friday 20:00 New York, paused 20:00 to 21:00): a
  stock's ETH row reads `ETH · 21:00 to 20:00 New York`, its tooltip says
  Extended adds the overnight session from 21:00 the evening before, the
  market status shows `Overnight` from 21:00 to 04:00, and a wrun night
  bar carries session code 4 with its trade date (`24d26cd99e`). Source,
  2026-12-08 on `5affe8a380`; the driven 2026-11-19 caption below is the
  old `04:00 to 20:00`.
  Since `1b8df52a32` an extended-hours stock on **Price only** (the
  POLYGON feed) draws its 45m, 2h, 4h, 6h, 8h and 12h bars on the
  gateway's 04:00 New York grid (Trades-feed bars keep UTC boundaries),
  and `bb12009d56` drops the cached candles once for that move. Since
  `bf2f6b1f7b` an extended-hours stock's saved candles stay on screen and
  count as proven on a reload or an interval switch, so they paint with
  no gap and no blank loader (source only, 2026-12-21; recipe: AAPL on
  ETH, wait for candles, reload). Since
  `f77b726b42` a regular-hours stock drops saved rows its own session never
  returned (after-hours rows on an early-close day), so a reload does not
  paint them (source only, 2026-12-22; it needs such a day in the cache).
  Since
  `4dcc1bdc1d` an RTH/ETH switch on a count market (stocks, forex) keeps
  both edges of the view in time; the candle count changes with it.
  Since `3eb970c8b4` and `b37473a166` a scrolled-back view also holds
  through every piece of the reload on a future (`ES1!` 5m; source,
  2026-12-17).
  Source only (2026-12-15, `5bb4b10984`). Recipe: guest on AAPL 4h Price
  only with ETH, read the first bar's open time in New York (04:00, 08:00,
  …), then flip RTH and compare the first and last visible bar times.
- `boot-settlement-close` (`21ad123169`, no flag) on a CME Group chart at
  1D and longer, a finished candle closes on the exchange's official
  settlement price by default. The footer's `SET`
  (`footer-settlement-close-toggle-btn`, `aria-pressed`) switches to the
  last trade and back; it is absent below 1D and on other venues. The same
  choice is `Settlement as close` in Chart settings
  (`chart-data-settings-settlement-close-toggle`) and in Super Search
  (`settlement`, `daily close`). It is saved with the chart's style and
  undoes. In replay a press toasts `The daily close can’t be changed during
  replay. Exit replay first.` Source only (2026-12-24;
  `src/components/footer/FooterChartSessionFace.vue`,
  `packages/wrun-chart-host/src/utility/chart/settlement-close.leaf.ts`).
  Recipe: `ES1!` at 1D, read a finished candle's close, press `SET`, expect
  the close to change; switch to 1h, expect no `SET`.
- `boot-footer-open-space` (`0eb6a77d3a`) while the footer's row fits, the
  chart's own words (`B-ADJ`, then `RTH` or `ETH`, then `SET`) stand first in
  the right group, in the bar's open space, so a market change moves no
  other button; when the row has to scroll they return to the right of the
  clock. Source only (2026-12-24, `src/components/footer/Footer.vue`).
  Guest recipe: AAPL, then BTC-USD, and expect the clock and the buttons
  after it to stay put.
- `boot-stat-wait` (`e52405104f`, `8ce66b4624`) the top bar starts from the
  last price and change the device saw for that market, dimmed at once. A
  number never seen there is a soft bar in its own space
  (`tb-ms-wait-price`; the volume cell is `tb-ms-volume`), then the number,
  or `—` after about 10 s. Source only (2026-12-24,
  `src/components/TickerBar/TBMarketStats.vue`). Guest recipe: visit two
  markets, go back to the first, and expect its old price dimmed, not `—`.
- `boot-swap-reopen` (`0027e1963e`) a closed Variational swap's `Closed`
  note also says `Reopens <time>` from the venue's own trading sessions; a
  reopening the app can only estimate is not named. Source only
  (2026-12-24, `src/utility/chart/market-status.util.ts`). Recipe: a swap
  on a stock index or gold while its market is shut.
- `boot-zoom-kept` (`31e93367c6`, `d55e0775cc`) a chart keeps its number of
  candles on screen while history is still loading, and through a coin
  change followed at once by an interval change. Source only (2026-12-24).
  Guest recipe: zoom, pick another coin, change the interval before the
  first candles land, and compare the `metadata[0].viewport` span.
- `boot-line-cursor-dot` (`9404c0acf7`) on a line plot, Chart settings'
  Appearance page has `Dot follows crosshair` under the line width
  (`chart-style-line-cursor-dot`, on by default); off, no dot follows the
  pointer. Super Search finds it as `dot follows mouse`. Source only
  (2026-12-24, `src/components/dialogs/MainChartSettingsComponent.vue`).
  Guest recipe: chart type Line, move the pointer, switch it off, and take
  a frame of each.
- `boot-axis-menu-held` a row the price or time axis menu greys out shows
  no check mark, whatever its saved setting (`76e87ad4f6`).
- `boot-guest-mode-btn` a guest-token session shows `Guest mode` as plain
  text at the top right (no pill, border or user icon); a press opens
  sign-in (`784f86a727`). Since `31d378fdfb` it shows whenever no account is
  signed in, a no-session lane and a lane with its backend down included
  (`!isSignedInSession()`; source, 2026-12-24). Before that commit a
  no-session lane showed no such button, so its absence in an older entry
  tells you the lane had no guest token; its presence no longer tells you
  which kind of lane you are on.
- `boot-notices` an admin's service notice shows as a banner over the chart,
  closes into a top-bar pill that opens the status list, and says when it is
  back to normal.
- `boot-go-to-date` the footer's Go to date moves the chart to a past window,
  and that window keeps the live price off the tab title and the price axis;
  a date past the interval's reach keeps the dialog open and says how far
  back that interval goes; an impossible date keeps it open with `Invalid
  date`.
  Since `e4593c3e05` a jump to a date already loaded centres the view on
  that bar on US stocks, forex, DEX pools and CFD brokers, where it showed
  the oldest loaded bars. Guest recipe: NVDA 1d, Go to date to a
  day already loaded, `Apply`, expect that day mid-screen. Source only
  (2026-12-17, `a3d2fa60f4`). Since `9c5f94aba1` the footer button that
  opened the dialog opens the range dial instead; Go to date is the dial's
  last row, and the `history` key and the palette row still open it
  directly (see `boot-date-ranges`).
- `boot-date-ranges` (`9c5f94aba1`, `4a47c81eef`, no flag) starred date
  ranges sit as buttons left of the footer's calendar button; one press
  shows that span on the active chart, on the interval the range prefers
  (1D 1m, 5D 5m, 1M 30m, 3M 1h, 6M 2h, YTD and 1Y 1d, 5Y 1w, All 1M) or
  a coarser one when the pane's caps refuse it
  (`DATE_RANGE_PREFERRED_INTERVAL`). The calendar button (`footer-go-to-date-btn`,
  now labelled `Date ranges`, `aria-haspopup="dialog"`) opens the dial
  (`footer-date-range-dial`, aria-label `Date range`), which lists the
  nine ranges (`footer-date-range-dial-pick-btn`), a star per range
  (`footer-date-range-dial-star-btn`, `Keep in the bottom bar` or `Remove
  from the bottom bar`) and a Go to date row
  (`footer-date-range-dial-go-to-date-btn`), and takes the keyboard focus
  once placed. A shortcut is `footer-date-range-btn` with `data-range`
  (`1D`, `1M`, `1Y` by default) and `aria-pressed`; its title is the
  sentence (`Last month on 30m candles`) or `Date ranges are not available
  on this chart` on built-bar charts, replay and window cells. A pan
  clears the lit range. A guest's star press raises the sign-up wall.
  Super Search rows `dateRange:<id>` (`Date range 1M`; `range`, `date
  range`, `zoom`). Source `src/components/footer/FooterDateRangeShortcuts.vue`,
  `src/components/footer/FooterDateRangeDial.vue`,
  `src/composables/chart/useDateRanges.ts`,
  `src/utility/chart/date-range.util.ts`. Guest recipe: wait for candles,
  press `footer-date-range-btn[data-range="1M"]`, expect the interval
  button on 30m or coarser, the shortcut `aria-pressed` `true` and about a month in
  view; press `footer-go-to-date-btn`, pick `5D`, press Escape. Live
  verification pending (source only, 2026-12-19, `1933c0df9f`). Since
  `dde7698750` a press lights its shortcut (`aria-pressed` `true`) at
  once, before anything loads, and it stays lit until another pick or the
  person's own move; a range the pane loaded before repaints from the
  saved candles with no loader, while a range's first press waits for the
  data (source only, 2026-12-21; recipe: press `1M`, read `aria-pressed`
  at once, press `1Y`, then `1M` again and expect no loader). Since
  `553d1209ff` a range lands with its newest candle at the right margin,
  on a closed market too, and does not slide afterwards. An older saved
  copy also paints at once: more than 3 candles behind, it is dimmed
  (`cached-paint-veil`) with the `Updating` chip
  (`cached-paint-updating-chip`). A copy too far behind (a third of the
  range's slots, 83 candles at most) waits under the loader like a first
  press. Source only (2026-12-22, `38b24349f1`); guest recipe: AAPL on a
  weekend, press `1M`, `1Y`, then `1M`, and expect the last candle at the
  right margin with no slide.
  **Since `7290859ff1` a range draws at most 450 candles**
  (`DATE_RANGE_MAX_CANDLES`), so it takes the first coarser interval
  that fits instead of the preferred one above. Driven 2026-12-23 on
  COINBASE BTC-USD: `1D` landed on 5m, `1M` on 4h, `1Y` on 1d,
  `aria-pressed` followed each press, and the dial listed nine ranges
  with stars and `Go to date`. By source only: the next market or
  interval switch gives the earlier zoom back, `1D` on extended hours is
  at most one trading day (`7d5205f8d6`), and a range pressed on its own
  interval paints from the saved candles (`463292dc73`).
- `boot-wrapped` (`a83c4345a8`, dark behind `charts-wrapped`, never a
  guest) Charts Wrapped 2026: a signed-in account whose year report exists
  gets a banner over the chart (`wrapped-banner`, `Your 2026 Wrapped is
  here`, `wrapped-banner-watch`, `wrapped-banner-close`). Once it is
  closed on this device or the story was watched, the desktop footer's
  `Wrapped` (`footer-wrapped-btn`) takes its place; both stop on
  2027-01-31. Two more doors need only the flag and the report: the
  account menu's card (`profile-wrapped-hero`, also on a phone) and Super
  Search `Your 2026 Wrapped` (`open-wrapped`; `wrapped`, `recap`, `year in
  review`). Since `820006d325` every door plays the story over the page
  the person is on, over a still of the chart, and the address does not
  change; there is no Wrapped page and no `wrapped-page`. `/wrapped` stays
  as a link: it draws nothing, asks for the story while the flag reads on,
  and always lands on the chart (a guest, the flag off or no report: the
  chart with nothing open). Browser Back while the story is up closes it.
  Nothing that opens by itself (a banner, a dialog, the weekly question)
  shows over the story (`909ec32636`). The story (`wrapped-story`, a
  dialog) has up to 13 cards: opener, you showed up,
  class of, your day, first market, you were there, top five, indicators,
  interval, alerts, badges, hours and share; a card with nothing to say is
  skipped. A press on the left third goes back and elsewhere forward,
  ArrowLeft and ArrowRight move, a held press, Space or `wrapped-pause`
  pauses, and Escape or `wrapped-close` closes it over the same page. The
  alerts card counts how many times the account's alerts fired
  (`wrapped-alerts-fired`, `d0a3b2f2aa`), and every market form gets a
  logo, on the shared card too. The last card is a
  booster pack (`wrapped-pack`, `Swipe across or tap to rip it open`),
  then `Tap to reveal`, then one `Share` button (`wrapped-share` in
  `wrapped-share-actions`). Since `e7fc0c4fe6` it opens the share studio
  (`wrapped-share-studio`, `Share your Wrapped`; a sheet below 600 px): the
  picture (`wrapped-studio-page-<card|hours|market|most-charted>`, only
  those the report earns), the size
  (`wrapped-studio-size-<story|square|wide>`), four colors, `Show my
  handle` and `Show my ranks` over `wrapped-studio-preview`, then
  `wrapped-studio-link` with `wrapped-studio-copy-link`,
  `wrapped-studio-share` (only where the browser shares files),
  `wrapped-studio-x`, `wrapped-studio-board` (with the Board on),
  `wrapped-studio-save` and `wrapped-studio-copy-image`. The old
  X and Board buttons and the share menu are gone from the card.
  **A person has one link, `share.openmarket.xyz/w/<id>`, painted on the
  server from the chosen picture (`fe551cda80`), so a check stops before
  Copy link, Share, X and Board, which save or publish it.** The studio is
  source only (2026-12-22, `38b24349f1`;
  `src/components/wrapped/WrappedShareStudio.vue`). The share carousel
  (`wrapped-share-carousel`, `wrapped-share-page`, `wrapped-share-dots`)
  shows more of the next page, and a press on a peeking page
  (`wrapped-share-peek`, `Show {page}`) pages to it (`5c495092a7`,
  `30e8f6016d`). Since `5a2b102121` an account that reached the last card
  on this device opens every door on the share card, pack open and bars
  full (`kiyo.wrapped2026.watched.<user id>`), with a round `Rewind`
  plate (`wrapped-rewind`) that replays from card 1. A long name or
  ticker shrinks to fit on one line (`835813c140`). Recipe: signed in on a dev build with
  `{"charts-wrapped":true}` in `kiyo.flag-overrides` and an account with a
  report, clear `kiyo.wrapped2026.banner.<user id>` and
  `kiyo.wrapped2026.watched.<user id>`, reload, press
  `wrapped-banner-watch`, walk to the last card with ArrowRight, close,
  and expect `footer-wrapped-btn` with no banner, the address unchanged
  throughout; press `footer-wrapped-btn` and expect the share card with
  `wrapped-rewind`, then press it and expect card 1 (source only,
  2026-12-19, `1933c0df9f`). A guest proves only that `/chart/wrapped` lands on the
  chart: driven 2026-12-18 on `e807755591`, a no-session lane, it
  redirected to `/chart/` with no `wrapped-story`, no `wrapped-banner` and
  no `wrapped-page`. The signed-in story is source only (2026-12-18,
  `e807755591`; `src/components/wrapped/WrappedStoryHost.vue`,
  `src/utility/wrapped/wrapped-doors.util.ts`,
  `src/utility/wrapped/wrapped-cards.util.ts`, product doc
  `docs/features/ui/charts-wrapped.md`).
- `boot-live-dot` (`6ce116b34c`, engine `1329.203`) the dot at the live
  price is smaller, beats once per trade and rests on a quiet market.
  Source only (2026-12-17, `a3d2fa60f4`); the proof is two frames of a
  busy market.
- `boot-open-link` the chat app's link `/chart/open?symbol=…&interval=…`
  lands on the chart at that market and interval.
- `boot-settle-dim` after a pick, a pane whose indicators are still loading
  400 ms after its first candles shows a thin load line along the top of the
  plot until they have drawn; the plot greys only while the pane is held.
- `boot-scale-held` a zoom gesture pauses the price scale's auto fit, the `A`
  says so, and one click fits the axis again. Since `42d124e9aa` a body drag
  (vertical or right-button) pins the scale `manual` instead.
- `boot-scale-refit` a symbol or interval switch refits a pinned `manual`
  price pane on the first rows of the new market and keeps it `manual`,
  whatever identity those rows load under (a US stock's tape, a broker
  session, the index stand-in); an empty reply does not spend the refit,
  and a price-axis drag, wheel or pinch cancels it (`88e0568593`).
- `boot-down-page` the page Cloudflare serves when any page of the site
  answers 502 or higher, or a `/chart` page any 5xx (the scope is from
  `docs/features/ui/down-page.md`; the rule lives in Cloudflare):
  `public/down.html`, self-contained, checking again at about 15 s, 30 s and
  then every 60 s and reloading the same address on any answer that is not a
  5xx and not itself (`b797934290`). Since `6119c4a7f2` it is a still notice
  with no mascot scene. Nothing in the app links to it.
- `boot-handoff` the phone app's sign-in link,
  `/chart/handoff#c=<code>&to=<target>`, shows `Signing you in`, strips the
  fragment from the address bar and `history.state`, redeems the code with
  auth-service (retrying a 404 within a 4 s deadline) unless an account is
  already signed in, and always leaves with `location.replace` to the
  target; a target that is not a same-site path or the registry host falls
  back to `/chart` (`432323b6c3`).
- `boot-intent-warm` REMOVED by `a8935a39a2`: a market loads only when it
  is opened. Resting the pointer on a market row (the symbol dialog, Super
  Search, a watchlist row) no longer loads its candles ahead of the click
  (it did from `de79b1d733` to `7c937b0a1f`).
- `boot-glide` `Latest` and `Reset view` slide to a near target and cut to a
  far one; a person's own pick of Auto eases the price range back
  (`0cb582eb9f`, `02de83a38a`).
- `wake-heal` after a hidden or sleeping stretch, the wake backfills every blank
  slot the outage left, including slots before lone bars a trickling feed drew.
- `boot-guest-limit` a network that started too many guest sessions in the
  last hour first gets a quiet human check, then a `One quick check` card
  with a Turnstile box, then a `Guest limit` card that counts down and loads
  the chart by itself, with `Sign in` to skip the wait.
- `boot-first-frame` a saved layout's native lines (VWAP, MA Ribbon) and
  package child panes hold a stand-in picture on the first frame, so the
  price range does not jump when VWAP lands, and the price fit glides when a
  late line lands (`1a07d5df8a`, `38f7e54b74`; source, not driven: a warm
  reload after a first boot, compared against `__disableKiyoNativeStandIn()`
  from `src/utility/chart/native-standin.leaf.ts`).
- `boot-axis-decimals` a quoted market (a US stock, a forex pair, a metal, a
  commodity, an index, an option) prints its own convention's decimals on
  the price axis at every zoom; crypto keeps the zoom's step.
- `boot-fx-tick-volume` a forex chart (FX_OTC) shows a `Tick vol` pane: the
  number of price quotes in each bar, never traded size, wherever the gateway
  serves the count; VWAP and other volume readers then accept the chart
  (`043312f956`, kill switch `fx-tick-volume`, on unless minted off).
  Since `d00841e0a6` the browser draws forex and CFD candles exactly as
  the server stores them; it no longer trims a bad print at the daily
  rollover, so a spike there is a data fault, not a drawing one (source,
  2026-12-17).
- `boot-week-monday` every 1w bar opens on Monday 00:00 UTC, the forming bar
  included (`0dabf0e89c`; before, week bars opened on Thursdays).
- `boot-nyse-holiday` a US stock's status is closed all day on an NYSE
  holiday and names the next real open; an early close ends at 13:00 ET
  (`1904e61078`). Since `d8d7169d67` a regular-hours stock chart also stops
  its live candles, CVD and Volume Delta at that early close (source only,
  2026-12-22; needs an early-close day after 13:00 New York).
- `boot-no-webgl` a browser that gives no WebGL still draws the candle bodies
  (`e5e707c109`, engine `1329.106`; source, not driven: needs a browser
  launched without WebGL).
- `boot-pane-expanded` a double-clicked (expanded) price pane stays expanded
  across a tab switch, a reload and a market switch (`5b43233522`; source,
  not driven). Since `13e8b82c89` a reload with an indicator pane
  expanded no longer draws the market name row over it
  (`src/utility/chart/pane-maximize.util.ts`), and since engine
  `1329.163` an expanded indicator pane draws its series under the GPU
  drawer (source, 2026-12-09).
- `boot-motion-rest` 30 s after the last input a desktop page enters motion
  rest and holds its endless CSS animations, and any click, key or pointer
  input ends it; agent runs, collab and voice control hold it awake
  (`336a641123`). The same commit stills decoration for good: the footer
  Streams bars, the live-mark dots of Events, Earnings, Objects Sources, the tape pace and the
  Strategy Tester end point, and the ticker bar's price and day change
  now write in place with no roll (the phone layout still rolls); the
  watchlist price flash ends in one step (source for those).
- `boot-history-window` a background history page that lands after a small
  drag recomputes the candle window at once, so candles, script lines and
  the high and low labels no longer vanish for up to 2.5 s (`58b65e37a4`,
  ring `leftPrependFill`); on a session market a cached paint mounts back
  to the oldest drawing anchor, so drawings paint with the candles after a
  timeframe round trip (`b88ed5cd45`, `perf:rollup.drawingsFirstPage`).
  Source only (2026-12-08); proof is a frame-by-frame or perf-sentinel
  read.
- `boot-stored-edit-conflict` signed in, a layout edit kept on this device
  from a last visit that the server can no longer take shows the conflict
  bar (`workspace-save-banner`, `This workspace changed elsewhere.`, Save
  anyway or `workspace-save-banner-reload-btn`) instead of dropping it;
  dismissing asks again at the next boot (`6a3d5d5fa1`, `1534db6583`). A
  settings save that meets a 5xx or no network is kept and sent again with
  the newest value; after three tries one toast reads `Your change is not
  saved yet. We keep trying.` with Retry (`7f618e53f6`, `149374b07b`), and
  my-theme saves survive another device's write (`decb249960`,
  `a74f390e3c`). Source only (2026-12-08): a guest has no server layout.
- `boot-extended-label-seed` on a US stock's regular-session chart opened
  in pre-market or after hours, the `Pre` or `After` price line shows the
  same price as the watchlist row's second line. Since `0d95ccc187` one
  writer (`src/services/extended-hours-tag.service.ts`) reads the market
  table's row price for any regular-session US stock view with no formula
  and no replay: it writes in the pre and after phases, clears in the
  regular session, and holds its last value at night, on a weekend or
  with no price. The tape seed (`6b1fd0c349`, `059d755b43`,
  `extended-hours-label-seed.util.ts`) is deleted. The price scale
  menu's `Pre/post market price label` row (`labels-pre-post-market`) is
  enabled only on NYSE, NASDAQ and CBOE venues
  (`src/composables/chart/usePriceAxisSettings.ts`). Source only
  (2026-12-10, `bf129a8550`); it needs New York extended hours. Check:
  the tag's value equals the watchlist row's second line.
- `boot-late-tick-close` (`6879b49183`) a late, out-of-order quote no
  longer flips a forming candle's close; its high, low and volume still
  apply. It covers panes the OpenMarket feed writes; broker-session panes
  and formula charts keep arrival order
  (`src/utility/chart/live-tick-order.util.ts`). Source only (2026-12-10);
  a late copy is rare, so prove it with a perf-sentinel scenario through
  `verify-chart-fix`, not by hand.
- `boot-history-buckets` (`50a0de5e4c`, `b1eee3fc80`) a left pan that
  exposes two or more history buckets asks for them as one round of
  250-bar buckets (the `user-pages` experiment, on for everyone;
  `localStorage['kiyo:exp:user-pages']` `on` or `off`, read once per page),
  and a history prefetch that a pan joins is kept while it is on the wire.
  Source only (2026-12-10); the lazy-load dump
  (`__dumpKiyoLazyLoadDebug()`) shows one round against several on a
  guest lane.
- `boot-popups-wait-menu` a pop-up that opens by itself (the guest signup
  prompt, the weekly question banner, the release announcement) waits
  while any menu is open (`05378fba32`, `src/store/dialog.ts` `autoOpenHeldBy`). Source
  only (2026-12-09); reachable for a guest: hold the interval menu open
  past the signup prompt's moment.
- `boot-axis-ratio-zoom` a drag on the price or time scale zooms by
  ratio, the same in both directions, and the engine prints numbers in
  one locale (engine `1329.162`, `5d96d77b94`). The chart, price scale
  and time scale right-click menus close one another, and the two scale
  menus' last row reads `More settings…` (`97e3ce8dd8`,
  `src/components/chart/ChartContextMenus.vue`). Source only
  (2026-12-09); the drag needs a real pointer drag.
- `boot-live-redial` a live feed lane whose server goes silent dials the
  region's other host next, and a dial still connecting at 20 s is
  dropped (`dfefe8bc6d`, `src/services/live-feed.service.ts`). No string;
  the debug ring rows are `socket:silence-kill`, `livefeed-socket-redial`
  and `livefeed-slow-recovery`. Source only (2026-12-09); it needs the
  `qa/socket-kill` rig, which a verifier does not start. A dial still
  connecting at 5 s now also tries a second address, for crypto
  (`26b05e8862`, `9635214a70`) and for stocks, options, bonds, forex and CFD
  prices (`9e94e43a16`, `6bc9436515`). Source only (2026-12-28, `51adabb614`). Turn either off for a
  comparison with `localStorage['kiyo:debug:live-dial-race']` or
  `localStorage['kiyo:debug:gate-dial-race']` = `0`.
- `boot-sessions-strip` (`b9d1aee772`) the footer's market sessions strip
  (`session-strip-chip-btn`, its card `session-hover-card`, and
  `session-strip-hide-btn`) is on for markets that open and close and off
  for crypto, on-chain and prediction charts. The person can now turn it on
  there too, and the two choices are kept apart. Source only (2026-12-26, `66d0505d53`),
  `src/composables/chart/useChartDisplay.ts`. Signed-out
  recipe: on BTCUSDT expect no strip, right-click the bottom bar and pick
  `Show market sessions` (or Super Search `Market Sessions Chip`), expect the
  strip, then open a stock and expect its own choice unchanged.
- `boot-phone-shared-layout` (`adffcccab6`) on a phone a link to somebody
  else's layout opens on the chart tab, not Home. Source only (2026-12-26, `66d0505d53`),
  `src/composables/chart/useWorkspaceInitialization.ts`.
  Signed-out recipe: at 390 x 844 open `/chart/<public layout id>`; it needs
  a real public layout.
- `boot-day-change-past` (`4a1894be7c`) after `Go to date` the legend's day
  change is empty, because there is no live price to compare with.
  Source only (2026-12-26, `66d0505d53`). Signed-out recipe: turn on `Last day change`, go to
  a past date, expect the cell to be empty.

- `boot-held-version` (`016b7a9188`; every desktop browser since
  `ea080c5a38`, the plain `/chart/` link included) on the public site a
  signed-out or ordinary account can open the release it already holds, up to
  a day old, from the device; an internal role never does. Then
  `window.__kiyoBuildId` is behind the deployed commit: read
  `window.__kiyoHeldVersion.held` first when you check which build
  production serves. Where the app says its own version is too old, a normal
  reload now brings the newest (`811516fc45`). Source only (2026-12-28, `51adabb614`),
  `src/utility/boot/held-version.leaf.ts`. Never on a dev lane or a site you
  build yourself: it holds a version only on the public production host.
- `boot-cme-holiday` (`f8b6199698`) CME products read closed on New Year's
  Day, Good Friday and Christmas Day (`market-closure-note`), and a saved CME
  or stock chart paints from the device at once that day. Source only (2026-12-27, `9ba696da18`),
  `packages/wrun-chart-host/src/utility/chart/cme-trade-calendar.util.ts`.
  Needs such a day (next: 2027-01-01) and a CME chart that draws.
- `boot-retired-venue` (`9b975f9c5f`) a saved chart on a venue that is gone
  (any cTrader broker, or Bitget) reads `Market delisted` and `This market no
  longer trades.` with `chart-delisted-change-market`, and asks for no data.
  Source only (2026-12-27, `9ba696da18`), `src/utility/retired-venues.util.ts`. Needs a saved
  pane on such a venue; no address that opens one was found.
- `boot-unsent-edit` (`007711c4f1`) a slow reload no longer leaves the page
  behind its own unsent layout edit, so no false `workspace-save-banner`.
  Source only (2026-12-27, `9ba696da18`), `src/store/workspace.ts`. Needs a signed-in session.
- `boot-known-hours` (`212a29486a`) gold and silver, the main currency pairs
  and some indices now say when they are shut, as stocks do: `Closed` and
  `Reopens <time>` in `market-closure-note`, on the symbol button
  (`tb-session-glyph`, `chart-session-glyph`) and in a watchlist row's tip
  (`watchlist-closed-tooltip-line`). A market whose hours nobody has read
  says nothing. Source only (2026-12-28, `51adabb614`), `src/utility/chart/known-market-hours.util.ts`.
  Signed-out recipe: chart FX_OTC `EUR/USD` on a weekend, or `XAU/USD` between
  17:00 and 18:00 New York on a weekday, and read the note. Indices need
  the `indices-otc` venue and broker CFDs the `cfd-otc` flag.
- `boot-tpo-older-sessions` (`f0c3e857f6`) a Time Price Opportunity chart on
  a short interval keeps loading older sessions as you pan left, past where
  its candles end. Source only (2026-12-28, `51adabb614`), `src/utility/chart/tpo-chart-history.util.ts`. Needs
  a signed-in session: a guest's pick stops at the wall.
- `boot-reads-ask-again` (`373548a5a5`, `81ccf2bba4`) a background read that
  failed at the start (flags, plan, inbox, referrals, watchlist flags, the
  Wrapped banner) is asked again until the server answers, with no reload.
  Source only (2026-12-28, `51adabb614`), `src/utility/boot/ask-until-answered.util.ts`. Mostly signed in:
  block the API, load, unblock, and expect the data.
- `boot-bell-after-candles` (`412ff5a934`) on a chart page the inbox and the
  referrals load after the candles, and a press on `notification-bell` before
  then asks at once. Source only (2026-12-28, `51adabb614`). Needs a signed-in session: reload, press the bell
  straight away, expect rows in `notification-popover`.
- `boot-tpo-opening` (`db82fb2e7c`, `fd9656986d`) with Time Price Opportunity
  on the chart, a change of interval or market fits the price scale to the
  sessions, not to the hidden candles, and the sessions in view load with no
  drag. Dragging back stops at the oldest session held, and each release loads
  older ones. Source only (2026-12-29, `93419404a9`),
  `src/utility/chart/tpo-chart-history.util.ts`; the drag stop is from the
  product doc `docs/features/chart/tpo-chart.md`. Needs a signed-in session.
- `boot-latest-button-reach` (`6cca641010`) with the chart moved back in time,
  `chart-nav-scroll-latest` stays shown while the pointer comes up to it from
  the time axis, also after a side panel opens or changes size. Source only
  (2026-12-29, `93419404a9`), `src/components/chart/ChartNavOverlay.vue`.
  Signed-out recipe: drag the chart back, open a panel, move the pointer from
  the time axis to the button, and press it.
- `boot-load-error-page` (`3ba10957d5`) when a page load gets no answer, `We
  couldn't load this page` now asks again by itself at about 15, 30 and 60
  seconds and reloads once the server answers; `Try again` still works. Source
  only (2026-12-29, `93419404a9`),
  `build/vite-plugins/sw-navigation-error.ts`. Needs a built site with its
  service worker and a network cut.
- `boot-cme-unanswered-interval` (`75bd32b387`) a signed-in account that has
  not answered the CME terms sees the daily snapshot and can still pick
  another interval. A guest stays on daily. Source only (2026-12-29,
  `93419404a9`), `src/utility/chart/indicator.util.ts`.
- `boot-broker-daily-after-holiday` (`13d012b466`) with a Rithmic or
  NinjaTrader session, daily and longer futures candles stay live on the
  Monday after a Friday holiday. Source only (2026-12-29, `93419404a9`),
  `src/session-feed/session-fill-window.ts`. It shows only around such a
  holiday.

## How to get to it (user POV)

- Open `http://127.0.0.1:<lane>/chart/`. Nothing to click; the chart restores the
  last symbol. The guest default moved to `COINBASE BTC-USD` at `1h`
  (`DEFAULT_REGULAR_METADATA`), so a lane that still opens on
  `BINANCE.F BTCUSDT` is either serving an older checkout or restoring a stored
  guest workspace — read the symbol, never assert a specific one. Read `chartStore.activeInterval` rather than assuming an interval — a
  recipe that hardcodes one silently proves the wrong timeframe.

## Driving it with control-kiyotaka

Preconditions:

- `./control-kiyotaka doctor` exits zero, `chart-schema ok`, `v2 gateway reachable`.

- **Open.** Run `./control-kiyotaka browser set viewport 1440 900` then
  `./control-kiyotaka browser open "$(./control-kiyotaka url)"`.
- **Wait for data, not for time.** Poll
  `./control-kiyotaka browser eval "(()=>{const t=window.tc?.[0];return (t?.metadata?.[0]?.rawData?.length ?? 0)>50})()"`
  until it returns `true`. Budget **at least 2 minutes** on a cold boot: a lane
  whose vite is re-optimizing dependencies has taken ~105s to first candles, and a
  cold boot on an already-installed lane ~85s. A warm reopen in the same browser
  lands in 10-20s.
- **Read the engine.** Run
  `./control-kiyotaka browser eval "(()=>{const t=window.tc[0];return JSON.stringify({bars:t.metadata[0].rawData.length,overlays:t.metadata.length})})()"`.
  A healthy guest boot returns ~250 bars. The current fresh guest starter has a
  VWAP overlay and no default CVD or orderbook heatmap; prediction-market
  workspaces have different defaults. **Assert the bar count, not the overlay
  count**: `metadata.length` is workspace state and is not a stable proof,
  while `metadata[0].rawData.length` is.
- **Confirm the worker is alive.** Run
  `./control-kiyotaka browser console` and assert **zero** matches for
  `Error initializing worker`, `[worker] failed to load worker-impl`,
  `WorkerManager: Failed to create Worker` and `worker parked`. Any of them means
  the data plane is dead and every downstream proof is void.
  Do **not** assert on `V2StreamingConnectionUnavailable`: it is an `Error.name`
  that is deliberately swallowed and never printed, so grepping for it always
  returns zero and the check passes vacuously on a dead lane.
- **Confirm the live edge.** Run
  `./control-kiyotaka browser eval "(()=>document.body.innerText.slice(0,300).replace(/\s+/g,' '))()"`.
  It carries the symbol, price, `24H VOLUME`, `OPEN INTEREST`, and
  `FUNDING / COUNTDOWN` (`FUNDING RATE` with no clock where the venue has no
  known interval, since `c45917baa3`). Since `e52405104f` a
  number on its way is a soft bar first (`tb-ms-wait-price`; see
  `boot-stat-wait`), so wait about 10 s before you read a slot. A `—` that
  stays in those slots means the **`/v3` gateway lane** did not
  answer, not that `/api` is down: all three ride `V2Service.fetchData` through the
  worker, the same transport as candles. Proven here — a stack whose `/api` calls
  were 500-ing still filled `$8.12B` / `$8.24B` / `+0.0043%`.
  The OI and funding slots exist only on a derivative venue: since
  `3db024ab19` and `cdfa9c212d` one rule (`src/utility/exchange/derivative-venue.leaf.ts`)
  asks open interest, funding and liquidations only where the venue carries
  them (Polymarket and the governed CME venues carry open interest alone;
  BitMEX and Kraken futures carry none since `c45917baa3`), so a
  spot chart such as COINBASE BTC-USD shows `24H VOLUME` and no OI or funding
  by design.
- **Proof.** Dismiss the guest modal and capture in the same step — it re-raises:
  `./control-kiyotaka browser find testid guest-signup-modal-close-btn click` then
  `./control-kiyotaka browser screenshot artifacts/<run>/<rev>/boot-candles.png`,
  with `./control-kiyotaka browser snapshot -i -c` saved beside it. Confirm
  nothing is on top first, with the union rather than a bare dialog count:
  `eval "document.querySelectorAll('.q-dialog, .dialog-style, [role=dialog].open').length"`
  must read `0`.
  Then **open the PNG**: it must show drawn candlesticks, not a dialog. The
  engine read is the side effect; the frame is the only proof pixels arrived.
- **`boot-notices`: service notices (driven 2026-11-06 on `8bcd72f8f5`,
  `c88d56c7c9`).** An admin's notice for the whole app or for named parts
  shows as `service-notice-banner` over the chart; its close
  (`service-notice-banner-close`) folds it into `service-notice-pill` in the
  top bar, whose click opens `service-notice-list`. A guest polls
  `GET /maintenance/notices` every 60 s; a signed-in page also reads them off
  `/auth/alive`. A notice at severity 100 or more opens the old maintenance
  popup instead, and one naming `sign-in` shows as `service-notice-inline` in
  the sign-in card. The footer maintenance line is gone. No dev seam feeds a
  notice and the dev backend serves none, so inject one through the store
  (the next 60 s poll overwrites it):
  `$pinia._s.get('maintenance').setNotices([{id:'qa',parts:[],status:'down',bannerMessage:'QA',resolutionMessage:'',startTimestamp:Date.now()-60000,endTimestamp:null,severity:0}],'poll')`.
  Live: the banner read `data-kind` `active` (`The app is having an outage
  <message> Started 1m ago · Until resolved`); its close left the pill at
  `data-kind` `warn` reading `1`; the pill opened the list with one `active`
  row. The same id again with `endTimestamp` in the past and a
  `resolutionMessage` raised the banner at `resolved` (`Everything is back to
  normal … Lasted 1m · Resolved just now`), gone within 10 s, with the pill
  at `resolved`. Clean up with `setNotices([],'poll')` and empty the store's
  `dismissedNoticeKeys` and `shownBannerIds`, which persist per device.
  A partial notice (`parts:['cme']`) reaches the banner only while that part
  is in use; not driven.
- **`boot-go-to-date`: Go to date and the history window (driven 2026-11-12
  on `74ccd3cdcc`; `3a64fcc3af`, `19d6420302`, `232072c6ab`, `f76258572d`).**
  The footer's calendar button `footer-go-to-date-btn` (`Go to date`) opens a
  `Go to date` dialog: a `YYYY/MM/DD` textbox holding today, hour and minute
  boxes, a month calendar, and `Reset`, `Cancel` and `Apply`. The palette's
  `commands:history-btn` row (`Go to date ⌥ G`, driven) and the time axis's
  right-click `time-axis-ctx-go-to-date` (source) open the same dialog; the
  shortcut list now names it `Go to date`, not `History`. `find role textbox
  fill "2026/11/05" --name "YYYY/MM/DD"` then `find role button click --name
  "Apply" --exact` moved the view to 4-6 Nov and the tab title dropped its
  price to the bare `BTC-USD`: a window of the past keeps the live price off
  the title and the axis, while the top bar keeps the market's price on the
  live price feed (`7ecde328a9`; the 15 s poll is now only the fallback for a
  venue the feed has no frames for, source). The dialog's `Reset` only puts today back in the field.
  The way back to live is `Reset chart`, a hover control the canvas covers, so
  click it in `eval`:
  `document.querySelector('[aria-label="Reset chart"]').click()`; the title
  read `73,777.4 ▲ BTC-USD` again. A first `Apply` was followed by the `Draw by
  holding` tip (close it with `Got it`).
  **A date past the interval's reach is refused in place (driven 2026-11-16
  on `6bfc742bc8`; `cc34a9b534`, `320298b19c`).** On COINBASE BTC-USD `1m`,
  `fill "2020/01/05"` then `Apply` kept the dialog open
  (`manage-history-apply-btn` still there) with `1m charts go back to Nov 5,
  17:24. Pick a later date, or use a larger interval for older dates.`
  (`chart.historyReach.*`, `src/utility/chart/history-cap.util.ts`); the
  calendar greys the days before the reach (source). An app-built custom
  size is judged at its source interval (`320298b19c`, source).
  **The field edits in place, today is the chart's, and a bad date is refused
  (driven 2026-11-17 on `60b7e6b190`; `7712272f20`, `aafd636567`).** The
  dialog's `date-time-picker-date-input` opened on `2026/11/16` while the
  device clock read 17 Nov (UTC+8): "today" is the day in the chart's time
  zone (`user` store `activeTimezone`, here UTC), and the calendar greys the
  days after it. With the month selected (`setSelectionRange(5,7)`), typing
  `09` read `2026/09/16` with the caret at 7: an edit stays where it is typed
  (before, the digits were rebuilt and could read `2026/01/69`). Bare digits
  `20260230` read `2026/02/30` (one slash each), and `manage-history-apply-btn`
  kept the dialog open with a `.date-error` row reading `Invalid date`; a bad
  hour or minute reads `Invalid time` (source). The error words are fixed
  English, not i18n keys (source). Close with `manage-history-cancel-btn`.
- **`boot-open-link`: the chat app's link (driven 2026-11-16 on `6bfc742bc8`;
  `5cb00c2155`).** The `/open` route redirects to `/` keeping only `symbol`
  and `interval` and no hash, and `chartSymbolLinkGuard` launches it like the
  symbol link (`?symbol=BINANCE:BTCUSDT`). `browser open
  "<lane>/chart/open?symbol=BINANCE:ETHUSDT&interval=15m&junk=1#x"` read
  `/chart/` at once and settled on BINANCE ETHUSDT `15m` (471 bars) within
  about 15 s; on the way the symbol button read `COINBASE ETHUSDT` at `1h`
  for a moment, so poll until the exchange and interval both match. The
  symbol names an exchange id split on the first `:`: `BINANCE.F:SOLUSDT`
  (the display name) landed on the default COINBASE BTC-USD `1h`. A bare
  `/chart/open` lands on `/chart/`. On Android and iOS the chart app claims
  the path itself, which a browser lane cannot show.
- **`boot-settle-dim`: the dim while indicators load (driven 2026-11-13 on
  `963af59de1`; `3a9d439865`).** The dim shows only after 400 ms, so a fast
  pick can finish under it; read it with a `MutationObserver` or the ring
  rather than a screenshot. Run
  `eval "window.__enableKiyoLazyLoadDebug()"`, then pick a market (driven:
  `venue-row-BINANCE_FUTURES|SOLUSDT-btn`, VWAP on the chart). Proof: the
  observer saw `[data-testid=cached-paint-veil][data-settle-dim]` with
  `cached-paint-updating-chip` reading `Loading indicators...` for about
  280 ms, and `__dumpKiyoLazyLoadDebug()` held `settle-dim-raised`,
  `settle-dim-paint`, `settle-dim-lowered` (`reason` `settled`, `heldMs`
  243) and `settle-hold-refused` (`reason` `audience`).
  **Since `13a73ab4fb` and `8bf9b42de2` the settle dim has no chip and holds
  only a heavy page (re-driven 2026-11-14 on `c7d4eccfac`).** The veil carries
  `data-settle-line` (a 2 px line on its top edge) and, on a pane that is not
  held, `data-settle-free` (the line alone, no grey wash);
  `Loading indicators...` now belongs to the window-cell loader only. A hold
  needs both an internal role and a page load weight of at least 1000 ms on
  two reads in a row (heatmap 200, script 50, indicator 100 per pane), so a
  guest's single chart never asks for one and the ring carries no
  `settle-hold-refused` any more. Driven: `tb-interval-pinned-1h-btn` and
  then `-1m-btn` on BINANCE.F SOLUSDT with VWAP gave `settle-dim-raised`,
  `settle-load-weight` (`weight` 0, `heavy` false) and `settle-dim-lowered`
  (`settled`, `heldMs` 367 and 567, `revealed` empty); a `MutationObserver`
  saw no veil, because the indicators finished inside the 400 ms reveal. A
  heavier set (three indicators, or a grid) is needed to photograph the line.
  **The dim does nothing on a hidden tab:** two loads made while the tab had
  drifted hidden left no `settle-` event at all. Re-front the tab before the
  load. The veil and `cached-paint-updating-chip` remain the stale-frame
  dim's handles; a stale frame shows `Updating` in the chip.
- **`boot-scale-held`: the price scale's paused auto fit (driven 2026-11-13 on
  `963af59de1`; `58ea64190f`).** Read
  `[data-testid=price-scale-corner-auto]`: `data-scale-state` is `auto`,
  `held` or `manual`. A right-button drag zoom on the body (`mouse move 600
  450`, `mouse down right`, four moves up and right, `mouse up right`) set
  it to `held`, `aria-pressed` `false`, class
  `price-scale-corner__toggle--held`; a plain left drag up the body left it
  `auto`. One click on the `A` returned `auto` and `aria-pressed` `true`.
  **Re-driven 2026-12-02 on `2c7f921bfc` (`42d124e9aa`):** a plain left
  drag up the body (`mouse move 600 450`, `mouse down left`, four moves up,
  `mouse up left`) set `manual`, `aria-pressed` `false`, with no `--held`
  or `--lit` class; the right-button recipe above also set `manual`, not
  `held`. A click on the `A` from `manual` returned `auto`; a click from
  `auto` sets `manual`. The `held` state was not seen that night.
  Press `Escape` after the right-button drag in case a
  context menu opened.

- **`boot-handoff` (driven 2026-12-02 on `2c7f921bfc`, a no-session lane,
  so the redeem can only fail).** `browser open
  "<lane>/chart/handoff#c=AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA&to=%2Fchart%2F%3Fsymbol%3DBINANCE.F%3ASOLUSDT"`
  (any 43 base64url characters), then poll `location.href` and
  `[data-testid=handoff-title]`. Once the page mounted the title read
  `Signing you in`, `location.href` was `/chart/handoff` with no fragment
  and `history.state` held no `#c=`; about 2 s later (warm) the page
  replaced itself with `/chart/?symbol=BINANCE.F:SOLUSDT`. With
  `to=%2F%2Fevil.example` it left for `/chart`. No `localStorage` token key
  and no cookie were written. On a cold lane the fragment stayed in the
  address bar about 10 s, until vite compiled the lazy page. **Lane limit:**
  the fallback is `/chart` with no trailing slash, which the dev lane
  answers with vite's `public base URL of /chart/` page instead of the
  app; open `<lane>/chart/` to go on. A real redeem needs auth-service and
  a code from the phone app: live verification pending.

- **`boot-scale-refit` (driven 2026-12-03 on `9bee4fa4a1`, a no-session
  lane; `88e0568593`).** On COINBASE BTC-USD 1h pin the scale with the
  `boot-scale-held` left body drag (`data-scale-state` `manual`; the main
  pane's `window.tc[0].metadata[0].high` and `.low` read 63,433.6 and
  56,107.8). Then open the symbol dialog (`tb-symbol-info-btn`), fill
  `AAPL` in `symbol-selection-search-input` and click the Stock kind row
  `asset-row-kind:group:AAPL|4:stock-btn`. Within 4 s the title read
  `AAPL`, the pane's `high` and `low` read 360.686 and 325.605 around a
  last close of 352.07, and `data-scale-state` stayed `manual` (the `A`
  unlit): the candles sat in frame. `high` and `low` are the pane's
  shown range, so read them before and after. **Lane limit:** this lane
  has no `VITE_STOCKS_V2_WEB_SOCKET_DOMAIN`, so the Tape read `No trades
  for this market` and the tape-identity flip the fix names (the report's
  case) was not exercised; a crypto-to-stock switch was. Not driven: a
  broker session, the index stand-in, an empty first reply, and a
  price-axis gesture cancelling the refit.
- **`boot-down-page` (driven 2026-12-03 on `9bee4fa4a1`;
  `b797934290`).** `browser open "<lane>/chart/down.html"` (vite serves
  `public/` under the base). The page read `OpenMarket is not loading
  right now`, `This page keeps checking and opens your chart the moment
  it loads.` (since `535cf0dd01` `This page keeps checking and reloads the
  moment OpenMarket is back.`; source, 2026-12-27), `Orders already at your broker or exchange stay there. To
  change or close a position now, use your broker or exchange directly.`,
  a `Reload` button (`#r`), the status line `#s` (`Checking again in
  13…`), and the links `Updates on X` (`https://x.com/openmarket_xyz`) and
  `Discord` (`https://discord.gg/openmarket`), both `target=_blank`. After
  the first check, about 15 s in, the page stayed put (on the lane the
  check fetch answers 200 with the down page itself, which does not count
  as recovery) and `#s` read `Checking again in 25…`. Not driven: the
  reload on recovery (needs a route that answers 5xx, then the app), the
  theme and locale read from `kiyotaka:user-theme` and
  `kiyotaka:user-locale`, and the Cloudflare rule itself, which lives
  outside the repo.

### Driving the wake heal

**Re-driven 2026-11-02 on `a4488341f6`, the visibility-override recipe.**
Guest BINANCE.F SOLUSDT 1m (333 bars), lane `18103`, the gateway resolving
and `POST /api/v1/auth-v2/refresh-token` answering 200 through the lane.
Hidden for 392 s with `__kiyoDropLiveSeriesFrames('.*')` on; 5 NaN rows
written from the last real bar (21:52) plus a lone bar one slot behind now
(21:58), `beforeFlip` reading 6 rows with 5 blank. After the visible flip the
ring read `lifecycle-hidden-return` (`wasHiddenMs 392588`,
`willEmitWake true`), `lifecycle-wake-emit` (`reason: clock-skew`,
`outageStartedAt` the hide time), `wake-received`, `wake-token-refreshed`
(178 ms), `wake-sockets` (`v2Open`, `liveFeedOpen`), `wake-resync-live-drain`
(`none`), `wake-resync-pass` (`trigger: wake`, `mainStartMs` equal to the
last real bar before the hide, `mainPeriodSec 431`), `wake-resync-overlay-window`
(VWAP `full`), `main-heal-commit` (`lane: period`, `mode: wholesale`, `rows:
7`, `heldRows: 6`, `reason: row-width`), `wake-resync-awaited` (238 ms) and
`wake-reconnected`. 80 s after the flip the hole held 0 blank and 6 real bars.
**The recipe's own artifact:** the series read 8 rows after the wake and 10
two minutes later, with the 18:00 to 21:52 history gone from the frame. That
is the synthesis, not the heal: `tc[0].updateData('main', rows, {isPrepend:
false})` REPLACES the main series with `rows` (probed on a fresh COINBASE
BTC-USD 1h boot: 251 rows became 1 after one NaN row was written). Write the
whole series plus the damage (`[...rawData, ...nanRows, loneBar]`) so the
heal is judged on a full chart, and read `rawData.length` before and after.
Earlier passes counted only the hole, so their totals are unknown.

**Re-driven 2026-10-29 on `78ec9625d9`, same recipe.** Guest BINANCE.F
SOLUSDT 1m with a `BITCOIN_DOMINANCE` pane mounted, lane `18103`. Hidden for 405
s with the feed silenced; 5 NaN rows from the last real bar (20:24) to a lone
bar at 20:30. After the visible flip the ring read `lifecycle-hidden-return`
(`wasHiddenMs 405347`), `lifecycle-wake-emit` (`reason: clock-skew`,
`outageStartedAt` the hide time), `wake-received`, `wake-token-refreshed`
(151 ms), `wake-sockets`, `wake-resync-live-drain` (`none`), `wake-resync-pass`
(`mainStartMs` 20:23, one bar before the last real bar), one
`wake-resync-overlay-window` per overlay (VWAP `full`, `not-contiguous`;
`BITCOIN_DOMINANCE` `narrowed`), `main-heal-commit` (`lane: period`,
`mode: wholesale`, `reason: interior-change`), `wake-resync-awaited` and
`wake-reconnected`. 78 s after the flip the hole held 0 blank and 5 real bars.
The commit's `reason` differs run to run (`row-width` on 2026-10-28,
`interior-change` here); assert the blank count, not the reason.

**Driven 2026-10-28 on `29c9cda0a2`, with the visibility-override recipe
below.** Guest COINBASE BTC-USD 1m, lane `18103`, headless Chromium. Hidden for
414 s with `__kiyoDropLiveSeriesFrames('.*')` on; 5 NaN rows written after the
last real bar plus one lone bar one slot behind now. After the visible flip:
`lifecycle-hidden-return`, `lifecycle-wake-emit` (`outageStartedAt` 4 ms after
the hide, `reason: clock-skew`), `wake-received`, `wake-token-refreshed`,
`wake-sockets`, `wake-resync-live-drain`, `wake-resync-pass`
(`mainStartMs` equal to the last real bar before the hide, so the heal ran from
the outage start), `wake-resync-overlay-window`, `main-heal-commit` with
`reason: row-width`, `wake-resync-awaited`, `wake-reconnected`. The 5 blank
slots read 0 blank 80 s after the flip.

Earlier: 2026-10-23: `main` `034978a50f` (the lone-bar heal `8a7d91341a` on
board) with the process-suspend lane below, guest COINBASE BTC-USD 1m, headless
Chromium, 13-minute outage with two dark wakes (4 blank rows at wake, 0 after the
heal) and, on `daryl/wake-outage-carry` `9da7dfbd5c`, a 29.6-minute outage with
three dark wakes past the access token's life (token refreshed in 113 ms, 15 blank
rows at wake, 0 after the heal; the wake pass ran from the hide slot over 1790 s).
The data grew while hidden both times: lone bars from the trickle. 2026-10-22 drove
the synthesized trigger on base `b153a7751a` against `5287b9a644`, in Chromium and
the desktop shell. NOT driven: a real `pmset sleepnow` on a machine with display
sleep (the mini runs caffeinated and carries every lane).

**Process-suspend lane (preferred, no injected bars).** The script is
`dev-notes/desktop-chart-sleep-wake-gap/sleep-rig.mjs <playwright index.mjs>
<chart url> <out dir> <label> <stopMin> <darkWakes> <darkWakeSec>`. It hides the
tab (bringToFront of a cover tab; headless falls back to the visibility override
below), then `SIGSTOP`s every process of that Chromium tree for `stopMin` minutes
per segment, lets it run `darkWakeSec` seconds between segments with the tab still
hidden (the feed reconnects and trickles ticks the worker holds and drains on the
visible flip), then `SIGCONT`s and shows the tab. Playwright has no process
handle: the browser is the node process's one Chrome child (`pgrep -P $$`). While
stopped the gateway drops the idle sockets as a sleeping laptop's would; on macOS
the monotonic clock keeps counting under `SIGSTOP`, so a VISIBLE page would read
the stop as a busy stall, which is why the lane hides the tab (a closed lid
occludes the window anyway). Verdict: NaN closes and slot jumps in
`tc[0].metadata[0].rawData` between the hide time and the wake, 75 s after the
visible flip; the ring should show `wake-resync-hidden-reopen-recorded` per dark
wake, `lifecycle-wake-emit` with `outageStartedAt` = the hide time, narrow
`socket-open` passes, then the `wake` pass `queued-wider` and run from the first
damaged slot, and a `main-heal-commit` with `reason: interior-change`.

- **Hide the page by overriding visibility.** The app reads
  `document.visibilityState`; define it as a getter and dispatch
  `visibilitychange`. More than 60 s hidden makes the visible return a wake
  (`HIDDEN_GAP_RECOVERY_THRESHOLD_MS`).
- **Silence the feed** with `window.__kiyoDropLiveSeriesFrames('.*')` (dev builds;
  `null` restores). Keep it on through the visible flip and restore ~3 s later, so
  the drained hidden batch is dropped like a sleeping device's.
- **Synthesize the lone-bar damage.** While hidden, write the live bridge's
  footprint through the engine: NaN rows (`[ts, NaN, NaN, NaN, NaN]`, flag `1` in
  `syntheticFlags`) from the last real bar, then one real bar one slot behind
  now, via `tc[0].updateData('main', rows, { shouldResetRange: false, isPrepend:
  false, syntheticFlags })`. **`rows` must be the whole series plus the
  damage** (`[...tc[0].metadata[0].rawData, ...nanRows, loneBar]`, with a
  `syntheticFlags` entry per row): with `isPrepend: false` the call replaces
  the main series with exactly `rows`, so writing only the new rows leaves a
  chart of six bars that the heal then fills, and the frame shows an empty
  left side (driven 2026-11-02; a one-row write on a fresh boot took 251 rows
  to 1). Make the hole longer than the 2-bar lookback
  (`WAKE_RESYNC_MAIN_LOOKBACK_BARS`), or both builds heal it: hide ~6.5 min.
- **Read the verdict from the engine and the ring.** After the wake, count NaN
  closes in `tc[0].metadata[0].rawData` between the last real bar and the lone
  bar. With `window.__enableKiyoLazyLoadDebug()` on, `__dumpKiyoLazyLoadDebug()`
  returns a JSONL STRING, not an array: line one is a `{"kind":"kiyo-perf-dump",
  "version":2,...}` header, and every later line is one `{seq, ms, event,
  details}` entry. Parse it with
  `__dumpKiyoLazyLoadDebug().split('\n').filter(Boolean).slice(1).map(JSON.parse)`.
  An entry's `ms` is page time (`performance.now()`, about `124767` on a lane
  booted two minutes earlier), not epoch time. A filter such as
  `e.ms >= hideAt` with an epoch `hideAt` drops every entry and reads as no wake
  at all. Filter by event name, or compare against `performance.now()`.
  `lifecycle-wake-emit` carries `outageStartedAt`, and `wake-resync-pass` carries
  `mainStartMs` and `lastBarMs`. Driven 2026-10-27 on `7290d33d10`: a 66 s
  visibility override (getter on `document.visibilityState` and `document.hidden`,
  then `visibilitychange`) produced `lifecycle-wake-emit` with `outageStartedAt`
  equal to the hide time and the chain `wake-received`, `wake-token-refreshed`,
  `wake-sockets`, `wake-resync-live-drain`, `wake-resync-pass`,
  `wake-resync-overlay-window`, `wake-resync-overlay-recheck`,
  `wake-resync-awaited`, `wake-reconnected`. Its `reason` read `clock-skew`, not a
  hidden-gap reason, on that override. No damage was synthesized, so that run
  proves the wake fires, not the heal.
  Measured: base kept 2-4 blank slots (heal from `lastBar - 2 bars`); the fix
  left 0 (heal from the outage start).
- **Frame it.** Wheel over the plot until the engine viewport
  (`metadata[0].viewport.endTs - startTs`) spans ~30 bars, re-read before each
  shot; a fixed wheel count over- or under-shoots. Dismiss `Got it` first.
- The script is kept with the run's notes
  (`dev-notes/desktop-chart-sleep-wake-gap/lone-bar-repro.mjs`, and
  `desktop-repro.mjs` for the shell, which must pick the window whose URL holds
  `/chart/`: the title bar's `data:` view loads first).

- **`boot-guest-limit`: the guest limit card (driven 2026-11-25 on
  `ec531568de`, the dev preview only; `8dc63c5c5d`).** The real trigger is
  a refused guest refresh (`src/services/refresh-token.service.ts`), which an
  agent cannot raise, so a dev lane opens the card with a query: `browser
  open "$(./control-kiyotaka url)?guest-limit=check"` (or `=wait`). The
  preview waits 23 minutes and never retries. Read the stage at once, before
  the candle predicate: the check stage gives up after 20 s
  (`4 × TURNSTILE_WAIT_MS`) with no token and falls back to the wait stage.
  `eval "document.querySelector('[data-testid=guest-limit-dialog]
  [data-stage]')?.dataset.stage"` read `check` 2 s after `open`, with the
  title `One quick check`, `Many guest sessions started on this network in
  the last hour. Confirm you are a person to continue.`,
  `guest-limit-turnstile` (empty headless: no widget drew) and
  `guest-limit-or-sign-in` (`or Sign in`). The wait stage reads `Guest
  limit`, `Too many new guests on this network`, `Many guest sessions
  started here in the last hour. Sign in to keep going, or wait and the
  chart loads by itself.`, `guest-limit-sign-in`, `guest-limit-countdown`
  (`Trying again in 23 min`), `guest-limit-support-btn` (`Contact Support`)
  and `Join Discord`. `data-stage` sits on an inner `div`, not on the
  `guest-limit-dialog` node. Close it with `dialog-close-btn`. The quiet
  check before the card (`src/utility/auth/guest-check.util.ts`) draws
  nothing.
- **`boot-axis-decimals`: a quoted market's axis (driven 2026-11-25 on
  `ec531568de`, INDEX DXY 1h; `ec531568de`).** Open DXY from the V2 dialog
  (type `dxy`, click the row whose text starts `DXY USD Index`), wait for
  candles, and shoot the axis; then drag the price axis (`mouse down` at
  `1395 800`, moves up to `1395 100`, `mouse up`, repeated) to zoom in, and
  the other way to zoom out. All three frames read two decimals: `104.80` …
  `101.60` at rest, `112.00` … `94.00` zoomed out, `103.15` and `103.14`
  zoomed deep in, while the ticker bar read `103.802`. The rule
  (`pane-market-decimals.util.ts`) reads the last close of
  `tc[0].metadata[0].rawData`: an index 2, a US stock 2 from $1 and 4 below,
  GBP/JPY 3, EUR/USD 5, gold 2, silver 3 (source; only the index driven).
  Formula panes, Treasury yields and a Value Precision other than `Default`
  keep their own rules. Since `d6bfa51f8a` an indicator pane keeps its own
  decimals on every market (RSI `70.00`, not `70.00000` on GBP/JPY; source,
  not driven: a guest's Add is walled). `Reset chart` puts the scale back.
- **`boot-fx-tick-volume` (driven 2026-11-27 on `a79bf68710`, a no-session
  lane).** Open the symbol dialog (`tb-symbol-info-btn`), fill `eur`, click
  the row whose text holds `Euro Forex`, then the venue
  `venue-row-FX_OTC|EUR/USD-btn` (a plain `EURUSD` search lists the
  LIGHTER.F perp first; that is not forex). Switch to `5m` and read
  `tc[0].metadata`: `Main`, `Tick vol`, `VWAP`. Every one of the last 30
  rows of `metadata[0].rawData` was six wide with a count in `[5]` (`317`,
  `255` on closed bars), and the forming bar's count rose from `55` to `105`
  over a minute. The legend reads `Tick vol 115`, and
  `localStorage['kiyo.fx.quote-counts-seen']` reads `'1'`. The product docs
  say the gateway serves counts on 5m to 1w only, but on 2026-11-27 a 1m
  chart held counts too (`[5]` on all of the last 30 rows), and the app
  follows the data: a row five wide means the gateway served none, not a
  broken chart.
- **`boot-week-monday` (driven 2026-11-27 on `a79bf68710`).** `find testid
  tb-interval-chevron-btn click`, then `tb-interval-option-1w-btn`. Eval
  `tc[0].metadata[0].rawData.slice(-12).every(r=>{const ms=r[0]>1e11?r[0]:r[0]*1000;return new Date(ms).getUTCDay()===1&&ms%86400000===0})`:
  `true` on COINBASE BTC-USD (469 bars; the last three opened 2026-11-09,
  -16 and -23, the last one forming).
- **`boot-nyse-holiday` (driven 2026-11-27 on `a79bf68710` at 20:33 UTC,
  Thanksgiving in New York).** `browser open
  "<lane>/chart/?symbol=POLYGON:AAPL/USD"`, wait for candles (the button
  reads `EQUITIES · TRADES AAPL`; one early read said `COINBASE AAPL`).
  A moon icon sits beside the pane's `AAPL`; hover it (`mouse move 118 116`
  at 1440x900): the tip read `Closed · Reopens Fri, 9:30 AM EST · in 17h
  57m`. `[data-testid=market-closure-note]` holds the same text at opacity
  0 whatever the pointer does, so read its `textContent`, not its look.
  Only a holiday or an early-close date shows it; dismiss the `Lite charts
  is on.` notice with `Keep` first if it covers the plot. (2026-11-30: the
  opacity 0 is the note's width ladder, not a rule: with no room right of
  the last candle it is `visibility: hidden`; see `boot-closure-fold`.)
- **`boot-closure-fold` (driven 2026-11-30 on `51a3af0e08` at 20:06 UTC
  Sunday, `5a92804bea`).** The note is now a button: a click folds the
  line to its glyph and a click on the glyph unfolds it, one choice per
  device in `localStorage['kiyo:chart:closure-note-collapsed']` (`'1'`
  folded, removed when unfolded), never in the workspace. On EQUITIES ·
  TRADES AAPL 1h the note read `Closed · Reopens Mon, 9:30 AM EST · in 18h
  25m` but sat hidden (opacity 0) with the last candle at the right edge.
  Make room with synthetic `WheelEvent`s on the canvas, `deltaX: 200` one
  at a time, polling the note's opacity (four steps here; `deltaX: 400`
  four times overshot and parked it behind the legend). Unfolded:
  `data-collapsed` `false`, `aria-expanded` `true`, `aria-label` the
  sentence, `textContent` the sentence plus `· Reopens in 18h 24m`. A
  `browser click "[data-testid=market-closure-note]"` folded it:
  `data-collapsed` `true`, `aria-expanded` `false`, `textContent` empty,
  the sentence kept in `aria-label`, the key `'1'`, only the glyph drawn
  (frame `10-closure-note-folded.png`). A second click unfolded it and
  removed the key. Not driven: the tooltip words (`Click to hide`, or the
  sentence when folded) and a reload keeping the fold.

- **`boot-motion-rest` (driven 2026-12-01 on `336a641123`, COINBASE BTC-USD
  1h, a no-session lane).** The handle is `window.__kiyoMotionRest` with
  `state()`, `enter()` and `tune({quietMs, beatMs})`
  (`src/utility/motion/motion-rest.util.ts`). Read
  `JSON.stringify(window.__kiyoMotionRest.state())`: `installed:true`,
  `on:true`, `resting:false`, `quietMs:30000`, `beatMs:250`. Leave the page
  untouched for 45 s (an `eval` is not input): `resting:true`, `held:2`,
  and `document.getAnimations()` listed two endless animations `paused`.
  Then `mouse move 700 400`, `mouse down`, `mouse up`: `resting:false`,
  `held:0`. Source, not driven: `localStorage['kiyo:motionRest.off']='1'`
  keeps a page out of rest, and an element under `[data-motion-keep]`
  keeps its loops.

- **`boot-wheel-card` (`08f4371f40`; driven 2026-12-04 on `395a5ed78f`).**
  **Replaced by `71aea2b1df`, driven 2026-12-23:** a wheel over any
  control on the plot zooms the chart; only a box that scrolls, or one
  marked `data-wheel-zoom-bridge="keep"`, holds it
  (`src/utility/chart/wheel-plot-chrome.util.ts`). The `="cell"` mark
  and `forwardsWheel: false` are gone. Six synthetic wheels (`deltaY:
  -240`) on `chart-nav-zoom-in` zoomed the chart. The 2026-12-04 drive,
  on the old marks:
  Every card registered through `useChartCellCard` carries
  `data-wheel-zoom-bridge="cell"`; on a guest's boot that was `.tc-watermark`
  and `.chart-pane-action-bar`. Three synthetic `WheelEvent`s
  (`deltaY: -240`, `bubbles: true`) dispatched on the watermark moved
  `metadata[0].viewport` from `0`-`254` to `68.8`-`254`, and three on the
  action bar to `119.0`-`254`. The interval switch overlay opts out
  (`forwardsWheel: false`). The CME real-time card and the closed-market
  note need a CME account or a closed market. **The wheel-dead probe
  (`05453e01c6`) is not drivable here:** it counts only `isTrusted` wheels,
  so a synthetic burst logs nothing even at the zoom floor, and per-call
  `browser mouse wheel` arrives slower than its 400 ms streak gap. Its
  ring entry is `chart-wheel-dead` (after `window.__enableKiyoLazyLoadDebug()`
  and a reload).
- **`boot-axis-menu-held` (`76e87ad4f6`; driven 2026-12-05 on
  `5e29a3a700` through Aside).** On COINBASE BTC-USD 1h, a right click on
  the price scale (x 1390, y 400 at 1440 by 900) opened the menu
  (`price-axis-ctx-auto` ... `price-axis-ctx-settings`); a hover on
  `price-axis-ctx-labels` opened Labels. `labels-pre-post-market` (`Pre/post
  market price label`) carried `menu-item--disabled` and a
  `.menu-item__leading-spacer`, no `.menu-item__leading-check`;
  `labels-symbol-last-price` and `labels-countdown` showed the check. On
  1h no time-axis row is held (`time-axis-ctx-session-breaks`, `-bands`,
  `-shading` all enabled); the held `labels-symbol-prev-close` and session
  rows need a `1d` or longer chart, not driven.
  **Since `ea00ce5ff0`, driven 2026-12-23:** the session rows sit under a hover
  row `time-axis-ctx-sessions` (`Sessions`), and `price-axis-ctx-labels`
  reads `Labels and lines`, one submenu with two titled parts
  (`price-axis-ctx-labels-title`, `price-axis-ctx-lines-title`); the
  separate `price-axis-ctx-lines` row and the 12-hour row are gone.
- **`boot-footer-session` across a detour (driven 2026-12-05 on
  `5e29a3a700`).** On the guest AAPL row (`symbol-row-POLYGON|AAPL/USD-btn`),
  `footer-session-toggle-btn` read `RTH` / `regular`; picking
  `footer-session-menu-row-extended` set `ETH` / `extended`. Through Aside,
  a Playwright click on that row throws `Checkbox click did not change
  checked state`: click it with `element.click()` in `evaluate`. The
  other-family leg (`6efae00f82`) needs a CME row: `es` listed only
  stocks (`ES` Eversource first) on this seat. The choice is kept under
  `localStorage['chart.sessionMemory']` (source), which still read
  `undefined` right after the pick; when it is written was not traced.
- **`boot-guest-mode-btn` (`784f86a727`; source, not driven).**
  `profile-guest-mode-btn` (class `guest-mode-btn`, was `guest-pill`) shows
  `Guest mode` (`globalNav.guestMode`; it was `Guest Mode`), 12 px, weight
  500, no border and no icon. Since `31d378fdfb` it renders on any session
  with no signed-in account; before, only on a guest-token session (on
  2026-12-05 a no-session lane had no such testid). Recipe: open the lane
  with no session, expect `profile-guest-mode-btn`, press it, expect the
  sign-in dialog. Older entries above
  quote the old `Guest Mode` casing as it read then.

## Gotchas

- **`browser mouse wheel` does not zoom or pan the chart; a synthetic
  `WheelEvent` on the canvas does (driven 2026-11-29 on `ae816e402e`).**
  Three `mouse wheel -200` over the body left `metadata[0].viewport`
  unchanged. This moved it: `eval "(()=>{const el=document.elementFromPoint(500,450);
  for(let i=0;i<3;i++)el.dispatchEvent(new WheelEvent('wheel',{deltaY:-240,
  clientX:500,clientY:450,bubbles:true,cancelable:true}));})()"` (the target
  was `CANVAS.titan-charts-main-grid`; 254 to 185 visible bars). A negative
  `deltaY` zooms in, and `deltaX: -400` ten times pans back far enough
  to load older history (466 to 1966 bars on BINANCE.F BTCUSDT 4h). **The
  tab must be visible:** with `document.visibilityState` `hidden` the
  events did nothing until `browser tab t1`, and then all landed at once.
  A mouse drag through `mouse down`, `mouse move` and `mouse up` took over
  two minutes for three drags under load and moved nothing.
- **A hidden tab freezes more than the wheel (driven 2026-11-30 on
  `51a3af0e08`).** The tab went `hidden` at least four times in one pass,
  unprompted.
  While hidden, a screenshot returned the last painted frame (the footer
  clock did not move between two shots minutes apart), the Release Notes
  pane looked empty, and evals read a DOM that had not caught up (`0` rows
  on a page showing 87). `browser tab t1` brought it back and the next read
  was right. Read `document.visibilityState` before any screenshot or
  count you mean to trust, and re-front the tab before each step of a long
  drive.
- **Lite charts turns on by itself on this lane (driven 2026-11-09 and
  2026-11-10).** A fresh device under software GL flips the preset about 12 s
  into the boot and leaves a staying notice at the bottom of the frame. Since
  `bf17ae49cd` the notice waits for its words, so a raw `perfHints.` key on it
  is a regression; `Keep` stores the decision and the notice does not return. Read
  `localStorage['kiyo:pref:light-charts']` and clear the notice before a capture;
  see `set-lite` in the Super Search guide.
- **A wake or tab return asks only what the saved copy cannot prove (source,
  `d4113f01da`; not driven).** Do not assert a full refetch on a return. A pane is
  no longer rebuilt under a live gesture, and is rebuilt for a new live alias only
  where frames ride it (`058530d565`, `e57fcac9c4`, source).

- **A stale cached frame paints dimmed until the fresh rows land (source,
  `e33ea4c250`, read on `849fb08e95`, never driven).** When the cached tail is
  more than 3 bars behind (`PAINT_WALL_AGE_BARS`), the chart draws it at its
  true time under `cached-paint-veil` with an `Updating` chip
  (`cached-paint-updating-chip`), and the debug ring logs `cache-paint-dim`
  `armed` then `cleared`. To see it, switch away from a 1m chart and back after
  more than 3 minutes and poll both testids; the veil is short-lived on a fast
  backend.

- **The behind-pane catch-up is not the wake heal.** Since `1b9406ba56` a pane
  that boot left behind a newer saved layout (an indicator's settings differ)
  is caught up in place by `src/utility/chart/swr-behind-pane-heal.lazy.ts`, with
  its own counter in the debug dump. It runs at boot reconciliation, not on a
  wake, so do not read its events as `wake-*` evidence. Source only; it needs a
  stale saved workspace, which a guest lane does not have.

- **Never edit the lane's tree while a suspended run sleeps.** Vite pushes a
  `page reload` for a `.ts` edit; the stopped renderer takes it on its next
  `SIGCONT`, the chart reloads fresh and the outage is gone (2026-10-23, sleep-2).
  Finish edits, then start the run, or serve the run from a lane whose tree stays
  still.
- **A production build exposes no `window.tc`.** Every engine read above is a
  dev-lane read; a rig pointed at `openmarket.xyz` times out waiting for candles.
  Read the served build instead: `window.__kiyoBuildId` is `<pipeline iid>-<short
  sha>` and names the production commit (2026-10-23: retail served `18638-6fafc7ce`,
  a commit before the pick that carried the heal).

- **Zero bars plus `v2 streaming websocket connection failed` is almost never the
  socket.** The worker owns the websockets, so a dead worker presents as a
  connection failure. Check `doctor`'s `chart-schema` line first: a sibling
  `orange-shared` behind this repo's pin kills `worker-impl` at module scope.
- The chart answers HTTP and mounts `window.tc` well before it has data. Asserting
  on mount alone passes on a permanently empty chart.
- Candles do **not** need the backend. `:3000` down still draws them **and still
  fills volume/OI/funding** (those ride the `/v3` gateway too); it removes login,
  workspaces, and the official catalog.
  **`doctor`'s `backend :3000` line is not the backend this lane uses** when
  `.env.local` sets `VITE_BACKEND_PROXY_TARGET` to a remote box. Driven
  2026-10-27: doctor printed `:3000 DOWN — guest lane only` while the proxied
  remote backend issued a real guest JWT and served a SEEDED catalog (241
  official indicators). Probe the lane's own proxy instead, for example
  `curl -s -X POST http://127.0.0.1:<lane>/api/v1/scripts/query -H 'Content-Type: application/json' -d '{"limit":1}'`.
- **With the backend unreachable the lane has no session at all, not a guest
  one (driven 2026-11-17).** The `/api/v1` and `/api/v2` proxies follow
  `VITE_BACKEND_DOMAIN` (`http://dboons-nutz:3000` in `.env.local`;
  `VITE_BACKEND_PROXY_TARGET` serves only the other `/api` paths), and with Tailscale stopped that name did
  not resolve: every `/api/v1` call answered `502` (`getaddrinfo ENOTFOUND
  dboons-nutz` in the lane log). Candles, symbol search, Super Search, the
  Tape and the Orderbook all worked, but `jwt` read `isGuest: false` with no
  token, there was no `Guest Mode` badge and no signup modal, and every
  guest wall became `Verify your email to unlock <feature>` with an empty
  address (`We'll send a 6 digit code to .`), because `handleGuestAccess`
  reads an account that is neither a guest nor verified. A guest wall is
  then not proved, and a guest-only choice (the layout tab colour) does
  nothing. The Indicators dialog sat on skeletons for about 20 s, then read
  `Couldn't load all official indicators` with `Retry` over a fallback list
  whose testids end `-openmarket` instead of the catalog's names. Record such
  a pass as a no-session pass. **Seen again 2026-11-20 on `7c937b0a1f`**
  with the same cause: `Verify your email to unlock Watchlist` and `…
  Indicator Editor` (`Indicator editor` since the sentence-case round,
  driven 2026-12-06), each with an empty address; the settings pages' nav
  listed all ten items with `Sign Out` at the foot (a guest's lists four);
  the Indicators dialog still listed 19 rows under the failed Official
  shelf. The tracked `doctor` fails such a lane on its catalog line; hub PR
  #26 holds the fix. The public backend (`https://openmarket.xyz`)
  answers `/api/v1` but refuses the lane's dev `Origin` with `403 Not
  allowed by CORS`; do not spoof the production origin to get past it.
- Guest emits a benign `401`; `:3000` down adds `[refresh-token] 502` and
  `http proxy error: /api/v1/... ECONNREFUSED`. None of these are the bug.
- The canvas is WebGL and invisible to the a11y tree — a snapshot alone can never
  prove the chart drew.
- **`[role=dialog]` is the wrong thing to count.** The guest signup modal, the one
  that actually eats clicks, carries **no** `role=dialog` at all — it is a bare
  `div.dialog-style.dialog-overlay` — so a bare `[role=dialog]` count never rises
  when it raises. Count `.q-dialog, .dialog-style, [role=dialog].open`: that union
  reads `1` while the modal is up and `0` once it is dismissed. (A clean desktop
  boot reads `0` on **both** counts; do not expect a standing `1` from a
  mobile-sheet component.) When something blocks a click, `agent-browser` also names
  the covering element (`covered by <div.dialog-style.dialog-overlay>`), which is
  the faster signal.
- **Three different buttons answer to the accessible name `Close`, and the matcher
  picks the wrong one.** A guest boot carries `objects-close-btn`,
  `outage-corner-card-collapse-btn` (the "We're fixing a problem" corner card) and
  `guest-signup-modal-close-btn`. `find role button click --name "Close" --exact`
  resolves to one of the first two, which sit UNDER the signup overlay, so the drive
  dies with `covered by <div.dialog-style.dialog-overlay>` and reads as the modal
  being undismissable. Dismiss it by testid, which is unambiguous:

  ```bash
  ./control-kiyotaka browser find testid guest-signup-modal-close-btn click
  ```
- **The signup modal is not the only overlay that blocks a mid-drive click.** Any
  guest-walled control (`promptGuestLogin`) raises the sign-in dialog in the same
  `.dialog-style.dialog-overlay` shell, since `4b8f78a775` a sheet with the
  extra class `login-signup-overlay`. Its visible heading is the walled
  feature's name (`Watchlist`, `Chart actions`, `Share your chart`: every
  title is sentence case since the design-system round, `authFeatures.*`) over
  `Sign in or create an account`; a testid listing of the overlay starts with
  `login-signup-welcome-spoken` and `auth-mascot` (driven 2026-11-04; the
  hidden `forgot-password-*` pane that used to come first is gone). Identify
  what is on top before dismissing: a
  `[data-testid=guest-signup-modal-close-btn]` probe tells the two apart — it is
  absent on the wall, present on the signup modal.
  **The wall has no close button, but `Escape` clears it.** It carries no close
  control in its button list, which reads as undismissable; pressing `Escape`
  takes `dialogStore.isAuthenticationDialogOpen` back to `false`, leaves the
  overlay count at `0`, and the very next click lands normally. Reloading the lane
  also works and costs a 45-115s re-boot, so reach for `Escape` first:

  ```bash
  ./control-kiyotaka browser press Escape
  ```
- **The ink tutorial's dismissal is permanent by any route.** X, Escape, the
  backdrop and a swipe all write the seen flag, so a second run on the same
  browser profile meets only the signup modal — a recipe that expects two
  overlays every time is wrong after the first run.
- **OI and FUNDING do not render on the default market — confirmed live.** The guest default is
  COINBASE BTC-USD, which is SPOT, and `isOiSupported`/`isFrSupported` are
  futures-only — so the live edge carries price, change and `24H VOLUME` only. A
  recipe that asserts `OPEN INTEREST` or `FUNDING / COUNTDOWN` on a default boot
  fails on a healthy lane. Switch to a perp (e.g. BINANCE.F BTCUSDT) to prove
  those two. At narrow widths the cells fold into `tb-ms-price-trigger`.
- **The signup modal now waits 15s after the last blocking surface.** A
  `GUEST_PROMPT_SURFACE_GAP_MS` of 15000 was added, so it does NOT raise the
  moment you dismiss the ink tutorial — allow 15s of no pointer or key input
  before concluding it is gone. The gate also treats the indicator and layouts
  dialogs as blocking.
- **The ink tutorial has input-sensitive gates.** It needs ~4s of no press or key
  and ~1.5s of no pointer movement, retries on a long interval, and never opens in
  a screenshot-render context — so a driver that clicks continuously can delay it
  indefinitely. Poll for `ink-tutorial` rather than assuming a fixed delay. Its
  "once per device" scope is localStorage for guests but per-account when signed
  in. `ink-tutorial-close` resolves on mobile too (the sheet reuses the testid).
- **The signup modal is no longer the first overlay a guest meets** (but on
  2026-11-18 the order was reversed: the signup modal was up at first
  candles and the ink tutorial raised once it was closed; clear whichever is
  on top by its own testid). A once-per-
  device `InkTutorialDialog` ("Draw by holding") arms shortly after first paint
  and sits in the SAME `.dialog-style.dialog-overlay` shell, so it blocks clicks
  identically — but it answers to a different testid, and probing the signup
  modal's returns `No element found by testid 'guest-signup-modal-close-btn'`,
  which reads as an undismissable modal. Clear it by its own handle, and expect
  the signup modal to raise the moment you do, because the tutorial was
  suppressing it:

  `ink-tutorial-close` is DESKTOP ONLY (mobile uses a sheet), and there is also an
  `ink-tutorial-got-it` button. The tutorial's card now carries
  `role="dialog" aria-modal="true"` while the shell stays `.dialog-style`, so the
  documented union still counts it — but a bare `[role=dialog]` count now rises
  for the tutorial and still not for the signup modal.

  ```bash
  ./control-kiyotaka browser find testid ink-tutorial-close click
  ./control-kiyotaka browser find testid guest-signup-modal-close-btn click
  ```

  Its card testids are `ink-tutorial`, `ink-tutorial-close` and
  `ink-tutorial-card-<tool>`. Two overlays in a row is the normal first boot, so
  re-read the overlay count after each dismissal rather than shooting.
  **The order is not fixed.** Driven 2026-10-27 on a fresh profile: the SIGNUP
  MODAL raised first, and the ink tutorial raised only after it was dismissed. A
  loop that reads the top overlay's testids and dismisses whichever is there
  (`ink-tutorial-close`, else `guest-signup-modal-close-btn`, else `Escape`)
  handles both orders.
- **The signup modal is time-gated, so an early screenshot is not proof it is
  gone.** It arms only after the first chart paint plus ~8s of visible time, then
  waits for ~2s idle. Poll past that window before deciding the coast is clear.
- **The latch is per TAB, and the modal burns the bar's day too.** Showing the
  modal writes a sessionStorage latch AND marks the prompt bar as shown for that
  local day, so a second drive in the same tab on the same day gets **neither**
  surface — not a bar. `control-kiyotaka browser open` lands in a fresh tab, which
  resets the latch and brings the modal back, which is why it can reappear
  mid-session after a reopen. `GuestSignupPromptBar` (non-blocking, different
  testids) is the only surface a MOBILE guest gets, and it arrives on the first
  eligible tick rather than a later day; on desktop it still needs a later local
  day, so a frame comparison across drives can be comparing two different
  surfaces.
- **The modal waits for you to get out of the way, then pops.** Its gate suppresses
  firing while any `.dialog-style` / `.q-dialog` is open, so it deliberately holds
  until the driver closes whatever it opened and then raises over the next step.
  That is the common way a mid-run capture photographs the modal.
- **A hidden page applies no live ticks.** The worker holds the batch and drains
  it on the visible flip, so the tail stays frozen while hidden and jumps on
  return. Toggling the feed while hidden can never draw lone bars; synthesize the
  damage instead (see Driving the wake heal).
- **A fresh worktree has no `.env.local`.** It is gitignored and lives only in the
  main checkout, so a lane started from a new worktree boots with no
  `VITE_DEV_TOKEN` and no backend proxy target. Driven 2026-10-27: the chart reads
  `Retrying data request...` and `Reconnecting…` forever, `rawData.length` stays
  `0`, and the console carries `Backend error: unauthenticated` from the gateway
  (`Error fetching main data`, `Initial candle fetch failed after chart wiring`)
  plus `[refresh-token] all retries exhausted` 502s. `doctor` stays green through
  all of it. Link or copy it in before `up`:
  `ln -s <main checkout>/.env.local .env.local`, then restart the lane. With it,
  the same lane drew 250 candles in about 30 s.
- **A wake stalls at the token refresh when the backend is unreachable.** Every
  wake refreshes first; with `VITE_BACKEND_PROXY_TARGET` down (Tailscale off on
  this machine) the refresh 502s and retries, the ring stops at `wake-received`,
  and no heal ever runs. Check
  `curl -X POST http://127.0.0.1:<lane>/api/v1/auth-v2/refresh-token` returns
  200 before any wake recipe.
- **`control-kiyotaka` is not in the product tree.** It is git-excluded there
  and a fresh clone or worktree lacks it; on 2026-11-01 the only copy outside
  the hub (`dev-notes/openmarket-landing-revamp/capture-app/`) hung on an
  iCloud read, so the wrapper was regenerated as the hub's tracked
  `bin/control-kiyotaka` beside this map (its delivery is the ordinary review
  path, not the map sync). It resolves the checkout from `KIYO_REPO` or the
  caller's `git rev-parse --show-toplevel`, takes `KIYO_LANE_PORT` and
  `KIYO_SESSION`, launches `node node_modules/vite/bin/vite.js --config
  qa/verification/vite.config.ts --host 127.0.0.1 --port <lane> --strictPort`
  with `VITE_BACKEND_PROXY_ORIGIN=http://localhost:8080`, and its `doctor`
  adds a `load` line and probes the backend through the lane's own `/api/v1`
  proxy instead of `:3000`. Without it, start the lane by that `node` command
  and record the pid.
- **The headless tab drifts to `visibilityState: hidden` mid-drive.** Driven
  2026-10-27: with one tab in the session, the page went `hidden` twice within
  ten minutes. `requestAnimationFrame` stopped, the footer UTC clock froze, and
  the app ran its hidden path while every `eval` kept answering. Screenshots
  still captured, which hides the problem. Read `document.visibilityState` before
  a capture, and bring the tab back with
  `./control-kiyotaka browser tab t1` (the tab id from `browser tab list`;
  `tab 1` is rejected, the id must be `t1`). A return after more than 60 s hidden
  is a real wake, so expect the wake chain in the ring. Re-confirmed 2026-11-01:
  the tab was `hidden` within a minute of `open`, the footer clock froze at
  `21:20:54` across three panel frames, and `tab t1` brought it back; the ring
  then logged 13 `lifecycle-hidden-return` rows over the pass. Again
  2026-11-18: the clock froze at `20:13:48`, the Orderbook opened with an
  empty body and no TPO hover card would show; `tab t1` brought the ladder and
  the card back. Again 2026-11-19: the Orderbook opened with only its column
  heads while `visibilityState` read `hidden`; `tab t1` filled the ladder.
  Again 2026-11-20: at least seven drifts in one pass. Two drives that
  failed once (an `Escape` that left the legend's `More` menu open, and a
  bare letter over the toolbar that opened nothing) were each followed by a
  `hidden` read and passed after `tab t1`. Read `visibilityState` and run
  `tab t1` before every drive step, not only before a capture.
- **The v2 gateway is a tailnet-only name; when it stops resolving, every live
  surface goes quiet while candles still paint (seen 2026-11-01).** From about
  21:55 UTC `tsdb-gateway.int.ore.kiyotaka.ai` returned NXDOMAIN from the
  system resolver and from `1.1.1.1` and `8.8.8.8`; only `100.100.100.100`
  answered (`10.1.1.10`), and `tailscale dns status` listed no split route for
  it. The lane then logged `v2 Streaming socket error` and `v2 Orderbook socket
  error` by the hundred, the ring filled with `v2-socket-error`, `-redial` and
  `-flip`, three wakes ended in `wake-failed`, `connection-status-chip` read
  `Reconnecting…`, OI and funding read `—`, and Tape and Orderbook stayed
  empty; the forming candle still ticked on the socket that survived. A reload
  drew 440 candles from the OHLCV cache (`ohlcv-cache-read`,
  `main-cache-painted-marked`) with no `cached-paint-veil`, because the cached
  tail was the current bar. (Those log and ring names left with the `/v2`
  wire in `1e9c978b51`; do not search for them now.) `doctor`'s `v2 gateway` line flipped to
  `UNREACHABLE`, so run `doctor` before reading an empty live panel as a
  regression, and never drive the wake heal during it: the heal needs the
  backfill.
- **On 2026-11-03 the gateway name stopped resolving through the system
  resolver while the tailnet answered it, and a resolver map in the browser
  was enough to drive.** About two minutes after `up`, `nc` and `curl` failed
  with `nodename nor servname provided` (getaddrinfo), while `nslookup
  tsdb-gateway.int.ore.kiyotaka.ai 100.100.100.100` and a plain `nslookup`
  both answered `10.1.1.10` and `curl --resolve
  tsdb-gateway.int.ore.kiyotaka.ai:443:10.1.1.10 https://…/` returned `302`.
  The page stuck at 1 bar with `Can't reach live data. Retrying...` and
  `v2 Streaming socket error`, and a re-run of `doctor` flipped `v2 gateway` to
  `UNREACHABLE`. Relaunching the session's browser with
  `--host-resolver-rules=MAP tsdb-gateway.int.ore.kiyotaka.ai 10.1.1.10`
  appended to the wrapper's software-GL args drew 250 candles in 30 s and kept
  every live surface working for the whole pass. The wrapper has no switch for
  extra args, so call `agent-browser --session "$KIYO_SESSION" --args
  "--use-angle=swiftshader,--enable-unsafe-swiftshader,--host-resolver-rules=MAP
  tsdb-gateway.int.ore.kiyotaka.ai 10.1.1.10" …` for every browser command of
  the run. A `control-kiyotaka browser …` call in between relaunches the
  browser without the map and lands on `about:blank`. `doctor` keeps reading
  `UNREACHABLE` because its probe uses the system resolver, so record that
  you drove past it. Read the address from `nslookup … 100.100.100.100` on the
  day rather than copying `10.1.1.10`. **On 2026-11-06 the tailnet resolver
  answered NXDOMAIN too**, and `10.1.1.10` still served the gateway
  (`curl --resolve tsdb-gateway.int.ore.kiyotaka.ai:443:10.1.1.10
  https://tsdb-gateway.int.ore.kiyotaka.ai/v2/` answered `400`, the websocket
  path without an upgrade). With that address in `KIYO_BROWSER_ARGS`, `doctor`
  passed and the lane drew live candles all pass. So try the last known
  address before calling the pass blocked.
- **`boot-connection-card` (driven 2026-11-18 on `cff04f9a01`;
  `2ad3af4310`).** `find testid footer-connection-btn click` opens the card:
  `connection-status-headline` `Connected`, `connection-status-help` `Orders
  and prices arrive on time.`, the root's `data-net` `good` (`slow` on a slow
  network) and `connection-leg-ping` `Ping 13 ms`. `trade-network-mark`, the
  slow-network mark on desktop ticket title bars, needs a trading session.
- **`boot-countdown` (driven 2026-11-19 on `413f86e5af`; `de94b0271b`).**
  The countdown is drawn on the canvas, so the proof is the pixel frame: the
  DOM corner `price-scale-corner-countdown` stays empty. With no stored
  choice the tag under the last price read `11:02` on the boot COINBASE
  BTC-USD 1h, `10:23` on INDEX DXY 1h and `38:40` on AAPL 1h. AAPL showed it
  because this seat leaves the stocks plane unrouted (see the README's
  Baseline preconditions), so no delayed tier applies. **Since `fc0f54ec54`
  a delayed feed shows the countdown too (source, not driven):** the engine
  reads a feed clock that is server time less the served delay (CME 10
  minutes, the stocks tape 15), so the tag runs out when the bar closes on
  the user's screen. No word or tooltip beside it says so yet.
  **Since engine `1329.115` (`67ecabd28f`, `aa3ffa1b18`; driven 2026-11-28
  on `511ce25e50`) the tag never reads `00:00` while the bar is open:** it
  reads `00:01` through the bar's last second and disappears at the close.
  On COINBASE BTC-USD 1m, frames named by the shell clock read `00:02` at
  `:58`, `00:01` at `:59.532`, nothing at `:00.246` and `00:58` at `:02`,
  with `rawData.at(-1)[0]` stepping to the new minute between the `:00`
  and `:01` reads. Take frames with millisecond names (a name per second
  keeps only the last frame of that second), crop the price axis (`sips -c
  900 90 --cropOffset 0 1350`), and read `document.visibilityState` first:
  a tab that drifted hidden stalls the live bar and the tag stays away for
  a minute or more. A weekly bar no longer reads `0d 00h` in its last hour,
  and the market events countdown rounds up the same way (source; the
  maintenance countdown is gone since `ea00ce5ff0`).
  The older claim here, that a delayed feed holds it off, is stale. Only a
  calendar interval (`1M`, `3M`, `6M`, `1Y`) still holds it off
  (`shownCandleCountdown` in `src/utility/chart/candle-countdown.util.ts`).
  **Driven 2026-11-20 on `7c937b0a1f`:** on HYPERLIQUID.F BTC, after
  `tb-interval-option-1M-btn` (26 bars) the price tag showed no countdown
  while `price-scale-corner-countdown` still read `aria-pressed` `true`;
  back on 1h the tag read `36:12`. The
  Super Search setting row and Apply to all charts read the same default
  (source). **Since `f7398d136e` the corner reads `aria-pressed` `false`
  while the countdown is held, and its tooltip says why** (source, not
  driven): `Not shown on this interval: its bars have no fixed close
  time.`, `Not shown while the last price label is off: the countdown is
  drawn inside it.`, and one line each for range and tick charts
  (`candleCountdownHeldHint` in
  `src/composables/chart/usePriceAxisSettings.ts`). Since `933199b3e8` a
  held countdown also takes no click: the price axis menu's
  `labels-countdown` row is greyed (`menu-item--disabled`,
  `aria-disabled` `true`, the same hint as its `title`) and a press on it
  or on `price-scale-corner-countdown` writes nothing and leaves the menu
  open, so the countdown comes back by itself when the hold lifts (the
  held previous close and pre/post rows no longer close the menu either;
  `flipUnlessHeld`). Recipe: pick `1M`, expect the corner `aria-pressed`
  `false` and the interval hint on hover; right-click the price axis,
  expect `labels-countdown` with `aria-disabled` `true`, press it and
  expect the menu still open; back on `1h` expect the countdown shown.
  Source only for the no-click rule (2026-12-20, `05209501ae`).
- **`boot-index-stand-in` (source on `511ce25e50`; live verification
  pending).** Open INDEX US500 on `1D` and pan back to the first bar:
  `window.tc[0].metadata[0].rawData[0][0]` should be the 2026-03-20 trade
  date, and US100's the 2025-12-03 one; a 1h chart should hold bars before
  2026-09-24, where it used to start. A first US500 bar on 2026-03-19 or
  earlier means the old start is still pinned. The answer is cached in
  `localStorage['kiyo:index-stand-in']` (`'1'` or `'0'`), and the table lives
  in `INDEX_OTC_STAND_INS` (`packages/wrun-chart-host/src/utility/chart/index-otc.leaf.ts`;
  product doc `docs/features/data/indices-otc.md`). Attempted 2026-11-28 on
  a no-session lane: the venue never listed (the guest flag table does not
  load without a session; under the `indices-otc` override the Indices tab
  answered `Network issue`), and `/chart/new?symbol=INDICES_OTC:US500` left
  BTC-USD open. It needs a guest JWT or a signed-in lane.
- **`boot-intent-warm` is removed (`a8935a39a2`; absence driven 2026-11-21
  on `92f4a841ef`).** `src/utility/chart/market-intent-warm.request.ts` is
  deleted and the symbol dialog, Super Search and the watchlist no longer
  warm a row under the pointer. With `__enableKiyoLazyLoadDebug()` and
  `__enableKiyoLazyLoadVerboseTicks()` on, the symbol dialog filled with
  `ETHUSDT` and two real `mouse move` calls resting on the `WBETH` row and
  then the `ETH` row (2.5 s each), the dump's 558 lines held no row whose
  `details.lane` is `market-intent` and no `dispatched`, `fetched` or
  `fresh-skip` line. The recipe below is the 2026-11-20 one, kept for the
  ring's handles; it no longer reproduces.
  **As driven 2026-11-20 on `7c937b0a1f` (`de79b1d733`, `0d9aee7ad3`,
  `b27e0f8d6c`).** The only observable was the debug ring.
  `eval "window.__enableKiyoLazyLoadDebug()"`, then
  `eval "window.__enableKiyoLazyLoadVerboseTicks()"`: without verbose ticks
  the dump folds a second's `interval-prefetch` rows into one
  `kscript-tick-rollup` count with a single exemplar, so `dispatched` and
  `fetched` are lost. `window.__dumpKiyoLazyLoadDebug()` returns a string of
  JSON lines; match the rows whose `details.lane` is `market-intent`. Open
  the symbol dialog, fill `ETHUSDT`, and move the pointer onto a row with
  two real `mouse move` calls (rows are `[data-flat-index]`; the first sat
  at `594 334`). Read: `dispatched` then `fetched` for `BINANCE` `WBETHUSDT`
  `1h`, and on the first row `dispatched` then `fresh-skip` for
  `BINANCE_FUTURES` `ETHUSDT` `1h` (it had been warmed a moment before).
  Moving between rows logged `aborted` with `reason` `superseded`. A
  `mouse down`, `mouse up` on the row logged `kept` with `reason` `press`
  and the chart switched to BINANCE.F ETHUSDT. Turn the ticks off after
  (`__disableKiyoLazyLoadVerboseTicks()`). Not driven: the Super Search
  cursor's warm (`kept`, `pick`), the `ineligible` rows for a stock or CME
  row, a touch pointer (`pointer-gated`), and the `switch-prefetch-join`
  ring the product doc names (no such row was in the dump).
- **`boot-glide` (`0cb582eb9f`, `02de83a38a`; driven 2026-11-20 on
  `7c937b0a1f`).** Sample the view each frame with a
  `requestAnimationFrame` loop over `window.tc[0].lastProcessedRange`
  (`startKey`, `endKey`). Drag the plot back (`mouse down` at `600 450`,
  moves to `900 450`, `mouse up`): the range read `325..580` and
  `chart-nav-scroll-latest` appeared. `press "Alt+Shift+ArrowRight"` with
  Lite charts off stepped `348`, `367`, `381`, `390`, `394`, `395..649`
  over about 500 ms, and the Latest button left at the end. **With Lite
  charts on, which is this lane's own default, the same press cut in one
  step** (`86..341` to `145..399`): the glide is off under the
  fewer-frames lever (source: also on heatmap and volume-candle plots, with
  OS Reduce Motion, and past three spans). Turn Lite off through
  `light-charts-chip` then `light-charts-turn-off`, and back on through the
  Performance page (see `set-lite`). The nav overlay buttons
  (`chart-nav-scroll-left`, `-right`, `-zoom-in`, `-zoom-out`, `-reset`)
  were covered by the canvas for a `find testid` click; `mouse wheel` did
  not move the range. Not driven: `Reset view` (`Alt+R`), a far target's
  cut, and the Auto ease.
- **`boot-footer-session` (driven 2026-11-19 on `413f86e5af`;
  `5b02dfdcb9`).** The session word is a menu button, not a flip. On AAPL 1h,
  `footer-session-toggle-btn` (text `RTH`, `aria-label` `Regular hours`,
  `data-session` `regular`, `aria-haspopup` `menu`) opened
  `footer-session-menu` (`role=menu`) with `footer-session-menu-row-regular`
  (`RTH · 09:30 to 16:00 New York`, `aria-checked` true) and
  `footer-session-menu-row-extended` (`ETH · 04:00 to 20:00 New York`).
  Picking ETH set `data-session` `extended` and the word `ETH`, and the chart
  reloaded (252 to 254 bars). A session the interval cannot use is disabled,
  with a caption that it needs an intraday interval (source,
  `FooterChartSessionMenu.vue`). `footer-back-adjust-toggle-btn` needs a CME
  continuous chart, which this seat cannot open. Since `7ef0ab4bc6` a pane's
  B-ADJ choice is kept per pane in localStorage `chart.backAdjustMemory`
  through a detour to another market (source).
- **A yellow strip replaced the chip (driven 2026-11-06 on `8bcd72f8f5`;
  `b2623958e8`, waits from `c16de1bf2e`).** `connection-strip`
  (`src/components/banners/ConnectionStrip.vue`, mounted in `ChartArea.vue`;
  since `22fc0cede7` also on the phone's Chart tab, where 30 s of `long`
  reloads the page once with a 5 min cooldown) carries `data-state` and the
  children `connection-strip-lead` and `connection-strip-body`:

  | `data-state` | Lead | When |
  |---|---|---|
  | `stall` | `Your network is slow` | degraded for 15 s (was 3 s) |
  | `offline` | `You're offline` | the browser is offline, confirmed for 3 s |
  | `long` | `Still reconnecting`, plus `connection-strip-reload` (`Reload`) | 30 s into the stall, or at once when nothing retries |
  | `back` | `Back to live` / `Caught up.` | for 2 s after recovery |

  The footer's Wi-Fi meter turns amber after 5 s pending and a pane's live
  label waits 5 s. Since `1e45e23e73` the strip says reconnecting only on
  transport evidence (a down socket, a failed dial, a stalled worker), never
  on a tab-return catch-up, and since `69247f4c27` a socket found dead on a
  tab return is said at once (source). The `stall` and `long` waits were
  not driven until 2026-12-06: they need a socket that stays silent, not
  `set offline`.
  **Live 2026-12-06 on `f3e42e8cc2` (a no-session lane whose live feed
  never ticked):**
  (Read on `be62323078`: the grey banner no longer draws for a lost
  network, only the strip does; the banner is left for a terminal error
  or `Can't reach OpenMarket's servers right now. Retrying
  automatically…`, source.) A poll every 3 s from `openTab` read nothing at 0 s; at
  12 s `grayscale-notification-banner` (`Connection lost. Reconnecting… the
  chart will catch up automatically.`, then `Version: 1.77.695 · Workspace
  ID: guest-workspace · Feed: ap-sin4, ap-sin4(book)` and `Copy`) with the
  canvas grey; since `6da97b450d` that line names the page's build id
  instead of the frozen package version, which a lane reads as
  `local-<id>` (the lane's HTML set `__kiyoBuildId="local-mxjq1s2u"` on
  2026-12-12, `4feda540a8`; the banner itself not driven); at 15 s `connection-strip` `stall` (`Your network is slow` /
  `Reconnecting to live data. Your chart catches up on its own.`); at 30 s
  `long` (`Still reconnecting` / `Your network is not responding. Reload
  usually clears it.` and `Reload`), unchanged to 106 s. The strip sits
  under the grey banner, above the ticker bar. `live-stopped-capsule` never
  mounted and no cell carried `.live-stopped`: the strip outranks it.
  Live 2026-11-07 on `dced88e06a`: `offline` within 6 s and `back` (`Back to
  live` / `Caught up.`) within 1 s of `set offline off`, but **`back` stayed
  up for over 20 s while the tab had drifted hidden**, and the node was gone
  the moment the tab was re-fronted. Read `document.visibilityState` before
  calling a stuck `back` a regression. Since `6a61d91e3d` a stall of 3 s or
  more that clears inside the 15 s wait is reported as a quiet episode, with
  nothing on screen (source).
  Live 2026-11-06: `./control-kiyotaka browser set offline on` raised
  `offline` (`You're offline` / `The chart catches up when your connection is
  back.`) at the 5 s poll (none at 4 s); `set offline off` showed `back`
  within 1 s. On 2026-11-05: `offline` within 2 s; `set offline off` showed
  `back` for about 2 s and then no node. When the
  gateway name stopped resolving the strip stood at `long` with the Reload
  button. `connection-status-chip` was absent the whole time:
  `ConnectionStatusChip.vue` shows only when the strip does not, so on desktop
  the chip bullets below describe the mobile shell. A healthy lane has neither
  node. The same commit embeds the data worker in the bundle, so it starts
  without a separate download. Since `af8856d595` any worker message counts as
  liveness, and an `exhausted` worker that stayed silent gets one more
  replacement every 300 s of visible time (source).
- **The connection chip has a `Slow network` state and a worker watchdog
  (source, `0c4e1493f7`, `7e92b90d2f`; read on `215896e614`, not driven).**
  `useConnectionLatency.ts` adds the status `slowNetwork` (label `Slow
  network`) while `dataWorkerHealth` is `slow`; `stalled` and `replacing` read
  `reconnecting` and suppress `connection-status-reconnect` (the button needs
  the worker `ok`), and `exhausted` reads `disconnected` with
  `connection-status-reload`. The watchdog
  (`src/utility/perf/data-worker-watchdog.util.ts`) replaces a data worker
  silent for 30 s of visible time or without its implementation for 40 s. Its
  commit says it is on in production and opt-in in dev, so a lane may never
  show it. Since `734d51a814` the chip shows one glyph per state, read from
  its `data-glyph` (`signal-none` connecting, `signal-weak` for `slowNetwork`
  and high latency, `retry` reconnecting, `signal-off` offline, `alert`
  disconnected) with a tone class `conn-chip--<tone>`, and a slow start also
  reads `Slow network`; since `c16de1bf2e` a degraded state must last 15 s
  before the chip shows, the strip's own rule (source). A healthy guest lane has no `connection-status-chip` node at all
  (driven 2026-11-04).
- **Boot shows one loader now (source, `d4c822292e`, `c798f8a110`; driven
  2026-11-01).** The `index.html` start screen (`#skeleton-loader`) stays up
  until the first candles paint (`skeleton-loader:route-painted`, `.sk-cut`
  removes the fade), `ChartLoadingOverlay` leaves the DOM in the same update,
  and the strips whose input lands after the first paint keep their boxes. Live:
  by the time `rawData.length` passed 50 the skeleton was gone and no
  `chart-loading-overlay` existed. A frame with the skeleton over drawn candles
  is a bug, not timing.
- **The page dials the `/v3` gateway only (source, 2026-12-27 on
  `9ba696da18`).** Since `1b7d80fd72` and `1e9c978b51` there is no `/v2`
  socket, no `gateway-v3` flag, no override and no fallback, for a guest or
  an account; the old `kiyo:gateway-v3` and `kiyo:gateway-v3-off` keys are
  removed at the first flag answer. A bounced read leaves `v3-read-bounced`
  in the ring, and a lane that never opens fails with `data plane unavailable
  (gate acquire timeout on <lane>)`. A production build reads the `/v3` host
  from orange (`kiyotaka:v3-endpoint`); a dev lane dials the `/v3` twin of
  the host in `VITE_V2_WEB_SOCKET_DOMAIN`, so that variable, the host map
  and `doctor`'s `v2 gateway` line still apply. Driven 2026-11-26 on
  `1d1a3e1410`, a guest JWT: a capture of a reload's sockets read one
  `/v3/?dial=…` at 3.1 s and no `/v2/`. Read a `—` in the live edge as
  a silent lane, or as a hidden tab (on 2026-11-05 the ticker's price slot read
  `—` while the tab was hidden and the price as soon as it was re-fronted).
- **The candle cache was reset once (source, `a3f815101e`).** The OHLCV cache
  database moved to version 5, so the first load of a browser profile on this
  tree drops the old store and boots cold (no `ohlcv-cache-read`); reloads after
  that read the cache again.
- **Left pans after a symbol switch keep loading (source, `47056ca94c`,
  `7268a45a6c`, `bf5f78f037`, `120d5d5d32`; not driven).** The engine's
  lazy-load boundary resets on every switch (`lazy-load-left-boundary-reset`),
  a pan swallowed behind a switch's held gate slots is replayed
  (`lazy-load-round-unsent`), and the left-exhaustion latch is shared by index-
  and time-mode rounds (`lazy-load-left-exhausted`, 60 s TTL, released by a
  socket reopen or a wake). Proof would be `rawData.length` growing on a wheel
  pan left after a same-interval switch; the gateway outage took the slot.
- **A guest boot may show no overlay at all for a while.** On 2026-11-01 the
  first candles arrived with the overlay union at `0`; the signup modal came up
  about two minutes in (`guestVisitCount` 1, `modalShownThisSession` false until
  then) and the ink tutorial AFTER it, during the first dialog drive. Read the
  top overlay before every click; `dismiss` nothing on faith. On 2026-11-02 the
  signup modal (`guest-signup-prompt-modal`) was up about 20 s after the first
  candles and no ink tutorial appeared on the reused browser profile.
- **The connection chip carries Reconnect and Reload buttons now (source,
  `e2967128e2`; read on `a4488341f6`, absent on the healthy lane).**
  `connection-status-chip` (`src/components/common/ConnectionStatusChip.vue`)
  is `role="status"` with a `data-status` attribute and ignores pointer events
  itself; inside it `connection-status-reconnect` (`Reconnect`) renders when
  the status is `reconnecting`, the candle socket is not `open`, the last
  failure is not a kick and at least one establish timed out or failed
  (`reconnectEligible` in `useConnectionLatency.ts`), and
  `connection-status-reload` (`Reload`) after a Reconnect whose dial also
  expired, and since `0c4e1493f7` also when the data worker is `exhausted`
  (see the watchdog bullet). The chip shows after 2 s of degraded state and hides a cold-boot
  `reconnecting` until the first healthy observation unless the reach state is
  `unreachable`. Reconnect marks the edge host suspect and writes the ring
  event `v2-socket-route-forced`; every dial writes `v2-socket-route` (`slot,
  route, reason, host, suspectUntil, pinnedUntil`) and localStorage
  `kiyotaka:v2-route` persists the edge-or-direct decision. Console warnings
  start `Connection chip:` and `Reconnect:`. On a healthy lane the chip is
  absent (`null`), so a guest lane proves only absence; an outage like the
  2026-11-01 one is where the buttons appear.
- **A window cell's loader names the window (source, `301ef7e764`).**
  `chartArea.loadingWindow` = `Loading {name}...` applies to wrun window cells
  only and falls back to `Loading indicators...`; a plain chart still reads
  `Loading chart...` and `Loading candles...`, and `pane-loading-overlay.util.ts`
  keeps a window cell from ever showing those. The OI fallback stamp is gone
  from the options heatmap chip. `584eae0ca8` stops re-downloading held rows
  (`main-cache-reserve.util.ts`, `overlay-held-source.util.ts`; ring
  `main-fetch-reserve-ineligible`, `main-cache-reserve-released`, and
  `main-fetch-reserve-miss` or `-served` only on a warm reopen); none seen on
  a cold boot.
- **The hidden tab, re-confirmed 2026-11-02, and the Orderbook is its canary.**
  The tab read `hidden` within a minute of `browser open` and again after
  every later `open`; the footer clock froze (`21:13:34` across four panel
  frames), the Tape kept printing, every `eval` answered, and the Orderbook
  never mounted `orderbook-canvas` until the tab was fronted (40 s on ETHUSDT,
  24 s on SOLUSDT; 5 s once visible). A `tab t1` sent straight after an `open`
  did not take; `browser tab` (the list) and then `tab t1` did, so read
  `document.visibilityState` back before trusting it. See [right-side
  panels](./right-side-panels.md).
- **Two routes outside the chart, driven 2026-11-02.** `/chart/clip/<id>` is
  the only clip surface a guest reaches ([clip guest page](./clip-guest-page.md));
  without the `/chart/` base vite answers with its base-URL hint page instead
  of the app. `/chart/board/clips` sent a guest back to `/chart/`; since
  `0654a60cb7` it is rewritten to `/chart/home/clips`, behind
  `om-social-network` (source). Either
  `open` reloads the tab, so dismiss the overlays and re-front it before the
  next chart drive.
- **A no-session lane's price can stand still under a healthy connection
  card (seen 2026-12-23, unsettled).** COINBASE BTC-USD held `45,474.85` for
  about nine minutes on a visible tab while `footer-connection-btn` read
  `Connected` and `Orders and prices arrive on time.` and no strip showed;
  an interval switch brought fresh bars. BINANCE BTCUSDT's Tape printed
  each second on the same lane, so use it for live proofs. Repeat with a
  guest token before calling it a product fault.
- **A no-session lane does not keep its interval over a reload** (driven
  2026-12-23: `1m` and `100R` both came back as `1h`), so what a range or tick
  chart restores (`bfc95dcc6f`, `97c8e3e70c`) needs a signed-in session.
