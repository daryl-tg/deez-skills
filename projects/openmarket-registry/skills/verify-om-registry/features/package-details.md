# Package details

A package page shows a published package to anyone allowed to see it: its title and summary, the
price and install command, the details and author cards, and Readme, Versions and Contents tabs. An
Indicator's page adds its outputs, params and inputs. An agent-plugin is hidden from the public
while the community is off.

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

- `package-header`: h1 `@scope/name`, then "<version> · <kind label> · published <when> · by
  @scope". The kind label is a display name: "ontology" for ontology-pack, "Indicator" for
  wrun-indicator.
- `package-tabs`: radios "Readme", "N Version(s)" and "Contents"; Versions shows a VERSION,
  PUBLISHED, NOTE table. A package with no README reads "No README in this version."
- `package-side`: "Free", the "Open in OpenMarket" button, `om install @scope/name` with a "Copy"
  button, and Details rows (Installs, Version, Versions, Last published, Type, Package).
- `package-author`: the Author card links to `/@scope` with "N package · N installs".
- `indicator-block`: an Indicator's Readme tab shows h2 "INDICATOR" with Outputs (OUTPUT, PLOT,
  PANEL, STYLE), Params (NAME, DEFAULT, MIN, MAX), Inputs (INPUT, SOURCE, SELECTION) and
  Provenance with the sheet's ABI (`wrun-1` for the default fixture, `wrun-7` for the strategy
  fixture below).
- `strategy-block`: an Indicator whose sheet has a `strategy` section adds "Strategy" with a
  SETTING, VALUE table: the fields the sheet leaves unset read "<value> (default)" (ten rows on a
  spot sheet, `initial_capital` through `instrument`), then one row for each of the SDK's six opt-in
  keys the sheet sets off its default (`brackets_on_entry_bar`, `process_orders_on_close`,
  `commission_per_contract`, `commission_per_order`, `allow_entry_in`, `max_drawdown_percent`). A
  param link reads "param <name>". A key left at its default has no row. Then the NAME, KIND,
  MEANING table of `strategy.order`, `strategy.fill`, `strategy.position` and `strategy.equity`.
- `agent-engine`: an agent-plugin whose manifest `engine` ships the one JavaScript bundle (it
  publishes only with `OM_REGISTRY_ENGINE_BUNDLE=on`) shows the Engine facts "Protocol
  tool-engine-1", "Every platform, runs on om's runtime" and "Needs om 1.4.0 or later". From
  source, not driven: a sheet stored from an older per-platform engine still lists its platforms
  (`engineValue` in `src/agents/present.ts`).
- `permissions-row`: the Details card's "Permissions" row reads "Runs JavaScript on om's runtime
  as you" for a bundle engine and "none: pure data, nothing executes" for an Indicator
  (`permissionsLine` in `src/pages.ts`; from source, an engine with declared permissions reads
  "Runs its engine's code as you; <declared>"). The row is in the page's HTML but not in
  `get text main`; read it with `curl -s $O/@scope/name | grep -o '<dt>Permissions</dt><dd>[^<]*'`.
- `package-card`: `GET /v1/packages/:scope/:name/card.jpg` returns a JPEG share card, and the page's
  `og:image` names it with a `?v=` hash. The card exists only once an anonymous visitor has
  rendered the page; before that it answers 404.
- `internal-only`: with `OM_REGISTRY_COMMUNITY` off, an agent-plugin's page, report page, `/v1`
  reads and tarball answer an anonymous caller the same 404 as an unknown package; the scope
  owner's bearer reads the package, its summary and its tarball with 200.
- `internal-only-off`: with `OM_REGISTRY_COMMUNITY=1` an agent-plugin is an ordinary listed
  package: its page answers 200 to anyone and search names it ([Community](./community.md)).
- `private-variant`: a private package's page answers 404 to anonymous visitors; its owner, signed
  in, sees it with a "private" mark and an ACCESS panel
  ([Private packages and sharing](./private-packages-and-sharing.md)). An unlisted package's page
  still answers 200 to anyone.
- Managed variants: live verification pending.

## How to get to it (user POV)

- Open `/@scope/name`, or follow `listing_url` from a publish.
- Select a package row in the catalog (listed kinds only).

## Driving it with control-om-registry

Preconditions:

- A package was published on this lane ([Publish a package](./publish-a-package.md)).
- `$CR doctor` passes.

- **Open the page.** `$CR browser open http://127.0.0.1:<port>/@acme/btc-dip-alerts` and
  `$CR browser snapshot -i -c`: h1 "@acme/btc-dip-alerts", radio "Readme" checked, button
  "Open in OpenMarket", link "@acme 1 package · 0 installs". Save the pair.
- **Open Versions.** `$CR browser find text "1 Version" click --exact`. Confirm with
  `$CR browser eval 'JSON.stringify([...document.querySelectorAll("input[type=radio]")].map(r=>[r.labels?.[0]?.textContent.trim(), r.checked]))'`
  that "1 Version" is checked; `get text main` shows the VERSION table with `1.0.0`.
- **Follow the author.** `$CR browser find role link click --name "@acme" --exact` lands on `/@acme`.
- **Share card.** After the page has been opened anonymously,
  `curl -sS -o /dev/null -w '%{http_code} %{content_type}' http://127.0.0.1:<port>/v1/packages/acme/btc-dip-alerts/card.jpg`
  reads `200 image/jpeg`; `curl -fsS …/@acme/btc-dip-alerts | grep og:image` names it.
- **Indicator page.** On a `REGISTRY_WRUN_KINDS=on` lane with `@acme/vol-bands`, follow its
  catalog row; `get text main` shows "INDICATOR", the Outputs, Params and Inputs tables and
  "Type Indicator".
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
  empty. The same reads with `-H 'authorization: Bearer dev-token'` answer 200.

## Gotchas

- The tab radios sit under the cover image, so a click by ref or by label is refused as covered.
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
- A missing or hidden package page answers a JSON error body (`application/json`), not an HTML
  page, so a browser shows `{"error":{"code":"not_found",…}}` and there is no `main` to read.
