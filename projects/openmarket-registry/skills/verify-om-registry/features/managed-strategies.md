# Managed strategies

A provider publishes a `managed-strategy` package: a listing that says which markets it trades,
its limits, its fee and how it runs. A subscriber's billing activates a subscription row, the
subscriber sets their size and venue address on it, and the provider's runner reads its roster of
subscribers and the event log of every change. Nobody else reads a provider's roster, and only the
provider sees the record's Fees, Subscribers and sample count.

Re-driven 2026-12-27 on openmarket-registry `579e9af6` (the same tree as 2026-12-26; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside reported a newer CLI; lane 18170 with the `om-ledger`
key and SSO): proved for the first time, `managed-record` with its owner-only rows, `managed-stats`,
the tarball's contents check and the arm's refusals. It corrected the gotcha about an arm with no
grant.
Re-driven 2026-12-26 on openmarket-registry `579e9af6` (one commit since `364d63cd`; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside could not connect and also reported a newer CLI;
lanes 18180 and 18166): proved for the first time, the activation's refusals: a package that is not
a managed strategy, a deleted one, and a call with no account header. The last corrected a gotcha.
Re-driven 2026-12-18 on openmarket-registry `106a0dfb` (fresh detached worktree, Bun 1.3.14; the
2026-12-17 lanes again with `OM_REGISTRY_RANK_KEY`, HTTP, and Aside's REPL for the browser steps):
the 2026-12-17 scripts on lanes 18172 and 18126 passed again (publish, activation, the arm, the
roster and its 403, state, heartbeat, presence, cancel, refund and expiry). Not driven: the
owner-only Fees, Subscribers and sample count of `managed-record` (from source).

Re-driven 2026-12-17 on openmarket-registry `25a32e59` (the same product tree as 2026-12-16; fresh
detached worktree, Bun 1.3.14; HTTP only, because Aside still reported a newer CLI,
2.26.1215.1717 over the installed 1.26.1126.1735; lanes 18172 and 18126 with the 2026-12-16 scope
again): proved for the first time, `managed-cancel`, `managed-refund` and `managed-expiry`.
Re-driven 2026-12-16 on openmarket-registry `25a32e59` (!361, the one `src/` commit since
`7ddf6303`; fresh detached worktree, Bun 1.3.14; HTTP only, because Aside still reported a newer
CLI, 2.26.1215.1717 over the installed 1.26.1126.1735; lane 18172 with the 2026-12-12 scope again;
lane 18126 with the `pen` key): proved for the first time, `managed-state`, `managed-heartbeat`,
`managed-presence` and the `provider_mismatch` refusal.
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

- `managed-publish`: a manifest with `"kind":"managed-strategy"` and a tarball of `om-package.json`,
  `README.md` and `managed/manifest.json` publishes with 200 on a seed-token lane with no switch of
  its own. The listing in `managed/manifest.json` carries `mode` (`autopilot`), `provider.id` (the
  publishing account) and `display_name`, `markets`, `limits`, `fee` and `assumptions`. `GET
  /v1/packages/:scope/:name` reads `"kind":"managed-strategy"`, and `/@scope/name` answers 200. A
  tarball with any other file, or with no `README.md`, answers 422 `invalid_managed_strategy`.
- `managed-activate`: `POST /v1/commerce/managed/activate` with the commerce service key, no
  bearer, and
  `{"package":"@scope/name","member_account_id","order_id","idempotency_key","expires_at":null,"source":"subscription"}`
  answers `{"subscription":{…,"state":"active","size_usd":null,"venue_address":null,"row_version":1,"source":"commerce","order_id"},"action":"created","extended":true,"idempotent_replay":false}`.
  The package's name is enough; no alias row (`script_id`) is needed.
- `managed-arm`: `PATCH /v1/packages/:scope/:name/managed/:account` under the subscriber's bearer
  with `{"size_usd":100,"venue_address":"0x<40 hex>"}` answers the row with both set and
  `"row_version":2`. Refusals: an account with no row on the package 404 `grant_not_found` ("no
  grant row for account 'acct-other' on @scope/name: grant access first"), a venue address with
  capitals or a size of 0 400, and a body whose `expected_row_version` is not the current one 409
  `conflict` with `current_row_version`.
- `roster`: `GET /v1/roster/:provider` under the provider's bearer answers
  `{"version":1,"cursor","entries":[{"provider_id","package","om_account_id","venue_address","size_usd","state","updated_at","expires_at","last_heartbeat_at","presence_expires_at"}]}`;
  another account answers 403 `forbidden` ("a provider may read only their own roster").
  `GET /v1/roster/:provider/events?since=0` lists every change: `created` by `service:billing`
  with the order id, then `updated` by the subscriber, each with its `row_version` and the entry
  as it stood (`createManagedRoutes` in `src/server/routes/managed.ts`).
- `managed-state`: `POST …/managed/:account/state` with `{"state":"killed","reason":"…"}` under the
  provider's bearer answers the row with `"changed":true`, and `"changed":false` when repeated. With
  no reason it answers 400 ("'reason' is required for active -> killed transitions"). A move the
  caller may not make (the subscriber asking for `lapsed`) answers 409 `invalid_transition` with
  `allowed_actors`. The roster's events list the change.
- `managed-heartbeat`: `POST …/managed/:account/heartbeat` under the subscriber's bearer answers
  `{"ok":true,"at","state":"active"}`; the provider gets 403 ("heartbeats accept the subscriber's
  own bearer only").
- `managed-presence`: `POST /v1/managed/presence` with a service key on the pen roster (`pen` by
  default), `x-om-account-id` and
  `{"provider_id","package","om_account_id","venue_address","pen_id", "connection_id","at"}` answers
  `{"ok":true,"expires_at"}` three minutes ahead, and the roster entry then carries
  `presence_expires_at`. Another venue address answers 409 `venue_mismatch`, another service's key
  403 `service_scope`. `DELETE` with the same body answers `"removed":true`.
- `managed-cancel`: `POST /v1/commerce/managed/deactivate` with the commerce service key and
  `{"package","member_account_id","order_id","reason":"cancel","idempotency_key"}` answers the row
  `"state":"lapsed"` with `expires_at` now and `"changed":true`; the same key again answers the same
  body with `"idempotent_replay":true`. `payment_failed` lapses the same way. The subscriber's next
  heartbeat answers `"state":"lapsed"`, which is how their om learns of it. A new activation answers
  `"action":"reactivated"` and the event reads `renewal`. Another reason answers 422 ("'reason' must
  be one of: cancel, payment_failed, refund"), a bearer 401 ("the managed billing door is a service
  surface"), an account with no row 404 `subscription_not_found` (`deactivate` in
  `src/server/routes/managed-door.ts`).
- `managed-refund`: the same call with `"reason":"refund"` answers `"state":"killed"`, and billing
  cannot undo it: a later activation answers 200 with the row still `killed` and
  `"killed_precedence":true`, and a later `payment_failed` answers `"changed":false`.
- `managed-expiry`: a row activated with an `expires_at` turns `lapsed` on its own within one sweep
  of that time (every 5 seconds; `OM_MANAGED_SWEEP_INTERVAL_MS`), and the events list it with
  `"actor":"system:expiry","reason":"expired"` (`src/managed-sweeper.ts`).

- `managed-record`: the package page's "Managed execution" section reads "No track record published
  yet." until the ledger posts stats. Then a table compares "Model (leader)" with "Realized
  (subscribers)": Return, Coverage, Win rate, Max drawdown and "Calls / samples". Only the signed-in
  owner reads the Realized sample count ("7") and the rows "Fees excluded $12.50" and "Subscribers
  n/a 3"; a visitor and another signed-in account read "n/a" for the samples and neither row
  (`isOwner` in `src/server.ts`, the `managedStats` table in `src/pages.ts`).
- `managed-stats`: `POST /v1/internal/stats/packages` with the `om-ledger` key and `x-om-account-id`
  stores the ledger's numbers: 200 `{"ok":true,"written":true}`, and `"written":false` when the same
  body comes again. An extra field answers 422 `validation` ("Unrecognized key"), an `as_of` more
  than five minutes ahead 422 `validation`, and an Indicator 409 `not_managed_strategy`.

## How to get to it (user POV)

- A provider publishes the strategy with `om publish`. A subscriber pays through the marketplace,
  then sets their size and venue in om. The provider's om runner reads the roster.

## Driving it with control-om-registry

Preconditions:

- A lane with both seed tokens and the commerce key:
  `OM_REGISTRY_SERVICE_KEYS="orange:svc-orange,pen:svc-pen"`. `$CR doctor` passes.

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
- **Heartbeat, presence, kill.** After the arm: the heartbeat with `other-token` and then
  `dev-token` (403); the presence write with `svc-pen`, then with another venue address (409) and
  with `svc-orange` (403), reading `presence_expires_at` in the roster, then its `DELETE`; the state
  change with no reason (400), with one, and again. Do the kill last.
- **Cancel, refund, expiry.** On a second package (`@acme/arb-two`), so the kill above does not hide
  them: `POST $O/v1/commerce/managed/deactivate` with the activation's two service headers and
  `{"package":"@acme/arb-two","member_account_id":"acct-other","order_id":"o1","reason":"cancel","idempotency_key":"k3"}`,
  the same body again, the subscriber's heartbeat, a new activation with a fresh key, the same call
  with `"reason":"refund"` and a fresh key, and one more activation (still `killed`). Then activate
  another account with `expires_at` four seconds ahead and wait 13 seconds. Second view: `GET
  $O/v1/roster/acct-dev/events?since=0` with `dev-token` lists every step.
- **Record.** Add `om-ledger:svc-ledger` to the service keys and SSO to the lane. Open
  `/@acme/funding-arb` ("No track record published yet."), post the body `statsBody()` builds in
  `test/managed-stats.test.ts` with this package's name and an `as_of` in the past, and post it
  again. Second view: the page signed out, as the owner, and as another signed-in account.

## Gotchas

- A `provider.id` that is not the publishing account fails the publish with 403
  `provider_mismatch` (`src/managed-strategy.ts`).
- The activation call needs no bearer; the service key is the caller, and `x-om-account-id` must be
  there (`svc` and `orange-outbox` both work): without it the answer is 400.
- On 2026-12-06 the provider also granted the subscriber the package (`POST …/grants`) before the
  arm. On 2026-12-09 the arm answered 200 with no grant before it, because the activation had
  already made the row. With neither an activation nor a grant it answers 404 `grant_not_found`
  (2026-12-27).
- Activating an Indicator answers 409 `not_managed_strategy` ("… the managed door serves only
  managed-strategy packages"), a deleted package 410 `package_deleted`, and an unknown one 404
  `unknown_package`.
