# The approval ledger from the CLI

*Re-driven in part 2026-12-30 (nightly), tree `6d2c4fe4d` (origin/main, v0.519.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`), three made-up `mcp` cards seeded in the lane's store. `om approvals list` and `om deny` only: the first proof that each id is denied on its own (#2884). Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261230/r1/` (`cli/12-deny.txt`).*

*Re-driven 2026-12-27 (nightly), tree `5a3056f21` (origin/main, v0.513.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`), a scripted model calling `order_place`. The empty reads and the seven kinds, the order card in `om chat`, `approvals show`, the auto-approve refusal and `om deny`. **First live proof of `fan-out` between two `om chat` windows:** both showed the card, and one `om deny` settled both. An MCP chain request could not be raised: from an auto-approve client `watch_arm` answers `mcp_cannot_arm_chain`. Not driven: a yes, a messenger DM, `chain-request`. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261227/r1/` (`cli/21`, `cli/27`, `cli/28`, `cli/34`, `cli/35`, `tui/19`, `tui/20`).*

*Re-driven 2026-12-19 (nightly), tree `ae426e9ff` (origin/main, v0.511.0+internal; #3027 `f31fd81b3`), one bare lane on 18140 through `bootstrap.internal.ts` (dummy data key, dead service URLs), the stand-in model on 18143 calling `order_place` over `POST /chat/turn`. First live proof of `order-account`: unpaired, the card read `ACCOUNT  Hyperliquid · not paired`; with a seeded testnet pairing, `ACCOUNT  Hyperliquid testnet · main · 0x12…cdef`; after the account moved under the open card, a typed yes over `POST /chat/approve` failed the row with `order_account_changed` and no execution receipt. The model's `order_place` schema had no `approved_account`. `approvals list` listed a parked order card and `om deny` answered it. Not driven: `order_twap`, `order_place_polymarket`, a real pairing, a yes that places an order. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261219/r1/` (`http/04-order-unpaired.txt`, `http/05-order-paired.txt`, `http/06-order-account-changed.txt`, `cli/01-approvals-panel-card.txt`).*

*Re-driven 2026-12-02 (nightly), tree `3d72c81c6f` (origin/main, v0.501.0+internal), guest lane on 18152 through `bootstrap.internal.ts`. First live proof of the `scope` kind (#2828 follow-ups): an engine start filed `scope_ask_<id>`, listed as `scope` with `1 pending: 1 scope`; `deny` resolved it, a second `deny` was refused, `approve` was refused by the harness guard. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261202/r1/` (`cli/51-*`, `cli/53-*`, `cli/56-*` to `cli/62-*`).*

*Re-driven 2026-12-01 (nightly), tree `0cdd5aa108` (origin/main, v0.501.0+internal), guest lane on 18150 through `bootstrap.internal.ts`. `approvals list --format json` `[]`; first live proof of #2404's multi-id `deny`, which stops at the first unknown id (JSON and text). Source only: the draft row's staged time and agent. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261201/r1/` (`cli/approvals.txt`, `cli/deny2.txt`, `cli/deny2t.txt`).*

*Re-checked 2026-11-22 (nightly), tree `01482928a5` (origin/main, v0.496.0+internal), guest lane on 18188 through `bootstrap.internal.ts`. `approvals list --format json` answered `[]` on a lane with no pending row. Nothing else re-driven. (`cli/33-approvals.out`.) Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261122/r1/`*

*Re-driven 2026-11-21 (nightly), tree `3c4839c59d` (origin/main, v0.496.0+internal), guest lane on 18188 through `bootstrap.internal.ts`. Read-only: `approvals list` `No pending approvals.`, `--kind bogus` exit 2 naming `chain | mcp | grant | draft | proposal | repo`, `approvals show nope` and `approve nope` exit 2 `nope is not an approval id`. Not re-driven: a real row, the stream frames, the money and chain paths. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261121/r1/` (`cli/74-*`).*

*Re-driven 2026-11-15 (nightly), tree `5a4cb146d4` (origin/main, v0.495.0+internal), guest lane on 18185 started through `bootstrap.internal.ts`, booted with no guest 429. Read-only: `approvals list` `No pending approvals.`, `approvals ls --format json` `[]`, `--kind bogus` exit 2 now naming six kinds (`repo` is new since #2450), `--kind repo --format json` `[]`, `approvals show nope`, `approve nope` and `deny apr_doesnotexist` each exit 2, `GET /rpc/v1/approvals/inbox` with six `byKind` zeros and `GET /rpc/v1/approvals` `{"approvals":[]}`. Not re-driven: seeded rows, `deny` on a real row, the stream frames. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261115/r1/` (`cli/06-approvals.txt`).*

*Re-driven 2026-11-11 (nightly), tree `0ad4768f66` (origin/main, v0.494.0), guest lane on 18181, booted with no guest 429. `approvals list --format json` on an empty home is `[]`; a badge's room knock over MCP listed as `apr_…  grant  <expiry>  <badge> asks: read #vom-room` under `1 pending: 1 grant`; `om agent grants deny <id>` resolved it (`resolvedBy: cli`) and the list read `No pending approvals.` Not re-driven: `om approve` and `om deny`, the stream frames, tool and order cards. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261111/r1/`.*

*Re-driven 2026-11-10 (nightly), tree `c9bc93a355` (origin/main, v0.493.1), guest lane on 18143, booted with no guest 429. `approvals list` on a fresh home (`No pending approvals.`). Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261110/r1/` (`cli/approvals.txt`).*

*Re-driven 2026-11-09 (scheduled maintenance), tree `0d3d29cd27` (origin/main, v0.493.0), bare lane on 18145 (dummy `OM_API_KEY`, dead service URLs) with a scripted fake model on 18144. `approvals list` `No pending approvals.`, `--kind bogus` exit 2, `approve nope` exit 2. Evidence: `http://127.0.0.1:8098/verify-om-maint-20261109/r1/`.*

*Re-driven 2026-11-09 (nightly), tree `5bfa0ccf6` (origin/main, v0.492.0), guest lane on 18143, booted with no guest 429. `approvals list` `[]` only. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261109/r1/` (`cli/45`).*

*Re-driven 2026-11-08 (nightly), tree `5590b4d1c` (origin/main, v0.492.0), guest lane on 18141, booted in 2 s with no guest 429. `approvals list --format json` `[]` on a fresh lane. Not re-driven: the seeded rows, `approve`/`deny` and the stream frames. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261108/r1/` (`cli/65`).*

*Re-driven 2026-11-07 (nightly), tree `05f450fc5` (origin/main, v0.492.0), guest lane on 18141, booted with no guest 429, refusals only: `approvals list --format json` `[]`, `--kind bogus` exit 2 naming the five kinds, `approve nope` and `deny nope` exit 2 `nope is not an approval id`. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261107/r1/` (`cli/30-33`).*

*Verified: 2026-11-06 (nightly), tree `50fcc594b` (origin/main, v0.492.0; #2253, #2255, #2274, #2316, #2321, #2329, #2334, #2337, #2338, #2340, #2344), guest lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), booted at 19:18Z with no guest 429. Driven: `approvals list` empty, `--kind bogus`, `approve nope`, `approve`/`deny apr_doesnotexist`, `GET /rpc/v1/approvals/inbox`; two rows seeded into the lane's ledger (an MCP `room_delete` card and a carded `order_place` `tool_call`), listed, `om approve` refused on both from this auto-approve session, `om deny` on both, the list empty again, and `approval_changed`/`approval_resolved` on `/events/v1`. Not driven: a successful `om approve`, `answer_on_card`, `approval_typed_mismatch`, chain requests, the messenger fan-out, om chat's cards. Evidence: `http://127.0.0.1:8098/vom-nightly-20261106/r1/` (`cli/appr-*`, `approvals.sse`).*

Every card om raises (an MCP tool call that needs a yes, a chat card that parked,
a Firecrawl offer, an agent's room-access knock, an MCP chain request) is one row
in a single approval ledger in the home's database. `om approvals list` shows
the pending rows of seven kinds, and `om approve <id>` or `om deny <id>` answers
one from the terminal. The first answer wins on every surface, and the stream
announces each change. A card that can move money is answered only on its own
card, and a chain request only at an interactive terminal.

## Sub-features

- `inbox-read`: `om approvals list
  [--kind chain|mcp|grant|draft|proposal|repo|scope] [--format json]` (alias `om approvals ls`), `om approvals show <id>` for one
  card, `GET /rpc/v1/approvals/inbox` with `{items, counts}` per kind, and
  `GET /rpc/v1/approvals` with the raw ledger list `{approvals}`. The `repo`
  kind (#2450, `runner/approvals/inbox.ts:21`) lists a coding agent's repo
  grants, which only a plug-in supplies; it is always empty on a fresh lane.
- `answer`: `om approve <id>` and `om deny <id>` resolve a ledger row by its
  `apr_…` id. An unknown id is refused with exit 2. Since #2404 `om deny`
  takes several ids (`deny <approvalIds...>`) and answers each in order, one
  line or JSON document per id. Since #2884 a refused id no longer stops the
  rest (live 2026-12-30): a list holding one answered id (`Approval apr_… already
  resolved by cli.`), one unknown id (`apr_doesnotexist is not an approval id`)
  and two pending ones denied both pending ones and exited 2.
  `om approve` still takes one.
- `scope-ask` (live 2026-12-02): an engine agent's start files one ask per package and optional scope before it runs (see [agents-cli-and-tui.md](agents-cli-and-tui.md) `package-scopes`). `approvals list` prints `scope_ask_<id>  scope  -  vom-engine asks for watches:write` and `1 pending: 1 scope`; JSON `{kind:"scope", id, summary, createdAt, expiresAt:null, package, scope}`. `om deny <id>` prints `denied <id>`; a second answer is exit 2 `<id> is not a pending scope ask.` The next start files a fresh ask. `om approve <id>` grants the scope (`approved <id>: granted <scope> to <pkg> <ver>`, source) and is atomic: a lost race is `scope_ask_not_pending` (source).
- `draft-stager` (#2404, source only): `approvals list` prints a draft row as
  `<id>  draft  <when it was staged>  <agent>  <summary>`
  (`cmd/approvals.ts:110-115`); other kinds keep their expiry. Staging a draft
  needs a room agent.
- `harness-refusal`: `om approve` refuses when its process ancestry is an
  auto-approve harness (`assertApprovalCliHasHuman`, `cmd/approvals.ts`). `om
  deny` has no such door.
- `money-card` (#2344, source only): `om approve` on a `tool_call` row that
  reaches capital is `answer_on_card`; a card with a typed size is
  `approval_typed_mismatch` (`refuseCapitalYesOffCard`,
  `runner/approvals/wire.ts:107-125`).
- `order-account` (#3027, live 2026-12-19): an `order_place`, `order_twap` or
  `order_place_polymarket` card has an `ACCOUNT` row: `Hyperliquid · main ·
  0x12…cdef`, `Hyperliquid testnet · …` on testnet, `Polymarket · deposit
  wallet · …`, or `<venue> · not paired`. The row reads the paired account's
  settings when the card is shown (`hyperliquid:account_address`, else
  `hyperliquid:address`; `polymarket:funder_address`) and stores it in the
  row's `meta_json.orderAccount`. The yes writes `approved_account`; if the
  account moved in between, the handler refuses `order_account_changed`
  (`the Hyperliquid account changed after the card; nothing was placed.`,
  hint `Ask again to raise a fresh card.`) before any vault, signer or venue
  call. The model's schema leaves `approved_account` out. CLI, MCP and
  unattended dispatches carry no binding. Source:
  `actions/orders/_order-account.ts`.
- `chain-request` (#2340, source only; raising one needs an MCP client that is
  not an auto-approve harness, `mcp/chain-approval-gate.ts:226-229`): a
  `chain_arm` row's card reads
  `Answer in your terminal: om approve <id>`; `om approve` is
  `terminal_required` off a TTY or with `--format json`.
- `stream`: `/events/v1` carries `approval_changed` and `approval_resolved` as
  rows open and close.
- `fan-out` (#2321, #2329, #2334): a card shows on every paired DM and every om
  chat window of its conversation and closes everywhere on one answer. Two
  `om chat` windows are live 2026-12-27: after one `om deny` both read
  `⌛ order_place declined in the terminal`. A paired DM is source only.

## How to get to it (user POV)

From a terminal, run `om approvals list` to see what waits for you, then
`om approve <id>` or `om deny <id>`. In om chat, `/approvals` brings back a card
you set aside. A card raised in a messenger DM shows the same id.

## Driving it with control-om

Preconditions: a lane the run started. The ledger is empty on a fresh lane, so
seed rows the way the product's own test does.

1. **The empty reads.** `control-om om -- approvals list` prints `No pending
   approvals.`; `--format json` prints `[]`; `--kind bogus` exits 2 with
   `--kind must be one of: chain | mcp | grant | draft | proposal | repo | scope`.
   `curl -s "$(control-om url /rpc/v1/approvals/inbox)"` returns
   `{"ok":true,"data":{"items":[],"counts":{"total":0,"byKind":{"chain":0,"mcp":0,"grant":0,"draft":0,"proposal":0,"repo":0,"scope":0}}}}`;
   `curl -s "$(control-om url /rpc/v1/approvals)"` returns
   `{"ok":true,"data":{"approvals":[]}}`.
2. **Unknown ids.** `approvals show nope`, `approve nope`, `approve apr_doesnotexist` and
   `deny apr_doesnotexist` each exit 2 with `<id> is not an approval id` and
   ``Run `om approvals list` to see pending ids.``
3. **Open the stream first.** `curl -sN --max-time 25 "$(control-om url
   /events/v1)" > approvals.sse &`.
4. **Seed rows.** A scratch Bun script outside the repo imports the worktree's
   `runner/db` (`openDb({home})`), `runner/approvals/ledger` (`ApprovalLedger`),
   `mcp/approval-gate` (`mcpApprovalRequest`) and `agent/consent-strip`
   (`consentStrippedArgs`), with `home` set to
   `.control-om/home-<port>/accounts/guest`. Open one
   `mcpApprovalRequest("room_delete", {room: "ops"}, "<run-id> delete #ops")`
   and one `kind: "tool_call"` row for `order_place` (the shape is
   `createChatCard` in `packages/cli/test/approvals-cli.test.ts`). Each `open`
   returns an `apr_…` id.
5. **List.** `approvals list` shows both rows with id, kind, expiry, tool and
   summary, then `2 pending: 2 mcp`. The MCP card expires 15 minutes out, the
   tool card 24 hours out.
6. **Approve from an agent session.** `approve <id>` exits 2 with `refusing to
   approve from an auto-approve harness (--permission-mode bypassPermissions)`
   and ``Run `om approve <id>` from a separate operator-controlled shell.`` on
   either row. That refusal is the expected result from any agent-launched run.
7. **Deny.** `deny <order id> --format json` returns the approval with
   `state: "denied"`, `resolvedBy: "cli"`, `kind: "tool_call"`; `deny <mcp id>`
   prints `denied <id> via cli`. `approvals list` is empty again.
8. **Stream.** `approvals.sse` holds two `approval_changed` and two
   `approval_resolved` events.

### An order card names its account (#3027)

1. Start the lane with a stand-in model that, on a cue, calls `tool_search
   {"names":["order_place"]}` and then `order_place` with `{"venue":
   "hyperliquid","asset":"BTC","side":"buy","order_type":"limit","size":
   {"mode":"base","value":0.01},"limit_px":60000}`. The fixture shape in
   `test/fixtures/approval-carrier/cards/fixtures.json` (`exchange`, `symbol`)
   fails the live schema with `invalid_input`.
2. `curl -sN -X POST "$(control-om url /chat/turn)" -d '{"message":"<cue>"}'`.
   The `tool.approval_request` frame's `summary` ends `ACCOUNT  Hyperliquid ·
   not paired`; its `challenge` is `type 0.01 to confirm (base-asset units)`.
3. Deny it (`POST /chat/approve {"approvalId":"apr_…","approve":false}`).
4. Pair without a venue: insert `hyperliquid:address`,
   `hyperliquid:account_address` and `hyperliquid:network` (`testnet`) into
   `settings` in the lane's `accounts/guest/om.sqlite` (`updated_at` is epoch
   ms). This is scaffolding; `om setup hyperliquid` needs a real account.
   Raise the card again: `ACCOUNT  Hyperliquid testnet · main · 0x12…cdef`.
5. Change `hyperliquid:account_address`, then `POST /chat/approve
   {"approvalId":"apr_…","approve":true,"typed":"0.01"}` answers 200. The row
   (`approvals`) is `failed` with `result_json` naming `order_account_changed`,
   and `execution_receipts` stays empty. The chat gets `[approval answered:
   order_place · failed · by web]`.

## Gotchas

- An `order_place` with the same arguments while one is pending re-shows that pending approval and its first card, even after the pairing changed (seen 2026-12-19). Deny it before raising a card that should read differently.
- The dashboard's Venues page shows `hyperliquid:address`, the signing key (`0x1...0abc` on 2026-12-19), while the card names `hyperliquid:account_address`, the account it trades for. With an API wallet the two differ.
- **`om approve` cannot succeed from an agent session.** The harness check runs
  before any store read, so `answer_on_card` and `approval_typed_mismatch` are
  unreachable from a run like this one. Proving them needs an operator shell.
- `approvals list` files a carded `tool_call` row under kind `mcp`; `deny
  --format json` on the same row says `tool_call` (README, known product gaps).
- A row seeded by a separate process lands in the database directly; the
  daemon announces it through its change feed, not at the moment of insert.
- Never seed a row through the operator's home. The script's `home` must be the
  lane's account directory.
