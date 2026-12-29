# Watch lifecycle from the CLI

*Re-driven in part 2026-12-30 (nightly), tree `6d2c4fe4d` (origin/main, v0.519.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`), a scripted model on 18121. First drives of `verdicts` (#3143), `replay-policy` (#3053, #3054) and the estimate on an inbound watch (#3146); `replay-limit` with the 2,000 ceiling (#3144); `keep_linking` gone (#3142). Not driven: a batch the model answers in the right shape, `replay_policy` on `backtest_sweep`, `backtest_news` and `backtest_batch`, a real model. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261230/r1/` (`cli/02` to `cli/06d`, `cli/10`, `cli/11`, `cli/16`, `cli/22`, `mcp/01` to `mcp/05`).*

*Re-driven in part 2026-12-28 (nightly), tree `afc721de1` (origin/main, v0.513.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`), `watch-held-muted` only: the first live proof of a muted watch another watch sends for (#2868). Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261228/r1/` (`cli/20-mute-goal.txt`).*

*Driven 2026-12-25 (nightly), `backtest-costs` for `POLYGON` only (#3029), tree `05f508633` (origin/main, v0.513.0+internal), `wrun_author` over MCP stdio. Source only: concurrent backfills now run in the order they were asked (#3079). Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261225/r1/` (`cli/`).*

*Re-driven in part 2026-12-24 (nightly), tree `a7b07b678` (origin/main, v0.513.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`). `query-replay` and `query-backfill` only (#3049, #3076), first drive, over MCP stdio and the CLI with a stand-in for Synoptic on 18122; and `fork-script-refusal`, no drift. Not driven: `backtest_run`, `backtest_sweep` and `backtest news` with a query (the last needs an account), the 30-day end and the 20-query limit. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261224/r1/` (not published to 8098) (`cli/21-*` to `cli/24-*`, `cli/51-*` to `cli/53-*`, `cli/94-*`, `cli/a0-*`, `cli/a1-*`, `cli/i0-*`, `cli/i4-*`, `cli/j0-*`, `cli/j1-*`).*

*Re-driven in part 2026-12-23 (nightly), `replay-limit` and the vendor-down half of `backfill-action`, tree `442ad7834` (origin/main, v0.512.0+internal), guest lane on 18120 through `bootstrap.internal.ts`. First live proof of #3050 and #3030 on `research study`, `backtest spec` and `backtest sweep`. Source only: `backtest run`'s own `replay_limit` and `truncated_at` (its ai step needs a model that answers a verdict) and the 500-row read of `backtest news` (needs an account). Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261223/r1/` (`cli/22-*` to `cli/54-*`, `cli/80-*` to `cli/91-*`)*

*Re-driven in part 2026-12-22 (nightly), tree `84ba691c6` (origin/main, v0.512.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`): `create-starts-steps` and `rotate-stops-steps` only, on ten inbound watches with one `ai` step each. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261222/r1/` (`cli/f2-isolate.txt`, `cli/f3-edit-race.txt`, `cli/f5-create-text.txt`).*

*Re-driven 2026-12-12 (nightly), `backtest-costs` only, tree `2586b9c4fb` (origin/main, v0.511.0+internal), guest lane on 18160 through `bootstrap.internal.ts`, no model. First live proof of #2988: `wrun_author` with `exchange` over MCP stdio (BINANCE, POLYMARKET, NASDAQ:AAPL, none), its below-venue warning, and `backtest spec`'s `costs` with all four sources (`package` on an installed strategy package; `venue_default`, `input` and `mixed` on a condition candidate). Not driven: `backtest_batch`'s dry-run costs (an engine run only), a perps `takerFeePercent` warning. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261212/r1/` (`cli/bt-spec-*.txt`, `cli/wrun-build-costa.txt`, `mcp/mcp-1.json`, `mcp/mcp-2.json`).*

*Re-driven 2026-12-11 (nightly), `stream-query` and `fork-script-refusal` only, tree `db6b2c691d` (origin/main, v0.511.0+internal), guest lane on 18160 through `bootstrap.internal.ts`, no model. First live proof of #2986's refusals and #2985's fork refusal (below). Not driven: a real Synoptic search, the 2-year backfill, `extrapolated` and `chain_skipped` (all need a signed-in home with a Synoptic stream).*

*Re-driven 2026-12-10 (nightly), `watch-description` only, tree `bec52bac16` (origin/main, v0.510.0+internal; the commit is `376131b83a`), guest lane on 18160 through `bootstrap.internal.ts` with a fake openai-compatible model on 18162 (`OPENMARKET_LLM_PROVIDER=openai-compatible`, `OPENMARKET_LLM_BASE_URL`, `OPENMARKET_LLM_MODEL=fake` on the lane and on every CLI call) that answers the naming prompt with fixed JSON. First live proof of the description: see `watch-description` below. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261210/r1/cli/23`–`26`.*

*Re-driven 2026-12-04 (nightly), `watch-arm-refused` only, tree `f72a2c13b9` (origin/main, v0.508.1+internal), bare lane on 18154 through `bootstrap.internal.ts` with a scratch fake model. First live proof of #2881: an arm refused with `watching_action_destination_unresolved` left the watch file's sha1 unchanged and recorded version `arm refused`. Source only: the paper account an arm made is taken back, and a feed counts as stopped for a repair only after a quiet day (#2877). Not driven: everything else in this guide.*

*Re-driven 2026-12-03 (nightly), tree `ea78ecf6a4` (origin/main, v0.505.0+internal), guest lane on 18152 through `bootstrap.internal.ts`. First live proofs of #2862 and #2844 (`watch-disarm`, `watch-verify-versions` below): on a watch with two `ai` steps naming an `agent create` agent, `watch disarm` with no set is `watching_disarm_target_ambiguous`, `disarm <w> brief` answers `{watch, chain_id, steps, arm_command, status}`, again is `watching_disarm_not_armed`, a later `watch edit --label` lists the chain `declined: true` and arms nothing, and `watch arm` brings it back; `--expect max_age=8d` shows `Expects: at most 8 days old`, `cadence=7d` `Expects: a reading weekly, at most 14 days old`, two refusals, `max_age=` clears it; `watch versions` (JSON and text), `watch revert` (with its `Undo:` line) and `watch_version_not_found`; `watch verify` `No findings on 3 watches`; the four `watch.repairs*` settings. `news.history.vendors fictitious` is now refused with `gdelt, web-search` only. Source only: the repairs themselves, `delivered_by`, the `first_run` block. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261203/r1/` (`cli/d2-*`, `cli/e1-*`, `cli/cfg-*`).*

*Re-driven 2026-12-02 (nightly), tree `3d72c81c6f` (origin/main, v0.501.0+internal), guest lane on 18152 through `bootstrap.internal.ts` with a loopback webhook sink on 18153. On main: #2834's channel row sending, muted (`watch mute`), held (a seeded `watch_hold:` row) and after `watch unmute`; #2819's close note on two Polymarket rule watches (JSON `notes` only). Not re-driven: the overview RPC row, `watch list`'s `held` word (a model fault outranked it), the backfill and backtest recipes. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261202/r1/` (`cli/11*`, `cli/12*`, `cli/13*`).*

*Re-driven 2026-12-01 (nightly), tree `0cdd5aa108` (origin/main, v0.501.0+internal), guest lane on 18150 through `bootstrap.internal.ts`. `news.history.vendors` set, read, refused and emptied, and `news.backfill_fallback` refused as an unsupported key (#2792). First live proof of #2668 in a package backtest: a `strategy-ma-cross` copy declaring `instrument: "perps"` settled 53 funding events (`fundingPaid` 2.03) on `BINANCE_FUTURES:BTCUSDT` and counted 53 `fundingUnavailableCount` on `BINANCE:BTCUSDT`; the untouched template (`instrument: spot`) settled none. `watch create --inbound`, `edit --classifier-mode accept_all`, `event push`, `watch list` and `watch show` re-driven. Source only: the estimate's `coverage` and `history_short` (#2797), the signal lane's per-trade `funding`, #2813's USD series on the v3 transport. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261201/r1/` (`cli/hv*`, `cli/bf*`, `cli/bt*`, `cli/wb2.txt`, `cli/wi2.txt`).*

*Re-driven 2026-11-29 (nightly), tree `ad88a54715` (origin/main, SDK 0.502.0, CLI v0.499.0+internal), guest lane on 18184 through `bootstrap.internal.ts`. First live proof of #2771's strategy calls in a backtest: a `strategy-ma-cross` copy with the opt-in fields, a commented stop-limit entry and a `closePercent` call built as `wrun-7`, installed and ran (2 trades, `entryComment: "ma cross"`, $1 per order in `fees`); `processOrdersOnClose: true` moved each fill one bar earlier at the same price; tick exits were refused `wrun_strategy_tick_size_unknown` with and without `market.tick_size()`. Two disclosure gaps found (README). Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261129/r1/` (`cli/60` to `cli/68`).*

*Re-driven 2026-11-28 (nightly), tree `a5dfab1169` (origin/main, v0.499.0+internal), guest lane on 18184 through `bootstrap.internal.ts`. `watch pause cond-probe` (`enabled: false`), `resume`, `archive` (`archived: [{id: cond-probe}]`; `--yes` is `unknown option`), `unarchive`, `watch list`. First live proof of #2756's Ctrl-D: `om watch remove cond-probe` in a private tmux showed the Warning box and `Permanently remove event watch cond-probe?`; Ctrl-D printed `Cancelled — nothing was changed.` and exited 130, and `watch list` still listed the watch. With no terminal the same remove exits 2 at once (`… It needs a yes.`, `Pass --yes (-y) to remove it, or run in a terminal to read the whole question.`). Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261128/r1/` (`cli/26`, `cli/27`, `cli/28`, `cli/57` to `cli/60`).*

*Re-checked 2026-11-25 (nightly), tree `d5ff40419` (origin/main, v0.497.0+internal), guest lane on 18188 through `bootstrap.internal.ts`. `watch create --inbound`, `--inbound --cadence 1m --column a --column b`, a price `--condition` with `--yes`, `watch edit --classifier-mode accept_all`, `rotate-token`, `pause`, `resume` and `list` (a paused row; an AI step with no model reads `steps judging paused · no model to run the AI filter on · om init`). `watch_backfill`'s new arguments are source only. (`cli/older-rechecks.txt`.) Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261125/r1/`*

*Re-driven 2026-11-24 (nightly), tree `26d502c689` (origin/main, v0.496.0+internal), guest lane on 18188 through `bootstrap.internal.ts`. `watch list`, `watch show`, `watch pause tick` (`enabled: false`) and `watch resume tick`, `watch history probe`, `watch roster`, `watch pacing` (`Every site takes om's full pace.`), `watch create downstream --upstream probe` and `watch create tick --every 1h`, `watch remove <w> --yes`. `om watch run-now` is not a verb (read as compose text); `om watch run now <w>` is. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261124/r1/` (`cli/breadth/32-*`).*

*Re-driven 2026-11-22 (nightly), tree `01482928a5` (origin/main, v0.496.0+internal), guest lane on 18188 through `bootstrap.internal.ts`. `watch list`, `show`, `pause`, `resume`, `history`, `roster` (one row, `kinds: [inbound]`) and `watch create --help` (the `--every`, `--at`, `--cadence`, `--column` and `--check` flags) on the probe watch. Not re-driven: `amend`, `edit` beyond the classifier, `remove`, backtests, groups, import and export. (`cli/32-*`, `cli/81-*`.) Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261122/r1/`*

*Re-driven 2026-11-21 (nightly), tree `3c4839c59d` (origin/main, v0.496.0+internal), guest lane on 18188 through `bootstrap.internal.ts`. `watch create --inbound`, `edit --classifier-mode accept_all`, `pause`, `resume`, `list`, `show`, `history --format json`, `export` (`exported 2 lines; nothing older remains.`), `roster --limit 2` (`2 of 9 shown. Next: om watch roster --limit 2 --cursor lane-agent`), `preview`, `remove --yes` (`removed: true`), and `stats` on an inbound watch (`not_a_condition_watch`, exit 2). Not re-driven: condition watches, `amend`, backtests, import, groups, share. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261121/r1/` (`cli/01`, `cli/02`, `cli/08`, `cli/h0-*`).*

*Re-driven 2026-11-20 (nightly), tree `ba18e48ef3` (origin/main, v0.496.0+internal), guest lane on 18188 through `bootstrap.internal.ts`, the guest sign-in minted at boot. `watch list`, `watch roster` (rows, `--limit 0` refused), `pause` and `resume`, a push while paused `watch_paused`, `archive`, `list --archived`, `unarchive`, `pacing` (`Every site takes om's full pace.`), `history`, `export`, `remove --yes`, `stats` on an inbound watch `not_a_condition_watch`, and `create --group vomgrp` on three watches. First live proof of an X source, in its own guide: [x-handle-watches.md](x-handle-watches.md). Not re-driven: conditions, timers, backtests, amend. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261120/r1/` (`cli/53-watch-lifecycle.txt`).*

*Re-driven 2026-11-19 (nightly), `watch roster` only, tree `1e71657cdd` (origin/main, v0.496.0+internal), guest lane on 18188 through `bootstrap.internal.ts`. First live proof of #2581's `om watch roster`: `No watches.` on a fresh home (and `{"watches":[],"total":0}`); with three watches, one row each (`nightly-probe-b  nightly-probe-b  timer every hour`); `--limit 1` ends `1 of 3 shown. Next: om watch roster --limit 1 --cursor nightly-probe-a`, and that cursor answers the next row; `--limit 0` is exit 2 `Invalid --limit '0': must be a positive integer`, `--limit 201` exit 2 `limit: Too big: expected number to be <=200`; with three paper desks on the home the roster leaves them out and a book watch reads `steps: money`. Over MCP `watch_roster` is on the full face and behind `read` on the lean one. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261119/r1/` (`cli/12-13`).*

*Re-driven 2026-11-16 (nightly), tree `53885683de` (origin/main, v0.495.0+internal), guest lane on 18188 started through `bootstrap.internal.ts` (PR #24's wrapper), booted with no guest 429. Newly driven: a strategy package backtest end to end (`wrun create --template strategy-ma-cross`, `wrun build`, `install`, `backtest run @vom/macross --asset BINANCE:BTCUSDT`, exit 0, 2 trades, no `declared.pointValue`) and the CME refusal `license_display_only`; see "Backtest an Indicator strategy package". Not re-driven: the rest of this guide. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261116/r1/`.*

*Re-driven 2026-11-11 (nightly), tree `0ad4768f66` (origin/main, v0.494.0), guest lane on 18181, booted with no guest 429. `watch create --inbound`, `watch edit --classifier-mode accept_all`, `pause`, `resume`, `history`, `remove` without `--yes` (refused, names the 0 rows it deletes) and with it; `watch amend` with no event id is `missing required argument 'event-id'`. Not re-driven: timers, conditions, upstream stand-down. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261111/r1/`.*

*Re-driven 2026-11-10 (scheduled maintenance), tree `c9bc93a355` (origin/main, v0.493.1), guest lane on 18161. First drives: `watch amend`'s refusals (`watch_amend_empty`, `watch_no_lane`, and raw `ZodError`s for an empty id and a bad `--weight`) on an `accept_all` row; every-other-week and three-week timers created over MCP `watch_create` (`every other Monday at 09:00 UTC`, `every 3 weeks on Mon and Thu at 09:00 UTC`), read back by `watch show` (`every 2 weeks from 2026-11-16`), `watch list` and the dashboard (no words). The amend success path needs a topic share (relay). Evidence: `http://127.0.0.1:8098/verify-om-maint-20261110/r1/` (`cli/17`-`24`, `09`-`10`).*

*Re-driven 2026-11-10 (nightly), tree `c9bc93a355` (origin/main, v0.493.1), guest lane on 18143, booted with no guest 429. `watch create lane-lifecycle --inbound`, `pause`, `show` (`enabled:false`), `resume`, `history` (`No event-watch events`), `remove --yes` (`history deleted (0 rows); journal files kept`), `watch list`. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261110/r1/` (`cli/wl-*.txt`).*

*Re-driven 2026-11-09 (scheduled maintenance), tree `0d3d29cd27` (origin/main, v0.493.0), bare lane on 18145 (dummy `OM_API_KEY`, dead service URLs) with a scripted fake model on 18144. `watch list` `No watches found.`, `watch create lane-lifecycle --inbound`, `pause`, `resume`, `history` (`No event-watch events`), `watch remove lane-lifecycle --yes` (`history deleted (0 rows); journal files kept`). Evidence: `http://127.0.0.1:8098/verify-om-maint-20261109/r1/`.*

*Re-driven 2026-11-09 (nightly), tree `5bfa0ccf6` (origin/main, v0.492.0), guest lane on 18143, booted with no guest 429. `watch create --inbound`, `edit --classifier-mode accept_all`, `show`, `pause`, `resume`, `history`, `remove` without `--yes` (exit 2 `confirmation_required`) and with it. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261109/r1/` (`cli/10-11`, `cli/20-29`).*

*Re-driven 2026-11-08 (nightly), tree `5590b4d1c` (origin/main, v0.492.0), guest lane on 18141, booted in 2 s with no guest 429. `watch create`, `edit`, `show`, `pause` (`enabled:false`), `resume`, `history`, `list`; `watch remove lane-quiet` without `--yes` exit 2 `confirmation_required`, then with `--yes` `removed:true`. Not re-driven: `rename`, sources add/remove, the repair verbs. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261108/r1/` (`cli/10-11`, `cli/17`, `cli/70-79`).*

*Re-driven 2026-11-07 (nightly), tree `05f450fc5` (origin/main, v0.492.0), guest lane on 18141, booted with no guest 429. `watch list`, `show`, `pause`, `resume`, `history` on `lane-probe`; `watch remove lane-quiet` without `--yes` exit 2 (`deletes history (0 rows) … It needs a yes.`), with `--yes --format json` `removed: true`, `journal_preserved: true` and no feed row (a guest key has no username, so #2397's `Feed:` row cannot show); `chapters`, `journal-stats`, `event-journal list`. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261107/r1/` (`cli/20-24`, `cli/120-124`).*

*Re-driven 2026-11-06 (nightly), tree `50fcc594b` (origin/main, v0.492.0), guest lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), booted at 19:18Z with no guest 429, host load average 10 falling to about 3.3. `watch list`, `edit --label "Lane Lifecycle Probe"`, `pause`/`resume`, `watch history`, `remove` without `--yes` (exit 2, `It needs a yes.`) and with it (`history deleted (0 rows); journal files kept`); a last-day timer `--every '0 18 L * *' --tz UTC` created and read `working`; `--every month` is `invalid_input` (`use a duration …, a word … or a 5-field cron`). A reader of a paused upstream read `source waiting · probe-upstream is paused · om watch resume probe-upstream`. Archive verbs: [watch-archive.md](watch-archive.md). Evidence: `http://127.0.0.1:8098/vom-nightly-20261106/r1/` (`cli/wl-*`, `cli/tz-l*`, `cli/rd-show.txt`).*

*Re-driven 2026-11-05 (nightly), tree `3a0ea623e` (origin/main, v0.492.0), guest lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), booted in 2 s at 19:19Z with no guest 429, host load average about 4.4. New: monthly timers (#2300) `tz-m` (`'0 9 1,15 * *'`, `Asia/Kuala_Lumpur`) and `tz-l` (`'0 18 L * *'`, UTC) with their worded cards and the raw cron on `watch show`; the upstream stand-down (#2310): `up1` paused with armed reader `rd1` (`readers_stood_down`, `cascade_note`), resumed (`still down from its pause`), `rd1` re-armed, `up1` removed taking `rd1` with it (`via: cascade`), and `up2` removed leaving a two-source `rd2` repaired (`cascade.repaired`, `cascade.rearm`, `up2 is gone → om watch arm rd2`). Re-driven: `cond-probe` `state show`/`state clear`, `state show tz-m` exit 2 `not_a_condition_watch`, `event-journal list`, `watch history`. Evidence: `http://127.0.0.1:8098/vom-nightly-20261105/r1/` (`cli/timer-*`, `cli/up1-*`, `cli/up2-*`, `cli/rd*`, `cli/state-*`).*

*Re-driven 2026-11-04 (nightly), tree `9acb5fb56` (origin/main, v0.491.0), guest lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), booted in 2 s with no 429. `lane-lifecycle`: create, pause (`enabled:false`), resume, `remove --yes` (`removed:true`). `cond-probe` (`--condition '{"metric":"price","selector":{"symbol":"BTCUSDT","exchange":"BINANCE_FUTURES","interval":"MINUTE"},"op":"gt","value":1000000}'`; a tree without `selector` exits 2 `invalid_options` `source.condition: Invalid input`): `state show` `state: null`, `bytes: 0`; `state clear` `{"cleared":true,"record_restarts":null}`; `state show tz-fri` exit 2 `not_a_condition_watch`. Over MCP `watch_state_clear {id}` answered `cleared:true`. `event-journal list`, `watch history`. New: `timer-days` on `tz-fri` (`0 7 * * 5`), `tz-multi` (`0 7 * * 1,4,6,0`), `tz-wk` (`weekdays`), `tz-odd` (`0 0 */2 * *`): each created, `watch show` printing the raw cron and `watch list` one row each. The worded cards were not driven (no chat create card on the CLI; a timer with no step has no arm card). Evidence: `http://127.0.0.1:8098/vom-nightly-20261104/r1/` (`cli/30-36`, `cli/120-129`, `cli/111-mcp2.json`).*

*Re-driven 2026-11-03 (nightly), tree `777ee7f21` (origin/main, v0.488.0), lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 2.8; the first `up` died on a guest sign-in 429 (35 minutes) and the lane booted in 3 s at 19:55Z. On `lane-lifecycle`: create, `edit --classifier-mode accept_all`, show, pause (`enabled:false`), resume, list, `remove --yes` (`removed:true`). `watch create cond-probe --condition` (RSI(14) `lt` 30 on `BINANCE_FUTURES:BTCUSDT`, which then fired every minute at RSI 28.7); `watch state show cond-probe` read `state: null`, `bytes: 0`; `watch state clear` `{"cleared":true,"record_restarts":null}`; `watch state show demo` (a timer) exit 2 `not_a_condition_watch`. Over MCP `watch_state_clear` takes `id` (an `id_or_slug` key is refused `invalid_arguments`). Not re-driven: the journal reads, repair/retry/unjudged, the execute reads, the RPC refusals. Evidence: `http://127.0.0.1:8098/vom-nightly-20261103/r1/` (`cli/90-101`, `cli/32-mcp-post2.json`).*

*Re-driven 2026-11-02 (scheduled maintenance), tree `587ce2d0b` (origin/main, v0.480.3), lane on 18168 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 5. `watch create lane-lifecycle --inbound`, `show`, `edit --classifier-mode accept_all`, `list` (columns `WATCH SOURCES STATUS … LAST FIRE`), `pause` → `Paused event watch lane-lifecycle (lane-lifecycle)`, `resume` → `Resumed event watch …`, `history --format json`, and `watch state show` on the inbound watch → exit 2 `not_a_condition_watch`. Not driven: `remove`, the condition-watch `state` values.*

*Re-driven 2026-11-02 (nightly), tree `2567b7974` (origin/main, v0.480.3), lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 4. On `lane-lifecycle`: create, `edit --classifier-mode accept_all --label "Lane Lifecycle Probe"` (slug unchanged), show, pause (`enabled:false`, `held_lots: []`; text `Paused event watch lane-lifecycle (lane-lifecycle)`; `watch show`'s card `Lane Lifecycle Probe · paused`), resume, remove (`removed:true`, `paper_lots_left: []`); `event-journal list` kept `lane-lifecycle` with `watch_id: null`. On the fired `lane-probe`: `journal-stats` (`accepted_total: 2`, `live: 2`), `chapters: []`. On the timer watch `demo`: `retry` and `repair` `working`, `repair --rearm` and `lane retry` exit 2, `unjudged --days 1` `[]`, `reclassify` `watch_reclassify_daemon_running`, `source add … --name t2` then `source remove demo t2 --yes`, `execute history demo` `[]`, `execute summary` zeroed, `watch execute history demo` `No money step`, `backtest spec`, `backtest run nope` and `--window-secs 60` each exit 2. **New: `watch state show` and `watch state clear` (#2244).** On `demo` both refuse exit 2 `not_a_condition_watch` ("watch 'demo' has no condition source"). On an RSI condition watch `cond-probe` (`--condition '{"metric":"rsi","selector":{"market":"BINANCE_FUTURES:BTCUSDT","interval":"HOUR"},"params":{"period":14},"op":"lt","value":30}'`): `state show` returned `states[{source_id, state: null, bytes: 0}]`, `state clear --format json` returned `{"id":"cond-probe","cleared":true,"record_restarts":null}`, `--format text` printed `cleared cond-probe`, and without `--format` the verb prints JSON outside a TTY; `state clear nope` is `watch_not_found`. `record_restarts` `now` and `at_next_arm` need an armed target chain and stay pending. RPC: `overview` 200 `daemon.running: true`, `resolve-attention` 409 `attention_changed`, `arm-confirm` with a non-UUID token 400 `invalid_input`. Evidence: `http://127.0.0.1:8098/vom-nightly-20261102/r1/` (`cli/66-78`, `cli/80-111`).*

*Re-driven 2026-11-01 (nightly), tree `7ce379c45` (origin/main, v0.480.3), lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 2.9. On `lane-lifecycle`: create, list, `edit --classifier-mode accept_all --label "Lane Lifecycle Probe"` (the slug stayed `lane-lifecycle`), show, pause (`enabled:false`, `held_lots: []`; the text form printed `Paused event watch lane-lifecycle (lane-lifecycle)` while `watch show`'s card opened `Lane Lifecycle Probe · paused`), resume (`Resumed event watch lane-lifecycle (lane-lifecycle)`), history (`events: []`), remove (`removed:true`, `paper_lots_left: []`, `journal_preserved: true`); `event-journal list` kept `lane-lifecycle` with `watch_id: null`. On the timer watch `demo`: `retry` and `repair` `working`, `repair --rearm` exit 2 `not_a_condition_watch`, `lane retry` exit 2, `unjudged --days 1` `[]`, `reclassify` exit 2 `watch_reclassify_daemon_running`, `source add … --name t2` then `source remove demo t2 --yes`; `execute summary` zeroed, `execute history demo` `{"receipts":[]}`, `watch execute history demo` `No money step`; `backtest spec`, `backtest run nope` and the two stop-breaker refusals each exit 2. On the fired `lane-probe`: `journal-stats` (`accepted_total: 2`, `live: 2`), `chapters: []`, `watch history`. `POST /rpc/v1/watch/overview` `daemon.running: true`; `resolve-attention` 409 `attention_changed`; `arm-confirm` with a non-UUID token 400 `invalid_input` (`token: Invalid UUID; confirmed: Invalid input: expected true`), the schema refusal that precedes the `approval_expired` one the table records for a well-formed unknown token. Evidence: `http://127.0.0.1:8098/vom-nightly-20261101/r1/` (`cli/30-39c`, `cli/87-89f`).*

*Re-driven 2026-10-31 (nightly), tree `dfefe0a21` (origin/main, v0.480.2), lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 1.6. Create, list, edit (`accept_all`), show, pause (`enabled:false`, `held_lots: []`), resume, remove (`removed:true`, `paper_lots_left: []`); `event-journal list` kept the removed `lane-lifecycle` with `watch_id: null`. On a timer watch `demo`: `repair --rearm` exit 2 (`no condition source`), `backtest spec --window-secs 60` exit 2 `invalid_backtest_spec_input`. On the fired `lane-probe`: `journal-stats` (`accepted_total: 2`, `live: 2`), `chapters: []`, `watch history`, `execute summary` zeroed, `POST /rpc/v1/watch/overview` (`daemon.running: true`). Evidence: `http://127.0.0.1:8098/vom-nightly-20261031/r1/` (`cli/30-39b`, `cli/87-89e`).*

*Re-driven 2026-10-30 (scheduled maintenance), tree `3cb50a821` (origin/main, v0.478.0), fresh lane on 18165, host load average about 140. `watch pause maint-1030` returned `enabled:false` and `held_lots: []`; a door push to the paused watch got 409; `resume` returned `enabled:true`; `watch history` read. Evidence: `http://127.0.0.1:8098/verify-om-maint-20261030/r1/` (`cli/30-pause.json`).*
*Re-driven 2026-10-30 (nightly, smoke depth), tree `3cb50a821` (origin/main, v0.478.0), lane on 18163: `watch create probe-1030 --inbound`, `edit --classifier-mode accept_all`, `show`, `pause`, `resume` and `list`. `watch pause --format json` now carries `held_lots: []` and `held_lots_error: null`, beside `held_position` and `held_position_error`. `watch remove rm-1030 --yes --format json` carries `paper_lots_left: []` and `paper_lots_left_error: null`. Those fields are new in v0.478.0 (#2208). Four backtest refusals each exited 2: the three new stop-breaker flag refusals and the bare `backtest spec`. Not re-driven: the other maintenance verbs and the journal reads. Evidence is local only (the `8098` renderer did not answer): `artifacts/vom-nightly-20261030/r1/`.*

*Re-driven 2026-10-29 (scheduled maintenance, smoke depth), tree `7ec575e55` (origin/main, v0.467.0 plus #2194), fresh lane on 18161. `watch create --inbound`, `watch edit --classifier-mode accept_all`, `watch pause` (`enabled:false`), `watch resume` (`enabled:true`) and `watch history` (`{watch_id, slug, group, query}`) on `lane-probe`. Evidence: `http://127.0.0.1:8098/verify-om-maint-20261029/r1/`.*

*Re-driven 2026-10-29 (nightly, smoke depth), tree `32ca0d6c7` (origin/main, v0.467.0), lane on 18103: `watch create probe-1029 --inbound`, `edit --classifier-mode accept_all`, and `edit --label "Probe 1029"`. `pause` gave `enabled:false`, with a `watch show` card `Probe 1029 · paused → om watch resume probe-1029`. Then `resume`, `event-journal list` and `search probe`. `watch list --format json` keeps `{folders, revoked, skipped_specs, syncing, unreadable, watches}`. Maintenance verbs were not re-driven. Evidence: `http://127.0.0.1:8098/vom-nightly-20261029/r1/`.*

*Re-driven 2026-10-28 (scheduled maintenance, smoke depth), tree `186030b63` (origin/main): `watch create probe-1028 --inbound`, `edit --classifier-mode accept_all`, `pause` (`enabled:false` on `watch show`), `resume`, `chapters` (empty), `edit --label "Probe 1028"`, `history` and `event-journal list`. Steps not named here keep the record below. Evidence: `http://127.0.0.1:8098/verify-om-maint-20261028/r1/`.*

*Verified: 2026-10-28, tree `a8fa10974` (origin/main, v0.466.0), lane on 18103. The guide's whole sequence was driven: `create --inbound`, `edit --classifier-mode accept_all --label "Lane Lifecycle Probe"` (the result carries the new label), `list`, and `pause`, which printed `Paused event watch lane-lifecycle (lane-lifecycle)`. `watch show` gave `enabled false` with a card `Lane Lifecycle Probe · paused`. The list then read `paused`, since no sync was in flight on this lane. After that came `resume`, `history --kind level` (`No event-watch events`) and `remove --yes` (`history deleted (0 rows); journal files kept`). The journal reads were `event-journal list`, `journal-stats` (`accepted_total 2`) and empty `chapters`. Every row of the maintenance-verb table matched again, with exit 2 on `repair --rearm`, `lane retry` and `backtest`, and exit 1 on `execute digest list`. `watch create --label` is refused (see Pause and resume). Previous stamp `8fe6a8432` is an ancestor (10 commits).*

*Second-pass record: 2026-10-27, tree `8fe6a8432`, lane on 18143.* Re-driven: create → `accept_all` → `event push` (event `16ea1ec5ef28…`), with `watch_committed`/`watch_appended`/`watch_fired` on `/events/v1`. Also re-driven: the journal text, `watch list` `working`, pause/show/resume, `journal-stats`, `chapters`, `event-journal list`, and the door push (202, `578da9324d9c…`) with a rotated token. Maintenance verbs were added above. Evidence: `http://127.0.0.1:8098/verify-om-maint-20261027/r1/` (`pending-rows.txt`).

Watches are the alert engine's unit of work: a label, one or more sources, a
classifier, and somewhere for the fires to go. A user creates one, lists what
exists, reads one in detail, edits it, pauses and resumes it, and removes it.
Every one of those is a local file plus a row in the daemon's store, so the
whole lifecycle is provable on a guest lane.

## Sub-features

- `watch-create` makes a watch on one source (`--inbound`, `--condition`,
  `--every`, `--upstream`, `--stream-ref`).
- `watch-list` shows one row per watch with status and last fire.
- `watch-description` (`376131b83a`; live on main 2026-12-10): a create asks the
  naming judge (`You name and describe one watch …`, user message
  `Sources:\n- <name>: <goal>\n\nName: <slug>`) for one sentence and stores it as
  `description` on the watch file and in the create's JSON.
  - `watch create vomdesc --inbound --goal "chip export rules"` stored the
    model's sentence.
  - A plain `--inbound` create with no goal still asks: the source's goal is the
    slug (`- vomnowords: vomnowords`).
  - A 43-word answer was cut to 25 words ending `word24…` (190 characters).
  - An answer that is not JSON saves the watch with `description: null`.
  - A `--condition` watch made no naming call and has no description.
  - `watch share <w> --dry-run` on a watch with none asks once, stamps the sentence
    on the stored watch and uses it as the listing `description`.
  - `watch list`, `watch show` and the dashboard Watches row do not show it; the
    dashboard row still shows the goal.
  - Source only: the 20 s deadline, `OM_WATCH_DESCRIBE=0` (read where the create
    runs), the label-and-description ask for an unnamed watch of two or more
    sources.
- `watch-show` reads one watch: status per part, steps, sources, channel.
- `watch-held-muted` (#2834, merged `4b559bff2e`; live on main 2026-12-02): a watch om chat made held (notify off plus a `watch_hold:<id>` settings row) or a muted one says so instead of naming its channel. Card: header `<w> · working · held`, row `channel   held · nothing goes to desk until you turn sending on → om watch unmute <w>` (muted: `muted · nothing goes to desk`; a step whose route is the watch's: `only step answers go to <ch>`, since step answers send whatever the switch says). List: `working · held · om watch unmute <w>`, unless a fault outranks it. Overview row: `sending` (`on|held|muted|off`) and `would_send_to`; `POST /rpc/v1/watch/unmute {id_or_slug}` answers `held_first_read: true, sending_to` and drops the hold row. Recipe: mute the watch, insert the `watch_hold:` row in the lane's `settings`, then `watch show`, `watch list` and the overview RPC (Bearer from `accounts/guest/desktop.token`). Seed a channel without a bot as a `webhook` row with `allow_private_network`, or run `setup webhook --webhook-url http://127.0.0.1:<sink>/hook --allow-private-network --name desk --default` against a loopback sink that answers 200. On main (2026-12-02) a new `--inbound` watch's row reads `channel   desk`; `watch mute hm` gives `channel   muted · nothing goes to desk → om watch unmute hm`; the hold row `{"reason":"all_good","muted_by_hold":true,"held_at":<ms>,"channel":"desk","cohort":null}` gives the `held` row and JSON `code: channel_held`; `watch unmute hm` answers `held_first_read: true, sending_to: "desk"` and the row reads `desk` again. `watch mute hm --for 2h` on a muted watch answered `deadline_dropped: "notify_off"` and the row did not change.
  - A muted watch that a sending watch reads names it (#2868, live 2026-12-28): `watch create mute-a --inbound --notify-channel wh1`, `watch create mute-b --upstream mute-a --notify-channel wh1`, `watch mute mute-a`; `watch show mute-a` reads `channel   muted · its updates go out through mute-b`, and the list row reads `working · muted`.
- `polymarket-close-note` (#2819, live 2026-12-02): a new rule over Polymarket markets only, with no `--expires`, adds one note naming the market's forecast close: `watch create fedpm --condition '{"metric":"price","selector":{"exchange":"POLYMARKET","symbol":"<conditionId>","interval":"HOUR"},"op":"crosses_above","value":0.99}' --format json` answers `notes: ["Runs until Polymarket resolves it; expected by 2026-12-09."]` and stores no `expires_at`. The text form prints no notes, so the line shows only in JSON and tool results (README, Known product gaps). It needs the live source check (`OM_SOURCE_CHECK` not `0`) and every market open with a future close. Take a live `conditionId` from `https://gamma-api.polymarket.com/markets?active=true&closed=false&limit=3&order=volume24hr&ascending=false`.
- `watch-arm-refused` (#2881, live 2026-12-04): a refused `om watch arm` puts every watch file it touched back byte for byte, records the version reason `arm refused`, and takes back a paper account the arm made (source); a failure after the arm landed keeps the files. Seed it without a model call: write an `ai` step with no `channels` key and `output` `{"type":"text"}` into `<home>/watches/<watch>.json` on a home with no default channel (`om watch action add --ai` refuses the same step at add time), then `watch arm <watch> judge --yes --format json` exits with `watching_action_destination_unresolved` `action 'judge' (ai) has no destination: no channel is named on the action or the watch, and this home has no default channel`. `shasum` of the file is the same before and after, and `watch versions <watch>` heads `2  …  you  arm refused  actions[judge].enabled: true → false (+3 more)`. A `word` output step with `channels: []` arms instead, with `Sends to: history only (om watch history <watch>)`.
- `create-starts-steps` (live 2026-12-22, main `84ba691c6`): `om watch create <w> --action '<json>'` typed at this machine's shell starts a step that moves no money, with no card and no `--yes`, also when stdin is not a terminal. The text ends `steps running`; `--format json` is printed first and still shows `enabled: false`. A money step waits for its card. A classifier edit afterwards keeps the step running (4 of 4 watches edited one at a time).
- `rotate-stops-steps` (product gap, live 2026-12-22): `om watch rotate-token` on a watch with an armed step closes the step's chain within about a minute, `definition changed`. See [watch-agent-step.md](watch-agent-step.md) Gotchas.
- `watch-disarm` (#2862, live 2026-12-03): `om watch disarm <watch> [steps]` withdraws your OK from ONE armed set of steps; they switch off and stay off until `om watch arm`, whatever later edit or resume comes. `[steps]` is a chain id, a prefix or a step id or label (`brief`), and may be left out when one set is armed. JSON: `{watch, chain_id, steps:[<step id>], arm_command, status}`; text: `Disarmed: N step(s) on "<w>"` and `Arm again: <command>` (source). Refusals, exit 2: `watching_disarm_target_ambiguous` `2 sets of watch '<w>' are armed: <id12>, <id12>; name one` (hint `om watch disarm <w> <steps>`), `watching_disarm_not_armed` `those steps of watch '<w>' are not armed`, `watching_disarm_target_unknown` `no steps of watch '<w>' are armed` (hint `om watch show <w> lists its steps`). The disarm is stored as a decline (`watch_chain_authority.reason` `declined at <step>`), so a later `watch edit` lists the chain in `chains_to_arm` with `declined: true` and arms nothing. Since #2862 a write arms only the steps it touched: `watch edit` of a label arms nothing, and `watch action add` arms only the step it added (its JSON receipt, printed first, still shows the step `enabled: false`). A no at the terminal arm card is kept the same way (source; needs a TTY). Not on MCP: `watch_disarm` is agent and CLI only.
- `watch-verify-versions` (#2844, live 2026-12-03): `om watch edit <w> --expect <field>=<value>` (repeat; `--source-name` picks the input) states what a source should do: `cadence`, `max_age`, `subject`, `delivery` (`on|off`); an empty value clears it. `watch show` prints it under the source: `Expects: at most 8 days old`, `Expects: a reading weekly, at most 14 days old` (an inbound watch with none set prints no row). Refusals, exit 2 `invalid_watch_input`: `--expect takes <field>=<value>; fields: cadence, max_age, subject, delivery` and `--expect delivery= takes on or off`. Every write keeps a version: `om watch versions <w> [--limit n]` lists the newest first (`version`, `recorded_at`, `actor` (`terminal`, shown `you`), `reason` (`watch_edit`, `watch_revert to version 2`), `changes[{path, before, after}]`, `kept`), and a version is the file as it stood before the write it names, so `watch revert <w> 2` gave back the file from before the `max_age` edit. `om watch revert <w> <version>` answers `{reverted_to, exact, saved_as, kept, changes, closed}` (text: `Reverted <w> to version 4` and `Undo: om watch revert <w> 6`); an unknown one is `watch_version_not_found` `'<w>' keeps versions 1 to 5, not version 99.` Since #2933 (source, 2026-12-05) a pause or a turn-on om makes by itself keeps a version too, with actor `daemon` and reason `relay_hold`, `device_key_replaced`, `follow_displaced`, `duplicate_follow` or `pulled_copy_held`, and a library restore or a staged enable records `library_restore` or `staged_enable`; none can be staged on a lane without a relay, a library follow or a model. Steps a revert changes wait for your OK again (source). `om watch verify [watch] [--model]` checks every watch that is on (or one) and changes nothing: `No findings on 3 watches` / `{watches, findings:[{watch, code, row}], model_checks}`; codes `provider_silent`, `source_lagging`, `input_stale`, `subject_changed`, `subject_unchecked`, `undelivered`, `repeated_skip`, `publish_stuck`, `published_behind` (source; no finding was produced on a guest lane). Since #2919 (source) a passing live read drops a standing `provider_silent`, `source_lagging` or `input_stale` finding for that input; `subject_changed` stays. Over MCP `watch_verify` answers the same; `watch_revert` is agent and CLI only. Repairs run in the daemon behind four settings, read and set on the lane: `watch.repairs` (`on`), `watch.repairs.per_week` (`2`, 0 stops every repair), `watch.repairs.model_checks_per_day` (`3`) and `watch.repairs.provider_breaker` (`3`). A repair is a version on trial for two readings with one notice and an `om watch revert` line: a moved X account (`source_swap`), a dead market on a scale-free rule (`symbol_swap`, which also moves the watch's `related_markets` tag), a dead feed to the one feed its site names (`feed_swap`); a dead market reads `<MARKET> has not traded since <date>` and a login-walled feed gets the `om computer pass` notice (#2853, #2857, #2864; source).
- `watch-roster` (#2581, live 2026-11-19): `om watch roster [--limit 1..200] [--cursor <id>] [--format text|json]` lists every watch in one slim row, `<id>  <label>  [off]  [folder: g]  [package]  <kind subject; ...> (+N more)  steps: a, b`, paged in watch-id order (default 100; a page short of the total ends `N of T shown. Next: om watch roster --limit L --cursor <id>`). JSON is `{watches:[{id,slug,label,enabled,group,kinds,package,sources:[{kind,subject}],more_sources?,steps}],total,next_cursor?}`. Paper desks are left out. The cursor is any id, not checked: `--cursor nope` prints `No watches.` (nothing sorts after it) and `--cursor a` starts at the first watch. It reads only the watch files: no model, network or database. A model step reads it by default, and `agent_create` can grant it (source).
- `watch-create` also accepts bands, multiple sources and inline steps; the
  simple inbound recipe does not cover those combinations.
- `event-tools` include `history`, `export`, `backfill`, `reclassify`,
  `rotate-token` and `amend` for stored inbound-watch events. This pass drove
  history and token rotation; the other forms remain unverified.
- `stream-query` (#2986, live refusals 2026-12-11): `om watch backfill --query <text>`, `om news catalog <feed> --query <text>`, and `query` on the `watch_backfill` and `news_catalog` actions (a trimmed string of 1 to 200 characters; `news_preview`'s older `query` is a different field). It searches a Synoptic stream's posts: every word must match, token-based and unstemmed, `"a b"` is a phrase and `-word` excludes. A queried backfill reads the stream alone and skips the history chain. A Synoptic backfill now reaches about two years back: the last 29 days read the posts listing, and older weeks read the post search in week slices, paced to one call per 1.1 s, with a 429 retried three times. An offset past 9,800 is refused. A Synoptic estimate reads at most 10 pages and marks a projected count `extrapolated: true`; a queried estimate also carries `chain_skipped` (source).
  - Any other feed refuses a query rather than dropping it: `invalid_options` `query searches Synoptic streams only, and <name> cannot search.`, hint `Drop query, or name a Synoptic stream.` Driven over MCP stdio: `news_catalog {feed, provider: "inbound", query}` and `watch_backfill {feed, provider: "attention", query, estimate: true}` (`<name>` is the provider id; for a watch it is the source's name).
  - `news_catalog` with `query` and no `feed`: `invalid_options` `query searches one feed's history: pass feed.` (driven).
  - Refusals that come first: `om news catalog … --query` on a guest exits 2 with the account line (`This feature needs an OpenMarket account. You're a guest …`), and so does `news_catalog` with `provider: "synoptic"` (`guest_not_allowed`). `watch backfill --watch <inbound watch> --query x` exits 2 `watch_backfill_unsupported` (`… is inbound, so it has no vendor history to backfill.`). A `feed` adapter listener (`channel: "items"`) exits 2 `backfill_unsupported` (`adapter 'feed' does not support bounded event-watch backfill`). An empty `--query ""` or `"  "` exits 2 `invalid_input` (`event-watch backfill input failed validation`).
- `fork-script-refusal` (#2985, live 2026-12-11): `om watch fork <pack dir>` and `om install <pack dir>` refuse a pack whose watch has a `condition` source with `kind: "script"`, with or without `--yes`: exit 2 `install_script_condition` `sweeps runs the script sweep.py, which the pack does not carry: a script never travels, and this home would run whatever file of that name it holds`, hint `Follow the author's live stream instead (om watch follow <address>), or ask them to publish the watch with --fires-only or the folder with --ship <slug>=stream.` Nothing lands (`watch list` unchanged). Control: a timer-only pack's fork with no `--yes` exits 2 `confirmation_required`; with `--yes` it lands `forked_from: "@person1/plain#weekly@0.1.0"`, `source.type: "local"`, and the dashboard lists it `paused`. Build the pack as a directory: `om-package.json` (`{"spec_version":"1.1","name":"@person1/scripted","version":"0.1.0","kind":"watch-pack"}`) plus `watches/sweeps.json` (`{"spec_version":3,"slug":"sweeps","label":"Sweeps","sources":[{"kind":"condition","condition":{"kind":"script","script":"sweep.py","markets":["BINANCE:BTCUSDT"]},"latency_class":"standard"}]}`).
- `backtest-costs` (#2988, live 2026-12-12): `om backtest spec --format json` carries `costs` `{fee_bps, slippage_bps, source, venue: {fee_bps, slippage_bps}}`. `source` is `venue_default` with no cost flag, `input` with both `--fee-bps` and `--slippage-bps`, `mixed` with one, and `package` for `--wrun-strategy` (the package's sheet set them). `venue` is the venue's own default for the asset (5 and 5 on `BINANCE` and `BINANCE_FUTURES`, 1 and 5 on a US equity exchange and, since #3029, on `POLYGON`, 0 and 10 on `POLYMARKET`; a strategy pinned to a Hyperliquid market pays 4.5 and 5, source only). The text card does not show `costs`; it keeps its `Fee:` and `Slippage:` rows. `wrun_author` (MCP and agent only, no CLI verb) takes `exchange`, recipe step 7 below. `backtest_batch`'s `dry_run` states the same costs, but only an engine run can call it (source).
- `backfill-action` (#2692, #2701, #2708, #2713; source only but the setting): the `watch_backfill`
  action (chat, MCP, agent runs; no CLI flag) takes `max_llm_calls`,
  `estimate: true` and `feed`/`provider`. An estimate answers `{items,
  llm_calls, tokens, exact}` over the whole window (up to 10,000 items),
  `tokens` priced since #2713 at the largest of the watch's last 20 judge
  reads (16,000 when it has none), and a cap past the window counting only
  the window's reads; since #2926 (source, 2026-12-05) it also answers
  `recording: {since, gaps[], known_from}` and `coverage.spans[]` of `{from,
  until, source: backfill|live|null, items, covered}`, and since #2933 a pause
  om makes on its own is counted among the gaps (#2941 dropped the note that
  said otherwise); a `feed` call adds `feed:{provider,
  id, label, followed?}` (`news.backfill_follow` `auto` or `never`). A run
  report adds `model_tokens`, also in `om usage llm`, and a batch is judged as
  of its newest item's day. Inside an agent run a backfill that would pass the
  run's tokens left is refused `backfill_over_budget` (`Needs N tokens (K model
  reads); L left …`, hint `Pass max_llm_calls <n> or fewer, with a narrower
  window.`), and one with no `max_llm_calls` `watch_backfill_cap_required`.
  An estimate needs the vendor's credential, so a guest lane cannot drive it.
  Since #2797 an estimate never follows a feed or makes a watch: a feed this
  home does not hold, or holds with no watch, answers a run's default page
  with an unsized reason (`feed_not_held`: `This home does not follow the
  feed; the estimate follows nothing.`), a vendor timeout is asked once more,
  and the estimate adds `coverage` (the journal's spans over the window, by
  backfill or live, and gaps of a week or more). A short backfill adds
  `history_short.line` `Short: N days|weeks missing.`, with a `Fix: om config
  set news.history.vendors …` line when a vendor the setting leaves out could
  serve it (source).
  Since #2713 `om watch backfill` also prints `Earliest: <iso>`, one
  `Source <name>: N appended[, M already from another source][, from <iso>]`
  row per source and `History short: <from> -> <until> unread, N fires[ of
  <min_fires>]` (JSON `earliest_source_at`, `sources[]`, `history_short`;
  the action takes `min_fires`), and `om news backtest` adds `first <iso> |
  last <iso>[ | older fires not read]`. `news.history.vendors` (#2792,
  live 2026-12-01; it replaced `news.backfill_fallback`, which is now
  `unsupported config key`) lists, in order, where a backfill reads when the
  feed's vendor lacks the history: `gdelt` (a free news index) and `web-search`
  (the watch's search leg, paid); `fictitious` was removed on 2026-12-03 with
  the in-om fictitious backend. It
  is empty by default, so a backfill now reads the feed alone; `gdelt` gives
  the old default reach (`vendors`) and `gdelt,web-search` the old `web`. Another word
  is refused `news.history.vendors must be a comma-separated list of gdelt,
  web-search.` (exit 2, live 2026-12-03) and `""` sets it empty. Since #2709
  backfilled rows (`data_mode: backfill`) stay in `/news` and
  `watch_history` but count in neither "While you were away", `/catchup`, the
  unread badge nor the read cursors (source).
  - **Vendor down (#3030, live 2026-12-23).** With a watch on a Synoptic stream and that vendor unreachable, `{watch, estimate: true}` still answers `watch_id`, `coverage` and `recording`, with the default page (`items: 500`) and `unsized: {reason: "vendor_unreachable", line: "The vendor could not be reached to size the window."}`. A `feed` estimate for the same Synoptic stream answers `feed_not_held`, because Synoptic's own feeds are read from this home and never from the vendor; the by-feed fallback to the local watch is for the Attention vendor (source, needs an account).
- `timer-days` (#2284): `watch create <label> --every '<5-field cron>' --tz <zone>` makes a timer on chosen days (`'0 7 * * 5'`, `'0 7 * * 1,4,6,0'`; `--every weekdays|daily|weekly` are words for `0 0 * * 1-5|*|1`). The create, arm and source-add cards (the chat lane) and the sidebar cadence say it in words (`timer, Fridays at 07:00 UTC`, `Mon, Thu, Sat and Sun at 07:00 UTC`, `weekdays at 00:00 UTC`); a cron no rhythm describes stays `timer (cron 0 0 */2 * * UTC)`. The CLI's `watch show` still prints the raw cron: `Reads: clock fires (0 7 * * 5 UTC)`. Asking om chat for "every Friday at 7" composes the same cron (needs a model). Monthly crons (#2300) pass through `--every` too: `'0 9 1,15 * *' --tz Asia/Kuala_Lumpur` and `'0 18 L * *' --tz UTC` are accepted, and the create JSON's `card` reads `timer · monthly on the 1st and 15th at 09:00 Asia/Kuala_Lumpur` and `timer · monthly on the last day at 18:00 UTC`, while `watch show` prints `Reads: clock fires (0 9 1,15 * * Asia/Kuala_Lumpur)`. Every-other-week timers (`every_weeks` 2 to 4 plus an `anchor` date on one of the chosen days) have no CLI flag; author them in om chat or as a timer `source` on MCP `watch_create` (driven 2026-11-10, see Driving). The create card says them in words (`every other Monday at 09:00 UTC`, `every 3 weeks on Mon and Thu at 09:00 UTC`), `watch show` reads `Reads: clock fires (0 9 * * 1 UTC, every 2 weeks from 2026-11-16)`, and neither `watch list` nor the dashboard (`timer 0 9 * * 1` label, `Schedule`) says the rhythm. A summary on chosen days (`notify.cadence` `{kind:"days"}`) has no CLI flag either (source only).
- `upstream-stand-down` (#2310): a chain that reads another watch stands down when that watch is paused or removed. `watch pause <upstream> --format json` carries `readers_stood_down[]` (`{chain_id, watch, has_money, paused, declined, arm_command}`) and `cascade_note` `1 chain reading this watch's rows stood down (<reader>): each waits for its own arm; a resume re-arms nothing.`; the reader's `watch show` heads `<reader> · 2 things need you · source waiting · <upstream> is paused · … · <upstream> is gone · om watch arm <reader>` (the steps row says `is gone` for a pause too). `watch resume <upstream>` returns the same list with `cascade_note` `… is still down from its pause (<reader>): each waits for its own arm.`; `watch arm <reader> <step> --yes` brings it back. On `watch remove <upstream> --yes` a reader whose ONLY source was the upstream is removed with it (`cascade.removed[]` row `via: cascade`, `lost: [<upstream>]`); a reader with another source is repaired (`cascade.repaired[]` with `dropped`, `chains_to_arm`) and listed in `cascade.rearm`, and its `watch show` reads `<upstream> is gone … → om watch arm <reader>`. The non-terminal `remove` refusal (`confirmation_required`) names neither consequence (README gaps).
- `watch-edit` changes goal, group, filters, classifier mode and caps.
- `watch-pause` / `watch-resume` stop and restart a watch and its sources.
- `watch-remove` deletes a watch and its sources.
- `confirm-cancel` (#2756, live 2026-11-28): at `Share it?`, `Permanently remove …?` and every other yes or no question (`cmd/confirm.ts`), Ctrl-D cancels like Ctrl-C: `Cancelled — nothing was changed.`, exit 130. Before #2756 a closed input left om spinning on a full CPU core. A no is still exit 2 `Aborted by user.`; with no terminal, a pipe or `--format json` the question is not asked (`confirmation_required` or the verb's own `It needs a yes.` line, exit 2).
- Guest-reachable maintenance verbs on a healthy watch: `retry`, `repair`, `source add/remove`, `unjudged`, `state show`/`state clear` on a condition watch (#2244: the clear also restarts a target package's record), the execute reads, the `/rpc/v1/watch/overview` roster; plus the refusals of `repair --rearm`, `lane retry`, `reclassify`, `backtest`, `arm-confirm`, and `state show`/`state clear` on a watch with no condition source.

- `replay-limit` (#3050, #3030, live 2026-12-23): `om research study`, `om backtest spec`, `run`, `sweep` and `news` take `--limit <n|all>`. With no flag they read the newest 500 rows, or the home's `research.replay_limit` (a positive integer or `all`). `research.replay_ceiling` (a positive integer) bounds every call. Since #3144 it is 2,000 when unset (live 2026-12-30), and `max_llm_calls` takes at most 4000 (`Too big: expected number to be <=4000`).
  - Each result carries `replay_limit`: `{requested?, effective, ceiling, source, matched, used, truncated}`. `source` is `request`, `default`, `setting` or `ceiling`. It sits at the top of a `--locate-only` answer, under `study.query` in a study and under `backtest.query` in a spec report, and on each variant of a sweep.
  - A cut read adds the warning `limit_truncated` with `matched`, `kept`, `dropped` and `truncated_at`: `5 events matched; newest 2 kept, 3 older row(s) dropped; kept rows start at <ISO> — raise --limit or narrow --since/--until.` The text form prints the same line.
  - `all` reads up to the ceiling, with `effective: 2000` and `source: "ceiling"`. A larger number exits 2 `replay_limit_over_ceiling`: `limit 2001 is over this host's replay ceiling of 2000 rows.`, hint `Pass limit 2000 or less, or narrow the window; the ceiling is the research.replay_ceiling setting.` A default or a setting above the ceiling is cut to it.
  - Bad values exit 2: `research.replay_limit must be a positive integer or all.`, `research.replay_ceiling must be a positive integer.`, and `Invalid --limit 'abc': must be a finite number.`
- `query-replay` (#3049, #3076, live 2026-12-24): `research_study` with `query` replays only the rows that match, on their source times. The answer carries `query_route`: `local_match` (om matched stored text itself, any feed, no key), `vendor_search` or `both`. Whole words count: `tariffs` skips a row saying `tariff`; `"on china" -steel` works; no match answers no rows and no `query_route`. The CLI's `om research study` has no `--query`; `om backtest news` has one.
- `query-backfill` (#3049, #3076, live 2026-12-24): `om watch backfill --watch <w> --query <text>` asks Synoptic and records the query on each row it matched. Later rows need no link: a query replay matches the words of every stored row when it reads. `keep_linking` is gone since #3142 (`Unrecognized key: "keep_linking"`). An `estimate` with a query answers `coverage.query_route`.
- `inbound-estimate` (#3146, live 2026-12-30): `watch_backfill {watch, estimate: true}` on a watch fed only by pushes answers zeros, `pushed_only: true` and `coverage`; with `query` it adds `query_route: "local_match"`. A backfill run on it still refuses `watch_backfill_unsupported`. The CLI has no `--estimate`.
- `verdicts` (#3143, live 2026-12-30): `om watch verdicts <watch>` lists what the ai word and verdict steps answered, newest first: `2026-12-29 19:19Z  Call  long 0.72  row <id>`. A run with no answer says why: `skipped: word_outside_list: 'maybe later' is not one of keep, skip`, or `skipped: verdict_malformed: …`.
  - `--step`, `--since`, `--until` and `--limit` (20, at most 200) narrow it; a cut list ends `More: raise --limit or narrow --since/--until.` JSON is `{watch_id, steps, verdicts[], more}`. `model` is null while the step's decision model is `auto`.
  - Empty reads `No answers recorded.`; a watch with no such step reads `No ai word or verdict step on this watch.` An unknown step exits 2, `No ai word or verdict step 'nope' on vom-judge.`, and lists the steps.
  - MCP has it as `watch_verdicts`, with `reason_code` and no full `reason`.
- `replay-policy` (#3053, #3054, live 2026-12-30): `backtest_spec`, `run`, `sweep`, `news` and a `backtest_batch` feed take `replay_policy: {dedupe, select, batch_size}`, so an ai step grades fewer events. `research.replay_policy` holds the home's default as JSON; bad JSON exits 2 `must be a replay policy as JSON.`
  - The answer carries `selection`: the policy, where each part came from (`sources`), `path` (`whole` or `sampled`) and `grading {events, graded}`.
  - `select: "spread"` with `max_llm_calls: 4` graded 4 of 14 events spread over time. The same call without it is `backtest_llm_budget_exceeded`.
  - `dedupe: true` graded 3 of 5: a repeat and an `RT @desk:` repost took the first headline's label, and the same words with a `?` stayed apart. It compares titles and summaries only, so rows pushed with just `--text` never group (README gaps).
  - `batch_size` is at most 64. A batch the model answers in the wrong shape is retried and its events are listed in `batches.ungraded`. A good batch is source only.
  - With no ai step to grade it warns `replay_policy_skipped`: `No ai step grades here, so replay_policy skipped: dedupe.`

## How to get to it (user POV)

- `om watch <sentence>` composes a set from natural language (needs a model).
- `om watch create <label> --inbound` builds one directly, no model involved.
- `om watch list`, `om watch roster`, `om watch show <id>`, `om watch pause|resume|remove <id>`.

## Driving it with control-om

Preconditions:

- A lane the run started. A fresh lane has zero watches — confirm with
  `control-om om -- watch list`, which prints `No watches found.`

- **Create.** Run
  `control-om om -- watch create lane-lifecycle --inbound --format json`.
  Assert `spec_version`, `id`, `enabled: true`, one `sources[]` entry with
  `kind: "inbound"`, and a `card` string. A file appears under
  `.control-om/home-<port>/accounts/guest/watches/` — since `3a81eb478` the
  lane root holds `accounts/`, and the home is the account dir inside it.
- **List.** Run `control-om om -- watch list`. The columns are `WATCH`,
  `SOURCES`, `STATUS`, `CHECKED`, `LAST FIRE`. `CHECKED` (when the daemon last
  read the sources, e.g. `late · 4 min`) is conditional — it renders only while
  some row has words for it — so the column count varies and a positional read
  of "the last column" is unsafe. It is not new; it predates this map.

  **Do not pin the STATUS text.** On a guest lane the cell says the watch has no
  model to judge with, but the words vary for two separate reasons. The part
  label moved from `source` to `steps` in `3a1dea67c`; and two branches then
  coexist, chosen by DAEMON TIMING rather than by version —
  `steps judging paused · no model to run the AI filter on · om init` before the
  daemon's first judge attempt, and
  `steps the AI filter has no model to run on · om init` (plus `· N item(s)
  waiting` once rows are held) after an attempt has actually failed. Both were
  observed in a single pass at v0.408.1 — the first on a just-created inbound
  watch, the second on a feed watch whose source had already been read. A drive can
  land on either without any code changing, and an older build says
  `source judging paused · the classifier is unavailable · om init`. Assert the
  TRANSITION instead — the cell changes once `--classifier-mode accept_all`
  lands — and grep `om init` if you need a stable marker. Whatever it says, it is the missing LLM credential, not the create
  failing: the file is on disk and the daemon knows about it.
- **Show.** Run `control-om om -- watch show lane-lifecycle --format json` and
  assert the source, its classifier and its channel binding.
- **Edit.** Run
  `control-om om -- watch edit lane-lifecycle --classifier-mode accept_all --format json`.
  The result carries an `edited` block naming exactly what changed, and
  `updated_at` moves, and the STATUS cell changes. **Assert that it changed, not
  what it changed to** — the destination is not a contract.

  Worked out the hard way. The same recipe on the same kind of guest lane landed
  on `not read yet` on 2026-09-19 and 09-21, and on `working` (with `LAST FIRE`
  still `never`) twice on 09-24. The code did not change: `not_read_yet` is
  gated on `syncing !== null && notReadYetHere(...)`
  (`actions/watch/list.ts`), and that line is byte-identical across every tree
  involved. `syncing` is non-null only while an account watch-sync is actually
  in flight, so the word is a transient sync indicator, not a lifecycle state —
  which is why the same command yields different cells on different days and why
  an earlier version of this file was wrong twice over: first claiming `working`
  only follows a fire, then explaining the difference as source kind. Neither
  held. Assert the change; grep `om init` while it is unset.

  Re-read with `watch show` to confirm the change is stored, not just echoed.
- **Pause and resume.** Run `control-om om -- watch pause lane-lifecycle`. It
  prints `Paused event watch <id> (<slug>)` — **the parenthesised name is the
  SLUG, not the label** (`renderPaused`/`renderResumed` in `cmd/watch-engine-verbs.ts`). Use a label
  that differs from its slug or the distinction stays invisible. Set it with
  `watch edit <slug> --label "<label>"`, because `watch create … --label`
  exits with `invalid_input` ("--label describe[s] a step"). An edit changes
  the label and leaves the slug, which is derived from the label only at
  create time: label `Lane Lifecycle Probe` on the watch created as
  `lane-lifecycle` prints `Paused event watch lane-lifecycle (lane-lifecycle)`
  (driven 2026-10-28 and 2026-11-01; an older record's `lane-lifecycle-probe`
  was the slug of a watch created under that label). **Assert the
  pause on `watch show`, not on `watch list`**: `watch show <id> --format json`
  carries `spec.enabled: false` and the result's own `card` FIELD opens
  `<label> · paused` (that is `watch show`'s rendered card, not an approval
  card — a bare terminal `om watch pause` raises no confirmation), while
  the list's STATUS cell still reads `not read yet` — the column reports read
  state, not the enabled flag. Note the two surfaces disagree on purpose: the
  lifecycle lines print the SLUG, the card prints the LABEL. Driven with label
  `Lane Lifecycle Probe` on `lane-lifecycle`: `Paused event watch
  lane-lifecycle (lane-lifecycle)` alongside a card opening `Lane Lifecycle
  Probe · paused`. Run
  `control-om om -- watch resume lane-lifecycle`
  (`Resumed event watch <id> (<slug>)`) and confirm `spec.enabled` is back to
  `true`. A watch with attached steps takes an authorization door on resume and
  its receipt gains a `steps running` line, so a bare `--inbound` watch is the
  only shape whose resume output is this short.
  In `--format json`, `watch pause` also reports the paper lots the watch's
  money steps still hold: `held_lots` (`[]` for a watch with no money step)
  and `held_lots_error` (`null` unless the lot read failed). It never reports
  `[]` for a read that did not happen.
- **Remove.** Run `control-om om -- watch remove lane-lifecycle --yes`. It
  prints `Removed event watch <id> (<slug>): history deleted (N rows); journal files kept` — slug again,
  not label. The count is the watch's stored-event count and inflects on exactly
  one: `(1 row)`, but `(0 rows)` and `(2 rows)` — zero takes the plural, so a
  recipe asserting `1 rows` fails. That plain form only holds when no extra
  removal disclosures are
  needed: removal
  appends `destroyed ...`, `paid output gone: ...`, a chart-unbind line, or a
  `warning: N step(s) on another watch read ...` line when any of those apply,
  and a shared watch whose unfollow has not landed prints
  `Unfollow pending for <id> (<slug>): <note>` INSTEAD of the Removed line
  (`removalDisclosure`/`renderRemoved` in `cmd/watch-engine-verbs.ts`). `watch list` is back to `No watches found.` and
  `.control-om/home-<port>/accounts/guest/watches/` is empty — but the journal
  is not gone, which is the point of the trailing clause.
  `--format json` adds `paper_lots_left` (the paper lots the watch hands to
  its accounts, read before they move; `[]` for a watch with no money step)
  and `paper_lots_left_error`.
- **Proof.** Keep the create/edit/show JSON, the `watch list` text before and
  after each transition, and a `ls` of the watches dir at the start and end.
- **Read the journal surface.** With a watch that has accepted rows (the
  `lane-probe` from [event ingest](./event-ingest-and-fire.md) is enough), run
  `control-om om -- event-journal list --format json`, which returns
  `journals[]` of `{slug, watch_id, label}`. A removed watch's journal stays
  listed with `watch_id: null`, which is the `journal files kept` promise made
  visible. Then `control-om om -- watch journal-stats <slug> --format json`
  returns `window_days`, `generated_at` and an `activity` block
  (`accepted_total`, `live`, `relay`, `catchup`, `imported`, `backfill`), and
  `control-om om -- watch chapters <slug> --format json` returns `chapters: []`
  with `developments_folded: 0` on a fresh watch. Chapters need a summary
  fold, which needs a model. `event-journal search <query>` exists
  (`om event-journal search --help`) but was not driven.

### Maintenance verbs on a guest lane (added 2026-10-27)

Seed one timer watch with `control-om om -- watch create demo --every 1h --format json`, which needs no account or LLM. Then:

| Call | Observed |
|---|---|
| `watch retry demo --format json` | status receipt, `status:"working"` |
| `watch repair demo --format json` | `conditions:[]`, `repaired:[]`, `reseeded:[]`, `rearmed:[]`, `status:"working"` |
| `watch repair demo --rearm` | exit 2: "watch 'demo' has no condition source; rearm re-arms a condition's evaluation" |
| `watch lane retry demo` | exit 2: "Event watch 'demo' has no live stream lane, so there is nothing to retry." |
| `watch unjudged --days 1 --format json` | `{"days":1,"since":…,"unjudged":[]}` |
| `watch reclassify demo --format json` | exit 2 `watch_reclassify_daemon_running` (the check runs before the watch lookup) |
| `watch source add demo --source every:2h --name t2 --format json`, then `watch source remove demo t2 --yes` | spec gains, then drops, source `t2` |
| `execute history demo --format json` / `execute summary --format json` / `execute list` | `{"receipts":[]}`, a zeroed summary, "No execution receipts." |
| `watch execute history demo` | `No money step on watch "demo". Nothing has executed for it.` |
| `execute digest list` | `unknown command 'digest'`; the digest's CLI door is unresolved |
| `backtest spec --format json` | exit 2 `invalid_backtest_spec_input` (needs `strategy_slug`, `candidate` or `wrun_strategy`) |
| `backtest run nope --format json` | exit 2 `backtest_target_not_found`, listing the saved watches |
| `backtest spec --window-secs 60 --format json` | exit 2 `invalid_backtest_spec_input`: "set --max-stops and/or --max-loss-usd; --window-secs needs --max-stops." Refused before any strategy or asset check |
| `backtest spec --wrun-strategy @a/b --max-stops x --format json` | exit 2 `invalid_backtest_spec_input`: "--max-stops 'x' is not a finite number." |
| `backtest run nope --window-secs 60 --format json` | exit 2 `invalid_backtest_run_input`, with the same message as `spec`. The flags are refused before the target lookup |
| `POST /rpc/v1/watch/overview` `{}` | `{"ok":true,"data":{"daemon":…,"watches":[…]}}` |
| `POST /rpc/v1/watch/resolve-attention` `{"issue_id":"x"}` | 409 `attention_changed` |
| `POST /rpc/v1/watch/arm-confirm` with an unknown token | 400 `approval_expired` |
| `watch state show demo` / `watch state clear demo` (a timer watch) | exit 2 `not_a_condition_watch`: "watch 'demo' has no condition source" (driven 2026-11-02) |
| `watch state show <condition watch> --format json` | `{"id", "states":[{"source_id", "name", "state": null, "updated_at": null, "bytes": 0}]}` on a never-evaluated rule (driven 2026-11-02 on `cond-probe`, an RSI(14) `lt 30` rule on `BINANCE_FUTURES:BTCUSDT`) |
| `watch state clear <condition watch> --format json` | `{"id", "cleared": true, "record_restarts": null}`; `--format text` prints `cleared <id>`; outside a TTY the bare verb prints JSON. Since #2244 the clear also drops a target chain's record anchor and says when the record restarts (`record_restarts` `now` or `at_next_arm`), which needs an armed target chain (pending) |
| `watch state clear nope` | exit 2 `watch_not_found` |

These prove the verbs answer and refuse correctly on a healthy watch. They do not prove repairing a broken watch or an approval. A real backtest of an Indicator strategy package is in the next section.

### The row limit of a replay (added 2026-12-23)

No model and no account are needed; the spec and the sweep use the guest data key.

1. `watch create hist-probe --inbound`, then `watch edit hist-probe --classifier-mode accept_all`.
2. Write six lines `{"text", "occurred_at", "id"}` two days apart to a `.jsonl` file and run `event push hist-probe --file <file> --format json`: `accepted: 6`, `imported: true`.
3. `research study --watch hist-probe --asset BINANCE_FUTURES:BTCUSDT --horizon 1h --pre 1h --time-basis source_event_time --since <ISO> --limit 2 --format json`. Assert `matched: 6`, `used: 2` and `truncated_at`. Imported rows need `--time-basis source_event_time`; without `--locate-only`, `--pre` is required.
4. Write `cand.json`: `{"strategy":{"slug":"cap","sizer":{"config":{"mode":"single_sided","side":"long"},"scale":"fixed","capital":{"source":"fixed","amount":10000}},"exit":{}},"fixed_view":{"direction":1,"conviction":1}}`. Run `backtest spec --candidate-file cand.json --watch hist-probe --asset BINANCE_FUTURES:BTCUSDT --hold 2h --interval HOUR --time-basis source_event_time --limit 2 --format json`, and `backtest sweep` with the same flags plus `--sweep-file` holding `{"variants":[{},{"hold":"4h"}]}`.
5. With no setting, `--limit 2001` exits 2 and `--limit all` reads `effective: 2000`. Then `config set research.replay_ceiling 3` and repeat with `--limit 4` (refused) and `--limit all` (3 rows). No verb clears the setting afterwards (known gap); set it back to 2000.

### Replay and backfill by query (added 2026-12-24)

1. No key: over MCP stdio, `watch_create {"label":"qlocal","source":{"kind":"inbound","user_goal":"tariff news","classifier":{"mode":"accept_all"}}}`. Push `Tariffs on China rise`, `A tariff on steel` and `Rate decision tomorrow` with `event push qlocal --text … --occurred-at <ISO>`.
2. `research_study {"watch":"qlocal","query":"tariffs","locate_only":true}`: one row, `query_route: "local_match"`. Rows pushed with no `--occurred-at` are left out.
3. With a stand-in: answer `GET /v1/streams/s1/posts` and `/posts/search` with `{"posts":[{"id":"p1","streamId":"s1","text":"…","createdAt":"<ISO>","metadata":{"sourceTimestamp":"<ISO>"}}]}`. Set `OM_SYNOPTIC_API_KEY=stub` and `OM_SYNOPTIC_REST_BASE_URL=http://127.0.0.1:<stub>` on `up` **and** on each CLI and MCP call; without the first, the backfill exits 2 `missing_credentials`.
4. `watch create synprobe --stream-ref '{"adapter":"synoptic","channel":"posts","extra":{"stream_id":"s1"}}' --goal tariffs`, `watch edit synprobe --classifier-mode accept_all`, `watch backfill --watch synprobe --query tariffs --format json`: `appended_count: 2`.
5. Add one matching and one other post to the stand-in, run `watch_backfill {"watch":"synprobe"}`, then the study with the query again. The matching post should be in and the other not (not driven since #3142 removed `keep_linking`).

### Ai step answers and a graded replay (added 2026-12-30)

Needs a lane with a scripted model and the guest data key. Nothing is armed, so no order can be sent.

1. `watch create vom-judge --inbound --action '{"kind":"ai","id":"judge","payload":{"prompt":"Answer keep or skip.","output":{"type":"word","words":["keep","skip"]},"tools":[],"label":"Judge"},"channels":[]}'`, then `watch edit vom-judge --classifier-mode accept_all`.
2. Push three rows and script the answers `keep`, a sentence, and `skip`. `watch verdicts vom-judge` shows two words and one `skipped: word_outside_list`. Try `--step nope`, `--limit 1` and `--limit 500`.
3. For the replay, make an inbound `accept_all` watch and push five rows an hour or less apart, two days old, as `{"title","text","occurred_at","id"}` lines with `event push <w> --file`. Repeat one title, and once with `RT @desk: ` before it.
4. Add an ai step with `"output":{"type":"verdict"}`, then a money step in `strategy` mode with `"input":{"action_id":"<ai step>"}` and `"channels":[]`. Leave it unarmed.
5. Over MCP: `backtest_spec {"strategy_slug":"<w>","asset":"BINANCE_FUTURES:BTCUSDT","time_basis":"source_event_time","hold":"1h","since":…,"until":…,"replay_policy":{"dedupe":true}}`. Read `selection.grading` and `selection.clusters.groups`. A run takes about 10 seconds. Answers are remembered, so a second run makes no model call.

### Backtest an Indicator strategy package (added 2026-11-16)

Driven 2026-11-16 on a guest lane, tree `53885683de`. No account and no model are needed.

1. `control-om om -- wrun create @vom/macross <dir> --template strategy-ma-cross`, then `wrun build <dir> --format json` (metrics end `strategy.position`, `strategy.equity`), then `control-om om -- install <dir>/dist/package --yes --format json` (`kind: "wrun-indicator"`, installed under the lane home's `packages/@vom/macross/0.1.0`).
2. `control-om om -- backtest run @vom/macross --asset BINANCE:BTCUSDT --window 30d --interval 1h --no-open --format json` exits 0 with `kind: "backtest_run_report"`, `report.strategy` (`package`, `version`, `params`, `output`) and one warning, `wrun_strategy_costs_in_sheet` (the package's own commission and slippage). On 2026-11-16 the run made 2 trades.
3. `report.strategy.output.declared` echoes the sheet's strategy terms (`initialCapital 10000`, `qtyType percentOfEquity`, `qtyValue 50`, `fillModel pessimistic`, `instrument spot`). It has **no `pointValue`** on a market whose point value is 1. Since #2507 a market with another point value (a future) adds `declared.pointValue`, and then `qty` counts contracts and every money figure is price x size x point value.
4. `backtest run @vom/macross --asset CME:MES ...` exits 2 `license_display_only`: "CME data is licensed for chart display only; research and backtests cannot read it.", with the hint `Use a licensed venue (BINANCE:BTCUSDT, any from om markets); charting CME:MES still works.` and `details.planes ["cme"]`. So the #2507 point-value path cannot be reached on CME. It stays **live verification pending** until a licensed venue lists a future whose point value is not 1.
5. **The `wrun-7` strategy calls (added 2026-11-29, #2771, scaffold 125).** In the step 1 copy, add `bracketsOnEntryBar: true, processOrdersOnClose: true, commissionPerOrder: 1, allowEntryIn: "long", maxDrawdownPercent: 30` to `strategy({...})`. Change the entry to `strategy.long("L").stop(close * 1.001).limit(close * 1.002).comment("ma cross").sendStopLimit();`, and add `if (strategy.closedTrades.count() > 3 && strategy.closedTrades.profit(strategy.closedTrades.count() - 1) < 0) strategy.closePercent("L", 50);`. Then:
   - `wrun build` exits 0. The sheet carries `"abi_version": "wrun-7"` and `strategy.brackets_on_entry_bar`, `process_orders_on_close`, `commission_per_order`, `allow_entry_in` and `max_drawdown_percent`. The build warns that the alert server refuses `wrun-7` and that the local lane does not serve `abi.wrun-7` and four `output.strategy.*` words.
   - `install`, then `backtest run` with the step 2 flags, exits 0. `report.strategy.output.declared` echoes the five fields. Each trade carries `entryComment: "ma cross"`. Its `fees` add $1 per order to the 0.05% per fill: on 2026-11-29 that was 5.007 + 2 = 7.007.
   - **`processOrdersOnClose`.** Run two plain copies, one with only `processOrdersOnClose: true` added. Its entries fill one bar earlier at the same price, which is the signal bar's close: bars 95 and 124 against 96 and 125.
   - **Tick exits.** An exit with `.profitTicks(n)` or `.lossTicks(n)` makes `backtest run` exit 2: `WRUN wrun_strategy_tick_size: the run's market has no known tick size (wrun_strategy_tick_size_unknown); declare market.tick_size() so the chart's tick travels with the strategy, or give distances in price points with .loss(points) and .profit(points)`. Declaring `market.tick_size()` (a hidden `market_tick_size`, `host_fill: "tick_size"`) gives the same refusal, and so does `--params market_tick_size=0.1`. The backtest plane fills the tick with 0 by design (`runner/wrun/data.ts:3427-3433`), so a tick exit never runs here. Use price points.
   - Source only: `bracketsOnEntryBar`, `allowEntryIn` and `maxDrawdownPercent` on fills; a comment over 64 bytes or one no order takes (`wrun_strategy_comment_too_long`, `wrun_strategy_comment_unused`, both run-time); `strategy.openTrades`; `closeQty`; and `closePercent`'s effect, since the copy's condition needs more than 3 closed trades and the run made 2. The stop-limit entry did fill: its entries are dearer than the plain copy's (60,298.10 against 60,249.92).


6. **Perps funding (added 2026-12-01, #2668).** The template's sheet declares
   `funding: "data"` but `instrument: "spot"`, so it settles nothing:
   `report.strategy.output.stats` reads `fundingPaid 0`, `fundingEventsApplied
   0`, `fundingUnavailableCount 0`. In a copy, put `instrument: "perps"` first
   in `strategy({...})`, give `om-package.json` and `package.json` another name
   (`@vom/macperp`), then `wrun build`, `install` and `backtest run @vom/macperp
   --asset BINANCE_FUTURES:BTCUSDT --window 7d --interval 1h --no-open --format
   json`. On 2026-12-01: `fundingEventsApplied 53`, `fundingPaid 2.03` (4
   trades). The same run on spot `BINANCE:BTCUSDT` reads
   `fundingUnavailableCount 53` and pays nothing. A package run's trades carry
   no per-trade `funding`; that field and the `funding_unavailable` warning are
   the signal lane's (research rounds and tree runs; source only).


7. **Venue costs (added 2026-12-12, #2988).** No account and no model.
   - Over MCP stdio, `wrun_author {name: "@vom/costa", template: "strategy-ma-cross", exchange: "BINANCE"}` returns a source whose `strategy({...})` reads `commissionPercent: 0.05, slippageBps: 5`. With no `exchange` it keeps the kit's `0.05` and `2`. `POLYMARKET` writes `0` and `10`; `NASDAQ:AAPL` writes `0.01` and `5`, and so does `POLYGON:AAPL` (#3029, live 2026-12-25; it wrote the crypto `0.05` before). `warnings` is `[]` on these lean templates, with no `init()` warning.
   - Edit that source to `commissionPercent: 0.01, slippageBps: 1` and send it back as `source` with `exchange: "BINANCE"`: `warnings` reads `strategy() charges fee 1 bps and slippage 1 bps, below BINANCE's 5 bps fee and 5 bps slippage; set commissionPercent: 0.05 and slippageBps: 5 (or higher) in strategy({ ... })`. The source is not rewritten. With no `exchange` there is no warning. A perps strategy is told `takerFeePercent` instead (source).
   - `wrun build <home>/authoring/vom__costa --install --skip-market-matrix --format text`, then `backtest spec --wrun-strategy @vom/costa --asset BINANCE:BTCUSDT --window 5d --interval 1h --format json --compact`: `costs` `{fee_bps 5, slippage_bps 5, source "package", venue {5, 5}}`. Add `--fee-bps 1` and it exits 2 `wrun_strategy_costs_in_sheet`. A guest's history is about six days: `--window 30d` exits 2 `tier_forbidden` (`time range exceeded`).
   - A condition candidate gives the other three sources. A `--candidate-file` with `{"strategy": {"slug": "probe", "on_true": "long", "sizer": {"config": {"mode": "conviction"}, "scale": "fixed", "capital": {"source": "fixed", "amount": 1000}}}, "source": {"kind": "condition", "condition": {"metric": "price", "selector": {"market": "BINANCE_FUTURES:BTCUSDT", "interval": "HOUR"}, "op": "gt", "value": 100}, "eval": "closed", "fire_mode": "recurring"}}` and `--asset BINANCE_FUTURES:BTCUSDT --window 5d --interval 1h`: no cost flag reads `venue_default` (5, 5); `--fee-bps 2 --slippage-bps 3` reads `input` (2, 3); `--fee-bps 2` alone reads `mixed` (2, 5). `venue` stays `{5, 5}` each time. Leave out `on_true` and the spec is refused `candidate.strategy.on_true: … on_true is long, short or flat.`; send both `source` and `fixed_view` and it is refused `a candidate runs exactly one decision input`.


### Amend a fired row (added 2026-11-10)

`om watch amend <watch> <event-id> [--title T] [--body B] [--weight major|notable|minor] [--values '<json>']`
(`actions/watch/amend.ts`, `cmd/watch-engine-verbs.ts:1825`) edits a stored
row's title, summary or values and queues a signed correction for the watch's
live topic stream. It needs no model. The id is the `event_id` from the push.
On a lane without a share stream only the refusals are reachable:

| Call | Result |
|---|---|
| `watch amend vom-amend <event_id> --format json` (no field) | `watch_amend_empty`: "nothing to amend: pass at least one of title, body, weight, values or fields" |
| `watch amend vom-amend <event_id> --title "amended by vom"` | `watch_no_lane`: "Event watch 'vom-amend' has no live stream lane, so there is nothing to correct on." with the hint to `om share --live --carrier topic` first |
| `watch amend vom-amend "" --title x` | a raw `ZodError` (`event_id` too small) and the Bun version banner, not a typed error (README known gaps) |
| `watch amend vom-amend <event_id> --title x --weight huge` | a raw `ZodError` (`weight` not one of major, notable, minor), same shape |

The success result (`correction_event_id`, `rev`, `leader_seq`) needs a topic
share, which needs the relay: live verification pending. Driven 2026-11-10 on
guest lane 18161 after an `accept_all` push.

### Every-other-week timers over MCP (added 2026-11-10)

`watch_create` takes `slug` and one `source` (not `name` or `sources`, which
are refused `Unrecognized key`). Send it over `mcp serve --stdio
--no-fire-bridge` ([mcp-stdio.md](mcp-stdio.md)):

```json
{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"watch_create","arguments":
  {"slug":"vom-fortnight","source":{"kind":"timer","cron":"0 9 * * 1","tz":"UTC","every_weeks":2,"anchor":"2026-11-16"}}}}
```

The result's card reads `every other Monday at 09:00 UTC`; with
`"cron":"0 9 * * 1,4","every_weeks":3` it reads `every 3 weeks on Mon and Thu
at 09:00 UTC`. Pick an anchor that falls on one of the cron's days.

## Gotchas

- A fake model for the naming judge must return the JSON object as the whole
  message content (`{"label": …, "description": …}`); anything else saves the
  watch with no description and no error.
- `om alert` does not exist. Both alerting kinds are `om watch` now; the
  dashboard's nav item is labelled Watches, at the unchanged route `/alerts`.
- `--classifier-mode` is **not** on `watch create`; it is on `watch edit`,
  `watch backfill` and `watch source add`. Passing it to create fails with `unknown option`.
- `om watch <sentence>` (the composing form) calls a model and asks for
  confirmation. On a guest lane it cannot run — use `watch create`.
- A watch whose source errored lists the part, the why and the fix in one STATUS
  cell, without printing the internal `broken` state name. Read the whole cell
  before reporting a failure; it usually names the credential it wants.
- `watch remove` without `--yes` prompts only at a terminal. With no terminal
  it exits 2 with `It needs a yes.` (live 2026-11-28); in tmux, Ctrl-D at the
  prompt cancels with exit 130.
- Removal preserves the journal and reserves the slug. A re-create under the
  same label does not start from nothing — check `om event-journal list` before
  concluding a fresh watch inherited state from the change under test.
- Ids are slugs derived from the label. Two creates with the same label collide;
  pick a label unique to the run. Because every lifecycle line prints the slug,
  a slug-shaped label makes the output look like it echoes the label — pick a
  label with spaces or capitals when the proof needs to show which one it is.
- The STATUS vocabulary is wider than this file exercises: `working`, `paused`,
  `broken`, `needs you`, and `waiting` (new, the X free-mirror lane), plus
  `missing` and `stopped` at the edges. Read the cell, do not match a fixed set.
- `pause`, `resume` and `remove` all take several ids at once or `--group
  <name>` for a whole folder, with their own composite confirmation and
  partial-failure exit codes; `remove --force` severs watches whose steps read
  the target. This file drives the single-id form only.
- `watch edit`'s watch argument is now OPTIONAL (`edit [id-or-slug]`): with no
  watch named, `--group <folder>` beside the notify flags bulk-sets delivery for
  every watch in that folder. The single-id form this file drives is unaffected,
  but a typo that drops the id no longer errors — it may edit a whole folder.
- **The CLI is no longer the only front end.** Since v0.400.0 the dashboard
  creates and pauses watches through the same store — see
  [watch authoring](./watch-authoring-ui.md). A watch this file's recipe did not
  create may have been authored there, and a UI-created one lands paused.
- Three verbs landed since this file was written and are not covered here:
  `om watch combine <group-or-ids...> --name <name>` (one head watch reading
  several others, which changes what `pause`/`resume`/`remove` do to the set),
  `om watch preview <watch>` (what the next send would say, sending nothing),
  and `om watch tune <watch-or-folder>` (re-judge this week's rows with hints).
  The plain single-`--inbound` recipe never touches them.
- Removing a SHARED watch tells followers first and is refused outright while
  om cannot reach OpenMarket — unreachable on a guest lane, and not something to
  report as broken from here.
- **OpenFeed receipt wording moved in #2107** (source only, not driven: it needs
  an account with an OpenFeed link). `om watch openfeeds` now says `Feeds: N of
  M in use` (formerly `Slots:`), an OpenFeed `source add` prints `Feed: <meaning>
  · <volume>` (formerly `OpenFeed: <shape> · ...`), and the provenance label is
  `your feed`. A recipe that greps the old words finds nothing.
- **The `watch history` KIND legend changed** at `7a4700048`. `level` now reads
  "a condition watch's level changes, and a package band's row per bar"
  (`om watch history --help`, driven 2026-10-26). A grep for the old wording
  misses it.
- `om watch remove` of a watch that came from an install does NOT retract that
  install's registry receipt. Only `om uninstall` and a person's own unfollow
  queue a retraction, and only for an account (#1947, source only). See
  [registry welcome and search](./registry-welcome-and-search.md).
