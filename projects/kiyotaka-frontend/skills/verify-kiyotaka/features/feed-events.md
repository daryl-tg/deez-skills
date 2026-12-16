# A watch's events on the chart

A relay feed carries a short list of events beside its readings. The chart draws them as marks over the time axis on every pane that draws the feed. Merged 2026-12-16: main `693b3b1c` (!15588), production `6438a321` (!15604), relay `2f2dc2c0` (!67).

## Sub-features

- `events-marks`: filled once it has happened, hollow before, a diamond for the owner's own, dim for an estimated date, a shaded band for an event with an end. Marks closer than 18 px stack.
- `events-next`: the next event waits as a tag above the marks at the right edge while its time is further right than the view and the view still holds now. Scrolled back into the past, there is no tag.
- `events-card`: a press opens the card. Three rows, then a count that opens the rest.
- `events-owner`: on the owner's own feed, the card offers Remove on every event and Edit only on events the owner added. Add event is in the right-click menu only where the pane draws one of the owner's feeds that already holds an event. Viewers see none of the three. These follow the `feeds` flag; the marks and the card do not.
- `events-only-row`: a FEED row with events and no readings on the price pane has no price scale, no value and no cadence word.
- `events-off`: a feed with no event draws nothing and leaves the navigation buttons where they were. With events they rise 36 px.
- `events-replay`: a replay hides every event after its cursor.

## How to get to it (user POV)

- Open a chart of a feed, or a market chart with a `FEED` row over it, whose watch has events. The marks stand over the time axis with no setting to turn on. A row hidden with its eye hides its marks.
- Press a mark for the card; its title is a link where the event has one.
- The feed's owner right-clicks the plot and picks `Add event`, or presses a mark for `Edit` and `Remove from chart`.

## Driving it with control-kiyotaka

1. Start the relay rig and seed it: `~/Documents/dev-notes/chart-watch-events/run-artifacts/unit-2-relay-rig.cts` (its header names the env it takes), then `unit-2-seed.mjs`. The rig's port plus one is its login stub.
2. Start the lane with `VITE_LEDGER_API_ENDPOINT=http://127.0.0.1:<relay port>`.
3. If the v2 gateway name does not resolve but its address answers, run `run-artifacts/rig/gw.mjs` and add `VITE_V2_WEB_SOCKET_DOMAIN=ws://127.0.0.1:18116/v2/`. Without candles the chart never finishes loading.
4. Drive in Aside with `run-artifacts/rig/boot.js` + `lib.js` + `lib2.js`. Set localStorage `kiyo.flag-overrides` to `{"feeds":true}` and reload.
5. Open a feed: `updateSymbolExchange({symbol: 'feed:priya/watch.korean-chips:close', exchange: 'OM'}, 0, …)`. Read `[data-testid^="feed-event-mark-"]` (`data-shape`, `data-filled`, `data-next`, `data-ahead`, `data-count`).
6. The market chart: open `/chart/?symbol=BINANCE_FUTURES:SKHYNIXUSDT`, wait for candles, then `addIndicator('FEED', {… pane: 'overlay'})` over `@priya/watch.chip-events`.
7. The owner: no login service is reachable from a lane, so `rig/o1.js` holds a stand-in session in the stores and puts the rig's token on requests to the local relay only. Stop the gateway pass-through first.

### Seen 2026-12-16 (branch, Aside, desktop and 390 px, light and dark)

- Marks, card, next tag, band, both chart kinds. Add, edit and remove reached the relay.
- With the real `om` lane: turned on, marks on the open chart 32 s later with no reload; turned off, gone within a minute.
- Re-read against the merged source on 2026-12-17 (`a3d2fa60f4`), not driven again. Corrected then: when the next tag shows, who gets Add event, Edit and Remove, and what the `feeds` flag gates.

### Handles

`feed-events-<chart index>`, `feed-event-mark-<key>`, `feed-event-band`, `feed-event-line`, `feed-event-reading`; the card `feed-event-card` with `feed-event-row-title`, `feed-event-more`, `feed-event-edit`, `feed-event-remove`; the menu row `chart-ctx-add-event`; the form `feed-event-form` with `feed-event-title`, `feed-event-day`, `feed-event-save`.

## Gotchas

- Aside has no request blocking. Check `performance.getEntriesByType('resource')` for `relay.openmarket.xyz` instead.
- A relay without the `/events` routes answers 404 and the chart asks no more that session; a 401, 402 or 403 drops the marks. Reload after fixing the rig.
- The first `updateSymbolExchange` after boot can be dropped. Confirm the symbol changed and repeat (`open2` in `lib2.js`).
- The chart's add-alert button follows the pointer along the right edge and takes clicks there.
- Production, 2026-12-16: 27 marks and an owner card on a saved market chart. Not driven there: an owner's add, edit or remove.
- `aside repl` opened production signed in as the operator. Look only, and change nothing there.
