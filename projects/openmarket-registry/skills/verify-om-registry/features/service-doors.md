# Service doors

Other OpenMarket services call the registry with a service key: Enterprise reads its Indicator
catalog, the commerce service reads a seller's terms state and activates grants and sales, the
ledger posts package stats, and the paint checker posts verdicts. Each door admits only the
services on its own roster, and an Enterprise read carries the tenant it is for.

Last verified 2026-12-02 on openmarket-registry `afb1b7c4` (fresh detached worktree, Bun 1.3.14,
lane 18150, which carried the seed tokens `dev-token` and `other-token`, Indicators, the guide,
watch packs, the key door, admin, reach, the service keys and the connector fixtures at once). Scope: the
Enterprise catalog read and its refusals (no key, another roster's key, an account header beside the
context, a foreign group), the support envelope at 2, 256, 257 and 1,024 settings, the one-package
read, the entitlement verdict on a public and a private row and with no key, the commerce terms read
with and without a key, and the stats, paint-verdict and mirror doors' answers to no key, to the
commerce key and to their own key. Limitations: no door
wrote anything: package grants and sales, managed activation, stats, verdicts, mirror publishes, the
Enterprise package and distribution routes, `/v1/internal/tiers/rename` and
`/v1/internal/sellers/:seller/status` were not driven with real bodies.

## Sub-features

- `enterprise-catalog`: `GET /v1/internal/enterprise/wrun/catalog` with `x-om-service-key` of a
  catalog service and `x-om-enterprise-context: {"kind":"enterprise","clientId","site","groups":["<site>:<clientId>:all"]}`
  answers `{"results":[…]}`: each public Indicator's `package`, version, kind, `displayName`,
  visibility, `sha256`, `wasmSha256` and `wrunMetadata`, with `access`, `support`, `eligibility`,
  `downloads`, `publisher` and `updatedAt`. No key answers 401 `service_key_invalid`; a key off the
  catalog roster answers 403 `service_scope`; an account header beside the context answers 400
  ("account and Enterprise contexts are mutually exclusive"); a group outside the tenant answers
  400 "invalid Enterprise context".
- `catalog-support`: each catalog row carries `support`, the hosted support envelope for the
  selected pair (`hosted-domain-wrun22-v1` executor, `titan-domain-wrun22-v1` renderer). Its
  `decision.state` is `context_required` with no refusals up to 256 settings, and `unsupported`
  past 256 (257 and 1,024 driven) with two refusals,
  `{"code":"SUPPORT_LIMIT_EXCEEDED","path":"params","feature":"params","target":"executor"}` and the
  same for `"renderer"`. `GET /v1/internal/enterprise/wrun/packages/:scope/:name/:version` with
  the same headers answers one row with the same envelope.
- `entitlement`: `GET /v1/packages/:scope/:name/:version/entitlement` is a service surface (401
  "the entitlement surface is a service surface" with no key). With `svc-orange` and
  `x-om-account-id` it answers `{"allow":true,"kind","visibility","yanked","sha256","wasm_sha256","execution","subjects"}`
  (`subjects` `["public"]` on a public row, `["owner"]` for the owner of a private one), and 403
  `not_entitled` for another account on a private row.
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
- **Support envelope.** Publish four sheets whose outputs use `panel: "overlay"`, with 2, 256, 257
  and 1,024 settings (`makeWrunMetadata({outputs, params})`; the caps fixtures in
  [Publish a package](./publish-a-package.md) with these outputs). Read each row's
  `support.decision` from the catalog: 2 and 256 read `context_required`, 257 and 1,024
  `unsupported` with the two `SUPPORT_LIMIT_EXCEEDED` refusals.
- **Entitlement.** `curl -sS $O/v1/packages/acme/<name>/1.0.0/entitlement -H 'x-om-service-key: svc-orange' -H 'x-om-account-id: acct-other'`
  on a public row (200 `"allow":true`) and a private one (403), then as `acct-dev` on the private
  one (200 `"subjects":["owner"]`).
- **Terms.** `curl -sS $O/v1/commerce/terms/acct-dev -H 'x-om-service-key: svc-orange'`.
- **Admission.** For each door, a bodyless `POST` with no key, then with `svc-orange` and
  `-H 'x-om-account-id: acct-dev'`, then with the door's key, the same account header and
  `-H 'content-type: application/json' -d '{}'`.

## Gotchas

- The paint-verdict roster name is fixed (`paint-verdict`); there is no env for it.
- The Enterprise catalog is 404 unless `REGISTRY_WRUN_KINDS` is on.
- The default sheet of `makeWrunMetadata` in `test/wrun-helpers.ts` uses `panel: "price"` for its
  outputs, and the hosted support check refuses that as non-canonical: every row built from it
  reads `unsupported` with `METADATA_UNSUPPORTED` at `outputs.N.panel`
  (`invalid-canonical-metadata`), whatever its settings count. Use `panel: "overlay"` to see the
  settings limit.
- Every keyed call needs `x-om-account-id`: without it the mirror door answers 400
  `'X-OM-Account-Id' is required with a service key` before it checks the roster. With the
  mirror key, an account header and a form-encoded `-d '{}'` it answers 422 `invalid_manifest`
  ("'manifest' form field (JSON text) is required"); a JSON content type gives the 400
  "expected multipart/form-data" answer.
- From source, the mirror door refuses under `NODE_ENV=production`.
- A key is `name:secret` in `OM_REGISTRY_SERVICE_KEYS`; callers send only the secret.
