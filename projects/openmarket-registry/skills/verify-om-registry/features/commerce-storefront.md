# Marketplace storefront and listing reports

With commerce on, the registry renders the marketplace's public pages from orange's listings: a
seller's store at `/store/@handle` with each live listing and its price, a listing's page at
`/store/@handle/:slug` with its description, versions, sales count and "Buy it in OpenMarket
Charts", and a "Report this listing" form that files the report into the registry's own triage
queue. `/seller/:id` and `/buy?scriptId=` redirect to the store pages when the listing names its
seller's handle. Unknown sellers and listings get HTML 404 pages.

Re-driven 2026-12-12 on openmarket-registry `4da4467b` (one CI-only commit since `fc9fa4bf`; `src/`
unchanged; fresh detached worktree, Bun 1.3.14; HTTP only, with Bun `fetch` scripts, because Aside
still reported a newer CLI, 2.26.1210.2014 over the installed 1.26.1126.1735; lane 18168 with
`OM_COMMERCE=1` against one Bun stub): the six storefront statuses (200, 200, 404, 404, 301, 301);
the listing report page (h1 "Report Desk Signals", "Submit report") and its form posted with
`cf-connecting-ip` ("Report received" naming "Desk Signals"), which moved `op="upsertOpenReport"` to
1 and left `op="putReport"` alone. The `listing-report` counter text below was corrected to match.
Re-driven 2026-12-11 on openmarket-registry `fc9fa4bf` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts, because Aside still reported a newer CLI; lane 18168 with
`OM_COMMERCE=1` against one Bun stub): the six storefront statuses (200, 200, 404, 404, 301, 301).
Not re-driven: the listing report.
Re-driven 2026-12-09 on openmarket-registry `caeca839` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts and no browser, because Aside reported a newer CLI and the update is
the operator's call; lane 18168 against the stub's listing routes): the six page statuses (200, 200,
404, 404, 301, 301), the store's and the listing's served text, and the listing report posted as the
page's form (`POST /buy/report`) reading "Report received" with the `putReport` counter. Not driven:
the pages as rendered.
Re-driven 2026-12-08 on openmarket-registry `3859a2f2` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lane 18168 with `OM_COMMERCE=1` from the first boot, against the same stub as SSO
and tharamine): the six pages' answers (200, 200, two HTML 404s, two 301s), `/seller/:id` landing on
the store in the browser, the listing page, and the listing report ("Report received", `putReport`
at 1).
Last verified 2026-12-07 on openmarket-registry `52176278` (fresh detached worktree, Bun 1.3.14,
curl and Aside's REPL; lane 18138 with `OM_COMMERCE=1` against a Bun stub of orange's listing
reads on 18140, plus SSO, web tokens and the site gates). Scope: `/store/@deskco`, the listing
page, `/store/@nobody` and an unknown slug (404 pages), `/seller/<24 hex>` and `/buy?scriptId=…`
(301 to the store pages), and the listing report form submitted in the browser ("Report
received", `op="putReport"` at 1). Limitations: signed-in seller actions on `/me`
(`/me/listings/publish`, `resume`, `pause`, `/me/promotions/sale`, the payouts dashboard,
stopping a subscription), the `/sell` onboarding and `/sell/list` wizard, checkout
(`/buy/checkout`, `/buy/return`) and the real orange were not driven; `/sell` answered the JSON
404 on this lane. The report's row was not read back from the admin queue (the lane had no admin
account).

## Sub-features

- `store-seller`: `GET /store/@<handle>` lists the seller's live listings from orange's
  `…/listings/by-seller-handle?handle=` read: h1 the handle, "1 listing", and per listing its
  title, tier ("standard"), price ("$5.00 one-time") and "by <handle>". A handle with no listings
  answers 404 "Seller not found" ("This seller has no listings for sale.") as an HTML page.
- `store-listing`: `GET /store/@<handle>/<slug>` reads `…/listings/by-slug` and
  `…/listings/:scriptId/detail`: the title, "by <handle>", the description, "1.0.0 · published
  2026-12-01 · 1 version · 3 purchases", the price, "Buy it in OpenMarket Charts", a Versions
  table and the link "Report this listing". An unknown slug answers 404 "Listing not found".
- `seller-redirect`: `GET /seller/<24-hex user id>` reads `…/listings?sellerUserId=` and answers
  301 to `/store/@<sellerUsername>` when the listing names one; `GET /buy?scriptId=<id>` answers
  301 to the listing's store page.
- `listing-report`: `GET /buy/report?scriptId=<id>` reads `…/listings/:scriptId/offering` and
  shows h1 "Report <title>", the five reason radios (the package report's), "Details" and "Submit
  report". The `POST /buy/report` (`handleListingReportSubmit` in `src/server.ts`) answers
  "Report received" ("Thanks. \"<title>\" is flagged for review; …"). It shares the package
  report's intake: a report with no client address counts
  `om_registry_kscript_write_attempts_total{op="putReport"}`, and one that carries an address
  (`cf-connecting-ip`) is folded per reporter and counts `op="upsertOpenReport"` instead.

## How to get to it (user POV)

- A buyer follows a seller's link or a listing's link from the chart app or a share, lands on
  `/store/@handle` or `/store/@handle/<slug>`, and buys in OpenMarket Charts.
- A worried reader clicks "Report this listing" on the listing page.

## Driving it with control-om-registry

Preconditions:

- `OM_COMMERCE=1` needs `OM_REGISTRY_ORANGE_URL`, `OM_REGISTRY_ORANGE_SERVICE_PRIVATE_KEY` (a
  throwaway ES256 key from `openssl ecparam -name prime256v1 -genkey | openssl pkcs8 -topk8
  -nocrypt`) and `OM_REGISTRY_ORANGE_SERVICE_KID`; with `OM_REGISTRY_SSO_ALLOW_SELF_SIGNED=1` the
  identity self-signs. The SSO lane of [Sign-in and the account
  page](./sign-in-and-account.md) already carries all three. The boot log reads `commerce enabled
  (orange http://127.0.0.1:<stub port>, service openmarket-registry, identity self-signed (dev))`.
- A Bun stub on a free agent port that answers, under `/api/v1/internal/marketplace/listings`:
  `by-seller-handle?handle=deskco` with `{"listings":[L]}`, `by-slug?handle=&slug=desk-signals`
  with `L`, `scr_1/detail` with `{"listing":L,"script":{"description","latestRelease":"1.0.0","releases":[{"version":"1.0.0","releasedAt"}]},"unitsSold":3}`,
  `scr_1/offering` with `L`, and a bare `GET` (the `sellerUserId=` and `status=live` reads) with
  `{"listings":[L]}`; 404 for anything else. `L` is
  `{"listingId":"lst_1","scriptId":"scr_1","sellerUserId":"<24 hex>","sellerStripeAccountId":"acct_stub","sellerUsername":"deskco","title":"Desk Signals","titleSlug":"desk-signals","status":"live","kind":"wrun_indicator","listedAt":"2026-12-01T00:00:00.000Z","tiers":[{"tier":"standard","mode":"one_time","priceUsdCents":500}]}`
  (`normalizeMarketplaceListing` in `src/orange-client.ts` reads it). The stub can ignore
  `X-Service-Token`.
- `$CR doctor` passes.

- **Pages.** `curl -s -w '%{http_code} %{redirect_url}'` each of `/store/@deskco`,
  `/store/@deskco/desk-signals`, `/store/@nobody`, `/store/@deskco/nope`,
  `/seller/<24 hex>` and `/buy?scriptId=scr_1` with `accept: text/html`: 200, 200, 404, 404, 301
  and 301 as above.
- **Browser.** Open `/seller/<24 hex>`; the tab lands on `/store/@deskco`. Save the pair, click
  the "Desk Signals" link, save the pair, click "Report this listing".
- **Report.** Check "Spam or name-squatting", fill "Details", click "Submit report": the page reads
  "Report received". Save the pair. Second view: `curl $O+1/metrics | grep -E
  'putReport|upsertOpenReport'`; a browser on the lane sends no `cf-connecting-ip`, so `putReport`
  moves.

## Gotchas

- Orange is the only source: the registry stores no listing. Every page above is one or two stub
  reads; a stub that answers 500 shows the error page instead.
- From source, not driven: `OM_COMMERCE=1` also changes `/me`, which then reads the seller's
  status from `…/sellers/:id/status`; the stub above does not answer it, so leave the account page
  to a lane without commerce.
- From source, not driven: `/sell` and `/sell/list/*` need a signed-in session and orange's seller
  status and scripts reads; on the 2026-12-07 lane, signed out, `/sell` answered the JSON 404.
