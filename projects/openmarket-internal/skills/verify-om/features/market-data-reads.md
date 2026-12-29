# Market data reads

*Re-driven in part 2026-12-30 (nightly), tree `6d2c4fe4d` (origin/main, v0.519.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`). Driven: `points` at 30 minutes (#3138, first proof); the retired `POLYGON_INDICES` refusal, words unchanged. Not driven: the metric verbs at 30 minutes, an account's data. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261230/r1/` (`cli/09i.txt`, `cli/18b-polygon.txt`).*

*Re-driven in part 2026-12-29 (nightly), tree `ce58e6482` (origin/main, v0.515.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`). `points` on `BINANCE_FUTURES`, the `CFD_OTC` refusal (`license_display_only`), `enum`, and `tenors`, which still answers 500 (known gap). One line reference moved. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261229/r1/` (`cli/02-*`, `cli/04-*`).*

*Re-driven in part 2026-12-24 (nightly), tree `a7b07b678` (origin/main, v0.513.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`). `cfd-display-only` only (#3071), first drive, on the CLI and MCP stdio; and `markets` with `--raw-symbol`, which filters nothing (known gap). Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261224/r1/` (not published to 8098) (`cli/60-*` to `cli/65-*`, `cli/a1-*`, `cli/a4-*`, `cli/a5-*`).*

*Re-driven in part 2026-12-23 (nightly), `live-subscribe` only (#3051), tree `442ad7834` (origin/main, v0.512.0+internal), guest lane on 18120 through `bootstrap.internal.ts`. The dial, the refusals and the argument checks are live; no price frame was received. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261223/r1/` (`cli/10-*`, `cli/64-*` to `cli/71-hosts.txt`)*

*Re-driven 2026-12-22 (nightly), tree `84ba691c6` (origin/main, v0.512.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`). The core reads with no drift: `enum`, `coins`, `exchanges`, `points`, `resolve`, `metric list|get|series|screen`, `markets` with the HIP-3 name search, and `--until` (epoch seconds refused, 1 day back answered, 7 days back `tier_forbidden`). `tenors` still answers `server_error` 500. Not re-driven: the transport settings, options, venue reads. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261222/r1/` (`cli/10-*` to `cli/22-*`).*

*Re-driven 2026-12-11 (nightly), tree `db6b2c691d` (origin/main, v0.511.0+internal), guest lane on 18160 through `bootstrap.internal.ts`. The daemon's own guest mint failed at boot (`no API key and guest mint failed; reads retry minting per tick`, doctor `api_key fail`); the first `coins` minted the key and the daemon took it. First live proof of #2729 (the v2 socket removed): `config set data.transport v2` exits 2 `om: data.transport must be one of: rest, auto, v3.`; `config get data.transport` reads `rule: rest or auto or v3`, `default auto`, and its description ends `A stored v2 (the retired socket) reads as auto`; `status` reads `Data feed:  transport auto (HTTP on an API key, the v3 socket on a sign-in; default) · v3 socket closed · HTTP fallbacks 0`, also with `OM_DATA_TRANSPORT=v2` on the call; `status --format json` `data_transport` has `socket_v3` and no v2 `socket` field, and `points` counts only `rest` and `v3`. Re-read on the guest's HTTP path: `block-sizes --type BLOCK_BOOK_SNAPSHOT_AGG --exchange BINANCE_FUTURES --raw-symbol BTCUSDT` (`{"blockSizes":[5]}`), `points` on `BINANCE_FUTURES BTCUSDT`, `coins`, `exchanges`. Not driven: the sign-in reads #2729 re-routes and its two new refusals, and the v3 block-size rows (#2878, #2946), all of which need a sign-in or `data.transport v3`.*

*Re-driven 2026-12-05 (nightly), tree `33df98e9cb` (origin/main, v0.508.1+internal), guest lane on 18156 through `bootstrap.internal.ts`, no guest 429. First live proof of #2928 (`metric-windows`): `metric get --until` and `metric series --since/--until` in `--help`; `--until 1764000000` exit 2 `invalid_query` `until '1764000000' looks like epoch seconds; it takes epoch milliseconds.`; `--until 2999-01-01` `is in the future.`; `--until bogus` `is not an instant.`; `--since '1h ago' --until '2h ago'` `since is not before until.`; `metric get … --until '1d ago'` answered `asOf` one day back; `--until '7d ago'` on the guest plan exit 2 `tier_forbidden` (`time range exceeded`); `metric series --since '3d ago' --until '2d ago'` answered one day of bars with `asOf` at `until`; `--interval 1m --since '12h ago' --until '1h ago'` read 499 bars with `window_note` `The window holds 660 bars; the newest 499 were read.`; over MCP stdio `metric_series` with `since:"1764000000"` gives the same epoch-seconds refusal. Also re-driven: `coins`, `exchanges`. Not driven: the token supply `reads now only` refusal. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261205/r1/` (`g-metric-*.txt`, `g-mcp-full-2.json`).*

*Re-driven 2026-12-02 (nightly), tree `3d72c81c6f` (origin/main, v0.501.0+internal; contracts 5.81.0), guest lane on 18152 through `bootstrap.internal.ts`, no guest 429. First live proof of #2820: `enum --domain exchange_id` `total: 147` (`--query KALSHI` finds it, `--query FTX` nothing); `exchanges` 45 with no `unselectable` field; `points` on `FTX` `venue_no_data`, on `POLYGON_INDICES` `venue_not_served`, on `KALSHI` and `NOPE` the Data API's own `Bad Request`. Also `coins`. Not re-driven: `markets`, MCP, `tenors`, `metric screen`, the v3 transport. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261202/r1/` (`cli/02-*`, `cli/11-*`, `cli/14[0-8]-*`).*

*Re-driven 2026-12-01 (nightly), tree `0cdd5aa108` (origin/main, v0.501.0+internal; contracts 5.79.0), guest lane on 18150 through `bootstrap.internal.ts`, no guest 429. First live proof of #2576: `enum --domain exchange_id` 49 values with the eleven new venues; `exchanges` 45 with 13 unselectable and none of the new ones; `points` on `LIGHTER`; `markets --exchange LIGHTER` and `KRAKEN` on the CLI and over MCP `markets`; `points --exchange POLYGON_INDICES` `venue_not_served`. Not re-driven: `tenors`, `metric screen` (#2794's `universe` paging fields, #2805), options IV and skew on `BULLISH` and `DERIVE`, the v3 transport. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261201/r1/` (`cli/exchanges.txt`, `cli/enumx.txt`, `cli/lighter.txt`, `cli/mk*.txt`, `cli/poly.txt`, `cli/mcp-markets.txt`).*

*Verified 2026-11-27 (nightly), tree `68d49523c` (origin/main, v0.498.1+internal), guest lane on 18184 through `bootstrap.internal.ts`, booted with no guest 429. The new `data-transport` sub-feature, live: the four settings' defaults and refusals, a guest's candle read served on `data.transport v3`, `transport_fallback_off` on a `TPO_AGG` read under `data.fallback off`, `data.port off` still answering, and the daemon's `Points:`, `Shadow v3:` and `Mismatch:` rows from a condition watch's reads. Not driven: a sign-in's v3 default (#2728), the v2 stream, the `(points, v2 stream)` error suffix and the GUI's requests on the port (#2645). Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261127/r1/` (`cli/data-*.txt`, `cli/status-*.txt`).*

*Re-checked 2026-11-24 (nightly), tree `26d502c689` (origin/main, v0.496.0+internal), guest lane on 18188 through `bootstrap.internal.ts`. `coins`, `exchanges`, `markets` and `enum --list` (`exchange_id` 38) answered; `tenors` is still 500 `server_error`; `hyperliquid dexes` lists the HIP-3 dexes and `hyperliquid balance` exits 4 `Hyperliquid is not paired.` Not re-driven: `points`, the v3 refusals, Polymarket. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261124/r1/` (`cli/breadth/31-*`, `cli/breadth/35-*`).*

*Re-driven 2026-11-22 (nightly), tree `01482928a5` (origin/main, v0.496.0+internal), guest lane on 18188 through `bootstrap.internal.ts`, the guest sign-in minted at boot. `coins`, `exchanges`, `enum`, `metric list` (65 metrics), `block-sizes` (310 sizes), `resolve BTC` (bound to Hyperliquid `BTC perp`, `match: exact`), `points --type TRADE_SIDE_AGNOSTIC_AGG --exchange BINANCE --raw-symbol BTCUSDT --interval 1h --lookback 3h`; `tenors` still answers 500 `server_error`. New `venue-reads` sub-feature, first live proof: `hyperliquid dexes` lists ten HIP-3 dexes with no pairing; `hyperliquid balance` and `polymarket-account balance` exit 4 `venue_not_paired`; `polymarket platform-summary` and `polymarket leaderboard` exit 2 `tier_forbidden` for a guest; `normalized-symbols` with no `--type` exits 2 `invalid_options`; `option-chain DERIBIT BTC` and `instruments BINANCE_FUTURES BTCUSDT` exit 2 `invalid_query` off the v3 transport. Not re-driven: `markets`, `symbols`, `usage`, `metric get|series|screen`, the v3 transport, expiry filters. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261122/r1/` (`cli/31-*`, `cli/84-points.out`, `cli/91-*`).*

*Re-driven 2026-11-21 (nightly), tree `3c4839c59d` (origin/main, v0.496.0+internal), guest lane on 18188 through `bootstrap.internal.ts`, the guest sign-in minted at boot. `coins`, `exchanges`, `markets --symbol-filter BTC --page-size 2`, `usage` (600 a window, 300,000 a day), `block-sizes`, `metric list`, `points … --interval HOUR --lookback 3h`; a 9-day `points` read is `tier_forbidden` (`time range exceeded`); `tenors` still answers 500 `server_error`. Not re-driven: the v3 transport, expiry filters, Polymarket reads. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261121/r1/` (`cli/10-md-*`).*

*Re-driven 2026-11-20 (nightly), tree `ba18e48ef3` (origin/main, v0.496.0+internal), guest lane on 18188 through `bootstrap.internal.ts`, the guest sign-in minted at boot. `coins`, `exchanges`, `markets --symbol-filter BTC --page-size 2`, `usage` (600 a window, 300,000 a day), `block-sizes`, `metric list` and `points --type TRADE_SIDE_AGNOSTIC_AGG --exchange BINANCE_FUTURES --raw-symbol BTCUSDT --interval HOUR --lookback 3h` returned live data. First live proof of the guest history depth #2600 states (7 days): `--interval DAY --lookback 6d` answers and `--lookback 9d` is `tier_forbidden` `403 Forbidden: time range exceeded`. `--type OHLCV` is still `is not a valid value`, `tenors` still 500, and `instruments` without `OM_DATA_TRANSPORT=v3` is `invalid_query`. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261120/r1/` (`cli/51-market-data.txt`, `cli/54-guest-history-depth.txt`).*

*Re-driven 2026-11-17 (nightly), tree `8e350d253a` (origin/main, v0.495.0+internal), guest lane on 18188; the guest sign-in answered 429 at boot and minted at 20:05Z. First live proof of #2493's expiry filters on the v3 catalog (`instruments-expiry`): under `OM_DATA_TRANSPORT=v3`, Deribit BTC puts between 2026-12-01 and 2026-12-26 are the `25DEC26` contracts; `--expiry-max 2026-12-25` keeps the 08:00 UTC expiry and `2026-12-25T00:00:00Z` drops it; `--option-type` and the strike range are applied; a millisecond epoch and a non-date are refused before any read, and month 13 after it. The HL flattened heatmap (#2513) is `tier_forbidden` for a guest on both transports. Not re-driven: the other reads in this file. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261117/r1/` (`cli/instruments-expiry.txt`, `cli/instruments-v3.txt`, `cli/hl-flatten.txt`).*

*Re-driven 2026-11-11 (nightly), tree `0ad4768f66` (origin/main, v0.494.0), guest lane on 18181, booted with no guest 429. `coins`, `exchanges`, `enum`, `markets --exchange BINANCE_FUTURES`, and `points --exchange BINANCE_FUTURES --raw-symbol BTCUSDT --type TRADE_SIDE_AGNOSTIC_AGG --interval HOUR --lookback 3h` all returned live data; `points` without `--lookback` exits 1 `required option '--lookback <duration>' not specified`. Not re-driven: `instruments`, `option-chain`. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261111/r1/`.*

*Re-driven 2026-11-10 (nightly), tree `c9bc93a355` (origin/main, v0.493.1), guest lane on 18143, booted with no guest 429. `coins`, `exchanges`, `enum`, `points --type TRADE_SIDE_AGNOSTIC_AGG --exchange BINANCE --raw-symbol BTCUSDT --interval 1h --lookback 3h`, `resolve BTC` (bound `HYPERLIQUID_FUTURES`), all exit 0 with live data. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261110/r1/` (`cli/`).*

*Re-driven 2026-11-09 (nightly), tree `5bfa0ccf6` (origin/main, v0.492.0), guest lane on 18143, booted with no guest 429. `coins`, `exchanges`, `markets --exchange BINANCE`, `points --type TRADE_SIDE_AGNOSTIC_AGG --exchange BINANCE_FUTURES --raw-symbol BTCUSDT --interval HOUR --lookback 3h`. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261109/r1/` (`cli/30-33`).*

*Re-driven 2026-11-08 (nightly), tree `5590b4d1c` (origin/main, v0.492.0), guest lane on 18141, booted in 2 s with no guest 429. `coins`, `exchanges`, `markets`, `points --type TRADE_SIDE_AGNOSTIC_AGG --exchange BINANCE --raw-symbol BTCUSDT --interval 1h --lookback 3h` (without `--lookback` it exits 1 `required option`), `enum --domain exchange_id` 38. Not re-driven: `tenors`, `symbols`, the Polymarket reads. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261108/r1/` (`cli/52-56`).*

*Re-driven 2026-11-07 (nightly), tree `05f450fc5` (origin/main, v0.492.0), guest lane on 18141, booted with no guest 429. `coins`, `exchanges`, `points --type TRADE_SIDE_AGNOSTIC_AGG --exchange BINANCE --raw-symbol BTCUSDT --interval 1h --lookback 3h`, `resolve BTC` (`HYPERLIQUID_FUTURES`), `markets --symbol-filter BTC --page-size 3`; `markets --exchange BINANCE_FUTURES --page-size 0` returned all 806 rows with no `page` key (the chat lane pages the same read since #2330 and #2389; see [the agent panel](./agent-panel.md)). Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261107/r1/` (`cli/50-55`, `cli/98`).*

*Re-driven 2026-11-06 (nightly), tree `50fcc594b` (origin/main, v0.492.0), guest lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), booted at 19:18Z with no guest 429, host load average 10 falling to about 3.3. `coins`, `exchanges`, `resolve BTC` (`HYPERLIQUID_FUTURES` `BTC perp`, `exact`), `points --type TRADE_SIDE_AGNOSTIC_AGG --exchange BINANCE --raw-symbol BTCUSDT --interval 1h --lookback 3h`, `markets --exchange HYPERLIQUID_FUTURES --symbol-filter GOLD` (`HYPERLIQUID_HIP3 xyz:GOLD`), `enum --domain exchange_id` (38). `points` without `--lookback` exits 1 (`required option`); `markets` has no `--limit`. Still failing: `tenors` 500, `--exchange BYBIT_FUTURES` `is not a valid value`. Evidence: `http://127.0.0.1:8098/vom-nightly-20261106/r1/` (`cli/points*.txt`, `cli/tenors.txt`, `cli/markets-hip3.txt`).*

*Re-driven 2026-11-05 (nightly), tree `3a0ea623e` (origin/main, v0.492.0), guest lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), booted in 2 s at 19:19Z with no guest 429, host load average about 4.4. `coins`, `exchanges`, `resolve BTC` (`hyperliquid` perp, `exact`), `points --type TRADE_SIDE_AGNOSTIC_AGG --exchange BINANCE … 1h 3h`, `enum` (`exchange_id` 38). Still failing as recorded: `tenors` 500, `points --exchange BYBIT_FUTURES` `is not a valid value`. Not re-driven: `instruments`, `option-chain`, Polymarket, HIP-3. Evidence: `http://127.0.0.1:8098/vom-nightly-20261105/r1/` (`cli/coins.out`, `cli/points.out`, `cli/tenors.out`).*

*Re-driven 2026-11-04 (nightly), tree `9acb5fb56` (origin/main, v0.491.0), guest lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), booted in 2 s at 19:19Z with no guest 429, host load average about 3.5. `coins`, `exchanges`, `points --type TRADE_SIDE_AGNOSTIC_AGG --exchange BINANCE_FUTURES --raw-symbol BTCUSDT --interval HOUR --lookback 6h`, `resolve BTC` (Hyperliquid exact perp), `markets --exchange HYPERLIQUID_FUTURES --symbol-filter GOLD` (`HYPERLIQUID_HIP3 xyz:GOLD`), `points --type TRADE_SIDE_AGNOSTIC_AGG --exchange POLYMARKET --raw-symbol will-bitcoin-dip-to-55000 --lookback 24h` exit 2 `invalid_query` (`keyed by condition id (0x + 64 hex)`; the call needs `--type` and `--lookback` before it reaches that check). `enum --domain exchange_id` lists 38 values, with `CBOT`, `NYMEX` and `COMEX` new (#2283). Still failing: `tenors` 500, `points --exchange BYBIT_FUTURES` `Bad Request`, `points --type TPO_AGG` 500. Evidence: `http://127.0.0.1:8098/vom-nightly-20261104/r1/` (`cli/105`, `cli/180-188`).*

*Re-driven 2026-11-03 (nightly), tree `777ee7f21` (origin/main, v0.488.0), lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 2.8; the first `up` died on a guest sign-in 429 (35 minutes) and the lane booted in 3 s at 19:55Z. `coins`, `exchanges`, `points` (BTCUSDT hourly), `resolve BTC` (Hyperliquid exact perp), `resolve "bitcoin dip to 55000"` (a Polymarket candidate with its condition id), `metric list`. New: `markets --exchange HYPERLIQUID_FUTURES --symbol-filter GOLD` returned `HYPERLIQUID_HIP3 xyz:GOLD` and `HYPERLIQUID_FUTURES PAXG`, `--symbol-filter SP500` two HIP-3 rows (`xyz:SP500`, `mkts:US500`), the unfiltered browse 100 core rows only (#2260); `points --exchange POLYMARKET --raw-symbol will-bitcoin-dip-to-55000` exit 2 `invalid_query` (`keyed by condition id (0x + 64 hex)`, hint `market_resolve`), on the CLI and over MCP, while the condition id read a series (#2224). Still failing: `tenors` 500, `points --exchange BYBIT_FUTURES` `Bad Request`, and `points --type TPO_AGG` 500, so `stale_newest_session` was not seen. Evidence: `http://127.0.0.1:8098/vom-nightly-20261103/r1/` (`cli/60-73`, `cli/31-mcp-post.json`).*

*Re-driven 2026-11-02 (scheduled maintenance), tree `587ce2d0b` (origin/main, v0.480.3), lane on 18168 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 5. `coins`, `exchanges`, `points --type TRADE_SIDE_AGNOSTIC_AGG --exchange BINANCE --raw-symbol BTCUSDT --interval 1h --lookback 3h` (`{"Point":{…}}` series), `resolve BTC` (`HYPERLIQUID_FUTURES`, `match exact`), `metric get --metric rsi …` (`ok:true`), `markets --symbol-filter BTC --page-size 3`; `tenors` still exit 2 `server_error` (500).*

*Re-driven 2026-11-02 (nightly), tree `2567b7974` (origin/main, v0.480.3), lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 4. `enum` (live lists), `coins` 4,183 rows, `exchanges` 45 (`BINANCE`, `HYPERLIQUID`, `LIGHTER` present; the answer also carries `refusedTypes` with five data types the guest plan refuses and `unselectable` 24), `points --type TRADE_SIDE_AGNOSTIC_AGG --exchange BINANCE --raw-symbol BTCUSDT --interval 1h --lookback 3h` one series of 3 `{Point}` rows, `resolve BTC` (`HYPERLIQUID_FUTURES`, `exact`), `metric list --metric rsi`, `metric get` (`ok:true`, `data_age_seconds: 0`), `metric series --bars 3` (3 pairs), `metric screen --top-n 3` (3 rows), `markets --symbol-filter BTC` and `--exchange LIGHTER` (rows), `tenors` 500 `server_error` again, `symbols` without `--type` exit 2 `invalid_options` ("types: requires at least one type") and `symbols --type TRADE_AGG` `rawSymbols`, `normalized-symbols --type TRADE_AGG`, `block-sizes`, `instruments BINANCE BTC` `invalid_query` (v3 only), `points --exchange BYBIT_FUTURES` refused `Bad Request` ("is not a valid value"), `enum --domain exchange_id` 35. During these reads the home wrote `last-plan-refusal.json` `{"kind":"data_type"}` (19:43:21Z, inside the `coins`/`exchanges` pair), and the chat footer then read `data limit hit`. Evidence: `http://127.0.0.1:8098/vom-nightly-20261102/r1/` (`cli/160-178`).*

*Re-driven 2026-11-01 (nightly), tree `7ce379c45` (origin/main, v0.480.3), lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 2.9. `coins`; `exchanges` 45 with `LIGHTER`; `enum --domain exchange_id` still 35 (`--query BIN --limit 3` → `total: 3`); `points … --exchange BINANCE … --lookback 3h` returned one `series` of `{Point}` elements; `points --exchange BYBIT_FUTURES` exit 2 with the API's `"BYBIT_FUTURES" is not a valid value` (README, product gaps); `metric get --exchange BYBIT_FUTURES` read `selector.exchange: BYBIT` (the alias) and answered `ok: false`, `error: no_recent_trade` for `rsi` on BTC there (`last_print_at_sec: null`, `window_hours: 64`) while the home's `last-plan-refusal.json` recorded a `data_type` plan refusal at that moment (README, product gaps: the guest plan's 403 on the trade read surfaced as "no recent trade"); `metric get` with an unknown param → exit 2 `invalid_query` (`unknown param "quote" for open_interest_delta_pct (takes: bars); quote is a selector field`); `metric get --metric rsi --symbol BTC --interval 1h` with no `--exchange` read Binance with `listing_note`; `metric series` without `--exchange` exit 1; `--symbol AAPL --exchange POLYGON` exit 2 `venue_not_served`; `resolve BTC` bound `HYPERLIQUID_FUTURES` exact and `resolve "bitcoin dip to 55000"` led with the Polymarket slug; `metric list`; `markets --exchange LIGHTER` rows; `symbols --exchange BINANCE --type TRADE_AGG` (`rawSymbols`), `normalized-symbols --exchange BINANCE --type TRADE_AGG` (`normalizedSymbols`; without `--type` it is refused `invalid_options`), `block-sizes --exchange BINANCE`; `instruments BINANCE BTCUSDT --limit 3` on the default transport exit 2 `invalid_query` (v3 only); `tenors` still 500. Over MCP stdio: `points` with `exchanges:["BYBIT_FUTURES"]`, `rawSymbol` and `interval:"HOUR"` (the MCP schema takes the enum word; `1h` is refused `invalid_arguments`) answered `id.exchange: BYBIT`; `metric_get {queries:[{metric:"rsi"}], selector:{symbol:"BTC"}}` carried `listing_note` and `interval_note`; `markets {exchanges:["LIGHTER"]}` refused `invalid_arguments` with the `This input cannot address a venue outside the set` sentence. Evidence: `http://127.0.0.1:8098/vom-nightly-20261101/r1/` (`cli/40-49`, `cli/21b`, `cli/90*`).*

*Re-driven 2026-10-31 (nightly), tree `dfefe0a21` (origin/main, v0.480.2), lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 1.6, with #2202 on main. `coins`; `exchanges` lists 45 with `unselectable` naming `LIGHTER` among others, and `markets --exchange LIGHTER` still returns rows; `enum --domain exchange_id` still 35. `metric get --metric open_interest_delta_pct --params quote=USD …` exit 2 `invalid_query` `unknown param "quote" for open_interest_delta_pct (takes: bars); quote is a selector field`. `metric get --metric rsi --symbol BTC --interval 1h` with no `--exchange` read Binance and carried `listing_note: No venue named — reading BTC on Binance (BTCUSDT); say a venue to change it.`; `metric series` without `--exchange` exits 1 `required option '--exchange <id>' not specified`. `metric get --exchange BYBIT_FUTURES` read `selector.exchange: BYBIT` (the alias), but `points --exchange BYBIT_FUTURES` exit 2 with the API's `"BYBIT_FUTURES" is not a valid value` (README, product gaps). `metric get --symbol AAPL --exchange POLYGON` exit 2 `venue_not_served` (`POLYGON market data is not served here`), so the `unknown_symbol` spelling hint is unreachable on a guest lane. `resolve "bitcoin dip to 55000"` led with `will-bitcoin-dip-to-55000…`; `resolve BTC` bound `HYPERLIQUID_FUTURES` exact. `tenors` still 500. Over MCP stdio: `points` with `exchanges:["BYBIT_FUTURES"]` and `rawSymbol` answered a series whose `id.exchange` is `BYBIT`; `metric_series` and `metric_get` with `selector:{symbol:"BTC"}` answered with `listing_note` (and `metric_get` an `interval_note`); `markets {exchanges:["LIGHTER"]}` was refused `invalid_arguments` with the new sentence `This input cannot address a venue outside the set … It does NOT mean the venue has no data`. Evidence: `http://127.0.0.1:8098/vom-nightly-20261031/r1/` (`cli/50-59b`, `cli/68-69`, `cli/95-96b`).*

*Re-driven 2026-10-30 (scheduled maintenance), tree `3cb50a821` (origin/main, v0.478.0), fresh lane on 18165, host load average about 140. `coins` 4,176; `exchanges` 45; `enum --domain exchange_id` 35; `resolve BTC` bound `HYPERLIQUID_FUTURES`; `metric list`; `markets --exchange LIGHTER` rows; `tenors` still 500 `server_error`. New this pass: `block-sizes --exchange BINANCE`, `symbols --type TRADE_AGG --exchange BINANCE` (`rawSymbols`) and `normalized-symbols --type TRADE_AGG` (`normalizedSymbols`). `--type` takes a `data_type` value (`enum --domain data_type`, 13 values); `PERPETUAL_FUTURE` is refused `invalid_options`. Evidence: `http://127.0.0.1:8098/verify-om-maint-20261030/r1/` (`cli/12`, `cli/14`, `cli/15`).*
*Re-driven 2026-10-30 (nightly, smoke depth), tree `3cb50a821` (origin/main, v0.478.0), lane on 18163. `coins` returned 4,176 rows and `exchanges` returned **45**, down from 48 on 2026-10-29. `LIGHTER`, `VARIATIONAL` and `VARIATIONAL_SWAP` are still listed and `CRYPTOCAP` is not; which three venues dropped was not recorded. `enum --domain exchange_id` still holds 35 values. Not re-driven: `points`, `resolve`, `metric`, `markets`, `tenors` and v3. Evidence is local only (the `8098` renderer did not answer): `artifacts/vom-nightly-20261030/r1/`.*

*Re-driven 2026-10-29 (scheduled maintenance, smoke depth), tree `7ec575e55` (origin/main, v0.467.0 plus #2194), fresh lane on 18161. `coins` returned 4,170 rows and `exchanges` 48; `enum` still lists 35 `exchange_id` values. The mapped `points` recipe returned `{series}`. `points` without `--type` is refused with `required option '--type <data-type>'`, and without `--lookback` with `required option '--lookback <duration>'`. `resolve BTC` bound `HYPERLIQUID_FUTURES`, and `markets --exchange LIGHTER` returned rows. `metric list` returned `{metrics}`. `tenors` still returned a 500 `server_error`. Evidence: `http://127.0.0.1:8098/verify-om-maint-20261029/r1/`.*

*Re-driven 2026-10-29 (nightly, smoke depth), tree `32ca0d6c7` (origin/main, v0.467.0), fresh lane home on 18103. `coins` returned 4,170 rows (`{coins}`), and `exchanges` returned 48. `points --type TRADE_SIDE_AGNOSTIC_AGG --exchange BINANCE --raw-symbol BTCUSDT --interval MINUTE --lookback 10m` returned `{series}`; without `--lookback` it was refused before any request. `resolve BTC` bound `HYPERLIQUID_FUTURES`. `markets --exchange LIGHTER` returned rows, while `enum` still lists 35 `exchange_id` values. `metric list` returned `{metrics}`. `tenors` still returned a 500 `server_error`. Evidence: `http://127.0.0.1:8098/vom-nightly-20261029/r1/`.*

*Verified: 2026-10-28 (scheduled maintenance), tree `186030b63` (origin/main), fresh lane home on 18145. `coins` returned 4,165 rows and `exchanges` 48 (BINANCE, HYPERLIQUID and LIGHTER present). `points --type TRADE_SIDE_AGNOSTIC_AGG --exchange BINANCE --raw-symbol BTCUSDT --interval 1h --lookback 3h` returned one series of 3 points. A reused home on 18143 refused all market reads with an expired key, and a first fresh home on 18144 hit the guest-mint 429 (Gotchas). `metric`, `screen`, `markets`, `resolve` and `tenors` were not re-driven. Evidence: `http://127.0.0.1:8098/verify-om-maint-20261028/r1/` (`cli/m-*.txt`, `cli/13.txt`, `cli/14.txt`).*

*Nightly record: 2026-10-28, tree `a8fa10974` (origin/main, v0.466.0), lane on 18103. `enum` returned the live lists. `coins` returned `{coins}`, and `exchanges` returned `{exchanges, refusedTypes, unselectable}` with 48 venues, including `LIGHTER`, `VARIATIONAL` and `VARIATIONAL_SWAP`. `points` returned one `series` of `{Point}` elements, and `--type OHLCV` gave `is not a valid value` (exit 2). With `OM_DATA_TRANSPORT=v3`: `instruments BINANCE BTCUSDT --limit 3` returned `{exchange, arm:"crypto", rows}`, `option-chain DERIBIT BTC --neighbor-strikes 1` returned `expiries`, and `exchanges` returned 30 venues. Newly driven: `resolve BTC`, `metric list`/`get`/`series`/`screen` and `markets` (see Resolve, metrics and markets). `tenors` returned `server_error` 500 three times. Not driven: the typed-door reads (fx/index candles, ETF flow, FRED) and the daemon's `counters.symbol_directory_*`. Previous stamp `8fe6a8432` is an ancestor (10 commits).*

The reason the daemon exists: `om` answers questions about markets from the
OpenMarket Data API. A user lists what is available (coins, exchanges, symbols,
enum domains) and then pulls history — candles, open interest, funding,
liquidations, heatmaps — with `om points`. These are pure reads, and a guest
lane's machine-minted key is enough for them.

## Sub-features

- `data-enum` lists the API's enum domains and their live values.
- `data-inventory` lists coins, exchanges, markets, symbols and tenors.
- `data-points` fetches a historical series for one type/exchange/symbol.
  Since #3138 `--interval THIRTY_MINUTES` answers 30-minute candles, built from
  15-minute ones (live 2026-12-30); the metric verbs do the same (source).
- `data-metric` lists and computes scalar metrics and per-bar metric history;
  `metric screen` evaluates a metric across a symbol set.
- `data-resolve` turns a phrase into order-ready venue/symbol fields;
  chart symbol lookup is a separate directory read.
- `venue-reads` (added 2026-11-22): what the venue verbs answer before any venue is paired.
  - `hyperliquid dexes --format json` is public: `{dexes: [{name, index, fullName, deployer}]}`, ten HIP-3 dexes on 2026-11-22 (`xyz` first).
  - An account read exits 4 with `venue_not_paired` (driven: `hyperliquid balance` and `polymarket-account balance`; the other account reads are not driven): `Hyperliquid is not paired. Connect it: /setup in om chat, or `om setup hyperliquid` in a terminal. ...` (the same sentence names Polymarket).
  - `polymarket platform-summary` and `polymarket leaderboard` exit 2 `tier_forbidden` (`403 Forbidden: type not permitted`) on a guest plan; the other analytics reads are not driven.
  - `option-chain <exchange> <underlying>` and `instruments <exchange> [symbols...]` exit 2 `invalid_query` when the data transport is not v3; the hint names `om config set data.transport v3`.
  - `normalized-symbols` needs at least one `--type <data-type>`: without it, exit 2 `invalid_options`, `types: requires at least one type`.
  - A paired venue's reads, every order verb and `hyperliquid leverage|transfer|margin` are not driven: they need a venue account, and the lane has none.

- `data-transport` (added 2026-11-27; #2593, #2625, #2626, #2645, #2728; the v2 socket removed by #2729, 2026-12-11): four settings pick how market-data reads travel, and `om status` counts how the daemon's points reads went.
  - `data.transport` (`OM_DATA_TRANSPORT`, default `auto`; `rest`, `auto`, `v3`): `auto` reads HTTP on an API key and, since #2728, v3 on a sign-in whose token may go to the v3 host. A guest is an API-key home. `v2` is gone since #2729: `config set` refuses it, a stored `v2` reads as `auto` and an environment `v2` is ignored (`status` still says `default`).
  - Since #2729 a sign-in reads token supply points, coins and symbols over HTTP on its API key, and refuses Polymarket No-side candles and trades quoted in USD, plus any shape the venue's v3 stream does not take (source: `runner/data-transport.ts` `refuseSessionV3`, a 400 `bad request: <sentence>`). A guest never reaches these.
  - `data.fallback` (`OM_DATA_FALLBACK`, default `on`): `off` refuses a points read the named stream passes on, with `transport_fallback_off`. It changes nothing on `auto` or `rest` for a key home.
  - `data.shadow` (`OM_DATA_SHADOW`, default `off`; `off`, `v3`): on a key home, reads each REST points answer again on v3 in the background and counts the match. A sign-in runs no shadow.
  - `data.port` (`OM_DATA_PORT`, default `on`): `off` is the rollback to the read path before the DataSource port.
  - A bad value exits 2: `om: data.port must be on or off.` (the same for `data.fallback`), `om: data.shadow must be one of: off, v3.`, `om: data.transport must be one of: rest, auto, v3.`
  - `om status` prints `Points:` (for example `3 reads · rest 100%`) and `Shadow v3:` (`3 match · 3 mismatch · 1 skipped`) with a `Mismatch:` row (`TRADE_SIDE_AGNOSTIC_AGG BINANCE_FUTURES BTCUSDT · 1 rows only on rest · 1 only on v3`, then `0 counted differently` on the next line). Each row shows only when its count is above zero. JSON is under `data_transport.points` (`served`, `declined`, `routed`, `fell_back`, `refused`, `failed`, `reasons`, `shadow`); since #2729 each counts only `rest` and `v3`, and `data_transport` carries `socket_v3` but no v2 `socket`.
  - The `Data feed:` row reads `transport auto (HTTP on an API key, the v3 socket on a sign-in; default) · v3 socket closed · HTTP fallbacks 0` on a guest (driven 2026-12-11). Before #2729 it said `v2 socket on a sign-in`.
  - The counts are the daemon's. `om points` runs in the CLI process and never moves them, so drive daemon reads (a condition watch) to see the rows.

- `live-subscribe` (new 2026-12-23): `om subscribe --type TRADE --exchange BINANCE_FUTURES --symbol BTCUSDT [--region <r>] [--limit <n>] [--duration <ms>] [--format text]` streams live data, one frame a line; `--channel TYPE:EXCHANGE:SYMBOL[:CATEGORY]` repeats. `--limit` or `--duration` ends the run.
  - The default region is `ap-sin0` (#3051); `eu-de5` is the other named one, and `ap-sin3` and `eu-de3` are still accepted. On 2026-12-23 `ap-sin3` had no DNS record, so it ends `websocket dial failed`; `eu-de3` and `eu-de5` shared one address.
  - **A guest gets no frames.** `ap-sin0`, `eu-de5` and `eu-de3` accept the socket and then close it: `websocket closed: code=1006 reason=Connection ended`, exit 2 (`subscribe_failed` in JSON). Whether the guest key is the cause is not established. Frames are live verification pending: they need a signed-in key.
  - A missing part exits 2 `invalid_args`, `--type, --exchange, and --symbol must be set together`. An unknown region prints a stack trace (known gap).
- `cfd-display-only` (#3071, live 2026-12-24): prices from the broker venue `CFD_OTC` (and `CFD_OTC_<n>`, any case) can be charted, not read. `om points --type TRADE_SIDE_AGNOSTIC_AGG --exchange CFD_OTC --raw-symbol EURUSD --interval HOUR --lookback 4h` and `om markets --exchange CFD_OTC` exit 2 `license_display_only`, `CFD_OTC data is licensed for chart display only; om cannot read it as data.` `om backtest spec --wrun-strategy @person1/none --asset CFD_OTC:EURUSD` exits 2 with `research and backtests cannot read it`. Over MCP `backtest_spec` gives the same code, while `points` and `markets` refuse the venue earlier as `not a valid exchange_id`.

## How to get to it (user POV)

- `om coins`, `om exchanges`, `om markets`, `om enum`.
- `om points --type <TYPE> --exchange <EX> --raw-symbol <SYM> --interval <IV> --lookback <DUR>`.

## Driving it with control-om

Preconditions:

- A lane the run started, with network. `control-om om -- doctor` must report
  `api_key: ok` and `network: ok` — that is the JSON `status` field
  (`--format json`, `.checks[] | select(.name=="api_key") | .status`); text mode
  prints `✓ api_key <sentence>` instead. A guest lane gets the key automatically; no
  login is involved.

- **Read the domains first.** Run `control-om om -- enum --format json`. It
  returns `exchanges`, `types`, `intervals` and the rest as live lists. Every
  later flag value comes from here rather than from memory.
- **Inventory.** Run `control-om om -- coins --format json` and
  `control-om om -- exchanges --format json`. Both return large arrays;
  assert the shape and a couple of known members (`BINANCE`, `HYPERLIQUID`),
  not the whole list.
- **A series.** Run
  `control-om om -- points --type TRADE_SIDE_AGNOSTIC_AGG --exchange BINANCE --raw-symbol BTCUSDT --interval 1h --lookback 3h --format json`.
  The result is `{"series":[{"id":{...},"points":[...]}]}` where `id` carries
  `type`, `rawSymbol`, `exchange`, `normalizedSymbol`, `category`, `interval`,
  `coin`.

  **Each element of `points` is `{"Point": {...}}` — a capital-P wrapper, not a
  flat candle.** The CLI passes the server's envelope through verbatim
  (`packages/sdk/src/endpoints/points.ts:83-85`), so the fields live at
  `.series[0].points[0].Point.open`, and `timestamp` is itself an object
  `{"s": <epoch seconds>, "ns"?: <n>}`, not a number. Assert
  `.Point.close` and `.Point.timestamp.s`; `.points[0].open` is `undefined` and
  a defensive `point.get("Point", point)` in a probe will hide which shape you
  actually got.
- **Assert on structure, never on price.** The values move every hour. A test
  that pins a close is a test that fails tomorrow for the wrong reason. Assert
  the envelope, the id echo, the point count against the lookback, and that
  timestamps ascend.
- **Resolve, metrics and markets** (driven 2026-10-28, guest lane):
  - `control-om om -- resolve BTC --format json` binds `{venue:"hyperliquid",
    exchange_id:"HYPERLIQUID_FUTURES", match:"exact"}` with order
    `constraints`.
  - `metric list --metric rsi --format json` is a local registry read
    (`package @om-core/rsi`).
  - `metric get --metric rsi --symbol BTCUSDT --exchange BINANCE --interval 1h
    --format json` returns `values[{ok, value, data_age_seconds}]`.
    `metric series … --bars 3` returns `series` as `[epoch, value]` pairs.
    **These take `--symbol`, not `--raw-symbol`** (`points` takes
    `--raw-symbol`), and leaving it out fails as `required option '--symbol
    <sym>'`.
  - **`metric-windows`** (#2928, live 2026-12-05): `metric get --until <instant>`
    and `metric series --since <instant> --until <instant>` take an ISO time,
    epoch milliseconds or a duration ago (`'7d ago'`). Every bad window exits 2
    `invalid_query` before any request: epoch seconds (`looks like epoch
    seconds; it takes epoch milliseconds.`), a future `until`, a value that is
    not an instant, `since is not before until.` A guest plan answers
    `tier_forbidden` for an `until` past its history (7 days back on 1h failed,
    1 day back answered). A series window over the bar cap reads the newest bars
    and adds `window_note`; with `until` the cap is 499 bars, without it 500
    (`MAX_SERIES_BARS - 1`, source). Token supply metrics refuse a window
    (`<metric> reads now only; it cannot be read inside a window.`, source).
  - `metric screen --metric rsi --top-n 3 --by VOLUME_24H --exchange
    BINANCE_FUTURES --interval 1h --format json` returns `universe`, `scanned`
    and `rows`. It needs `--exchange`, and `--by` takes the upper-case field
    (`volume24h` fails as `universe.by: Invalid input`).
  - `markets --symbol-filter BTC --page-size 3 --format json` returns
    `symbols[]` with 24 h fields. `--exchange LIGHTER` also returns rows (see
    Gotchas).
  - `tenors` answered `server_error` (500) on 2026-10-28, a service fault, so
    its shape stays unproven.
- **Hyperliquid name search and Polymarket ids** (driven 2026-11-03 at `777ee7f21`):
  - `markets --exchange HYPERLIQUID_FUTURES --symbol-filter GOLD --format json`
    also searches HIP-3 (#2260): it returned `HYPERLIQUID_HIP3 xyz:GOLD` beside
    `HYPERLIQUID_FUTURES PAXG`; `--symbol-filter SP500` returned `xyz:SP500` and
    `mkts:US500`. Without a filter the browse stays on core rows (100 here). The
    MCP `markets {exchanges:["HYPERLIQUID_FUTURES"], symbolFilter:"GOLD"}` returns
    the same HIP-3 row. When Hyperliquid cannot be read, `resolve` now says the
    name is unchecked there, not missing (source only).
  - `points --type TRADE_AGG --exchange POLYMARKET --raw-symbol <slug>` exits 2
    `invalid_query`: `Polymarket points are keyed by condition id (0x + 64 hex)`,
    hint `Resolve the market with market_resolve or markets` (#2224). Take the
    id from `resolve "bitcoin dip to 55000"` (`candidates[0].condition_id`) and
    the same read returns a series.
  - A TPO read without `from` now asks for `now - lookback` and marks a stale
    series `stale_newest_session` (#2224, source only): `points --type TPO_AGG`
    answered 500 on 2026-11-03.
- **Symbol lists** (driven 2026-11-02): `symbols` needs `--type <data_type>`; the bare verb exits 2 `invalid_options` ("types: requires at least one type"), and `symbols --type TRADE_AGG --format json` returns `rawSymbols` (a very large array: keep a head, not the file). `normalized-symbols --type TRADE_AGG` returns `normalizedSymbols`, `block-sizes` returns `blockSizes`. `exchanges --format json` carries `exchanges`, `refusedTypes` (the data types the guest plan refuses: five on 2026-11-02) and `unselectable`.
- **Proof.** Keep the exact command and the JSON (truncated to the first point
  or two is fine, but keep the full `id` block) plus the exit code.

### Data transport settings and the Points rows (added 2026-11-27)

```bash
control-om om -- config get data.port            # unset (default: on); also data.fallback, data.shadow, data.transport
control-om om -- config set data.port bogus      # exit 2: om: data.port must be on or off.
control-om om -- config set data.transport v3
control-om om -- config set data.fallback off
control-om om -- points --type TRADE_SIDE_AGNOSTIC_AGG --lookback 2h --exchange BINANCE \
  --raw-symbol BTCUSDT --interval HOUR --format json   # served on v3 on a guest key (2026-11-27)
control-om om -- points --type TPO_AGG --lookback 4h --exchange BINANCE --raw-symbol BTCUSDT \
  --interval HOUR --tpo-block-size-minutes 30 --format json
#   {"error":"transport_fallback_off","message":"points: the v3 stream did not serve this read
#    (v3 can't read this TPO_AGG request).", ... "details":{"transport":"v3","kind":"v3_param",...}}
control-om om -- config set data.transport auto; control-om om -- config set data.fallback on
control-om om -- watch create cond-probe --condition \
  '{"metric":"price","selector":{"symbol":"BTCUSDT","exchange":"BINANCE_FUTURES","interval":"MINUTE"},"op":"gt","value":1000000}'
control-om om -- config set data.shadow v3
control-om om -- status            # after a minute: Points:, Shadow v3:, Mismatch:
control-om om -- config set data.shadow off
```

Reset every setting you changed: they are the lane home's, and the daemon reads them at call time.

## Gotchas

- **A reused lane home carries an expired guest key, and `doctor` still says
  `api_key: ok`.** The lane home is `home-<port>`, so the same port on a later
  day reuses yesterday's home. Guest keys last one hour. On 2026-10-28,
  `home-18143` from the previous day answered `coins` and `exchanges` with
  `api_key_invalid` (401, exit 2). `config key-info` showed `"expired": true`,
  and the doctor check read `Data API key configured`. The credential keeper's
  re-mint failed as well (`guest token refresh has failed for ~3m` in the lane
  log). Before a market read, run `control-om om -- config key-info --format
  json` and require `"expired": false`. Doctor's `api_key` line proves only
  that a key is present. Otherwise use a port whose home does not exist yet.
- **Guest sign-in is rate-limited.** A fresh home on 18144 failed to boot.
  `coins` reported `missing_api_key … could not start guest mode (HTTP 429):
  Too many guest sign-ins. Try again in 16 minute(s)`, and the daemon then
  exited with `om: No OpenMarket API key configured`. Same-morning runs (the
  nightly, other lanes) share the limit. Wait out the stated window and retry
  on a fresh port. A fresh home on 18145 booted at 09:51 and every read below
  passed.

- `--type` takes API enum values. `OHLCV` and `OHLCV_AGG` are both rejected
  server-side with `parsing list "type": ... is not a valid value`; candles are
  `TRADE_SIDE_AGNOSTIC_AGG`.
- The symbol flag is `--raw-symbol` (exchange-native) or `--normalized-symbol`
  or `--coin`. `--symbol` does not exist and fails as `unknown option`.
- `--lookback` is required. Omitting it fails before any request goes out.
- `metric list`, `metric get`, `metric series`, and `metric screen` are separate
  read paths. `resolve` binds order-ready instruments; it is not the chart
  symbol-directory lookup.
- `normalize.quote` USD-normalization is only applied to a whitelist of data
  types; funding rates and other dimensionless types return raw. A "wrong"
  normalized number may be the documented behavior — see `AGENTS.md`
  § Common pitfalls.
- The `Point` wrapper is easy to assert past by accident. A probe written as
  `list(p.get("Point", p))` prints plausible candle keys whichever shape came
  back, so it proves nothing about the envelope. Read the raw element once.
- These calls leave the machine. A failing `points` on an otherwise healthy lane
  is usually the network or the upstream API, not the change under test — check
  `control-om om -- doctor` before filing it.
- `om usage` reports the quota these reads consume. Since v0.408.1 it also has
  an `om usage llm` subcommand (`--since`, `--by provider|watch|model|day|hour`)
  reading a LOCAL token/cost ledger — a different question entirely, and not the
  Data API quota. Bare `om usage` is unchanged. A long drive can exhaust it.
- **`om usage plans` is not a Data API read either.** It reports each signed-in
  MODEL provider's plan (Anthropic, OpenAI Codex): its usage windows and the hold
  every model call reads before it dials (`actions/data/usage-plans.ts`, header).
  `--refresh` re-reads the usage pages and `--clear <provider>` lifts a
  provider's cap. A guest has no model provider, so it returns
  `{"providers":[],"cleared":null,"clear_lifted":null}` (driven 2026-10-23). An
  earlier pass filed it here as "Data API plan tiers". It lives in the
  market-data source folder, but it answers a model question.
- **`instruments` and `option-chain` are v3-socket reads.** On the default
  transport (`auto`, which never resolves to v3) both exit 2 `invalid_query` with
  `the catalog is served over the v3 socket only, and this install's data
  transport is not v3.` The hint names `om config set data.transport v3`, or
  `OM_DATA_TRANSPORT=v3 with OM_DATA_V3_URL`. On a guest lane,
  `OM_DATA_TRANSPORT=v3` alone on the CLI call was enough (driven 2026-10-23):
  `instruments BINANCE BTCUSDT --limit 3` returned `{exchange, arm:"crypto",
  rows[1], received, truncated}` and `option-chain DERIBIT BTC --neighbor-strikes
  1` returned `expiries`. Per source (`runner/socket/url.ts`, `runner/v2/` before #2729), a home that sets
  `OM_BASE_URL` without `OM_DATA_V3_URL` resolves no v3 endpoint and falls back
  to the same refusal. #2114 changed only the signed-in path.
- **`instruments-expiry` (#2493, live 2026-11-17).** `om instruments` takes
  `--expiry-min` and `--expiry-max` (`<when>`: epoch seconds of up to ten
  digits, an ISO 8601 date-time, or a bare date). The expiry range, the strike
  range and `--option-type` go to the v3 catalog, which returns only matching
  contracts. Driven under `OM_DATA_TRANSPORT=v3`:
  - `instruments DERIBIT --underlying BTC --option-type PUT --expiry-min
    2026-12-01 --expiry-max 2026-12-26 --limit 5 --format json` → `{exchange:
    "DERIBIT", arm: "options", received: 5, truncated: false}`, every row a
    `BTC-25DEC26-<strike>-P` with `expiryUnixS` 1798185600 (Deribit's December
    expiry is the 25th, 08:00 UTC).
  - A bare date in `--expiry-max` keeps the whole day: `--expiry-min
    2026-12-25 --expiry-max 2026-12-25` returns the 08:00 contracts (50 rows,
    PUT only); `--expiry-max 2026-12-25T00:00:00Z` returns none.
  - `--expiry-min 1798185600 --expiry-max 1798185600` returns that expiry's calls
    and puts.
  - `--option-type CALL --strike-min 100000 --strike-max 110000 --expiry-max
    2026-12-26` with no `--expiry-min` starts with expired contracts
    (`BTC-21MAR25-100000-C`, `inverse: true`): the catalog keeps them.
  - Refused before any read, exit 2 `invalid_options` (also on the default
    transport): `--expiry-max 1798329599000` (`expiry.lte`) and `--expiry-min tomorrow`
    (`expiry.gte`) → `Input validation failed — expiry.<lte|gte>: an ISO 8601 date or date-time, or
    epoch SECONDS as up to ten digits (e.g. 1755216000); eleven or more digits
    is milliseconds`.
  - Refused after the transport check, exit 2 `invalid_query`: `--expiry-min
    2026-13-01` → `instruments: expiry.gte is not a date: 2026-13-01` with the
    hint `Pass epoch seconds, an ISO 8601 UTC date-time such as
    2026-12-26T08:00:00Z, or a date such as 2026-12-26.` On the default
    transport the v3-only refusal answers first.
  - A day past the month's end is not refused: Bun reads `2026-02-30` as
    2026-03-02 and `2026-11-31` as 2026-12-01 (see Known product gaps).
- **The HL heatmaps are not on the guest plan.** `points --exchange
  HYPERLIQUID_FUTURES --raw-symbol BTC --type HYPERLIQUID_LIQUIDATION_AGG
  --interval HOUR --lookback 3h --flatten --block-size 100` exits
  `tier_forbidden` (`403 Forbidden: type not permitted`) on `v3` and on `auto`,
  so #2513's flattened v3 read needs a paid key.
- **Every venue the market data's proto names is an `exchange_id`** (#2820,
  contracts 5.80.0, live 2026-12-02). om reads its ids off
  `@openmarket/market-data-proto`: `enum --domain exchange_id` holds 147 (the
  US listing venues, central banks and macro publishers, DEXes, `KALSHI`,
  `OPRA`, `CRYPTOCAP`); `FTX`, `FTX_US` and `POLYGON_INDICES` are left out of
  authoring and still parse on a read. `exchanges` still lists 45 and no
  longer carries `unselectable` (the field is present only when a listed venue
  is outside the ids). `points --exchange FTX --type TRADE_SIDE_AGNOSTIC_AGG
  --raw-symbol BTC-PERP --lookback 3h` exits 2 `venue_no_data` `The market data
  has no TRADE_SIDE_AGNOSTIC_AGG data for FTX.`, hint ``` `exchanges` with type
  TRADE_SIDE_AGNOSTIC_AGG lists the venues that serve it. ```. `--exchange
  KALSHI` passes om and the Data API refuses it: exit 2 `Bad Request` `parsing
  list "exchange": "KALSHI" is not a valid value` (README, Known product
  gaps); an unknown id such as `NOPE` gets the same raw answer.
- **Earlier, #2576 (live 2026-12-01).** `enum --domain exchange_id` holds 49 values, adding
  `LIGHTER`, `VARIATIONAL`, `VARIATIONAL_SWAP`, `KRAKEN`, `CRYPTOFACILITIES`,
  `GEMINI`, `BULLISH`, `DERIVE`, `HYPERLIQUID_HIP4`, `BINANCE_OPTIONS` and
  `OKEX_OPTIONS`; `POLYGON_INDICES` stays in the domain. `exchanges` lists 45
  with 13 `unselectable` (`FTX` and twelve US equity venues), and none of the
  new ones is unselectable. MCP `markets` with `exchanges:["LIGHTER"]` or
  `["KRAKEN"]` returns rows (it was refused `"LIGHTER" is not a valid
  exchange_id` from 2026-10-28 until this fix), and `points --exchange LIGHTER
  --raw-symbol BTC --type TRADE_SIDE_AGNOSTIC_AGG --interval HOUR --lookback 3h`
  returns a `BTC-USD` perpetual series. A read naming `POLYGON_INDICES` is
  refused before it leaves: exit 2 `venue_not_served` `POLYGON_INDICES market
  data is not served here (equities, CME, FX and index venues).` Under `OM_DATA_TRANSPORT=v3`, `exchanges` returned 30 venues, and
  #2173 makes it refetch a cached directory that has no venue classes.
- **Enum discovery has two more forms.** `om enum --list` is the domain index
  (`domains[]` with `name`, `count`, `dynamic`, `sample`). `om enum --domain
  exchange_id --query BIN --limit 3` pages one domain (`total`, `offset`,
  `next_offset`). See [local reads and discovery](./local-reads-and-discovery.md).
