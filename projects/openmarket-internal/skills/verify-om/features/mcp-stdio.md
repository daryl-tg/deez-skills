# The capability layer over MCP (stdio)

*Re-driven in part 2026-12-30 (nightly), tree `6d2c4fe4d` (origin/main, v0.519.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`). The full face over stdio: **507** tools (new: `watch_verdicts`, #3143), and reads through `watch_backfill`, `backtest_spec`, `metric_get` and `watch_verdicts`. Not driven: the capital gate, the lean face, badges, HTTP. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261230/r1/` (`mcp/`).*

*Re-driven in part 2026-12-29 (nightly), tree `ce58e6482` (origin/main, v0.515.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`). The full face over stdio: 506 tools, `schema_read`, `enum`, `chart_indicator_schema`, and `room_info` refused `not_badge_bound` with no agent badge. No drift. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261229/r1/` (`mcp/01-stdio.txt`).*

*Re-driven in part 2026-12-28 (nightly), tree `afc721de1` (origin/main, v0.513.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`). `tools/list` counts 506 on the full face. New, live: `mcp-socket-refused`, `mcp-memory-versions`, and the replay form of `serve-until`. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261228/r1/` (`cli/10-mcp.txt` to `cli/13-mcp.txt`, `cli/21-mcp-socket.txt`).*

*Re-driven in part 2026-12-23 (nightly), `serve-until` and `vendor-unreachable` only, tree `442ad7834` (origin/main, v0.512.0+internal), guest lane on 18120 through `bootstrap.internal.ts`. `tools/list` counts 506 on the full face. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261223/r1/` (`cli/80-*` to `cli/83-*`)*

*Re-driven 2026-12-13 (nightly), tree `2586b9c4fb` (origin/main, v0.511.0+internal), guest lane on 18160 through `bootstrap.internal.ts` (PR #24's wrapper), one Python driver over `control-om om -- mcp serve --stdio --no-fire-bridge`, no non-JSON line on stdout. Full face: server `openmarket` 0.511.0, **505** tools, no `code_run` or `computer_engine`; `watch_list` answered rows (`watches: 5 (2 working, 2 broken, 1 paused)`); `order_place` refused `capital_yolo_harness`; `markets {"exchanges":["BINANCE_FUT"]}` `Did you mean BINANCE_FUTURES, BINANCE?`. Lean face: **8** tools (`find`, `describe`, `read`, `change`, `watch_list`, `watching_overview`, `watch_show`, `memory_search`); `find {}` `total` 505; `find {"query":"watch list"}` led `watch_window_list`, `watch_share`, `watch_list`; `not_a_read`, `unknown_tool`, `invalid_input`; `change watch_mute` ran with no card (`muted_until`). `--face bogus` exit 2 `invalid_face`, `--http … --face lean` exit 2 `face_stdio_only`, `mcp arms` `Not armed.`, `mcp disarm` `No live capital approval to revoke.` Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261213/r1/` (`mcp/full.json`, `mcp/lean*.json`, `cli/mc*`).*

*Re-driven 2026-12-07 (nightly), tree `7c76c27440` (origin/main, v0.509.0+internal). Guest lane on 18150 through `bootstrap.internal.ts`, a Python driver over `control-om om -- mcp serve --stdio`: the full face still lists **505** tools. Driven for #2950 and #2951 (`refusal-bounds`): `markets` with `exchanges: ["BINANCE_FUT"]` answers `Did you mean BINANCE_FUTURES, BINANCE?` and a 70-character value answers with no `Did you mean`; `tools/list` shows `narration` as `{"type":"string","maxLength":2000}` on `chart_view`; a 2,001-character `narration` on `chart_view` and `text` on `chart_drawing_add` are refused `invalid_arguments`. On the CLI, `om chart view --narration` of 2,001 characters exits 2 `invalid_options` with the same sentence. Not driven: the 16-key suggestion cap (needs a chart workspace), a write that passes the bound. Not re-driven: everything else below. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261207/r1/` (`mcp/30-stdio-bounds.txt`, `cli/2*.txt`).*

*Re-driven 2026-12-06 (nightly), tree `9a12056d0c` (origin/main, v0.509.0+internal). Guest lane on 18157 through `bootstrap.internal.ts`, a Python driver over `control-om om -- mcp serve --stdio --no-fire-bridge`: the full face still lists **505** tools. `chart_indicator_add` on the embedded `wrun/@om-core/rsi/rsi` with `workspaceId` set and a lane key in `settings` (`wrunRef`, `isProtectedScript`, `wrunRegistryRef`, `wrunRunTarget`) answers `indicator_param_unknown` (`'wrunRef' is not a parameter of wrun/@om-core/rsi/rsi.`, hint `Its parameters: period.`) before any chart call; #2949's `is reserved (owned by the marketplace overlay envelope)` refusal sits behind that check. Badge posting (#2944) re-driven on main on the keyless rig: see `A badge posts after one room yes`.*

*Re-driven 2026-12-05 (nightly), tree `33df98e9cb` (origin/main, v0.508.1+internal), guest lane on 18156 through `bootstrap.internal.ts`, a Python driver over `control-om om -- mcp serve --stdio --no-fire-bridge`. The full face lists **505** tools: `paper_lot_give` is new (#2915) and opens an approval card (`approval_pending`, the call names `lot_id`; `lot` is refused `invalid_arguments`); `code_run` answers `MCP error -32602: Tool code_run not found` and `code_runs` and `computer_repl` are not listed (#2924, #2923); `metric_series` takes `since` and `until` and refuses epoch seconds as `invalid_query` (#2928); `backtest_news` with `estimate` and no `classify`, or with `study_only`, is refused `invalid_arguments` before any read (#2916). Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261205/r1/` (`g-mcp-full.json`, `g-mcp-full-2.json`, `g-mcp-news-estimate.json`).*

*Re-driven 2026-12-04 (nightly), tree `f72a2c13b9` (origin/main, v0.508.1+internal), bare lane on 18154 through `bootstrap.internal.ts` (dummy `OM_API_KEY`, dead service URLs), a Python driver over `control-om om -- mcp serve --stdio --no-fire-bridge`. The full face still lists **504** tools; the new CLI-only verbs are off it: `agent_scopes` answers `MCP error -32602: Tool agent_scopes not found`, and `agent_forget` is not listed. Not driven: every other call.*

*Re-driven 2026-12-03 (nightly), tree `ea78ecf6a4` (origin/main, v0.505.0+internal), guest lane on 18152 through `bootstrap.internal.ts`, a Python driver over `control-om om -- mcp serve --stdio --no-fire-bridge`. The full face lists **504** tools: `watch_verify` (`{watches: 7, findings: [], model_checks: 0}`), `watch_versions` (takes `id_or_slug`; `watch` is `Unrecognized key`) and `news_add` (a guest gets `guest_not_allowed`) are on it; `watch_disarm` is not (`MCP error -32602: Tool watch_disarm not found`), nor `watch_revert`. The lean face (8 tools): #2841's plural words, `find {"query":"perpetual funding rates"}` and `"perps prices"` both put `metric_screen` first; `undo a watch edit` names no revert. The `news_catalog` line below ran on the fictitious backend, removed 2026-12-03. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261203/r1/` (`cli/mcp-full.json`, `cli/mcp-lean-find*.json`).*

*Re-driven 2026-12-01 (nightly), tree `0cdd5aa108` (origin/main, v0.501.0+internal), guest lane on 18150 through `bootstrap.internal.ts`, a Python driver over `control-om om -- mcp serve --stdio`. Lean face: `watch_list` and `watch_show` rows with #2802's clock, ages and source tally, and `watch_list`/`watching_overview` with a broken and a waiting watch. Full face: `memory_save`, then `memory_search` matching on slug, type, description and body (#2794); `markets` on `LIGHTER` and `KRAKEN` (#2576); `news_catalog` on the fictitious Synoptic backend (removed 2026-12-03 with its guide). Not re-driven: tool counts, `metric_screen`, `paper_digest` over MCP, the `broken since` suffix. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261201/r1/` (`cli/mcp-*.txt`).*

*Re-driven 2026-11-28 (nightly), tree `a5dfab1169` (origin/main, v0.499.0+internal), guest lane on 18184 through `bootstrap.internal.ts`, one Python driver over `control-om om -- mcp serve --stdio --no-fire-bridge`. The full face still lists **501** tools and the lean face **8** (#2759 adds `scopes` to every action, no tool). `watching_overview` (served from indexes since #2754, answer unchanged) answered in 71 ms and then 18 ms on four watches: `watches: 4 (1 working, 2 needs you, 1 paused)`, `paper desks: 1, not listed by` `watch_list`, each attention line under its row's status (`watches that need you`, `paused watches`, `feeds that need you`) with its fix. The lean `find` gap still holds: `list my watches` lists `watch_window_list`, `watch_share`, `watch_archive`, then `watch_list`, and `delete a watch` names no `watch_remove`. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261128/r1/` (`cli/stdio-full.json`, `cli/stdio-lean.json`).*

*Re-driven 2026-11-27 (nightly), tree `68d49523c` (origin/main, v0.498.1+internal), guest lane on 18184 through `bootstrap.internal.ts`, one Python driver over `control-om om -- mcp serve --stdio` with three local watches (a condition, an inbound one with no model, a timer). `tools/list` counts **501** on the full face (`watch_record_show` new) and 8 on the lean face. #2737 and #2742 rows live: `watch_show` answers rows (`watch_show: sources 1 to 1 of 1`, `state: working`, a tab table, the `card:` block), `raw: true` answers the JSON, `watch_list` opens `watch_list: rows 1 to 3 of 3, worst first` and `watches: 3 (2 working, 1 broken)` with the broken watch first, and `watching_overview` files that watch under `broken watches: 1` with its fix. The lean `find` ranked `watch_list` fourth for `list my watches` and returned no `watch_remove` or `command` for `delete a watch` (a product gap, below). Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261127/r1/` (`cli/stdio-*.json`).*

*Re-driven 2026-11-26 (nightly), tree `1c10d34a9` (origin/main, v0.498.1+internal), guest lane on 18184 through `bootstrap.internal.ts`, one Bun driver over `control-om om -- mcp serve --stdio --no-fire-bridge`. `initialize` answered `serverInfo` `openmarket` `0.498.1` with `websiteUrl: "https://openmarket.xyz"` and one icon (`mimeType: "image/png"`, `sizes: ["128x128"]`, `src` a `data:image/png;base64,` URL) (#2719). The full face lists **500** tools (499 before): `watch_layout_save` is new (`cli/mcp-serverinfo.json`). Not driven: the lean and research faces, the hosted `/favicon.ico`.*

*Re-driven 2026-11-25 (nightly), tree `d5ff40419` (origin/main, v0.497.0+internal), guest lane on 18188 through `bootstrap.internal.ts`. The full face lists **499** tools (497 before): `package_want` and `watch_blank_set` are new; lean **8**, research **26**. First live proofs of #2693 on stdio: `service_status` answers `subscription_summary` (`{streams, adapters:[{adapter_id, streams, states, unhealthy, unhealthy_streams}], warnings:[{kind, streams, examples}]}`) and no `subscriptions` map, on a lane with one parked price stream; `watch_kit {"request":"tell me when BTC goes above 100000"}` leads with `watch_create {request}` then `schema_read` for `inbound_create`, `listener_create` and `condition_create`, and names no `watch_compose`; `watch_kit {"request":"https://example.com/x"}` answers `door.kind: page` with `handoff` ``Pages are not added over MCP. Ask the user to add the page from `om chat` or from a terminal (`om watch page-add https://example.com/x`).`` and a feed-only `watch_create` step. (`cli/mcp-*.json*`, `cli/mcp-tool-counts.txt`.) Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261125/r1/`*

*Re-driven 2026-11-24 (nightly), tree `26d502c689` (origin/main, v0.496.0+internal), guest lane on 18188 through `bootstrap.internal.ts`, one Bun driver, no non-JSON line on stdout on any face. The full face lists **497** tools (496 before): `watch_source_resolve` is new (f838c0d73b, [source-resolution.md](source-resolution.md)) and `web_research` is not on it. The lean face lists **8**. `--catalog research` now serves over stdio: **26** tools, and `catalog_operator_only` with `--face lean` or `--session` ([mcp-research-endpoint.md](mcp-research-endpoint.md)). Not re-driven: `watch_list` and `order_place` calls on the full face, the badge, arms, `capital_not_armed` from a plain terminal. (`cli/20` to `cli/23`.) Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261124/r1/`*

*Re-driven 2026-11-22 (nightly), tree `01482928a5` (origin/main, v0.496.0+internal), guest lane on 18188 through `bootstrap.internal.ts`. The full face: server `openmarket` 0.496.0, **496** tools (unchanged), `watch_list` read the lane's one watch, `order_place` with valid arguments answered `capital_yolo_harness` (the driver ran under an auto-approve harness). The lean face: **8** tools (`find`, `describe`, `read`, `change`, `watch_list`, `watching_overview`, `watch_show`, `memory_search`) and instructions of 322 characters. No banner line on stdout. Not re-driven: the badge, arms, `capital_not_armed` from a plain terminal. (`cli/20-*`.) Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261122/r1/`*

*Re-driven 2026-11-21 (nightly), tree `3c4839c59d` (origin/main, v0.496.0+internal), guest lane on 18188 through `bootstrap.internal.ts`, one Python driver, no non-JSON line on stdout. The full face lists **496** tools (492 on 2026-11-20): `feed_append`, `feed_show`, `feed_list` and `reading_push` are new; `site_key_add` and `site_key_list` are not served (`Tool site_key_list not found`). The lean face lists **8** with 322 characters of instructions; its `find {"query":"feed"}` leads with `feed_append` and `feed_show`. Calls: `watch_list` (rows), `feed_list` `{"relay":"signed_out","feeds":[]}`, `reading_push {}` and `order_place` with a wrong shape (`invalid_arguments`). `om mcp serve --stdio --catalog research` exits 2 `catalog_http_only`; the HTTP research catalog is in [mcp-research-endpoint.md](mcp-research-endpoint.md). Seen: `om mcp serve --help` still says the lean face lists four tools. Not re-driven: the capital gate with a valid order, badges, the fire bridge. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261121/r1/` (`cli/20` to `cli/22`).*

*Re-driven 2026-11-20 (nightly), tree `ba18e48ef3` (origin/main, v0.496.0+internal), guest lane on 18188 through `bootstrap.internal.ts`, the guest sign-in minted at boot, one Python driver, no non-JSON line on stdout. The full face lists **492** tools and the lean face **8**, both unchanged; the lean face's instructions are 322 characters. Calls: `watch_list`, `memory_search`, `watching_overview` (rows, with #2599's `group vomgrp: 3 watches, 1 paused`), `news_catalog {provider:"inbound"}` `unsupported_operation`, and on the lean face `find` and `read memory_search`. #2599's `find` aliases are the bridge's only: lean `find {query:"pool"}` matched nothing. Not re-driven: the badge, the capital gate, HTTP. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261120/r1/` (`cli/10`, `cli/11`, `cli/23`, `cli/24`).*

*Re-driven 2026-11-19 (nightly), tree `1e71657cdd` (origin/main, v0.496.0+internal), guest lane on 18188 started through `bootstrap.internal.ts` (the guest mint failed at boot; reads re-minted). The full face lists **492** tools (491 before): `watch_roster` is new (#2581) and `plan_facts` (#2558) is not served (`Tool plan_facts not found`). `watch_roster {limit:1}` answers one row with `total` and `next_cursor`; `{limit:0}` is `invalid_arguments`. First live proof of #2562 on the lean face: it lists **8** tools (`find`, `describe`, `read`, `change`, `watch_list`, `watching_overview`, `watch_show`, `memory_search`; 9,286 schema characters), and the `initialize` instructions open with the `find` sentence and an `Also listed, called by their own name:` line. `find {query:"watch roster"}` ranks `watch_roster` first and `read watch_roster` runs it. Zero non-JSON lines on stdout. Not re-driven: the arm, loopback HTTP. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261119/r1/` (`cli/10-mcp-full.json`, `cli/11-mcp-lean.json`, `cli/14-mcp-lean-instructions.txt`).*

*Re-driven 2026-11-17 (nightly), tree `8e350d253a` (origin/main, v0.495.0+internal), guest lane on 18188 started through `bootstrap.internal.ts`; the guest sign-in was rate limited (429) for this whole pass, which no stdio call here needs. First live proofs of the lean face (#2502) and the session-bound arm (#2478, #2515): `mcp serve --stdio --no-fire-bridge --face lean` lists **4** tools (`find`, `describe`, `read`, `change`, 2,008 schema characters) against the full face's **490** (958,117); `find {}` counts 490 tools in 20 categories; `read watch_list` answers text rows; `not_a_read`, `unknown_tool` and `invalid_input` refusals; `change order_place` reaches the capital gate (`capital_yolo_harness`); `change watch_mute` runs with no card. Loopback `--http` answers `order_place` with `capital_no_session`. `om mcp arms`, `disarm` and the three `arm` refusals (`mcp-lean-face`, `mcp-arm-session`). Not driven: a successful arm, the 40,000-character cut (no lane answer is that long), `om setup`/`om connect` writing `--face lean`. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261117/r1/` (`cli/mcp-lean*.txt`, `cli/mcp-arm*.txt`, `cli/mcp-http-capital.txt`).*

*Re-driven 2026-11-15 (nightly), tree `5a4cb146d4` (origin/main, v0.495.0+internal), guest lane on 18185 started through `bootstrap.internal.ts`, booted with no guest 429. `mcp serve --stdio --no-fire-bridge`: server `openmarket` 0.495.0, **490** tools (491 before #2500): `room_todo_board` is gone, and a `tools/call` to it is `isError` `tool_failed` `MCP error -32602: Tool room_todo_board not found`; the 13 `todo_*` tools remain. `watch_list` answered. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261115/r1/` (`cli/mcp-stdio.txt`).*

*Re-driven 2026-11-14 (nightly), tree `05300a3142` (origin/main, v0.495.0+internal), guest lane on 18185 started through `bootstrap.internal.ts`, booted with no guest 429. `mcp serve --stdio --no-fire-bridge`: server `openmarket` 0.495.0, **491** tools (unchanged), none named `computer_*`, `connector_*` or `secret*`; `watch_list` lists `nightly-probe`; no non-JSON line on stdout. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261114/r1/` (`cli/mcp-stdio.txt`).*

*Re-driven 2026-11-13 (nightly), tree `298c469dd7` (origin/main, v0.495.0+internal), guest lane on 18185 started through `bootstrap.internal.ts`. `mcp serve --stdio --no-fire-bridge`: server `openmarket` 0.495.0, **491** tools (unchanged); `desk_brief`, `agent_publish`, `project_link`, `agent_list` and `room_list` are listed; `project_list`, `watch_reseal`, `request_change` and every `computer_*` and `connector_*` tool are not (`computer_status` and `connector_tools` answer `Tool … not found`). `watch_list` lists the probe; `order_place` refused `capital_yolo_harness`; no non-JSON line on stdout. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261113/r1/` (`cli/09-mcp-stdio.json`).*

*Re-driven 2026-11-12 (nightly), tree `82094c3a83` (origin/main, v0.495.0+11), guest lane on 18191, booted with no guest 429. `mcp serve --stdio --no-fire-bridge`: server `openmarket` 0.495.0, **491** tools (was 485): new are `desk_brief`, `agent_publish`, `agent_work_show`, `agent_work_set`, `work_report` and `project_link` (#2450 put it on MCP); `project_list`, `watch_reseal` and the `assistant_watch_*` actions are not listed. `watch_list` lists the probe; `agent_work_show` answers the seven work settings; `project_link {path}` answers `invalid_arguments` (`space` required); zero non-JSON stdout lines. Not re-driven: the capital gate (the probe's `order_place` arguments failed schema validation before the gate), the badge. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261112/r1/` (`cli/mcp-stdio.json`).*

*Re-driven 2026-11-11 (nightly), tree `0ad4768f66` (origin/main, v0.494.0), guest lane on 18181, booted with no guest 429. `mcp serve --stdio`: server `openmarket` 0.494.0, **485** tools; `watch_list` lists the probe; `order_place` refused `capital_yolo_harness` (the driver ran under bypassPermissions); `project_link` and `project_list` answer `Tool … not found` (they are chat and CLI only); `session_grants` and `todo_get` without a badge are `not_badge_bound`. First live proofs on two locally minted badges (#2441): `session_grants` carries `doors.post_mode`, and a knock for an entry the badge already holds answers `covered` and opens no request. 57 badge tools; `todo_list` `read_not_granted`. Not re-driven: `file_create`, `channel_default_set`, HTTP MCP, the version warning. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261111/r1/`.*

*Re-driven 2026-11-10 (nightly), tree `c9bc93a355` (origin/main, v0.493.1), guest lane on 18143, booted with no guest 429. `mcp serve --stdio --no-fire-bridge`: server `openmarket` 0.493.1, **485** tools (`watch_list`, `assistant_list`), no non-JSON stdout line; `watch_list` lists `nightly-probe`; `order_place` refused `capital_yolo_harness` because the driver ran under bypassPermissions (see Gotchas). Badge ticket reads are not re-driven. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261110/r1/` (`cli/mcp-stdio.json`).*

*Re-driven 2026-11-09 (scheduled maintenance), tree `0d3d29cd27` (origin/main, v0.493.0), bare lane on 18145 (dummy `OM_API_KEY`, dead service URLs) with a scripted fake model on 18144. `tools/list` on the operator catalog lists **485** tools (was 484): `assistant_list` is new (#2352), and `assistant_deposit` is not listed; zero non-JSON lines. A locally minted badge (57 tools) now refuses ticket writes with `room_required` (#2421): `todo_update` on `t1` and on `om://todo/vom-space/3`; `todo_list` still `read_not_granted`. `agent_tools {query:"price markets"}` (`markets` first, weight 5817), `agent_fit` 3/3, `assistant_list` `{assistants:[]}`. Evidence: `http://127.0.0.1:8098/verify-om-maint-20261109/r1/`.*

*Re-driven 2026-11-09 (nightly), tree `5bfa0ccf6` (origin/main, v0.492.0), guest lane on 18143, booted with no guest 429. `initialize` (`openmarket` 0.492.0), `tools/list` **484**, `watch_list`, `order_place` `capital_yolo_harness` (the driver ran under an auto-approve harness), `todo_get`/`todo_list`/`todo_similar` `not_badge_bound`, zero stdout leaks; first live proof of a locally minted badge (#2411): 57 tools, `todo_list` and `todo_similar` `read_not_granted`. Not re-driven: `file_create`, `channel_default_set`, the HTTP transport. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261109/r1/` (`cli/80`, `cli/81`).*

*Re-driven 2026-11-08 (nightly), tree `5590b4d1c` (origin/main, v0.492.0), guest lane on 18141, booted in 2 s with no guest 429. `initialize` (`openmarket` 0.492.0), `tools/list` **484** (with `watch_list`, `todo_get`, `watch_archive`), `watch_list`, `order_place` `capital_yolo_harness` (the driver ran under an auto-approve harness), `todo_get` `not_badge_bound`. Not re-driven: `file_create`, `channel_default_set`, the stale-version warning, HTTP. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261108/r1/` (`cli/40-mcp-stdio.jsonl`).*

*Re-driven 2026-11-07 (nightly), tree `05f450fc5` (origin/main, v0.492.0), guest lane on 18141, booted with no guest 429; one Python driver over `control-om om -- mcp serve --stdio --no-fire-bridge`, no non-JSON line on stdout. `serverInfo` `openmarket` 0.492.0; `tools/list` **484** (unchanged), and the `markets` and `points` input schemas now carry `cursor` (#2330, #2389). Calls: `watch_list`, `markets {symbolFilter:"BTC", pageSize:3}` (whole answer, no `page`), `order_place {venue:"hyperliquid", asset:"BTC", side:"buy", size:{mode:"quote", value:11}}` `capital_yolo_harness`, `todo_list {spaceId:"openmarket"}` `not_badge_bound`. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261107/r1/` (`cli/90-91`).*

*Re-driven 2026-11-06 (nightly), tree `50fcc594b` (origin/main, v0.492.0), guest lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), booted at 19:18Z with no guest 429, host load average 10 falling to about 3.3; one Python driver over `control-om om -- mcp serve --stdio --no-fire-bridge`, no non-JSON line on stdout. `serverInfo` `openmarket` 0.492.0; `tools/list` **484**: the eleven new `todo_*` tools (`todo_create`, `todo_update`, `todo_comment`, `todo_follow`, `todo_similar`, `todo_delete`, `todo_label_list|create|rename|merge|delete`) and `watch_archive`/`watch_unarchive`; `agent_status_*` are not listed. Calls: `watch_list`, `order_place` `capital_yolo_harness` (bypass permissions), `todo_list` and `todo_create` `not_badge_bound`, `watch_unarchive {id:"probe-quiet"}` `enabled:false`. Not re-driven: loopback HTTP MCP, `file_create`, `channel_default_set`. Evidence: `http://127.0.0.1:8098/vom-nightly-20261106/r1/` (`cli/mcp-stdio.jsonl`).*

*Re-driven 2026-11-05 (nightly), tree `3a0ea623e` (origin/main, v0.492.0), guest lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), booted in 2 s at 19:19Z with no guest 429, host load average about 4.4; one Python driver per session over `control-om om -- mcp serve --stdio`. `tools/list` **471** (the eight new `agent_*` tools: `agent_create`, `agent_fit`, `agent_tools`, `agent_tune`, `agent_tune_apply`, `agent_init`, `agent_try`, `agent_eval`), `coins`, `package_open` (publisher text withheld), `watch_state_clear {id}` `cleared:true`, `agent_list`, `session_grants` `not_badge_bound`; `order_place` with a malformed `size` `invalid_arguments`, and with valid arguments `capital_yolo_harness` because this nightly session runs under bypass permissions. Not re-driven: loopback HTTP MCP, `file_create`, `channel_default_set`. Evidence: `http://127.0.0.1:8098/vom-nightly-20261105/r1/` (`cli/mcp-guest.json`, `cli/mcp-capital.json`).*

*Re-driven 2026-11-04 (nightly), tree `9acb5fb56` (origin/main, v0.491.0), guest lane on 18163, booted in 2 s with no 429. Two `mcp serve --stdio --no-fire-bridge` sessions through the wrapper, no non-JSON line on stdout: `serverInfo` `openmarket` 0.491.0, **463** tools (455 at `777ee7f21`; new: `agent_list`, `agent_runs`, `agent_run`, `agent_run_cancel`, `agent_configure`, `agent_portrait`, `todo_list`, `todo_get`; `firecrawl_offers_pause`/`resume` are not listed). Calls: `watch_list` (the lane's watches), `order_place` `capital_yolo_harness` (the driver ran under `bypassPermissions`), `agent_list` (six agents), `agent_runs` (the failed watch-door run), `agent_run {agent:"zzz"}` `not_found` with `Installed: …`, `agent_configure {set:{kind}}` `plugin_owned:kind`, `todo_get` `not_badge_bound`, `persona_show` (`mcpOperatorVoice: "off"`), `package_open {ref:"@om-core/rsi"}` answered `wrun-indicator` 0.3.4 with the publisher text withheld (the 2026-11-03 `tool_failed` did not recur), `package_search {kind:"kscript-indicator"}` `kind_retired`, `watch_state_clear {id}` `cleared:true`. Not re-driven: `file_create`, `channel_default_set`, the stale-version warning, loopback HTTP. Evidence: `http://127.0.0.1:8098/vom-nightly-20261104/r1/` (`cli/110-mcp.json`, `cli/111-mcp2.json`).*

*Re-driven 2026-11-03 (nightly), tree `777ee7f21` (origin/main, v0.488.0), lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 2.8; the first `up` died on a guest sign-in 429 (35 minutes) and the lane booted in 3 s at 19:55Z. `mcp serve --stdio --no-fire-bridge` answered `openmarket` 0.488.0 and **455** tools (one more: `persona_show`; `persona_infer` and `persona_set` are not offered), no stdout leak, with the daemon down and again after the boot. Calls: `config_show` (`mcp_operator_voice: "on"`), `persona_show`, `session_grants` `not_badge_bound`, `persona_set` `Tool … not found`, `watch_list`, `order_place` `capital_yolo_harness`, `points` (Polymarket slug) `invalid_query`, `markets {symbolFilter:"GOLD"}` with the HIP-3 row, `package_search` kScript `kind_retired`, `channel_default_set nope` `channel_not_found`, `watch_state_clear {id:"demo"}` `not_a_condition_watch`, `series_publish {name, price:"9/mo", dry_run}` `capital_yolo_harness`; `package_open @om-core/rsi` `tool_failed` after 30 s in two sessions. Loopback HTTP was not re-driven. Evidence: `http://127.0.0.1:8098/vom-nightly-20261103/r1/` (`cli/30-32-mcp-*.json`).*

*Re-driven 2026-11-02 (scheduled maintenance), tree `587ce2d0b` (origin/main, v0.480.3), lane on 18168 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 5. `mcp serve --stdio --no-fire-bridge`: `serverInfo` `openmarket` 0.480.3, 454 tools including `watch_list` and `config_key_info`, `watch_list` with no `isError`, `order_place` → `isError` `capital_yolo_harness` (this session runs under `bypassPermissions`), and zero non-JSON stdout lines. The stale-version warning was not re-driven on main.*

*Re-driven 2026-11-02 (nightly), tree `2567b7974` (origin/main, v0.480.3), lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 4. With the daemon still down (the 429 window), `mcp serve --stdio --no-fire-bridge` answered `initialize` as `openmarket` 0.480.3 and `tools/list` 454 tools with no stdout leak; `series_publish` now takes `price`, `stop_sales`, `resume_sales` and `free` beside `dry_run`, `registry`, `yes` and `effects_approved`, and the `series_publish` and `watch_state_clear` descriptions changed (#2240, #2244). After the boot, thirteen `tools/call`s on one session: `watch_list` (4 watches), `order_place` `capital_yolo_harness` (bypass mode), `file_create` scratch → `vom-probe.md` then `vom-probe (2).md`, `a/b` → `invalid_filename`, `channel_default_set nope` → `channel_not_found`, `watchlist_list` → `missing_api_key`, `nervous_status` read, `package_search` kScript → `kind_retired` (text withheld), `chart_indicator_schema @backquant/order-blocks` → `kind_retired`, `package_open @om-core/rsi` → `wrun-indicator` 0.3.4, **`series_publish {price:"9/mo", dry_run:true}` → `capital_yolo_harness` ("series_publish moves capital": selling a feed is capital-gated over MCP)**, `watch_state_clear demo` → `not_a_condition_watch`. Over loopback HTTP on 18165: `initialize` answered a bare JSON body (`Content-Type: application/json`, no `mcp-session-id`), `notifications/initialized` 202, `tools/list` **444** tools (stdio 454), `GET /mcp` 405, another path 404; killing the wrapper left the `bun … mcp serve --http` child on the port (killed by pid). Evidence: `http://127.0.0.1:8098/vom-nightly-20261102/r1/` (`cli/20-mcp-tools-list.json`, `cli/210-mcp-calls.json`, `cli/230-231`).*

*Re-driven 2026-11-01 (nightly), tree `7ce379c45` (origin/main, v0.480.3), lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 2.9. Lane up. `mcp serve --stdio --no-fire-bridge` answered `initialize` as `openmarket` 0.480.3 and `tools/list` returned **454** tools (`file_create`, `channel_default_set`, `package_open`, `package_search`, `chart_indicator_add` present; `document_draft` and `sidebar_layout` absent). `watch_list` read the lane's watches. `order_place` → `capital_yolo_harness` under this bypass-mode driver. New for #2234 ([kScript retirement](./kscript-retirement.md)): `package_search {query, kind:"kscript-indicator"}` → `isError` `kind_retired` in 0 ms (no registry call; the MCP envelope withholds the publisher-text message as `[publisher text withheld on MCP; read it with the om CLI or in om chat]`), `chart_indicator_schema {indicatorType:"@backquant/order-blocks"}` → `kind_retired` with the hint `Call the package_open tool`, and `chart_indicator_add {workspaceId:"ws_x", chartIndex:0, indicatorType:"@backquant/order-blocks"}` → `kind_retired` before any workspace read (without `workspaceId` the guest lane answers `no_active_workspace` first). `package_open {ref:"@om-core/rsi"}` succeeded: `kind: wrun-indicator`, `version 0.3.4`, `chart_url https://openmarket.xyz/chart/?wrunRef=%40om-core%2Frsi%400.3.4`, `wrun_ref`, `resolved_via: search`, no `script_id`; `{ref:"@backquant/order-blocks"}` → `package_deleted`. A default `package_search` returned rows with every `description` withheld. The first `package_search` and `package_open` of one session sat for 30 s (the driver's timeout) and `package_open` then read `tool_failed`; a fresh session answered both in about 250 ms, so that was a registry stall, not the server. `file_create` (`scratch`) wrote `…/accounts/guest/documents/vom-probe-20261101.md`; `channel_default_set {name:"nope"}` → `channel_not_found`; `watch_show {id_or_slug:"nope"}` → `watch_not_found` with no `kind`; `watchlist_list` → `missing_api_key`; `nervous_status` read. Loopback HTTP, the memory round trip and `downloads` were not re-driven. Evidence: `http://127.0.0.1:8098/vom-nightly-20261101/r1/` (`cli/90-mcp-stdio.jsonl`, `cli/90b-*`, `cli/90c-*`, `cli/90-mcp-stdio-tools.json`).*

*Re-driven 2026-10-31 (nightly), tree `dfefe0a21` (origin/main, v0.480.2), lane home 18163 with the daemon down (a guest sign-in 429 kept it from booting; none of these calls needs it). `mcp serve --stdio --no-fire-bridge` answered `initialize` as `openmarket` 0.480.2 and `tools/list` returned **454** tools: `file_create` and `channel_default_set` are new (#2221, #2220), `document_draft` is gone (`Tool document_draft not found`, as the changelog says). `watch_list` read `watches: []`. `file_create` (`scratch`) wrote `…/accounts/guest/documents/vom-probe-20261031.md` and then `(2).md`; `filename:"../escape"` → `invalid_filename`. `channel_default_set {name:"nope"}` → `channel_not_found` (`unknown channel 'nope' — no channels are configured`, hint `details.channels names the configured channels`). `order_place` → `capital_yolo_harness`. **`file_create` with `destination:"downloads"` never answered**: 120 s of silence, and every call queued behind it timed out too, so run it last or not at all (README, known product gaps). Once the lane was up: `points` with `exchanges:["BYBIT_FUTURES"]` plus `rawSymbol` answered `id.exchange: BYBIT` (#2202's alias holds on the MCP schema), `metric_series`/`metric_get` with `selector:{symbol:"BTC"}` carried `listing_note`, `metric_get` with an unknown param → `invalid_query`, `markets {exchanges:["LIGHTER"]}` → `invalid_arguments` with the new `This input cannot address a venue outside the set` sentence, and `watch_show {id_or_slug:"nope"}` → `watch_not_found` with no `kind`. Loopback HTTP and the capital gate's `capital_not_armed` form were not re-driven. Evidence: `http://127.0.0.1:8098/vom-nightly-20261031/r1/` (`cli/90-mcp-pre*`, `cli/91-mcp-downloads*`).*

*Re-driven 2026-10-30 (scheduled maintenance), tree `3cb50a821` (origin/main, v0.478.0), fresh lane on 18165, host load average about 140. `mcp serve --stdio --no-fire-bridge` answered `initialize` as `openmarket` 0.478.0; `tools/list` returned 452 tools including `doc_patch`; `tools/call watch_list` returned `maint-1030`. `watch_show` takes `id_or_slug` (or `group`), not `id`: `{"id":…}` is refused `invalid_arguments` ("pass exactly one of `id_or_slug` … or `group`"). Evidence: `http://127.0.0.1:8098/verify-om-maint-20261030/r1/` (`cli/32-mcp.jsonl`).*
*Re-driven 2026-10-30 (nightly, smoke depth), tree `3cb50a821` (origin/main, v0.478.0), lane on 18163. `mcp serve --stdio --no-fire-bridge` answered `initialize` as `openmarket` 0.478.0. `tools/list` returned **452** tools, one more than before: the new `doc_patch` (#2191). `backtest_spec` was listed. `tools/call watch_list` returned `probe-1030`. `watch_show` with an unknown id returned `isError:true`, and its `structuredContent.data` held only `error: watch_not_found`, `message` and `hint`. The typed `kind` from #1702 is deliberately kept off the MCP payload, so do not assert on it. Loopback HTTP and the capital gate were not re-driven. Evidence is local only (the `8098` renderer did not answer): `artifacts/vom-nightly-20261030/r1/`.*

*Re-driven 2026-10-29 (scheduled maintenance, smoke depth), tree `7ec575e55` (origin/main, v0.467.0 plus #2194), fresh lane on 18161. `mcp serve --stdio --no-fire-bridge` answered `initialize` as `openmarket` 0.467.0. `tools/list` returned 451 tools, and `tools/call watch_list` returned the lane's `lane-probe`. Loopback HTTP was not driven. Evidence: `http://127.0.0.1:8098/verify-om-maint-20261029/r1/`.*

*Re-driven 2026-10-29 (nightly, smoke depth), tree `32ca0d6c7` (origin/main, v0.467.0), lane on 18103: `mcp serve --stdio --no-fire-bridge` answered `initialize` as `openmarket` 0.467.0 with 451 tools and no banner leak. `watch_list` returned the lane's watches, and `order_place` gave `capital_yolo_harness` under this bypass-mode driver. The new registry action `sidebar_layout` is **not** an MCP tool (`Tool sidebar_layout not found`), as its terminal-chat-only scope says. Loopback HTTP was not re-driven. Evidence: `http://127.0.0.1:8098/vom-nightly-20261029/r1/`.*

*Re-driven 2026-10-28 (scheduled maintenance, smoke depth), tree `186030b63` (origin/main): `mcp serve --stdio --no-fire-bridge` answered `initialize` as `openmarket` 0.466.0 and `tools/list` with 451 tools. Loopback HTTP and tool calls were not re-driven. Steps not named here keep the record below. Evidence: `http://127.0.0.1:8098/verify-om-maint-20261028/r1/`.*

*Verified: 2026-10-28, tree `a8fa10974` (origin/main, v0.466.0), lane on 18103. Over stdio, `mcp serve --stdio --no-fire-bridge` answered `initialize` as `openmarket` 0.466.0 with no stdout leak. `tools/list` returned 451 tools, `watch_list` read with no error, and `order_place` (Hyperliquid, quote 10) was refused with `capital_yolo_harness`: this nightly runs under bypass mode. Also over stdio: `watchlist_list` refused `missing_api_key`, `nervous_status` read, and `markets` with `exchanges:["LIGHTER"]` refused `invalid_arguments` (not a valid `exchange_id`). Over loopback HTTP on 18125: `initialize`, then `notifications/initialized` (202) and 441 tools. **The responses were plain `application/json`, not SSE frames.** The memory round trip ran (save → search → CLI `memory list` → forget → empty list), `watching_overview` read, `watch_feedback` refused `watch_feedback_not_openfeed`, `GET /mcp` returned 405 and other paths 404. Not driven: `--catalog operator`, `--session merged`, `om mcp arm`, the fire bridge, non-loopback badge auth. Previous stamp `8fe6a8432` is an ancestor (10 commits).*

*Second-pass record: 2026-10-27, tree `8fe6a8432`, lane on 18143.* Hosted MCP over loopback HTTP was driven as above. The stdio handshake was re-driven (`openmarket` 0.466.0, 451 tools). Evidence: `http://127.0.0.1:8098/verify-om-maint-20261027/r1/` (`pending-rows.txt`).

An MCP client (Claude Desktop, Cursor, a coding agent) launches `om mcp serve
--stdio` and gets the same registered actions the CLI and chat use, under the
same schemas. Reads run directly. A call that moves capital is refused unless
the operator armed an approval window out of band, so a client that cannot ask
mid-call never places an order on its own.

## Sub-features

- `mcp-handshake`: `initialize` names the server and version. Since #2719 `serverInfo` also carries `websiteUrl` `https://openmarket.xyz` and `icons` (one 128x128 `image/png` data URL, the mascot) on `om mcp serve` (stdio and http) and the research server; the hosted service also answers `GET /favicon.ico` with the PNG and no key (source).
- `mcp-catalog`: `tools/list` returns the registered actions (the full catalog
  by default, rooms tools included).
- `mcp-read`: a read action such as `watch_list` runs and returns JSON text.
- `mcp-capital-gate`: a capital action returns `capital_not_armed`, with a hint
  naming `om mcp arm` and the session pid, before the handler can reach a venue.
  The gate's order: an off-box session, then `capital_yolo_harness` (an
  auto-approve ancestor), then `capital_no_session` (no server process an arm
  can name: every loopback `--http` session), then `capital_not_armed`.
- `mcp-research-catalog` (#2675, added 2026-11-24): `om mcp serve --stdio --catalog research`
  serves the research catalog's 26 tools over stdio, with no fire bridge. It
  refuses `--face lean` and `--session` with `catalog_operator_only`, exit 2.
  [mcp-research-endpoint.md](mcp-research-endpoint.md) holds its tools, pins and
  the inbox gate. `--catalog full` (the default) and `--catalog operator` are
  the other values.
- `mcp-lean-face` (#2502, added 2026-11-17; #2562 adds the direct reads,
  live 2026-11-19): `om mcp serve --stdio --face lean` lists 8 tools instead of
  the whole catalog: the four doors below plus `watch_list`,
  `watching_overview`, `watch_show` and `memory_search`, each called by its own
  name as the full face lists it. `find` with no arguments counts
  the tools per category (`{categories, total}`); `find {query}` ranks matches
  `{name, category, summary, kind}`, `kind` being `read` or `change`; `describe
  {name}` answers one tool's description and input schema; `read {name, args}`
  runs a read and `change {name, args}` runs anything else through the same
  gates as a call by name. The `initialize` instructions open `` `find` searches
  every OpenMarket tool this server serves, ... `` and add `Also listed, called
  by their own name: ...` with the four reads, naming only tools the server serves
  (a badge-only session lists the four doors alone, source only). The default face is still `full`. `--face` is
  stdio-only: `--http ... --face lean` exits 2 `face_stdio_only`, and a bad value
  exits 2 `invalid_face: --face takes 'full' or 'lean', got '<x>'`.
- `mcp-stdio-answers` (#2502, source only): every stdio answer is at most 40,000
  characters, compact JSON; a longer one is cut and ends with a line naming a
  narrower call. `watch_list`, `watching_overview`, `watch_history` and
  `usage_llm` answer tab-separated text rows on stdio, first line `<tool>: rows
  1 to N of M, worst first` (an empty home: `watch_list: 0 rows`). Since #2794
  and #2802 the first line ends with the daemon's clock, `…, worst first,
  times UTC+08:00, now 12-01 03:20`, and every fire time carries its age
  (`12-01 03:20 (now)`, `12-01 03:20 (8m ago)`) (live 2026-12-01); a time
  more than about six months away carries its year (source). A broken watch's row adds ` · broken since
  <time> (<age>)` unless its state already says that time (#2805, source; the
  lane's model-less break did not show it).
- `mcp-row-answers` (#2737, #2742, live 2026-11-27): `watch_show` answers rows too: `watch_show: sources 1 to N of N` (with the clock since #2802), then `watch:`, `label:`, `state:`, `enabled:`, `last fire:`, a tally `sources: 1 (1 working)` (live 2026-12-01; `, N never fired` when one has not fired), a `source  kind  role  state  last fire  id` table, and the card's own lines after `card:`; a folder is one row per watch, worst first. `raw: true` answers the JSON. `watch_list` and `watching_overview` print one state per watch and open with `watches: N (<n> working, <n> broken)`; the overview files each attention line under its row's status (`broken watches`, `watches that need you`, `paused watches`, `watches that run elsewhere`) with the row's fix, and says `paper desks: N, not listed by watch_list` when it counts paper desks (that line is source only). `watch_record_show` takes `ref` (driven: `watch_not_published` on an unshared watch).
- `lean-find-ranking`: the lean face's `find` ranks with its own code (`mcp/lean-face.ts`). #2737's `watch_list`-first ranking and #2742's `command` on a terminal row changed the hosted assistant catalog only. On 2026-11-27 lean `find {query:"list my watches"}` listed `watch_window_list`, `watch_share`, `watch_archive`, then `watch_list`, and `delete a watch` listed no `watch_remove`.
- `mcp-kit-next-steps` (#2693, live 2026-11-25): over MCP the watch kit never names `watch_compose`, which MCP does not list; a request in words leads to `watch_create`, a URL alone hands the page to the person (`door.handoff`), and every local MCP answer drops a next step naming a tool that server does not list, without promoting another to lead. Since #2693 `om mcp serve --http` (its badge sessions and the research catalog too) answers in the same compact form and cuts at 40,000 characters (source).
- `service-status-summary` (#2693, live 2026-11-25): `service_status` counts push streams instead of listing them: `subscription_summary` with streams per adapter, their connection states, up to five unhealthy streams by name, and warnings grouped by kind (evicted, reconnecting, error, parked, silent) with three examples each. `om service status --format json` keeps `subscriptions` and `subscription_warnings` and adds the same summary. A lane with no market watch has no streams, so the key is absent: create a price condition watch first.
- `mcp-arm-session` (#2478, #2515, added 2026-11-17): an `om mcp arm` opens only
  the stdio MCP session it names. `om mcp arm --session <pid>` takes the pid
  the refused call named; a bare `om mcp arm` arms the one session in its own
  shell's process tree. `om mcp arms` lists each arm's session (`Not armed.`
  when none), `om mcp disarm` closes it (`No live capital approval to
  revoke.`).
- `mcp-validation`: invalid arguments come back as one compact `invalid_arguments`
  line (`Schema validation failed: <path>: <msg>`), not the SDK's verbose error.
- `mcp-version-warning` (PR #2231, on main since `3498391e7`; not re-driven on main): when the servant's om version and the daemon's `/healthz` version differ, the fire bridge sends one `notifications/message` (`logger` `openmarket.servant`, `level` `warning`) per daemon version and writes the same line to stderr. Older servant: `om MCP servant 0.478.0 is older than the daemon 0.480.2. Restart this Claude Code session to upgrade.` Older daemon: `Daemon 0.478.0 is older than this MCP servant 0.480.2. Restart it to catch up.` The servant never exits on its own.
- Hosted MCP over loopback HTTP (`om mcp serve --http 127.0.0.1:<port>`): the same capability layer on `POST /mcp`, unauthenticated on loopback unless `OM_LOOPBACK_AUTH=1`.
- `badge-covered-knock` (#2441, v0.494.0): a badge's `session_grants` lists the rights in force now and its `doors` are `{transport, posting_policy, post_mode}`; `post_mode` is `granted` (per-room grants) or `everywhere` (the operator's post dial). `room_grant_request` answers an entry the badge already holds as `covered` and raises no card for it; when every entry is covered no request opens.
- `mcp-operator-voice` (PR #2250, on main since `6b8a48c05`, v0.487.0): with `om config set mcp.operator_voice on` (default off) and a stored `om persona`, a badge session's `initialize` instructions end with `Operator's voice (room_draft_stage and room_post_as_operator text only; never room_post or replies to the operator):` and the persona digest. `session_grants` returns `operatorVoice`, `config_show` returns `mcp_operator_voice`, and `om persona show` ends with an `MCP clients:` row. No agent or MCP tool sets the key.
- `refusal-bounds` (#2950, #2951, on main since `7c76c27440`): a refusal stops suggesting past a bound. An enum value of 64 characters or fewer gets a `Did you mean` list; a longer one gets the same refusal with none. An unknown-key refusal (indicator settings) suggests for its first 16 keys and names the rest bare. A chart write's `narration` and a drawing's `text` carry `maxLength: 2000` in `tools/list`, and a longer one is refused `narration is at most 2,000 characters; shorten it` (or `text is …`) before any chart call.

- `serve-until` (#3030, live 2026-12-23): `om mcp serve --stdio --until <ISO>` gives the session a window end. `watch_backfill` then refuses `backfill_past_window_end`, estimates included and before it looks at the watch:
  - no `until`: `This session's window ends at <ISO>; a backfill without until reads past it.`;
  - a later one: `…; until <ISO> is later.`;
  - `unread: true`: `…; unread takes no until.` with the hint `Backfill with from/until instead. …`.
  - a replay with a lookback (live 2026-12-28): `…; replay takes no until.`, hint `Backfill with from/until instead. Pass until at or before <ISO>`.
  An `until` inside the window passes the check. `--until yesterday` exits 2 `invalid_until`; with `--http` it exits 2 `until_stdio_only: --until is stdio-only.`
- `mcp-socket-refused` (live 2026-12-28): `watch_create`, `watch_source_add`, `watch_import` and `watch_edit` refuse a WebSocket source that names a site key, sits on a private network or uses `ws:`. `watch_import` answers `mcp_socket_refused`, `watch_import: a WebSocket that takes a key or sits on a private network is added only on this machine.`, hint `Add it in om chat, or read it at a terminal with om watch <address>.` `watch_create` checks its schema first, so a malformed source there never reaches this refusal. The edit form is source only (`mcp/server-core.ts`, `mcpSocketRefusal`).
- `mcp-memory-versions` (live 2026-12-28): `memory_save` takes an `expires` date and refuses a bad one with `memory_invalid_expires`; `memory_get` returns the `previous` versions of a note. Send the calls one at a time: a read sent beside its own save answers `memory_not_found`.
- `vendor-unreachable` (#3030, live 2026-12-23): start the servant with `OM_SYNOPTIC_API_KEY=test OM_SYNOPTIC_REST_BASE_URL=http://127.0.0.1:1`; `news_catalog {"provider":"synoptic"}` answers `news_vendor_unreachable`, `The news vendor synoptic could not be reached.`, hint `Retry in a minute.` The default vendor answers a guest `guest_not_allowed` first.
- `feed-watch-id` (#3030): an owned feed's row in `news_overview` carries `watchId` beside `watchLinked` (live 2026-12-23 for inbound feeds; `news_catalog` and `watching_overview` are source only).

## How to get to it (user POV)

- `om setup claude-desktop` or `om setup cursor-mcp` writes a client config that
  launches `om mcp serve --stdio --face lean` (#2502); Claude Code keeps the full
  face. Both write the real client file under `$HOME` unless `--config-path
  <file>` is given, and `om connect` has no such override, so neither belongs
  on a lane without a scratch `HOME`. The dashboard's `/connections` page offers
  the same through its `Coding agents` rows.
- Or run `om mcp serve --stdio` by hand and speak newline-delimited JSON-RPC.

## Driving it with control-om

Preconditions: a lane the run started, so the stdio server opens the lane's
home rather than the operator's.

- **Spawn through the wrapper.** `control-om om -- mcp serve --stdio
  --no-fire-bridge` keeps `OM_HOME` and `OM_BIND` on the lane. Write one JSON
  object per line to stdin and read one per line from stdout. Any non-JSON line
  on stdout is a banner leak and a finding.
- **Sequence.** Send `initialize` (`protocolVersion`, empty `capabilities`,
  `clientInfo`), then the notification `notifications/initialized`, then
  `tools/list`. Assert the server name `openmarket`, the lane's version, and
  that the tool names include `watch_list`.
- **A read.** `tools/call` with `{"name":"watch_list","arguments":{}}`. Expect
  no `isError` and the lane's watches in `content[0].text`.
- **The capital gate, without spending anything.** `tools/call` `order_place`
  with **valid** arguments:
  `{"venue":"hyperliquid","asset":"BTC","side":"buy","order_type":"market","size":{"mode":"quote","value":10}}`.
  Expect `isError` and a payload whose `error` is `capital_not_armed`, whose
  message says the call moves capital (family `order`), and whose hint names
  `om mcp arm`. The lane has no venue paired, so nothing could be placed anyway.
  A driver launched with an auto-approve flag gets `capital_yolo_harness`
  instead (see Gotchas).
- **Proof.** Keep the transcript of the four responses. A tiny Bun script that
  spawns the wrapper and matches responses by `id` is enough; the shape to copy
  is `packages/cli/test/mcp-inspector-smoke.test.ts` in the product repo.
- **`file_create` over stdio (added 2026-10-31).** `tools/call` `file_create`
  with `{"content":"# probe\n","filename":"vom-probe"}` answers
  `{path, bytes, format:"md", destination:"scratch"}`, the path under the
  lane home's `accounts/guest/documents/`; the same call again takes
  `vom-probe (2).md`; a filename with a separator is refused `invalid_filename`.
  Keep `destination:"downloads"` out of a stdio drive: it answered nothing in
  120 s and the server answered nothing after it either. A driver's
  `proc.kill()` on the wrapper's pid leaves the `exec`'d `bun … mcp serve
  --stdio` child alive with PPID 1 when a call is wedged (it exits on stdin
  EOF only while it is reading); find it by its cwd and kill that pid.
- **`channel_default_set` over stdio (added 2026-10-31).** `{"name":"nope"}`
  on a home with no channels is `isError` with `error: channel_not_found`,
  `details.channels: []`; the happy path needs a paired channel.

### The lean face and the session-bound arm (added 2026-11-17, #2502, #2478, #2515)

- **Lean.** Spawn `control-om om -- mcp serve --stdio --no-fire-bridge --face lean` and run the same handshake. `tools/list` names 8 tools: the doors `find`, `describe`, `read` and `change`, plus `watch_list`, `watching_overview`, `watch_show` and `memory_search` called by name (driven 2026-12-13). Then:
  - `find {}` → `{"categories":[{"category":"agents","count":19},...,{"category":"watch","count":75},{"category":"wrun","count":5}],"total":505}` on 2026-12-13. The total follows the full face's count, so assert the shape.
  - `find {"query":"watch list"}` → `watch_window_list`, `watch_share`, `watch_list` first (`watch_list` third, re-driven 2026-12-13).
  - `describe {"name":"watch_list"}` → `{name, kind:"read", description, ...}`.
  - `read {"name":"watch_list","args":{}}` → text, not JSON: `watch_list: rows 1 to 2 of 2, worst first`, `watches: 2 (2 broken)`, then a tab-separated header `slug label state kinds last fire group why fix` and one row per watch.
  - `read {"name":"order_place","args":{}}` → `not_a_read` (`` `order_place` is a change, and `read` runs reads only. ``, hint ``Ask for it with `change`.``).
  - `read {"name":"nope"}` → `unknown_tool`, hint ``Search with `find`.``; `find {"query":"x","bad":1}` → `invalid_input` (``arguments: Unrecognized key: "bad". `find` takes `query`, `category`.``).
  - `change {"name":"order_place","args":<the valid arguments above>}` → the capital gate's code, exactly as a call by name. `change {"name":"watch_mute","args":{"id_or_slug":"<slug>","for":"1h"}}` runs with no card and answers `muted_until`. Arguments a tool refuses come back as that tool's `invalid_arguments`, naming the keys it takes.
- **Loopback HTTP.** `order_place` over `mcp serve --http 127.0.0.1:<port>` is `isError` with `capital_no_session`: `order_place moves capital, and this MCP session has no server process an arm can name`, hint ``Make the call from a local stdio MCP session. Ask the user to run `om order place` in a terminal on this machine.`` HTTP answers keep indented JSON; stdio's are compact.
- **The arm verbs.** `control-om om -- mcp arms` prints `Not armed.`; `mcp disarm` prints `No live capital approval to revoke.` From the run's own shell every `mcp arm` form exits 2 `this shell runs under --permission-mode bypassPermissions, so an arm typed here proves no human's approval` / ``Run `om mcp arm` in your own terminal.`` From a private tmux (no auto-approve ancestor): `mcp arm --session 999999` and `--session abc` exit 2 `--session <x> is not a running stdio MCP server` / `Use the pid the refused capital call named.`; a bare `mcp arm` exits 2 `no MCP session runs in this shell's process tree` / `Pass --session <pid> with the pid the refused capital call named.` Do not arm a session successfully from an agent's tmux: the arm is the owner's keystroke.

### Badge ticket reads over stdio (added 2026-11-09, #2411)

A locally minted badge reaches the grant check with no rooms account, because the gate answers before any network call.

```bash
control-om om -- agent credentials create vom-badge --format json   # the result's `secret` is shown once
OM_AGENT_SECRET=<secret> control-om om -- mcp serve --stdio --no-fire-bridge
```

Keep the secret in a shell variable and out of the artifact directory: the create result holds it in clear, and `evidence publish` copies the directory wholesale.

- `initialize` carries the badge brief; its ticket line reads `Tickets (Projects): todo_get, todo_list and todo_similar ride READ on the ticket's SPACE`, and since #2421 goes on: `todo_create, todo_update and todo_comment ride contribute on the ticket's SPACE (name the ticket by its om://todo link, or spaceId and number; a create passes spaceId and a room it reads), or post on the ticket's channel`.
- `tools/list` is the badge catalog: **57** tools, no `watch_list`.
- `tools/call` `todo_list {"spaceId":"vom-space"}` and `todo_similar {"spaceId":"vom-space","title":"x"}` are each `isError` with `read_not_granted`, message `no active read grant for space "vom-space"`, hint `Request access with room_grant_request (resources: [{kind: "space", resource: "vom-space"}])`. Room grants alone no longer list a server's tickets.
- Without a badge the same two calls answer `not_badge_bound`.
- Covered knocks (#2441, live 2026-11-11). `session_grants {}` on a fresh badge reads `grants: []` and `doors: {transport: "stdio", posting_policy: "block", post_mode: "granted"}`. Grant a room out of band with `control-om om -- agent grants add <badge> room:vom-room`, then call `room_grant_request {"resources":[{"kind":"room","resource":"vom-room","capability":"read"}],"reason":"probe"}`: it answers at once with `status: "covered"`, `requestId: null`, `waitedMs: 0`, `covered: [{kind, resource, capability: "read", via: "grant"}]` and instructions that open `Already covered, so not asked: read on room vom-room (your grant). No request was opened and no consent card was raised.` `om approvals list` then reads `No pending approvals.` The same knock without the grant opens a `pending` request (`apr_…`) that `om approvals list` shows as kind `grant`; it waits `waitMs` (default 50 s). The capability key is `capability`, one per entry; a `capabilities` array is ignored and the entry reads as `read`. A `post` knock on a badge whose posting policy is `block` is `posting_policy_blocked` and raises no card. Not driven: `via` the operator's post dial (`post_mode: "everywhere"`), which needs a rooms account and its deputy view.
- Ticket writes (#2421, live 2026-11-09): `todo_update {"ref":"t1","status":"done"}` and `todo_update {"ref":"om://todo/vom-space/3","status":"done"}` are each `isError` with `room_required`, message `ticket writes name the ticket's home channel, or its server with contribute there`, hint `Pass room, the roomId todo_get shows; or name the ticket by its om://todo link with contribute on its server.` A badge with contribute on the ticket's server would write without post rights in the channel; that needs a granted space and a relay, and is not driven. `todo_comment` takes `body`, not `text` (`invalid_arguments` otherwise).
- A granted space then reaches the relay, and needs a real account or a stub through `OM_ROOM_CHAT_API_URL`; a badge session rejects a `url`/`apiUrl` input (`badge_url_override_rejected`). `todo_get` on a ticket in a server the badge does not read answers `todo_not_found`. Neither branch is driven here.

### Hosted MCP over loopback HTTP (added 2026-10-27)

```bash
nohup control-om om -- mcp serve --http 127.0.0.1:<agent-port> > .control-om/mcp-http-<port>.log 2>&1 &
curl -s -X POST http://127.0.0.1:<port>/mcp -H 'content-type: application/json' \
  -H 'accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"t","version":"0"}}}'
```

On 2026-10-27 the responses were SSE-framed (`data: {...}`). On 2026-10-28 the same request with the same `accept` header got `Content-Type: application/json` and a bare JSON body, with `src/mcp` unchanged in between. A driver should strip an optional leading `data: ` and parse either form. In this pass no `mcp-session-id` header came back, and calls worked without one.

- `initialize` returned `serverInfo` `openmarket` 0.466.0, `notifications/initialized` answered 202, and `tools/list` returned **441** tools. That is fewer than stdio's 451 on the same lane; the difference was not traced.
- `GET /mcp` answered 405, and any other path answered 404.
- **Memory round trip** (the actions are MCP-only apart from `om memory list`):
  - `memory_save` with `{"slug":"preference-maint-probe","type":"preference","description":"...","body":"..."}` returned the record. `description` is required: without it the call fails schema validation.
  - `memory_search` found it, and `om memory list --format json` listed it.
  - Since #2794 any word of the query matches a memory's slug, type,
    description or body, and each hit names where: `matches: ["slug:
    preference-zephyr-desk", "type: preference"]`, `["description: Morning desk
    at seven"]` for `seven nothingword`, or the body line itself. It lists at
    most 20, the whole-phrase match first (live 2026-12-01). A slug that does
    not start with its type (`zephyr-desk-habit` as a `preference`) fails
    schema validation with `Use a stable slug like user,
    preference-risk-off-expression, …`.
  - `memory_forget` returned `forgotten: true` with no approval card, and the list was empty again.
  - The slug prefix must match the type: `type:"user"` requires slug `user`, otherwise the call fails with `memory_invalid_slug`.
- `watching_overview` returned the daemon and watches block. `watch_feedback` with `{"id_or_slug":"<timer watch>","signal":"more"}` (`signal` is `more`, `less` or `clear`) refused with `watch_feedback_not_openfeed`.
- Account-only tools refuse before any request. `watchlist_list` gives `missing_api_key` ("guest keys have no workspaces"). An `exchange_id` outside the domain (35 values then, 38 at v0.491.0) is refused at schema validation even when `om exchanges` lists it (see [market data](./market-data-reads.md)).

**Teardown trap:** killing the backgrounded `control-om om --` pid leaves its `bun packages/cli/src/bootstrap.ts mcp serve --http …` child running with PPID 1, still holding the port. Check `lsof -nP -iTCP:<port> -sTCP:LISTEN` and kill that child by pid.

### Stale-version warning over stdio (added 2026-10-31, PR #2231, on main since `3498391e7`)

Needs a servant and a daemon on different om versions. The cheapest pair is a branch build of the servant against the installed daemon on another version; the servant only reads `/healthz` and `/events/v1`, so pointing it at the operator's daemon on `31337` is read-only. A `--session merged` servant needs the badge from a live servant's environment (`ps -E -o command= -p <servant pid> | tr ' ' '\n' | grep '^OM_AGENT_SECRET='`), passed through `env`, never printed.

```bash
( printf '%s\n' '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2024-11-05","capabilities":{},"clientInfo":{"name":"driver","version":"0"}}}' '{"jsonrpc":"2.0","method":"notifications/initialized"}'; sleep 20 ) \
  | env "$SECRET_KV" packages/cli/dist/om mcp serve --stdio --session merged > out.jsonl 2> err.log
grep notifications/message out.jsonl
```

Driven 2026-10-30: a 0.480.2 branch servant against the 0.478.0 daemon answered `initialize` and, within the 20 s window, emitted exactly one `{"method":"notifications/message","params":{"level":"warning","logger":"openmarket.servant","data":"Daemon 0.478.0 is older than this MCP servant 0.480.2. Restart it to catch up."}}` with the same text on stderr. Equal versions emit nothing (driven with the installed servant and daemon both on 0.478.0). The servant-older wording is pinned by `packages/cli/test/mcp-sse-bridge.test.ts` and was not driven live.

### Operator voice in the badge brief (added 2026-11-02, PR #2250, on main since `6b8a48c05`)

Needs a badge session (`--session merged` or a badge stdio servant) against a home with a stored persona. On a lane, store one with `control-om om -- persona set "voice: terse"` and flip the key with `control-om om -- config set mcp.operator_voice on`; the operator's own home works read-only for the off state.

- **Off (default).** `initialize` instructions carry no `Operator's voice` line; `tools/call session_grants` text payload has `"operatorVoice": "off"`; `om config show --format json` has `"mcp_operator_voice": "off"`; `om persona show` ends `MCP clients: off (om config set mcp.operator_voice on)`.
- **On.** The instructions' last two lines are the scope line and the stored digest; `session_grants` gives `"on"`; `om persona show` ends `MCP clients: write as you (om config set mcp.operator_voice off)`. On with no stored persona: no block, and `om persona show` says `nothing sent until a persona is stored`.
- **On a guest lane, no badge (driven 2026-11-03 at `777ee7f21`).** With a stored persona and the key `on`: `config_show` → `"mcp_operator_voice": "on"`; `persona_show` (listed over MCP since #2256) → `"mcpOperatorVoice": "on"`; `session_grants` → `isError` `not_badge_bound` (the session presents no agent badge), so the brief itself cannot be read there. The CLI's `om persona show --json` spells the same fact as a boolean, `"mcpOperatorVoice": true`. The badge brief was not re-driven on main.
- **Reading the result.** `session_grants`' `structuredContent` wraps the payload under `data`; parse `content[0].text` for the field.
- Driven 2026-11-02 on the branch (`d779717eb`..`0775fc2da`, source `bun packages/cli/src/main.ts`) against the operator's home and badge from `~/.claude.json` (`mcpServers.openmarket.env`, never printed): off brief byte-identical to the installed 0.480.3 (3661 chars), on brief 6440 chars ending with the dboon333 digest, `session_grants` `operatorVoice: "off"`, `config_show` `mcp_operator_voice: "off"`. The switch was flipped on and back to an explicit `off` for the on-state check. Evidence (local): `~/dev-notes-artifacts/om-mcp-operator-voice/run-artifacts/instructions-*.txt`, `handshake.ts`, `session-grants-call.ts`. Not driven: a live client writing a draft in the voice.

### A badge posts after one room yes (added 2026-12-04, on main since `53906a1af8`, #2944)

It needs no account, no relay and no lane daemon. Build a rig in a scratch
directory (a kept copy from 2026-12-04 is at
`~/dev-notes-artifacts/om-room-grants-rework/rig/`; point its paths at your
worktree and at free agent ports):

- `env.sh`: a scratch `OM_HOME`, a fake JWT as `OM_API_KEY`, a dead
  `OM_AUTH_BASE_URL`, `OM_BIND` on a dead address and
  `OM_ROOMS_WS_URL=ws://127.0.0.1:<port>/ws/rooms`. Also export
  `OM_NO_AGENT_WIRING=1`, so nothing writes a client config.
- `fake-relay.ts`: a Bun websocket that answers AUTHENTICATE, JOIN and POST
  and logs each frame. It imports the frame types from the worktree's
  `packages/rooms-client/src/types`.
- `om.sh`: the worktree's `bootstrap.internal.ts` with stdin closed.
- `stdio.py <create.json> '<[[tool, args], …]>' [--instructions]`: one
  `om mcp serve --stdio --no-fire-bridge` session with the badge secret in
  `OM_AGENT_SECRET`.

Make a badge with `om agent credentials create <name> --format json`. The
secret is in `.secret` and is printed once.

- Brief: the session instructions read `Speaking: post first.`, and
  `session_grants` on a fresh badge gives
  `doors: {transport: "stdio", posting_policy: "allow", post_mode: "granted"}`.
- One yes:
  - `room_post` before any grant is `read_not_granted`.
  - A `room_grant_request` for `{kind: "room", resource}` with no
    capability does not answer while the ask is open (no reply in 40 s),
    but it files the ask.
  - `agent grants requests --format text` shows
    `asks: [read] [post] [contribute] room:<id>`. `approvals list` shows
    `<apr_…>  grant  <now + 7 days>  <badge> asks: read and post #<id>`.
  - `agent grants approve <apr_…>` writes a grant with `canPost: true` and
    `canContribute: true`. With the fake relay, its JSON also carries
    `expansionErrors: ["room directory unavailable, resources kept verbatim: Malformed directory page"]`.
  - `session_grants` then lists `["read","post","contribute"]`, and
    `room_post` answers `{seq, room, postedAs: "<badge>"}`. The relay log
    holds AUTHENTICATE, JOIN and POST frames.
- Block list:
  - `agent policy set <badge> --block-post <room>` adds
    `never posts in: <room>` to `agent policy show --format text`, and it
    stamps `decided:`.
  - `room_post` is then `post_blocked_by_operator`. Its hint says to stage a
    draft with `room_draft_stage` and names
    `om agent policy set <badge> --unblock-post <room>`.
  - `room_draft_stage` still stages, and the draft shows in `approvals list`
    as a `draft` row. The relay sees nothing.
- A badge from before: seed its deputy block with `postMode: "granted"`,
  `postingPolicy: "draft"` and no `postingDecidedAt`.
  - The brief carries a
    `Send mode. draft: room_post stages its text in the operator's composer; nothing reaches the room.`
    row ahead of `Speaking:`.
  - `room_post` answers
    `{posted: false, degraded: "draft", draftId, reason: "posting_policy_draft", instructions}`.
  - `fileAgentPostingProposal(db, id)` files one ask and returns null on the
    next call. The ask reads `asks: [post] deputy:posting`, with the reason
    `Today its posts are drafted or refused. Also adds topics and docs. You can block rooms later.`
    `approvals list` reads `<badge> asks: post on its own`.
  - Approving it makes `policy show` read `post: everywhere`,
    `contribute: everywhere` and `posting policy: allow`.
  - **A whole-room yes also lifts the draft.** Approving a
    `room_grant_request` for such a badge turns `posting policy` from
    `draft` to `allow`, and `post` stays `granted`. A badge whose send mode
    the operator set by hand keeps it.
- A real agent: `claude -p "Tell room <id> that the build is green."
  --mcp-config <file> --strict-mcp-config` with that badge called `room_post`
  once and staged no draft (2026-12-04, branch only).

Driven on main 2026-12-06 at `9a12056d0c` (v0.509.0+internal): every bullet
above except the real agent. First driven 2026-12-04 on the branch
`daryl/open-badge-posting`. Not driven: a post to the real relay, a block on
a space, the post block on `room_message_edit` and `room_message_delete`,
mirror coverage (`post_mode: "everywhere"` through a rooms account), and the
`om connect` and `om init` path that files the posting ask
(`Posting proposal filed: om agent grants approve <id> lets this badge post on its own.`),
which would rewrite client configs.

**Refusal bounds (#2950, #2951; driven 2026-12-07).** In one stdio session:

1. `tools/call` `markets` `{"exchanges":["BINANCE_FUT"]}`: `invalid_arguments`, `"BINANCE_FUT" is not a valid exchange_id. Did you mean BINANCE_FUTURES, BINANCE? Call the enum tool with domain exchange_id.` The matcher is prefix and containment, so use a prefix, not a typo.
2. The same with `"A"` repeated 70 times: the same sentence with no `Did you mean`.
3. `tools/list`: `chart_view` shows `narration` as `{"type":"string","maxLength":2000}`. `chart_drawing_add`'s `narration` and `text` carry the same bound (read on the hosted rig 2026-12-07, not on stdio).
4. `chart_view` with a 2,001-character `narration`: `invalid_arguments`, issue `narration: narration is at most 2,000 characters; shorten it`. `chart_drawing_add` with a 2,001-character `text`: `text is at most 2,000 characters; shorten it`. No workspace is needed: the schema refuses first.
5. CLI: `control-om om -- chart view --start 1700000000 --end 1700086400 --narration <2,001 chars>` exits 2 with `{"error":"invalid_options","message":"Input validation failed: narration: narration is at most 2,000 characters; shorten it"}`. With exactly 2,000 characters it passes the check and stops at `no_active_workspace`.

## Gotchas

- **`om markets --exchange` does not show the enum suggestion.** The CLI sends the value to the Data API and exits 2 with `OpenMarket API error Bad Request: … parsing list "exchange": "<value>" is not a valid value` (driven 2026-12-07). Drive the did-you-mean bound over MCP, where the action's schema runs.
- **Invalid arguments never reach the gate.** `order_place` with a flat `size`
  or a `coin` field returns `invalid_arguments` (`asset: ... expected string`,
  `size: ... expected object`). That is the validation rewriter answering, not the
  capital gate. Use the exact shape above, which the product's own
  `mcp-capital-gate.test.ts` uses.
- **The capital refusal depends on how the DRIVING session was launched.**
  The stdio server walks its parent process tree (`mcp/harness-sniff.ts`). If
  any ancestor carries an auto-approve flag (`--dangerously-skip-permissions`,
  `--permission-mode bypassPermissions`, `--yolo`, ...), `order_place` is
  refused with `capital_yolo_harness` ("No arm counts in this session")
  instead of `capital_not_armed`. An unattended or bypass-mode agent run lands
  on the first. Driven 2026-10-27 from a nightly session under
  `bypassPermissions`. Both are the capital gate refusing before any venue
  call, so either proves the no-spend claim. Assert `isError` and a `capital_`
  code, and record which one you got and why.
- The full face's tool count (505 on 2026-12-13) is the stdio catalog, which is
  not the registry count. Assert membership, not a number. The lean face is
  the exception: it lists exactly 8, and `find {}`'s `total` is the full count.
- **`harness-sniff` reads process command lines, not environment variables.**
  A session started by `claude -p ... --permission-mode bypassPermissions` is
  flagged through its ancestors; a tmux server (PPID 1) is not, which is why
  the `om mcp arm` refusals past the harness check need a private tmux.
- `--no-fire-bridge` keeps watch-fire log notifications off stdout, so the
  response stream stays request/response only. Drop it only when the bridge is
  under test.
- Never point a probe at the operator's daemon or a bare `om mcp serve`: it would
  open `~/.openmarket`.
