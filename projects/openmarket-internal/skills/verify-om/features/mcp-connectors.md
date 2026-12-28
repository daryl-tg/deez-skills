# MCP servers the owner connects

*Re-driven in part 2026-12-29 (nightly), tree `ce58e6482` (origin/main, v0.515.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`). `connect list` with nothing connected. No drift. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261229/r1/` (`cli/04-*`).*

*Re-checked 2026-12-26 (nightly), tree `f0a3a766d` (origin/main, v0.513.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper): `connect list` exits 0 with stdin closed and from a terminal. `connect add` is refused in an auto-approve harness, so no connector was added. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261226/r1/` (`cli/86-*`).*

*Re-checked 2026-12-15 (nightly), tree `97744ed86` (origin/main, v0.511.0+internal), one bare lane on 18140 through `bootstrap.internal.ts` (PR #24's wrapper from a scratch copy, pinned Bun 1.4.3, dummy data key, dead service URLs), the stand-in model on 18143 for the daemon: `connect list` with stdin at `/dev/null` reads `No connections. Add one with om connect add <name> --url <address>` and exits 0. #2999 (an expired sign-in listed with no new client registered) is source and test only: it needs an OAuth fixture whose token endpoint refuses a refresh with `invalid_client`. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261215/r1/` (`cli/60-connect-list.txt`).*

*Re-driven 2026-11-22 (nightly), tree `01482928a5` (origin/main, v0.496.0+internal), guest lane on 18188 through `bootstrap.internal.ts`. The 2026-11-21 hang is reproduced under one condition: `connect list` prints its answer and then waits for stdin to close. With stdin at `/dev/null` it exited in 1 s (text and JSON); with stdin an open socket it was still running after 9 min 43 s; behind `(sleep 25) |` it returned at 25 s. Nothing else re-driven. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261122/r1/` (`cli/34-connect-*`).*

*Re-checked 2026-11-21 (nightly), tree `3c4839c59d` (origin/main, v0.496.0+internal), guest lane on 18188 through `bootstrap.internal.ts`: `connect list` reads ``No connections. Add one with om connect add <name> --url <address>`` and `--format json` `[]`. One of four calls printed that line and then did not exit for eight minutes (stopped by hand); three later calls exited in a second (README gaps). Nothing else re-driven. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261121/r1/` (`cli/81-*`).*

*Re-driven on main 2026-11-13 (nightly), tree `298c469dd7`, bare lane on 18187 with the HTTP fixture (`bun packages/cli/test/_connector-fixture-server.ts --http 18189 --call-log <file>`). In tmux, `om connect add fx --url http://127.0.0.1:18189/mcp` listed the seven fixture tools, asked `Ask before the agent calls a tool?` (default `changes`) and saved `fx, 7 tools, asks changes`; `om connect list` read `fx  http  changes  7 tools  ready`; `om connect set fx --asks never` from the run's own shell exited 2 (`refusing to approve from an auto-approve harness`). MCP stdio lists no `connector_*` tool. Not re-driven: a chat call, the card, the pin, sign-in, stdio servers. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261113/r1/`.*

*On main since 2026-11-12: PR #2453 merged as `3fa98507ce`. The connector actions load their daemon modules lazily, and both connector tools are `never` in `packages/cli/src/mcp/assistant-reach.ts`. Not yet re-driven on main.*

*Verified: 2026-11-11, branch `daryl/mcp-client` tree `3e78ff2ffe` (PR #2453, on origin/main `0ad4768f66`), bare lane on 18171 with a scripted fake model on 18172 and fixture MCP servers on 18173 to 18175. Gallery `http://127.0.0.1:8098/mcp-client/r2/` (17 screenshots). Not on main until the PR merges.*

The owner connects an MCP server at the terminal with `om connect add`. The agent lists its tools with `connector_tools` and calls one with `connector_call`. Tool definitions are pinned when the server is added, and a per-connection mode decides when a call asks.

## Sub-features

- `om connect add <name> --url <address>` and `--command <program> -- <args...>` list the server's tools and ask one question that sets the mode. The default is `changes`.
- `--token` and `--header <name>` ask for a secret with the echo off and store it in the vault.
- `om connect login <name>` signs in through the browser. `--paste` takes the address the browser ended on. The verb prints `Signs in at: <host>` and asks when that host is not the server's own.
- `om connect list` shows each connection as `ready`, `needs sign-in`, `needs review` or `unreachable`.
- `om connect set <name> --asks <mode>`. Lowering a mode under an auto-approve harness exits 2. Raising exits 0.
- `om connect review <name>` shows each added or changed tool with the fields that changed, and re-pins on yes.
- `connector_call` under `changes` runs a tool the server marks read only with no card, and paints a four-row card (`CONNECTION`, `TOOL`, `SENDS`, `MODE`) for any other.
- Refusals: `connector_needs_review` after a tool changed, `connector_arguments_too_long_to_show`, `connector_outcome_unknown` after a dropped connection, `connector_unreachable`, `connector_needs_sign_in`.
- `expired-listing` (#2999): when the server expires an OAuth connection's access token and its sign-in server refuses the refresh with `invalid_client`, listing the tools answers `connector_needs_sign_in` naming `om connect login`. It opens no browser and registers no new client; only `om connect login` does. Source and test only (`packages/cli/test/` connector fixture).
- The existing `om connect` and `om connect <client>` still wire om into other clients.

## How to get to it (user POV)

1. `om connect add docs --url https://example.com/mcp`, from a real terminal. Answer the question.
2. In `om chat`, ask about that server. The agent lists its tools, then calls one.
3. `om connect list` to see its state.

## Driving it with control-om

- Bare lane as in [persona-chat-tools.md](persona-chat-tools.md). Export `OM_LANE_PORT` on every `control-om om --` call.
- The `om connect` verbs need a real terminal. Run them in tmux on your own named socket with a scratch `OM_HOME`.
- Fixture servers are built with the SDK's own server classes. The test fixtures are `packages/cli/test/_connector-fixture-server.ts` and `_connector-fixture-auth.ts`. Run copies on loopback ports for the lane.
- Command arguments need `--` before them on `add`.
- The sign-in flow is proven against the fixture authorization server by the paste path, with a `curl` request standing in for the browser.
- To show `connector_outcome_unknown`, have the fixture close the connection after it acts, and read the fixture's own log for the call count.
- To show a pin catching a relabel, flip a tool's read-only label on the fixture, call it, then run `om connect review`.
- In chat the lane's own argument cap sits below the card's limit, so the too-long refusal is reached with hidden characters that grow when escaped.
- The secret grep covers the lane home including database bytes, the lane log, the evidence text and the fixture logs. Use a positive control that finds each token in the issuer's own file.

### What to check

- The settings row holds no secret after an add with `--token`.
- The fixture's log shows exactly one call after a dropped connection.
- The card's `SENDS` row shows the whole arguments.
- `om connect` with no verb still reaches the integrations command.

## Gotchas

- **`om connect list` does not exit while stdin stays open** (seen 2026-11-21, condition found 2026-11-22). It prints the list, then waits for stdin to reach end of file. In a terminal that is invisible; from a script, a pipe or an agent harness the call hangs. Run it as `control-om om -- connect list </dev/null`. Reported as a product gap in README.md.
- A real provider's browser sign-in has not been driven. It needs an account.
- An unattended watch calling a connector is unit-tested only.
- Windows and Linux for the stdio path have not been driven.
- The SDK at 1.32.0 does not check the authorization server's issuer and does not speak the 2026-07-28 protocol revision.
- The CLI closes a connection's pooled client only in its own process. A running chat keeps its client for up to 5 minutes idle.
- One real server (Context7) was listed and called in round one only. Round two used fixtures alone.
