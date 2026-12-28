# Chart catalog reads

*Re-driven 2026-12-29 (nightly), tree `ce58e6482` (origin/main, v0.515.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`). New: `chart-script-defaults` (#3119), for `RSI`, `EMA`, `SMA`, `BB`, `MACD` and `VOLUME_BUBBLES`; `chart-push-data-off` is live for the first time. Also `schema rsi`, `nonsense`, `indicator list --query rsi`, `drawing schema TrendLine` and `no_active_workspace`. Not driven: anything that needs a chart. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261229/r1/` (`cli/01-*`, `cli/06-*`, `cli/08-*`).*

*Re-driven in part 2026-12-28 (nightly), tree `afc721de1` (origin/main, v0.513.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`), no drift: `chart indicator schema rsi --keys period`, `indicator_unknown`, an unknown drawing tool, and `no_active_workspace` on a push. Added from source: a series push refused because the watch's data is off. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261228/r1/` (`cli/16-source.txt`).*

*Re-driven 2026-12-22 (nightly), tree `84ba691c6` (origin/main, v0.512.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`). The catalogue recipe with no drift, and the first live refusals of `chart-push-market` (#3036). A stamped push was not driven: it needs a chart workspace. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261222/r1/` (`cli/50-*` to `cli/58-*`, `cli/c*`).*

*Re-driven 2026-12-13 (nightly), tree `2586b9c4fb` (origin/main, v0.511.0+internal), guest lane on 18160 through `bootstrap.internal.ts` (PR #24's wrapper). `indicator schema rsi` (`target.kind` `stock`, `@om-core/rsi` 0.1.1, `period` int default 14) and with `--keys period`; `nonsense` exit 2 `indicator_unknown`; `TECHNICAL_SCRIPT --sub-type RSI` (`target.kind` `script`); `TECHNICAL_SCRIPT` alone exit 2 `invalid_arguments`; `@om-core/rsi` exit 2 `kind_retired`; `EMA --sub-type RSI` exit 2 `stock_indicator_subtype` (`subType does not apply to the stock indicator 'EMA': om draws it as its own series.`); `indicator list --query rsi` (`scriptSubTypes` `["RSI"]`, packages); `drawing schema DisjointChannel` (`anchorCount` 3); `chart status` `workspaces: []`. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261213/r1/` (`cli/cc*`).*

*Re-driven 2026-11-30 (nightly), tree `e02fd3b840` (origin/main, v0.500.0+internal, SDK 0.503.0; contracts 5.74.0), guest lane on 18184 through `bootstrap.internal.ts`. First live proof of `chart-drawing-anchors` (#2775, #2776): `drawing schema DisjointChannel` reads `anchorCount: 3` (`topLeft`, `topRight`, `bottomRight`) and `DoubleCurve` `anchorCount: 4`; four `drawing add` shape refusals exit 2 `CLIENT_VALIDATION` without reaching the relay; three earlier shapes pass the anchor check and stop at the relay with `UNAUTHORIZED` `invalid api key` on a guest. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261130/r1/` (`cli/46-*`, `cli/47-*`).*

*Re-driven 2026-11-15 (nightly), tree `5a4cb146d4` (origin/main, v0.495.0+internal), guest lane on 18185 started through `bootstrap.internal.ts`, booted with no guest 429. `chart indicator schema rsi` (with and without `--keys period`), `nonsense` exit 2 `indicator_unknown`, `@backquant/order-blocks` exit 2 `kind_retired`, `TECHNICAL_SCRIPT` with no `--sub-type` exit 2 `invalid_arguments`, `--sub-type RSI` (`target.kind script`), `--sub-type NOPE` `indicator_unknown` naming the 15 chart scripts; `indicator list --query rsi` (`scriptSubTypes: ["RSI"]`); `drawing schema TrendLine`, `trend_line` exit 2 `invalid_options`; `chart status` `workspaces: []`. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261115/r1/` (`cli/08-chart-catalog.txt`).*

*Re-driven 2026-11-11 (nightly), tree `0ad4768f66` (origin/main, v0.494.0), guest lane on 18181, booted with no guest 429. `chart indicator schema rsi` (`@om-core/rsi`) and `chart drawing schema` (`anchorFormat`, `TrendLine` first); `chart status --format json` reads `workspaces: []` on a lane with no chart. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261111/r1/`.*

*Re-driven 2026-11-10 (nightly), tree `c9bc93a355` (origin/main, v0.493.1), guest lane on 18143, booted with no guest 429. `chart indicator schema rsi` (`@om-core/rsi` 0.1.1) and `chart drawing schema` (`TrendLine` first). Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261110/r1/` (`cli/ind-schema.txt`, `cli/draw-schema.txt`).*

*Re-driven 2026-11-09 (scheduled maintenance), tree `0d3d29cd27` (origin/main, v0.493.0), bare lane on 18145 (dummy `OM_API_KEY`, dead service URLs) with a scripted fake model on 18144. `chart indicator schema rsi` (the `period` field, the `TECHNICAL_SCRIPT` note), `nonsense` exit 2, `chart drawing schema`. Evidence: `http://127.0.0.1:8098/verify-om-maint-20261109/r1/`.*

*Re-driven 2026-11-09 (nightly), tree `5bfa0ccf6` (origin/main, v0.492.0), guest lane on 18143, booted with no guest 429. `chart indicator schema rsi`, `chart drawing schema`. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261109/r1/` (`cli/40-41`).*

*Re-driven 2026-11-08 (nightly), tree `5590b4d1c` (origin/main, v0.492.0), guest lane on 18141, booted in 2 s with no guest 429. `chart indicator schema rsi --format json` (`@om-core/rsi` 0.1.1, `spec: declared`), `chart drawing schema --format json` (`anchorFormat`, `TrendLine` first). Not re-driven: `chart indicator list` and the other drawing tools. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261108/r1/` (`cli/60-61`).*

*Re-driven 2026-11-07 (nightly), tree `05f450fc5` (origin/main, v0.492.0), guest lane on 18141, booted with no guest 429. `chart indicator list --query rsi`, `chart indicator schema rsi` (`@om-core/rsi`, `period` 14), `chart drawing schema` (`anchorFormat`, `TrendLine`). Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261107/r1/` (`cli/72-74`).*

*Re-driven 2026-11-06 (nightly), tree `50fcc594b` (origin/main, v0.492.0), guest lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), booted at 19:18Z with no guest 429, host load average 10 falling to about 3.3. `chart drawing schema` (`anchorFormat role=<epochSeconds>:<price>`, TrendLine first), `chart indicator list --query rsi` (`scriptSubTypes ["RSI"]`, wrun packages), `chart indicator schema rsi` (`@om-core/rsi` 0.1.1, `spec: declared`). Evidence: `http://127.0.0.1:8098/vom-nightly-20261106/r1/` (`cli/chart-*`).*

*Re-driven 2026-11-05 (nightly), tree `3a0ea623e` (origin/main, v0.492.0), guest lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), booted in 2 s at 19:19Z with no guest 429, host load average about 4.4. `chart drawing schema` (`anchorFormat role=<epochSeconds>:<price>`, TrendLine first), `chart indicator list --query rsi` (`scriptSubTypes ["RSI"]`, wrun packages), `chart indicator schema rsi` (`@om-core/rsi` 0.1.1, `spec: declared`). Evidence: `http://127.0.0.1:8098/vom-nightly-20261105/r1/` (`cli/chart-*`).*

*Re-driven 2026-11-04 (nightly), tree `9acb5fb56` (origin/main, v0.491.0), guest lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), booted in 2 s at 19:19Z with no guest 429, host load average about 3.5. `chart indicator schema rsi` (`@om-core/rsi` 0.1.1, `period` 14), `schema nonsense` exit 2 `indicator_unknown` (the hint still lists the kScript form), `indicator list --query rsi`, `drawing schema` (`anchorFormat role=<epochSeconds>:<price>`). Evidence: `http://127.0.0.1:8098/vom-nightly-20261104/r1/` (`cli/150-153`).*

*Re-driven 2026-11-03 (nightly), tree `777ee7f21` (origin/main, v0.488.0), lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 2.8; the first `up` died on a guest sign-in 429 (35 minutes) and the lane booted in 3 s at 19:55Z. `chart indicator schema rsi` (`@om-core/rsi` 0.1.1, `period` 14), `schema nonsense` exit 2 `indicator_unknown` (the hint still names the kScript form), `indicator list --query rsi`, `drawing schema` (`anchorFormat role=<epochSeconds>:<price>`), all before the boot except the list. Evidence: `http://127.0.0.1:8098/vom-nightly-20261103/r1/` (`cli/chart-schema-*.txt`, `cli/133-134`).*

*Re-driven 2026-11-02 (scheduled maintenance), tree `587ce2d0b` (origin/main, v0.480.3), lane on 18168 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 5. `chart indicator schema rsi` (`target.kind stock`, `package @om-core/rsi`, `version 0.1.1`, `period` int default 14 min 1 max 2500), `--keys period`, `schema nonsense` → exit 2 `indicator_unknown`, `indicator list --query rsi` (`scriptSubTypes ["RSI"]`, `wrun/@om-core/…` packages), `drawing schema` (`anchorFormat`, `TrendLine`).*

*Re-driven 2026-11-02 (nightly), tree `2567b7974` (origin/main, v0.480.3), lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 4. `indicator schema rsi` returned `target.kind stock`, `@om-core/rsi` 0.1.1 and `fields`; `nonsense` exit 2 `indicator_unknown` (its hint still lists `a registry kScript (legacy) indicator package (@scope/name)`); `indicator list --query rsi` returned `indicators: []`, `scriptSubTypes: ["RSI"]` and `packages` rows (`wrun/@om-core/ichimoku/conversion`, …); `drawing schema` returned `anchorFormat` and `tools` (`TrendLine`, …); `@backquant/order-blocks` exit 2 `kind_retired`. Not driven: `--keys period`, the `--chart`/`--workspace` forms. Evidence: `http://127.0.0.1:8098/vom-nightly-20261102/r1/` (`cli/11`, `cli/187-190`).*

*Re-driven 2026-11-01 (nightly), tree `7ce379c45` (origin/main, v0.480.3), lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 2.9. `chart indicator schema rsi` (`@om-core/rsi` 0.1.1, `period` int 14, 1..2500) and `schema nonsense` (exit 2 `indicator_unknown` listing the stock names); `indicator list --query rsi` (`indicators: []`, `scriptSubTypes: ["RSI"]`, `packages` with `wrun/@om-core/rsi/rsi`); `drawing schema` (`anchorFormat` `role=<epochSeconds>:<price>`, `tools` led by `TrendLine`). New for #2234: `chart indicator schema @backquant/order-blocks` exit 2 `kind_retired` (`kScript packages are retired, so a registry reference (@backquant/order-blocks) no longer adds to a chart.`) before any registry call, while the `indicator_unknown` message still lists `a registry kScript (legacy) indicator package (@scope/name)` as an accepted form (README, product gaps). Evidence: `http://127.0.0.1:8098/vom-nightly-20261101/r1/` (`cli/64-68`).*

*Re-driven 2026-10-31 (nightly), tree `dfefe0a21` (origin/main, v0.480.2), lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 1.6: `chart indicator schema rsi` (`@om-core/rsi` 0.1.1, `period` int 14, 1..2500) and `schema nonsense` (exit 2 `indicator_unknown` listing the stock names). `indicator list` and `drawing schema` were not re-driven. Evidence: `http://127.0.0.1:8098/vom-nightly-20261031/r1/` (`cli/74-75`).*

*Re-driven 2026-10-30 (scheduled maintenance), tree `3cb50a821` (origin/main, v0.478.0), fresh lane on 18165, host load average about 140. `chart indicator list` 65; `indicator schema rsi` names `@om-core/rsi` 0.1.1; `drawing schema` reads `anchorFormat` `role=<epochSeconds>:<price>`. Evidence: `http://127.0.0.1:8098/verify-om-maint-20261030/r1/`.*
*Re-driven 2026-10-30 (nightly, smoke depth), tree `3cb50a821` (origin/main, v0.478.0), lane on 18163: `chart indicator schema rsi --format json` returned `@om-core/rsi` 0.1.1 (`Relative Strength Index`) with one `period` field (`int`, default 14, min 1, max 2500). With no argument it exits 1 with `missing required argument 'type-or-id'`. Drawing schemas and `indicator list` were not re-driven. Evidence is local only (the `8098` renderer did not answer): `artifacts/vom-nightly-20261030/r1/`.*

*Re-driven 2026-10-29 (scheduled maintenance, smoke depth), tree `7ec575e55` (origin/main, v0.467.0 plus #2194), fresh lane on 18161. `chart indicator list` returned 65 indicators. `chart indicator schema RSI` resolved `@om-core/rsi` 0.1.1, and `chart drawing schema` returned `{anchorFormat, tools}`. Evidence: `http://127.0.0.1:8098/verify-om-maint-20261029/r1/`.*

*Re-driven 2026-10-29 (nightly, smoke depth), tree `32ca0d6c7` (origin/main, v0.467.0), lane on 18103: `chart indicator list --query rsi` (`indicators: []`, `scriptSubTypes: ["RSI"]`, and `packages` led by `wrun/@om-core/ichimoku/conversion`) and `chart drawing schema` (`anchorFormat`, `tools`). Evidence: `http://127.0.0.1:8098/vom-nightly-20261029/r1/`.*

*Re-driven 2026-10-28 (scheduled maintenance, smoke depth), tree `186030b63` (origin/main): `chart indicator list --query rsi`, `chart indicator schema rsi` (`@om-core/rsi` 0.1.1) and `chart drawing schema`. Steps not named here keep the record below. Evidence: `http://127.0.0.1:8098/verify-om-maint-20261028/r1/`.*

*Verified: 2026-10-28, tree `a8fa10974` (origin/main, v0.466.0), lane on 18103 with no chart tab. `indicator schema rsi` returned `{target, spec, fields, paint, note}` with `target.kind stock` and `@om-core/rsi` 0.1.1. `nonsense` returned `indicator_unknown` (exit 2). `indicator list --query rsi` returned `{indicators, scriptSubTypes, packages}`, and `drawing schema` returned `{anchorFormat, tools}`. Not driven: the `--chart`/`--workspace` forms, metric ids and `TECHNICAL_SCRIPT --sub-type`. Previous stamp `8fe6a8432` is an ancestor (10 commits).*

A user (or an agent) asks what an indicator or drawing tool accepts before
putting it on a chart: its settings, their kinds, defaults and ranges, and which
package draws it. These are catalog reads. They need no chart open, unlike the
chart verbs that change a workspace, which need a human's GUI chart tab.

## Sub-features

- `chart-indicator-schema`: `om chart indicator schema <type>` describes one
  indicator's settings (new in v0.462.0, `chart_indicator_schema`).
- `chart-indicator-list`: `om chart indicator list [--query t]` lists the
  indicator catalog without a workspace.
- `chart-drawing-schema`: `om chart drawing schema [tool]` lists drawing tools
  or describes one.
- `chart-drawing-anchors` (added 2026-11-30, #2775, #2776): `om chart drawing add`
  checks a tool's anchors against what the chart stores before it calls the
  relay, so a wrong shape is refused offline. `drawing schema <tool>` names the
  count and roles: `DisjointChannel` takes 3 (`topLeft`, `topRight`,
  `bottomRight`; the fourth corner is mirrored), `DoubleCurve` 4 (`start`,
  `apex1`, `apex2`, `end`). Live refusals, exit 2 `CLIENT_VALIDATION`:
  `DoubleCurve expects start, apex1, apex2, end; missing apex1, apex2`,
  `DisjointChannel expects topLeft, topRight, bottomRight; missing bottomRight`,
  `role 'apex' does not apply to Curve; expected start, end, bow`. The earlier
  published shapes are accepted again (#2776): a `Curve` as three `point`
  anchors (read as `start`, `end`, `bow`), an `Arrow` as one `point`, and a
  `HorizontalRay` as `start` and `end` all pass the check and reach the relay,
  which a guest answers `UNAUTHORIZED` `invalid api key`. Placing the drawing
  and `chart drawing auto`'s too-few-swings refusal need a signed-in chart.

- `chart-push-market` (#3036; the refusals live 2026-12-22, the drawing itself
  source): what you send to a chart belongs to one market, and the web chart
  draws it only while the pane shows that market. `chart series push` (a metric
  or `--kind levels`, off the main pane), `chart widget push` (`drawings`,
  `ladder`), `backtest chart` and `backtest play` send `asset` (`EXCHANGE:SYMBOL`); a backtest also sends `revision`. A metric or
  a backtest names its own market; levels, drawings and a ladder take the pane's,
  so om must be able to read the pane (`chart indicator preview` uses the same
  check). Refusals, exit 2:
  - No workspace at all: `no_active_workspace` (series, widget, preview).
  - `--workspace-id <id>` the daemon is not attached to: levels and drawings
    answer `chart_market_not_attached` `The daemon is not attached to workspace
    <id>, so chart 0's market is unknown.`, hint `Run om chart select <id>`; a
    metric series answers `invalid_selector` `The chart's current market is
    unavailable.`; the preview answers `wrun_preview_not_attached`.
  - A pane whose market cannot be read: `chart_market_pane_unreadable` (source).
  Items on another market no longer use up the pane's slots, and a relay that
  refuses the new fields gets the push without them (source,
  `runner/collab/pushed-market.ts`, `runner/collab/bridge.ts`).
- `chart-push-data-off` (live 2026-12-29, exit 2): `chart series push` from a watch whose data is off is refused `chart_data_off` (`actions/collab/series-push.ts:447`). `om watch data <watch> [on|off]` reads and switches it; on a guest home `on` answers `Chart: not added, no chart sign-in (om login)` (live).
- `chart-script-defaults` (#3119, live 2026-12-29): the schema of a chart script
  states the default the chart draws. `RSI` period 14, `EMA` and `SMA` 9, `BB`
  20 and 2, `MACD` 12, 26 and 9 (`RSI`, `EMA` and `SMA` all read 26 before).
  - A palette has no default: `colors` reads `Up to 4 hex colors, like #2962FF.
    Left out, the chart's theme picks them.` The number is the script's own.
  - A colour given by name is refused with the forms it takes (tests only; it
    needs a chart to add the script to).
  - `VOLUME_BUBBLES` alone is read as the script of that name.

## How to get to it (user POV)

- `om chart indicator schema rsi` before `om chart indicator add`.
- In chat, the agent calls `chart_indicator_schema` to check setting names.

## Driving it with control-om

Preconditions: a lane the run started. No chart, workspace or account needed.

- **Describe a stock indicator.** `control-om om -- chart indicator schema rsi
  --format json`. Assert `target.kind` `stock`, `target.package`
  `@om-core/rsi`, and a `fields[]` entry with `key` `period`, `kind` `int` and
  numeric `default`/`min`/`max`. Assert the shape, not the version.
- **Filter keys.** `--keys period` returns only that field.
- **Unknown type.** `chart indicator schema nonsense --format json` returns
  `indicator_unknown`, and its message lists the accepted stock names.
- **A chart script.** `chart indicator schema TECHNICAL_SCRIPT --sub-type RSI
  --format json` returns `target.kind` `script` with `subType` `RSI` and its
  `fields` (`colors`, `width`, `period` default 14, `smooth`, all `exact`). Without
  `--sub-type` it exits 2 with `invalid_arguments` (`indicatorType
  TECHNICAL_SCRIPT needs subType: …`); an unknown sub-type such as `NOPE` is
  `indicator_unknown`, naming the chart's scripts (`VOLUME_BUBBLES`, …,
  `PSAR`).
- **The catalog.** `control-om om -- chart indicator list --query rsi
  --format json` returns `indicators`, `scriptSubTypes` and `packages`. Each
  package row carries `id` (`wrun/@om-core/rsi/rsi`), `placement` and `params`.
- **Drawing tools.** `control-om om -- chart drawing schema` with no tool lists
  every supported tool. An unknown tool returns `invalid_options` with a hint to
  run it bare.

- **A push with no chart** (`chart-push-market`). `control-om om -- chart widget
  push --kind drawings --id d1 --title probe --items
  '[{"kind":"line","x1":1,"y1":1,"x2":2,"y2":2}]' --format json` answers
  `no_active_workspace`; add `--workspace-id deadbeef` for
  `chart_market_not_attached`. The levels form is `chart series push --id s1
  --title probe --kind levels --prices '[1,2]' --values '[1,2]' --pane overlay
  --dock right`: a title under three characters or no `--dock` is refused
  `invalid_options` first.

## Gotchas

- `--sub-type` belongs to `TECHNICAL_SCRIPT` only. On a stock name it exits 2
  `stock_indicator_subtype` (`subType does not apply to the stock indicator
  'EMA': om draws it as its own series.`, hint: pass `TECHNICAL_SCRIPT` with
  that subType), driven 2026-12-13. A word that draws several outputs answers
  `indicator_output_ambiguous` with `Add one at a time: …` (source only).
- A `Curve` sent two `point` anchors is refused `role 'point' does not apply
  to Curve; expected start, end, bow`, although three `point` anchors are
  accepted (live 2026-11-30). The refusal reads as if `point` never works.
- Driven non-interactively (stdout piped), `chart indicator schema rsi` printed
  JSON even without `--format json`. Source also has a text renderer (a head
  line, then one row per setting), so pass `--format json` explicitly rather
  than relying on either.
- `--chart <n>` or `--workspace <id>` switches these verbs to the workspace
  document (`indicatorId` form). A headless lane has no workspace, so that form
  belongs with the chart mutation verbs, which stay `live verification pending`.
- `trend_line` is not a tool name. Take names from the bare `drawing schema`
  listing rather than guessing.
- **A bare `@scope/name` is refused, not described.** Since #2234
  (`4f4903ab9`) `chart indicator schema @scope/name` and
  `chart_indicator_schema {indicatorType:"@scope/name"}` exit 2 `kind_retired`
  before any registry read; the Indicator forms are the metric id
  `wrun/@scope/name/<output>` or `om open <package>`. See
  [kScript retirement](./kscript-retirement.md). The `indicator_unknown` hint
  still names the retired form (a product gap, README).
