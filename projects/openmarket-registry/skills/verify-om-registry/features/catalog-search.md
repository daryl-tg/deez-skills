# Catalog and search

The home catalog lists the publicly listed packages and lets a visitor search them by name or
description and filter by kind. The same search answers as JSON at `/v1/search`, and the Indicator
store reads the same rows at `/v1/store/front` and `/v1/store/list`. Since `805cf4a2` no list
orders by use and no row carries a usage number: every list is the hand-set Official order, then a
staff-written rank board of names, then a weekly shuffle keyed by `OM_REGISTRY_RANK_KEY`; New is
first publish with at most two rows of one publisher per block of 30.

Re-driven 2026-12-29 on openmarket-registry `38ba492d` (two commits since `0547318a`; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside reported a newer CLI and could not connect; lane
18124 with an internal person, the `paint-verdict` key and SSO): the 2026-12-28 scope again, and
proved for the first time, `store-typed`.
Re-driven 2026-12-28 on openmarket-registry `0547318a` (three commits since `579e9af6`; fresh
detached worktree, Bun 1.3.14; HTTP only, because Aside reported a newer CLI; lane 18170 with an
internal person's web token, lanes 18144 and 18146 on one Mongo database): proved for the first
time, `rank=stats` with stored stats and a board older than 21 days. Not driven: test uploads last.
Re-driven 2026-12-27 on openmarket-registry `579e9af6` (the same tree as 2026-12-26; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside reported a newer CLI; lane 18170 with the `mirror`
key, lanes 18144 and 18146 on one Mongo database): proved for the first time, a platform scope's
Official row with `official_rank`, publishers new this week last, the `/v1/store/list` parameters
and refusals, a held half of the store front, the metadata batch's limits, and the board reaching a
second process. Not driven: test uploads last, a board older than 21 days and `rank=stats` with
stored stats.
Re-driven 2026-12-26 on openmarket-registry `579e9af6` (one commit since `364d63cd`; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside could not connect and also reported a newer CLI; lane
18104): proved for the first time, `publisher=platform` and the `rank=on_time` fallback. It
corrected the list of `rank=` words. Not driven: a reorder by `rank=stats`, which needs rows with
stored stats.
Re-driven 2026-12-25 on openmarket-registry `364d63cd` (14 commits since `3c5d19fc`; fresh detached
worktree, Bun 1.3.14; HTTP and `agent-browser`, because Aside could not connect to its browser;
lanes 18194 and 18192, and the 2026-12-20 lanes again): proved for the first time, package titles on
the rows and `buyers` on a priced row of the rank facts. Not driven: test uploads last, publishers
new this week last, a board older than 21 days, a second process, the value of `revision`, and
`official_rank`.
Re-driven 2026-12-20 on openmarket-registry `f02f15fd` (the same tree as 2026-12-19; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside still reported a newer CLI, 2.26.1218.1125 over the
installed 2.26.1215.1717; new lanes 18140 to 18146 with `REGISTRY_WRUN_KINDS=on`): proved for the
first time the shuffle's key (twelve Indicators from four publishers read in one order on two boots
under one key and in another under a second key, with and without `kind`, one row per publisher in
each round of four), the internal doors `PUT /v1/internal/rank-board` and
`POST /v1/internal/rank-facts` with their refusals, `rank=trending` after a board, New's block of
30 with 29 publishers, and the boot's refusal of a key that is not 32 bytes. Still not driven: test
uploads last (it needs the indicator labels), publishers new this week last (every lane publisher
is new), a board older than 21 days (the age is the server's write clock, so only a unit test can
show it), the board reaching a second process, the value of `revision`, and `official_rank`.
Re-driven 2026-12-18 on openmarket-registry `106a0dfb` (fresh detached worktree, Bun 1.3.14; the
2026-12-17 lanes again with `OM_REGISTRY_RANK_KEY`, HTTP, and Aside's REPL for the browser steps;
lane 18172 for the rank board and New): by HTTP, the search row fields (`downloads: 0`, no `boost`,
`popular_rank`, `first_published`, `latest_published`, `owner_account_id`, `ranked_in` on a board
row, `trending_rank` on `rank=trending`), the admin board write and its refusals, the board taking
the head of `rank=popular` and `rank=trending` at once with `/v1/store/front`'s
`community.tabs.trending.total` going 0 to 1, New's two-per-publisher order, the retired boost
route's 404, and the anonymous catalog with no publishers figure. In Aside, the card action buttons
on one line at 1280, 390 and 320 px wide (first measured; until now from the stylesheet only). Not
driven: the key sensitivity of the shuffle (a second key, test uploads last, publishers new this
week last), a board older than 21 days, the board reaching a second process, the internal rank
doors (`POST /v1/internal/rank-facts`, `PUT /v1/internal/rank-board`), the value of `revision`,
and `official_rank`.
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
- `catalog-rows`: a listed package adds a row (link with its title, or `@scope/name` when it has
  none, kind label such as "Indicator" or "watch pack", version, description) and the cards count it
  ("all 1 package", "Indicators 1 package"); the PACKAGES counter rises with it. The PUBLISHERS
  figure shows to staff only (`statsStrip` in `src/pages.ts` takes `internal`); an anonymous page
  has none (live).
- `catalog-search`: a query lands on `/?q=<term>`; with no match the page reads "No packages
  matched.". Searching from a filtered page keeps the filter: `/?kind=wrun-indicator&q=vol`.
- `catalog-kind`: a card opens `/?kind=<kind>` and lists that kind only; a kind with no rows reads
  "Nothing published in this category yet.".
- `catalog-cards`: a bare lane shows the "all" and "Indicators" cards. With watch-pack kinds on, a
  "Watch packs" card joins them, with "soon" placeholders for workspaces, live series and
  execution.
- `search-api`: `GET /v1/search?q=&kind=&rank=` answers `{"results":[…],"total":N,"limit":50}`; each
  row carries name, kind, description, latest, publisher, pricing, `artwork_url`, `first_published`,
  `latest_published` and `owner_account_id`, and `downloads: 0` with no `boost` on a community row
  (`rowOf` in `src/server/routes/packages.ts`). A `kind=wrun-indicator` row also carries its places,
  never a count: `popular_rank`, `trending_rank` on a row of a live Trending board (and, under
  `rank=trending`, on the rows after it), `official_rank` on an Official row and `ranked_in`
  (`["popular"]`, `["trending"]`) on a row a board lists. `rank=` takes `popular`, `trending` or
  `new` (`parseStoreRank` in `src/server/rank-order.ts`); `rank=relevance` with a `q` ranks by the
  word index; `rank=on_time` orders feeds only and reads as `popular` everywhere else; `rank=stats`
  orders by the stored return (`realized.twr_bp`), rows without one last (live 2026-12-28 with
  `kind=managed-strategy` and an internal person's web token: 900, 90, 40, -70, then none; a
  visitor's search lists no managed strategy at all). Any other value keeps the default order.
  `publisher=platform` keeps only the rows of platform scopes: a lane has one once the mirror door
  publishes `@om-core/vwap-line`, which reads `"publisher":{"scope":"@om-core","mark":"platform"}`
  and `"official_rank":1`.
- `search-paging`: `?limit=1` answers one row, the same `total`, `"limit":1` and a `next_cursor`;
  `&cursor=<next_cursor>` answers the next row. The limit is 50 when absent or not a number, at
  least 1 and at most 1,000.
- `store-api`: `GET /v1/store/front` answers `official` rows and `community` with the tabs
  `popular`, `trending`, `new` and `paid`, each cut to `?limit=`; `trending` is empty until a board
  lists a row (live: `community.tabs.trending.total` 0, then 1 after the board write). Each half's
  `version` is a hash of what it serves, its audience and its limit, with no day in it
  (`storeHalfVersion` in `src/server/store-view.ts`). `GET /v1/store/list` answers
  `{"revision","results","total"}`; from source, `revision` is the Unix second of the later of the
  last listing write that touched a public row and the last order change (the rank week's start or
  the board's write, `orderRevisionSec`). Both hold Indicators only. `GET /v1/store/list` takes
  `rank` (`popular`, `trending`, `new`), `publisher`, `pricing` (`paid`, `free`), `owner` (account
  ids of 24 hex characters), `scope` (a comma list, or repeated), `limit` (101 answers 200) and
  `cursor`, and answers `next_cursor` while rows are left. A bad value is refused 400: "rank must be
  one of popular, trending, new", "pricing must be one of paid, free", "owner must be account ids of
  24 hex characters", "cursor is not one this route gave". `GET
  /v1/store/front?official=<version>&community=<version>` with the versions a client already holds
  answers each unchanged half as `{"version"}` alone.
- `store-typed`: `GET /v1/store/list?q=<words>` finds an Indicator by its shown title as well as its
  address and description, also when the address does not spell the title. Rows whose title is
  exactly the typed words come first (case and repeated spaces ignored), then the other title and
  address matches, then the rest. Since `56d7d088` staff and the paint checker get the same title
  matches as a visitor. No answer says why a row ranks where it does, and a private row never shows
  (`storeList` in `src/server/routes/packages.ts`).
- `metadata-batch-limits`: `POST /v1/packages/metadata` takes 1 to 100 targets: 101 answers 400
  `too_many_targets` ("at most 100 targets per request"), and none answers 400.
- `rank-board`: `PUT /v1/admin/rank-board` (an admin on `OM_REGISTRY_ADMIN_ACCOUNTS`) with exactly
  `{"week":<W>,"popular":[…],"trending":[…],"paid":[…]}` (`W` a whole number; the run used the
  current `rankWeek`, whole weeks since 2024-01-01T06:00Z, and the door does not compare it, from
  source) answers 200 `{"stored":true,"week":<W>}`. Another account answers 403; no bearer on a
  seed-token lane 503 `verifier_not_configured`; a service key without `X-OM-Account-Id` 400
  "'X-OM-Account-Id' is required with a service key"; an extra key, a missing list, a repeated name
  or a name not shaped `@scope/name` 400 `invalid_rank_board`. On the same process the board applies
  at once: its `popular` names lead `rank=popular` after the Official rows with
  `"ranked_in":["popular"]` and `popular_rank` 1 on a lane with no Official rows, its `trending`
  names are the Trending list after the Official rows, and the summary's `standing.popular.state`
  reads `listed`. A second process on the same Mongo database keeps its old order at first and led
  with the board's name 62 seconds after the write (live 2026-12-27; `BOARD_PULL_MS` in
  `src/server/board-pull.ts`). A board older than 21 days is ignored: with its `stored_at` moved
  back 22 days in Mongo, both processes went back to the natural order (live 2026-12-28;
  `BOARD_MAX_AGE_MS`). The first read after the minute can still show the held board; the next is
  fresh. From source: at most 100 names a list, and a name that lists nothing is skipped
  (`storeLists` in `src/server/rank-order.ts`). `rank=trending` is the board's `trending` rows, then
  every other row in Popular order (live 2026-12-20: one board name, then the rest), while the store
  front's Trending tab holds the board's rows only.
- `rank-doors`: the rank service's own doors take `x-om-service-key` with a key whose name is on the
  `rank` roster (`OM_REGISTRY_RANK_SERVICE_NAMES`, default `rank`;
  `src/server/routes/rank-door.ts`). Live 2026-12-20: `PUT /v1/internal/rank-board` with the admin
  door's body answers 200 `{"ok":true}` (not the admin door's `{"stored":true,…}`), and its
  `popular` name leads `rank=popular` at once; no key 401 `unauthorized`, a bearer 401
  `unauthorized` ("the rank door is a service surface"), an unknown key 401 `service_key_invalid`, a
  key off the roster 403 `service_scope`, an extra key or 101 names 400 `invalid_rank_board`. `POST
  /v1/internal/rank-facts` with `{"names":[…]}` (1 to 200) answers
  `{"items":[{"asked","name","owner","listed","priced"}]}` for the names it knows and leaves unknown
  and malformed names out; `buyers` appears on a priced row and lists the accounts that hold it
  (`["acct-fresh"]`, live 2026-12-25). An extra key or an empty list answers 400 `bad_request`, a
  key off the roster 403 `service_scope`. Both answer 404 under `NODE_ENV=production` (from source).
- `store-order`: off the board, `popular` and `paid` are the week's keyed shuffle (`shuffled`): one
  row of each publisher per round, publishers in an order keyed by the rank key and week, and
  publishers whose first public row is from this week after everyone (live 2026-12-27: a row the
  mirror door dated to an earlier year sorts ahead of four publishers new this week). Test uploads
  go last only in the Indicator store's lists (`kind=wrun-indicator`: an Indicator whose label score
  `test` is 0.8 or more, `testUploadsOf`); search for any other kind and the Discover pages shuffle
  with no test rule (from source). Each list has its own label (`store:popular`,
  `search:<kind|any>`), so one boot orders `rank=popular` with and without `kind` differently. Live
  2026-12-20: one key gives one order on every read and on a second boot, a second key another, and
  each round of four holds one row of each of the four publishers. Official rows lead every list in
  the hand-set order of `src/server/official-order.json` (`officialOrder`, from source).
- `new-order`: `rank=new` is first publish, newest first, with at most two rows of one publisher
  in each block of 30 before another publisher's row; a third waits for the next block unless only
  that publisher's rows are left (`newOrder`, `NEW_PER_PUBLISHER`). Live: publishing
  `@acme/new-n1`, `@rival/new-r1`, `@acme/new-n2`, `@acme/new-n3` in that order reads `@acme/new-n3
  @acme/new-n2 @rival/new-r1 @acme/new-n1`. Live 2026-12-20 with 28 one-row publishers and then 40
  rows of `@flood`: the first block of 30 is two `@flood` rows, then the 28 others; the second block
  is 30 `@flood` rows, since only that publisher is left.
- `card-actions`: a card's action buttons (`.card .actions .btn`) stay on one line (`white-space:
  nowrap`). Live on the SSO refusal card ("Sign-in did not complete", "Try again" and "Back to the
  registry"): both 38 px tall with no overflow at 1280, 390 and 320 px wide; at 320 they stack, each
  207 px wide.

## How to get to it (user POV)

- Open the registry root `/`.
- Type in "Search packages" and press Enter, or press the "Search" button.
- Pick a category card under BROWSE ("all N packages", "Indicators N packages").

## Driving it with control-om-registry

Preconditions:

- `$CR doctor` passes for the lane. Every lane needs `OM_REGISTRY_RANK_KEY` (`openssl rand -base64
  32`). For rows, start the lane with `REGISTRY_WRUN_KINDS=on` and publish the Indicator from
  [Publish a package](./publish-a-package.md) (`listed-publish`). For the board, add
  `OM_REGISTRY_ADMIN_ACCOUNTS=acct-dev`.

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
  name `@acme/vol-bands`; the front's `community.tabs.trending.total` is 0.
- **Rank board.** With two or more Indicators listed, work out the week (2024-01-01T06:00Z is
  1704088800): `W=$(( ($(date +%s) - 1704088800) / 604800 ))`. `PUT $O/v1/admin/rank-board` with
  `dev-token` and
  `{"week":'$W',"popular":["@acme/<a row not first>"],"trending":["@acme/vol-bands"],"paid":[]}`
  answers `{"stored":true,"week":<W>}`. At once: `/v1/search?kind=wrun-indicator&rank=popular`
  leads with the popular name, carrying `"ranked_in":["popular"]` and `"popular_rank":1`;
  `rank=trending` leads with `@acme/vol-bands`; the front's `trending.total` is 1; and the popular
  name's summary reads `"standing":{"popular":{"state":"listed"},…}`. The same body with
  `other-token` answers 403, and with an extra key 400 `invalid_rank_board`. `/metrics` carries
  `path="/v1/admin/rank-board"`.
- **New.** Publish `@acme/new-n1` (`dev-token`), `@rival/new-r1` (`other-token`), `@acme/new-n2`
  and `@acme/new-n3`, in that order. `/v1/search?kind=wrun-indicator&rank=new` lists them as
  `@acme/new-n3 @acme/new-n2 @rival/new-r1 @acme/new-n1`. For the block of 30, give the lane one
  seed token per publisher and `OM_REGISTRY_NEW_NAME_BURST=100`, publish one Indicator under each of
  28 scopes with distinct names (`@p1/amber-tape`, `@p2/basil-tape`, …), then 40 under `@flood`,
  and read `rank=new&limit=30` with `cursor=0`, then `cursor=30`.
- **Key.** Boot two lanes with one `OM_REGISTRY_RANK_KEY` and a third with another, publish the same
  Indicators to each (three each under four scopes, one seed token per scope), and compare the
  names of `/v1/search?kind=wrun-indicator&rank=popular&limit=50`: the same on the first two,
  different on the third.
- **Rank doors.** Boot with `OM_REGISTRY_SERVICE_KEYS="rank:svc-rank,other:svc-other"`, then
  `PUT $O/v1/internal/rank-board -H 'x-om-service-key: svc-rank'` with the board body (200
  `{"ok":true}`), the same with `svc-other` (403 `service_scope`), and `POST
  $O/v1/internal/rank-facts` with `{"names":["@acme/vol-bands","@nope/missing"]}` (one item).
- **Second process.** Start two lanes on one Mongo database (README "A Mongo lane") with one rank
  key, write a board on the first, and read `rank=popular` on the second at once and then every few
  seconds for 75 seconds.
- **Platform and older rows.** Boot with `mirror:svc-mirror` in `OM_REGISTRY_SERVICE_KEYS`. `POST
  $O/v1/internal/mirror/publish` with `x-om-service-key: svc-mirror`, an `x-om-account-id` and the
  publish form takes `@om-core/vwap-line` as a platform row; the form field `published_at` (an ISO
  instant; a bad one answers 400) dates a row, which is how a lane gets a publisher that is not new
  this week. Read `/v1/search?kind=wrun-indicator&publisher=platform` and `rank=popular`.
- **Card actions.** In Aside, open a page with a `.card .actions` row (the SSO refusal "Sign-in did
  not complete", [Sign-in](./sign-in-and-account.md)) at 1280, 390 and 320 px wide; read each
  `.card .actions .btn`'s `getBoundingClientRect()` and `scrollWidth` against `clientWidth`: one
  line each, the same height, no overflow, and stacked at 320.
- **Typed list.** Publish three Indicators as `other-token` and set their listing titles:
  `@maker/kitbag` "Trend Signals Toolkit", `@maker/toolkit-pro` "Trend Signals Toolkit Pro" and
  `@maker/trend-signals-toolkit` "Another name". `curl -sS
  "$O/v1/store/list?q=trend%20signals%20toolkit"` leads with `@maker/kitbag` and names all three,
  and so do the words in capitals with two spaces between them and the same call with a staff
  bearer.

## Gotchas

- `$CR browser find role searchbox fill "…" --name "Search packages"` fills the header box, the
  first of the two with that name. Use the ref of the one you mean.
- Only listed kinds appear in the catalog and in search, and each needs its lane: wrun-indicator
  needs `REGISTRY_WRUN_KINDS=on`, watch-pack needs the watch-pack lane
  ([Watch pack page](./watch-pack-and-trading-record.md)), and agent-plugin lists only with
  `OM_REGISTRY_COMMUNITY=1`. A published ontology-pack is live at its URL but never in the catalog.
- The PUBLISHERS figure counts claimed scopes and shows only to staff; an anonymous home shows
  PACKAGES alone, so a lane whose only package is an ontology-pack reads "0 PACKAGES" there.
- A lane with no `OM_REGISTRY_RANK_KEY` refuses to boot ("OM_REGISTRY_RANK_KEY is required while
  the public face is on; refusing to boot"; `$CR up` prints "registry exited before it answered
  /v1/health"). A key that is not 32 bytes of standard base64 is refused too (from source).
  `OM_REGISTRY_STORE_RANKING` and `OM_REGISTRY_REACH` are retired and ignored.
- The board's body takes exactly its four keys: a missing `paid`, even when it would be empty, is
  400 `invalid_rank_board`. Its `week` is checked as a whole number and never compared with the
  current week, so it cannot age a board; the 21 days count from the write.
- `/v1/search` pages with `cursor` (the previous page's `next_cursor`); an `offset` parameter is
  ignored, and every page then repeats the first.
- Short names one character apart are refused as look-alikes: `@p2/solo` after `@p1/solo` answers
  403 `name_confusable`. Give fixtures distinct names.
- `PATCH /v1/packages/:scope/:name/boost` is gone (404 `not_found` for every caller), and no row
  carries `boost` but an Official built-in's (from source); an old recipe that boosts a row to
  lead a list is stale. Use the rank board.
- The order of the shuffled lists depends on the key and the week: compare two reads of one lane,
  never an order recorded on another run.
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
