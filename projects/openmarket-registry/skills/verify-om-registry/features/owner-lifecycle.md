# Owner account and package lifecycle

A publisher's bearer reads their own account and packages, accepts the marketplace terms, checks a
package before publishing it, and manages what they published: yank and unyank a version, change a
package's visibility, and delete a package for good. A platform scope's owner also dates an
Indicator's launch. The owner reads no usage number: an Indicator carries only its `standing` on the
week's rank board, the same answer every reader gets. Every call is a `/v1` JSON route under
`authenticate`, so a seed token drives all of it.

Re-driven 2026-12-29 on openmarket-registry `38ba492d` (two commits since `0547318a`; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside reported a newer CLI and could not connect; lane
18124): the 2026-12-27 scope again, and proved for the first time, the description a public
Indicator needs before `visibility` opens it, and the locks on a pointed-at listing, a listing on
sale and a watch pack's latest version. It corrected who may publish to a platform scope.
Re-driven 2026-12-27 on openmarket-registry `579e9af6` (the same tree as 2026-12-26; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside reported a newer CLI; lane 18170): proved for the
first time, the `via` of a terms acceptance. The 2026-12-26 lanes passed again, in memory and on a
Mongo store.
Re-driven 2026-12-26 on openmarket-registry `579e9af6` (one commit since `364d63cd`; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside could not connect and also reported a newer CLI; lane
18126): proved for the first time, the limits on a yank's advisory.
Re-driven 2026-12-25 on openmarket-registry `364d63cd` (14 commits since `3c5d19fc`; fresh detached
worktree, Bun 1.3.14; HTTP; the 18172 lane again and lane 18194): proved for the first time, the
titles in `/v1/me/packages` and the `listed` flag. Not driven: `…/launched-at`, plans.
Re-driven 2026-12-23 on openmarket-registry `3c5d19fc` (fresh detached worktree, Bun 1.3.14; HTTP;
lanes 18172 and 18160): the 2026-12-22 scope again, and for the first time the `displayName` of each
`/v1/me/packages` row, before and after a listing edit.
Re-driven 2026-12-18 on openmarket-registry `106a0dfb` (fresh detached worktree, Bun 1.3.14; the
2026-12-17 lanes again with `OM_REGISTRY_RANK_KEY`, HTTP, and Aside's REPL for the browser steps):
on lane 18172, `PATCH …/boost` answering 404 `not_found` for every caller; the summary's
`"downloads":null` and `standing` (`not_listed` on both lists, the same for owner and other);
`/v1/me/packages` rows with `"downloads":null` and `standing` on Indicator rows only; and a
`PUT /v1/admin/rank-board` write turning the summary's `standing.popular.state` to `listed` at once.
The 2026-12-17 scripts passed again, including the yank and delete refusals for another account.
Not driven: `…/launched-at` and its refusals (from source), plans.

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
bundle-engine agent; `plans` and the boost and launch date (now `launch-date`) were proved for the
first time. The rest of the scope below was last driven on the date it names.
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
- `me-packages`: `GET /v1/me/packages` answers
  `{"account_id","scopes":[{"scope","packages":[…]}],"drafts":[]}` with each package's kind,
  visibility, latest, `displayName`, description and versions. `displayName` is the listing's
  display name, else the manifest's title (a feed's `title`: "Feed kl-air"), else the package's name
  (`@acme/bare-axis`). Every row carries `"downloads":null` and no `install_accounts`; an Indicator
  row also carries `standing` (below).
- `standing`: `GET /v1/packages/:scope/:name/summary` and the `/v1/me/packages` row of an
  Indicator carry `"standing":{"popular":{"state":…},"trending":{"state":…}}`, each `listed` or
  `not_listed`, the same for the owner and anyone else, with no count. The summary sends
  `"downloads":null`, no `install_accounts` and no `boost`. A row reads `listed` only while the
  current rank board names it; a priced or non-public package always reads `not_listed`
  (`standingOf` in `src/server/rank-order.ts`). A `PUT /v1/admin/rank-board` write
  ([Admin moderation](./admin-moderation.md)) that lists the name in `popular` turns
  `standing.popular.state` to `listed` on the next read, on the same process.
- `terms-accept`: `POST /v1/me/terms` with `{"version":"<required_version>"}` answers 200
  `{"accepted_version","accepted_at"}`; another version answers 400 `terms_version_mismatch`.
  `"via"` may say where the person accepted ([Sign-in](./sign-in-and-account.md) `terms-via`).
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
  `{"yanked":true,"advisory","yanked_at","latest"}`; `…/unyank` answers `{"yanked":false}`. Another
  account answers 403 `forbidden` ("only @acme's owner or a registry admin can yank a version"). The
  advisory takes 300 characters; 301 answers 400 ("'advisory' is at most 300 characters"), and so
  does a body that is not an object. A watch pack's latest version cannot be yanked: 409
  `watch_pack_latest_locked`.
- `visibility`: `PATCH /v1/packages/:scope/:name` with `{"visibility":"unlisted"|"public"|…}`
  answers `{"package","visibility"}`. A feed made public meets the relay's checks first
  ([Feeds](./feeds.md) `feed-show-gate`). An Indicator made public must have a one-line description,
  its listing's or its version's: otherwise 422 `description_required`, which names `PATCH
  …/listing` as the fix, and on a platform scope the words are judged too ([Publish a
  package](./publish-a-package.md) `official-indicator`). Private is refused 409 `sale_live` while
  the package is on sale and 409 `package_pointed_at` while a folder points at it ([Folder
  listings](./folder-listings.md)).
- `delete`: `DELETE /v1/packages/:scope/:name` answers `{"deleted":true,"name","versions"}`; the
  package then reads 410 `package_deleted`, and a new publish under the name answers 410 too.
  Another account answers 403 `owner_only` ("only @acme's owner can delete a package"). A listing a
  folder points at answers 409 `package_pointed_at`.
- Listing edits and grants: [Private packages and sharing](./private-packages-and-sharing.md).
- `listing-title`: a title set with `PATCH …/listing` and `display_name` wins over the manifest's on
  every surface. It cannot be cleared that way: `""` and `null` answer 422 `invalid_listing`.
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
- `launch-date`: `PATCH /v1/packages/:scope/:name/launched-at` with
  `{"launched_at":"2026-12-01T00:00:00Z"}` answers
  `{"package","listing":{…,"launched_at"},"resolved":{…}}` for a platform scope's owner, and
  `…/summary` then carries `launched_at`. From source: another account 403 `forbidden`, a
  non-platform scope 403 `launched_at_platform_only` ("only a platform scope sets a launch date;
  @acme is not one"), a body that is not one ISO 8601 instant or a package that is not a
  wrun-indicator 422 `invalid_launched_at` (`applyListingPatch` and `patchWith` in
  `src/server/routes/listing.ts`). A platform scope is `om-core` or `openmarket`
  (`PLATFORM_INDICATOR_SCOPES` in `src/server/access.ts`). Boost is gone:
  `PATCH …/boost` answers 404 `not_found` ("no such resource") for every caller, and no row
  carries `boost`.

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
- **Visibility.** `curl -sS -X PATCH $O/v1/packages/acme/btc-dip-alerts -H "$H" -H 'content-type:
  application/json' -d '{"visibility":"unlisted"}'`. Second view: `GET /v1/me/packages` with the
  bearer lists the package with `"visibility":"unlisted"`; `…/summary` carries `"listed":false` and
  no visibility field, except a feed's. The package page still answers 200. Set it back to `public`.
- **Delete.** Publish a throwaway name and delete that, never the fixture the other guides use:
  `curl -sS -X DELETE $O/v1/packages/acme/throwaway -H "$H"`. Second view: `GET` answers 410
  `package_deleted`, and publishing the name again answers 410.
- **Plan.** Publish a priced watch pack (`@acme/desk-paid` from
  [Watch pack page](./watch-pack-and-trading-record.md)), then `PUT $O/v1/packages/@acme/desk-paid/plan`
  with `{"chain":"solana:devnet","program_id":"So11111111111111111111111111111111111111112","payout_owner":"So11111111111111111111111111111111111111112","plan_id":"<sha256 hex of om:plan:@acme/desk-paid>","version":1,"mints":["EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v"]}`.
  Then the refusals above: `{}`, `other-token`, a zero `plan_id`, and the free `@acme/desk`.
- **Standing.** On a lane started with `OM_REGISTRY_RANK_KEY` (`openssl rand -base64 32`) and
  `REGISTRY_WRUN_KINDS=on`, publish `@acme/vol-bands`; `GET $O/v1/packages/acme/vol-bands/summary`
  with `dev-token` and with `other-token` both read `"downloads":null` and
  `"standing":{"popular":{"state":"not_listed"},"trending":{"state":"not_listed"}}`. Write a board
  naming it in `popular` ([Admin moderation](./admin-moderation.md)); the summary then reads
  `standing.popular.state` `listed`. Second view: the `/v1/me/packages` row reads the same.
- **Launch date.** On a lane the mirror door claims a platform scope, so start the lane with the
  `mirror` service key ([Service doors](./service-doors.md)). Publish a manifest-only builtin
  Indicator there:
  `POST $O/v1/internal/mirror/publish` with `x-om-service-key: <mirror key>`,
  `x-om-account-id: acct-dev` and the publish form for
  `{"spec_version":"1.3","name":"@om-core/orderbook-heatmap","version":"1.0.0","kind":"wrun-indicator","description":"Resting liquidity by price","execution":"builtin","builtin_type":"ORDERBOOK_HEATMAP"}`
  (a tarball of only `om-package.json`; 200, publisher mark `platform`). Then PATCH
  `…/launched-at` with `dev-token`, and the refusals with `other-token`, `{"launched_at":"soon"}`
  and `@acme/vol-bands`. `PATCH …/boost` answers 404 for any of them.

## Gotchas

- Without a bearer every route here answers 503 `verifier_not_configured` on a seed-token lane,
  not 401.
- A deleted name is a tombstone for the lane's life; the lane's memory is the only way to reset it.
- `/v1/publish/validate` reports `"backend":"mongo"` even on a memory lane; it names the publish
  path, not the store.
- From source, an ordinary publish to a platform scope nobody holds answers `scope_reserved`, and
  the mirror door is not served under `NODE_ENV=production`. Once the mirror door has claimed
  `@om-core` for an account, that account's own bearer publishes there too (live 2026-12-29). On a
  lane, the mirror door is the way to own a platform scope for `launch-date`.
- A lane with the public face on and no `OM_REGISTRY_RANK_KEY` stops at boot ("OM_REGISTRY_RANK_KEY
  is required while the public face is on; refusing to boot"), and `$CR up` prints "registry exited
  before it answered /v1/health".
- `standing` never shows a number, for the owner either; no route sends an owner their installs or
  reach any more.
- A plan needs a published version with `pricing` in its manifest; no commerce env is needed.
