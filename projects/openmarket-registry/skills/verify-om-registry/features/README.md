# OpenMarket registry verification map

The maintained source for proving user-visible registry behavior. Read this index before driving,
then use the matching feature file as the recipe.

## Baseline preconditions

- Run the lane from a disposable openmarket-registry worktree with a fresh
  `bun install --frozen-lockfile`, and start it with `$CR up` on an assigned port in 18097-18197.
  Bind `127.0.0.1`. The repo pins Bun 1.4.3 (`packageManager`); the 2026-11-27 to 2026-12-06
  passes ran the host's only Bun, 1.3.14, and the lanes booted and drove cleanly.
- A lane that publishes starts with seed tokens. Two accounts cover the owner and another reader:
  `OM_REGISTRY_STATIC_TOKENS='{"dev-token":{"account_id":"acct-dev","tier":"pro"},"other-token":{"account_id":"acct-other","tier":"pro"}}' $CR up`.
  Leave `OM_REGISTRY_PLATFORM_API_URL` and `OM_REGISTRY_AUTH_BASE_URL` unset. Add
  `OM_REGISTRY_NEW_NAME_BURST=20` to a lane that publishes more than five new names for one
  account; otherwise the sixth answers 429 `new_name_limit`.
- Some surfaces need their own env, restarted with `$CR down` and `$CR up`. Every env below except
  the community's can share one lane: on 2026-12-03 lane A carried Indicators, the guide, watch
  packs, feeds against a relay stub, the key door, admin, reach, the service keys and the connector
  fixtures, with bundle engines off, and drove all their guides. The community changes the home
  page and makes agents public, so give it its own lane; lane B carried it with the key door,
  admin, Indicators, bundle engines and scope review, and a second community lane with watch packs
  and the `orange` key drove the agent chip and a buyer's pinned agent:
  - `REGISTRY_WRUN_KINDS=on` for Indicators.
  - The watch-pack env in [Watch pack page and trading record](./watch-pack-and-trading-record.md).
  - `OM_REGISTRY_KEY_LOGIN=1` for a browser session through the key door
    ([Sign-in and the account page](./sign-in-and-account.md)), plus
    `OM_REGISTRY_ADMIN_ACCOUNTS=acct-dev` for [Admin moderation](./admin-moderation.md) and an https
    `OM_REGISTRY_ALERT_SHARE_ORIGIN` for [Devices](./devices.md).
  - `OM_REGISTRY_COMMUNITY=1` for [Community](./community.md); it changes the home page and makes
    agents public. With the watch-pack env too it adds the header's Watches link, `/watches` and
    `/watches/live`; on 2026-12-04 lane B carried both.
  - The connector fixtures in [Discord and Whop connectors](./connectors.md) and the service keys
    in [Service doors](./service-doors.md). The Whop boot check needs live connectors instead of
    fixtures, so it takes a lane of its own against a local Whop stub.
  - `OM_REGISTRY_GUIDE=1` turns on [the om guide](./om-guide.md) and can share any lane.
  - `FEEDS_PUBLISH_ENABLED=on` with `FEEDS_RELAY_ORIGIN` at a relay stub on a free agent port
    turns on [Feeds](./feeds.md); the stub is a small server that answers four relay reads.
  - `OM_REGISTRY_ENGINE_BUNDLE=on` takes bundle-engine agents; off, they are refused with
    `engine_bundle_disabled` ([Publish a package](./publish-a-package.md) `agent-engine`).
  - `OM_REGISTRY_SCOPE_REVIEW=on` holds packages that declare a `money` or `arming` tier scope
    or a stored key `secret:<name>` ([Scope review](./scope-review.md)). Both are strict words:
    `on`, `off` or unset.
  - `OM_REGISTRY_PEOPLE_URL` at the repo's stand-in relay (`createStubRelay()` in
    `src/community/people/stub-relay.ts`, served from a scratch script), with
    `OM_REGISTRY_PEOPLE_KEY` and `OM_REGISTRY_AVATAR_IMAGE_ORIGINS` at the same origin, turns on
    following and creator pictures on a community lane; the seed tokens then need 24-hex account
    ids ([Community](./community.md) `follow`, `creator-pictures`). On 2026-12-05 lane B carried it
    with the key door, Indicators, bundle engines, scope review and reach.
- SSO, web tokens and the site gates need a lane of their own: `OM_REGISTRY_SSO=1` turns the key
  door off and needs an orange stub and a local ES256 key ([Sign-in and the account
  page](./sign-in-and-account.md) `sso-sign-in`), and the terms gate refuses every publish until
  the account accepts the terms ([Site gates](./site-gates.md)). On 2026-12-07 lane C carried
  SSO, web tokens, the terms and geo gates, `OM_REGISTRY_WEB_PUBLISH=on`,
  `OM_REGISTRY_SHARE_NOTIFY=on`, and `THARAMINE_INTERNAL_URL` with
  `THARAMINE_INTERNAL_SERVICE_KEY` at the same Bun stub, which also answered tharamine's
  `user-by-username` door ([Publish a package](./publish-a-package.md) `current-username`). The
  lane was then restarted with `OM_COMMERCE=1` against listing routes added to that stub
  ([Marketplace storefront](./commerce-storefront.md)). The Whop boot check took a fourth lane,
  restarted once per stub answer.
- `OM_REGISTRY_WEB_PUBLISH`, `OM_REGISTRY_SHARE_NOTIFY`, `OM_REGISTRY_TERMS_GATE`,
  `OM_REGISTRY_GEO_GATE`, `OM_REGISTRY_ENGINE_BUNDLE` and `OM_REGISTRY_SCOPE_REVIEW` are strict
  words (`on`, `off` or unset): `OM_REGISTRY_WEB_PUBLISH=1` stops the boot.
- Lanes run from one worktree share `./data/tarballs`: a second lane that republishes a name and
  version the first published, with different bytes, answers 409 `version_exists` ([Publish a
  package](./publish-a-package.md)).
- `$CR doctor` confirms the health route, the port owner and the working checkout.
- The lane holds metadata in memory and starts empty; tarballs go to `./data/tarballs` in the
  worktree.
- Never drive an instance this run did not start.

## Driving conventions

- Prefer ARIA roles and accessible names over CSS selectors or coordinates.
- Browser actions go through `$CR browser`; API commands go through `$CR cli --`.
- Seed packages through the real `POST /v1/publish` route, never through internal setters or test
  helpers.
- Write `<port>` as the lane's port and `<port+1>` as its metrics port; `$O` is the lane origin.
- `$CR` resolves its checkout from the working directory even for `cli --`. When you build fixtures
  in a scratch directory, export `REGISTRY_REPO=<driven worktree>`; set `ARTIFACTS` to keep the
  PID, log and evidence outside the worktree.
- Two signed-in lanes share cookies on 127.0.0.1 (cookies ignore the port). Give each its own
  browser session with `AGENT_BROWSER_SESSION`.
- Through Aside's REPL (`aside repl --file`), each call opens fresh tabs, but the session's
  cookies outlive the call: a sign-in from one call is still there in the next, on every lane port.
  `/login?next=…` then lands straight on `next`. Sign out at the end of each lane, and before
  switching accounts. Posting the page's `form[action="/logout"]` with
  `evaluate(() => document.querySelector('form[action="/logout"]').submit())` signs out from any
  page, whatever menu the header puts "Sign out" in.
- The REPL's own `fetch()` does not carry the tab's cookies: a probe that must read as the signed-in
  person navigates the tab, and an anonymous second view uses `curl` from the shell. A `fetch`
  run inside the page with `page.evaluate` does carry them, with the page's `Origin` and
  `Sec-Fetch-Site: same-origin`.
- The REPL's profile also keeps `localStorage` between calls: a theme picked in one call is still
  set in the next, so the theme button's name may read "Theme: light. Switch to dark". Use
  `button.theme-btn` and read `document.documentElement.dataset.theme`, and set it back to auto at
  the end.
- In Aside's snapshot the header and page search inputs show as `textbox "Search packages"`, not
  `searchbox`; `input[type=search]` finds both (header first). A role name given as a regex that
  holds `/` fails as "Role selector not found"; select such links by `href`
  (`a[href="/@dboon333/weather-kit"]`, `a[rel=next]`). The key door's field is
  `textbox /Your OM key/`, not the first textbox.
- `setInputFiles` in Aside's REPL takes a path, not a `{name, mimeType, buffer}` object: write the
  bytes under `./artifacts/` with `fs.writeFile` first.

## Proof and skip reporting

- Capture the user action and the resulting state, not only the final screen.
- UI proof is a pair: an accessibility snapshot and a screenshot, both showing the registry.
- API proof includes the exact command, stdout, stderr and exit code.
- Mutation proof includes a second, read-only view of the stored value: the API read, the tarball or
  the metrics counter.
- Publish with `$CR evidence publish <run-id> <revision>` when the review renderer answers on 8098.
  Never hand back a lane URL.
- Report an unreachable path with the attempted command and the unmet precondition; do not count
  another entry point as proof.

## Feature entry contract

An H1 title, one paragraph of user-visible behavior, a provenance line, then exactly four H2s in
order: `Sub-features`, `How to get to it (user POV)`, `Driving it with control-om-registry`,
`Gotchas`.

## Features

- [Catalog and search](./catalog-search.md)
- [Publish a package](./publish-a-package.md)
- [Package details](./package-details.md)
- [Public scope page](./public-scope.md)
- [Report a package](./report-a-package.md)
- [Marketplace pages, terms and artwork](./marketplace-pages-and-artwork.md)
- [Owner account and package lifecycle](./owner-lifecycle.md)
- [Watch pack page and trading record](./watch-pack-and-trading-record.md)
- [The om guide](./om-guide.md)
- [Sign-in and the account page](./sign-in-and-account.md)
- [Devices](./devices.md)
- [Private packages and sharing](./private-packages-and-sharing.md)
- [Community](./community.md)
- [Admin moderation](./admin-moderation.md)
- [Saved watches and the watch salt](./saved-watches.md)
- [Discord and Whop connectors](./connectors.md)
- [Service doors](./service-doors.md)
- [Scope review](./scope-review.md)
- [Feeds](./feeds.md)
- [Managed strategies](./managed-strategies.md)
- [Site gates: terms, region and guest tier](./site-gates.md)
- [Marketplace storefront and listing reports](./commerce-storefront.md)

## Surface inventory

Discovered 2026-11-26 from openmarket-registry `c0fbc81`, reconciled 2026-11-27 against `098a3de`,
2026-11-28 against `c263de6`, 2026-11-29 against `c263de6` again (origin/main had not moved; the
2026-11-29 pass added the route families from `ROUTE_TEMPLATES` in `src/server/request-metrics.ts`
that no row named), 2026-11-30 against `3fa2581` (five wrun and agent commits since `c263de6`; they
add no route, page or env), and 2026-12-01 against `27c78ff` (ten commits since `3fa2581`: the
guide's cookbook with `/guide/cookbook`, `/guide/cookbook/:recipe` and `/guide/media/:folder/:file`,
the trading record's new headline and "Thesis", declared `trading_steps` in the watch-pack manifest,
and slimmer scrollbars with a new scroll lock for the catalog's Filters drawer; no env was added.
The guide row grew; the Filters drawer, unmapped since before `3fa2581`, joined the Discover row),
and 2026-12-02 against `afb1b7c4` (seven commits since `27c78ff`: the guide hero's "Discover the
cookbook" and agent stack, the trading record's performance panel and scrolling list tabs with
per-market names, engine packages behind `OM_REGISTRY_ENGINE_BUNDLE`, scope review behind
`OM_REGISTRY_SCOPE_REVIEW` with its held section on `/admin/reports`, and the Whop sign-in nonce; no
new route path. Scope review is a new row and guide; the publish, guide and trading-record rows
changed), and 2026-12-03 against `83624184` (five commits since `afb1b7c4`: a watch's trust line and
provider record with `last_repair`, a priced watch pack that shows results and never its recipe, the
guide sidebar's bottom space, contracts 5.81.0 with a recipe's `expect` and the scope review's tier
names, and composite watch pages drawn from `parts` with agent pins, "Used by" and the pinned
agent's grant for a buyer; no new route path or env. Three watch-pack rows are new, the feed page
moved from unmapped to [Feeds](./feeds.md) against a relay stub, and the commerce-door row gained a
grant write), and 2026-12-04 against `9dddc92b` (three commits since `83624184`: a watch's agents as
cards with no head pill and paper badges reading "Paper trading"; `/watches` and `/watches/live`,
the ⋯ card menu, pins, the Pinned shelf and Customize on the community pages, and trading-record
headlines stored on every PUT; the Whop credentials and Discord bot token boot checks and Whop's
reason on a failed sign-in. Two route families are new (`/watches`, `/watches/live`) and no env.
Three rows are new, the catalog's Shelf navigation from !238 joined the Discover row, and the
watch-parts and connector rows changed), and 2026-12-05 against `5c7fcfd1` (eight commits since
`9dddc92b`: `/watches` as creator rows with an install pill, a left rail of Browse, Topics and the
Pinned shelf, Active, Newest and Popular sorting, "Popular today" and "Authors to follow", with no
keys legend; `/?shelf=watches` redirecting there; creator pictures from the chat relay on every page
behind the new envs `OM_REGISTRY_PEOPLE_KEY` and `OM_REGISTRY_AVATAR_IMAGE_ORIGINS`; the guide's
write-up at `/guide/whats-new`; a trading record's "Judged" rows; scope review holding any
`secret:<name>`; contracts 5.83.0, under which an ai step needs a prompt. One route path is new
(`/guide/whats-new`, under `/guide/:page`). People follow moved from unmapped to
[Community](./community.md) against the repo's stand-in relay, and one row (creator pictures) is
new), and 2026-12-06 against `5c7fcfd1` again (origin/main had not moved; a source audit of the
route chain against the table found the site gates, comment images and three more env switches with
no row, and three readers found that SSO, web tokens, plans, boost and launch date and managed
strategies can be driven on a lane against local stubs: those four rows moved from unmapped to a
guide, and three rows are new), and 2026-12-07 against `52176278` (one commit since `5c7fcfd1`: a
web session's or web token's new scope claim or rename asks tharamine's `user-by-username` door
whether the account holds the name now, and `scope_not_username` now says "sign in again, or
publish from om"; no new route or env. One row is new (the publishing name); the browser publish
handoff, the commerce storefront and listing report, and comment images moved from unmapped to a
guide against local stubs; the env-switch row gained live proof for the access sweep and share
notifications). Sources: the route chain in `src/server.ts`
(`createRegistryServer`), the route factories in `src/server/routes/`, `src/pages.ts`,
`src/pages-admin.ts`, `src/community/`, `src/connectors/`, `src/trading-record-page.ts`,
`src/guide/`, `src/geo-gate.ts`, `src/server/terms-gate.ts`, `src/auth.ts` and `docs/features/`.
"Bare lane" means a lane started with only the port, host and public URL, plus seed tokens where
publishing is needed.

| User outcome | Product source path | Guide / sub-feature | Live verification | Prerequisite or gap |
|---|---|---|---|---|
| Browse the catalog, its empty state and its rows | `src/server.ts` `route` (home); `src/pages.ts` `renderHome`, `SOON_CATEGORIES` | [Catalog and search](./catalog-search.md) `catalog-empty`, `catalog-rows`, `catalog-cards` | 2026-12-07 `52176278` (the rows with "Paper trading", "5 USDC once" and a subscription badge); 2026-12-06 `5c7fcfd1` (the rows with "Paper trading", "Hyperliquid", "Needs om with agents" and "5 USDC once"); 2026-12-05 `5c7fcfd1` (the rows with "Paper trading", "Needs om with agents" and "5 USDC once"); 2026-12-04 `9dddc92b` (the rows with "Paper trading" and "Needs om with agents" badges); priced rows 2026-12-03 `83624184` | ranking between several rows pending |
| Search from the page | `src/pages.ts` `renderHome`, `siteHeader` | [Catalog and search](./catalog-search.md) `catalog-search` | 2026-12-07 `52176278` (the page form to `/?q=btc`, the same rows as the API); 2026-12-06 `5c7fcfd1` (the page form's search to `/?q=btc`; the API's hits); 2026-12-05 `5c7fcfd1` (the API's hits); 2026-12-04 `9dddc92b` (the API's hit and no match); the page's search 2026-12-03 `83624184` | ranking between several rows pending |
| Filter the catalog by kind | `src/pages.ts` `categoryCards`; `src/alert-share/kinds.ts` `listsKind` | [Catalog and search](./catalog-search.md) `catalog-kind` | 2026-12-07 `52176278` (the Indicators card; `?kind=agent-plugin` empty); 2026-12-06 `5c7fcfd1` (the Indicators card to `?kind=wrun-indicator`; `?kind=agent-plugin` empty); 2026-12-05 `5c7fcfd1` (`?kind=wrun-indicator`); 2026-12-03 `83624184` (Indicators; Watch packs card) | none |
| Agents closed to the public until the community is on | `src/alert-share/kinds.ts` `INTERNAL_ONLY_KINDS`, `internalOnlyKinds`; `src/server.ts` `internalOnlyGate`; `src/server/listing-predicate.ts` `isListingEligible` | [Package details](./package-details.md) `internal-only`, `internal-only-off` | 2026-12-07 `52176278` (anonymous 404 matching a missing name, owner read, public with the community on); 2026-12-06 `5c7fcfd1` (anonymous 404, owner read, public with the community on); 2026-12-04 `9dddc92b` (anonymous 404, owner read, public with the community on); 2026-12-03 `83624184` (anonymous 404s, owner reads, public with the community on, a pinned agent shown as "Needs om with agents") | an internal reader needs an SSO session, a chart web token, or a bearer the platform `/users/me` names internal; not driven |
| Search and Indicator store API | `src/server/routes/packages.ts` `search`, `storeFront`, `storeList` | [Catalog and search](./catalog-search.md) `search-api`, `store-api` | 2026-12-07 `52176278` (search; the store list and front not re-read); 2026-12-06 `5c7fcfd1` (search; the store list and front); 2026-12-05 `5c7fcfd1` (search; the store list and front); 2026-12-04 `9dddc92b` (search); 2026-12-03 `83624184` (search with rows; store list with rows; `rank=relevance` leaves a priced watch pack's recipe words out) | official rows need a publisher mark |
| Publish a package | `src/server.ts` `publish`, `publishCore`, `ensureScopeOwnable`; `src/agents/engine-bundle.ts` | [Publish a package](./publish-a-package.md) `publish-ok`, `publish-refused`, `listed-publish`, `wrun-gate`, `wrun-caps`, `agent-engine`, `new-name-limit` | 2026-12-07 `52176278` (every listed kind, the wrun-7 sheet and its three refusals, the caps, the bundle engine off and on, the per-platform refusal, three held agents, a managed strategy, a feed, the 503s); 2026-12-06 `5c7fcfd1` (every listed kind, a wrun-7 sheet and its two refusals, a managed strategy, the bundle-engine refusal and publish, the per-platform refusal, three held agents, the 503s); 2026-12-05 `5c7fcfd1` (every listed kind, a wrun-7 sheet and its refusal, the bundle-engine refusal, three held agents, the 503s); 2026-12-04 `9dddc92b` (every listed kind but the strategy sheet, and the 503 refusal); 2026-12-03 `83624184` (ontology-pack, wrun-indicator with the settings cap, a wrun-7 strategy sheet and its refusals, agent-plugin, a bundle-engine agent off (422) and on (200), recipe-only, priced and composite watch packs with an agent pin and its refusals, `last_repair` and its refusals, `expect`, a live-series feed against a relay stub); the inputs cap, the per-platform refusal and the new-name limit 2026-12-02 `afb1b7c4` | followable watch packs and managed strategies pending |
| A web session's or web token's publishing name is judged on the account's current username | `src/server.ts` `withCurrentUsername`, `ensureScopeOwnable`; `src/store/tharamine-read.ts` `userByUsername`; `src/main.ts` `tharamineDirectConfig` | [Publish a package](./publish-a-package.md) `current-username` | 2026-12-07 `52176278` against a stub of tharamine's `user-by-username` door (a stale minted name 403 `scope_not_username` "sign in again, or publish from om"; the current name claims; an owned scope asks nothing; a third scope's 403; the door down 503 `username_unavailable`; the validate's 403) | a web session's draft save under a stale name answers 422 `unsupported_kind` first; the real tharamine door and a real rename pending |
| Validate and drafts | `src/server.ts` `publishValidate`, `putDraftRoute` | [Owner lifecycle](./owner-lifecycle.md) `publish-validate`, `drafts` | 2026-12-07 `52176278` (an Indicator's `validate_only`, the bundle-engine refusal; a draft answers 422 `unsupported_kind`); 2026-12-06 `5c7fcfd1` (an Indicator's 200 `validate_only`, `validate_unsupported_kind`, the bundle-engine refusal); 2026-12-05 `5c7fcfd1` (the validate refusal of a bundle-engine agent); 2026-12-04 `9dddc92b` (the validate refusal); 2026-12-03 `83624184` | drafts accept only the retired kscript-indicator kind, so only the refusal is drivable |
| Resolve and read package metadata | `src/server/routes/packages.ts` `getPackage`, `getSummary`, `postMetadata`; `src/server.ts` `getVersion`, `getVersionSource`, `resolveAliasRoute` | [Publish a package](./publish-a-package.md) `package-read`, `package-summary`, `version-read`, `alias-read` | 2026-12-07 `52176278` (package, summary and version reads, `…/source` 404, the metadata `POST`, the alias miss); 2026-12-06 `5c7fcfd1` (package, summary and version reads, `…/source` 404, the metadata `POST`, the alias miss); 2026-12-05 `5c7fcfd1` (package, summary and version reads, `…/source` 404, the metadata `POST`, the alias miss); 2026-12-04 `9dddc92b` (package read and `…/source` 404); 2026-12-03 `83624184` (with the metadata `POST`, the alias miss, and a priced watch pack's `blanks` for its owner only) | a resolving alias needs a migration-minted row; inline source needs a kind that carries it |
| Version entitlement and run access | `src/server.ts` `getVersionEntitlement`, `getVersionRunAccess` | [Private packages](./private-packages-and-sharing.md) `run-access`; [Service doors](./service-doors.md) `entitlement` | 2026-12-07 `52176278` (entitlement public, private and owner; run access 204, 403 and 204 with a grant; public 204 and missing 404); 2026-12-06 `5c7fcfd1` (private entitlement for another account and the owner; run access for the owner, another account with and without a grant, a public row with no bearer); 2026-12-05 `5c7fcfd1` (public and private entitlement, private run access for the owner and another account); 2026-12-04 `9dddc92b` (public entitlement, private run access for the owner and another account); 2026-12-03 `83624184` (public and private rows, owner, another account and no bearer) | paid (402) and managed packages pending |
| Download a tarball | `src/server.ts` (`/tarballs`); `src/store/tarballs.ts` `FsTarballStore` | [Publish a package](./publish-a-package.md) `tarball-download`; [Private packages](./private-packages-and-sharing.md) `grants-door` | 2026-12-07 `52176278` (byte for byte; private with a grant; a buyer's pinned agent 403, 200, 403); 2026-12-06 `5c7fcfd1` (public byte for byte; private with a grant; a pinned agent for a buyer); 2026-12-05 `5c7fcfd1` (public byte for byte, and private with a grant); 2026-12-04 `9dddc92b` (public, and private with a grant); 2026-12-03 `83624184` (public, private with a grant, and a pinned agent for a buyer) | paid packages pending |
| Package page | `src/server.ts` `packagePageAccess`; `src/pages.ts` `renderPackagePage` | [Package details](./package-details.md) | 2026-12-07 `52176278` (an ontology-pack with "2 Versions", an Indicator, a strategy, watch packs with records, a priced and a composite pack, a feed, a held agent's banner, an engine agent); 2026-12-06 `5c7fcfd1` (an ontology-pack with its Versions tab, watch packs with records, a priced and a composite pack, a feed, a held agent's banner, an engine agent); 2026-12-05 `5c7fcfd1` (an Indicator with its Versions tab, watch packs with records, a composite pack, a feed, a held agent's banner); 2026-12-04 `9dddc92b` (an Indicator, a watch pack with a record, a composite pack, a held agent's banner, a feed); 2026-12-03 `83624184` (ontology-pack, Indicator, a wrun-7 Strategy table, a bundle-engine agent's Engine and Permissions rows, unlisted, private for anonymous and for its owner, a feed) | managed variants pending |
| Share cards and preview tags | `src/share-card/serve.ts` `createShareCards`, `render.ts`; `src/pages.ts` `layout` | [Package details](./package-details.md) `package-card`; [Public scope page](./public-scope.md) `scope-card` | 2026-12-07 `52176278` (the package and scope cards and `og:image`); 2026-12-06 `5c7fcfd1` (the package and scope cards and `og:image`); 2026-12-04 `9dddc92b` (the package card); 2026-12-03 `83624184` | a card exists only after an anonymous page render |
| Publisher (scope) page | `src/server.ts` `route`; `src/pages.ts` `renderScopePage` | [Public scope page](./public-scope.md) | 2026-12-07 `52176278` (15 public packages, `/v1/scopes/acme`); 2026-12-06 `5c7fcfd1` (seven rows, `/v1/scopes/acme`); 2026-12-05 `5c7fcfd1` (six rows); 2026-12-04 `9dddc92b`; twelve rows 2026-12-03 `83624184` | publisher marks pending; from source the community author page's cards carry the ⋯ menu with the viewer's pins and saves (`cardRowsOf` in `src/community/people/render.ts`), not driven signed in |
| Report a package | `src/server/routes/reports.ts` `createReportRoutes` | [Report a package](./report-a-package.md) | 2026-12-07 `52176278` (form, JSON door, its updates, the 429 and the 415); 2026-12-06 `5c7fcfd1` (form, JSON door, its updates, the 429 and the 415); 2026-12-05 `5c7fcfd1` (form, JSON door, its update and 415); 2026-12-04 `9dddc92b` (form, JSON door); the limit 2026-12-03 `83624184`; refusals 2026-12-02 `afb1b7c4` | none |
| Marketplace info and terms, and the `/policies` redirect | `src/pages.ts` `renderHowMarketplaceWorksPage`, `renderMarketplaceTermsPage`; `src/server.ts` (`/policies`) | [Marketplace pages](./marketplace-pages-and-artwork.md) | 2026-12-07 `52176278` (both pages and the redirect); 2026-12-06 `5c7fcfd1` (both pages and the redirect); 2026-12-05 `5c7fcfd1` (both pages and the redirect); 2026-12-04 `9dddc92b` | none |
| Cover artwork collection | `src/server/routes/artwork.ts` `createArtworkRoutes`; `src/artwork/catalog.ts` | [Marketplace pages](./marketplace-pages-and-artwork.md) `artwork` | 2026-12-07 `52176278` (`/v1/artwork`, `night.webp`; the cover editor's library pick); 2026-12-06 `5c7fcfd1` (`/v1/artwork`; the cover editor's library pick); 2026-12-05 `5c7fcfd1` (`/v1/artwork`; the cover editor's library pick); 2026-12-04 `9dddc92b` | none |
| Static assets | `src/main.ts` `serveAsset` (`/static/:file`) | [Marketplace pages](./marketplace-pages-and-artwork.md) `static-assets` | 2026-12-07 `52176278` (css, js, unknown file, metrics family); 2026-12-06 `5c7fcfd1` (css, js, unknown file, metrics family); 2026-12-03 `83624184` (css, js, unknown file, metrics family) | none |
| Health and metrics, with request counts by route family | `src/server.ts` (health); `src/metrics.ts` `HTTP_REQUESTS_METRIC`; `src/server/request-metrics.ts` `requestLabels` | [Marketplace pages](./marketplace-pages-and-artwork.md) `health`, `request-metrics` | 2026-12-07 `52176278` (health, the publish counter by kind, `http_requests_total` rising for `/v1/search`, `unknown`, `preflight`, `/static/:file`, the `/guide` families); 2026-12-06 `5c7fcfd1` (health, the publish counter, `http_requests_total` rising for `/v1/search`, `unknown`, `preflight`, the `/guide` families); 2026-12-05 `5c7fcfd1` (health, the publish counter, `/guide/:page` and `unknown`); 2026-12-04 `9dddc92b` (health and the publish counter); 2026-12-03 `83624184` (`http_requests_total`, `unknown`, `preflight`, `/static/:file`) | a custom `METRICS_APP` not set; from source, `om_registry_executor_reads_total` labels by `executor`, not driven |
| The om guide: index, chapters, the write-up, cookbook and recipes, videos, fonts, copy buttons, theme, header link | `src/guide/` (`GUIDE_PAGES`, `GUIDE_POST`, `renderGuidePostPage`, `GUIDE_RECIPES`, `GUIDE_WATCHES`, `GUIDE_MEDIA_FILES`, `renderGuideCookbookPage`, `renderGuideRecipePage`, `guideMediaResponse`, `script.ts`, `style.ts`); `src/server.ts` (`/guide`, `/guide/cookbook`); `src/pages.ts` `guideNavLink` | [The om guide](./om-guide.md) `guide-post`, `guide-cookbook`, `guide-recipe`, `guide-watches` and the chapter sub-features | 2026-12-07 `52176278` (header link, hero, three copy controls, the write-up, cookbook, 16 recipes, "Keep going", video, pager, light theme, 67 media files, ranges); 2026-12-06 `5c7fcfd1` (header link, hero, every copy control reading "Copied", the write-up, cookbook, recipes, "Keep going", video, pager, light theme, pages, media, ranges); 2026-12-05 `5c7fcfd1` (the hero's "New" link, `/guide/whats-new`, the cookbook); index and cookbook 2026-12-04 `9dddc92b`; 2026-12-03 `83624184` (off and on, the hero's "Discover the cookbook" and agent stack, eight pages, the cookbook and 16 recipes, 66 media files and a font, video, pager, a seeded "Keep going" link, light theme, media ranges, the sidebar's last link above the fold); copy controls 2026-12-02 `afb1b7c4` | none; the guide hero's agent link still reads the brand marks to a screen reader (see the product gaps) |
| Cover editor | `src/artwork/page.ts`; `artwork.getPage`, `postPage`, `putArtwork` | [Sign-in and the account page](./sign-in-and-account.md) `cover-editor` | 2026-12-07 `52176278` (library pick and save); 2026-12-06 `5c7fcfd1` (library pick and save); 2026-12-03 `83624184` (library pick and save) | Upload, Shuffle and the bearer `PUT …/artwork` pending |
| Discover home, its Shelf and Filters, agents directory, saved, surprise | `src/community/discover/*` (`catalogWorkspace`, `catalog-page.ts`, `catalog-script.ts`, `agents-page.ts`); `/@scope/:name/save`, `/unsave`, `/hide` | [Community](./community.md) `discover-home`, `catalog-filters`, `agents-directory`, `saved`, `surprise` | 2026-12-07 `52176278` (home, the Filters drawer with the Agent filter, `/agents`, `/surprise`); 2026-12-06 `5c7fcfd1` (the Filters drawer with the Agent filter, `/surprise`, `/agents` signed in); 2026-12-05 `5c7fcfd1` (the Shelf navigation, `/agents` and `/saved` signed in); the Agent filter and hide 2026-12-04 `9dddc92b`; the Free filter 2026-12-02 `afb1b7c4` | a paid row, the narrow-screen drawer, the Shelf links' targets and `/discover/reset` pending; `GET /discover/last-posts?names=` answers JSON (`{}` with no posts) and `/discover/speculation-rules` the prerender rules, read by `curl` only |
| Reviews, discussion, votes, community report | `src/community/reviews`, `threads`, `moderation` | [Community](./community.md) `discussion`, `reviews`, `community-report` | 2026-12-07 `52176278` (a comment with an image, a 4-star review, an upvote, a comment report); 2026-12-06 `5c7fcfd1` (a comment with its author's picture, a 4-star review, an upvote, a comment report); 2026-12-05 `5c7fcfd1` (a comment with its author's picture); upvote, 4-star review and comment report 2026-12-04 `9dddc92b` | replies, edits, deletes, "Helpful" and review reports pending |
| People follow and Following | `src/community/people/` (`/following`, `/following/authors`, `/people/follow`, `/people/unfollow`, `/people/cancel-request`) | [Community](./community.md) `follow`, `following-pages` | 2026-12-07 `52176278` against the stand-in relay (follow from a `/watches` hover card, Follow and Unfollow in the Author box, a manual-policy request and its cancel, `/following`, `/following/authors`); 2026-12-06 `5c7fcfd1` against the stand-in relay (follow from a `/watches` hover card and from the Author box, a manual-policy request and its cancel, unfollow, `/following/authors`); 2026-12-05 `5c7fcfd1` against the repo's stand-in relay (`stub-relay.ts`): follow, a request to a manual-policy author and its cancel, unfollow, `/following`, `/following/authors` | the real chat relay; the author page's control, the no-script notices with Undo, the relay's refusals (403, 429, 400) and the dead-key path pending |
| Creator profile pictures on every page | `src/community/pictures.ts` `picturesOf`; `src/community/people/graph.ts` `profilesOf`; `src/community/people/avatar-origins.ts`; `src/server/http.ts` `pageSecurityHeadersFor`; `src/agents/present.ts` `publisherLine` | [Community](./community.md) `creator-pictures` | 2026-12-07 `52176278` (header, `/watches` rows, the letter "M"); 2026-12-06 `5c7fcfd1` (header, Author box, `/watches` rows, a comment, `/agents`; the letter "M"); 2026-12-05 `5c7fcfd1` (header, Author box, `/watches` rows and authors, a comment, `/agents`, the listing editor; a letter for a picture off the origin list; a signed-out page through `OM_REGISTRY_PEOPLE_KEY`) | reviews' pictures, the 2 s deadline and the boot refusal of a bad origin entry pending |
| Key sign-in | `src/server/routes/key-login.ts`; `src/community/login-page.ts` | [Sign-in and the account page](./sign-in-and-account.md) `key-door`, `key-refused` | 2026-12-07 `52176278` (the door and its refusals); 2026-12-06 `5c7fcfd1` (the door on lanes 18130 and 18134); 2026-12-05 `5c7fcfd1` (the door on both lanes); 2026-12-04 `9dddc92b` (the door); refusals 2026-12-03 `83624184` | none |
| Sign-out and the signed-out page | `src/server.ts` `handleLogout`, `handleSignedOutPage` | [Sign-in and the account page](./sign-in-and-account.md) `sign-out` | 2026-12-07 `52176278` (from `/me` and through the `/logout` form); 2026-12-06 `5c7fcfd1` (from `/me` and through the `/logout` form); 2026-12-05 `5c7fcfd1` (from `/me` and from the community header's account menu); 2026-12-04 `9dddc92b` (from "Account details" on `/me`) | none |
| SSO sign-in | `src/server.ts` `handleLogin`, `handleSso`; `src/sso-login.ts` | [Sign-in and the account page](./sign-in-and-account.md) `sso-sign-in`, `sso-refused` | 2026-12-07 `52176278` against the orange stub (curl and browser, the four refusal pages); 2026-12-06 `5c7fcfd1` against an orange stub and a local ES256 key (`/login` to the chart app, `/sso` to `/me` in the browser, the four refusal pages, sign-out) | the real chart app and orange's real exchange |
| Web tokens for the chart app | `src/server/routes/web-tokens.ts` | [Sign-in and the account page](./sign-in-and-account.md) `web-tokens` | 2026-12-07 `52176278` (exchange, refusals, a bearer read, the CORS preflight from the chart origin, revoke); 2026-12-06 `5c7fcfd1` against the orange stub (exchange, a bearer read, the 400, 401 and 503, revoke) | a revoked token answers the seed-token lane's 503, not 401 (see the product gaps) |
| Account page | `src/server/routes/commerce.ts` `handleMePage`; `src/pages.ts` `renderMePage` | [Sign-in and the account page](./sign-in-and-account.md) `account-page` | 2026-12-07 `52176278` ("My watches" with its search, "My agents"); 2026-12-06 `5c7fcfd1` ("My watches" with its search, "My agents"); 2026-12-05 `5c7fcfd1` ("My watches" with its search, "My agents"); 2026-12-04 `9dddc92b` ("My watches", "My agents"); 2026-12-03 `83624184` (with "My watches" and its search, and "My agents") | the seller portal sections need `OM_COMMERCE` |
| Agent and watch listing editors | `/me/agents/:scope/:name/edit`, `/me/watches/:scope/:name/edit` | [Sign-in and the account page](./sign-in-and-account.md) `agent-listing-editor`, `watch-listing-editor` | 2026-12-07 `52176278` (both editors); 2026-12-06 `5c7fcfd1` (both editors); 2026-12-05 `5c7fcfd1` (both editors); 2026-12-03 `83624184` | none |
| Owner catalog and terms acceptance | `src/server/routes/packages.ts` `getMe`, `getMePackages`; `acceptTermsRoute` | [Owner lifecycle](./owner-lifecycle.md) `me`, `me-packages`, `terms-accept` | 2026-12-07 `52176278` (`/v1/me`, `/v1/me/packages`, terms); 2026-12-06 `5c7fcfd1` (`/v1/me`, `/v1/me/packages`, terms); 2026-12-05 `5c7fcfd1` (`/v1/me`, `/v1/me/packages`, terms); 2026-12-04 `9dddc92b` (`/v1/me`, `/v1/me/packages`); 2026-12-03 `83624184` | none |
| Owner lifecycle: yank, visibility, delete | `src/server.ts` `yankVersionRoute`, `patchPackage`, `deletePackageRoute` | [Owner lifecycle](./owner-lifecycle.md) `yank`, `visibility`, `delete` | 2026-12-07 `52176278` (yank, unyank, unlisted, delete); 2026-12-06 `5c7fcfd1` (yank, unyank, unlisted, delete); 2026-12-05 `5c7fcfd1` (yank, unyank, unlisted, delete); 2026-12-04 `9dddc92b` | none |
| Listing edits through the API | `src/server/routes/listing.ts` (`…/listing`) | [Private packages](./private-packages-and-sharing.md) `listing-edit` | 2026-12-07 `52176278` (a description edit); 2026-12-06 `5c7fcfd1` (a description edit); 2026-12-05 `5c7fcfd1` (a description edit); 2026-12-03 `83624184` | none |
| Plans, boost and launch date | `src/server/routes/plan.ts` `createPlanRoutes`; `src/server/routes/listing.ts` (`…/boost`, `…/launched-at`) | [Owner lifecycle](./owner-lifecycle.md) `plans`, `boost-and-launch` | 2026-12-07 `52176278` (a plan and its four refusals; boost and launch date and three refusals); 2026-12-06 `5c7fcfd1` (a plan on a priced pack and its four refusals; boost and launch date on a mirror-claimed `@om-core` builtin and their three refusals) | what a plan or a boost changes for a buyer or the ranking was not read |
| Watch pack page and its trading record, with what the judge passed on | `src/trading-record-page.ts` (`judgedHtml`); `src/server/routes/trading-record.ts`; `src/trading-record-steps.ts` `shownTradingSteps`; `src/trading-record-verify.ts` | [Watch pack page](./watch-pack-and-trading-record.md) `watch-page`, `record-empty`, `record-shown`, `record-lists`, `record-judged`, `record-door`, `record-dropped`, `catalog-watch-row` | 2026-12-07 `52176278` (a paper record with trades, signals and `markets`; the Judged and Latest rows; Signals, Thesis, market links, "$" and 1D; the door's refusals; delete; the kind change's drop); 2026-12-06 `5c7fcfd1` (a paper record with trades, signals and `markets`; the Judged and Latest rows; the priced pack's Judged row; Signals, Thesis, market links, "$" and 1D; the door's refusals; the kind change's drop); 2026-12-05 `5c7fcfd1` (a paper record with an open position, trades, signals and `markets`; the Judged and Latest rows and the priced pack's Judged row; the door's 503, 403, 400, 422s and 409); 2026-12-04 `9dddc92b` (the "Paper trading" badge on the head, the record tab, the curve's name and the home row); 2026-12-03 `83624184` (the headline, the Performance panel, the list tabs, "Shown 5 minutes late", market links, "Thesis", "$" and 1D, delete, the drop on a kind change) | real-money, Polymarket and multi-run records, the Fills tab (real records only) and followable or shared packs pending; a Polymarket record's market links need Gamma (`OM_REGISTRY_TRADING_RECORD_VENUE_CHECKS`, on when unset) |
| A priced watch pack shows its results, never its edge | `src/watch-pack-page.ts` `watchPackPageData`; `src/pages.ts` `RECIPE_GOES_TO`; `src/trading-record-page.ts` `LISTED_IN`; `src/server/routes/packages.ts` `blanksShownTo`; `src/search/corpus.ts` `searchDocOf` | [Watch pack page](./watch-pack-and-trading-record.md) `priced-results-only`, `priced-no-recipe`, `priced-blanks`, `priced-search` | 2026-12-07 `52176278` (the priced desk anonymously; owner-only blanks; relevance search); 2026-12-06 `5c7fcfd1` (a one-time pack's page and record, anonymous); 2026-12-03 `83624184` (one-time and subscription packs: page, record, rail, summary, metadata batch, relevance search, catalog badge) | a real record's address row; a priced pack with no description (its pitch from the follow contract) needs a followable share |
| A watch's parts, its agents as cards and the agent's "Used by" | `src/pages.ts` `watchPartsSection`, `watchAgentCard`; `src/server.ts` `agentCardsOf`; `src/watch-pack-page.ts` `partsViewOf`; `src/watch-packs.ts` `agentPinsOf`; `src/server/agent-used-by.ts`; `src/community/card.ts` `needsAgentsChip` | [Watch pack page](./watch-pack-and-trading-record.md) `watch-parts`, `agent-used-by`, `agent-pins` | 2026-12-07 `52176278` (the name-only card anonymously, the linked card for the owner, "Used by 2 watches", "repaired 3 days ago", the two pin refusals); 2026-12-06 `5c7fcfd1` (the name-only card anonymously, the linked card for the owner, "Used by 1 watch", "repaired 3 days ago", `dependency_unused`); 2026-12-04 `9dddc92b` (the name-only card for a stranger, the linked card for the owner and, with the community on, for anyone; no head pill; the home badge; "Used by 1 watch"); a buyer's link, the community chip and two pin refusals 2026-12-03 `83624184` | a posts-only pack with parts needs a followable share; "and N more" needs more than 20 pinning packs |
| A watch's Series block: trust line, provider record, last repair, one-reading point, "Open on charts" | `src/pages.ts` `watchTrustLine`, `seriesSection`; `src/watch-pack-page.ts` `seriesViewOf`, `lastRepairOf`, `openOnChartOf` | [Watch pack page](./watch-pack-and-trading-record.md) `series-block`, `last-repair` | 2026-12-03 `83624184` for `last_repair` only (the repair line alone and its two refusals) | live verification pending for the Series block: it needs a followable share (device proof, the topics service) naming a `feed`; the same trust words are proved on a feed page |
| The Watches page: one creator row per watch pack, its rails, sorting, paging and live numbers | `src/community/discover/watches-page.ts` (`renderWatchesPage`, `watchPostHtml`), `watches-rail.ts`, `watches-feed-script.ts`, `watch-post.ts` `watchPostOf`, `watches-live.ts`, `shelf.ts`; `src/community/discover/index.ts` `watchesPage`, `watchesLiveRoute`; `src/store/trading-records.ts` `headlinesOfMany` | [Community](./community.md) `watches-page`, `watch-row`, `watches-paging`, `watches-following`, `watches-live`, `watch-post-save`, `not-interested` | 2026-12-07 `52176278` (anonymous and signed in: landmarks, pictures, "Install, 1 install" and "Popular today" after the 60 s corpus cache turned over, the hover card, Follow from it, the Following tab, paging, `?topic=`, Save, Not interested, the live book and its 400, `/?shelf=watches`); 2026-12-06 `5c7fcfd1` (anonymous and signed in: "Popular today" after one versionless resolve and that row's "Install, 1 install"; the hover profile card signed out and in; Follow from the card; the Following tab with follows; Save and Not interested; the live book and its 400; `/?shelf=watches`); 2026-12-05 `5c7fcfd1` (anonymous and signed in: rows with pictures, the install pill, book and "Alerts when" heroes; Browse and Topics; `?sort=new`, `?topic=`; "Authors to follow"; paging; the signed-in Following tab with no follows; Save and the rail's count; the live book and its 400; `/?shelf=watches`); Not interested 2026-12-04 `9dddc92b` | live verification pending for the series and post heroes with "+ N more" and "Open in charts" (a share with a public door, the relay and search v2), the back restore (with 13 packs the scripted page loads every row at once, so a restore cannot be told from a fresh load) and the live numbers' flash |
| Pin to top, the Pinned shelf, the ⋯ card menu and Customize this page | `src/community/card-menu.ts` `cardActionsMenu`; `src/community/pinned-shelf.ts`; `src/community/customize-dialog.ts`; `src/community/page-sections.ts` `PAGES`; `src/community/discover/catalog-preferences.ts`; `POST /discover/catalog/preferences` | [Community](./community.md) `card-menu`, `pins`, `pinned-shelf`, `customize` | 2026-12-07 `52176278` (a pin on `/watches` kept after a reload, Unpin; Customize hiding and restoring "Authors to follow"); 2026-12-06 `5c7fcfd1` (a first pin filling the left rail, still there after a reload, Unpin; Customize hiding and restoring "Authors to follow"); 2026-12-05 `5c7fcfd1` (the menu on `/watches`; a first pin stamping the shelf into the left rail; Customize with Popular today and Authors to follow, hiding Authors to follow, Reset, switching it back); 2026-12-04 `9dddc92b` (the menu on `/`, `/agents` and `/saved`; the pin JSON with its 404 and 401; the page-sections JSON with its 409) | the 21st pin, drag reordering, the arrow buttons, the shelf's fold and the author and Following pages' menus pending |
| Connector boot checks and Whop's reason on a failed sign-in | `src/connectors/whop/client.ts` `checkAppCredentials`; `src/connectors/whop/index.ts` `logAppCredentials`, `memberCallback`; `src/connectors/discord/index.ts` `logBotToken`; `src/main.ts` | [Connectors](./connectors.md) `whop-credentials-check`, `whop-sign-in-failure`, `discord-token-check` | 2026-12-07 `52176278` (the Whop check's three lines over three boots and both sign-in failure lines against a local Whop stub); 2026-12-06 `5c7fcfd1` (the Whop check's three lines over three boots and both sign-in failure lines against a local Whop stub); 2026-12-04 `9dddc92b` (the Whop check's refused, ok and not-checked lines and both sign-in failure lines against a local Whop stub) | the Discord check is from source only: its API base is fixed to discord.com, and a live Discord app needs the orange service key env |
| Install and follow receipts | `src/server.ts` `installReceiptRoute`, `followReceiptRoute` | [Watch pack page](./watch-pack-and-trading-record.md) `install-receipt`; [Community](./community.md) `reviews` | 2026-12-07 `52176278` (a watch pack's install and follow receipts; an agent's install receipt with the community on); 2026-12-06 `5c7fcfd1` (a watch pack's install and follow receipts; an agent's install receipt with the community on); 2026-12-05 `5c7fcfd1` (a watch pack's install receipts); 2026-12-04 `9dddc92b` (an agent's install receipt with the community on); 2026-12-03 `83624184` (watch pack, its follow receipt; agent with the community on) | none |
| Package follow and wanted | `src/server/routes/package-follow.ts`, `wanted.ts` | [Watch pack page](./watch-pack-and-trading-record.md) `follow-and-wanted` | 2026-12-06 `5c7fcfd1` (refusals only); 2026-12-05 `5c7fcfd1` (refusals only); 2026-12-03 `83624184` (refusals only) | a live follow needs a verified share and the relay; a wanted list needs a recipe with a list-backed blank (`test/haze-fixture.ts`) |
| Seen marks and reach | `src/server/routes/package-reach.ts` | [Private packages](./private-packages-and-sharing.md) `seen-and-reach` | 2026-12-07 `52176278` (marks, the owner's `"reason":"owner"`, the owner's read); 2026-12-06 `5c7fcfd1` (marks, the owner's mark refused, the owner's read); 2026-12-05 `5c7fcfd1` (a mark, the owner's mark refused as `owner`, the owner's read; a watch pack's mark answers 422 and its reach 404, since reach is an Indicator's); 2026-12-04 `9dddc92b` (a mark and the owner's read); 2026-12-03 `83624184` (marks and the owner gate) | a non-zero count needs the rollup of a completed UTC day |
| Devices: enroll, approve, deny, list, rename, revoke | `src/server/routes/devices.ts`, `devices-pages.ts` | [Devices](./devices.md) | 2026-12-07 `52176278` (enroll, approve, rename, remove, deny); 2026-12-06 `5c7fcfd1` (enroll, approve, rename, remove, deny); 2026-12-05 `5c7fcfd1` (enroll and approve); 2026-12-04 `9dddc92b` (enroll and approve); the rest 2026-12-03 `83624184` | key rotation pending |
| Saved watches and watch salt | `src/server/routes/saved-watches.ts`, `watch-salt.ts` | [Saved watches](./saved-watches.md) | 2026-12-07 `52176278` (salt, create, conflict, `If-Match` update and its 409, another account's read, delete); 2026-12-06 `5c7fcfd1` (salt, create, conflict, update with `If-Match`, another account's list, delete); 2026-12-05 `5c7fcfd1` (salt, create, conflict, another account's list, delete); 2026-12-04 `9dddc92b` (salt, create, another account's list); the rest 2026-12-03 `83624184` | the credential scan, runs-on and size limits pending |
| Grants, Access API, access keys | `src/server/routes/access-api.ts`, `package-access.ts`, `package-access-keys.ts`, `owner-access-keys.ts`; `/@scope/:name/grants` | [Private packages](./private-packages-and-sharing.md) `private-page-owner`, `grants-door`, `access-api`, `access-keys` | 2026-12-07 `52176278` (the panel's grant and revoke, the Access API, an access key); 2026-12-06 `5c7fcfd1` (the panel's grant and revoke, the Access API, an access key); 2026-12-05 `5c7fcfd1` (grant, the Access API, an access key); 2026-12-04 `9dddc92b` (grant and revoke through the API); 2026-12-03 `83624184` (with the panel's grant form) | groups, `/v1/me/access-keys` and `/access/batch` pending |
| Sharing: invite links, access requests, hub | `src/server/routes/package-sharing.ts`, `sharing-hub.ts` | [Private packages](./private-packages-and-sharing.md) `invite-ask`, `invite-join`, `sharing-reads` | 2026-12-07 `52176278` (ask mode with its approval, join mode, rotation, the hub reads); 2026-12-06 `5c7fcfd1` (an invite link in ask mode); 2026-12-05 `5c7fcfd1` (an invite link in ask and join mode); 2026-12-03 `83624184` | personal links pending |
| Discord and Whop connectors | `src/server/routes/connections.ts`; `src/connectors/*` | [Connectors](./connectors.md) | 2026-12-07 `52176278` (Discord fixture: install, the spent callback, map, sync, `…/sources`, disconnect; the Whop start refusal); 2026-12-06 `5c7fcfd1` (Discord fixture: install, the spent callback, map, sync, `…/sources`, disconnect; the Whop start refusal); 2026-12-05 `5c7fcfd1` (Discord fixture: install, map, sync, disconnect; the Whop start refusal); 2026-12-04 `9dddc92b` (Discord fixture: install, map, sync, disconnect); the Whop refusal 2026-12-03 `83624184`; the account check 2026-12-02 `afb1b7c4` | Whop company keys, members and webhooks pending |
| Browser publish handoff | `src/server/routes/web-publish.ts` | [Publish a package](./publish-a-package.md) `web-publish-handoff` | 2026-12-07 `52176278` against the orange stub (the handoff page with its terms checkbox; `POST /publish/web` from the page: `terms_required`, `scope_not_username`, then a publish) | the `postMessage` exchange with a real chart window; the page's own `fetch` stood in for the form submit |
| Marketplace buy and sell pages, stores, the public seller page | `src/server/routes/commerce.ts` `createCommerceRoutes`, `handleSellerPublicPage` (`/seller/:id`, `/store/@seller`, `/store/@seller/:listing`) | [Marketplace storefront](./commerce-storefront.md) `store-seller`, `store-listing`, `seller-redirect` | 2026-12-07 `52176278` against a stub of orange's listing reads (`/store/@handle`, a listing, two 404 pages, `/seller/:id` and `/buy?scriptId=` redirects) | `/sell`, the list wizard, checkout and the real orange pending |
| Seller actions on the account page | `/me/listings/publish`, `resume`, `pause`; `/me/promotions/sale`; `/me/payouts/dashboard`; `/me/purchases/stop-subscription` | unmapped | live verification pending | `OM_COMMERCE=1` with a signed-in session and orange's seller status read; the storefront stub above does not answer it |
| Report a marketplace listing | `src/server.ts` `handleListingReportPage` | [Marketplace storefront](./commerce-storefront.md) `listing-report` | 2026-12-07 `52176278` (the form in the browser, "Report received", `putReport` at 1) | the stored row was not read back from an admin queue |
| Commerce and managed billing doors | `src/server/routes/package-grants-door.ts`, `package-sale-door.ts`, `managed-door.ts`; `/v1/commerce/terms/:account` | [Service doors](./service-doors.md) `commerce-terms`, `pinned-agent-grant` | 2026-12-07 `52176278` (terms read; the pinned agent's grant activated, mirrored and refunded; a managed activation); 2026-12-06 `5c7fcfd1` (terms read; the pinned agent's grant activated and refunded; a managed activation); 2026-12-05 `5c7fcfd1` (terms read); 2026-12-04 `9dddc92b` (terms read); 2026-12-03 `83624184` (terms read; a grant activated and refunded on a pack that pins a private agent, and the agent's mirrored row) | sale writes and the managed door's other writes pending |
| Managed strategies | `src/server/routes/managed.ts` `managedApi`; `src/managed-strategy.ts`; `/v1/roster/:service`, `/events` | [Managed strategies](./managed-strategies.md) | 2026-12-07 `52176278` (publish, activation by package name, the arm, the roster and its events, another account's 403); 2026-12-06 `5c7fcfd1` (publish, activation by package name, the arm, the roster and its events, another account's 403) | state changes, heartbeat, presence, cancel and refund pending |
| Feed (live-series) package page | `src/feeds/feed-page.ts`; `src/feeds/relay-client.ts` `feedHeadFactsOf`; `src/pages.ts` `feedTrustWords`, `providerRecordRows`; `src/feeds/publish-check.ts` | [Feeds](./feeds.md) | 2026-12-07 `52176278` (publish, the page's rows, the provider-silent clock, search); 2026-12-06 `5c7fcfd1` (publish, the page's rows, the provider-silent clock, search); 2026-12-05 `5c7fcfd1` (publish, the page's rows, search); 2026-12-04 `9dddc92b` (publish, the page's rows, search); 2026-12-03 `83624184` (publish, the State row with both clocks, Provider and Text changes, RECORD, search) against a relay stub | the real relay, `feed_missing`, a dormant feed and an empty one pending |
| Internal and platform doors | `src/server/routes/stats-door.ts`, `paint-verdict-door.ts`; `src/server.ts` `mirrorPublish`, `enterpriseWrunCatalog`; `/v1/internal/tiers/rename`, `/v1/internal/sellers/:seller/status`, `/v1/internal/enterprise/wrun/packages/…` | [Service doors](./service-doors.md) `enterprise-catalog`, `catalog-support`, `door-admission` | 2026-12-07 `52176278` (the catalog read with the `orange` key, without one and with the mirror key; the support envelope; a tiers door's refusals; a mirror publish to `@om-core`); 2026-12-06 `5c7fcfd1` (the catalog read with the `orange` key, without one and with the mirror key; a tiers door's refusals; a mirror publish to `@om-core`); 2026-12-05 `5c7fcfd1` (the catalog read with and without the `orange` key, a tiers door's refusals); 2026-12-04 `9dddc92b` (the catalog read with the `orange` key); 2026-12-03 `83624184` (catalog read and its refusals, the support envelope at 2, 256, 257 and 1,024, admission without a key, with the commerce key and with each door's own key); the one-package read 2026-12-02 `afb1b7c4` | writes, the Enterprise package and distribution routes, tiers and seller status pending |
| Admin moderation | `src/server/routes/admin-pages.ts`; `src/pages-admin.ts`; `src/server/routes/moderation.ts`; `/v1/admin/reports*` | [Admin moderation](./admin-moderation.md) | 2026-12-07 `52176278` (the queue page, a case's dismiss, the audit, the JSON door, the community queue's dismiss); 2026-12-06 `5c7fcfd1` (the queue page, a case's dismiss, the audit, the JSON door, an account page, the community queue's dismiss); 2026-12-05 `5c7fcfd1` (the queue page, a case's dismiss, the JSON door); 2026-12-04 `9dddc92b` (the queue page and the JSON door); 2026-12-03 `83624184` (both queues, dismiss, suspend, both records, the JSON door) | ban, remove and the account pages pending |
| Scope review: hold, owner banner, approve, deny, re-hold | `src/agents/review-hold.ts`; `src/server.ts` `reviewHoldAfter`, `packagePageAccess`; `src/server/http.ts` `underReviewRefusal`; `src/server/routes/moderation.ts`; `src/pages-admin.ts` | [Scope review](./scope-review.md) | 2026-12-07 `52176278` (holds for `money:trade` and `secret:binance`, the held reads and page, the banner, the queue, approve, deny, the re-hold on `wallet:execute`, the not-held 409); 2026-12-06 `5c7fcfd1` (holds for `money:trade` and `secret:binance`, the held reads and page, the banner, the queue, approve, deny, the re-hold on `wallet:execute`); 2026-12-05 `5c7fcfd1` (holds for `money:trade` and `secret:binance`: the held reads, the tarball, search, the held page, the banner, the queue, approve, deny); 2026-12-04 `9dddc92b` (the held reads, search, the banner, the queue); 2026-12-03 `83624184` (held reads under contracts 5.81.0 tier names, search, the banner, the queue, approve, deny, re-hold, not held) | the entitlement verdict, a manifest-declared scope without an engine, the Mongo store and a stored hold with the switch off pending |
| Search judge and miss log | `src/search/judge.ts`; `/discover/judge`, `/discover/miss` | unmapped | live verification pending | community, search v2, `TYPESAFE_API_KEY` and judge accounts; verdicts call a hard-coded external URL (`JUDGE_URL`) |
| Site gates: the terms gate's refusal, the geo gate and the guest tier | `src/server/terms-gate.ts` `TERMS_GATE_ENV`; `src/geo-gate.ts` (`OM_REGISTRY_GEO_GATE`, `OM_BLOCKED_COUNTRIES`, `OM_BLOCKED_REGIONS`); `src/auth.ts` (`OM_REGISTRY_ALLOW_GUEST_PUBLISH`); `docs/features/site-modes-and-gates/README.md` | [Site gates](./site-gates.md) `terms-gate`, `geo-gate`, `guest-tier` | 2026-12-07 `52176278` (`terms_required` for a web token and on the handoff form; `region_blocked` for KP and UA-43; reads open; a guest publish refused); 2026-12-06 `5c7fcfd1` (`terms_required` then accepted; `region_blocked` for KP and UA-43 on a report and a PATCH, reads open; a guest publish refused) | a hand-set `OM_BLOCKED_REGIONS`, `OM_REGISTRY_ALLOW_GUEST_PUBLISH=1`, internal-only mode (`OM_REGISTRY_INTERNAL_ONLY`) and the kScript write fence (`REGISTRY_KSCRIPT_WRITE_FENCE`) pending |
| Comment images: upload and serve | `src/community/threads/attachments.ts`, `src/community/threads/index.ts` (`/@scope/:name/discussion/images/:image`) | [Community](./community.md) `comment-images` | 2026-12-07 `52176278` (a PNG attached to a comment, stored as webp and served 200 `image/webp` with the sandbox CSP to an anonymous reader; an unknown id 404) | the 4-image, 5 MB, 30-a-day and type refusals and the S3 store pending |
| Other env-gated behaviour: the v2 watch page, share notifications, the access sweep | `src/watch-pack-page.ts` `WATCH_PAGE_V2_ENV` (`OM_REGISTRY_WATCH_PAGE_V2`); `src/server/sharing-kit.ts` (`OM_REGISTRY_SHARE_NOTIFY`); `src/server/access-sweep.ts` (`OM_REGISTRY_ACCESS_SWEEP`) | [Private packages](./private-packages-and-sharing.md) `share-notify` for share notifications; the rest unmapped | 2026-12-07 `52176278` for two of three: the access sweep's boot line `access sweep on (a minute after boot, then daily; …)` and its first pass `removed 0 expired grant row(s)` in the lane log; share notifications off (`skipped_disabled`) and on (one `notify/package-share` post to a stub door, `share_notice_sent` 1) | the v2 watch page (`OM_REGISTRY_WATCH_PAGE_V2`) needs a fires-only followable share and an alert-topics stub; a sweep that removes a row needs a grant expired more than 7 days ago |

## Known product gaps

- With only seed tokens configured, a request with no bearer or an unknown bearer answers 503
  `verifier_not_configured` rather than 401 (2026-11-26; seen again through 2026-12-06). The key
  door's wrong-key answer is the same 503, and so is `…/:version/run-access` with no bearer on a
  private row, where the source documents 401 (2026-11-30; seen again 2026-12-03). A revoked web
  token is an unknown bearer too, and answers the same 503 (2026-12-06; seen again 2026-12-07 on
  `52176278`).
- The how-it-works page's h1 still names "kScript", a retired name (2026-11-26; seen again
  through 2026-12-07).
- The site footer's "Report abuse" link points to `#` on every page, and so do Status, Contact,
  Blog and Pricing (2026-11-26; seen again 2026-12-01; on `83624184` the footer in `src/pages.ts`
  still writes `href="#"` for all five; seen again 2026-12-04 on `9dddc92b`, 2026-12-05 on
  `5c7fcfd1` and 2026-12-07 on `52176278`).
- A missing package, a hidden package or an unclaimed scope answers a browser with a JSON error
  body (`application/json`, `{"error":{"code":"not_found",…}}`) instead of a page (2026-11-27;
  seen again 2026-12-01 for `/@acme/nope` with `accept: text/html`, and `/guide` on a lane without
  the guide answers the same; 2026-12-02 a package held for review answers a stranger's browser
  the same JSON; seen again 2026-12-03 for the held page and `/guide` off, and 2026-12-04 and
  2026-12-05 for `/@acme/nope`; 2026-12-06 for an agent with the community off and a held agent's
  page; 2026-12-07 for an internal-only agent and a private package, while the commerce store's
  missing seller and listing do answer HTML 404 pages).
- The guide hero's agent link reads "Claude OpenAI Grok Bot Copy the guide for your agent" to a
  screen reader: the three brand marks in front of the label are not hidden, while the "+3"
  circle beside them is `aria-hidden` (2026-12-02, `afb1b7c4`; seen again 2026-12-03 on
  `83624184`, 2026-12-04 on `9dddc92b` and 2026-12-06 on `5c7fcfd1`, where the link's accessible
  tree is `img "Claude"`, `img "OpenAI"`, `image "Grok Bot"` and the label; on 2026-12-07 on
  `52176278` the marks are still `span.guide-brand-mark` with `role="img"` and an `aria-label`).
- The Watches page's install pill and "Popular today" count install requests (the versionless
  resolve `GET /v1/packages/:scope/:name`, `"basis":"install_requests"` in the summary's
  `downloads`), while the package page's Installs row counts install receipts, so one pack shows
  two install numbers: after an install receipt (`"install_accounts":1`), `/@rival/w1` reads
  Installs 1 and its `/watches` row reads "Install, 0 installs" (2026-12-05, `5c7fcfd1`). On
  2026-12-06 one resolve of `@rival/w3` gave its row "Install, 1 install" and the "Popular today"
  row, while a tarball download of `@rival/w2` and a receipt on `@rival/w1` left both at 0. The
  2026-12-05 entry said the pill counts tarball downloads; it counts the resolve.
- A `guest` tier publisher is refused with 401 `unauthorized` ("a valid bearer token is
  required"), which reads like a bad key rather than a tier rule (2026-12-06, `5c7fcfd1`; seen
  again 2026-12-07 on `52176278`).
