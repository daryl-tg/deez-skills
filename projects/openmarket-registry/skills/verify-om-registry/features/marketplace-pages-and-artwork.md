# Marketplace pages, terms and artwork

Static pages explain how the marketplace works and its terms; the terms also read as JSON. The cover
artwork collection is public, and the service reports its health and metrics, including a count and
a timing of every answer, pages included, by route family.

Re-driven 2026-12-28 on openmarket-registry `0547318a` (three commits since `579e9af6`; fresh
detached worktree, Bun 1.3.14; HTTP only, because Aside reported a newer CLI; lanes 18118 and
18120): the 2026-12-27 scope again, and proved for the first time, `not-found-page`.
Re-driven 2026-12-27 on openmarket-registry `579e9af6` (the same tree as 2026-12-26; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside reported a newer CLI; lane 18170 with `METRICS_APP`
set, and the 2026-12-26 lanes again): proved for the first time, the `app` label following
`METRICS_APP`.
Re-driven 2026-12-20 on openmarket-registry `f02f15fd` (fresh detached worktree, Bun 1.3.14; HTTP
only, because Aside still reported a newer CLI, 2.26.1218.1125 over the installed 2.26.1215.1717;
lane 18140): `/metrics` with `path="/v1/internal/rank-board"` and `path="/v1/internal/rank-facts"`
after the internal rank doors were called, each with its own `status_code` (200, 400 and 403 for
the facts door). Not recorded tonight: the pages, terms, artwork and static assets (last
2026-12-12).
Re-driven 2026-12-18 on openmarket-registry `106a0dfb` (fresh detached worktree, Bun 1.3.14; the
2026-12-17 lanes again with `OM_REGISTRY_RANK_KEY`, HTTP, and Aside's REPL for the browser steps;
lane 18172): by HTTP, `/metrics` with the new route label `path="/v1/admin/rank-board"` after a
board write, and without `om_registry_installs_total` and `om_registry_package_seen_total`, both
removed in `805cf4a2`. Not driven: the `/v1/internal/rank-board` and `/v1/internal/rank-facts`
labels (the internal rank doors were not called). Not recorded tonight: the pages, terms, artwork
and static assets (last 2026-12-12); no step of this map ran in Aside.
Re-driven 2026-12-12 on openmarket-registry `4da4467b` (one CI-only commit since `fc9fa4bf`; `src/`
unchanged; fresh detached worktree, Bun 1.3.14; HTTP only, with Bun `fetch` scripts, because Aside
still reported a newer CLI, 2.26.1210.2014 over the installed 1.26.1126.1735; lane 18160): how it
works (h1 still "Two sides of every kScript"), the terms page, `/v1/artwork`, the served stylesheet
and its Inter face.
Re-driven 2026-12-11 on openmarket-registry `fc9fa4bf` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts, because Aside still reported a newer CLI; lane 18160): how it works
(still "Two sides of every kScript"), the terms page, `/v1/artwork`, the static stylesheet and the
Inter face.
Re-driven 2026-12-10 on openmarket-registry `f87db906` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts; no browser, since Aside still reported a newer CLI). Lane 18160:
how-it-works (h1 still "Two sides of every kScript"), the terms page, `/policies` 308,
`/v1/artwork`, the Inter font named by the stylesheet (200 `font/woff2`), an unknown woff2 404, and
the publish, request, engagement and report metrics.
Re-driven 2026-12-09 on openmarket-registry `caeca839` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts and no browser, because Aside reported a newer CLI and the update is
the operator's call; lane 18160): how-it-works, the terms, the `/policies` redirect, `/v1/artwork`,
health, the request metrics, and the static assets with the two bundled logo PNGs
(`/static/png-<hash>.png`, 200 `image/png`, immutable) and the empty 404s.
Re-driven 2026-12-08 on openmarket-registry `3859a2f2` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lane 18160): `/how-marketplace-works` (h1 still "Two sides of every kScript"),
`/marketplace/terms`, `/policies` 308 to `/marketplace/terms`, `/v1/artwork`, `/v1/health` with
the new `receipt_retract`, `http_requests_total` for `/v1/search`, `unknown`, `/static/:file` and
the `/guide` families, and, new in `3859a2f2` and proved for the first time, the site-wide Inter
font (`/static/woff2-<hash>.woff2`, byte for byte against `guide-media/fonts/inter-latin.woff2`,
identity, immutable; `document.fonts` reads Inter `loaded`), `font-src 'self'` in every page's
CSP, the mascot PNG, and the empty 404 for an unknown woff2, png or gif hash.
Re-driven 2026-12-07 on openmarket-registry `52176278` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lane 18130): how-it-works (its h1 still reads "Two sides of every kScript"),
`/marketplace/terms`, `/v1/terms`, `/policies` 308, `/v1/artwork` and `/artwork/v1/night.webp`, the
css and js assets (gzip, immutable) and `/static/nope.css` 404, and `http_requests_total` for
`/v1/search`, `unknown`, `preflight`, `/static/:file` and the `/guide` families.
Re-driven 2026-12-06 on openmarket-registry `5c7fcfd1` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lane 18130): `/how-marketplace-works` (h1 "Two sides of every kScript"),
`/marketplace/terms` (200), `/policies` (308 to the terms), `/v1/terms`, `/v1/artwork`, the css and
js assets (200, gzip, immutable) and an unknown static file (404), health, and `http_requests_total`
rising by one for `/v1/search`, with `unknown`, `preflight`, `/static/:file` and the six `/guide`
families. Driven 2026-12-04 and not again: `/artwork/v1/night.webp`. The rest of the scope below was
last driven on the date it names.
Last verified 2026-12-03 on openmarket-registry `83624184` (fresh detached worktree, Bun 1.3.14,
lane 18150, which carried the seed tokens `dev-token` and `other-token`, Indicators, the guide,
watch packs, live-series feeds against a relay stub, the key door, admin, reach, the service keys
and the connector fixtures at once). Scope: the how-it-works page, the terms page and redirect, the
terms API, the artwork listing, health, the metrics listener, the request counter for `/v1/search`,
the `unknown` and `preflight` families, and the hashed `/static/` assets with a miss. Limitations: a
custom `METRICS_APP` was not set; one artwork image was last fetched 2026-12-02; the bearer route
`PUT /v1/packages/:scope/:name/artwork` was not driven. The cover editor is in [Sign-in and the
account page](./sign-in-and-account.md).

## Sub-features

- `how-it-works`: `/how-marketplace-works`, h1 "Two sides of every kScript" with "you’re buying"
  (Browse listings, Check out, Run it) and "you’re selling" (List a kScript, Set your price, Get
  paid); the page writes the apostrophe as U+2019, so match it that way.
- `terms`: `/marketplace/terms` (200, h1 "OpenMarket Marketplace Terms"); `GET /v1/terms` answers
  `{"version","url","summary":[…]}`; `/policies` redirects (308) to `/marketplace/terms`.
- `artwork`: `GET /v1/artwork` lists the collection (`"version":"v1"`, each with `id`, `title`,
  `alt`, `width`, `height`, `image_url`, `thumbnail_url`); the URLs are paths such as
  `/artwork/v1/night.webp`, served as `image/webp`.
- `health`: `GET /v1/health` answers `{"ok":true,"contracts":"<version>","stream":…,"receipt_bases":[…],"receipt_retract":["install"]}`
  (`"receipt_bases":["install","follow"]` on every lane; `receipt_retract` while the engagement
  store is wired, which a lane always is: [Watch pack page](./watch-pack-and-trading-record.md)
  `receipt-retract`); metrics on the lane's metrics port at `/metrics`.
- `request-metrics`: `http_requests_total{app,method,path,status_code}` and the histogram
  `http_request_duration_ms` count every answer, pages included; `path` is the route
  template (`/v1/search`, `/`, `/guide/:page`), not the raw URL. Every 404
  reads `path="unknown"`, and every OPTIONS request `path="preflight"`. The rank board doors have
  their own labels, `/v1/admin/rank-board`, `/v1/internal/rank-board` and
  `/v1/internal/rank-facts` (all three live; `src/server/request-metrics.ts`). There is no
  `om_registry_http_*` series any more.
- `registry-counters`: since `805cf4a2` there is no `om_registry_installs_total` and no
  `om_registry_package_seen_total` (live); `/metrics` carries no install or seen-mark series. The
  engagement counters stay ([Community](./community.md) `engagement`).
- `static-assets`: the hashed `/static/<kind>-<16 hex>.<kind>` files answer before the router with a
  year-long immutable cache and the hash as `ETag` (`serveAsset` in `src/server/assets.ts`). The
  kinds are `css` and `js` (the bundles every page links, precompressed: `content-encoding: gzip` or
  `zstd` for a client that accepts it), and `woff2`, `png` and `gif`, served as is with
  `font/woff2`, `image/png` and `image/gif`. Every page's CSS carries an `@font-face` for "Inter" at
  `/static/woff2-<hash>.woff2` and sets the body font to Inter, and every page's CSP holds `font-src
  'self'`. The Watches page's mascot is a `png` and a `gif`. An unknown hash of a css or js file
  falls through to the router's 404 (`not-found-page`), while an unknown woff2, png or gif hash
  answers an empty 404.
- `not-found-page`: a `GET` whose `accept` holds `text/html`, at an address with nothing to show,
  answers 404 with an HTML page: h1 "Page not found", "There is no public page at this address." The
  same page answers a missing package, a package the reader may not open, a page switched off by an
  env (`/watches`, `/agents`, `/indicators`, `/guide`, `/sell`, `/login` without SSO), an `/admin`
  page for anyone off the roster, and an unknown `/static` file, so it never says whether a name
  exists. `/@name` with no public package reads "Nothing published here", "There are no public
  packages under @nobody. A person's profile is in the chart app.", with the links "Look for
  @nobody" (to `<chart app>/@nobody`) and "Back to the registry"; without
  `OM_REGISTRY_CHART_APP_URL` it is the plain page. A request with no HTML in `accept`, a POST, and
  every path under `/v1` and `/tarballs` keep the JSON body. A deleted package keeps its own 410
  page and a suspended one its 403 page (`pageMiss` in `src/server.ts`).
- `metrics-app`: every series carries `app="openmarket-registry"` first, or the name in
  `METRICS_APP` (`app="nightly-lane"`). The name takes small letters, digits and inner hyphens; an
  underscore stops the boot.

## How to get to it (user POV)

- The footer's "How it works" and "Marketplace terms" links on any page.
- Clients read `/v1/terms` and `/v1/artwork`; the operator's dashboards read `/metrics`.

## Driving it with control-om-registry

Preconditions:

- `$CR doctor` passes. No package is needed. The lane needs `OM_REGISTRY_RANK_KEY` (`openssl rand
  -base64 32`) or it refuses to boot.

- **How it works.** `$CR browser open http://127.0.0.1:<port>/how-marketplace-works`;
  `$CR browser snapshot -c` shows h1 "Two sides of every kScript". Save the pair.
- **Terms.** `curl -sS -o /dev/null -w '%{http_code}' http://127.0.0.1:<port>/marketplace/terms`
  reads 200; `$CR cli -- curl -fsS http://127.0.0.1:<port>/v1/terms` returns the version and the
  summary lines; `curl -sS -o /dev/null -w '%{http_code} %{redirect_url}' …/policies` reads 308 and
  the terms URL.
- **Artwork.** `$CR cli -- curl -fsS http://127.0.0.1:<port>/v1/artwork` starts
  `{"version":"v1","artworks":[`; prefix an `image_url` with the lane origin to fetch it.
- **Health.** `$CR doctor` already reads `/v1/health`; `curl -fsS http://127.0.0.1:<port+1>/metrics`
  answers in Prometheus text.
- **Request metrics.** Read
  `curl -fsS http://127.0.0.1:<port+1>/metrics | grep -F 'path="/v1/search"' | grep -E '^http_requests_total|_count'`,
  send one `GET /v1/search?q=x`, read again: `http_requests_total{…,status_code="200"}` and
  `http_request_duration_ms_count` each rise by one. Then `curl $O/nope` and
  `curl -X OPTIONS $O/v1/search` add `path="unknown",status_code="404"` and
  `path="preflight",status_code="204"`. After a board write ([Catalog and
  search](./catalog-search.md) "Rank board") the series carry `path="/v1/admin/rank-board"`, and
  `grep -c 'om_registry_installs_total\|om_registry_package_seen_total'` on `/metrics` reads 0.
- **Static assets.** Take the `/static/css-<hash>.css` and `/static/js-<hash>.js` links from the
  home page's HTML and fetch each with `-H 'accept-encoding: br, gzip'`: 200, `text/css` or
  `text/javascript`, `content-encoding: gzip` and `cache-control: public, max-age=31536000,
  immutable`. `/static/nope.css` answers 404. Metrics count them under `path="/static/:file"`.
- **Missing pages.** `curl -sS -i -H 'accept: text/html' $O/@acme/nope` (404, `text/html`), the same
  without the header (404, `application/json`), and `$O/v1/packages/acme/nope` with it (JSON still).
  Then `$O/@nobody` on a lane with `OM_REGISTRY_CHART_APP_URL` and on one without. `diff` the page
  of a private package with the page of a name nobody holds: no difference.

## Gotchas

- The how-it-works copy still says "kScript", a retired name; record it as product copy, not drift.
- Metrics sit on the lane port + 1 only because `$CR up` sets `METRICS_PORT`; the product default
  is 9464.
- The request counter includes every earlier request on the lane. Read it before
  and after, never once.
- Grep the request series by their bare names (`^http_requests_total`); the `om_registry_` prefix
  stays only on the registry's own counters such as `om_registry_publishes_total`.
