# A watch's events on the chart

A relay feed carries a short list of events beside its readings. The chart draws them as marks over the time axis on every pane that draws the feed. Merged 2026-12-16: main `693b3b1c` (!15588), production `6438a321` (!15604), relay `2f2dc2c0` (!67). A link can also open a market with a watch's events on it: the registry's Open on charts button for a shared watch over a market price. Merged 2026-12-17: main `8121989d` (!15695); its production pick !15710 was still open that day.

## Sub-features

- `events-marks`: filled once it has happened, hollow before, a diamond for the owner's own, dim for an estimated date, a shaded band for an event with an end. Marks closer than 18 px stack.
- `events-next`: the next event waits as a tag above the marks at the right edge while its time is further right than the view and the view still holds now. Scrolled back into the past, there is no tag.
- `events-card`: a press opens the card. Since `b797773dd1` it lists the whole stack newest first in one list that scrolls; nothing is folded away (there is no count row and no `feed-event-more`).
- `events-owner`: on the owner's own feed, the card offers Edit and Remove only on events the owner added (`origin` `owner`); a report or a calendar date has no Remove, so the chart never drops what the watch recorded (`b797773dd1`). Add event is in the right-click menu only where the pane draws one of the owner's feeds that already holds an event. Viewers see none of the three. These follow the `feeds` flag; the marks and the card do not. Since `8121989d` the Add event form says `Anyone who can read this series sees it.` under the day.
- `events-only-row`: a FEED row with events and no readings on the price pane has no price scale, no value and no cadence word.
- `events-off`: a feed with no event draws nothing and leaves the navigation buttons where they were. With events they rise 36 px.
- `events-replay`: a replay hides every event after its cursor.
- `events-link`: `/chart/new?symbol=<EXCHANGE>:<SYMBOL>&interval=<iv>&feedEvents=@scope/name` opens the market and adds the feed's `FEED` row over the price, with its marks. It adds the row only on the chart the link created: the fresh guest chart, or the temporary `/new` layout of a signed-in viewer. The address drops `feedEvents` with the launch. No sign-in prompt, no undo step, no flag. A private, missing or unpaid feed, a bad address, or a relay that does not answer leaves the plain market chart and says nothing. A feed the pane already draws is not added again.

## How to get to it (user POV)

- Open a chart of a feed, or a market chart with a `FEED` row over it, whose watch has events. The marks stand over the time axis with no setting to turn on. A row hidden with its eye hides its marks.
- Press a mark for the card; its title is a link where the event has one.
- The feed's owner right-clicks the plot and picks `Add event`, or presses a mark for `Edit` and `Remove from chart`.
- On the registry page of a shared watch over a market price, press `Open on charts`. Or open the `feedEvents` link above by hand, signed out or signed in.

## Driving it with control-kiyotaka

1. Start the relay rig and seed it: `~/Documents/dev-notes/chart-watch-events/run-artifacts/unit-2-relay-rig.cts` (its header names the env it takes), then `unit-2-seed.mjs`. The rig's port plus one is its login stub.
2. Start the lane with `VITE_LEDGER_API_ENDPOINT=http://127.0.0.1:<relay port>`.
3. If the v2 gateway name does not resolve but its address answers, run `run-artifacts/rig/gw.mjs` and add `VITE_V2_WEB_SOCKET_DOMAIN=ws://127.0.0.1:18116/v2/`. Without candles the chart never finishes loading.
4. Drive in Aside with `run-artifacts/rig/boot.js` + `lib.js` + `lib2.js`. Set localStorage `kiyo.flag-overrides` to `{"feeds":true}` and reload.
5. Open a feed: `updateSymbolExchange({symbol: 'feed:priya/watch.korean-chips:close', exchange: 'OM'}, 0, …)`. Read `[data-testid^="feed-event-mark-"]` (`data-shape`, `data-filled`, `data-next`, `data-ahead`, `data-count`).
6. The market chart: open `/chart/?symbol=BINANCE_FUTURES:SKHYNIXUSDT`, wait for candles, then `addIndicator('FEED', {… pane: 'overlay'})` over `@priya/watch.chip-events`.
7. The owner: no login service is reachable from a lane, so `rig/o1.js` holds a stand-in session in the stores and puts the rig's token on requests to the local relay only. Stop the gateway pass-through first.
8. The link (`events-link`). The 2026-12-17 rig is `~/Documents/dev-notes/registry-market-watch-chart/run-artifacts/relay-rig.cts`, the same rig with `CHART_ORIGIN` for CORS. Run it with the relay checkout's own `tsx`, with `RELAY_ROOT`, `RIG_PORT` (18114), `RIG_TOKENS` and `CHART_ORIGIN=http://127.0.0.1:<lane port>`. Seed it with `unit-4-seed.mjs` beside it (`RIG_PORT`, `RIG_TOKENS`, `MAJORS`, `SERIES`): it writes `@priya/watch.korean-chip-stocks` (events only) and `@priya/watch.kospi-readings` (numbers and events), both public.
9. Signed out, no flag override, open `/chart/new?symbol=BINANCE_FUTURES%3ASKHYNIXUSDT&interval=1h&feedEvents=%40priya%2Fwatch.korean-chip-stocks` in Aside. Wait for candles, then read the chart store: `$pinia._s.get('chart').mergedAllCharts[0]`, its `metadata.symbol` and `interval`, the `onchart` rows of type `FEED` and their `settings.address`, and the count of `[data-testid^="feed-event-mark-"]`. Pass: the market, the interval, one `FEED` row for the address, marks over the axis, no second price scale, no dialog, and an address of `/chart/` with no query.
10. The refusals, each on a fresh tab: a private feed, `%40nobody%2Fwatch.gone`, and `javascript%3Aalert(1)`. Pass: the market chart with no `FEED` row and no message. Then `/chart/?symbol=…&feedEvents=…` (no `/new`) on a chart that already exists. Pass: nothing added.
11. To make a feed private on the rig, unshare the watch from `om`, or `PUT` the feed with `visibility: private` as the owner. The old link then opens the plain market with 0 marks.

### Seen 2026-12-17 (link, Aside, signed out)

- Driven on the branch `daryl/feed-events-link` (`0586d7748f`) before it merged as !15695 `8121989d`, lane 18180 against the relay rig on 18114. Desktop 1440 px and a phone width.
- `events-link` on `@priya/watch.chip-events`: 3 of 3 warm loads opened SKHYNIXUSDT at 4h with the row and 28 marks. The private feed, the missing feed and the bad address each added nothing.
- The joint journey with the registry lane on 18140: `Open on charts` led to `/chart/new?symbol=BINANCE_FUTURES%3ASKHYNIXUSDT&interval=1h&feedEvents=%40priya%2Fwatch.korean-chip-stocks`, which landed on `/chart/` with SKHYNIXUSDT at 1h, one `FEED` row, 12 marks and no dialog. After the unshare the same link opened the plain market with 0 marks.
- Evidence in `~/Documents/dev-notes/registry-market-watch-chart/run-artifacts/`: `unit-2-open.png`, `unit-2-open-phone.png`, `tmp-n1.png` (private), `tmp-n2.png` (missing), `tmp-n3.png` (bad address), `tmp-cold.png`, `unit-4-market-chart.png`, `tmp-unshared.png`, `unit-4-journey.log`.
- Unit specs only, not driven in a browser: the existing-chart case, a signed-in viewer's temporary layout, a feed already on the pane, and the form's `Anyone who can read this series sees it.` line.
- Pending: the link on production (pick !15710 open on 2026-12-17), a signed-in viewer, and the button on the deployed registry against the real relay.

### Seen 2026-12-16 (branch, Aside, desktop and 390 px, light and dark)

- Marks, card, next tag, band, both chart kinds. Add, edit and remove reached the relay.
- With the real `om` lane: turned on, marks on the open chart 32 s later with no reload; turned off, gone within a minute.
- Re-read against the merged source on 2026-12-17 (`a3d2fa60f4`), not driven again. Corrected then: when the next tag shows, who gets Add event, Edit and Remove, and what the `feeds` flag gates.
- Re-read on 2026-12-19 (`1933c0df9f`), not driven. Corrected then: the card lists the whole stack, and Remove is only on the owner's own events (`b797773dd1`).

### Handles

`feed-events-<chart index>`, `feed-event-mark-<key>`, `feed-event-band`, `feed-event-line`, `feed-event-reading`; the card `feed-event-card` with `feed-event-row-title`, `feed-event-edit`, `feed-event-remove`; the menu row `chart-ctx-add-event`; the form `feed-event-form` with `feed-event-title`, `feed-event-day`, `feed-event-reach`, `feed-event-save`.

## Gotchas

- Aside has no request blocking. Check `performance.getEntriesByType('resource')` for `relay.openmarket.xyz` instead.
- A relay without the `/events` routes answers 404 and the chart asks no more that session; a 401, 402 or 403 drops the marks. Reload after fixing the rig.
- The first `updateSymbolExchange` after boot can be dropped. Confirm the symbol changed and repeat (`open2` in `lib2.js`).
- The chart's add-alert button follows the pointer along the right edge and takes clicks there.
- Production, 2026-12-16: 27 marks and an owner card on a saved market chart. Not driven there: an owner's add, edit or remove.
- `aside repl` opened production signed in as the operator. Look only, and change nothing there.
- **The first load after the lane cold-starts can open BTC instead**, dropping both the symbol and `feedEvents`. Seen 2026-12-17 on the branch, then the same with the plain `/chart/new?symbol=BINANCE_FUTURES:SKHYNIXUSDT` link on `origin/main` code, so it is older than the link and seen only on a dev lane. Load once to warm the lane, then drive (`tmp-cold.png`).
- The link only adds on `/chart/new`. The address loses `feedEvents` at once, so prove the add from the store or the marks, never from the URL.
- Never send a seconds interval. The registry leaves `interval` out when the manifest has none or one in seconds; a dropped interval keeps the market at its default.
- A guest with the `feeds` flag off still gets the row; it refreshes by poll.
