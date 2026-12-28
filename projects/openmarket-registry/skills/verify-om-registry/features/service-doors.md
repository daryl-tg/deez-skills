# Service doors

Other OpenMarket services call the registry with a service key: Enterprise reads its Indicator
catalog, the commerce service reads a seller's terms state and activates grants and sales, the
ledger posts package stats, and the paint checker posts verdicts. Each door admits only the
services on its own roster, and an Enterprise read carries the tenant it is for. The user service's
scorer reads rank facts and sends the week's rank board through two internal rank doors. The relay
reports a feed's held checks, refusals, appeals and plan ends through the feed events door. No door
hands a usage count to a service: the catalog's `downloads` is a place, and a receipt carries no
install count.

Re-driven 2026-12-29 on openmarket-registry `38ba492d` (two commits since `0547318a`; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside reported a newer CLI and could not connect; lane
18124): the 2026-12-28 scope again, and proved for the first time, three refusals: a sale of a
private package, a chain named by the off-chain commerce key, and a paint verdict on a yanked
version.
Re-driven 2026-12-28 on openmarket-registry `0547318a` (three commits since `579e9af6`; fresh
detached worktree, Bun 1.3.14; HTTP only, because Aside reported a newer CLI; lane 18112 for the
catalog; lanes 18098 and 18136 for the read backends): proved for the first time, the catalog's fall
back to an older version, the governed venues in an `exchanges` list, and `read-backends`. Not
driven: the search indexer's key and a real tharamine read.
Re-driven 2026-12-27 on openmarket-registry `579e9af6` (the same tree as 2026-12-26; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside reported a newer CLI; lanes 18170, 18164 and 18142):
proved for the first time, `paint-verdict`, `verify-url`, the commerce grants door's chain rule, the
mirror door's `published_at`, the ledger's stats write, and the service name in the registry's own
token. Not driven: `OM_REGISTRY_BACKEND_*` read routing and the search indexer's key.
Re-driven 2026-12-26 on openmarket-registry `579e9af6` (one commit since `364d63cd`; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside could not connect and also reported a newer CLI; lane
18166 with every roster env below set to one other key): proved for the first time, `rosters` and
the moderation key on the reports read. It corrected `sale-status` (feeds are sellable too) and the
refusal words of `enterprise-distribution`.
Re-driven 2026-12-25 on openmarket-registry `364d63cd` (14 commits since `3c5d19fc`; fresh detached
worktree, Bun 1.3.14; HTTP; lane 18194 with `orange`, `tharamine` and an on-chain commerce key
against one stub on 18196): proved for the first time, `scope-rename`, the feed events door's
`mailed` and `no_recipient`, the sale door's refusals and the Enterprise read of one version. It
corrected `catalog-support`: the wrun24 pair takes 1,024 settings. Limitations: only stubs for auth,
orange and tharamine; the lane with a custom feed-events roster did not run.
Re-driven 2026-12-24 on openmarket-registry `3c5d19fc` (the same tree as 2026-12-23; fresh detached
worktree, Bun 1.3.14; HTTP; lanes 18160 and 18100): proved for the first time, `sale-status`; what
each status does to a reader is in [Private packages](./private-packages-and-sharing.md)
`sale-access`.
Re-driven 2026-12-23 on openmarket-registry `3c5d19fc` (fresh detached worktree, Bun 1.3.14; HTTP;
lane 18160 with `orange:svc-orange,tharamine:svc-tharamine,kscript-backend:svc-exec` and a stub for
tharamine's reads): proved for the first time, `tier-delete` with its refusals, the entitlement's
`open`, and its 503 while tharamine does not answer. The 2026-12-22 scope passed again on its own
lanes, but for the lane with a custom feed-events roster, which did not run.
Re-driven 2026-12-22 on openmarket-registry `afd2964e` (fresh detached worktree, Bun 1.3.14; HTTP
only, because Aside still reported a newer CLI, 2.26.1220.1820 over the installed 2.26.1215.1717;
lane 18120 against one stub on 18122 for the relay, orange and the staff webhook): `feed-events` for
a hold, a refusal, an appeal and an idle warning, its repeat, and the 401, 403, 400 and 413; a
second lane (18194) with `OM_REGISTRY_FEED_EVENT_SERVICE_NAMES=orange` took the `orange` key and
refused `tharamine`; lane 18172 with no relay answered 404. `number_held` is from source.
Re-driven 2026-12-18 on openmarket-registry `106a0dfb` (fresh detached worktree, Bun 1.3.14; the
2026-12-17 lanes again with `OM_REGISTRY_RANK_KEY`, HTTP, and Aside's REPL for the browser steps):
on lane 18172, an install receipt for another account
(`{"recorded":…,"follows_granted":[],"edge":"<32 hex>"}`, no `install_accounts`) and for the owner
(exactly `{"recorded":false,"reason":"owner"}`); a service key on the seen mark 403 `owner_only`.
The 2026-12-17 scripts passed again (the catalog, entitlement, terms, admission, the Enterprise
scope refusal, the pinned agent's grant and its refund). Not driven: the catalog's `downloads` as
a place, and the internal rank doors (both from source).

Re-driven 2026-12-17 on openmarket-registry `25a32e59` (the same product tree as 2026-12-16; fresh
detached worktree, Bun 1.3.14; HTTP only, because Aside still reported a newer CLI,
2.26.1215.1717 over the installed 1.26.1126.1735; lane 18172 with the 2026-12-15 scope again):
proved for the first time, `enterprise-scope`.
Re-driven 2026-12-15 on openmarket-registry `7ddf6303` (two commits since `4da4467b`; neither
touches these doors; fresh detached worktree, Bun 1.3.14; HTTP only, because Aside still reported a
newer CLI, 2.26.1213.1715 over the installed 1.26.1126.1735; lane 18172 with the 2026-12-12
roster; lane 18180 restarted with `tharamine:svc-tharamine,orange:svc-orange`): the 2026-12-14
scope again, plus for the first time the tier rename door (`tier-rename` below).
Re-driven 2026-12-14 on openmarket-registry `4da4467b` (`src/` unchanged since the 2026-12-12 pass;
fresh detached worktree, Bun 1.3.14; HTTP only, because Aside still reported a newer CLI,
2.26.1210.2014 over the installed 1.26.1126.1735; lane 18172 with the 2026-12-12 roster; lane 18180
restarted with `tharamine:svc-tharamine,orange:svc-orange`): the 2026-12-12 scope, plus for the
first time the Enterprise distribution doors on a public Indicator (the association, the second
tenant's 409, the read and the other tenant's 403, the missing client id 400, the `orange` key's 403
`service_scope`, a tenant grant, the client-wide eligibility) and the retired seller status door's
410.
Re-driven 2026-12-12 on openmarket-registry `4da4467b` (one CI-only commit since `fc9fa4bf`; `src/`
unchanged; fresh detached worktree, Bun 1.3.14; HTTP only, with Bun `fetch` scripts, because Aside
still reported a newer CLI, 2.26.1210.2014 over the installed 1.26.1126.1735; lane 18160): the
entitlement door, the Enterprise catalog read with the `orange` key, the commerce terms read, and
the retract's 403 `owner_only` for a service key.
Re-driven 2026-12-11 on openmarket-registry `fc9fa4bf` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts, because Aside still reported a newer CLI; lane 18160 with the
service keys): the entitlement door, the enterprise catalog with its context header and the terms
door, and the retract's 403 `owner_only` for the service key.
Re-driven 2026-12-10 on openmarket-registry `f87db906` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts; no browser, since Aside still reported a newer CLI). Lane 18160: the
catalog with the `orange` key and an enterprise context, its 401 with no key and 403 `service_scope`
with the mirror key; entitlement on a public row (another account reads `"subjects":["public"]`, the
owner `["owner","public"]`), on a private row (403 for another account, `["owner"]` for its owner);
the terms read; a service key's retract (403 `owner_only`).
Re-driven 2026-12-09 on openmarket-registry `caeca839` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts and no browser, because Aside reported a newer CLI and the update is
the operator's call; lane 18160): the catalog read with its four refusals, the support envelope up
to and past 256 settings, the one-package read, the commerce terms door, the admission checks of the
stats, paint-verdict and mirror doors, and the pinned agent's grant activated, mirrored and
refunded.
Re-driven 2026-12-08 on openmarket-registry `3859a2f2` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lanes 18160 and 18164): the catalog read with the `orange` key, without one (401),
with the mirror key (403), with an account header beside the context and with a foreign group (400);
the support envelope at 2, 256, 257 and 1,024 settings and the one-package read; entitlement public,
private for another account (403) and the owner; commerce terms; the stats and paint-verdict doors'
admission (401, 403, 422); the pinned agent's grant activated, mirrored and refunded, and on the
community lane the buyer's agent tarball 403, 200, 403; a mirror publish to `@om-core`; and, new in
`3859a2f2`, a service key's install-receipt retract refused with 403 `owner_only`.
Re-driven 2026-12-07 on openmarket-registry `52176278` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lanes 18130 and 18134): the catalog read with the `orange` key, without one (401)
and with the mirror key (403), the support envelope at 2, 256, 257 and 1,024 settings, entitlement
on a public row and a private one, the terms read, a tiers door's refusals (403, 403), the pinned
agent's grant activated, mirrored and refunded, and on the community lane the buyer's agent tarball
(403, 200, 403).
Re-driven 2026-12-06 on openmarket-registry `5c7fcfd1` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lanes 18130 and 18134): the Enterprise catalog read with the `orange` key (200),
without a key (401) and with the mirror key (403 `service_scope`), the entitlement of a private
Indicator for another account (403) and its owner (200 `"subjects":["owner"]`), the commerce terms
read, `/v1/internal/tiers/rename` without a key and with the commerce key (403), and on the
community lane the pinned agent's grant: the buyer's agent tarball 403, `package-grants/activate` on
`@acme/combo-paid`, the agent's mirrored grant row, the tarball 200, `…/deactivate` with `refund`,
and 403 again. Managed activation is now in [Managed strategies](./managed-strategies.md). The rest
of the scope below was last driven on the date it names.
Last verified 2026-12-03 on openmarket-registry `83624184` (fresh detached worktree, Bun 1.3.14,
lane 18150 with the seed tokens, Indicators, watch packs, the key door and the four service keys;
lane 18152 with the community on, watch packs and the `orange` key). Scope: the Enterprise catalog
read and its refusals (no key, an account header beside the context, a foreign group), the support
envelope at 2, 256, 257 and 1,024 settings, the entitlement verdict on a public row, on a private
agent for another account and for its owner, the commerce terms read, the stats, paint-verdict and
mirror doors' answers to no key, to the commerce key and to their own key, and the package-grants
door's activate and refund for a pack that pins a private agent, read from the owner's grants and
from the buyer's tarball read. Limitations: sales, managed activation, stats, verdicts and mirror
writes, the Enterprise package and distribution routes, `/v1/internal/tiers/rename` and
`/v1/internal/sellers/:seller/status` were not driven with real bodies; a grant on a pack with no
agent pin was not driven on its own.

## Sub-features

- `enterprise-catalog`: `GET /v1/internal/enterprise/wrun/catalog` with `x-om-service-key` of a
  catalog service and `x-om-enterprise-context:
  {"kind":"enterprise","clientId","site","groups":["<site>:<clientId>:all"]}` answers
  `{"results":[…]}`: each public Indicator's `package`, version, kind, `displayName`, visibility,
  `sha256`, `wasmSha256` and `wrunMetadata`, with `access`, `support`, `eligibility`, `downloads`,
  `publisher` and `updatedAt`. From source, `downloads` is never a count: it is the row's place
  counted from the bottom of the week's order (`catalogOrdinals` in `src/server.ts`), and the
  `sort=downloads` cursor keeps its shape. No key answers 401 `service_key_invalid`; a key off the
  catalog roster answers 403 `service_scope`; an account header beside the context answers 400
  ("account and Enterprise contexts are mutually exclusive"); a group outside the tenant answers 400
  "invalid Enterprise context". When the newest version cannot run hosted, the row shows the newest
  older version that can (`1.1.0` for a package whose `2.0.0` is refused), with `q` and
  `sort=downloads` too; a yanked version is passed over, and when none runs the newest stays,
  `unsupported`. The one-version read still answers `2.0.0`. An Indicator that reads a governed
  venue is left out, also when an input's `exchanges` list names it (`cme`, any case): its
  one-version read and tarball answer 404 here, while the public read answers 200.
- `enterprise-scope`: an `x-om-enterprise-context` header on a route outside the WRun reads, such as
  `GET /v1/search`, answers 403 `service_scope` ("Enterprise context is scoped to WRun reads").
- `catalog-support`: each catalog row carries `support`, the hosted support envelope for the
  selected pair (`hosted-domain-wrun26-v1` executor, `titan-domain-wrun26-v1` renderer, since
  `93a3753c`). Its `decision.state` is `context_required` with no refusals at 2, 257 and 1,024
  settings, the publish gate's own cap; the wrun22 pair refused past 256. A plot 64 wide reads
  `context_required`, one 65 wide `unsupported` with `SUPPORT_LIMIT_EXCEEDED` at `lineWidth`. `GET
  /v1/internal/enterprise/wrun/packages/:scope/:name/:version` with the same headers answers one row
  with the same envelope; with an account header beside the context, or with no context, it answers
  400, and a missing package 404. A row's `displayName` is the package's title, and the short name
  when it has none. Its `…/tarball` for a package outside the tenant's own answers 403
  `{"error":"local_fetch_refused","reason":"not_own_package"}`.
- `entitlement`: `GET /v1/packages/:scope/:name/:version/entitlement` is a service surface (401 "the
  entitlement surface is a service surface" with no key). With `svc-orange` and `x-om-account-id` it
  answers
  `{"allow":true,"kind","visibility","open","yanked","sha256","wasm_sha256","execution","subjects"}`
  (`subjects` `["public"]` on a public row, `["owner","public"]` when its owner asks, `["owner"]`
  for the owner of a private one; `open` is `false` on a private row), and 403 `not_entitled` for
  another account on a private row. While tharamine's `member-tokens` is down and only a clan or
  group row could decide, it answers 503 `access_unavailable` ([Private
  packages](./private-packages-and-sharing.md) `access-unavailable`).
- `retract-refused`: a service key may not retract an install:
  `DELETE /v1/packages/@scope/name/<version>/install-receipt` with `x-om-service-key` answers 403
  `owner_only`, and an install receipt under a service key carries no `edge`
  ([Watch pack page](./watch-pack-and-trading-record.md) `receipt-retract`). No receipt carries
  `install_accounts`: another account's install receipt answers
  `{"recorded":…,"follows_granted":[],"edge":"<32 hex>"}`, and the owner's own exactly
  `{"recorded":false,"reason":"owner"}`. From source, a follow receipt carries none either.
- `commerce-terms`: `GET /v1/commerce/terms/:account` with the commerce key answers
  `{"required_version","accepted_version","url"}`; without a key, 401 ("the terms door is a service
  surface").
- `sale-status`: the package sale door takes the status `pending`, `live`, `paused` or `retired`;
  any other word (`ended`) answers 422 (`src/server/routes/package-sale-door.ts`). The door takes
  Indicators and feeds, and refuses any other package 409 `not_indicator` ("… is neither an
  Indicator nor a feed"), an unknown one 404 `unknown_package`, a seller who does not own it 403
  `not_owner`, one priced in its manifest 409 `priced_by_manifest`, an Indicator that is not hosted
  409 `not_hosted`, a bad package name 422, and an on-chain commerce key 403. A private package is
  refused 409 `package_private` ("make it public or unlisted first, then set its listing live").
- `scope-rename`: `POST /v1/commerce/scope-rename` with a commerce key and
  `{"seller_account_id","to","listing_ids":[…],"dry_run"?}` moves a seller's only scope, its sold
  Indicators included, to the seller's new username and answers
  `{"from":"sellco","to":"sellnew","moved":true}`; the same call again, or an account with no scope,
  answers `"from":null,"moved":false`. A dry run answers the same and moves nothing. The registry
  first asks tharamine to move the chart links: a failure answers 503 `relink_unavailable` ("… did
  not move this scope's chart links; retry shortly", or "refused to move …; email
  registry@openmarket.xyz"), the old name keeps serving, the new name's tarballs read 404, a publish
  answers 409 `scope_rename_in_progress`, and the same call later finishes the move. After it the
  old summary and tarball are 404, for good even when another account claims the old name. Refusals:
  no key or a bearer 401 `unauthorized`, an unknown key 401 `service_key_invalid`, a `tharamine` or
  on-chain key 403 `service_scope`, a bad `to` 422 `validation`, and 409 `scope_claimed`,
  `scope_reserved`, `scope_holds_feed`, `several_scopes`, `sale_missing` (a listing named that has
  no live or paused sale), `sale_backed_scope` (a live sale not named) and `scope_rename_conflict`
  (other bytes already sit at the new address) (`src/server/routes/scope-rename-door.ts`).
- `door-admission`: `POST /v1/internal/stats/packages` and `/v1/internal/paint-verdicts` answer 401
  with no key, 403 with another roster's key, and a validation error naming the missing fields
  with their own key and `x-om-account-id`. `POST /v1/internal/mirror/publish` answers 503 with no
  key (the bearer path's `verifier_not_configured`), 403 with another key, and 400 "expected
  multipart/form-data …" with its own.
- `paint-verdict`: `POST /v1/internal/paint-verdicts` with the `paint-verdict` key,
  `x-om-account-id` and `{"package","version","verdict"}` answers `{"ok":true,"written":true}`, and
  the package's reads then carry the verdict. A verdict whose weight does not match its numbers
  answers 422, a version that is not published 404 `version_not_found`, and another service's key
  403 `service_scope`. The ledger's stats write is [Managed strategies](./managed-strategies.md)
  `managed-stats`, and the mirror door's platform row [Catalog and search](./catalog-search.md)
  `search-api`. A verdict on a yanked version answers 409 `version_yanked`.
- `rosters`: each door admits the key names in its own env, a comma list that replaces the default:
  `OM_REGISTRY_FEED_EVENT_SERVICE_NAMES` (`tharamine`), `OM_REGISTRY_CATALOG_SERVICE_NAMES`
  (`orange,tharamine`), `OM_REGISTRY_LEDGER_SERVICE_NAMES` (`om-ledger`, the stats door),
  `OM_REGISTRY_PEN_SERVICE_NAMES` (`pen`, managed presence), `OM_REGISTRY_MIRROR_SERVICE_NAMES`
  (`mirror`), `OM_REGISTRY_MODERATION_SERVICE_NAMES` (`pim-moderation`, `GET /v1/admin/reports`) and
  `OM_REGISTRY_COMMERCE_SERVICE_NAMES` (`orange`: terms, sales, scope rename, grants and managed
  billing). With another name set, that key gets in and the default key answers 403:
  `service_scope`, or `forbidden` on the reports and mirror doors.
  `OM_REGISTRY_SOURCE_SERVICE_NAMES` (`kscript-backend,kscript-alerts`) works the other way: it
  limits those keys to the executor reads, and `GET /v1/me` answers them 403 "scoped to the executor
  read surface".
- `service-identity`: the token the registry signs for its own calls to orange names it in `sub`,
  `OM_REGISTRY_ORANGE_SERVICE_NAME` when set (`registry-n1` on a lane that set it).
  `om_registry_executor_reads_total{app,executor,outcome}` on `/metrics` counts each executor's
  reads by its key's name (`executor="kscript-backend",outcome="allow"`).
- `verify-url`: with `OM_REGISTRY_VERIFY_URL` set, an unknown bearer is checked by a request to that
  URL. `OM_REGISTRY_VERIFY_HEADER` names the header that carries it: with `x-api-key` the verifier
  receives the bare key there and no `Authorization` header.
- `grant-chains`: a commerce key that is not `orange` writes grants for an on-chain sale and must
  name its chain: no chain answers 400 `chain_required`, and one outside
  `OM_REGISTRY_COMMERCE_GRANT_CHAINS` 403 `chain_not_accepted`; with `solana:mainnet` listed that
  chain is taken. An entry that is not shaped `solana:<cluster>` stops the boot. The `orange` key is
  off chain and must name none: a chain answers `chain_not_allowed`.

- `pinned-agent-grant`: `POST /v1/commerce/package-grants/activate` with the commerce key and
  `{"package":"@acme/combo-paid","account_id":"acct-other","source":"purchase","expires_at":null,"txn_ref":"ord_n1","idempotency_key":"evt_n1"}`
  answers 200 with the pack's grant (`"action":"created"`). When the pack's latest version pins a
  private `agent-plugin` of the same owner, the agent gains a row for the buyer:
  `"rights":["discover","install"]`, `"granted_by":"package:@acme/combo-paid"`,
  `"provenance":"@acme/combo-paid@1.0.0 pins @acme/dip-thesis@1.0.0"`, in the owner's
  `GET /v1/packages/acme/dip-thesis/grants` and as an `add` in `…/grants/events`
  (`mirrorAgentGrants` in `src/server/routes/package-grants-door.ts`). With the community on, the
  buyer's tarball read of the agent turns 403 to 200, and the pack page links the agent for them.
  `…/deactivate` with `"reason":"refund"` ends the agent's row too (it gains `expires_at`), and the
  buyer reads 403 again.
- `enterprise-distribution`: with a `tharamine` key on the roster, the Enterprise app binds an
  Indicator to a tenant and reads its distribution. Every call sends `x-om-service-key` (another
  roster name answers 403 `service_scope`: "distribution requires tharamine", "distribution
  association requires tharamine" or "client-wide eligibility requires tharamine"),
  `x-om-account-id` (the owner) and `x-om-distribution-client-id` (missing: 400 `bad_request`,
  "trusted distribution tenant is required"). `PUT
  /v1/internal/enterprise/wrun/packages/:scope/:name/distribution-association` with no body answers
  `{"clientId","boundBy","boundAt"}`; another tenant then answers 409
  `distribution_association_conflict`. `GET …/distribution` answers
  `{"association","package","visibility","grants","events","publicAccessPossible"}`, and another
  tenant 403 `distribution_tenant_mismatch`. `PUT …/distribution/grants` with
  `{"target":{"kind":"tenant"},"rights":["discover","install"],"expiresAt":null}` answers
  `{"kind":"saved","grant":{…,"subject":{"type":"tenant","id":"<clientId>"}}}`. `GET
  …/:version/client-wide-eligibility`, with no account header, answers the version's `sha256`,
  `wasmSha256` and a `reason`.
- `seller-status-retired`: `POST /v1/internal/sellers/:seller/status` answers 410
  `seller_status_push_retired` to anyone, key or not ("the registry no longer stores seller status;
  it is read live from the money service"; `upsertSellerStatusDoor` in `src/server.ts`).
- `tier-rename`: `POST /v1/internal/tiers/rename` with
  `{"owner_account_id","from_label","to_label"}` renames an owner's group on its Indicator grants
  (`renameTier` in `src/server/routes/access-api.ts`). It takes only the `tharamine` key, and like
  every service-key call it also needs `x-om-account-id` (any value). A group grant on an Indicator
  stored as `u:acct-dev:vip` moves to `u:acct-dev:gold` (`{"updated":1}`; second view: the
  package's `GET …/grants` reads `"subject_label":"gold"`), and the same call again answers
  `{"updated":0}`. Refusals: no key, or the `orange` key, 403 `forbidden` ("the tier rename door is
  the platform's (tharamine)"); an unknown key 401 `service_key_invalid`; the `tharamine` key with
  no `x-om-account-id` 400 ("'X-OM-Account-Id' is required with a service key"); the same label
  twice 400; a reserved label 400 ("to_label: 'all' is a reserved label").
- `tier-delete`: `POST /v1/internal/tiers/delete` with `{"owner_account_id","label"}`, the
  `tharamine` key and `x-om-account-id` removes that group's grants from the owner's Indicators and
  answers `{"removed":1}`, then `{"removed":0}`. No key, or the `orange` key, 403 `forbidden` ("the
  tier delete door is the platform's (tharamine)"); an unknown key 401 `service_key_invalid`; no
  `owner_account_id` 400.
- `rank-doors`: driven 2026-12-20 on `f02f15fd` and again 2026-12-22 on `afd2964e` ([Catalog and
  search](./catalog-search.md) `rank-doors`). `POST /v1/internal/rank-facts` with `{"names":[…]}` (1 to
  200 `@scope/name`) answers `{"items":[{"asked","name","owner","listed","priced","buyers"?}]}`,
  following renames; a bad body 400 `bad_request`, a failed label read 503
  `rank_facts_unavailable`. `PUT /v1/internal/rank-board` takes the same strict body as the admin
  door ([Admin moderation](./admin-moderation.md) `rank-board`) and answers `{"ok":true}`, or 400
  `invalid_rank_board`. Both take only a key on the `rank` roster (`OM_REGISTRY_RANK_SERVICE_NAMES`,
  default `rank`) and answer 404 under `NODE_ENV=production` (`createRankDoorRoutes` in
  `src/server/routes/rank-door.ts`).
- `feed-events`: `POST /v1/internal/feed-events` with a key on the
  `OM_REGISTRY_FEED_EVENT_SERVICE_NAMES` roster (default `tharamine`), `x-om-account-id` and exactly
  `{"address","owner","kind","at","detail"?}` answers 202 `{"ok":true,"duplicate":false}`; the same
  address, kind and `at` again answers `"duplicate":true`. For the kinds that start a wait
  (`idle_warned` driven) the answer also says what became of the creator's mail: `"mailed":true`,
  and a repeat sends no second mail; `"mailed":false`, and a repeat sends it again; or
  `"mailed":false,"no_recipient":true` when orange says it has nobody to mail. An orange answer that
  cannot be read (500 or `{}`) is `"mailed":false` and a repeat within a day does not call orange,
  since the mail may have gone. A `check_held` answer has no `mailed`. `until` goes inside `detail`.
  Kinds: `check_held`, `number_held`, `check_refused`, `check_appeal`, `idle_warned`, `plan_ended`.
  A hold or an appeal puts the feed in the admin queue ([Admin moderation](./admin-moderation.md)
  `held-checks`) and posts the staff notice "Feed held by the checks: …"; every kind but an appeal
  mails the creator through orange's `creator-notices`. Refusals: no key 401, another service's key
  403 `service_scope`, no account header or an extra key 400, over 16 KB 413. Without
  `FEEDS_RELAY_ORIGIN` the door is 404 (`src/feeds/staff/feed-events.ts`).
- `read-backends`: `OM_REGISTRY_BACKEND_PACKAGES` and `OM_REGISTRY_BACKEND_SCOPES` take `mongo` (the
  default), `shadow` or `tharamine`; another value stops the boot, and so does `shadow` with no
  `THARAMINE_READ_URL` and door key. A good boot logs `registry: read backends = packages:shadow
  scopes:shadow aliases:mongo`. Against a stub that lacks the package route, `shadow` still answers
  from the registry's own store (404 `not_found` for an unknown name) and `tharamine` answers 503
  `read_unavailable`. A read the other service does answer, and the search indexer's key: live
  verification pending.

## How to get to it (user POV)

- None: these are service-to-service routes. People see their effects in the catalog, the
  marketplace and the Enterprise app.

## Driving it with control-om-registry

Preconditions:

- A lane started with `OM_REGISTRY_SERVICE_KEYS="orange:svc-orange,om-ledger:svc-ledger,paint-verdict:svc-paint,mirror:svc-mirror"`
  and `REGISTRY_WRUN_KINDS=on`. The boot log prints `service door enabled (orange, om-ledger,
  paint-verdict, mirror)`. The roster names are the defaults (`orange` for commerce and catalog,
  `om-ledger`, `paint-verdict`, `mirror`).
- For `enterprise-distribution`, add `tharamine:svc-tharamine` to `OM_REGISTRY_SERVICE_KEYS`.
- A public Indicator published ([Publish a package](./publish-a-package.md)). `$CR doctor` passes.

- **Catalog.** `curl -sS $O/v1/internal/enterprise/wrun/catalog -H 'x-om-service-key: svc-orange' -H 'x-om-enterprise-context: {"kind":"enterprise","clientId":"CLI-acme","site":"app.acme.test","groups":["app.acme.test:CLI-acme:all"]}'`
  names `@acme/vol-bands`. Repeat without the key, with `svc-mirror`, with
  `-H 'x-om-account-id: acct-dev'`, and with a foreign group.
- **Support envelope.** Publish four sheets whose outputs use `panel: "overlay"`, with 2, 256, 257
  and 1,024 settings (`makeWrunMetadata({outputs, params})`; the caps fixtures in [Publish a
  package](./publish-a-package.md) with these outputs), and one with a plot 65 wide. Read each row's
  `support.decision` from the catalog (its `limit` is at most 50): the four read `context_required`
  and the wide one `unsupported` at `lineWidth`. Give the wide sheet a package name of its own:
  published as a newer version of one that runs, it is hidden by the older version.
- **Fall back.** Publish `@acme/<name>` 1.0.0 that runs, then 2.0.0 with an `option-contract` input
  with `host_fill`. The catalog row reads `1.0.0` and `context_required`;
  `…/wrun/packages/acme/<name>/2.0.0` still reads 2.0.0.
- **Entitlement.** `curl -sS $O/v1/packages/acme/<name>/1.0.0/entitlement -H 'x-om-service-key: svc-orange' -H 'x-om-account-id: acct-other'`
  on a public row (200 `"allow":true`) and a private one (403), then as `acct-dev` on the private
  one (200 `"subjects":["owner"]`).
- **Terms.** `curl -sS $O/v1/commerce/terms/acct-dev -H 'x-om-service-key: svc-orange'`.
- **Admission.** For each door, a bodyless `POST` with no key, then with `svc-orange` and
  `-H 'x-om-account-id: acct-dev'`, then with the door's key, the same account header and
  `-H 'content-type: application/json' -d '{}'`.
- **Paint verdict.** Publish an Indicator, take a verdict from `test/paint-verdict-door.test.ts`,
  and post it with `svc-paint`; then with `"version":"9.9.9"` and with `svc-orange`. Second view:
  `GET /v1/packages/<scope>/<name>`.

- **Distribution.** With `-H 'x-om-service-key: svc-tharamine' -H 'x-om-account-id: acct-dev' -H
  'x-om-distribution-client-id: CLI-acme'`, `PUT` the association, repeat it with `CLI-other`
  (409), `GET …/distribution` (and with `CLI-other`, 403), `PUT …/distribution/grants` with the
  tenant target. Second view: `GET …/distribution` lists the grant.

- **Pinned agent grant.** Publish the composite pack from
  [Watch pack page](./watch-pack-and-trading-record.md) with a price, under its own watch slug
  (`@acme/combo-paid`). Activate a grant for `acct-other` as above, read the agent's grants as the
  owner, then deactivate with
  `{"package":"@acme/combo-paid","account_id":"acct-other","source":"purchase","reason":"refund","txn_ref":"ord_n1","idempotency_key":"evt_n2"}`.
  For the buyer's side, run it on a lane with `OM_REGISTRY_COMMUNITY=1` and read
  `/tarballs/acme/dip-thesis/1.0.0.tgz` with `other-token` before, between and after.
- **Tier rename.** On a lane whose roster has `tharamine:svc-tharamine` and `REGISTRY_WRUN_KINDS=on`,
  publish an Indicator with `dev-token`, create the group `vip`
  ([Private packages](./private-packages-and-sharing.md) `groups`) and grant it on the Indicator.
  Then `curl -sS $O/v1/internal/tiers/rename -H 'x-om-service-key: svc-tharamine'
  -H 'x-om-account-id: svc' -H 'content-type: application/json'
  -d '{"owner_account_id":"acct-dev","from_label":"vip","to_label":"gold"}'` reads
  `{"updated":1}`; second view: the Indicator's `GET …/grants` with `dev-token`.
- **Tier delete.** Grant a group on an Indicator as in the tier rename, then `curl -sS
  $O/v1/internal/tiers/delete -H 'x-om-service-key: svc-tharamine' -H 'x-om-account-id: svc' -H
  'content-type: application/json' -d '{"owner_account_id":"acct-dev","label":"vip"}'` twice
  (`{"removed":1}`, `{"removed":0}`).
- **Scope rename.** On a lane with `THARAMINE_INTERNAL_URL` at a stub that answers `POST
  /api/v2/internal/packages/notify/scope-renamed` and `user-by-username`, publish a hosted Indicator
  as the seller and write its sale. `curl -sS $O/v1/commerce/scope-rename -H 'x-om-service-key:
  svc-orange' -H 'content-type: application/json' -d
  '{"seller_account_id":"<seller>","to":"sellnew","listing_ids":["lst_9"],"dry_run":true}'`, then
  without `dry_run` while the stub answers 500 (503), then while it answers 200. Second view:
  `/v1/packages/sellnew/<name>/summary` 200 and the old name 404.
- **Feed events.** On a lane with `FEEDS_RELAY_ORIGIN` and
  `OM_REGISTRY_SERVICE_KEYS="tharamine:svc-tharamine"`, post
  `{"address":"@lab/wind","owner":"acct-other","kind":"check_held","at":"2026-12-22T01:00:00Z","detail":{"category":"licensed data","note":"probe"}}`
  twice. Second view: the feed's row under "Held by the checks" on
  `/admin/reports`.

## Gotchas

- The paint-verdict roster name is fixed (`paint-verdict`); there is no env for it.
- The Enterprise catalog is 404 unless `REGISTRY_WRUN_KINDS` is on.
- The default sheet of `makeWrunMetadata` in `test/wrun-helpers.ts` uses `panel: "price"` for its
  outputs, and the hosted support check refuses that as non-canonical: every row built from it reads
  `unsupported` with `METADATA_UNSUPPORTED` at `outputs.N.panel` (`invalid-canonical-metadata`),
  whatever its settings count. Use `panel: "overlay"` to read the envelope itself.
- Every keyed call needs `x-om-account-id`: without it the mirror door answers 400
  `'X-OM-Account-Id' is required with a service key` before it checks the roster. With the
  mirror key, an account header and a form-encoded `-d '{}'` it answers 422 `invalid_manifest`
  ("'manifest' form field (JSON text) is required"); a JSON content type gives the 400
  "expected multipart/form-data" answer.
- From source, the mirror door refuses under `NODE_ENV=production`, and so do the rank doors (404).
- The catalog's `downloads` looks like a count but is a place; never read it as installs.
- A key is `name:secret` in `OM_REGISTRY_SERVICE_KEYS`; callers send only the secret.
- With the community off, an agent stays internal-only, so the buyer's tarball read answers 404
  even with the mirrored grant; read the owner's grants instead, or turn the community on.
- The Enterprise catalog refuses an `x-om-account-id` beside the Enterprise context: 400 "account
  and Enterprise contexts are mutually exclusive".
- A key named in `OM_REGISTRY_COMMERCE_SERVICE_NAMES` but not in
  `OM_REGISTRY_COMMERCE_OFFCHAIN_SERVICES` (default `orange`) is treated as an on-chain key: it
  opens the terms read, and every other door answers it 403 "is scoped to the commerce doors", the
  package-sale door "is not permitted on the package-sale door". Name it in both.
