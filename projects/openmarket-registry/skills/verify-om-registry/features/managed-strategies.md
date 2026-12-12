# Managed strategies

A provider publishes a `managed-strategy` package: a listing that says which markets it trades,
its limits, its fee and how it runs. A subscriber's billing activates a subscription row, the
subscriber sets their size and venue address on it, and the provider's runner reads its roster of
subscribers and the event log of every change. Nobody else reads a provider's roster.

Re-driven 2026-12-12 on openmarket-registry `4da4467b` (one CI-only commit since `fc9fa4bf`; `src/`
unchanged; fresh detached worktree, Bun 1.3.14; HTTP only, with Bun `fetch` scripts, because Aside
still reported a newer CLI, 2.26.1210.2014 over the installed 1.26.1126.1735; lane 18160): publish,
activation through the commerce door, the arm, the roster with its events, and another account's
403.
Re-driven 2026-12-11 on openmarket-registry `fc9fa4bf` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts, because Aside still reported a newer CLI; lane 18160 with the
service keys): the publish, the activate, the grant, the arm, the roster with its 403 and the events
read.
Re-driven 2026-12-09 on openmarket-registry `caeca839` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts and no browser, because Aside reported a newer CLI and the update is
the operator's call; lane 18160 with the `orange` key): publish, the read and the page, activation,
the arm, the roster with its ten fields, the 403 for another account and the roster events. Settled:
the arm succeeds with no earlier grant from the provider.
Re-driven 2026-12-08 on openmarket-registry `3859a2f2` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lane 18160): publish, activation by package name, the grant, the arm, the roster,
another account's 403 and the events.
Re-driven 2026-12-07 on openmarket-registry `52176278` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lane 18130): the publish, activation by package name, the grant, the arm, the
roster naming `acct-other`, another account's 403 and the events read.
Last verified 2026-12-06 on openmarket-registry `5c7fcfd1` (fresh detached worktree, Bun 1.3.14,
curl; lane 18130 with seed tokens and
`OM_REGISTRY_SERVICE_KEYS="orange:svc-orange,…"`). Scope: the publish, the package read, the
billing door's activation (`"action":"created"`), the subscriber's size and venue address
(`row_version` 2), the provider's roster and events, another account's 403 on the roster, and the
package page's 200. Limitations: the state change (`…/managed/:account/state`), the heartbeat,
presence (`/v1/managed/presence`), cancel and refund, and the managed billing door's other writes
were not driven; the page was read only for its status, not its text.

## Sub-features

- `managed-publish`: a manifest with `"kind":"managed-strategy"` and a tarball of
  `om-package.json`, `README.md` and `managed/manifest.json` publishes with 200 on a seed-token
  lane with no switch of its own. The
  listing in `managed/manifest.json` carries `mode` (`autopilot`), `provider.id` (the publishing
  account) and `display_name`, `markets`, `limits`, `fee` and `assumptions`. `GET
  /v1/packages/:scope/:name` reads `"kind":"managed-strategy"`, and `/@scope/name` answers 200.
- `managed-activate`: `POST /v1/commerce/managed/activate` with the commerce service key, no
  bearer, and
  `{"package":"@scope/name","member_account_id","order_id","idempotency_key","expires_at":null,"source":"subscription"}`
  answers `{"subscription":{…,"state":"active","size_usd":null,"venue_address":null,"row_version":1,"source":"commerce","order_id"},"action":"created","extended":true,"idempotent_replay":false}`.
  The package's name is enough; no alias row (`script_id`) is needed.
- `managed-arm`: `PATCH /v1/packages/:scope/:name/managed/:account` under the subscriber's bearer
  with `{"size_usd":100,"venue_address":"0x<40 hex>"}` answers the row with both set and
  `"row_version":2`.
- `roster`: `GET /v1/roster/:provider` under the provider's bearer answers
  `{"version":1,"cursor","entries":[{"provider_id","package","om_account_id","venue_address","size_usd","state","updated_at","expires_at","last_heartbeat_at","presence_expires_at"}]}`;
  another account answers 403 `forbidden` ("a provider may read only their own roster").
  `GET /v1/roster/:provider/events?since=0` lists every change: `created` by `service:billing`
  with the order id, then `updated` by the subscriber, each with its `row_version` and the entry
  as it stood (`managedApi` in `src/server/routes/managed.ts`).
- State changes, heartbeat, presence, cancel and refund: live verification pending.

## How to get to it (user POV)

- A provider publishes the strategy with `om publish`. A subscriber pays through the marketplace,
  then sets their size and venue in om. The provider's om runner reads the roster.

## Driving it with control-om-registry

Preconditions:

- A lane with both seed tokens and the commerce key:
  `OM_REGISTRY_SERVICE_KEYS="orange:svc-orange"`. `$CR doctor` passes.

- **Publish.** From the driven worktree, build the tarball with `makePackageTarGz(manifest,
  [{name:"README.md",data:"# Funding arb\n"},{name:"managed/manifest.json",data:JSON.stringify(LISTING)}])`
  from `test/helpers.ts`, where `manifest` is
  `{"spec_version":"1.3","name":"@acme/funding-arb","version":"1.0.0","kind":"managed-strategy","description":"Managed funding-arb execution"}`
  and `LISTING` is the one in `test/managed-e2e.test.ts` with `provider.id` set to `acct-dev`.
  Publish it with `dev-token`.
- **Activate.** `curl -sS -X POST $O/v1/commerce/managed/activate -H 'x-om-service-key: svc-orange' -H 'x-om-account-id: orange-outbox' -H 'content-type: application/json' -d '{"package":"@acme/funding-arb","member_account_id":"acct-other","order_id":"ord_1","idempotency_key":"evt_1","expires_at":null,"source":"subscription"}'`.
- **Grant.** `POST $O/v1/packages/acme/funding-arb/grants` with `dev-token` and
  `{"account_id":"acct-other"}` (the 2026-12-06 run did this before the arm).
- **Arm.** `PATCH $O/v1/packages/acme/funding-arb/managed/acct-other` with `other-token` and
  `{"size_usd":100,"venue_address":"0xabababababababababababababababababababab"}`.
- **Roster.** `GET $O/v1/roster/acct-dev` with `dev-token`, then with `other-token` (403), then
  `GET $O/v1/roster/acct-dev/events?since=0` with `dev-token`.

## Gotchas

- From source, not driven: a `provider.id` that is not the publishing account fails the publish
  with `provider_mismatch` (`src/managed-strategy.ts`).
- The activation call needs no bearer; the service key is the caller. The test sends
  `x-om-account-id` too; the lane accepted the call with `orange-outbox` there.
- On 2026-12-06 the provider also granted the subscriber the package (`POST …/grants`) before
  the arm. On 2026-12-09 the arm answered 200 with no grant before it, so it needs none.
