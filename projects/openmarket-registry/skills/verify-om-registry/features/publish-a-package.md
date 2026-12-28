# Publish a package

A publisher sends a package to the registry with `POST /v1/publish`: a manifest and a tarball whose
`om-package.json` matches it, under a bearer the registry's verifier accepts. The answer names the
package's page, and the version is then readable through the API and downloadable as a tarball.

Re-driven 2026-12-29 on openmarket-registry `38ba492d` (two commits since `0547318a`; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside reported a newer CLI and could not connect; lanes
18124 and 18098 beside the 2026-12-28 lanes): proved for the first time, `listed-description`,
`official-indicator`, `builtin-indicator` and `price-and-sale`, and the browser-first half of
`execution-fixed` again.
Re-driven 2026-12-28 on openmarket-registry `0547318a` (three commits since `579e9af6`; fresh
detached worktree, Bun 1.3.14; HTTP only, because Aside reported a newer CLI; lane 18112 beside the
2026-12-27 lanes; `@openmarket/sdk` 0.515.0 and `@openmarket/contracts` 5.99.0 taken from their
source commit, because the host's npm login had expired): proved for the first time, `many-read` and
`module-read`. Not driven: the real tharamine.
Re-driven 2026-12-27 on openmarket-registry `579e9af6` (the same tree as 2026-12-26; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside reported a newer CLI; lane 18170 with SSO, web tokens
and the tharamine stub, lane 18164): proved for the first time, `publish-conflicts`, the validate
and a web session's own publish under a username held in two spellings, the web form's refusals and
size limit, and a service exempt from the new-name limit. Not driven: the real tharamine.
Re-driven 2026-12-26 on openmarket-registry `579e9af6` (one commit since `364d63cd`; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside could not connect and also reported a newer CLI; lane
18166 with SSO and web tokens against a tharamine stub that keeps spellings apart, and the
2026-12-25 lanes again): proved for the first time, `username-in-two-cases`. Not driven: the
validate and a web session's own publish under such a name, and the real tharamine.
Re-driven 2026-12-25 on openmarket-registry `364d63cd` (14 commits since `3c5d19fc`; fresh detached
worktree, Bun 1.3.14; HTTP; the 18172 lane again, lane 18194 against a tharamine stub and lane 18192
with `OM_REGISTRY_PLATFORM_API_URL`): proved for the first time, `scope-move`, the `listed` flag,
and a key whose username the platform cannot give. It corrected `wrun-caps`: the Enterprise catalog
now takes 1,024 settings.
Re-driven 2026-12-23 on openmarket-registry `3c5d19fc` (fresh detached worktree, Bun 1.3.14; HTTP;
the 2026-12-22 lanes and lane 18160): the 2026-12-22 scope again, and proved for the first time,
`execution-fixed`.
Re-driven 2026-12-18 on openmarket-registry `106a0dfb` (fresh detached worktree, Bun 1.3.14; the
2026-12-17 lanes again with `OM_REGISTRY_RANK_KEY`, HTTP, and Aside's REPL for the browser steps;
lanes 18172 and 18126): over HTTP, after `805cf4a2`, `package-summary` as the owner and as another
account (`"downloads":null`, no `install_accounts`, no `boost`, `standing` on an Indicator), the
metadata batch and the versionless read with no `install_accounts`, and the boot's refusal without
`OM_REGISTRY_RANK_KEY`. Not driven: the refusal of a malformed rank key (source), and nothing on
this page in a browser.
Re-driven 2026-12-17 on openmarket-registry `25a32e59` (the same product tree as 2026-12-16; fresh
detached worktree, Bun 1.3.14; HTTP only, because Aside still reported a newer CLI,
2.26.1215.1717 over the installed 1.26.1126.1735; lanes 18172 and 18126 with the 2026-12-16 scope
again): proved for the first time, `version-limit` and `attempt-limit`.
Re-driven 2026-12-16 on openmarket-registry `25a32e59` (!361, the one `src/` commit since
`7ddf6303`; fresh detached worktree, Bun 1.3.14; HTTP only, because Aside still reported a newer
CLI, 2.26.1215.1717 over the installed 1.26.1126.1735; lane 18172 with the 2026-12-12 scope again;
lanes 18130, 18126 and 18128): proved for the first time, `live-share-publish`, the message and
`retry-after` of `new-name-limit` under `OM_REGISTRY_NEW_NAME_REFILL_MINUTES`, and the refusal of a
feed with the switch off.
Re-driven 2026-12-12 on openmarket-registry `4da4467b` (one CI-only commit since `fc9fa4bf`; `src/`
unchanged; fresh detached worktree, Bun 1.3.14; HTTP only, with Bun `fetch` scripts, because Aside
still reported a newer CLI, 2.26.1210.2014 over the installed 1.26.1126.1735; lane 18160): an
ontology-pack, the no-bearer and unknown-bearer 503s, the reads, the tarball, the publish counter,
an Indicator, the validate of an Indicator that stores nothing, an agent-plugin and a bundle-engine
agent.
Re-driven 2026-12-11 on openmarket-registry `fc9fa4bf` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts, because Aside still reported a newer CLI; lane 18160): the
ontology-pack publish, the 503 for no and an unknown bearer, the reads, the 404 source, the tarball,
the metrics counter, an Indicator, validate (an Indicator, 200, nothing stored), an agent-plugin and
a bundle-engine agent.
Re-driven 2026-12-10 on openmarket-registry `f87db906` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts; no browser, since Aside still reported a newer CLI). Lane 18160: an
ontology-pack 1.0.0 and 1.0.1, the 503 with no bearer and with an unknown one, the package, summary
and version reads, `…/source` 404, the metadata `POST`, the tarball byte for byte, an Indicator, the
`wrun-8` refusal (422 `invalid_wrun_metadata`), an agent-plugin, a bundle-engine agent with the
switch on (200), watch packs, and `/v1/publish/validate` (multipart, 200 `"validate_only":true`,
nothing stored).
Re-driven 2026-12-09 on openmarket-registry `caeca839` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts and no browser, because Aside reported a newer CLI and the update is
the operator's call; lanes 18160, 18164 and 18168): every listed kind, the 503s, the reads, the
tarball byte for byte, the wrun-7 sheet and its three refusals, the input and settings caps, the
engine off and on, a mirror publish, `current-username` (the five cases and validate's 503) and
`web-publish-handoff` (401 anonymous, 400 "Origin not allowed" with no origin, `terms_required`,
`scope_not_username`, then 200). The handoff page as served reads "Waiting for the chart app to hand
over the package."; its script swaps in "Open this page from the chart app's Publish button." when
the page has no opener.
Re-driven 2026-12-08 on openmarket-registry `3859a2f2` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lanes 18160, 18164 and 18168): an ontology-pack with its two 503s, the reads,
`…/source` 404, the metadata `POST`, the alias miss, the tarball byte for byte and
`om_registry_publishes_total`; a wrun-indicator; the wrun-7 sheet and its three refusals; 128 and
129 inputs; 2, 256, 257, 1,024 and 1,025 settings; agent-plugins; the bundle-engine agent refused
with the switch off (publish and validate) and published with it on, and the per-platform refusal;
watch packs (paper, priced, subscription, haze, composite, `expect`); a feed; a managed strategy;
`current-username` against the tharamine stub (the stale name, the current name, the owned scope
asking nothing, a third scope, the door down for a fresh and an owned scope, the validate); and
`web-publish-handoff` (`terms_required`, `scope_not_username`, then 200).
Re-driven 2026-12-07 on openmarket-registry `52176278` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lanes 18130, 18134 and 18138): an ontology-pack with its 503 refusals, the reads,
the metadata `POST`, the alias miss and the tarball byte for byte; a wrun-indicator; the wrun-7
sheet and its three refusals; 2, 256, 257, 1,024 and 1,025 settings and 128 and 129 inputs;
agent-plugins; the bundle-engine agent refused (422) and published (200) and the per-platform
refusal; watch packs (paper, priced, composite, `expect`, `last_repair`) and their refusals; a feed;
a managed strategy; and two outcomes proved for the first time: `current-username` (the publishing
name judged on the account's current username, new in `52176278`) and `web-publish-handoff`.
Re-driven 2026-12-06 on openmarket-registry `5c7fcfd1` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lanes 18130 and 18134): an ontology-pack, a wrun-indicator, a wrun-7 strategy
sheet and its `max_drawdown_percent:150` and `wrun-8` refusals, two agent-plugins, recipe-only,
priced and composite watch packs, a pack whose 1.0.1 turns its step into an order, a managed
strategy, a live-series feed against a relay stub, a bundle-engine agent refused with the switch off
(422 `engine_bundle_disabled`) and published with it on, the per-platform engine refused (422
`invalid_manifest`), four engine agents with tools (three held by scope review), the 503 refusal
with no bearer and with an unknown one, the package, summary and version reads, `…/source` 404, the
metadata `POST`, the alias miss, the tarball byte for byte and `om_registry_publishes_total` by
kind. The rest of the scope below was last driven on the date it names.
Last verified 2026-12-03 on openmarket-registry `83624184` (fresh detached worktree, Bun 1.3.14,
lane 18150, which carried the seed tokens `dev-token` and `other-token`, Indicators, the guide,
watch packs, live-series feeds against a relay stub, the key door, admin, reach, the service keys
and the connector fixtures at once with bundle engines off, and lane 18152 with
`OM_REGISTRY_COMMUNITY=1 OM_REGISTRY_KEY_LOGIN=1 OM_REGISTRY_ADMIN_ACCOUNTS=acct-dev
REGISTRY_WRUN_KINDS=on OM_REGISTRY_ENGINE_BUNDLE=on OM_REGISTRY_SCOPE_REVIEW=on` and both seed
tokens; lane 18150 set `OM_REGISTRY_NEW_NAME_BURST=40`). Scope: an ontology-pack publish, the
refusal without a bearer, the package, summary, version and source reads, the metadata `POST`, the
alias miss, the tarball download (byte for byte) and the metrics count; wrun-indicator publishes
with 2, 256, 257 and 1,024 settings and the refused 1,025; a wrun-7 strategy sheet and its three
refusals; agent-plugins; a bundle-engine agent refused with the switch off and published with it on;
recipe watch packs, priced watch packs, a pack with `parts` and an agent pin, and a live-series feed
against a relay stub. Limitations: the input caps, the per-platform engine refusal and the new-name
limit were last driven 2026-12-02; tarball custody rules were not driven; the owner routes
(validate, yank, visibility, delete) are in [Owner account and package
lifecycle](./owner-lifecycle.md), and the hold on a package that declares a `money` or `arming` tier
scope is in [Scope review](./scope-review.md).

## Sub-features

- `publish-ok`: a valid publish answers 200 with `{"name","version","listing_url"}`.
- `publish-refused`: no bearer, or a bearer the verifier does not know, answers 503
  `verifier_not_configured` when the only verifier is seed tokens.
- `publish-conflicts`: what a signed-in publisher's own mistake answers. A name and version already
  there is 409 `version_exists`, with the same bytes too; a new version of another kind 409
  `package_kind_conflict`; a name one character from an existing one 403 `name_confusable`; a
  reserved scope 403 `scope_reserved`. The manifest and tarball are judged with 422:
  `dependencies_not_supported`, `manifest_mismatch`, `invalid_tarball` (not a gzip) and
  `credentials_detected`, whose `issues` names the file and the kind of key ("README.md:
  aws_access_key_id") and never the key.
- `listed-publish`: a wrun-indicator (with `REGISTRY_WRUN_KINDS=on`) publishes and lists; an
  agent-plugin publishes on any lane but stays internal-only while the community is off.
- `listed-description`: a public Indicator needs a one-line description. None, a blank one or two
  lines answers 422 `description_required`, on the publish and on validate; `issues` says which ("a
  public Indicator needs a one-line description", "must be one line"). An unlisted or private one
  needs none until it is made public ([Owner lifecycle](./owner-lifecycle.md) `visibility`). A
  description set on the listing stands in for the manifest's, so a later version may have none.
- `official-indicator`: on a platform scope (`om-core` or `openmarket`) a public Indicator's
  description may not say where it came from: "kScript", "script id" or a 24-character hex id
  answers 422 `description_required`, and `issues` reads "an official Indicator's description says
  what it does, never where it came from". Other words that contain them pass ("manuscript idea", 23
  hex characters), and any other scope may use them. Once the listing carries a clean description, a
  version that still has the old words publishes, and every read serves the listing's words. An
  official Indicator must also ship its source: no source block, a compiled one or a hosted one
  answers 422 `official_source_required`. The mirror door is exempt from the rule on the words
  (`listedDescriptionIssues` in `src/wrun/listing-facts.ts`).
- `builtin-indicator`: `"execution":"builtin"` with a `builtin_type` lists a control every chart
  already has. Only a platform scope may use it (`builtin_platform_only`), its tarball holds
  `om-package.json` alone (`builtin_archive_members`), a later version keeps the type (409
  `builtin_type_immutable`), a missing or malformed type is 422 `invalid_manifest`, and its tarball
  address answers 404 `builtin_no_tarball` ("… add it from the Indicators panel instead").
- `live-share-publish`: a watch pack whose manifest carries a `share` tuple publishes only with a
  third form field, `proof`, signed by a device the account enrolled. No `proof` answers 422
  `proof_required`; a signer the account has not enrolled answers 403 `device_not_enrolled` ("… om
  init enrolls the publishing device"); a priced share on a public door answers 422
  `invalid_manifest`. The recipe, with its relay stub, is in [Watch pack
  page](./watch-pack-and-trading-record.md) ("Share a watch live"). Every other proof, topic and
  member refusal is in [Folder listings](./folder-listings.md).
- `wrun-gate`: a sheet with `abi_version: "wrun-7"` and a `strategy` section that sets the SDK's
  opt-in keys publishes. A bad opt-in answers 422 `invalid_wrun_metadata`, for example
  `wrun/metadata.json: strategy.max_drawdown_percent: max_drawdown_percent must be a number literal >= 0 and <= 100`,
  or `strategy: unknown strategy field 'calc_on_every_tick'; the strategy fields are …`.
  `abi_version: "wrun-8"` answers `abi_version must be one of wrun-1, wrun-2, wrun-3, wrun-4, wrun-5, wrun-6, wrun-7`.
- `wrun-caps`: 128 inputs publish and 129 answer 422 `wrun/metadata.json: inputs cap is 128`; 1,024
  settings publish (stored whole) and 1,025 answer `params cap is 1024`. Since `f4fa01dd` the
  Enterprise catalog takes all 1,024 ([Service doors](./service-doors.md) `catalog-support`).
- `agent-engine`: engine packages need `OM_REGISTRY_ENGINE_BUNDLE=on` (a strict word: `on`, `off`
  or unset; any other value stops the boot). With it off, any manifest with an `engine` block
  answers 422 `engine_bundle_disabled` ("this registry does not take engine packages
  (engine.bundle)" / "publish to the registry that takes engine packages"), on the publish and on
  `/v1/publish/validate` alike. With it on, an agent-plugin whose `engine` carries
  `bundle: {sha256, bytes}` and ships `artifacts/bundle.js` publishes, and an `engine` with
  per-platform `artifacts` answers 422 `invalid_manifest` with the issues `engine.bundle: Invalid
  input: expected object, received undefined` and `engine: Unrecognized key: "artifacts"`. The
  boot log prints `registry: bundle engines ENABLED (OM_REGISTRY_ENGINE_BUNDLE=on)`. From source,
  not driven: with the switch on, malformed `scopes` or `scope_details` in `plugin.json` answer
  422 `invalid_agent_scopes`.
- `new-name-limit`: each account publishes five new names at once, then one every ten minutes; the
  next new name answers 429 `new_name_limit` with `next_at` and a `retry-after` header.
  `OM_REGISTRY_NEW_NAME_BURST` and `OM_REGISTRY_NEW_NAME_REFILL_MINUTES` set the two numbers, and
  the message names them ("1 at once, then 1 every 2 minutes") and adds "Existing packages take new
  versions now." A key named in `OM_REGISTRY_NAME_LIMIT_EXEMPT_SERVICES` is not held to it: with
  `alt` listed, `svc-alt` published seven new names in a row on a lane where another key's sixth
  answered 429.
- `version-limit`: an account lands at most 30 new versions an hour across its existing packages; the
  next answers 429 `version_rate_limit` ("version limit: 30 new versions an hour; the next one is
  accepted at 22:36 UTC") with `next_at` and `retry-after`. The first version of a new name counts
  against `new-name-limit` instead.
- `attempt-limit`: an account may try 60 publishes in a UTC hour and 300 in a UTC day, refused tries
  included. The next answers 429 `publish_attempt_limit` ("publish attempt limit: 60 an hour and 300
  a day per account, refused attempts included; the next publish is accepted at 22:00 UTC"), with
  `next_at` at the top of the hour and `retry-after`. `/v1/publish/validate` has its own budget of
  the same size and says "validate attempt limit". Another account is not held back
  (`PUBLISH_ATTEMPT_GATE` in `src/server/publish-attempt-gate.ts`).
- `package-read`: `GET /v1/packages/:scope/:name` returns kind, latest, publisher, owner,
  `tarball_url`, `sha256` and the version list, with no `install_accounts`.
- `package-summary`: `GET …/summary` adds keywords, first and latest publish times,
  `"downloads":null`, artwork and the version list, but not visibility (read that from
  `/v1/me/packages`). `listed` is `true` for a package on the lists and `false` for one that is
  unlisted or private, to a reader who may open it; a refused reader's error has no `listed`, and
  the metadata batch carries it too. `display_name` is the listing's name, else the manifest's
  title, and a feed's summary has none. Since `805cf4a2` no summary carries a usage number, the
  owner's included: no `install_accounts`, no `boost`. An Indicator's summary also carries
  `standing`, `{"popular":{"state":"not_listed"},"trending":{"state":"not_listed"}}` until a rank
  board lists it, the same for the owner and another account. `POST /v1/packages/metadata` with
  `{"targets":[{"package","version"}]}` answers `{"results":[…],"errors":[]}` with the same summary,
  also with no `install_accounts`.
- `version-read`: `GET …/:version` returns the manifest, tarball, sha and yank fields; `GET
  …/:version/source` answers 404 `source_not_available` for a version with no inline source. An
  Indicator that runs in the browser also carries
  `"runtime":{"module_url":"<tarball_url>?part=module","sha256"}`, a private, unlisted, priced or
  yanked one too; a hosted one, another kind, a summary and an Enterprise read carry none.
- `alias-read`: `GET /v1/aliases/:alias` answers 404 for a name no migration minted.
- `many-read`: `GET /v1/packages/many?of=@scope/name@1.0.0&of=@scope/name` answers up to 32 version
  or summary reads at once, as `application/x-ndjson`. Each read is two lines in the order asked,
  `{"of","status"}` and then the body, byte for byte what the single anonymous read answers. It
  opens nothing to anyone: with the owner's bearer or a service key a private package still reads as
  a stranger sees it. A refusal stays in its own row (404, 410 `package_deleted`, 403 `suspended`,
  400 `bad_package_name` for `@latest` or a malformed name) and makes the whole answer `no-store`.
  An `of` given twice is answered once. None answers 400 `bad_request`, 33 answers 400
  `too_many_targets`, an Enterprise context 403 `service_scope`, and a POST 404. A watch pack's row
  leaves out `pointed_at_by`, which the single summary keeps (`src/server/routes/packages-many.ts`).
- `tarball-download`: `GET /tarballs/:scope/:name/:version.tgz` returns the tarball as published. It
  answers 404 when the version has no row, even if the file exists, and when the file is missing or
  the path has no `.tgz`. The bytes of a priced or hosted-only package answer `private, no-store`.
- `module-read`: the tarball's address with `?part=module` answers a browser Indicator's WebAssembly
  module alone, `application/wasm`, whose sha256 is the record's `runtime.sha256`. The reader is
  judged as for the archive: each open, unlisted, private, priced, hosted, deleted, yanked and
  suspended case answered the same status, error and `cache-control` as the plain tarball. A package
  with no such module answers 404 `module_unavailable` ("… take the archive"), an Enterprise read
  404, and any other `part` value the whole archive.

- `priced-publish`: a manifest with `pricing` (`{"model":"one-time","one_time_usd":5}` or
  `{"model":"subscription","monthly_usd":9}`) publishes a priced watch pack with 200 on a lane with
  no commerce env; what its page then shows is in
  [Watch pack page](./watch-pack-and-trading-record.md) `priced-no-recipe`.
- `price-and-sale`: while a hosted Indicator is on sale in the marketplace, a version with its own
  `pricing` answers 409 `priced_elsewhere`, and a version published private 409 `sale_live` ("pause
  its listing in OpenMarket Charts first … (unlisted keeps it on sale)").
- `feed-publish`: a `live-series` manifest publishes once the relay names the publisher as the
  feed's owner ([Feeds](./feeds.md)).
- `current-username`: a web session or web token carries the username it was minted with. When
  such a caller publishes, validates or saves a draft into a scope nobody owns yet, the registry
  asks tharamine's `user-by-username` door (`withCurrentUsername` in `src/server.ts`) on the direct
  topology. If the account holds the requested name now, the publish claims it (200, the scope's
  `owner_account_id` is the account). If the account no longer holds its minted name, the answer
  is 403 `scope_not_username`, "this session cannot confirm the account's username; sign in again,
  or publish from om". If the minted name is still the account's and the scope is a third name,
  the answer is 403 "publishing name '@x' is not this account's username '@<minted>'". A door
  outage answers 503 `username_unavailable` ("the registry could not confirm this account's
  username; retry shortly"). A scope the caller already owns never asks the door, and publishes
  even while the door is down. Without `THARAMINE_INTERNAL_URL` and
  `THARAMINE_INTERNAL_SERVICE_KEY` there is no door and the minted name stands. A seed-token key
  carries no session username, so this check does not apply to it.
- `username-in-two-cases`: legacy accounts can hold one username in two spellings (`lunar` and
  `LUNAR`), and both spell the scope `@lunar`. Since `579e9af6` the registry asks tharamine for the
  scope's name and then for the minted name exactly as it is spelled, so the holder of `LUNAR`
  publishes to an unclaimed `@lunar` (200, and the scope is theirs) although another account holds
  `lunar`; before, it was 403 `scope_not_username`. The first of the two to publish claims it: the
  other then reads 403 `scope_forbidden` ("scope '@orbit' is owned by another account"). An account
  that no longer holds its spelling, or whose lower-case name is now another account's, still reads
  403 `scope_not_username`. `/v1/publish/validate` judges the name the same way (200
  `"validate_only":true,"writes":0`, or the 403), and so does a web session's own form at
  `/publish/handoff` (200, and the scope is theirs).
- `scope-move`: when an account's username changed and its web token names the new one, its next
  publish into the new name moves the whole scope there and answers 201 (any other publish answers
  200). If tharamine does not move the chart links the publish answers 503 `relink_unavailable` and
  the packages stay at the old name; the next publish finishes the move. A scope with a live sale is
  refused 409 `sale_backed_scope`; only the commerce service moves it ([Service
  doors](./service-doors.md) `scope-rename`). With `OM_REGISTRY_PLATFORM_API_URL` set, a key whose
  username the platform cannot give answers 503 `username_unavailable`, and a scope that is not its
  username 403 `scope_not_username`.
- `web-publish-handoff`: with `OM_REGISTRY_WEB_PUBLISH=on` (a strict word: `on`, `off` or unset; `1`
  stops the boot) and SSO, `GET /publish/handoff?origin=<chart origin>` shows a signed-in person h1
  "Publish an Indicator" ("Open this page from the chart app's Publish button.") with a form of
  `csrf`, `chart_origin`, `manifest`, a `tarball` file and, while the account owes the marketplace
  terms, the checkbox `terms_version`. `POST /publish/web` from the registry's own origin answers a
  result page whose `data-payload` is `{"ok":true,"name","version","url"}`, or
  `{"ok":false,"error":"<code>: <message>"}` with the HTTP status (403 `terms_required` without the
  checkbox, 403 `scope_not_username` for a stale minted name). The origins are
  `OM_REGISTRY_WEB_PUBLISH_ORIGINS`, by default the chart app URL's origin. A wrong `csrf` answers a
  403 page "Form not verified", a post with no `Origin` a 403 page "Request not verified", and a
  body over 8 MiB a 413 page "Package too large".
- `execution-fixed`: an Indicator's manifest may say `"execution":"hosted"` (the word is "Protected"
  in messages). One that was ever public (or, from source, unlisted) while running in the browser
  stays there: a later hosted version answers 409 `execution_immutable` with
  `"hint":"started_in_browser"`, even once the package is private again. One published private and
  never opened may move to hosted (200).

## How to get to it (user POV)

- A publisher runs `om publish` (or any client) against the registry with their key.
- A reader runs `om install @scope/name` or downloads the tarball the package page names.

## Driving it with control-om-registry

Preconditions:

- The lane was started with a seed token and a rank key:
  `OM_REGISTRY_RANK_KEY="$(openssl rand -base64 32)" OM_REGISTRY_STATIC_TOKENS='{"dev-token":{"account_id":"acct-dev","tier":"pro"}}' $CR up`.
  Leave `OM_REGISTRY_PLATFORM_API_URL` and `OM_REGISTRY_AUTH_BASE_URL` unset so the first publish
  may claim its scope.
- `$CR doctor` passes. Build fixtures in a scratch directory with `REGISTRY_REPO` set to the
  driven worktree, or `$CR cli` refuses to run there.

- **Build the package.** In a scratch directory write `om-package.json`:
  `{"spec_version":"1.1","name":"@acme/btc-dip-alerts","version":"1.0.0","kind":"ontology-pack","description":"Alert recipes for BTC dip hunting","keywords":["btc","alerts"]}`,
  then `tar -czf pkg.tgz om-package.json`.
- **Publish.** `$CR cli -- curl -sS -w '\nHTTP %{http_code}\n' -X POST http://127.0.0.1:<port>/v1/publish -H 'authorization: Bearer dev-token' -F "manifest=$(cat om-package.json)" -F "tarball=@pkg.tgz;type=application/gzip"`.
  Expect HTTP 200 and `"listing_url":"http://127.0.0.1:<port>/@acme/btc-dip-alerts"`.
- **Refusal.** The same call with no `authorization` header, or `Bearer nope`, answers 503 with
  `"code":"verifier_not_configured"`.
- **Read it back.** `$CR cli -- curl -fsS http://127.0.0.1:<port>/v1/packages/acme/btc-dip-alerts`
  shows `"kind":"ontology-pack"`, `"latest":"1.0.0"`, `"owner_account_id":"acct-dev"`. Then
  `…/summary` (`"downloads":null`, no `install_accounts` or `boost`), `…/1.0.0`, `…/1.0.0/source`
  (404) and the metadata `POST`. For `standing`, read the Indicator's summary below as the owner
  and as another account (add `other-token` to the lane's seed tokens).
- **Download.** `curl -sS -o got.tgz http://127.0.0.1:<port>/tarballs/acme/btc-dip-alerts/1.0.0.tgz`
  answers 200, and `tar -tzf got.tgz` lists `om-package.json`.
- **Many reads.** `curl -sS
  "$O/v1/packages/many?of=@acme/btc-dip-alerts@1.0.0&of=@acme/btc-dip-alerts&of=@acme/nope"` prints
  six lines. Compare each second line with the single read, then repeat with a private package and
  its owner's bearer: the row stays refused.
- **Module alone.** Publish a browser Indicator, read `runtime` from
  `$O/v1/packages/acme/<name>/1.0.0`, then `curl -sS -o m.wasm
  "$O/tarballs/acme/<name>/1.0.0.tgz?part=module"` and compare `shasum -a 256 m.wasm` with
  `runtime.sha256`. Repeat on a watch pack (404 `module_unavailable`).
- **Second view.** `curl -fsS http://127.0.0.1:<port+1>/metrics | grep '^om_registry_publishes_total'`
  shows `om_registry_publishes_total{app="openmarket-registry",kind="ontology-pack"} 1`.
- **A listed Indicator.** Restart the lane with `REGISTRY_WRUN_KINDS=on`. From the driven worktree
  run a scratch script that writes the manifest
  `{"spec_version":"1.3","name":"@acme/vol-bands","version":"1.0.0","kind":"wrun-indicator","description":"Volatility bands for BTC","keywords":["vol","btc"]}`
  and the bytes of `makeWrunPackageTarGz(manifest)` from `test/wrun-helpers.ts` (it holds
  `om-package.json`, `wrun/metadata.json`, `wrun/module.wasm`, `src/indicator.ts` and
  `README.md`). Publish it with the same `curl`; `GET /v1/search?q=vol` then names it.
- **An agent-plugin.** The bytes of `agentTarball(fixture)` with `agentManifest(fixture)` from
  `test/agent-fixtures.ts` (`om-package.json`, `plugin.json`, `README.md`,
  `agents/<name>/AGENT.md`) publish with 200 on any lane. The guides use
  `{ ...SOCRATIC_TUTOR, name: "@acme/desk-tutor" }`.
- **A bundle-engine agent.** `engineAgentFolder("@acme/sweep")` from `test/agent-fixtures.ts`
  returns `{manifest, files}`; publish `manifest` with the bytes of `agentFolderTarball(folder)`.
  On a lane without `OM_REGISTRY_ENGINE_BUNDLE=on` it answers 422 `engine_bundle_disabled`; on a
  lane with it, 200. For the per-platform refusal (switch on), replace the manifest's
  `engine.bundle` with `artifacts: {"darwin-arm64": …, "linux-x64": …}` and ship those two files
  instead of `artifacts/bundle.js`: 422 `invalid_manifest`. A tool in `tools.json` whose
  `scopes.mayAdd` names a `money` or `arming` tier scope (`withEngineTools`) holds the package on a
  lane with scope review on ([Scope review](./scope-review.md)).
- **A wrun-7 strategy sheet.** With `makeWrunMetadata` and `makeWrunPackageTarGz(manifest, {metadata})`
  from `test/wrun-helpers.ts`, publish `@acme/bracket-bot` with the sheet
  `makeWrunMetadata({abi_version:"wrun-7", params:[{name:"capital",default:5000,min:100},{name:"risk",default:25,min:1,max:100}], outputs:[{index:0,name:"sig",plot:"line",panel:"overlay"},{index:1,name:"at",plot:""}], handles:{line:{}}, strategy:{brackets_on_entry_bar:true, commission_per_order:50, allow_entry_in:"long", max_drawdown_percent:5, commission_per_contract:{param:"risk"}, process_orders_on_close:false}})`.
  The default module needs no strategy import. Swap the strategy for
  `{max_drawdown_percent:150}` or `{calc_on_every_tick:true}`, or set `abi_version:"wrun-8"`, for
  the refusals.
- **Caps.** Override `inputs` and `inputSources` together in `makeWrunMetadata`: each input is
  `{index:<i>, name:"i<i>"}`, and `inputSources` is an object keyed by those names, each
  `{source:"ohlcv",field:"close"}`. An input without `index` answers 422 "every input needs a
  non-negative integer index and a string name" before the cap is read. Override `params`
  (`{name:"p<i>",default:1}`) for 256, 257, 1,024 and 1,025 settings. The version read of the
  1,024 sheet lists every param.
- **The publishing name (web token).** Use the SSO lane from [Sign-in and the account
  page](./sign-in-and-account.md) and add `THARAMINE_INTERNAL_URL=http://127.0.0.1:<stub port>
  THARAMINE_INTERNAL_SERVICE_KEY=<any>` (the boot log reads `tharamine topology = direct (…,
  identity self-signed (dev))`). The same Bun stub that answers the SSO exchange also answers
  `GET /api/v2/internal/packages/read/user-by-username/:name`: check `X-Internal-Service-Key`,
  answer `{"user_id","username"}` for a held name, 404 `{"tag":"user_not_found"}` otherwise, and
  503 while a mode file reads `down`. Hold `alice-new` for `u-alice` and not `alice`. Exchange a
  web token for alice ([Sign-in](./sign-in-and-account.md) `web-tokens`), accept the terms with it
  if the lane gates them, then publish an Indicator with it to `@alice/…` (403
  `scope_not_username`), to `@alice-new/…` (200; `GET /v1/scopes/alice-new` names `u-alice`) and to
  `@alice-new/…` again (200, and the stub's log shows no new `user-by-username` call). A second
  token whose minted name the stub still holds, aimed at a third scope, gets the "is not this
  account's username" 403. Set the mode to `down` and publish a fresh scope (503
  `username_unavailable`) and an owned one (200). `/v1/publish/validate` refuses the same way.
- **The browser handoff.** On that lane add `OM_REGISTRY_WEB_PUBLISH=on` and sign in through SSO in
  the browser with a new account (a ticket letter the stub maps to `eve`, with `eve-2` held for
  her). Open `/publish/handoff?origin=<the chart app URL's origin>` and save the pair. From that
  page, `fetch('/publish/web', {method:'POST', body})` with a `FormData` of the page's `csrf`, the
  chart origin, the manifest JSON and the tarball as a `Blob` (Aside's REPL embeds the base64
  bytes): without `terms_version` it answers 403 and the payload `terms_required: …`; with the
  checkbox's value and `@eve/…` 403 `scope_not_username: …`; with `@eve-2/…` 200
  `{"ok":true,…,"url":"/@eve-2/web-bands"}`, and that page then answers 200.
- **Descriptions.** With `REGISTRY_WRUN_KINDS=on`, validate `@acme/wordless` with no description, a
  blank one and one of two lines (422 each), then publish it unlisted (200). For the official rule
  add `mirror:svc-mirror` to `OM_REGISTRY_SERVICE_KEYS`, claim `@om-core` for the seed account
  through the mirror door ([Service doors](./service-doors.md)), then publish there with the
  account's own bearer: "Ported from kScript" is refused, a plain sentence is not. Repair a refused
  listing with `PATCH …/listing` and publish the old words again (200).

## Gotchas

- A lane with no `OM_REGISTRY_RANK_KEY` stops at boot: `error: OM_REGISTRY_RANK_KEY is required
  while the public face is on; refusing to boot`, and `$CR up` prints "registry exited before it
  answered /v1/health". Make one with `openssl rand -base64 32` (44 characters). From source, a
  malformed key stops it with "OM_REGISTRY_RANK_KEY must be 32 bytes in standard base64 (44
  characters)", and `OM_REGISTRY_INTERNAL_ONLY=on` needs none (`parseRankKeyEnv` in
  `src/server/rank-order.ts`).
- `OM_REGISTRY_REACH=on` left in a lane env only logs `registry: OM_REGISTRY_REACH is retired and
  ignored`; `OM_REGISTRY_STORE_RANKING` is retired the same way (from source).
- With only seed tokens configured, an unknown bearer is refused as 503 `verifier_not_configured`,
  not 401. Read the code, not the status.
- The manifest field and the tarball's `om-package.json` must match.
- The tarball builders in `test/` only write bytes. The row must still go through
  `POST /v1/publish`; never seed through the repo's internal setters or test registries.
- Every metrics series starts with an `app` label, so grep `om_registry_publishes_total{app=` or
  the line start, not `…{kind=`.
- Tarballs land in `./data/tarballs` relative to the lane's working directory and survive a restart;
  the metadata does not. Run the lane from a disposable worktree.
- Two lanes run from the same worktree share `./data/tarballs`. Publishing on the second lane a
  name and version the first lane published, with different bytes (a fixture that stamps the
  time, such as `last_repair`), answers 409 `version_exists` ("versions are immutable, bump the
  version"). Give the second lane its own names, or run it from another worktree (`ARTIFACTS` moves
  only the PID, log and evidence).
- A `guest` tier token is refused unless `OM_REGISTRY_ALLOW_GUEST_PUBLISH=1`; use `pro`.
- To prove `version-limit` and `attempt-limit`, publish one ontology-pack under a spare account
  (`other-token`) with a new version each time, 61 times: 31 land, 29 answer `version_rate_limit`,
  and the 61st answers `publish_attempt_limit`. Then validate it 61 times. No env raises either
  limit, and the account cannot publish again on that lane until the next UTC hour, so do this last.
- A lane that publishes more than five new names for one account hits 429 `new_name_limit`. Start
  it with `OM_REGISTRY_NEW_NAME_BURST=20` (the boot log reads `name gate 20 new names, then 1 per
  10 min`), or publish the rest from `other-token` under another scope. A refused publish does not
  spend a name.
- With `OM_REGISTRY_TERMS_GATE=on`, a publish from an account that has not accepted the terms
  answers 403 `terms_required`, a web token's included; accept them first through
  `POST /v1/me/terms` ([Site gates](./site-gates.md)). A lane leaves the gate off.
- The tarball comes back byte for byte: `cmp got.tgz pkg.tgz` is silent.
- The boot line `WARNING publishing names are not checked against usernames (dev/test only)` is
  about bearer keys. On the 2026-12-07 lane it printed, and the door still refused a web token's
  stale name (`current-username`).
- The handoff's `postMessage` exchange with a real chart window was not driven: the page's own
  `fetch` stands in for the form submit. It carries the same `Origin` and
  `Sec-Fetch-Site: same-origin` the route checks.
- A draft under a stale name answers 422 `unsupported_kind` before the name is judged, because
  drafts take only the retired kscript-indicator kind; only the publish and the validate show the
  naming refusal.
- `credentials_detected` reads the README as well as the manifest: a fixture README with AWS's
  published example key (`AKIAIOSFODNN7EXAMPLE`) is refused.
- `description_required` for an official Indicator's internal words still opens "… needs a one-line
  description"; read `issues` for the real reason.
