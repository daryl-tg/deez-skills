---
name: formal-hosted-mcp
description: "Model-check the hosted om MCP face (om.mcp.openmarket.xyz) with TLA+: key and access checks, request and data slots, the day cap, daemon forwarding, trade retries and scope gates; plus a credential-free probe of the live face. Use after a change under packages/cli/src/hosted or an om-chart-mcp ref bump."
---

# Formal check: hosted om MCP

The hosted face at `https://om.mcp.openmarket.xyz/` serves internal accounts. It is built from
openmarket-internal `packages/cli/src/hosted/` at the commit in om-chart-mcp's `monorepo.ref`, and it
runs as one replica under `Recreate`. This skill checks four parts of it with TLA+ and the TLC model
checker over every interleaving up to the bounds below, and probes the live face's public behaviour.
A pass covers the models at those bounds. It says nothing about code outside the coverage record,
the gateway, tharamine, the relay or the chart tab.

## Run

```sh
S=~/.claude/skills/formal-hosted-mcp
$S/bin/run-formal                                  # every configuration, about 20 s
$S/bin/run-formal refusal_shared_by_account        # one configuration
SHOW_TRACE=1 $S/bin/run-formal refusal_shared_by_account
$S/bin/probe-live                                  # the live face, no credentials, 8 checks
```

`run-formal` downloads a pinned portable JRE (Eclipse Temurin 21.0.13.1, macOS arm64 or Linux x64)
and `tla2tools.jar` v1.7.4 into `~/.cache/formal-om/` on first use and checks their sha256. Exit
status is 0 only when every configuration gives the result in `model/expected.tsv`.

`probe-live` sends eight unauthenticated requests and expects the dark om host's answers: `/healthz`
200, GET `/` and `/mcp` 404, POST `/directory` 404, POST `/mcp` 401 with and without a bearer, and the
four scopes `mcp:read mcp:chart mcp:trade mcp:alerts` in `WWW-Authenticate` and the resource
metadata. It never sends a real key. A FAIL means the deployed face no longer matches this file.

## Does my change touch the verified code?

```sh
git -C ~/Gitlab/om-chart-mcp show origin/main:monorepo.ref   # the deployed commit
git -C ~/github/openmarket-internal diff --stat 398438c011..origin/main -- packages/cli/src/hosted/auth.ts packages/cli/src/hosted/om-access.ts packages/cli/src/hosted/server.ts packages/cli/src/hosted/binding.ts packages/cli/src/hosted/data-day-cap.ts packages/cli/src/hosted/forward.ts packages/cli/src/hosted/trade.ts packages/cli/src/hosted/scope.ts packages/cli/src/hosted/catalog-face.ts
```

Only the functions in the coverage record matter. A diff elsewhere in those files does not.

## Key and access checks (`model/HostedAccess.tla`)

One account, two keys. A request is verified by the gateway probe (`CredentialVerifier`, 30 s cache,
stale answers for up to 300 s while the gateway fails and a pool entry is live), then on the om host
by the account's feature flag (`OmAccessGate`, admitted 60 s, refused 30 s, stale up to 10 min while
tharamine fails).

| Property | In plain words | Result |
| --- | --- | --- |
| `RevokedServedOnlyFromCache` | A revoked key is served only from a check made before the revocation. | pass |
| `NoServiceWithoutFlag` | An account whose flag was never on is never served. | pass |
| `ValidKeyNotRefusedForAnother` | A valid key of an admitted account is not refused because of another key. | **finding** |
| `RevokedNotServedStale` | A revoked key is not served past its 30 s check. | **finding**, by design |
| `FlagOffStopsAfterTtl` | Turning the flag off stops service once the 60 s answer lapses. | **finding**, by design |

Findings:

1. One key's refusal shuts out the whole account for 30 s. `OmAccessGate.answers` is keyed by
   account id, and `read` returns `admitted: false` for a 401 or 403 from tharamine
   (`KEY_REFUSED_STATUSES`), which `remember` stores for the account. A key revoked inside the
   verifier's 30 s cache triggers it once the access answer lapses, and every other key of the account
   is refused until the refusal lapses. Configuration `refusal_shared_by_account`; `refusal_per_key`
   (answers keyed by key) passes. Any other tharamine 4xx is remembered for the account the same way.
2. A revoked key keeps working for up to 300 s while the gateway fails (`auth.ts` stale grace).
   Configuration `revoked_gateway_outage`.
3. An account whose flag was turned off keeps working for up to 10 min while tharamine fails.
   Configuration `flag_off_tharamine_outage`.

Mutations: `revoked_without_gateway_probe` (trust the JWT claims without the probe) and
`never_flagged_without_access_check` (no `accessRefusal`) are violated.

| Model | Code |
| --- | --- |
| `VerifyOutcome`, `vcache` | `CredentialVerifier.verify` (`auth.ts`): `cache` 30 s, `rejected`, the stale answer on a transient failure |
| `AccessOutcome`, `acache`, `afresh` | `OmAccessGate.check`, `ask`, `read`, `remember` (`om-access.ts`) |
| `AccessByAccount` | `answers` and `inFlight` keyed by `accountId` |
| `Request` | `serveRequest` (`server.ts`): early `verify`, `accessRefusal`, then the request |

## Request and data slots (`model/HostedAdmission.tla`)

| Property | In plain words | Result |
| --- | --- | --- |
| `DataWithinCaps` | Market-data work never exceeds 4 per key and 6 per account at once. | pass |
| `DataCountsExact` | The data counters equal the work actually running, after failures too. | pass |
| `LiveWorkWithinRequestCap` | Work running for a key never exceeds its 8 request slots. | **finding** |

Finding: a cut request keeps its slots while its work runs, but only for 35 s
(`RequestHold.keepUntil`, `CUT_WORK_HOLD_MS`). Work that ignores its abort past that runs without a
request slot, so new requests start beside it. Data work stays bounded by its own slots
(`underDataSlot` releases only when the work settles); the gap is work outside them (chart reads,
screenshots, the daemon and workspace planes). Every such path I read honours its signal or has a
shorter deadline (15 s chart read), so this needs a read that ignores its signal. Configuration
`live_work_hold_bound`; `live_work_unbounded_hold` passes.

Mutations: `data_caps_check_split` (an `await` between the checks and the increments in
`underDataSlot`) and `data_counts_release_on_success_only` (release outside the `finally`) are
violated.

| Model | Code |
| --- | --- |
| `Enter`, `reqSlots` | `HostedRequestLimits.holdCaller` (`request-limits.ts`), 8 per key |
| `Start`, `Increment`, `SyncSlot` | `underDataSlot` (`binding.ts`): one `await` (`dayCap.ready`) before every check, none after |
| `Finish`, `ReleaseInFinally` | the `finally` in `underDataSlot`; `slot.leave` through `RequestHold.release` |
| `Cut`, `Bound` | `watchRequestCut`, `answerTrackedRequest`, `RequestHold.keepUntil` (`server.ts`) |

## The day cap (`model/HostedDayCap.tla`)

One account on one UTC day, one pod at a time (`Recreate`), restarts in between.

| Property | In plain words | Result |
| --- | --- | --- |
| `DayCapHolds` | An account is admitted at most 5,000 market-data calls a day. | pass only with clean loads and graceful stops |

Findings (`data-day-cap.ts`): `refusal` compares `used` with the limit whatever `load` says, and the
stored count joins `used` only when a load succeeds.

1. A failed store read counts from 0 in memory until a later flush's retry succeeds.
   Configuration `daycap_store_fault`.
2. A read slower than 500 ms (`DAY_COUNT_LOAD_WAIT_MS`) lets calls run counted from 0 while it loads.
   Configuration `daycap_late_load`.
3. A hard memory restart (`drainMs: 0`) loses up to 10 s of unflushed calls. Configuration
   `daycap_hard_stop`.

`daycap_refuse_unloaded` (refuse until the count is loaded) passes with all three. With a second
replica the per-pod counts would also merge by `$max`, undercounting; the chart runs one.

| Model | Code |
| --- | --- |
| `LoadOk`, `LoadFail` | `read`: `used += stored`, `written = stored`, or `load = "failed"` |
| `Call` | `underDataSlot`: `dayCap.ready` (bounded wait), `refusal`, `count` |
| `Flush` | `raiseDataCalls` with `$max` every 10 s, only for a loaded entry |
| `Stop`, `HardStop`, `Start` | the graceful `stop` flush; the memory guard's restart with `drainMs: 0`; a new pod |

## Daemon forwarding, trades and scopes (`model/HostedCalls.tla`)

| Property | In plain words | Result |
| --- | --- | --- |
| `TradeNeedsTradeScope` | `change` with a trade tool runs only for a key holding `mcp:trade`. | pass |
| `UnscopedNeverReachesDaemon` | A scope-less token never reaches the daemon. | pass |
| `ForwardStoredOnce` | One forwarded call takes effect once on the daemon, even when it is sent twice. | pass |
| `OneOrderPerIntent` | One trade intent places one order. | **finding** without an `idempotency_key` |

`forwardToDaemon` sends to the remembered device, and on `accepted_timeout` (no accept frame in 15 s)
forgets it, rediscovers and sends the same body again under a new request id, possibly to the same
daemon. A daemon that stalled past 15 s (stalls of 24 s were measured on the mini) receives both. The
second has no effect: a carded `change` finds its pending card (`approvals_pending_shape_idx`), a free
change is idempotent, and a `deposit` without `id` is deduped by a content hash
(`pushInboundEvent`, `actions/watch/push.ts`). Configuration `forward_stall` passes. The live
orchestration eval showed the content dedupe: the same note deposited twice answered
`"deduped": true` and the inbox grew by one.

Finding: a trade with no `idempotency_key` gets a fresh `otr_` request id per call (`trade.ts`), so a retry
   after `relay_uncertain` or a client timeout can place a second order. Configuration
   `trade_without_key`; `trade_with_key` passes, assuming the gateway dedupes on `requestId`.

Mutations: `forward_stall_without_content_dedupe` (no content hash on an inbound event),
`trade_scope_on_carrier` (judge the scope on `change` instead of the hosted name in
`faceScopeRefusal`) and `unscoped_daemon_without_check` (no `unscoped` refusal in `scopeGate`) are
violated.

| Model | Code |
| --- | --- |
| `SendFirst`, `AcceptTimeout`, `DaemonTakes`, `Lose` | `forwardToDaemon`, `wentAway`, `discoverTarget`, `sendRemoteOperation` (`forward.ts`) |
| `CallerKey` | `order_place`'s `idempotency_key` |
| `DaemonDedupes` | the pending-card index; `pushInboundEvent`'s content hash for a `deposit` |
| `TradeAttempt`, `uncertain` | `trade.ts`: `request_id = idempotency_key ?? otr_<random>`, `relay_uncertain` |
| `Gate`, `GateOnHostedName`, `UnscopedCheck` | `requiredHostedScope`, `scopeGate` (`scope.ts`), `faceScopeRefusal` (`catalog-face.ts`) |

## Bounds and assumptions

Access: two keys, one revocation, one gateway and one tharamine outage, one flag change. Admission:
one or two keys, three requests each, caps scaled down (request cap 2, data 1 or 2). Day cap: limit 2,
four calls, two restarts, one store fault, one hard stop. Calls: one forwarded call with one loss, up
to three trade attempts. Time is abstract: caches age and timeouts fire whenever the code allows.

Assumed, not modeled: the gateway rejects revoked keys and checks the JWT; tharamine answers the
flag per account; the relay routes only to the key's own account; the chart tab dedupes trades on
`requestId` and holds the envelope limits; the ingress sends a key to the one replica. Not covered:
the pool's create and dispose races, socket caps, the relay link pool, the tenant document's
last-writer-wins `replaceOne` (safe only with one replica), alert and watchlist create retries, and
the hosted chart writes.

## Reading a result

- A `pass` configuration that is violated is a bug in the change or a modeling error. Run it with
  `SHOW_TRACE=1` and map each step to the tables above. If the code can take the same steps, it is a
  bug: report the trace in the code's words. Never weaken a property or loosen the model to make it
  pass.
- A modeling error is a trace step with no code behind it, or one the code forbids. Fix the model,
  then rerun the mutation configurations, which must stay violated.
- A finding configuration that now passes means the code was fixed. Confirm the guard in the code,
  change its `expected.tsv` row to `pass`, and move the finding out of this file.
- A mutation configuration that passes means the property stopped detecting the guard.
- A `probe-live` FAIL after a deploy means the face changed: compare with `monorepo.ref` before
  trusting the models.

## Update the verification

When a hosted protocol changes on purpose, change the model, the configurations, `model/expected.tsv`
and the tables above in the same change. Keep the models free of comments; this file explains them.
Move the sync commit forward only after rerunning `run-formal` and `probe-live` against the new
deployed ref.

## Coverage record

| Repository | Sync commit | Files and functions |
| --- | --- | --- |
| openmarket-internal | `398438c011` (deployed by om-chart-mcp `897a5ad`, 2026-12-08) | `hosted/auth.ts`: `CredentialVerifier.verify` (cache, rejected, stale grace). `hosted/om-access.ts`: `OmAccessGate.check`, `ask`, `read`, `remember`. `hosted/server.ts`: `serveCounted`, `serveRequest` order, `RequestHold`, `watchRequestCut`, `answerTrackedRequest`, `CUT_WORK_HOLD_MS`. `hosted/request-limits.ts`: `holdCaller`, `leave`. `hosted/binding.ts`: `underDataSlot`. `hosted/data-day-cap.ts`: `ready`, `refusal`, `count`, `read`, flush, `stop`. `hosted/forward.ts`: `forwardToDaemon`, `wentAway`. `hosted/trade.ts`: request id, `relay_uncertain`. `actions/watch/push.ts`: `pushInboundEvent` content hash. `hosted/scope.ts`: `requiredHostedScope`, `scopeGate`. `hosted/catalog-face.ts`: `faceScopeRefusal` |
| om-chart-mcp | `897a5ad` | `monorepo.ref`; `charts/om-chart-mcp-internal/values.production.yaml`: one replica, `Recreate` |
