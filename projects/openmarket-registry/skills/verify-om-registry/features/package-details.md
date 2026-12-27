# Package details

A package page shows a published package to anyone allowed to see it: its title and summary, the
price and install command, the details and author cards, and Readme, Versions and Contents tabs.
Since `cd9229c0` (!359) agents and Indicators have their own page: a title head with the primary
action, the sections that say what the package does (an agent's "Try saying", "What it can do"
and Access; an Indicator's Plots, Settings and Inputs), and everything else in a closed Details
disclosure, with no tabs. An agent-plugin is hidden from the public while the community is off.
No page shows a usage number to anyone: there is no Installs fact, and the summary sends
`"downloads":null`.

Re-driven 2026-12-28 on openmarket-registry `0547318a` (three commits since `579e9af6`; fresh
detached worktree, Bun 1.3.14; HTTP only, because Aside reported a newer CLI; the 2026-12-27 lanes
and lane 18112): the same scope again. It corrected what a browser reads at a missing or hidden
package or version: an HTML 404 page.
Re-driven 2026-12-27 on openmarket-registry `579e9af6` (the same tree as 2026-12-26; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside reported a newer CLI; lane 18170): proved for the
first time, the page of a managed strategy.
Re-driven 2026-12-26 on openmarket-registry `579e9af6` (one commit since `364d63cd`; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside could not connect and also reported a newer CLI;
lanes 18126 and 18166): proved for the first time, `version-page`, and an internal-only agent read
with a chart web token (an internal person's 200, an ordinary one's 404).
Re-driven 2026-12-25 on openmarket-registry `364d63cd` (14 commits since `3c5d19fc`; fresh detached
worktree, Bun 1.3.14; HTTP and `agent-browser`, because Aside could not connect to its browser;
lanes 18194 and 18192): proved for the first time, `package-title`, `capitals`, and an internal-only
agent opened by a bearer whose platform role is internal. Not driven: managed variants.
Re-driven 2026-12-24 on openmarket-registry `3c5d19fc` (the same tree as 2026-12-23; fresh detached
worktree, Bun 1.3.14; HTTP; lane 18172): proved for the first time the owner-only Subscribers row,
on a priced watch pack. A priced Indicator's page has none, even for its owner. Not driven: managed
variants.
Re-driven 2026-12-18 on openmarket-registry `106a0dfb` (fresh detached worktree, Bun 1.3.14; the
2026-12-17 lanes again with `OM_REGISTRY_RANK_KEY`, HTTP, and Aside's REPL for the browser steps):
on lane 18176 (community on), three package pages read by an anonymous visitor, another account and
the owner, none with an Installs fact; the agent's About rail "Price Free Type Chat Version 1.0.0",
the Indicator's "Price Free Version 1.0.0 Pane …", a watch pack's About without Installs; the Author
box "@acme devowner" with no install count; no `server-timing` header on a package page. On lane
18172, the summary's `"downloads":null` for owner and other, and a versionless resolve twice with no
`install_accounts`. The 2026-12-17 scripts passed again. Not driven: the owner-only Subscribers fact
on a priced package (from source), the plain author card's text, managed variants.

Re-driven 2026-12-16 on openmarket-registry `25a32e59` (!361, the one `src/` commit since
`7ddf6303`; fresh detached worktree, Bun 1.3.14; HTTP only, because Aside still reported a newer
CLI, 2.26.1215.1717 over the installed 1.26.1126.1735; lane 18172 with the 2026-12-15 scope again,
lanes 18130, 18132 and 18134 for the tabs of a watch pack): `package-tabs` below was corrected.
Re-driven 2026-12-15 on openmarket-registry `7ddf6303` (two commits since `4da4467b`, among them
!359; fresh detached worktree, Bun 1.3.14; HTTP only, because Aside still reported a newer CLI,
2.26.1213.1715 over the installed 1.26.1126.1735; lanes 18172 with the community off and 18176
with it on): the Indicator page (`@acme/vol-bands`, a lower-pane `@acme/osc-lower`, the wrun-7
`@acme/bracket-bot` with its Strategy rows inside Details), the agent page (`@acme/desk-tutor`
with the community on; `@acme/sweep` and its Engine facts in Access, signed in as the owner with
the community off), an ontology-pack that keeps its tabs, and the internal-only gate (the page
404 to a bearer and to another signed-in account, 200 to the owner's session). `package-header`,
`package-tabs`, `package-side`, `indicator-block`, `strategy-block` and `agent-engine` below were
corrected.
Re-driven 2026-12-12 on openmarket-registry `4da4467b` (one CI-only commit since `fc9fa4bf`; `src/`
unchanged; fresh detached worktree, Bun 1.3.14; HTTP only, with Bun `fetch` scripts, because Aside
still reported a newer CLI, 2.26.1210.2014 over the installed 1.26.1126.1735; lane 18160): an
Indicator's page with "1 Version", the anonymous 404 for a missing name, and the watch-pack pages
listed in [Watch pack page](./watch-pack-and-trading-record.md).
Re-driven 2026-12-11 on openmarket-registry `fc9fa4bf` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts, because Aside still reported a newer CLI; lane 18160): the
Indicator's page with "1 Version" and the desk's tabs "Overview", "1 Version" and "Contents".
Re-driven 2026-12-10 on openmarket-registry `f87db906` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts; no browser, since Aside still reported a newer CLI). Lanes 18160 and
18164: an agent anonymously 404 with the community off and 200 with it on; a missing name answering
JSON; "2 Versions" on an ontology-pack; the package card (`image/jpeg`) after an anonymous render.
Re-driven 2026-12-09 on openmarket-registry `caeca839` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts and no browser, because Aside reported a newer CLI and the update is
the operator's call; lanes 18160 and 18164): the served page for each kind, the share cards, the
Indicator and strategy blocks, the permissions row, the JSON 404s, and an internal-only agent
(anonymous 404, the owner's bearer and SSO session 200, an internal session 200, another session
404, public with the community on). Not driven: the pages as rendered.
Re-driven 2026-12-08 on openmarket-registry `3859a2f2` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lanes 18160 and 18164): an ontology-pack with "2 Versions", the scope link, watch
packs with records, the priced desk, the composite pack, a feed, an agent's anonymous 404 with the
community off and 200 with it on, the owner's read, the held agent's page matching a missing name,
and the package and scope cards after an anonymous render.
Re-driven 2026-12-07 on openmarket-registry `52176278` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lanes 18130 and 18134): a package page with its radios and the "2 Versions" tab,
the author link, the package card and `og:image`, the Indicator and strategy pages, the agent's
anonymous 404 and owner read with the community off, and the bundle engine's Engine row with it on.
Re-driven 2026-12-06 on openmarket-registry `5c7fcfd1` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lanes 18130 and 18134): an ontology-pack's page with "2 Versions" opening its
Versions tab (1.0.1 and 1.0.0), watch-pack and feed pages, an agent's anonymous 404 with the
community off and its owner's 200, the package and scope share cards (`200 image/jpeg`) and the
`og:image` tag, and a bundle-engine agent's Engine facts with the community on. The rest of the
scope below was last driven on the date it names.
Last verified 2026-12-03 on openmarket-registry `83624184` (fresh detached worktree, Bun 1.3.14,
lane 18150, which carried the seed tokens `dev-token` and `other-token`, Indicators, the guide,
watch packs, live-series feeds against a relay stub, the key door, admin, reach, the service keys
and the connector fixtures at once, and lane 18152 with `OM_REGISTRY_COMMUNITY=1
OM_REGISTRY_KEY_LOGIN=1 OM_REGISTRY_ADMIN_ACCOUNTS=acct-dev REGISTRY_WRUN_KINDS=on
OM_REGISTRY_ENGINE_BUNDLE=on OM_REGISTRY_SCOPE_REVIEW=on` and both seed tokens for the bundle-engine
agent). Scope: an ontology-pack's page, its Versions tab, the author link, the share card and
preview tag, an Indicator's page, a wrun-7 Indicator's Strategy table with its opt-in rows, an
agent-plugin behind the internal-only gate (anonymous and bearer), the same agents public with the
community on, a bundle-engine agent's Engine facts and Permissions row, and the private page with
its Access panel for the owner's session. Limitations: no managed package was driven; "Open in
OpenMarket" and Copy were not pressed; the internal reader (SSO session, chart web token or a
platform-internal bearer) was not driven. The "Under review" banner of a held package is in [Scope
review](./scope-review.md). Watch packs have their own guide: [Watch pack page and trading
record](./watch-pack-and-trading-record.md); feeds have [Feeds](./feeds.md).

## Sub-features

- `package-header`: for kinds other than agents, Indicators and watch packs (an ontology-pack, for
  one; watch packs have [their own head](./watch-pack-and-trading-record.md)), h1 `@scope/name`,
  then "<version> · <kind label> · published <when> · by @scope". The kind label is a display name:
  "ontology" for ontology-pack.
- `package-tabs`: every kind but agents and Indicators (and, with `OM_REGISTRY_WATCH_PAGE_V2` on as
  in production, watch packs: [`installable-page`](./watch-pack-and-trading-record.md)) has radios
  "Readme", "N Version(s)" and "Contents"; Versions shows a VERSION, PUBLISHED, NOTE table. A
  package with no README reads "No README in this version."
- `package-side`: the kinds `package-header` covers have "Free", the "Open in OpenMarket" button,
  `om install @scope/name` with a "Copy" button, and Details rows Version, Versions, Last published,
  Type and Package. There is no Installs row for any viewer. A priced watch pack swaps Versions for
  "Subscribers N" for its owner; another account and a visitor get no such row, and a priced
  Indicator's page never draws it (`subscribersFacts` in `src/pages.ts`, fed only when `isOwner` in
  `src/server.ts`).
- `package-author`: the Author card links to `/@scope` with no install count. With the community
  on it is the Author box ("@acme devowner"); from source, the plain card reads "@scope" and
  "N package(s)" (`authorBlock` in `src/pages.ts`).
- `package-title`: since `23b3abcc` the home, the scope page, search, `/indicators`, `/watches` and
  the author page show a package's title: the listing's display name, else the manifest's
  `display_name`, else (a feed) its `title`. With none of these a list shows the address
  (`@acme/bare-axis`), while that Indicator's own page heads with its sheet's name ("Volatility
  bands") (`src/package-title.ts`).
- `capitals`: a page address typed in capitals answers 308 to its small-letter spelling and keeps
  the query: `/@Acme/Tide-Lines?x=1&y=B` goes to `/@acme/tide-lines?x=1&y=B`, on GET and HEAD. Only
  the scope and name change (`/@ACME/tide-lines/Report` keeps `Report`). A POST is not redirected,
  and `/v1/packages/Acme/…` and `/embed/@Acme/…` answer 404.
- `version-page`: `/@scope/name@1.0.0` opens the page of that one version, titled
  `@scope/name@1.0.0`. A version that does not exist (`@9.9.9`) or is not a version (`@abc`) answers
  404, "Page not found" to a browser.
- `indicator-page`: an Indicator's page has h1 `h1.wp` with its display name (not `@scope/name`),
  the line `p.pk-draws` ("Draws over price · 2 lines, 2 settings", or "Draws in a lower pane · …"),
  "Open on chart" (an `a.pk-btn` to the chart app when `OM_REGISTRY_CHART_APP_URL` is set, else a
  muted `div.pk-btn`) and `om install` with "Copy install"; the sections Plots (`#plots`, a glyph
  per output, `data-plot`, `--c:<colour>`), Settings (`#settings`, each param with its range) and
  Inputs (`#inputs`, "close OHLCV close"); then a closed `details.wp-details` "Details" (Facts,
  Provenance, Outputs, Readme, Versions, Contents). The rail's About reads Price, Version and Pane
  ("Price Free Version 1.0.0 Pane …"). There are no tab radios, no "INDICATOR" heading and no
  "Type Indicator" row; `?tab=versions` still answers 200 with a "← Overview" link.
- `agent-page`: an agent's page has `h1.wp` with its title, the by line ending "· Chat agent" (or
  the agent's other type), `button#open-om` "Open in OpenMarket" and Copy install in the head, the
  sections "Try saying" (`#try-saying`), "What it can do" (`#what-it-can-do`) and Access
  (`#access`: Tools, Project and Network rows, "No access" where it has none, and "Runs on om"
  for an engine), then the closed Details. The rail's About reads Price, Type and Version ("Price
  Free Type Chat Version 1.0.0"). No tab radios.
- `indicator-block`: an Indicator's Details holds Outputs (OUTPUT, PLOT, PANEL, STYLE) and
  Provenance with the sheet's ABI (`wrun-1` for the default fixture, `wrun-7` for the strategy
  fixture below); the params and inputs are the Settings and Inputs sections above.
- `strategy-block`: inside Details, an Indicator whose sheet has a `strategy` section adds
  "Strategy" with a SETTING, VALUE table: the fields the sheet leaves unset read "<value> (default)"
  (ten rows on a spot sheet, `initial_capital` through `instrument`), then one row for each of the
  SDK's six opt-in keys the sheet sets off its default (`brackets_on_entry_bar`,
  `process_orders_on_close`, `commission_per_contract`, `commission_per_order`, `allow_entry_in`,
  `max_drawdown_percent`). A param link reads "param <name>". A key left at its default has no row.
  Then the NAME, KIND, MEANING table of `strategy.order`, `strategy.fill`, `strategy.position` and
  `strategy.equity`.
- `agent-engine`: an agent-plugin whose manifest `engine` ships the one JavaScript bundle (it
  publishes only with `OM_REGISTRY_ENGINE_BUNDLE=on`) shows, in its Access section under "Runs on
  om", the Engine facts "Protocol tool-engine-1", "Every platform, runs on om's runtime" and "Needs
  om 1.4.0 or later"; its rail's Type reads "Engine". From source, not driven: a sheet stored from
  an older per-platform engine still lists its platforms (`engineValue` in `src/agents/present.ts`).
- `permissions-row`: the Facts table's "Permissions" row inside Details reads "Runs JavaScript on
  om's runtime as you" for a bundle engine and "none: pure data, nothing executes" for an Indicator
  (`permissionsLine` in `src/pages.ts`; from source, an engine with declared permissions reads "Runs
  its engine's code as you; <declared>"). The row is in the page's HTML but not in `get text main`;
  read it with `curl -s $O/@scope/name | grep -o '<dt>Permissions</dt><dd>[^<]*'`.
- `package-card`: `GET /v1/packages/:scope/:name/card.jpg` returns a JPEG share card, and the page's
  `og:image` names it with a `?v=` hash. The card exists only once an anonymous visitor has
  rendered the page; before that it answers 404. A feed's card is its own ([Feeds](./feeds.md)
  `feed-card`).
- `internal-only`: with `OM_REGISTRY_COMMUNITY` off, an agent-plugin's page, report page, `/v1`
  reads and tarball answer an anonymous caller the same 404 as an unknown package; the scope owner's
  bearer reads the package, its summary and its tarball with 200. The page itself reads only the
  browser session: 404 to a bearer and to another signed-in account, 200 to the owner's SSO session.
  With `OM_REGISTRY_PLATFORM_API_URL` set, a bearer whose `/users/me` role is internal (`admin`,
  `frontend_dev` or `QA`; `INTERNAL_ROLES` in `src/username.ts`) reads another account's agent with
  200, where an ordinary bearer gets 404 (`QA` driven).
- `internal-only-off`: with `OM_REGISTRY_COMMUNITY=1` an agent-plugin is an ordinary listed
  package: its page answers 200 to anyone and search names it ([Community](./community.md)).
- `private-variant`: a private package's page answers 404 to anonymous visitors; its owner, signed
  in, sees it with a "private" mark and an ACCESS panel
  ([Private packages and sharing](./private-packages-and-sharing.md)). An unlisted package's page
  still answers 200 to anyone.
- `no-usage-number`: `GET /v1/packages/:scope/:name/summary` answers `"downloads":null` with no
  `install_accounts` and no `boost`, for the owner and anyone else; a versionless resolve
  (`GET /v1/packages/:scope/:name`) carries no `install_accounts` and counts nothing. A package page
  sends no `server-timing` header.
- `managed-page`: a managed strategy's page reads "managed strategy" in its head and has a section
  "Managed execution" with the mode in words ("Autopilot (the provider's Pen executes on your
  account within the listing's caps)") and the track record ([Managed
  strategies](./managed-strategies.md) `managed-record`).

## How to get to it (user POV)

- Open `/@scope/name`, or follow `listing_url` from a publish.
- Select a package row in the catalog (listed kinds only).

## Driving it with control-om-registry

Preconditions:

- A package was published on this lane ([Publish a package](./publish-a-package.md)).
- `$CR doctor` passes.

- **Open the page.** `$CR browser open http://127.0.0.1:<port>/@acme/btc-dip-alerts` and
  `$CR browser snapshot -i -c`: h1 "@acme/btc-dip-alerts", radio "Readme" checked, button
  "Open in OpenMarket", the author link "@acme" with no install count. Save the pair.
- **Open Versions.** `$CR browser find text "1 Version" click --exact`. Confirm with
  `$CR browser eval 'JSON.stringify([...document.querySelectorAll("input[type=radio]")].map(r=>[r.labels?.[0]?.textContent.trim(), r.checked]))'`
  that "1 Version" is checked; `get text main` shows the VERSION table with `1.0.0`.
- **Follow the author.** `$CR browser find role link click --name "@acme" --exact` lands on `/@acme`.
- **Share card.** After the page has been opened anonymously,
  `curl -sS -o /dev/null -w '%{http_code} %{content_type}' http://127.0.0.1:<port>/v1/packages/acme/btc-dip-alerts/card.jpg`
  reads `200 image/jpeg`; `curl -fsS …/@acme/btc-dip-alerts | grep og:image` names it.
- **Indicator page.** On a `REGISTRY_WRUN_KINDS=on` lane with `@acme/vol-bands`, follow its
  catalog row; `get text main` shows h1 "Volatility bands" (the display name), "Draws over price ·
  2 lines, 2 settings", "Open on chart", Plots ("upper Line Price", "lower Line Price"), Settings
  ("length 20 2 – 500", "mult 2 0.5 – 5"), Inputs ("close OHLCV close") and the closed "Details".
  Over HTTP: `curl -s $O/@acme/vol-bands | grep -c 'name="pk-tab"'` reads 0. For a lower pane,
  publish a sheet whose outputs have `panel:"lower"` (`makeWrunMetadata({outputs:[…]})`): its
  page reads "Draws in a lower pane".
- **Agent page.** With the community on, open `/@acme/desk-tutor`: h1 (the agent's title), "·
  Chat agent", "Open in OpenMarket", "Try saying", "What it can do", Access with "No access" rows,
  and the closed "Details".
- **Strategy rows.** On the Indicator lane publish the wrun-7 strategy fixture from
  [Publish a package](./publish-a-package.md) (`@acme/bracket-bot`), open its page and read
  `get text main`: after "instrument spot (default)" come "brackets_on_entry_bar true",
  "commission_per_contract param risk", "commission_per_order 50", "allow_entry_in long" and
  "max_drawdown_percent 5", and no `process_orders_on_close` row (the fixture sets it to its
  default, `false`). The Provenance table reads "ABI wrun-7".
- **Engine row.** On a lane with `OM_REGISTRY_COMMUNITY=1 OM_REGISTRY_ENGINE_BUNDLE=on` publish
  the bundle-engine agent from [Publish a package](./publish-a-package.md) (`@acme/sweep`).
  `get text main` on `/@acme/sweep` shows "Engine" with the three facts above.
- **Internal-only gate.** Publish the agent-plugin from [Publish a package](./publish-a-package.md).
  Anonymous: `curl -s -o /dev/null -w '%{http_code}' $O/@acme/desk-tutor` reads 404, and
  `diff <(curl -s $O/v1/packages/acme/desk-tutor) <(curl -s $O/v1/packages/acme/no-such)` is
  empty. `curl -s -o /dev/null -w '%{http_code}' -H 'authorization: Bearer dev-token'
  $O/v1/packages/acme/desk-tutor` reads 200, while the page with the same bearer still reads 404;
  signed in through SSO as `acct-dev` the page answers 200.

## Gotchas

- An older recipe that reads an Installs fact or a `server-timing` header finds nothing: both are
  gone for every viewer, the owner included.
- Where a page has tabs (`package-tabs`), the tab radios sit under the
  cover image, so a click by ref or by label is refused as covered.
  Click the visible label text with `find text "<label>" click --exact`.
- A new package gets a generated cover; the image is not the package's own artwork.
- The page reads only the browser session. With the community off, the owner's bearer opens an
  internal-only agent's `/v1` reads and tarball (200) but its page still answers 404; sign in
  through SSO as the owner's account to see the page.
- On a lane with `OM_REGISTRY_GUIDE=1` the site header gains a "Guide" link; it is not part of the
  package page.
- `find role link --name "Report"` without `--exact` matches the footer's "Report abuse".
- Fetch the package page anonymously before the share card: `card.jpg` answers 404 until a page
  render records the card's facts (`createShareCards` in `src/share-card/serve.ts`).
- A missing or hidden package page answers a browser with the HTML page "Page not found" and plain
  `curl` with the JSON body `{"error":{"code":"not_found",…}}`. The page is the same for both cases,
  so it does not prove which one you hit ([Marketplace pages](./marketplace-pages-and-artwork.md)
  `not-found-page`).
