# Service doors

Other OpenMarket services call the registry with a service key: Enterprise reads its Indicator
catalog, the commerce service reads a seller's terms state and activates grants and sales, the
ledger posts package stats, and the paint checker posts verdicts. Each door admits only the
services on its own roster, and an Enterprise read carries the tenant it is for.

Last verified 2026-11-29 on openmarket-registry `c263de6` (fresh detached worktree, Bun 1.3.14,
lane 18160 with `OM_REGISTRY_SERVICE_KEYS="orange:svc-orange,om-ledger:svc-ledger,paint-verdict:svc-paint,mirror:svc-mirror"`
and `REGISTRY_WRUN_KINDS=on`, seed token `dev-token`). Scope: the Enterprise catalog read with its
refusals, the commerce terms read, and the admission of the stats, paint-verdict and mirror doors
(no key, another roster's key, the door's own key with an empty body). Limitations: no door wrote
anything: package grants and sales, managed activation, stats, verdicts, mirror publishes, the
Enterprise package and distribution routes, `/v1/internal/tiers/rename` and
`/v1/internal/sellers/:seller/status` were not driven with real bodies.

## Sub-features

- `enterprise-catalog`: `GET /v1/internal/enterprise/wrun/catalog` with `x-om-service-key` of a
  catalog service and `x-om-enterprise-context: {"kind":"enterprise","clientId","site","groups":["<site>:<clientId>:all"]}`
  answers `{"results":[…]}`: each public Indicator's version, kind, `displayName`, visibility,
  `sha256`, `wasmSha256` and `wrunMetadata`. No key answers 401 `service_key_invalid`; a key off the
  catalog roster answers 403 `service_scope`; an account header beside the context answers 400
  ("account and Enterprise contexts are mutually exclusive"); a group outside the tenant answers
  400 "invalid Enterprise context".
- `commerce-terms`: `GET /v1/commerce/terms/:account` with the commerce key answers
  `{"required_version","accepted_version","url"}`; without a key, 401 ("the terms door is a service
  surface").
- `door-admission`: `POST /v1/internal/stats/packages` and `/v1/internal/paint-verdicts` answer 401
  with no key, 403 with another roster's key, and a validation error naming the missing fields
  with their own key and `x-om-account-id`. `POST /v1/internal/mirror/publish` answers 503 with no
  key (the bearer path's `verifier_not_configured`), 403 with another key, and 400 "expected
  multipart/form-data …" with its own.
- Writes through any door: live verification pending.

## How to get to it (user POV)

- None: these are service-to-service routes. People see their effects in the catalog, the
  marketplace and the Enterprise app.

## Driving it with control-om-registry

Preconditions:

- A lane started with `OM_REGISTRY_SERVICE_KEYS="orange:svc-orange,om-ledger:svc-ledger,paint-verdict:svc-paint,mirror:svc-mirror"`
  and `REGISTRY_WRUN_KINDS=on`. The boot log prints `service door enabled (orange, om-ledger,
  paint-verdict, mirror)`. The roster names are the defaults (`orange` for commerce and catalog,
  `om-ledger`, `paint-verdict`, `mirror`).
- A public Indicator published ([Publish a package](./publish-a-package.md)). `$CR doctor` passes.

- **Catalog.** `curl -sS $O/v1/internal/enterprise/wrun/catalog -H 'x-om-service-key: svc-orange' -H 'x-om-enterprise-context: {"kind":"enterprise","clientId":"CLI-acme","site":"app.acme.test","groups":["app.acme.test:CLI-acme:all"]}'`
  names `@acme/vol-bands`. Repeat without the key, with `svc-mirror`, with
  `-H 'x-om-account-id: acct-dev'`, and with a foreign group.
- **Terms.** `curl -sS $O/v1/commerce/terms/acct-dev -H 'x-om-service-key: svc-orange'`.
- **Admission.** For each door, a bodyless `POST` with no key, then with `svc-orange` and an
  account header, then with the door's key and `-d '{}'`.

## Gotchas

- The paint-verdict roster name is fixed (`paint-verdict`); there is no env for it.
- The Enterprise catalog is 404 unless `REGISTRY_WRUN_KINDS` is on.
- From source, the mirror door refuses under `NODE_ENV=production`.
- A key is `name:secret` in `OM_REGISTRY_SERVICE_KEYS`; callers send only the secret.
