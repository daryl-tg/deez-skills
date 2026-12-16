# Catalog and search

The home catalog lists the publicly listed packages and lets a visitor search them by name or
description and filter by kind. The same search answers as JSON at `/v1/search`, and the Indicator
store reads the same rows at `/v1/store/front` and `/v1/store/list`.

Re-driven 2026-12-17 on openmarket-registry `25a32e59` (the same product tree as 2026-12-16; fresh
detached worktree, Bun 1.3.14; HTTP only, because Aside still reported a newer CLI,
2.26.1215.1717 over the installed 1.26.1126.1735; lane 18172 with the 2026-12-12 scope again):
the store's tabs corrected, and proved for the first time, `search-paging`.
Re-driven 2026-12-12 on openmarket-registry `4da4467b` (one CI-only commit since `fc9fa4bf`; `src/`
unchanged; fresh detached worktree, Bun 1.3.14; HTTP only, with Bun `fetch` scripts, because Aside
still reported a newer CLI, 2.26.1210.2014 over the installed 1.26.1126.1735; lane 18160): the
catalog with the "Paper trading" badge and the Watch packs card, `/?q=vol`, the search API and
`/v1/store/front`.
Re-driven 2026-12-11 on openmarket-registry `fc9fa4bf` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts, because Aside still reported a newer CLI; lane 18160): the empty
catalog, the "Watch packs" card and "Paper trading" badge, `/?q=vol`, `/?q=btc` leaving out the
ontology-pack, `/v1/search?q=vol` and `/v1/store/front`.
Re-driven 2026-12-10 on openmarket-registry `f87db906` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts; no browser, since Aside still reported a newer CLI). Lane 18160: the
empty catalog; the rows with "Watch packs", "Paper trading" and "5 USDC once"; `/?q=desk`;
`?kind=wrun-indicator` and an empty `?kind=agent-plugin`; the search API, `/v1/store/front` and
`/v1/store/list`; the served stylesheet's `.card .actions .btn` with `white-space: nowrap`. An
ontology-pack is not listed, so `/?q=btc` finds no `@acme/btc-dip-alerts`.
Re-driven 2026-12-09 on openmarket-registry `caeca839` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts and no browser, because Aside reported a newer CLI and the update is
the operator's call; lane 18160): the empty catalog, the rows and badges, the kind filter, the
`/?q=` page, the search API and the store API, read from the served pages. From source only: the
card action buttons' one-line rule (`.card .actions .btn` holds `white-space: nowrap` and
`min-width: max-content` in the served stylesheet; the layout was not measured).
Re-driven 2026-12-08 on openmarket-registry `3859a2f2` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lane 18160): the home page with 16 rows and the "Paper trading", "5 USDC once" and
"Needs om with agents" badges, the page form's search to `/?q=btc`, the Indicators card to
`/?kind=wrun-indicator`, `?kind=agent-plugin` empty, `/v1/search`, and the store front and list.
Re-driven 2026-12-07 on openmarket-registry `52176278` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lane 18130): the home rows with "Paper trading", "5 USDC once" and a subscription
badge, the page form's search to `/?q=btc` (the same rows as `/v1/search?q=btc`), the Indicators
card to `?kind=wrun-indicator`, `?kind=agent-plugin` reading "Nothing published in this category
yet." and the search API. The store list and front were not re-read.
Re-driven 2026-12-06 on openmarket-registry `5c7fcfd1` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lane 18130): the home page with "Indicators 2 packages" and "Watch packs 4
packages" and the rows' "Paper trading", "Hyperliquid", "Needs om with agents" and "5 USDC once"
badges, the page form's search to `/?q=btc`, the Indicators card to `/?kind=wrun-indicator` holding
only Indicators, `/?kind=agent-plugin` reading "Nothing published in this category yet.",
`/v1/search?q=vol` and `?q=desk`, and `/v1/store/list` and `/v1/store/front` (200). Driven
2026-12-04 and not again: an API search with no match. The rest of the scope below was last driven
on the date it names.
Last verified 2026-12-03 on openmarket-registry `83624184` (fresh detached worktree, Bun 1.3.14,
lane 18150, which carried the seed tokens `dev-token` and `other-token`, Indicators, the guide,
watch packs, live-series feeds against a relay stub, the key door, admin, reach, the service keys
and the connector fixtures at once). Scope: the empty catalog, a no-match page search, five
Indicator rows, eight watch packs and a feed ("all 14 packages", "Indicators 5 packages", "Watch
packs 8 packages"), the Indicators filter with a search hit inside it
(`/?kind=wrun-indicator&q=vol`), an empty kind (`?kind=agent-plugin`), the API search, the store
list with rows, and priced watch-pack rows with their price badges. Limitations: ranking between
several rows was not driven. With `OM_REGISTRY_COMMUNITY=1` the home is the Discover feed instead:
see [Community](./community.md).

## Sub-features

- `catalog-empty`: with nothing listed the page reads "Nothing published yet." and every category
  card reads "0 packages".
- `catalog-rows`: a listed package adds a row (link `@scope/name`, kind label such as "Indicator"
  or "watch pack", version, description) and the cards count it ("all 1 package", "Indicators 1
  package"); the PACKAGES and PUBLISHERS counters rise with it.
- `catalog-search`: a query lands on `/?q=<term>`; with no match the page reads "No packages
  matched.". Searching from a filtered page keeps the filter: `/?kind=wrun-indicator&q=vol`.
- `catalog-kind`: a card opens `/?kind=<kind>` and lists that kind only; a kind with no rows reads
  "Nothing published in this category yet.".
- `catalog-cards`: a bare lane shows the "all" and "Indicators" cards. With watch-pack kinds on, a
  "Watch packs" card joins them, with "soon" placeholders for workspaces, live series and
  execution.
- `search-api`: `GET /v1/search?q=&kind=&rank=` answers `{"results":[…],"total":N,"limit":50}`;
  each row carries name, kind, description, latest, publisher, pricing and `artwork_url`.
- `search-paging`: `?limit=1` answers one row, the same `total`, `"limit":1` and a `next_cursor`;
  `&cursor=<next_cursor>` answers the next row. The limit is 50 when absent or not a number, at
  least 1 and at most 1,000.
- `store-api`: `GET /v1/store/front` answers `official` rows and `community` with the tabs
  `popular`, `trending`, `new` and `paid`, each cut to `?limit=`;
  `GET /v1/store/list` answers `{"revision","results","total"}`. Both hold Indicators only.

## How to get to it (user POV)

- Open the registry root `/`.
- Type in "Search packages" and press Enter, or press the "Search" button.
- Pick a category card under BROWSE ("all N packages", "Indicators N packages").

## Driving it with control-om-registry

Preconditions:

- `$CR doctor` passes for the lane. For rows, start the lane with `REGISTRY_WRUN_KINDS=on` and
  publish the Indicator from [Publish a package](./publish-a-package.md) (`listed-publish`).

- **Open the home page.** `$CR browser open http://127.0.0.1:<port>/`, then `$CR browser snapshot -i -c`.
  Expect h1 "The OpenMarket registry", h2 "BROWSE" and "PACKAGES", and the links "all 0 packages"
  and "Indicators 0 packages" on an empty lane. Save the snapshot and a screenshot. With
  `OM_REGISTRY_GUIDE=1` the header also holds the link "Guide" ([The om guide](./om-guide.md)).
- **Search from the page.** Two searchboxes share the name "Search packages": the header's comes
  first, the page form's second. Fill the page form's by its ref from a fresh snapshot
  (`$CR browser fill @eN btc`), then `$CR browser press Enter` and
  `$CR browser wait --load networkidle`. `$CR browser get url` reads `/?q=btc`, and
  `$CR browser get text main` contains "No packages matched." on an empty lane.
- **Search through the API.** `$CR cli -- curl -fsS 'http://127.0.0.1:<port>/v1/search?q=btc'`; exit 0
  and the JSON names the same rows the page shows.
- **Rows and the filter.** With `@acme/vol-bands` published, the home page shows the link
  "@acme/vol-bands" and "Indicators 1 package". Click that card by its ref: the URL is
  `/?kind=wrun-indicator` and the row stays. Search "vol" from there: the URL is
  `/?kind=wrun-indicator&q=vol`. `/?kind=agent-plugin` reads "Nothing published in this category
  yet." Follow the row with `$CR browser find role link click --name "@acme/vol-bands" --exact`.
- **Store.** `$CR cli -- curl -fsS http://127.0.0.1:<port>/v1/store/front` and `…/v1/store/list`
  name `@acme/vol-bands`.

## Gotchas

- `$CR browser find role searchbox fill "…" --name "Search packages"` fills the header box, the
  first of the two with that name. Use the ref of the one you mean.
- Only listed kinds appear in the catalog and in search, and each needs its lane: wrun-indicator
  needs `REGISTRY_WRUN_KINDS=on`, watch-pack needs the watch-pack lane
  ([Watch pack page](./watch-pack-and-trading-record.md)), and agent-plugin lists only with
  `OM_REGISTRY_COMMUNITY=1`. A published ontology-pack is live at its URL but never in the catalog.
- The PUBLISHERS counter counts claimed scopes, so a lane whose only package is an ontology-pack
  reads "0 PACKAGES" and "1 PUBLISHERS".
- An agent-plugin is internal-only while the community is off: it never appears in search, even
  for its owner's bearer. See [Package details](./package-details.md) `internal-only`.
- A suspended package and a package held for review leave the catalog and search for everyone,
  their owner's bearer included ([Admin moderation](./admin-moderation.md),
  [Scope review](./scope-review.md)).
- The page is server rendered: the query is the URL, not a client-side filter.
- A priced row is listed whatever its kind, with a price badge: "9 USDC / month" for a
  subscription, "5 USDC once" for a one-time price (`priceLabelOf`). Search never quotes a priced
  watch pack's recipe ([Watch pack page](./watch-pack-and-trading-record.md) `priced-search`).
- A suspended package leaves "all N packages" and its kind's count.
- There is no `/v1/store`; it answers 404. Use `/v1/store/front` or `/v1/store/list`.
