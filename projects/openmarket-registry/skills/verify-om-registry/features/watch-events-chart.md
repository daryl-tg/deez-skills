# A shared watch's events: the Chart block and its tabs

A watch pack shared live may carry `events_chart` (contracts 5.87.0): its events feed and, for a
watch with no numbers of its own, the market it watches. A watch over a market price gets a Chart
block where the Series block stands: the symbol and venue, how many events are on the chart, the
next date, the three newest events, who reads them, and `Open on charts`, which opens that market
with the watch's events on it. A watch with its own numbers and events gets one panel with two tabs,
Series as before and Events. A page without the field is byte for byte what it was.

Re-driven 2026-12-23 on openmarket-registry `3c5d19fc` (fresh detached worktree, Bun 1.3.14; lane
18168 from `unit-3-lane.ts` with its sample relay; because Aside's daemon listened but answered
nothing, the browser steps ran on `agent-browser`): the market page's Chart block with 146 events
and its button's `feedEvents` link, no tabs there, and the Series and Events tabs by click and
ArrowLeft. The sample's dates move with the day, so the next date now reads "around 6 Jan 2027". Not
driven: what the 2026-12-18 pass left out.
Re-driven 2026-12-18 on the merged tree, openmarket-registry `106a0dfb` (fresh detached worktree,
Bun 1.3.14; Aside's REPL; lane 18142 from `unit-3-lane.ts` with its built-in sample relay): the
market page's Chart block and the button's `href`, no tabs on the market page, no sideways scroll
at 390 px, and the tabs on `/@priya/kospi-readings` ("Seen 2026-12-18" below). Not driven: the
relay rig and its chart lane, the private feed, the no-script page and the compatibility replay,
nor anything the 2026-12-17 pass left out.
Driven 2026-12-17 on the branch `daryl/market-watch-chart` (uncommitted, later `39be8d97`),
merged as !363 `106a0dfb` the same day. Aside, desktop and phone, lane 18140 from `unit-3-lane.ts`,
first against its built-in sample relay, then against the relay rig on 18114 with the chart lane on
18180. The compatibility replay ran again on the rebased tree pinned to contracts 5.87.0 from npm:
1,932 public packages, PASS. Not driven: the deployed registry, a signed-in share from `om` to a
real registry, a signed-in visitor, a knock or private door and a priced pack in a browser (tests
only).

## Sub-features

- `chart-block`: a market watch's page shows `section.wt#chart` in the Series panel's look:
  `Chart`, the symbol with the venue's words (`SKHYNIXUSDT`, `Binance Futures`), the count (`136
  events on the chart` against the relay rig, `146` from the lane's sample relay), `Next` with its
  day, the three newest events newest first with their days, `Read by anyone`, then `Open on
  charts`. An estimated day says `around` (`Next Korea December trade data · around 1 Jan
  2027`). A title with an https link opens
  it; other links and event sources are not drawn.
- `chart-button`: for a market the button opens
  `<chart>/new?symbol=<EXCHANGE>:<SYMBOL>&interval=<iv>&feedEvents=<@scope/name>`, each part
  URL-encoded, the interval left out when the manifest has none or one in seconds. For a watch with
  numbers it opens the feed, as the Series button does.
- `events-tabs`: a watch with numbers and events gets tabs, Series first and unchanged, Events
  second. The arrow keys, Home and End move between them; a link to `#events-panel` opens the
  second. With scripts off there are no tabs and both blocks show, one under the other. A watch
  with numbers only keeps its Series block alone.
- `events-read`: one anonymous relay read of the feed's `/events` inside the page's 1.5 s budget,
  cached 60 s, only behind a public door of a free pack. No answer keeps the block, its `Read by`
  row and the button, and drops the count and the events. An empty list draws no Chart block and
  no Events tab.
- `events-closed`: behind a knock or private door the Chart block names the market and who reads,
  with no relay read and no button. A priced pack shows neither and asks the relay nothing.
- `events-compat`: every package published before !363 renders the same page and the same `/v1`
  answers.

## How to get to it (user POV)

- Share a watch over a market price from `om` with its events on (`om watch events <watch> on`,
  then `om watch share <watch>`), then open its page, `/@<scope>/<name>`.
- Press `Open on charts` in the Chart block, or the Events tab on a watch that has numbers too.

## Driving it with control-om-registry

The Chart block needs a stored share with `events_chart` and a relay that holds events. `$CR up`
cannot store one without an `om` share, so this recipe uses the run's own lane script, which
loads the registry tree with its test helpers.

1. Make a detached worktree of openmarket-registry at `origin/main` (`106a0dfb` or later) and run
   `bun install --frozen-lockfile`.
2. Start the lane from `~/Documents/dev-notes/registry-market-watch-chart/run-artifacts/`:
   `REGISTRY_REPO=<worktree> LANE_PORT=<port> bun unit-3-lane.ts`. With no `LANE_RELAY_URL` it
   answers from a built-in sample (146 events, 400 hourly bars). It holds three pages from
   `fixtures/`: `/@priya/korean-chip-stocks` (market and events), `/@priya/kospi-readings`
   (numbers and events) and `/@priya/kospi-readings-numbers-only`. `LANE_WATCH_PAGE_V2=off` gives
   the old page; `LANE_CHART_URL` sets the button's chart.
3. For a real relay, start `relay-rig.cts` and seed it with `unit-4-seed.mjs` (both beside the
   lane script; the kiyotaka guide `feed-events.md` step 8 names their env), then pass
   `LANE_RELAY_URL=http://127.0.0.1:18114`. For the whole path, start a chart lane on the relay
   rig and pass its `/chart` as `LANE_CHART_URL`.
4. In Aside, open the market page. Read the text of `section.wt#chart` and the button's `href`.
   Pass: the rows above and the link with `feedEvents`. On a phone width, no sideways scroll.
5. Open `/@priya/kospi-readings`. Pass: the Series panel shows and the Events panel is hidden;
   after a click on Events the Events panel shows; ArrowLeft brings Series back. With scripts off,
   both blocks show one under the other (`unit-3-exec-noscript.png`).
6. Make the feed private on the rig (`PUT /api/v2/feeds/priya/<name>` with
   `visibility: private` and the rig's `OWNER` token) and wait 60 s. Pass: the Chart block stays with its button and drops the
   count and titles.
7. The compatibility check, from the same folder:
   - `python3 -I fetch-live.py` saves the latest version of every public package on
     `https://registry-staging.openmarket.xyz` into `live-manifests/` (1,932 on 2026-12-17). It
     skips files it already has; empty the folder to refresh.
   - Install two trees, the base (the commit before the change, or what is deployed) and the head.
   - `bun unit-3-tools/replay-live.ts <base tree> base.json`, the same for the head, then
     `python3 -I unit-3-tools/compare-live.py base.json head.json`. Pass: every group reads `SAME`
     and the last line `PASS`. The 12 envelopes and 12 publishes the old code already refused stay
     refused.
   - `REGISTRY_REPO=<head tree> bash unit-3-compat.sh` replays the inputs of main's own page tests
     through both trees, then a control that gives one page `events_chart` and must fail.

### Seen 2026-12-18

- Merged tree `106a0dfb`, lane 18142 with the sample relay, in Aside. Market page:
  `Chart SKHYNIXUSDT Binance Futures 146 events on the chart`,
  `Next Korea December trade data · around 1 Jan 2027`, the three newest events (16 Dec, 14 Dec,
  25 Nov), `Read by anyone`, `Open on charts` linking
  `http://127.0.0.1:18150/chart/new?symbol=BINANCE_FUTURES%3ASKHYNIXUSDT&interval=1h&feedEvents=%40priya%2Fwatch.korean-chip-stocks`.
  No tablist on the market page; at 390 px wide no sideways scroll.
- Tabs on `/@priya/kospi-readings`: Series shown and Events hidden; a click on Events swaps them;
  ArrowLeft brings Series back.
- Not re-run: steps 3, 6 and 7 (the relay rig and chart lane, the private feed, the compatibility
  replay) and the no-script page.

### Seen 2026-12-17

- Market page against the relay rig: `Chart SKHYNIXUSDT Binance Futures 136 events on the chart`,
  `Next Review my SK hynix position · 22 Dec`, three newest events, `Read by anyone`,
  `Open on charts` linking
  `/chart/new?symbol=BINANCE_FUTURES%3ASKHYNIXUSDT&interval=1h&feedEvents=%40priya%2Fwatch.korean-chip-stocks`.
  No tabs on the market page. The button opened the market with 12 marks on the chart lane.
- Tabs on `/@priya/kospi-readings`: Series first, Events on a click, Series again on ArrowLeft.
  Desktop, phone, light theme and no-script captures.
- After the feed went private: the signed-out events read went from 200 to 403, the page kept the
  Chart block without titles, and the old link opened the plain market with 0 marks.
- Compatibility, final run with the rank key pinned: 1,932 envelopes, 1,611 sheets and catalog
  rows, 311 watch-pack pages and publishes, 289 follow answers, 10 agent pages and 6 list pages,
  all `SAME`, PASS. The tests' own inputs: 661 pages, 326 watch page data, 84 served pages, 168
  assets and 234 `/v1` answers, all the same; the control failed as it must.
- Evidence in `~/Documents/dev-notes/registry-market-watch-chart/run-artifacts/`:
  `unit-3-market.png`, `unit-3-market-phone.png`, `unit-3-tabs-series.png`,
  `unit-3-tabs-events.png`, `unit-3-tabs-phone.png`, `unit-3-exec-*.png` (light, no script),
  `unit-4-journey.log`, `unit-3-published-diff-final.log`, `unit-3-compat.log`; the published pages
  from before the change are in `baseline/`.
- Pending: the deployed registry (the operator's sync), a real signed-in share from `om` landing
  here, a signed-in visitor, a knock or private door and a priced pack in a browser, and the 110
  paid indicators that answer 402 and were not replayed.

## Gotchas

- The events read is cached 60 s. After a change on the relay, wait or restart the lane.
- The replay pins the clock to 2026-12-17 12:00 UTC and the rank key to
  `rankKeyOf(Buffer.alloc(32, 7))`. List pages order by that key, so without it the two trees
  never compare equal.
- `replay-live.ts` and the lane import the tree's `test/` helpers and `node_modules`, so each tree
  needs its own install and its test folder.
- `unit-3-compat.sh` puts a Bun 1.4.3 from `~/dev-notes-artifacts/om-agents-live-e2e/rig/` on
  `PATH`. Change that line on a host without it.
- A registry behind contracts 5.87.0 refuses a pack with `events_chart`. `om` checks first and
  refuses the share with `registry_contracts_behind`, so rolling the registry back past !363 would
  refuse such packs.
- Only a public door of a free pack reads the relay. A knock door shows the market and no button,
  which can read like a missing relay answer; check the door first.
