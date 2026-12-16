# Owner account and package lifecycle

A publisher's bearer reads their own account and packages, accepts the marketplace terms, checks a
package before publishing it, and manages what they published: yank and unyank a version, change a
package's visibility, and delete a package for good. Every call is a `/v1` JSON route under
`authenticate`, so a seed token drives all of it.

Re-driven 2026-12-17 on openmarket-registry `25a32e59` (the same product tree as 2026-12-16; fresh
detached worktree, Bun 1.3.14; HTTP only, because Aside still reported a newer CLI,
2.26.1215.1717 over the installed 1.26.1126.1735; lane 18172 with the 2026-12-12 scope again):
proved for the first time, another account's refused delete.
Re-driven 2026-12-14 on openmarket-registry `4da4467b` (`src/` unchanged since the 2026-12-12 pass;
fresh detached worktree, Bun 1.3.14; HTTP only, because Aside still reported a newer CLI,
2.26.1210.2014 over the installed 1.26.1126.1735; lane 18172 with the 2026-12-12 lane A env): the
2026-12-12 scope, plus plans, boost and launch date, which that pass skipped: the plan on
`@acme/desk-paid` read back from the summary, `{}` 422 `validation`, `other-token` 403 ("only
@acme's owner can attach a plan"), a zero `plan_id` 422 `plan_id_mismatch` naming the right one, the
free `@acme/desk` 409 `not_priced`; the mirror door's builtin `@om-core/orderbook-heatmap` (no key
503, the `mirror` key 200), boost 5 and the launch date on the summary and in
`/v1/search?include=builtin`, another account 403, `-1` 422 `invalid_boost` and `@acme` 403
`boost_platform_only`.
Re-driven 2026-12-12 on openmarket-registry `4da4467b` (one CI-only commit since `fc9fa4bf`; `src/`
unchanged; fresh detached worktree, Bun 1.3.14; HTTP only, with Bun `fetch` scripts, because Aside
still reported a newer CLI, 2.26.1210.2014 over the installed 1.26.1126.1735; lane 18160): `/v1/me`;
unlisted; yank of 1.0.0 after publishing 1.0.1 (`"yanked":true` with the advisory, `other-token`
403) and unyank (the version read drops `yanked`, `advisory` and `yanked_at`); a throwaway delete
and its 410 read. Not re-driven: plans, boost and launch date.
Re-driven 2026-12-11 on openmarket-registry `fc9fa4bf` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts, because Aside still reported a newer CLI; lane 18160): `/v1/me`,
unlisted, and a throwaway delete with the 410 `package_deleted` read and the 410 republish. Terms
are re-driven in [Site gates](./site-gates.md). Not re-driven: yank, plans, boost and launch date.
Re-driven 2026-12-10 on openmarket-registry `f87db906` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts; no browser, since Aside still reported a newer CLI). Lane 18160:
validate, yank and unyank, unlisted and public again, `/v1/me` and `/v1/me/packages`, a delete and
the deleted name's 410.
Re-driven 2026-12-09 on openmarket-registry `caeca839` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts and no browser, because Aside reported a newer CLI and the update is
the operator's call; lane 18160): `/v1/me`, `/v1/me/packages`, the terms' 400 and 200, validate, a
draft's 422, yank and unyank, visibility, the delete's 410s, a plan with its four refusals, and
boost and launch date with three refusals.
Re-driven 2026-12-08 on openmarket-registry `3859a2f2` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lane 18160): `/v1/me` (now `terms.accepted_version`), `/v1/me/packages`, the
terms' 400 and accept, an Indicator's `validate_only` with no row after, the draft's 422
`unsupported_kind`, yank and unyank, unlisted and back, delete with the 410s, a plan and its four
refusals, and boost and launch date on a mirror-claimed `@om-core` builtin with three refusals.
Re-driven 2026-12-07 on openmarket-registry `52176278` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lane 18130): `/v1/me`, `/v1/me/packages`, the stale terms version (400) and the
acceptance, an Indicator's `validate_only` (200, not stored), a 1.0.1, yank and unyank, unlisted and
public again, a delete (410 on the read and on a republish), a plan with its four refusals (422,
403, 422, 409), and boost and launch date on a mirror-claimed builtin with three refusals (403, 422,
403).
Re-driven 2026-12-06 on openmarket-registry `5c7fcfd1` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lane 18130): terms with a wrong (400) and the right version (200), `/v1/me`,
`/v1/me/packages`, a 1.0.1, yank and unyank, unlisted and public again, a delete (410 on the read
and on a second publish), the validate probe's 200 `validate_only` for an Indicator (the read still
404), its `validate_unsupported_kind` for an ontology-pack and `engine_bundle_disabled` for a
bundle-engine agent; `plans` and `boost-and-launch` below were proved for the first time. The rest
of the scope below was last driven on the date it names.
Last verified 2026-12-03 on openmarket-registry `83624184` (fresh detached worktree, Bun 1.3.14,
lane 18150, which carried the seed tokens `dev-token` and `other-token`, Indicators, the guide,
watch packs, live-series feeds against a relay stub, the key door, admin, reach, the service keys
and the connector fixtures at once, with bundle engines off). Scope: `/v1/me`, `/v1/me/packages`,
terms acceptance with a wrong and the right version, the validate probe for an ontology-pack (422
`validate_unsupported_kind`) and a bundle-engine agent with the switch off (422), the draft refusal,
a 1.0.1, yank, unyank, visibility, delete and the deleted name's refusal (410). Limitations: plans
were not driven; the accepted validate of a new wrun-indicator or agent-plugin and the 409 for an
already-published version were last driven 2026-12-02; the visibility change was read back through
`/v1/me/packages`, not through the catalog. Listing edits and grants are in [Private packages and
sharing](./private-packages-and-sharing.md), install receipts in [Watch pack
page](./watch-pack-and-trading-record.md) and [Community](./community.md).

## Sub-features

- `me`: `GET /v1/me` answers `{"account_id","terms":{"required_version","accepted_version","url"}}`.
- `me-packages`: `GET /v1/me/packages` answers `{"account_id","scopes":[{"scope","packages":[…]}],"drafts":[]}`
  with each package's kind, visibility, latest and versions.
- `terms-accept`: `POST /v1/me/terms` with `{"version":"<required_version>"}` answers 200
  `{"accepted_version","accepted_at"}`; another version answers 400 `terms_version_mismatch`.
- `publish-validate`: `POST /v1/publish/validate` takes the publish form and writes nothing. A
  watch-pack, wrun-indicator, managed-strategy or agent-plugin on a lane that enables it answers
  200 `{"ok":true,"validate_only":true,…,"writes":0}`; an ontology-pack answers 422
  `validate_unsupported_kind`. A name and version already published answers 409
  `version_exists` ("… is already published; versions are immutable"), so probe a new name or
  version. With `OM_REGISTRY_ENGINE_BUNDLE` off, a manifest with an `engine` block answers 422
  `engine_bundle_disabled`, as the publish does.
- `drafts`: `PUT /v1/drafts/:scope/:name` answers 422 `unsupported_kind` ("drafts support kinds:
  kscript-indicator"). kScript is retired, so no draft can be written.
- `yank`: `POST /v1/packages/:scope/:name/:version/yank` with `{"advisory":"…"}` answers
  `{"yanked":true,"advisory","yanked_at","latest"}`; `…/unyank` answers `{"yanked":false}`. Another account
  answers 403 `forbidden` ("only @acme's owner or a registry admin can yank a version").
- `visibility`: `PATCH /v1/packages/:scope/:name` with `{"visibility":"unlisted"|"public"|…}`
  answers `{"package","visibility"}`.
- `delete`: `DELETE /v1/packages/:scope/:name` answers `{"deleted":true,"name","versions"}`; the
  package then reads 410 `package_deleted`, and a new publish under the name answers 410 too.
  Another account answers 403 `owner_only` ("only @acme's owner can delete a package").
- Listing edits and grants: [Private packages and sharing](./private-packages-and-sharing.md).
- `plans`: `PUT /v1/packages/@scope/name/plan` under the owner's bearer attaches a Solana payment
  plan to a priced package and answers `{"name","pricing","plan":{"chain","program_id","plan_id",
  "payout_owner","version","mints"}}`; `GET …/summary` then carries the same `plan`. The body is
  strict: `chain` (`solana:devnet`), `program_id` and `payout_owner` (base58), `plan_id` =
  sha256 of `om:plan:@scope/name` in hex, `version: 1`, `mints` (base58). Refusals: an empty body
  422 `validation` with an issue per field, another account 403 `forbidden` ("only @acme's owner
  can attach a plan"), a wrong `plan_id` 422 `plan_id_mismatch` naming the right one, and a free
  package 409 `not_priced` ("publish a version with 'pricing' in its manifest before attaching a
  plan") (`createPlanRoutes` in `src/server/routes/plan.ts`). From source, a sale-backed package
  answers 409 `sale_backed` before the body is checked.
- `boost-and-launch`: `PATCH /v1/packages/:scope/:name/boost` with `{"boost":5}` and
  `…/launched-at` with `{"launched_at":"2026-12-01T00:00:00Z"}` answer
  `{"package","listing":{…,"boost","launched_at"},"resolved":{…}}` for a platform scope's owner;
  `…/summary` and `GET /v1/search?q=…&include=builtin` then carry `boost` and `launched_at`.
  Refusals: another account 403 `forbidden`, a negative boost 422 `invalid_boost`, and a
  non-platform scope 403 `boost_platform_only` ("only a platform scope sets a boost; @acme is not
  one") (`applyListingPatch` in `src/server/routes/listing.ts`). A platform scope is `om-core` or
  `openmarket` (`PLATFORM_INDICATOR_SCOPES` in `src/server/access.ts`).

## How to get to it (user POV)

- A publisher's `om` client calls these routes with their key: account status, `om publish
  --dry-run`-style checks, yank, visibility and delete.
- There is no page for them on a bare lane; the signed-in account page needs a session.

## Driving it with control-om-registry

Preconditions:

- A seed-token lane with `@acme/btc-dip-alerts` 1.0.0 published
  ([Publish a package](./publish-a-package.md)). For the accepted validate, start the lane with
  `REGISTRY_WRUN_KINDS=on` and build the Indicator tarball shown there.
- `$CR doctor` passes. Below, `H='authorization: Bearer dev-token'`.

- **Account.** `$CR cli -- curl -fsS $O/v1/me -H "$H"` shows `"accepted_version":null`;
  `curl … $O/v1/me/packages -H "$H"` lists `@acme/btc-dip-alerts` with `"visibility":"public"`.
- **Terms.** Read the version from `GET /v1/terms`, then
  `curl -sS -X POST $O/v1/me/terms -H "$H" -H 'content-type: application/json' -d '{"version":"2026-09-10"}'`
  answers 200. `GET /v1/me` then shows `"accepted_version":"2026-09-10"`. Try `2000-01-01` first to
  see the 400.
- **Validate.** The publish `curl` aimed at `/v1/publish/validate`. Second view:
  `GET /v1/packages/<scope>/<name>` still answers 404.
- **Yank.** Publish 1.0.1, then
  `curl -sS -X POST $O/v1/packages/acme/btc-dip-alerts/1.0.0/yank -H "$H" -H 'content-type: application/json' -d '{"advisory":"probe"}'`.
  Second view: `GET /v1/packages/acme/btc-dip-alerts/1.0.0` carries `"yanked":true` and the
  advisory. Restore with `…/1.0.0/unyank`; the version read then carries no `yanked`, `advisory`
  or `yanked_at` field at all, rather than `"yanked":false`.
- **Visibility.** `curl -sS -X PATCH $O/v1/packages/acme/btc-dip-alerts -H "$H" -H 'content-type: application/json' -d '{"visibility":"unlisted"}'`.
  Second view: `GET /v1/me/packages` with the bearer lists the package with
  `"visibility":"unlisted"`; `…/summary` carries no visibility field. The package page still
  answers 200. Set it back to `public`.
- **Delete.** Publish a throwaway name and delete that, never the fixture the other guides use:
  `curl -sS -X DELETE $O/v1/packages/acme/throwaway -H "$H"`. Second view: `GET` answers 410
  `package_deleted`, and publishing the name again answers 410.
- **Plan.** Publish a priced watch pack (`@acme/desk-paid` from
  [Watch pack page](./watch-pack-and-trading-record.md)), then `PUT $O/v1/packages/@acme/desk-paid/plan`
  with `{"chain":"solana:devnet","program_id":"So11111111111111111111111111111111111111112","payout_owner":"So11111111111111111111111111111111111111112","plan_id":"<sha256 hex of om:plan:@acme/desk-paid>","version":1,"mints":["EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v"]}`.
  Then the refusals above: `{}`, `other-token`, a zero `plan_id`, and the free `@acme/desk`.
- **Boost and launch date.** On a lane the mirror door claims a platform scope, so start the lane
  with the `mirror` service key ([Service doors](./service-doors.md)). Publish a
  manifest-only builtin Indicator there:
  `POST $O/v1/internal/mirror/publish` with `x-om-service-key: <mirror key>`,
  `x-om-account-id: acct-dev` and the publish form for
  `{"spec_version":"1.3","name":"@om-core/orderbook-heatmap","version":"1.0.0","kind":"wrun-indicator","description":"Resting liquidity by price","execution":"builtin","builtin_type":"ORDERBOOK_HEATMAP"}`
  (a tarball of only `om-package.json`; 200, publisher mark `platform`). Then PATCH `…/boost` and
  `…/launched-at` with `dev-token`, and the refusals with `other-token`, `{"boost":-1}` and
  `@acme/vol-bands`.


## Gotchas

- Without a bearer every route here answers 503 `verifier_not_configured` on a seed-token lane,
  not 401.
- A deleted name is a tombstone for the lane's life; the lane's memory is the only way to reset it.
- `/v1/publish/validate` reports `"backend":"mongo"` even on a memory lane; it names the publish
  path, not the store.
- From source, not driven: an ordinary publish to a platform scope answers `scope_reserved`, and
  the mirror door is not served under `NODE_ENV=production`. On a lane, the mirror door is the way
  to own a platform scope for `boost-and-launch`.
- A plan needs a published version with `pricing` in its manifest; no commerce env is needed.
