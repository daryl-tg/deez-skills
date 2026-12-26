# Watch charts on their watch's feed

*Re-checked 2026-12-27 (nightly), tree `5a3056f21` (origin/main, v0.513.0+internal), from source only: two holds were missing (`data-off` and `create-closed`, below). Nothing was driven.*

*Re-driven 2026-12-20 (nightly), origin/main `ae426e9ff` (v0.511.0+internal), relay main `027a047`, on the series rig (`shared-watch-series.md`, "The rig") with its stub set to the `free` feed tier. Driven: the `slot-reclaim` sweep for the first time on merged code: an orphaned home feed was deleted at the `feed_quota` refusal and the refused feed was made within 80 ms. Also driven: the held case, where every feed is in use, and the release after `om feed delete`. Not driven: `realign` and `legacy-title`, which need a chart made before #2475. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261220/r1/reclaim/`.*

*Re-checked 2026-11-22 (nightly), tree `01482928a5` (origin/main, v0.496.0+internal). Heading only: `Driving it` is now `Driving it with control-om`, the map's contract. Source strings spot-checked clean (`feed_push_outbox.auto_feeds`, `keeps its snapshot: feed_quota`). Nothing driven: it needs a signed-in relay account at its feed limit.*

*Verified: 2026-11-20, merged main `2d01b6b5d4`, relay `9199a77`, collab `18845f6`, on local rigs with the made-up account `@rig`. Two slices touched this surface while proving other features. Driven: a new watch's chart series pushed from chat stayed a snapshot, the lane made the watch's relay feed within a minute, and a second push stored the `FEED` record on `@rig/watch.<slug>` in the rig's collab. An account was filled to the real relay's free limit of 25 feeds with `om feed append`, and `om feed delete` removed a chart series' feed. Not driven: `realign`, `legacy-title`, and the `slot-reclaim` sweep, which the fill run did not look for. Evidence `~/Documents/dev-notes/om-2026-11-20-e2e-verify/run-artifacts/s2/phaseB/c12-*.txt` and `run-artifacts/s3/evidence/c12-feed-delete.txt`, `c13-feed-quota.txt`. Galleries `http://127.0.0.1:8098/om-1120-e2e/s2/` and `http://127.0.0.1:8098/om-1120-e2e/s3/`.*

*Verified: 2026-11-17, live on a signed-in daemon (`@dboon333`, free-tier relay scope of 25 feeds) built from PR #2573's first commit (`8c3e1eb75d`). Merged 2026-11-18 as `b935174603`. The realign and the title rewrite were driven live. The quota-triggered slot reclaim in the merged code was not driven live, because the home was already under its limit; its deletion set was proved by the first commit's live run and by replaying the merged code on a copy of the home database. Evidence: `http://127.0.0.1:8098/om-chart-series-adapt/r1/`.*

A charted watch's series loads from the watch's relay feed (#2475), titled by what it measures (#2533). This entry covers how charts made before those changes catch up, and how a home reclaims feed slots when the relay refuses a feed at the account's limit.

## Sub-features

- `realign`: a cleared series whose main pane, or FEED pane, still draws the series' old per-key feed (`feed:<scope>/watch.<slug>.<key>:value`) moves to the watch's feed (`feed:<scope>/watch.<slug>:<key>`) at that watch's next reading. A pane on any other feed or column is left as drawn.
- `legacy-title`: a series or FEED pane titled `<watch label>: <key>` by om takes the measure title a new chart gets (`Current wave height`). A title anyone else wrote stays.
- `slot-reclaim`: a `feed_quota` refusal starts one sweep. It reads every chart workspace the home holds rows for, deletes this scope's auto feeds that no pane draws, no configured or archived watch needs, no stored series names and no published series uses, then lifts the day-long hold so the refused feed is made on the next flush. The daemon log reads `[feed-push-outbox] <address>: not created: the account's feed limit is reached (409 feed_quota); its queued readings wait a day, the chart keeps its snapshot meanwhile`, then either `feed limit reached: deleted N feed(s) nothing on this home uses (<addresses>); the refused feed is tried again now` or `feed limit reached: no feed deleted, <reason>`. The reasons are: `no account scope`, `this home made no other feed`, `a chart workspace could not be read`, `the authored series could not be read`, `every feed this home made is in use`, `no unused feed was left to delete`, `the relay did not delete …`. If any watch file cannot be read, the sweep leaves every `watch.` feed alone (source, `push-outbox.ts` `reclaimFeedSlots`). Live 2026-12-20.
- `quota-hold` (#2693, live 2026-12-20): while a feed is held, `om watch list` and `om watch show` give the watch the status `feed limit reached, readings wait until <time> · om feed delete <name>`. `watch list` adds `1 watch waits for you · …`. `watch show` adds `Queued: N readings wait to send` and `Declaration: refused by the relay (feed_quota)`. `om feed delete <name> --yes` lifts the hold at once: the watch reads `taking readings`, and the daemon's next flush, about 30 s later, makes the feed and sends the held readings.

- `data-off` (source): while a watch's chart data is off (`om watch data <watch> off`), its pushes are dropped as `data_off`; they do not queue.
- `create-closed` (source): an account that may not make new feeds gets `feed_create_closed`; the feed is held for an hour, then tried again. Feeds it already has keep working ([account-feeds.md](account-feeds.md)).

## How to get to it (user POV)

Nothing to run. Charts made before #2475 move at their watch's next reading. A blank chart behind `keeps its snapshot: feed_quota` in `runner.log` converts once a sweep frees a slot.

## Driving it with control-om

### Read the state

- Chart target: `chart_show <workspace>`, `metadata.symbol`. A legacy target reads `feed:<scope>/watch.<slug>.<key>:value`; a realigned one reads `feed:<scope>/watch.<slug>:<key>`.
- Home feeds: `sqlite3 -readonly <home>/om.sqlite "select key, value from meta where key like 'feed_push_outbox.%'"`. `auto_feeds` lists the feeds this home made, `retired_feeds` the pending deletes, `quota_refused_feeds` the holds (`[{address, until}]`, until a day out; the key is gone once lifted). Beside them: `home_id`, `feed_facts` (each feed's stated declaration and `last_sent_ts`) and `deleted_feeds`.
- Sweep and quota lines: `runner.log` on an installed daemon. On a control-om lane they go to the lane's stdout log, `.control-om/lane-<port>.log`, not to `<home>/runner.log`.
- Relay side: the rig's `logs/relay-requests.log` shows the order: `PUT …/watch.<new> 409`, `DELETE …/<orphan> 204`, `PUT …/watch.<new> 201`, `POST …/rows 200`.
- Series rows: `collab_sticky_payloads` (`payload_json` `clear`, `framing_json` `feed`).
- The home is under `~/.openmarket/accounts/<user>/`, but the watch store resolves from `OM_HOME=~/.openmarket`. A script pointed at the account directory lists zero watches.

### Live realign (2026-11-17)

1. Before: `qFLlMo4x` targeted `feed:dboon333/watch.kl-precipitation.current_precipitation:value` and stopped on Nov 13. Its row's `framing.feed` already named `@dboon333/watch.kl-precipitation`.
2. Install the build and wait for the watch's next reading (hourly here).
3. Seen at 10:13Z: the target became `feed:dboon333/watch.kl-precipitation:current_precipitation`, and the chart drew through Nov 17.

### Live reclaim (first commit, 2026-11-17)

1. Before: `auto_feeds` held 37 addresses against a cap of 25. `0BHy6V8d` was blank, and `runner.log` read `keeps its snapshot: feed_quota`.
2. After the install, `auto_feeds` held 23: 15 deleted and `watch.significant-wave-height` created. `retired_feeds` and `quota_refused_feeds` were empty.
3. At the watch's next reading (10:34Z) the payload cleared with its feed reference, and the chart drew from the feed.

### Live reclaim on the rig (2026-12-20, main `ae426e9ff`)

Bring up the series rig with its stub's `feeds: { tier: … }` set to `free` (a cap of 25; the rig's default `plus` is 250), in a scratch copy of the scripts. Work on the publisher lane (`bin/lane pub`, `bin/push pub`, `bin/ev`). `bin/push` sends two columns, so declare two.

1. Make a home feed: `watch create "Orphan A" --slug orphan-a --inbound --cadence 1m --column value --column volume`, then `bin/mint-token pub orphan-a` and `bin/push pub orphan-a 3`. Expect 202 with `feed: @person1/watch.orphan-a`, and `auto_feeds` `["@person1/watch.orphan-a"]`.
2. Orphan it. `watch remove` retires its own feed, so it never leaves one behind. Move the watch file out by hand instead (`<home>/watches/orphan-a.json`): this is the state an older home left. `watch list` then lists no watches.
3. Fill the scope: `feed append fill-NN --values '{"v":1}'` until the relay lists 25. The 26th append exits 2 with `Feed limit reached: 25 feeds on @person1 (Free).`
4. Make a second watch, `reclaim-b`, and push 3 readings. Expect the four relay lines under "Read the state", the `deleted 1 feed(s) … (@person1/watch.orphan-a)` log line, and `auto_feeds` `["@person1/watch.reclaim-b"]`.
5. Held: the scope is at 25 again (24 fills and `reclaim-b`). Push into a third watch, `reclaim-c`. Expect `no feed deleted, every feed this home made is in use`, a `quota_refused_feeds` row and the `quota-hold` rows in `watch show` and `watch list`.
6. Release: `feed delete fill-01 --yes` (`Deleted: @person1/fill-01`). Expect the hold to lift at once, then `PUT …/watch.reclaim-c 201` and the rows about 30 s later with no new push. On the free tier's 1 h floor the 1 m readings are stored one per hour (`stored: one reading per 1h, coarser than the declared 1m`).

### Replay on a database copy

`sqlite3 -readonly <home>/om.sqlite ".backup <scratch>/om.sqlite"`, then run the retire or reclaim function against the copy with `OM_HOME=~/.openmarket` and a reader that wraps `savedWorkspaceDocument`. On 2026-11-18 the merged code read 11 workspaces and named the same 15 feeds for the 37-feed state, and made 0 reads and deleted nothing for the current state.

## Gotchas

- The reclaim only runs on a `feed_quota` refusal. A home under its limit never sweeps, so it can only be driven live by filling a scope.
- A scope can be filled without a live account. `om feed append` fills a free-tier rig scope in seconds; the recipe is "Live reclaim on the rig" above. The series rig's stub gives every person the `plus` tier (250 feeds), so set `free` in a scratch copy first.
- On a fresh home nothing leaves an unused home feed behind (`watch remove` retires its own). A sweep that deletes something needs an orphan made by hand or a home from before the retire path.
- There is no `om feed list`. List with `om series feeds` or the relay's `GET /api/v2/feeds?scope=@<scope>`.
- A chart series pushed from chat stays a snapshot until the watch's next reading, up to a day for a daily watch. The cause and the evidence are in [chart-number-from-address.md](chart-number-from-address.md).
- Each `chart series push` of rows takes one relay feed, so pushes eat the scope's limit. `om feed delete <name> --yes` removes such a feed and the daemon does not declare it again, but the lane keeps the stored series row (seen 2026-11-20).
- `keeps its snapshot: no_live_series` every hour on a converted chart is benign: the row is cleared after conversion.
- The screenshot renderer drew `gpVPAxzJ`'s six lower FEED panes empty while their settings were unchanged; not investigated.
- Not covered: a pane in a workspace the home holds no rows for, or on another home of the same account, does not protect its feed.
- The main-pane legend reads `<watch label> · <column>` from the feed declaration and the frontend; om cannot retitle it.
