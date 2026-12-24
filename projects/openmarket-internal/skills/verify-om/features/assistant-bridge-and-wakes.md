# Assistant bridge: daemon tools, deposit and wakes through the hosted MCP

*Re-driven in part 2026-12-25 (nightly), tree `05f508633` (origin/main, v0.513.0+internal): lane on 18123 through `bootstrap.internal.ts`, a rooms-relay stand-in on 18144 and the product's own `forwardToDaemon` (the lighter rig, copied from the 2026-11-20 evidence). Driven: the first call let in, `find`, `describe`, four listed reads, `create_watch` refused with no source and with an http feed, a good `create_watch` to `daemon_asks_you` and the same card on a repeat, `deposit` and its dedupe, the call counts (`22 calls this week, 13 refused`). No drift. Not driven: anything after a yes, `block`, `rename` (see Gotchas). Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261225/r1/` (`cli/`).*

*Re-driven in part 2026-12-24 (nightly), tree `a7b07b678` (origin/main, v0.513.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`). CLI verbs only: `assistants` and its JSON on a fresh home, `off` and its row, `on` refused from an auto-approve harness (exit 2). No drift in those. From source: the answer budget's name, and a routine step answer now waits for 08:00. Not driven: the bridge, asks, wakes and deposits (they need the relay rig). Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261224/r1/` (not published to 8098) (`cli/30-*` to `cli/34-*`).*

*Re-driven 2026-12-10 (nightly) on merged main, tree `bec52bac16` (#2976 is `717ab6be3c`, v0.510.0+internal): the same rig shape (bare lane on 18165 through `bootstrap.internal.ts`, `OM_ROOMS_WS_URL` at the rooms-relay stand-in on 18164, a copy of the rig's `door.ts` pointed at this worktree). Five calls: `find` ok, `read watch_list` ok, `nope_tool`, `read order_place` and `Nope Tool!` each `tool_not_served`. Rows: `find||ok`, `read|watch_list|1|ok`, `nope_tool|||tool_not_served`, `read|||tool_not_served`, `unserved|||tool_not_served`. A tool name that fits `^[a-z][a-z0-9_]{0,63}$` is stored as sent; only another shape is stored as `unserved`. After four calls the list read `rig assistant  allowed  used just now, 4 calls this week, 2 refused`; JSON `calls_7d: 4`, `refused_7d: 2`. `om assistants revoke <id>` (no `--yes`; the flag is refused `unknown option`) answered `rig assistant removed. Its next call asks again.` and left 0 `assistant_calls` rows. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261210/r1/cli/27`–`31`.*

*Driven 2026-12-09 on PR #2976 (`daryl/assistant-call-ledger`, `a7073c1849`, not merged): every bridge call writes one `assistant_calls` row (tool, resolved action, page, outcome code, duration; never arguments), and `om assistants list` adds `N calls this week, M refused`. Rig with no hosted face, Mongo or real key: a lane on the internal entry (`OM_HOME=<home> OM_BIND=127.0.0.1:<lane> bun packages/cli/src/bootstrap.internal.ts run`, made-up `OM_API_KEY`, dead service URLs, `OM_ROOMS_WS_URL` at the rooms-relay stand-in from the 2026-11-20 rig), then a script calling the product's `forwardToDaemon(daemonToolCall(...))` over `RoomWsClient`. Seen: 5 calls gave 5 rows (find ok, read watch_list ok, three `tool_not_served`), the list read `rig assistant  allowed  used just now, 5 calls this week, 3 refused`, and a free-text tool name was stored as `unserved`. The lane keeps its db at `<home>/accounts/guest/om.sqlite`. A 2,400-call interleaved run against main showed no measurable latency difference (p50 3.53 vs 3.65 ms, p = 0.52). Evidence: `http://127.0.0.1:8098/hermes-gaps-20261209/r1/`; method `~/Documents/dev-notes/om-sdk-vs-hermes-v1/measurements.md`.*

*Re-checked 2026-11-27 (nightly), tree `68d49523c` (origin/main, v0.498.1+internal), guest lane on 18184 through `bootstrap.internal.ts`. #2737's `om assistants rename` from this auto-approve harness: `assistants rename nobody "New Name"` exits 2 `approval_denied` (`refusing to approve from an auto-approve harness (--permission-mode bypassPermissions)`) before it looks the assistant up; `om assistants` on the empty home still reads `… its first call asks here.` The rename receipt, the short ids and the inbox rename are source only (no assistant has called, and the harness refuses). Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261127/r1/` (`cli/guest-refusals.txt`).*

*Re-checked 2026-11-26 (nightly), tree `1c10d34a9` (origin/main, v0.498.1+internal), guest lane on 18184 through `bootstrap.internal.ts`. #2715 in part: `config get assistants.auto_allow` reads `unset (default: on)` with the description `Whether a new assistant gets in on its first call with a notice to you (on) or waits for your yes (off); a blocked one stays out`; `off` and `on` are stored and `bogus` is refused `assistants.auto_allow must be on or off.`; `assistants --help` lists `block <name...>`. `assistants on`, `block` and `allow` all refuse from this auto-approve harness, so their receipts and the `blocked` row are source only. Not driven: the first call admitted with its notice, which needs the hosted relay.*

*Re-checked 2026-11-25 (nightly), tree `d5ff40419` (origin/main, v0.497.0+internal), guest lane on 18188 through `bootstrap.internal.ts`. #2673 live: on a home that never ran `om assistants on` or `off`, `om assistants` prints only `No assistant has asked yet. Connect one to OpenMarket's MCP server and its first call asks here.` with no off row, and `--format json` is `{"assistants":[]}` with no on/off key. `assistants off` prints ``Assistants are off. Calls from assistants are refused until `om assistants on`.`` and the off row returns. `assistants on` from this agent session was refused `om: refusing to approve from an auto-approve harness (--permission-mode bypassPermissions)`. Not re-driven: the bridge, cards and wakes (they need a relay and the hosted service). (`cli/assistants.txt`.) Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261125/r1/`*

*Re-checked 2026-11-22 (nightly), tree `01482928a5` (origin/main, v0.496.0+internal), guest lane on 18188 through `bootstrap.internal.ts`. `assistants --format json` answered `{"assistants": []}` on a lane no assistant has called. Two lines corrected from source: the first call answers `daemon_asks_you` at once, and `build:chart-mcp` lives in `packages/om-internal`. Not re-driven: the bridge, cards, wakes, the answer budget (they need a relay and the hosted service). (`cli/40-assistants.out`.) Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261122/r1/`*

*Verified: 2026-11-20, merged main `2d01b6b5d4` (#2612, #2628, #2642), real relay `9199a77`. Two slices drove the bridge on main for the first time: an MCP client with a made-up key, the hosted om face run from source, a rooms relay stand-in, and a lane daemon on `bootstrap.internal.ts` signed in to the made-up account `@rig`. Driven: the first call's ask and `om approve`, `find` and `describe`, `change create_watch` with `feed_check` behind the owner's card (nothing stored before the yes, the same card on a repeat call, the result after the yes, a denied ask, a money-read feed refused with no card), `feed_append` as a free write on the daemon's own door, `feed_delete` and `feed_key` refused, and the quota refusal through the door. Stand-ins: the gateway key check and the rooms relay. Not driven: `deposit`, `events/subscribe` and wakes, the answer budget, `plot_inbox`, an OAuth sign-in, two assistants on one daemon (the second made-up account called the hosted charts face only). Evidence `~/Documents/dev-notes/om-2026-11-20-e2e-verify/run-artifacts/s5/evidence/c8-*.txt` and `run-artifacts/s3/evidence/c05b-assistant-door.txt`. Galleries `http://127.0.0.1:8098/om-1120-e2e/s5/` and `http://127.0.0.1:8098/om-1120-e2e/s3/`.*

*Re-checked 2026-11-20 (nightly), tree `ba18e48ef3` (origin/main, v0.496.0+internal), guest lane on 18188 through `bootstrap.internal.ts`, the guest sign-in minted at boot. #2599 (`e70d724657`) read from source for the bridge: the deposit value names and note, deposits that wake watchers, the pool sentence, the `find` aliases and the reworded listings. One part was driven live, over stdio and not the bridge: `watching_overview` rows on a group of three inbound watches with one paused read `group vomgrp: 3 watches, 1 paused`. The bridge itself needs a relay and was not driven. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261120/r1/` (`cli/24-mcp-overview-group.jsonl`).*

*Re-checked 2026-11-14 (nightly, source only) against origin/main `05300a3142`: #2482 is on main as `172a688d37`, and the 12,000-character budget is `ASSISTANT_ANSWER_BUDGET_CHARS` (`mcp/assistant-tools.ts`; corrected 2026-12-24, `SCHEMA_ANSWER_MAX_CHARS` caps `describe` answers). Nothing here was driven this pass.*

*Re-checked 2026-11-13 (nightly, source only) against origin/main `298c469dd7`: since #2470 (`1107bf7c86`) the hosted om face lists ten tools (`find`, `describe`, `read`, `change`, `deposit` and five reads), and every other daemon action is a catalog entry reached through `find`, `describe`, `read` and `change`. The tool counts in the older records below (23, 61, 83, 84) describe the face before #2470. Not re-driven: the rig needs the hosted binary, Mongo and a relay stand-in.*

*Re-driven 2026-11-09 (scheduled maintenance), tree `0d3d29cd27` (origin/main, v0.493.0), bare lane on 18145 (dummy `OM_API_KEY`, dead service URLs) with a scripted fake model on 18144. On main for the first time: `om assistants` prints `Assistants are off on this daemon. Turn them on with \`om assistants on\`.` and `No assistant has asked yet. Connect one to OpenMarket's MCP server and its first call asks here.`; `--format json` `{"assistants":[]}`; `--help` lists `list`, `on`, `off`, `allow`, `wake` (and the rest); MCP stdio lists `assistant_list` (485 tools) and answers `{assistants:[]}`. Not re-driven on main: the hosted forward, `deposit`, subscribe and signed wakes, which need the hosted binary, Mongo and a relay stand-in. Evidence: `http://127.0.0.1:8098/verify-om-maint-20261109/r1/`.*

*Verified: 2026-11-05 on the unmerged stack #2350, #2352, #2365, #2367, #2378 (top `daryl/assistant-stack-review-fixes`, base main `c1464fcf0`). Status read 2026-11-09: still open, with #2385 (`daryl/assistant-run-improvements`) now stacked on #2378; #2385 is not driven here. Merged since: #2350 as `5dfe76ff38` and #2352 as `bfad02ca24`, released in v0.493.0 (see the record above). Every step below was driven on real local processes with a relay stand-in. A real assistant (Grok Bot) was driven on 2026-11-06 through a temporary tunnel, with a routine webhook as the wake. Pending: an OAuth sign-in from a real assistant, MCP Events from a real vendor, and the production relay with a daemon from this stack.*

An AI assistant connected to the hosted MCP service reaches the user's own daemon through `find`, `describe`, `read` and `change`, plus a `deposit` tool, and can subscribe to `watch.update` so the daemon posts it a signed webhook. The hosted service forwards over the relay as the operations `mcp.call` and `mcp.events`. The daemon gates it with `om assistants on` and one approval per assistant.

## Sub-features

- `list`: on a host of the om surface `tools/list` adds the daemon tools; root and charts hosts do not. `/directory` there lists them with no trade tool; `/chatgpt` is the chart listing on every host.
- `off`: assistants are on unless the owner turns them off (#2673, live 2026-11-25): a home that never ran `om assistants on` or `off` takes calls, and `om assistants` shows an off row only after `om assistants off`. With the setting off a daemon call answers `daemon_assistants_off` naming the device, and watch wakes follow the same setting (source).
- `auto-allow` (#2715; setting live 2026-11-26, the rest source): `assistants.auto_allow` (on or off, default on) decides a new assistant's first call. On, the call is let in at once and the owner gets one notice, title `Assistant allowed`, body `Allowed <label> on this daemon. Block it: om assistants block <name>`, in `/notis` and the system-notice chats. `om assistants on` then prints `Assistants are on. A new one gets in on its first call and you get a notice.` (off: `Assistants are on. A new assistant's first call asks you here.`). An OAuth connector's link comes from its account and client (`cid`), so a refreshed token is the same assistant.
- `block`: `om assistants block <name...>` (by id or name) keeps one out even with auto-allow on; it prints `<label> blocked. It stays out until \`om assistants allow <name>\`.`, JSON `{assistant:{id,label,state:"declined"}}`, and the list shows `blocked`. An unseen `asst_` id is recorded as blocked. It has the same human check as `on` (live: refused from an auto-approve harness).
- `ask`: only with `assistants.auto_allow off`: the first call answers `daemon_asks_you` at once; `om assistants` shows `asks you` and `om approve <id>`. The ask lives 24 hours, and a yes or no from any surface decides the link at once (source, #2715).
- `rename` (#2737, added 2026-11-27): `om assistants rename <assistant> <name...>` gives a connected assistant your own name and renames its inbox watch to `<new name> inbox`, keeping the watch's id and history. It prints `<old> is now <new>. Its inbox watch is <label>.` (JSON `{assistant:{id,label}, was, inbox}`). It refuses an assistant still asking (answer it first), a name another assistant holds, an empty or too-long name (`assistant_rename_failed`), and an unknown one (`assistant_not_found`). Rows that share a name show a short id (`asst_1a2b3c4d`), which `allow`, `block`, `revoke`, `rename`, `wake` and `unwake` take as well as the whole id or the name. It needs a human: an auto-approve harness answers `approval_denied` first (driven 2026-11-27; the rest is source).
- `charts feeds` (#2737, source only): on the public charts connection `chart_symbol`, `chart_grid`, `chart_create` and `watchlist_add_symbols` take a feed's `OM` target (`feed:<you>/agent.<name>:<column>`), read on the key first: `feed_not_found`, `feed_private`, or an `unverified_market` warning when the read fails.
- `terminal command` (#2742, source only): a `terminal` match in the hosted `find` carries `command` (`om watch remove` for "delete a watch"), and so does the reworded hint sentence. The connect brief says to offer only a `read` or `change` that `find` or `describe` shows.
- `call`: after approval a call returns the daemon's answer; a second call sends no hello (the device is remembered).
- `deposit`: one journal row in `assistant-inbox-<hash>`; the same `id` answers `deduped: true`. Since #2599 (source only): a `values` name that is not a lowercase letter then up to 23 of `a-z`, `0-9` or `_` is dropped and the rest are stored, with the note `values: dropped "BAD", "x y"; a name is a lowercase letter, then up to 23 lowercase letters, digits or _.`; a row with an old `occurred_at` still wakes watchers and downstream watches and keeps its date for order; and the answer's guidance carries ``Every assistant's deposits land in its own inbox watch, read with `watch_history`.``, the same sentence an assistant's empty `memory_search` and a `news_brief` not-found now give. `find` also ranks `watch_history` for the words assistant, inbox, deposit, finding and collected (the bridge's `find` only, not the lean stdio face).
- `never served` (live 2026-12-25): `socket_read`, `channel_setup`, `trading_stop`, `trading_status` and the daemon's own `watch_create` answer `tool_not_served`. `watch_chart_data` is `terminal` (`om watch data`).
- `refusals`: `shape_not_served` (arguments above the tool's tier), tool not found for anything off the list, `rate_limited` past the call rate, `daemon_too_old` for a daemon without `assistants.v1`.
- `wake`: `events/subscribe` sends one signed verification challenge, then one delivery per matching row; the subscriber's own inbox never wakes it; at most 10 a minute and 60 an hour per wake.
- `call counts` (#2976, merged `717ab6be3c`; live on main 2026-12-10): each row adds `N calls this week, M refused` (first pages only; `assistant_list` gives `calls_7d` and `refused_7d`); `revoke` deletes the assistant's call rows.
- `operator view`: `om assistants` rows, `Wake: <watch> to <host>, sent 3m ago, N skipped this hour`, `revoke`, `off`.

## How to get to it (user POV)

1. Connect an AI assistant (Claude, ChatGPT, Grok) to the hosted OpenMarket MCP connector.
2. Ask it about your watches: its first daemon call lets it in (or asks you, with `assistants.auto_allow off`).
3. `om assistants` lists it; `om assistants block|rename|revoke <name>` manage it.

## Driving it with control-om

Ports from the agent range, all on 127.0.0.1: relay stand-in 18121, receiver 18122, hosted binary 18119, Mongo 18117, lane 18150. Stop each after the run.

Since 2026-11-20 the build, the Mongo container and the operator's stored key in steps 1, 3 and 5 are avoidable. See "A lighter rig, the feed rule door and the feed tools" below.

1. Mongo as in [hosted-chart-mcp-tenant-state.md](hosted-chart-mcp-tenant-state.md), a run-owned container on 18117.
2. A relay stand-in. The real relay needs a signed-in daemon, and a lane with a dummy key cannot sign in. The stand-in authenticates anything, routes `AGENT_CONTROL_REQUEST` to the daemon socket and carries emits back. The one used on 2026-11-05 is `~/dev-notes-artifacts/om-assistant-broker/run-artifacts/loop-2/e2e/local-relay.ts` (local artifact, not in the hub).
3. Hosted binary from the branch: `bun run --cwd packages/om-internal build:chart-mcp` (the script lives in `packages/om-internal/package.json` and writes `packages/cli/dist/om-chart-mcp`), then boot with `OM_HOSTED_CHARTS_URL=https://charts.mcp.openmarket.xyz OM_HOSTED_OM_URL=https://om.mcp.openmarket.xyz OM_HOSTED_RELAY_URL=ws://127.0.0.1:18121` beside the usual bind, port, home and Mongo variables. Requests pick the host with `Host` and `X-Forwarded-Host` headers, so no DNS is needed.
4. Lane daemon from the branch, run from the worktree with `OM_LANE_PORT=18150` exported: `control-om up --port 18150 --env OM_API_KEY=om_dummy_proto --env OM_ROOMS_WS_URL=ws://127.0.0.1:18121` plus dead URLs (`http://127.0.0.1:9`) for `OM_BASE_URL`, `OM_AUTH_BASE_URL`, `OM_COLLAB_REST_URL`, `OM_COLLAB_WS_URL`, `OM_ROOM_CHAT_API_URL`, `OM_ALERT_TOPICS_URL`, and `--env OM_ASSISTANT_WAKE_ALLOW_LOOPBACK=1` for a loopback receiver.
5. A caller key. The hosted verifier checks the key against the production gateway, so the drive reads the operator's stored key through `resolveApiKeyWithSource` and never prints it. A stored device key has no scope claim and lists 37 hosted tools.
6. Walk: `control-om om -- assistants` (no off row on a fresh home since #2673; before it, an off row and `assistants on`), a `watch_list` call (asks), `approve <id>`, the call again, `deposit`, `events/subscribe` with a `whsec_` secret and the receiver's URL, then commit a row with `control-om om -- event push <another assistant's inbox> --text ...`.
7. A receiver that verifies each request itself: HMAC-SHA256 over `webhook-id.webhook-timestamp.body`, key = base64 of the secret after `whsec_`; it answers `{"type":"verification"}` with `{challenge}`.

### What to expect

- A daemon call takes tens of milliseconds on the rig once the device is remembered.
- A delivery arrives about 1 s after the row is accepted (the ingest pipeline is asynchronous).
- 13 rows in under a minute give 10 deliveries and `3 skipped this hour`.
- After `assistants revoke <asst_ id>` no further delivery arrives.

### Driving it with a real assistant: Grok Bot (2026-11-06)

*Driven on the top of the stack with a throwaway key, a stand-in gateway and a scratch lane daemon. No real credential was used.*

- A stand-in gateway replaces the production key check, so a made-up key works: a small server that answers `GET /collab-v2/workspaces` with `[]` and the header `x-om-key-label` for one JWT-shaped key (`alg: none`, claims `jti`, `sub`, `scope`), and 401 otherwise. Point the hosted binary at it with `OM_COLLAB_REST_URL` and `OM_COLLAB_WS_URL`. Chart tools then do nothing useful; daemon tools, deposit and events work.
- Serve the om surface on a plain local address with `OM_HOSTED_PUBLIC_URL=http://127.0.0.1:18119 OM_HOSTED_ROOT_SURFACE=om`. No charts or om host is needed.
- Grok Bot's MCP connector dials from xAI's cloud and cannot reach loopback. Two ways to test: the Bot runs curl against `http://127.0.0.1:18119/mcp` through its local command tool, or a temporary public tunnel (`cloudflared tunnel --url http://127.0.0.1:18119`, which needs the operator's say-so) and the Bot adds the server by URL with the `Authorization: Bearer` header when asked in chat.
- The connector reports its client as `Cursor/1.0.0`. The label the daemon shows comes from the key's label.
- Wake for Grok Bot is not MCP Events. Ask the Bot for a routine with a webhook trigger, read the trigger URL and key from the routine panel, then on the daemon `om setup webhook --webhook-url <url> --bearer-token <key> --name <name>` and a watch whose `notify.channels` names that channel. The setup's own test message already runs the routine once.
- A watch that fires without a model on a bare lane: import a spec with an `inbound` source and `classifier: { mode: "accept_all" }` through `om watch import <file>`, then `om event push <id> --text ...`. `om watch create --inbound` defaults to a model classifier, and an `--every 2m` timer watch never fired on the bare lane.
- Seen: row to the Bot's deposit landing back in its inbox took about 14 s.
- Drive the Bot app as the memory note on Grok Bot automation says, with a session name of your own.

### Operator-added bearer wakes, the instant ask and the bare handshake (2026-11-06)

*Driven on PR #2385 (branch `daryl/assistant-run-improvements`, `be779eb0c`) on the same loopback rig, and again on 2026-11-09 after the stack was rebased onto main as two PRs, #2350 and #2352 (branch `daryl/assistant-daemon-bridge`, `b41a2afc2`). Not merged.*

- First call from a new or revoked assistant: `om assistants revoke <name>`, then one `tools/call`. Expect an answer in tens of milliseconds whose message carries `om approve appr_...`. Seen: 17 ms and 28 ms.
- A bare handshake: POST `initialize` with no `clientInfo`, or with a name and no version. Expect `serverInfo` and no `-32603`.
- Tool list size on the om surface at full scope: 195,000 bytes, 83 tools, `watch_history` 4,369 characters. `packages/cli/test/hosted-daemon-listing-size.test.ts` pins the daemon listings.
- A bearer wake: start a receiver that checks `Authorization: Bearer <key>`, then `om assistants wake "<label>" --url <url> [--watch <ref>]` with the key piped on stdin (the prompt goes to stderr). Push one row with `om event push`. Expect one POST with the key, `webhook-id` and `webhook-timestamp`, and no `webhook-signature`.
- `om assistants` shows `Wake: <watch> to <host>, added by you, sent just now`. `om assistants unwake "<label>"` answers `Removed 1 wake for <label>.` and the next row is not delivered.
- Running `wake` again for the same address keeps one wake and replaces its key and watch.
- The command refuses, before the key prompt and with no row written: plain http, `https://localhost`, a private address, a host that does not resolve.
- On a rig the command itself needs `OM_ASSISTANT_WAKE_ALLOW_LOOPBACK=1` in its own environment to accept `http://127.0.0.1`, as well as the daemon. `control-om om --` passes the shell's environment through.
- Pending proof: a table of the earlier shape being rebuilt on open is covered by a test, not by a live drive. Delivery to a real vendor routine URL with this sender was not driven.

- Since the 2026-11-09 rebase the ask is an approval ledger row: ids are `apr_`, `om approvals list` shows it as `mcp assistant_allow`, and `om approve <id>` admits the next call. The row also fans out as a card to paired messenger DMs and the GUI.

### Live host, driven with Grok Bot as the user (2026-11-10)

*Driven on the deployed internal host `https://om.mcp.openmarket.xyz` (WARP only), production gateway and relay, the operator's live daemon on om 0.493.0.*

- The host is reachable only over WARP. A vendor's cloud connector cannot dial it; a Bot on this Mac reaches it with curl through its local command tool.
- To keep the key out of the Bot: a loopback forwarder (`run-artifacts/live-grok/forwarder.ts`) resolves the stored key through `resolveApiKeyWithSource` and adds the header. The Bot posts plain JSON-RPC to `http://127.0.0.1:18119/mcp`. Stop it when done; it is an unauthenticated door while up.
- Journey that passed (2026-11-10, before #2673 made assistants default on): `initialize`, `tools/list` (61 tools on a legacy-scope key), `watch_list` answers `daemon_assistants_off`; `om assistants on`; `watch_list` answers `daemon_asks_you` with `om approve apr_...`; approve; `watch_list` returns the real watches; `watch_history`; `deposit` lands in `assistant-inbox-<hash>`; `watch_mute` and `watch_unmute` on that inbox; asks for a new watch and an order are declined by the model because no such tool is listed.
- Sign-in discovery on the live host: the 401 names `/.well-known/oauth-protected-resource/mcp`; the resource is `https://om.mcp.openmarket.xyz/`; the authorization server document is served by the om host with endpoints at `openmarket.xyz/api/v1/oauth`; dynamic registration of a public client answers 201.
- Seen: `watch_list` on a home with 94 watches answered 1.43 MB in about 5 s. The ask shows the key's label, and a CLI key reads `om <device>`. `om keys create` refuses when the stored key was itself minted.
- Pending proof: an OAuth-minted token through the relay to the daemon, and identity across a token refresh. Both need the operator's browser consent.

### Carded writes through `request_change` (on main since #2449, `92873997bb`, 2026-11-11)

*Driven on a rig of the hosted binary, the stand-in gateway and relay, and a lane daemon on 18150 with a fake model and a webhook channel: the four separate tools on 2026-11-10, the folded tool on 2026-11-11 at `baf9897c05`.*

- `one tool`: since #2470 the four writes are `change` names (`create_watch`, `edit_watch`, `start_watch`, `plot_inbox`). The daemon still serves `request_change` with an `action` field, unlisted, for older hosted builds; that path is what the rig drove on 2026-11-11. The old names `watch_create`, `watch_edit`, `watch_arm` and `plot_inbox` answer tool not found. A missing, unknown or wrong-typed `action` answers `invalid_input` with no card; a field of another action answers as an unknown key.

- `carded call`: each action answers `daemon_asks_you` with an `apr_` id and both commands; the same call before the yes names the same card; after `om approve` the same call returns the result once, then asks afresh.
- `read the card`: `om approvals show <id>` prints the headline, `ASSISTANT`, the facts (`NAME`, `SOURCE`, `AI STEP`, `NOTIFIES`), the question and the expiry. `om approvals` alone prints usage; the list is `om approvals list`.
- `refused before any card`: a script condition as an object, a JSON string or nested; a money or tool step; a consent field (`yes`, `authorization`, `chart`, `effects_approved`); a feed that is not https; a `not` rule; an unknown key; a filter on a watch that keeps every row. Each leaves `om approvals list` empty and stores nothing.
- `edit and start guards`: a paused watch is refused on start, and a watch paused between the card and the yes stays paused (the approved row fails with the same sentence). Money and script watches, tooled, owner-off, repair-marked and package-owned steps are unit-test proof only.
- `cap and decline`: a fourth open card answers `daemon_busy`; `om deny` answers `daemon_declined` on the next call.
- `the loop`: create over `inbox: true` with an `ai` step, yes, start, yes, then a `deposit` runs the step on the fake model and posts to the channel receiver. Since #2973 a routine answer waits for the 08:00 summary; `om watch edit <w> --send each` posts it at once (source 2026-12-24).
- `compact listing`: `watching_overview` rows carry `next_fire_at`; forty watches stay under 30,000 bytes (unit test), 84 tools and a 198,469 byte `tools/list` on the full face.
- `deposit then plot`: a plot asked right after a deposit waits about one second for the row; a number never deposited is refused after three.

Recipe, from the worktree with `OM_LANE_PORT=18150` exported and the rig Bun first on PATH (scripts under `run-artifacts/assistant-loops/` of the `om-assistant-broker` task):

- `rig.sh up build` with `RIG_LANE_ENV` carrying the fake model's three `OPENMARKET_LLM_*` values; `fake-model.ts` on 18127 and `channel-receiver.ts` on 18129 first.
- `lane-setup.sh` adds the `desk` webhook channel as default, turns assistants on and approves the connection.
- `call.ts <tool> '<json>'` is one hosted `tools/call`; `SHOW=full` prints the whole answer. Capture the `apr_` id from the full answer, not a clipped one.
- `eval/run-scenarios.ts A B C D E` drives Claude Code headless as the assistant and approves cards as the owner; `eval/scorecard.py run` tabulates it.

Pending proof:

- The plot itself: the lane has no chart without a signed-in account (`no_active_workspace`). Needs a signed-in daemon.
- A money chain refused on start: no venue on the rig.
- The hosted chart, alert and watchlist tools answer `not_found` on this rig (the stand-in gateway returns 404), so a scenario that needs them says nothing about the product.

### Search, then call: ten listed tools and a catalog (on main since #2470, `1107bf7c86`, 2026-11-12)

*Driven on the same rig on 2026-11-12 across the branch's builds `a9478edd5`, `75692ba64` and `aa47768b05` (the PR commit `a47cd995ea` is those rebased onto main): the listings, `find`, `describe`, `read`, `change`, the money-reach refusals, the checks at the yes and the name check on create. Sixty real-client runs (Claude Code headless, Sonnet and Haiku) on the build before the review fixes, sixty on `75692ba64`.*

- `the list`: the om face (root and `/directory`) lists ten tools: `find`, `describe`, `read`, `change`, `deposit`, `watching_overview`, `watch_history`, `watch_show`, `memory_search`, `news_brief`. 12,827 bytes before #2599, which reworded the `deposit` and `news_brief` listings (`deposit saves a finding to your inbox watch, one per assistant, all read with watch_history`; `Read the daily brief the user's news vendor writes, not your assistants' deposits: …`) and shortened the instructions; not re-measured. `/chatgpt` and every charts host list what they listed (51 tools, 156,612 bytes on the rig key). A direct call to any other name answers tool not found.
- `find`: `query` words return eight matches from the daemon and the hosted side merged; no arguments list the categories; `category` lists one. Each match has a `kind`: `read`, `change` or `terminal`.
- `describe`: answers `summary`, `args` (the schema) and, for a `terminal` action, `command` and `flags` (`<command> --help`). The six listed tools and the four catalog tools themselves are described with a `call` field saying to call them by their own name.
- `read`: runs a `free` read. A change, a `terminal` or a listed tool named to it is refused with the call to make.
- `change`: a free change (`watch_pause`, `watch_mute`, `watch_unmute`) runs at once; a `card` action answers `daemon_asks_you`; the four narrow names `create_watch`, `edit_watch`, `start_watch`, `plot_inbox` are their #2449 doors. A hosted chart, alert or watchlist change runs at once under its scope.
- `the generic card`: `om approvals show` prints `ASSISTANT`, `DOES` (the action's summary), one row per argument, a watch named with its label (`IDS: plain-two (Plain two)`), `POLLS` with paid kinds marked on `watch_run_now`.
- `reaches money`: a watch a money watch reads through any number of other watches is refused before any card on pause (by id, by slug, and by slug inside `ids`), a generic card, `edit_watch`, `start_watch`, and `deposit` into an inbox in that chain. An unreadable watch file, or a record under `<home>/series/` that cannot be parsed, refuses the same calls for every watch and is named in the refusal.
- `a new watch's name`: `create_watch` under a name a money watch already reads (a dangling upstream id, a series ref such as `watch/signal/...`) is refused before any card and nothing is stored, not even the assistant's inbox. A free name opens its card.
- `the yes checks again`: a card approved after its watch gained a money reader, or after its rows changed (a rename, a new paid source), fails with one sentence and no handler runs; the assistant's next identical call reads the sentence once.
- `one card per assistant`: the asker is in the card's key. Unit-test proof only; the rig has one credential.
- `wrong keys`: `arguments` in place of `args`, `watch`, `slug` or `id` in place of `id_or_slug`, `q` or `action` on the catalog tools, or a missing `name`, is refused with the keys the tool takes.
- `reach table`: `packages/cli/src/mcp/assistant-reach.ts`, one decision per action; `bun packages/cli/scripts/report-assistant-reach.ts` prints the counts and fails on an undecided action. A new action on main needs its row before the branch's gate passes (seen with `desk_brief` at the rebase).

Recipe additions (same scripts):

- Seed a money chain by writing watch files into the lane home, `<worktree>/.control-om/home-18150/accounts/guest/watches/<id>.json`: copy a stored watch, give it an `upstream` source (`source_id` is `src_` plus 12 hex) naming the watch to read, and one `money` step. `om watch list` shows a file it cannot read as broken, which itself trips the fail-closed guard.
- A money watch with an `upstream` source naming a watch id that does not exist is a valid file (`om watch list` reads `the watch it reads from is gone`) and is the quickest state for the name check: `create_watch {label: "old feed"}` against a dangling `old-feed`.
- A watch whose id differs from its slug has to be written as a file; `om watch create` gives both the same value. The slug-inside-`ids` case needs one.
- `eval/run-scenarios.ts A B C E F G H K L M` with `SCENARIO_FILE=scenarios-all.json`; `python3 eval/tabulate.py <set>` prints medians and each run's call sequence.
- The list's inline token cost: one trivial headless prompt with `ENABLE_TOOL_SEARCH=false`, with and without the server, same sitting (the baseline moves with the client).

Live, 2026-11-12 (hosted `om.mcp.openmarket.xyz` at 0.495.0, image `91-9945cdce`, against the owner's upgraded daemon; the stored key through the product resolver, which is test scaffolding and proves no sign-in):

- `the list`, `find`, `describe`, `read` and the refusals answered as on the rig. Chart-side actions ran through `read` for the first time on real services (`chart_list`, `skill_read`).
- `reaches money`: `watch_archive`, `watch_run_now` and `edit_watch` on two real money watches were refused with no card.
- `change`: `create_watch` raised its card, the owner approved, the handler ran and its failure (`watch_feed_url_gone`) was handed back once.
- `skew`: the hosted build from before #2470 reached the upgraded daemon by `request_change`.
- `chart MCP unchanged`: `/chatgpt` on the old image and on the new image gave the same instructions and tool list, hash for hash, with the same key.
- A real client (Claude Code headless, read-only) answered the agents and cost asks through `find`, `describe` and `read`.

Seen live, not on the rig:

- `watching_overview` on a home with 105 watches answers 105,857 characters and Claude Code refuses it ("exceeds maximum allowed tokens"). The rig's overview is 2 KB, so the rig cannot show this.
- A key without the alerts access finds no alert or watchlist action, though the instructions name them.
- A daemon whose main thread stalls past 2.5 seconds reads as `daemon_offline`.
- With `assistants.auto_allow off`, the owner's ask for a new assistant lives 24 hours (15 minutes before #2715); `om assistants allow <label>` works without an id.

Recipe for a live pass: `live-call.ts init | list | call <tool> '<json>'` and `live-compare.ts` under `run-artifacts/catalog-face/live-deploy/` of the `om-assistant-broker` task read the key through `resolveApiKeyWithSource` and never print it; `forwarder.ts` there is a loopback door on 18160 that adds the key and refuses `change` and `deposit`, for a headless client. Stop it when the run ends. Never approve a card or run a free change on a real watch as the tester.

Pending proof:

- A browser sign-in (OAuth) from a real assistant, and a link surviving a token refresh.
- `deposit` and `plot_inbox` on the new host against a live daemon.
- Two assistants on one daemon (needs a second credential on the rig's gateway).
- The daemon's unlisted `request_change` against a hosted build from main (unit-test proof only).

### Answer budget, pages and agent runs (#2482, on main as `172a688d37` since 2026-11-13)

*Driven on the rig on 2026-11-13 on build `01982b88d3` (the PR commit `983e706dc8` is that tree squashed and rebased): 120 watches written as files, one paper account, 200 journal events, the hosted binary on 18119, the lane on 18150. Evidence: `http://127.0.0.1:8098/assistant-answers/r1/`. Not driven live: the live daemon and the live hosted host do not carry it yet.*

- `the budget`: a successful answer is at most 12,000 characters, or 40,000 with `response_format: "detailed"`, counted on `JSON.stringify(structuredContent)`. Check that copy, not the text: Claude Code hands the model the structured copy with tabs, line breaks and quotes escaped (8 to 12 percent longer than the text).
- `pages`: `page` (an integer from 1) sits beside `response_format` on `read` and on a read called by name. A page that is not the last ends ``(Page 1 of 3. For the next page, send the same call with `page: 2`.)``; the last ends `(Page 3 of 3.)`. A page past the end, `page: 0` and `page: "2"` are refused. `page` inside `args` answers ``args: `page` sits beside `args`, not inside it``. `find`, `describe`, `change` and `deposit` refuse the key.
- `rows`: concise `watch_list`, `watching_overview`, `watch_history` and `usage_llm` answer tab-separated rows. The first line counts the rows under it (`watch_list: rows 1 to 63 of 150, worst first`). Order is broken, needs you or degraded, paused, expired, working. Since #2599 the overview's group line counts paused members, `group <name>: 3 watches, 1 paused` (live 2026-11-20 over stdio `watching_overview`), where it read `<n> watches, paused` or `N not running`. The history cursor (`more: call watch_history again with before: …`) rides the last page only. An unpriced usage row reads `unpriced`, not `$0`.
- `the overview's attention lines`: after `attention_needed: <n>` come every line no other read holds (daemon, held notices, folders, a paper desk's unapproved book step), then `watches that need you: <n>` with ten lines and ``<k> more: `read` with `watch_list` …``, then `feeds that need you: <n>` with three lines and a count naming `news_overview` (since #2599 a chat-only feed counts here, under the code `feed_chat_only`; source only). A paper desk never appears in `watch_list`, so its line must be printed: make one with `om paper create <name> --cash 1000 -y` on the lane and grep the overview for `paper desk`.
- `detailed`: the JSON view. Short facts lead (`attention_needed` ahead of `watches`; `total_matching`, `truncated`, `next_cursor` ahead of `events`). The pages of one detailed answer, with their page sentences removed, join back to valid JSON; one page alone does not parse.
- `changes`: a change, a carded result handed back and `deposit` are never paged. Over the budget the answer is cut once and ends `(Kept … of … characters. The change ran. Do not send it again to read the rest.)`. No change on the rig answers that long; the four bridge tests in `assistant-carded-call.test.ts`, `assistants-call.test.ts` and `hosted-catalog-face.test.ts` are the proof.
- `the gate`: `packages/cli/test/assistant-answer-budget.test.ts` seeds 150 watches, a paper desk, 300 events and 300 usage rounds and reads every page of every free read in both formats.
- `measured with a real client` (Claude Code headless, Haiku and Sonnet, the client's own usage records): overview page 1 is 11,970 characters handed over and 6,221 to 6,383 tokens; a full detailed page is 39,990 and 20,458 tokens, under Claude Code's 25,000 limit; no call refused.

- `plain text through read` (PR #2482, second build): a row answer, a page or a cut change that comes through `read`, `change` or `deposit` carries its text and no `structuredContent`; the client hands the model plain rows (`read watch_list`, 120 rows: 8,682 characters, about 4,400 tokens). The five listed reads still carry `{data: <text>}`. Check which copies an answer carries with `answer-budget/raw.ts <tool> '<json>'`.
- `agent runs` (PR #2482, second build): `agent_runs` is a `free` read behind an allow-list of fields and values. The list answers id, agent, kind, door, executor, state, queue position, times, stalled and the pool; one run (`runId`) adds revision, attempt, `result.status` and event kinds. Room, thread, task and invocation ids, the ask, the result summary, artifacts and proposals never appear. A handler error answers its code and the bridge's sentence (`No run has that id.`). By its own name it is `Tool agent_runs not found`.
- `starting an agent run on a bare lane`: `POST http://127.0.0.1:<lane>/rpc/v1/roster/tasks` with `{"id":"t_rig_1","agent":"explain","ask":"<words>","requestedBy":{"surface":"cli","userId":"rig-owner"}}` (no auth on loopback; the fake model answers). The owner's view is `om agent ps`, which exists only on the internal entry: run `bun packages/cli/src/bootstrap.internal.ts agent ps` with the lane's `OM_HOME` and `OM_BIND`. Grep the assistant's answers for the ask's words and for the forbidden keys; both counts must be 0.

Driving it:

- Rig up as in the section above, then seed and drive with the scripts in `~/dev-notes-artifacts/om-assistant-broker/run-artifacts/answer-budget/`: `seed.sh 120 200`, `pages.ts` (every page of seven reads in both formats, the budget on the serialized copy, count lines, row coverage, the refusals), `one.ts <tool> '<json>'` (one answer's raw text), `client.ts` (the four asks on two models, tokens per answer).
- `control-om up` boots the public entry since #2422, so the lane has no relay link: restart it through `bootstrap.internal.ts` with `answer-budget/lane-internal.sh`, then `assistant-loops/lane-setup.sh` turns assistant calls on and approves the test assistant.

Pending proof:

- Deploy order is hosted first. With the hosted build from before this change, `read` of an answer over 12,000 characters stops at page 1, because that build refuses `page`. Read from the code and a review probe; no older hosted build was run against this daemon.
- The owner's real home: an offline estimate from a saved answer gives two overview pages. Not driven live.

### A lighter rig, the feed rule door and the feed tools (driven on main 2026-11-20)

*Driven on merged main `2d01b6b5d4` on two rigs: lane 18161 with the hosted om face on 18166, and lane 18141 with it on 18149.*

The rig, with no build, no docker and no real credential:

- The hosted face runs from source: `bun packages/cli/src/hosted/main.ts`, with `OM_HOSTED_ROOT_SURFACE=om` and `OM_HOSTED_RELAY_URL` at the rooms relay stand-in. The env is in `run-artifacts/s3/rig/bin/hosted-up` and `run-artifacts/s5/rig/bin/hosted-up` of that day's evidence root.
- Mongo is a cached `mongod` replica set with no auth, started by the relay tree's `scripts/mongo-replset-local.sh`. `OM_HOSTED_MONGO_URI` is `mongodb://127.0.0.1:<port>/<db>?replicaSet=rs0`.
- The caller's key is a rig-signed retail key with a `scope` claim, made by the relay harness at start. It serves both the daemon link and hosted `feed_append` against the real relay harness.
- A gateway stand-in answers `GET /collab-v2/workspaces` and `users/me`. Point `OM_COLLAB_REST_URL`, `OM_COLLAB_WS_URL` and `OM_AUTH_BASE_URL` at it (`run-artifacts/s5/rig/gateway.ts`, `run-artifacts/s3/rig/gateway-standin.ts`).
- The rooms relay stand-in is `run-artifacts/s5/rig/wsrelay.ts` or `run-artifacts/s3/rig/rooms-relay.ts`. The lane sets `OM_ROOMS_WS_URL` to it.
- The lane runs `bootstrap.internal.ts run` with the made-up account seeded (`lane-seed.ts`). `run-artifacts/s5/rig/bin/lane-up` does both.
- One hosted call is `run-artifacts/s5/rig/hmcp.ts <verb> <tool> '<json>'` or `run-artifacts/s3/rig/mcp-http.ts`.
- `run-artifacts/s3/rig/door-direct.ts '<{"tool":…,"args":…}>'` sends `mcp.call` straight to the daemon over the stand-in, with the product's own `RoomWsClient`, `forwardToDaemon` and `daemonToolCall`. It is what a hosted build with no tool of that name forwards.

What was seen:

- `first call` (before #2715, or with `assistants.auto_allow off`): the first `find` makes the daemon ask. `om assistants list` reads `<label>  asks you  never used  om approve apr_…`. `om approvals show <id>` reads `"rig" on <client> (self-named) wants to use this OpenMarket daemon` and `Question: Allow rig to use this daemon?`. After `om approve` the row reads `allowed`.
- `feed_check`: `describe create_watch` lists `feed_check: {feed, key, op: gt|gte|lt|lte|eq, value, every: 1m|5m|15m|30m|1h|4h|1d}`, all five required, with the line `A rule on the newest reading of a feed, such as one your job pushes to; a feed gone quiet is told once.`
- `the card`: `change {"name":"create_watch","args":{"label":"<label>","feed_check":{"feed":"@rig/agent.<name>","key":"steps","op":"lt","value":5000,"every":"1m"}}}` answers `daemon_asks_you` with an `apr_` id. `om approvals show` prints `ASSISTANT`, `NAME`, `SOURCE: @rig/agent.<name>: steps below 5,000, checked every 1 min`, `NOTIFIES: desk (this home's default channel)` and `Question: Create the watch "<label>"?`
- `nothing before the yes`: the lane's `watches/` folder is unchanged after the call and 20 s later. The same call while the card waits names the same approval id.
- `after the yes`: the watch file appears, and the same call returns `{watch_id, slug, label}`. The watch fired `steps 4,200, below 5,000` at the next slot after a reading below the rule.
- `refusals`: after `om deny <id>` the same call answers `daemon_declined` and no watch file is written. A rule on a feed a money watch reads answers `shape_not_served` with no card: `A money step reads @rig/<name>, so only you set a rule on it, at your OpenMarket terminal`.
- `find`: "tell me when my step count drops below 5000" returns `create_watch` third of eight, behind `watch_action_remove` (terminal) and `watch_action_rename`.
- `feed tools`: `feed_append`, `feed_delete`, `feed_key` and the quota hint through the door are in [account-feeds.md](account-feeds.md) (`assistant-door`, `quota`), with the finding that `change feed_append` on the hosted om surface is answered by the hosted tool.
- A missing-data notice for a check made this way can be lost when two checks share a tick. See [timer-data-check.md](timer-data-check.md).

## Gotchas

- **An unattended agent cannot approve.** In an auto-approve harness `om approve`, `om assistants block` and `om assistants rename` exit 2 with `refusing to approve from an auto-approve harness (--permission-mode bypassPermissions)`. It is a guard, so the half after a yes needs a person or a harness that asks (seen 2026-12-25).
- **A deposit with text and no title shows as `-` in `watch_history`.** `detailed` leaves the text out too; pass `include_raw_text: true`, or give every deposit a title (README known gaps).
- `om assistants on` keeps its human check: from an agent session run with an auto-approve permission mode it refuses (`refusing to approve from an auto-approve harness`). `block` and `allow` carry the same check. Since assistants are on by default, drive `om assistants off` last, or on a scratch home, so the lane is never left off with no way back from the run.
- After a hand restart on the internal entry, `control-om doctor` still reports the launch as `bootstrap.ts`, or exits non-zero for `lane launch UNKNOWN` on a lane that was hand-started from the beginning.
- `om setup webhook` sends a test POST, so a lane needs a live loopback sink before a watch with an ai step, or a `create_watch` card that notifies, can be authored.
- Two links can share one label (the key's label). `allow` and `revoke` then need the `asst_` id, which `om assistants --format json` prints.
- A scratch lane home copied from an earlier build keeps its old links; an old link with a 64-hex id is from before the identity fix and can be ignored.
- `OM_HOSTED_ROOT_SURFACE=om` moves the root to the om surface; `OM_HOSTED_DAEMON_CALLS_PER_MINUTE=3` gives a burst of 1 for a quick rate check.
- A daemon in the public cut has no relay channel, so none of this is reachable there.
- A deposit is stored about a second after it answers `accepted`; a read of the stored row right after can miss it.
- A lane daemon runs from source without watch mode, but every `control-om om --` call runs the current source, so do not drive the lane while files are mid-edit.
- An AI step's answer reaches the channel but not `watch_history` or `om watch history --format json`; only the chat TUI shows it.
- A client that picks tools by name can miss the plot behind `request_change`; the `deposit` listing names it. Seen once each way on 2026-11-11.
- Claude Code calls an MCP tool before loading its schema when its own tool search is on, so a model guesses argument names; a wrong key costs one round trip. It cost 22 refused calls across 60 runs on 2026-11-12.
- The dashboard's `/dashboard/watches` address renders an empty page when opened directly; reach Watches through the sidebar link (it lands on `/alerts`).
- `control-om up` boots `packages/cli/src/bootstrap.ts`, the public entry. Since #2422 the private families load only through `bootstrap.internal.ts`, so a lane has no relay link and an assistant call reads `daemon_offline`. Until the wrapper picks the internal entry, restart the lane daemon by hand with the same env through `bootstrap.internal.ts` and write its pid to the lane's pid file.
- The image tag for the hosted service is set by the platform controller after the pipeline pushes it. A sync made before the pipeline is green applies the old tag; sync again and check the tag. The server version in `initialize` tells which image a host runs.
- An answer is sized on its structured copy as serialized, not on its text. A drive that checks `content[0].text.length` against 12,000 passes pages a client then hands over 8 to 12 percent longer.
