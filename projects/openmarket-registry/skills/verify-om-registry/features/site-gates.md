# Site gates: terms, region and guest tier

Three switches change what the whole registry lets a caller write. The terms gate asks a
publisher to accept the current marketplace terms before a publish creates a listing. The geo
gate refuses every write from a blocked country or region, while reads stay open. A `guest` tier
account is not let in at all unless the registry allows guest publishing. A fourth switch,
internal-only mode, hides the public face: the site reads "Coming soon" and search is empty, while
exact-name reads and publishing stay open.

Re-driven 2026-12-28 on openmarket-registry `0547318a` (three commits since `579e9af6`; fresh
detached worktree, Bun 1.3.14; HTTP only, because Aside reported a newer CLI; the 2026-12-27 lanes):
the same scope again. In internal-only mode a hidden address now answers a browser with an HTML 404
page.
Re-driven 2026-12-26 on openmarket-registry `579e9af6` (one commit since `364d63cd`; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside could not connect and also reported a newer CLI; lane
18180 with `OM_BLOCKED_COUNTRIES=KP`, lane 18164 with internal-only mode, web tokens and
`OM_REGISTRY_PLATFORM_API_URL`): proved for the first time, which page posts the geo gate covers,
and what an internal bearer reads in internal-only mode. It corrected both: the gate does not cover
every write, and a platform bearer never opens the closed catalog.
Re-driven 2026-12-24 on openmarket-registry `3c5d19fc` (the same tree as 2026-12-23; fresh detached
worktree, Bun 1.3.14; HTTP; lane 18102 with internal-only mode and SSO, lane 18100 with the write
fence): proved for the first time, an internal session's view of internal-only mode and
`kscript-fence`. It corrected where a session's `internal` comes from. Not driven: a bearer whose
platform profile is internal.
Re-driven 2026-12-20 on openmarket-registry `f02f15fd` (fresh detached worktree, Bun 1.3.14; HTTP
only, because Aside still reported a newer CLI, 2.26.1218.1125 over the installed
2.26.1215.1717): proved for the first time `OM_BLOCKED_REGIONS` set by hand (lane 18148 with
`OM_REGISTRY_GEO_GATE=on OM_BLOCKED_REGIONS=US-TX`) and `internal-only` (lane 18136 with
`OM_REGISTRY_INTERNAL_ONLY=on` and no rank key). Not driven: an internal viewer's view of
internal-only mode (it needs a platform profile with `internal: true`), its sign-in (the lane had
no SSO), and the kScript write fence.
Re-driven 2026-12-16 on openmarket-registry `25a32e59` (!361, the one `src/` commit since
`7ddf6303`; fresh detached worktree, Bun 1.3.14; HTTP only, because Aside still reported a newer
CLI, 2.26.1215.1717 over the installed 1.26.1126.1735; lane 18180 with the 2026-12-12 scope again;
lane 18126 with `OM_REGISTRY_ALLOW_GUEST_PUBLISH=1`): the guest refused on a read too (`guest-tier`
corrected), and let in with the switch on.
Re-driven 2026-12-12 on openmarket-registry `4da4467b` (one CI-only commit since `fc9fa4bf`; `src/`
unchanged; fresh detached worktree, Bun 1.3.14; HTTP only, with Bun `fetch` scripts, because Aside
still reported a newer CLI, 2.26.1210.2014 over the installed 1.26.1126.1735; lane 18168):
`terms_required`, the acceptance and the publish after it, `region_blocked` for KP and UA-43, MY
through, a KP read 200, and the guest tier's 401.
Re-driven 2026-12-11 on openmarket-registry `fc9fa4bf` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts, because Aside still reported a newer CLI; lane 18168):
`terms_required`, the null `accepted_version`, the acceptance and the publish after it,
`region_blocked` for `KP` and `UA`/`43`, `MY` passing to the report door, the `KP` read and the
guest-tier publish (still 401).
Re-driven 2026-12-09 on openmarket-registry `caeca839` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts and no browser, because Aside reported a newer CLI and the update is
the operator's call; lane 18168): `terms_required` for both kinds, `accepted_version` null, the
acceptance, KP and UA-43 refused, US-43 and MY through to a 201 and a 200, a read from KP, the
owner's write from KP refused and the guest tier's 401. The acceptance takes the bare date
(`"version":"2026-09-10"`); `v2026-09-10` answers `terms_version_mismatch`.
Re-driven 2026-12-08 on openmarket-registry `3859a2f2` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lane 18168): `terms_required` for a seed key and a web token, then accepted;
`region_blocked` for KP and UA-43 on a report and a PATCH, US-43 and MY through, KP reads open; a
guest publish refused with 401.
Re-driven 2026-12-07 on openmarket-registry `52176278` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lane 18138): `terms_required` for a web token until the terms are accepted, the
publish handoff's terms checkbox and its 403 `terms_required` (proved for the first time),
`region_blocked` for KP and UA-43, US-43 passing, reads open, a KP `PATCH` refused, and the guest
tier's 401.
Last verified 2026-12-06 on openmarket-registry `5c7fcfd1` (fresh detached worktree, Bun 1.3.14,
curl; lane 18138 with `OM_REGISTRY_TERMS_GATE=on OM_REGISTRY_GEO_GATE=on OM_BLOCKED_COUNTRIES=KP`,
SSO and web tokens, and the seed tokens `dev-token` (pro) and `guest-token` (guest)). Scope: an
ontology-pack and an Indicator refused with 403 `terms_required`, `/v1/me` with no acceptance, the
acceptance, the Indicator then published; a report from KP and from UA region 43 refused with 403
`region_blocked`, the same report from US region 43 and from MY past the gate, a read from KP
answered 200, an owner's PATCH from KP refused; a guest-tier publish refused. Limitations: the
terms gate's checkbox on the browser forms, `OM_BLOCKED_REGIONS` set by hand, and
`OM_REGISTRY_ALLOW_GUEST_PUBLISH=1` were not driven.

## Sub-features

- `terms-gate`: with `OM_REGISTRY_TERMS_GATE=on` the boot log reads `terms gate ON:
  listing-creating routes need a current acceptance of v2026-09-10`. A publish from an account
  that has not accepted answers 403 `terms_required` ("accept the OpenMarket marketplace terms
  v2026-09-10 first (<origin>/marketplace/terms)") with `terms_version` and `terms_url`, for an
  ontology-pack as for an Indicator. `POST /v1/me/terms` with `{"version":"2026-09-10"}` answers
  200, and the same publish then answers 200 (`src/server/terms-gate.ts`). With the gate off
  (every other lane) a publish needs no acceptance. A web token is gated the same way. The browser
  publish handoff ([Publish a package](./publish-a-package.md) `web-publish-handoff`) shows the
  checkbox `terms_version` (value `2026-09-10`) while the account owes the terms; a
  `POST /publish/web` without it answers 403 with the payload `terms_required: accept the
  marketplace terms v2026-09-10 (…) to publish`, and with it the acceptance is recorded and the
  publish runs.
- `geo-gate`: with `OM_REGISTRY_GEO_GATE=on` the boot log reads `geo gate ON: blocks countries KP
  and regions UA-43,UA-14,UA-09,UA-40 on writes`: with `OM_BLOCKED_REGIONS` unset the four regions
  are the default. From source (`DEFAULT_BLOCKED_COUNTRIES` in `src/geo-gate.ts`), with
  `OM_BLOCKED_COUNTRIES` unset the countries are CU, IR and KP. A write whose `cf-ipcountry` is a
  blocked country, or whose `cf-ipcountry` and `cf-region-code` make a blocked region (`UA` and
  `43`), answers 403 `region_blocked` ("OpenMarket marketplace payments and publishing are not
  available in your region."): the report door and an owner's `PATCH` alike. The same region code
  under another country (`US`, `43`) passes the gate, and so does `MY`. The gate covers every `/v1`
  write and these page posts only: `/publish/web`, `/buy`, `/buy/checkout`, `/sell/start`,
  `/sell/onboard`, `/sell/list/…` and `/me/listings/…`; the page report form and the watch editor
  pass it (`GATED_PAGE_DOORS`). A read from a blocked country answers as usual (`src/geo-gate.ts`;
  the gate runs in `dispatch` before any route). `OM_BLOCKED_REGIONS` and `OM_BLOCKED_COUNTRIES`
  count only while `OM_REGISTRY_GEO_GATE=on`. `OM_BLOCKED_REGIONS` is a comma list of full ISO
  3166-2 codes and replaces the default four; an empty value keeps them. Live 2026-12-20 with
  `OM_BLOCKED_REGIONS=US-TX`: the boot log reads `geo gate ON: blocks countries CU,IR,KP and regions
  US-TX on writes`; `POST /v1/me/terms` with `cf-ipcountry: US` and `cf-region-code: TX` (or
  `US-TX`, taken whole) answers 403 `region_blocked`, `US` with `CA` and `UA` with `43` pass the
  gate (the default list is gone), `KP` is still refused, a `cf-region-code` with no `cf-ipcountry`
  is ignored, and `/v1/health` and the home page answer 200 from `US-TX`.
- `internal-only`: with `OM_REGISTRY_INTERNAL_ONLY=on` the boot log reads `registry: internal-only
  mode ON (OM_REGISTRY_INTERNAL_ONLY=on)` and the lane boots without `OM_REGISTRY_RANK_KEY` (each
  boot draws its own, so orders change per boot). Live 2026-12-20 for a seed-token caller: the home
  answers 200 "The OpenMarket registry Coming soon."; a package page and a scope page 404;
  `/watches`, `/agents`, `/indicators`, `/discover`, `/buy`, `/store` and `/seller` 404;
  `/v1/search` 200 with no rows; while a publish (200), the exact-name read
  `/v1/packages/acme/io-probe` (200), its tarball (200) and `/v1/health` (200) stay open. A web
  session is internal when orange's SSO exchange answered `"internal":true`: it sees the catalog,
  scope and package pages and search as usual, while an ordinary session reads "Coming soon" and
  404s like a visitor (live 2026-12-24). A web token counts on `/v1/search` alone: an internal
  person's lists the Indicators, an ordinary one's nothing. A key whose platform profile has an
  internal role (`QA`) reads like anyone else here, search empty and pages 404; that role opens only
  the exact read of an agent while the community is off ([Package details](./package-details.md)
  `internal-only`). Even an internal viewer sees Indicators only. From source, sign-in, `/me` and
  `/sell` stay open. The switch is a strict word: `on`, `off` or unset; anything else stops the
  boot. Each of those page 404s is the HTML page "Page not found" to a browser (live 2026-12-28).
- `guest-tier`: while `OM_REGISTRY_ALLOW_GUEST_PUBLISH` is not `1`, a seed token with
  `"tier":"guest"` answers 401 `unauthorized` ("a valid bearer token is required") on every route
  that needs a bearer, `GET /v1/me` as well as a publish: the verifier drops it (`src/auth.ts`).
  With the switch at `1` both answer 200.
- `kscript-fence`: `REGISTRY_KSCRIPT_WRITE_FENCE=on` prints a boot line and refuses a publish of
  kind `kscript` with 409 `kscript_write_fenced`. The kind `kscript-indicator` answers 410
  `kind_retired` with or without the fence, and so, from source, does `kscript-library`
  (`RETIRED_PACKAGE_KINDS` in `src/alert-share/kinds.ts`; the fence is `src/write-fence.ts`).

## How to get to it (user POV)

- A first-time publisher whose om says "accept the OpenMarket marketplace terms" opens
  `/marketplace/terms`, accepts, and publishes again.
- A person in a blocked region can browse and read packages, but a write (a report, a listing
  edit, and from source a publish) is refused with the region message.

## Driving it with control-om-registry

Preconditions:

- A lane of its own:
  `OM_REGISTRY_STATIC_TOKENS='{"dev-token":{"account_id":"acct-dev","tier":"pro"},"guest-token":{"account_id":"acct-guest","tier":"guest"}}' OM_REGISTRY_TERMS_GATE=on OM_REGISTRY_GEO_GATE=on OM_BLOCKED_COUNTRIES=KP $CR up`.
  It can share the SSO lane ([Sign-in and the account page](./sign-in-and-account.md)). Both
  switches are strict words: `on`, `off` or unset. `$CR doctor` passes.

- **Terms.** Publish `@acme/terms-probe` (an ontology-pack) and `@acme/terms-ind` (an Indicator,
  with `REGISTRY_WRUN_KINDS=on`) with `dev-token`: 403 `terms_required`. `GET /v1/me` reads
  `"accepted_version":null`. `POST /v1/me/terms` with the version, then publish again: 200.
- **Region.** `POST $O/v1/packages/acme/terms-probe/report` with
  `{"reason":"spam","details":"geo probe"}` and `-H 'cf-ipcountry: KP'`: 403 `region_blocked`.
  Repeat with `cf-ipcountry: UA` plus `cf-region-code: 43` (403), then with `US` plus `43` and
  with `MY`: these pass the gate and reach the report door, which answers 404 because the terms
  gate refused `@acme/terms-probe`. Aim them at a published package to see the report land.
  `GET /v1/packages/acme/terms-ind` with `cf-ipcountry: KP` answers 200, and `PATCH` of its
  visibility with `dev-token` and `KP` answers 403.
- **Guest.** `GET /v1/me` and an ontology-pack publish with `guest-token`: 401 `unauthorized`. On a
  lane with `OM_REGISTRY_ALLOW_GUEST_PUBLISH=1` both answer 200.
- **Regions by hand.** A lane with `OM_REGISTRY_GEO_GATE=on OM_BLOCKED_REGIONS=US-TX`: `POST
  $O/v1/me/terms` with `dev-token`, `{}` and the two headers. `US`/`TX` answers 403
  `region_blocked`; `US`/`CA` and `UA`/`43` reach the door, which answers 400 for the empty body.
- **Internal-only.** A lane with `OM_REGISTRY_INTERNAL_ONLY=on` (no rank key needed): publish an
  Indicator with `dev-token`, then read `/`, `/@acme/<name>`, `/v1/search?q=<word>`,
  `/v1/packages/acme/<name>` and its `tarball_url`.

## Gotchas

- The 2026-12-06 run gave each region probe its own `cf-connecting-ip`; the report door allows
  five reports a minute from one address ([Report a package](./report-a-package.md)).
- The terms gate leaves every other lane's recipes alone only because it is off by default; a
  lane with it on needs `POST /v1/me/terms` from each publishing account first.
- The guest refusal reads like a bad token (401 "a valid bearer token is required"), not like a
  tier rule.
