# Owner account and package lifecycle

A publisher's bearer reads their own account and packages, accepts the marketplace terms, checks a
package before publishing it, and manages what they published: yank and unyank a version, change a
package's visibility, and delete a package for good. Every call is a `/v1` JSON route under
`authenticate`, so a seed token drives all of it.

Re-driven 2026-12-05 on openmarket-registry `5c7fcfd1` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lane 18120): terms with a wrong (400) and the right version (200), `/v1/me`,
`/v1/me/packages`, a 1.0.1, yank and unyank, unlisted (the page still 200) and public again, a
delete (410 on the read and on a second publish), and the validate probe's 422
`engine_bundle_disabled` for a bundle-engine agent. Driven 2026-12-04 and not again: the validate
probe's `validate_unsupported_kind`. The rest of the scope below was last driven on the date it
names.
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
  `{"yanked":true,"advisory","yanked_at","latest"}`; `…/unyank` answers `{"yanked":false}`.
- `visibility`: `PATCH /v1/packages/:scope/:name` with `{"visibility":"unlisted"|"public"|…}`
  answers `{"package","visibility"}`.
- `delete`: `DELETE /v1/packages/:scope/:name` answers `{"deleted":true,"name","versions"}`; the
  package then reads 410 `package_deleted`, and a new publish under the name answers 410 too.
- Listing edits and grants: [Private packages and sharing](./private-packages-and-sharing.md).
  Plans: live verification pending (from source, `PUT …/plan` needs a manifest with non-free
  `pricing`, or it answers 409 `not_priced`).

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
  advisory. Restore with `…/1.0.0/unyank`.
- **Visibility.** `curl -sS -X PATCH $O/v1/packages/acme/btc-dip-alerts -H "$H" -H 'content-type: application/json' -d '{"visibility":"unlisted"}'`.
  Second view: `GET /v1/me/packages` with the bearer lists the package with
  `"visibility":"unlisted"`; `…/summary` carries no visibility field. The package page still
  answers 200. Set it back to `public`.
- **Delete.** Publish a throwaway name and delete that, never the fixture the other guides use:
  `curl -sS -X DELETE $O/v1/packages/acme/throwaway -H "$H"`. Second view: `GET` answers 410
  `package_deleted`, and publishing the name again answers 410.

## Gotchas

- Without a bearer every route here answers 503 `verifier_not_configured` on a seed-token lane,
  not 401.
- A deleted name is a tombstone for the lane's life; the lane's memory is the only way to reset it.
- `/v1/publish/validate` reports `"backend":"mongo"` even on a memory lane; it names the publish
  path, not the store.
