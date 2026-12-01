# OpenMarket registry verification map

The maintained source for proving user-visible registry behavior. Read this index before driving,
then use the matching feature file as the recipe.

## Baseline preconditions

- Run the lane from a disposable openmarket-registry worktree with a fresh
  `bun install --frozen-lockfile`, and start it with `$CR up` on an assigned port in 18097-18197.
  Bind `127.0.0.1`. The repo pins Bun 1.4.3 (`packageManager`); the 2026-11-27 to 2026-12-02
  passes ran the host's only Bun, 1.3.14, and the lanes booted and drove cleanly.
- A lane that publishes starts with seed tokens. Two accounts cover the owner and another reader:
  `OM_REGISTRY_STATIC_TOKENS='{"dev-token":{"account_id":"acct-dev","tier":"pro"},"other-token":{"account_id":"acct-other","tier":"pro"}}' $CR up`.
  Leave `OM_REGISTRY_PLATFORM_API_URL` and `OM_REGISTRY_AUTH_BASE_URL` unset. Add
  `OM_REGISTRY_NEW_NAME_BURST=20` to a lane that publishes more than five new names for one
  account; otherwise the sixth answers 429 `new_name_limit`.
- Some surfaces need their own env, restarted with `$CR down` and `$CR up`. Every env below except
  the community's can share one lane: on 2026-12-02 lane A carried Indicators, the guide, watch
  packs, the key door, admin, reach, the service keys and the connector fixtures, with bundle
  engines off, and drove all their guides. The community changes the home page and makes agents
  public, so give it its own lane; lane B carried it with the key door, admin, Indicators, bundle
  engines and scope review:
  - `REGISTRY_WRUN_KINDS=on` for Indicators.
  - The watch-pack env in [Watch pack page and trading record](./watch-pack-and-trading-record.md).
  - `OM_REGISTRY_KEY_LOGIN=1` for a browser session through the key door
    ([Sign-in and the account page](./sign-in-and-account.md)), plus
    `OM_REGISTRY_ADMIN_ACCOUNTS=acct-dev` for [Admin moderation](./admin-moderation.md) and an https
    `OM_REGISTRY_ALERT_SHARE_ORIGIN` for [Devices](./devices.md).
  - `OM_REGISTRY_COMMUNITY=1` for [Community](./community.md); it changes the home page and makes
    agents public.
  - The connector fixtures in [Discord and Whop connectors](./connectors.md) and the service keys
    in [Service doors](./service-doors.md).
  - `OM_REGISTRY_GUIDE=1` turns on [the om guide](./om-guide.md) and can share any lane.
  - `OM_REGISTRY_ENGINE_BUNDLE=on` takes bundle-engine agents; off, they are refused with
    `engine_bundle_disabled` ([Publish a package](./publish-a-package.md) `agent-engine`).
  - `OM_REGISTRY_SCOPE_REVIEW=on` holds packages that declare a tier-4 or higher scope
    ([Scope review](./scope-review.md)). Both are strict words: `on`, `off` or unset.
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
`OM_REGISTRY_SCOPE_REVIEW` with its held section on `/admin/reports`, and the Whop sign-in nonce;
no new route path. Scope review is a new row and guide; the publish, guide and trading-record rows
changed).
Sources: the route chain in `src/server.ts` (`createRegistryServer`), the route factories in
`src/server/routes/`, `src/pages.ts`, `src/pages-admin.ts`, `src/community/`, `src/connectors/`,
`src/trading-record-page.ts`, `src/guide/` and `docs/features/`. "Bare lane" means a lane started
with only the port, host and public URL, plus seed tokens where publishing is needed.

| User outcome | Product source path | Guide / sub-feature | Live verification | Prerequisite or gap |
|---|---|---|---|---|
| Browse the catalog, its empty state and its rows | `src/server.ts` `route` (home); `src/pages.ts` `renderHome`, `SOON_CATEGORIES` | [Catalog and search](./catalog-search.md) `catalog-empty`, `catalog-rows`, `catalog-cards` | 2026-12-02 `afb1b7c4` | ranking between several rows and priced rows pending |
| Search from the page | `src/pages.ts` `renderHome`, `siteHeader` | [Catalog and search](./catalog-search.md) `catalog-search` | 2026-12-02 `afb1b7c4` (no match, and a hit inside the Indicators filter) | ranking between several rows pending |
| Filter the catalog by kind | `src/pages.ts` `categoryCards`; `src/alert-share/kinds.ts` `listsKind` | [Catalog and search](./catalog-search.md) `catalog-kind` | 2026-12-02 `afb1b7c4` (Indicators; Watch packs card) | none |
| Agents closed to the public until the community is on | `src/alert-share/kinds.ts` `INTERNAL_ONLY_KINDS`, `internalOnlyKinds`; `src/server.ts` `internalOnlyGate`; `src/server/listing-predicate.ts` `isListingEligible` | [Package details](./package-details.md) `internal-only`, `internal-only-off` | 2026-12-02 `afb1b7c4` (anonymous 404s, owner reads, public with the community on) | an internal reader needs an SSO session, a chart web token, or a bearer the platform `/users/me` names internal; not driven |
| Search and Indicator store API | `src/server/routes/packages.ts` `search`, `storeFront`, `storeList` | [Catalog and search](./catalog-search.md) `search-api`, `store-api` | 2026-12-02 `afb1b7c4` (search with rows; store front and list empty); store rows 2026-12-01 `27c78ff` | official rows need a publisher mark |
| Publish a package | `src/server.ts` `publish`, `publishCore`, `ensureScopeOwnable`; `src/agents/engine-bundle.ts` | [Publish a package](./publish-a-package.md) `publish-ok`, `publish-refused`, `listed-publish`, `wrun-gate`, `wrun-caps`, `agent-engine`, `new-name-limit` | 2026-12-02 `afb1b7c4` (ontology-pack, wrun-indicator, the settings and inputs caps, a wrun-7 strategy sheet and its refusals, agent-plugin, a bundle-engine agent off (422) and on (200), the per-platform refusal, recipe-only watch-pack, the new-name limit) | followable watch packs, feeds and managed strategies pending |
| Validate and drafts | `src/server.ts` `publishValidate`, `putDraftRoute` | [Owner lifecycle](./owner-lifecycle.md) `publish-validate`, `drafts` | 2026-12-02 `afb1b7c4` | drafts accept only the retired kscript-indicator kind, so only the refusal is drivable |
| Resolve and read package metadata | `src/server/routes/packages.ts` `getPackage`, `getSummary`, `postMetadata`; `src/server.ts` `getVersion`, `getVersionSource`, `resolveAliasRoute` | [Publish a package](./publish-a-package.md) `package-read`, `package-summary`, `version-read`, `alias-read` | 2026-12-02 `afb1b7c4` (with the metadata `POST` and the alias miss) | a resolving alias needs a migration-minted row; inline source needs a kind that carries it |
| Version entitlement and run access | `src/server.ts` `getVersionEntitlement`, `getVersionRunAccess` | [Private packages](./private-packages-and-sharing.md) `run-access`; [Service doors](./service-doors.md) `entitlement` | 2026-12-02 `afb1b7c4` (public and private rows, owner, another account and no bearer) | paid (402) and managed packages pending |
| Download a tarball | `src/server.ts` (`/tarballs`); `src/store/tarballs.ts` `FsTarballStore` | [Publish a package](./publish-a-package.md) `tarball-download`; [Private packages](./private-packages-and-sharing.md) `grants-door` | 2026-12-02 `afb1b7c4` (public, and private with a grant) | paid packages pending |
| Package page | `src/server.ts` `packagePageAccess`; `src/pages.ts` `renderPackagePage` | [Package details](./package-details.md) | 2026-12-02 `afb1b7c4` (ontology-pack, Indicator, a wrun-7 Strategy table, a bundle-engine agent's Engine and Permissions rows, unlisted, private for anonymous and for its owner) | managed variants pending |
| Share cards and preview tags | `src/share-card/serve.ts` `createShareCards`, `render.ts`; `src/pages.ts` `layout` | [Package details](./package-details.md) `package-card`; [Public scope page](./public-scope.md) `scope-card` | 2026-12-02 `afb1b7c4` | a card exists only after an anonymous page render |
| Publisher (scope) page | `src/server.ts` `route`; `src/pages.ts` `renderScopePage` | [Public scope page](./public-scope.md) | 2026-12-02 `afb1b7c4` (eight rows) | publisher marks pending |
| Report a package | `src/server/routes/reports.ts` `createReportRoutes` | [Report a package](./report-a-package.md) | 2026-12-02 `afb1b7c4` (form, JSON door, limit, refusals) | none |
| Marketplace info and terms, and the `/policies` redirect | `src/pages.ts` `renderHowMarketplaceWorksPage`, `renderMarketplaceTermsPage`; `src/server.ts` (`/policies`) | [Marketplace pages](./marketplace-pages-and-artwork.md) | 2026-12-02 `afb1b7c4` | none |
| Cover artwork collection | `src/server/routes/artwork.ts` `createArtworkRoutes`; `src/artwork/catalog.ts` | [Marketplace pages](./marketplace-pages-and-artwork.md) `artwork` | 2026-12-02 `afb1b7c4` | none |
| Static assets | `src/main.ts` `serveAsset` (`/static/:file`) | [Marketplace pages](./marketplace-pages-and-artwork.md) `static-assets` | 2026-12-02 `afb1b7c4` (css, js, unknown file, metrics family) | none |
| Health and metrics, with request counts by route family | `src/server.ts` (health); `src/metrics.ts` `HTTP_REQUESTS_METRIC`; `src/server/request-metrics.ts` `requestLabels` | [Marketplace pages](./marketplace-pages-and-artwork.md) `health`, `request-metrics` | 2026-12-02 `afb1b7c4` (`http_requests_total`, `unknown`, `preflight`, `/static/:file`) | a custom `METRICS_APP` not set; from source, `om_registry_executor_reads_total` labels by `executor`, not driven |
| The om guide: index, chapters, cookbook and recipes, videos, fonts, copy buttons, theme, header link | `src/guide/` (`GUIDE_PAGES`, `GUIDE_RECIPES`, `GUIDE_WATCHES`, `GUIDE_MEDIA_FILES`, `renderGuideCookbookPage`, `renderGuideRecipePage`, `guideMediaResponse`, `script.ts`); `src/server.ts` (`/guide`, `/guide/cookbook`); `src/pages.ts` `guideNavLink` | [The om guide](./om-guide.md) `guide-cookbook`, `guide-recipe`, `guide-watches` and the chapter sub-features | 2026-12-02 `afb1b7c4` (off and on, the hero's "Discover the cookbook" and agent stack, eight pages, the cookbook and 16 recipes, 66 media files and a font, video, pager, copy controls, a seeded "Keep going" link, light theme, media ranges) | the clipboard's contents are unreadable in the harness browser |
| Cover editor | `src/artwork/page.ts`; `artwork.getPage`, `postPage`, `putArtwork` | [Sign-in and the account page](./sign-in-and-account.md) `cover-editor` | 2026-12-02 `afb1b7c4` (library pick and save) | Upload, Shuffle and the bearer `PUT …/artwork` pending |
| Discover home, its Filters drawer, agents directory, saved, surprise | `src/community/discover/*` (`catalogWorkspace`, `catalog-page.ts`, `catalog-script.ts`); `/@scope/:name/save`, `/unsave`, `/hide` | [Community](./community.md) `discover-home`, `catalog-filters`, `agents-directory`, `saved`, `surprise` | 2026-12-02 `afb1b7c4` (with the Free and Agent filters) | a paid row, the narrow-screen drawer, hide, `/discover/reset`, `/discover/catalog/preferences` and `/discover/last-posts` pending |
| Reviews, discussion, votes, community report | `src/community/reviews`, `threads`, `moderation` | [Community](./community.md) `discussion`, `reviews`, `community-report` | 2026-12-02 `afb1b7c4` (comment, upvote, 4-star review, comment report) | images, replies, edits, deletes, "Helpful" and review reports pending |
| People follow and Following | `src/community/people/` (`/following`, `/following/authors`, `/people/follow`, `/people/unfollow`, `/people/cancel-request`) | unmapped | live verification pending | `OM_REGISTRY_PEOPLE_URL` (unset, Follow links out) |
| Key sign-in | `src/server/routes/key-login.ts`; `src/community/login-page.ts` | [Sign-in and the account page](./sign-in-and-account.md) `key-door`, `key-refused` | 2026-12-02 `afb1b7c4` | none |
| Sign-out and the signed-out page | `src/server.ts` `handleLogout`, `handleSignedOutPage` | [Sign-in and the account page](./sign-in-and-account.md) `sign-out` | 2026-12-02 `afb1b7c4` (with the key door) | none |
| SSO sign-in | `src/server.ts` `handleLogin`, `handleSso`; `src/sso-login.ts` | unmapped | live verification pending | `OM_REGISTRY_SSO`, the chart app URL, an orange stub answering `POST /api/v1/internal/marketplace/sso-exchange`, and a real ES256 key |
| Web tokens for the chart app | `src/server/routes/web-tokens.ts` | unmapped | live verification pending | `OM_REGISTRY_WEB_TOKENS=on` and SSO (the key door does not count) |
| Account page | `src/server/routes/commerce.ts` `handleMePage`; `src/pages.ts` `renderMePage` | [Sign-in and the account page](./sign-in-and-account.md) `account-page` | 2026-12-02 `afb1b7c4` (with "My watches" and its search, and "My agents") | the seller portal sections need `OM_COMMERCE` |
| Agent and watch listing editors | `/me/agents/:scope/:name/edit`, `/me/watches/:scope/:name/edit` | [Sign-in and the account page](./sign-in-and-account.md) `agent-listing-editor`, `watch-listing-editor` | 2026-12-02 `afb1b7c4` | none |
| Owner catalog and terms acceptance | `src/server/routes/packages.ts` `getMe`, `getMePackages`; `acceptTermsRoute` | [Owner lifecycle](./owner-lifecycle.md) `me`, `me-packages`, `terms-accept` | 2026-12-02 `afb1b7c4` | none |
| Owner lifecycle: yank, visibility, delete | `src/server.ts` `yankVersionRoute`, `patchPackage`, `deletePackageRoute` | [Owner lifecycle](./owner-lifecycle.md) `yank`, `visibility`, `delete` | 2026-12-02 `afb1b7c4` | none |
| Listing edits through the API | `src/server/routes/listing.ts` (`…/listing`) | [Private packages](./private-packages-and-sharing.md) `listing-edit` | 2026-12-02 `afb1b7c4` | none |
| Plans, boost and launch date | `src/server/routes/plan.ts`; `src/server/routes/listing.ts` (`…/boost`, `…/launched-at`) | unmapped | live verification pending | a plan needs a priced manifest; boost and launch date are platform-scope only |
| Watch pack page and its trading record | `src/trading-record-page.ts`; `src/server/routes/trading-record.ts`; `src/trading-record-steps.ts` `shownTradingSteps`; `src/trading-record-verify.ts` | [Watch pack page](./watch-pack-and-trading-record.md) `watch-page`, `record-empty`, `record-shown`, `record-lists`, `record-door`, `record-dropped`, `catalog-watch-row` | 2026-12-02 `afb1b7c4` (a paper record: the headline, the Performance panel, the Trades and Signals list tabs, market links to the chart app, "Thesis", "$" and 1D, the door's refusals and stale-snapshot conflict, delete, the drop on a kind change) | real-money, Polymarket and multi-run records, the Positions and Fills tabs, and followable or shared packs pending; a Polymarket record's market links need Gamma (`OM_REGISTRY_TRADING_RECORD_VENUE_CHECKS`, on when unset) |
| Install and follow receipts | `src/server.ts` `installReceiptRoute`, `followReceiptRoute` | [Watch pack page](./watch-pack-and-trading-record.md) `install-receipt`; [Community](./community.md) `reviews` | 2026-12-02 `afb1b7c4` (watch pack, its follow receipt; agent with the community on) | none |
| Package follow and wanted | `src/server/routes/package-follow.ts`, `wanted.ts` | [Watch pack page](./watch-pack-and-trading-record.md) `follow-and-wanted` | 2026-12-02 `afb1b7c4` (refusals only) | a live follow needs a verified share and the relay; a wanted list needs a recipe with a list-backed blank (`test/haze-fixture.ts`) |
| Seen marks and reach | `src/server/routes/package-reach.ts` | [Private packages](./private-packages-and-sharing.md) `seen-and-reach` | 2026-12-02 `afb1b7c4` (marks and the owner gate) | a non-zero count needs the rollup of a completed UTC day |
| Devices: enroll, approve, deny, list, rename, revoke | `src/server/routes/devices.ts`, `devices-pages.ts` | [Devices](./devices.md) | 2026-12-02 `afb1b7c4` | key rotation pending |
| Saved watches and watch salt | `src/server/routes/saved-watches.ts`, `watch-salt.ts` | [Saved watches](./saved-watches.md) | 2026-12-02 `afb1b7c4` | the credential scan, runs-on and size limits pending |
| Grants, Access API, access keys | `src/server/routes/access-api.ts`, `package-access.ts`, `package-access-keys.ts`, `owner-access-keys.ts`; `/@scope/:name/grants` | [Private packages](./private-packages-and-sharing.md) `private-page-owner`, `grants-door`, `access-api`, `access-keys` | 2026-12-02 `afb1b7c4` (with the panel's grant form) | groups, `/v1/me/access-keys` and `/access/batch` pending |
| Sharing: invite links, access requests, hub | `src/server/routes/package-sharing.ts`, `sharing-hub.ts` | [Private packages](./private-packages-and-sharing.md) `invite-ask`, `invite-join`, `sharing-reads` | 2026-12-02 `afb1b7c4` | personal links pending |
| Discord and Whop connectors | `src/server/routes/connections.ts`; `src/connectors/*` | [Connectors](./connectors.md) | 2026-12-02 `afb1b7c4` (Discord fixture: install, map, sync, disconnect, the account check; the Whop refusal) | Whop company keys, members and webhooks pending |
| Browser publish handoff | `src/server/routes/web-publish.ts` | unmapped | live verification pending | `OM_REGISTRY_WEB_PUBLISH=on` and SSO |
| Marketplace buy and sell pages, stores, the public seller page | `src/server/routes/commerce.ts` `createCommerceRoutes`, `handleSellerPublicPage` (`/seller/:id`, `/store/@seller`, `/store/@seller/:listing`) | unmapped | live verification pending | `OM_COMMERCE=1`, an orange stub for the marketplace listing routes, and an ES256 key |
| Seller actions on the account page | `/me/listings/publish`, `resume`, `pause`; `/me/promotions/sale`; `/me/payouts/dashboard`; `/me/purchases/stop-subscription` | unmapped | live verification pending | `OM_COMMERCE=1` and orange |
| Report a marketplace listing | `src/server.ts` `handleListingReportPage` | unmapped | live verification pending | `OM_COMMERCE=1` and orange |
| Commerce and managed billing doors | `src/server/routes/package-grants-door.ts`, `package-sale-door.ts`, `managed-door.ts`; `/v1/commerce/terms/:account` | [Service doors](./service-doors.md) `commerce-terms` | 2026-12-02 `afb1b7c4` (terms read) | grant, sale and managed writes pending |
| Managed strategies | `src/server/routes/managed.ts` `managedApi`; `/v1/roster/:service`, `/events` | unmapped | live verification pending | from source, publishable on any lane; a subscription needs the billing door and an alias row (`script_id`), and no lane route that writes one was found |
| Feed (live-series) package page | `src/feeds/feed-page.ts`; `src/feeds/publish-check.ts` | unmapped | live verification pending | `FEEDS_PUBLISH_ENABLED=on` and `FEEDS_RELAY_ORIGIN` at a relay (or stub) that answers `GET /api/v2/feeds/{scope}/{name}` with the publisher as owner, else 422 `feed_missing` |
| Internal and platform doors | `src/server/routes/stats-door.ts`, `paint-verdict-door.ts`; `src/server.ts` `mirrorPublish`, `enterpriseWrunCatalog`; `/v1/internal/tiers/rename`, `/v1/internal/sellers/:seller/status`, `/v1/internal/enterprise/wrun/packages/…` | [Service doors](./service-doors.md) `enterprise-catalog`, `catalog-support`, `door-admission` | 2026-12-02 `afb1b7c4` (catalog read and its refusals, the support envelope at 2, 256, 257 and 1,024, the one-package read, admission without a key, with the commerce key and with each door's own key) | writes, the Enterprise package and distribution routes, tiers and seller status pending |
| Admin moderation | `src/server/routes/admin-pages.ts`; `src/pages-admin.ts`; `src/server/routes/moderation.ts`; `/v1/admin/reports*` | [Admin moderation](./admin-moderation.md) | 2026-12-02 `afb1b7c4` (both queues, dismiss, suspend, both records, the JSON door) | ban, remove and the account pages pending |
| Scope review: hold, owner banner, approve, deny, re-hold | `src/agents/review-hold.ts`; `src/server.ts` `reviewHoldAfter`, `packagePageAccess`; `src/server/http.ts` `underReviewRefusal`; `src/server/routes/moderation.ts`; `src/pages-admin.ts` | [Scope review](./scope-review.md) | 2026-12-02 `afb1b7c4` (held reads, search, the banner, the queue, approve, deny, re-hold, not held) | the entitlement verdict, a manifest-declared scope without an engine, `secret:<name>`, the Mongo store and a stored hold with the switch off pending |
| Search judge and miss log | `src/search/judge.ts`; `/discover/judge`, `/discover/miss` | unmapped | live verification pending | community, search v2, `TYPESAFE_API_KEY` and judge accounts; verdicts call a hard-coded external URL (`JUDGE_URL`) |

## Known product gaps

- With only seed tokens configured, a request with no bearer or an unknown bearer answers 503
  `verifier_not_configured` rather than 401 (2026-11-26; seen again through 2026-12-02). The key
  door's wrong-key answer is the same 503, and so is `…/:version/run-access` with no bearer on a
  private row, where the source documents 401 (2026-11-30; seen again 2026-12-02).
- The how-it-works page's h1 still names "kScript", a retired name (2026-11-26; seen again
  through 2026-12-02).
- The site footer's "Report abuse" link points to `#` on every page, and so do Status, Contact,
  Blog and Pricing (2026-11-26; seen again 2026-12-01; on `afb1b7c4` the footer in `src/pages.ts`
  still writes `href="#"` for all five).
- A missing package, a hidden package or an unclaimed scope answers a browser with a JSON error
  body (`application/json`, `{"error":{"code":"not_found",…}}`) instead of a page (2026-11-27;
  seen again 2026-12-01 for `/@acme/nope` with `accept: text/html`, and `/guide` on a lane without
  the guide answers the same; 2026-12-02 a package held for review answers a stranger's browser
  the same JSON).
- The guide hero's agent link reads "Claude OpenAI Grok Bot Copy the guide for your agent" to a
  screen reader: the three brand marks in front of the label are not hidden, while the "+3"
  circle beside them is `aria-hidden` (2026-12-02, `afb1b7c4`).
