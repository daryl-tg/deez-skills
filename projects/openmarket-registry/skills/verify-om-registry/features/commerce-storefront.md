# Marketplace storefront and listing reports

With commerce on, the registry renders the marketplace's public pages from orange's listings: a
seller's store at `/store/@handle` with each live listing and its price, a listing's page at
`/store/@handle/:slug` with its description, versions, sales count and "Buy it in OpenMarket
Charts", and a "Report this listing" form that files the report into the registry's own triage
queue. `/seller/:id` and `/buy?scriptId=` redirect to the store pages when the listing names its
seller's handle. Unknown sellers and listings get HTML 404 pages. A signed-in creator starts or
resumes Stripe payout onboarding from `/sell`.

Re-driven 2026-12-14 on openmarket-registry `4da4467b` (`src/` unchanged since the 2026-12-12 pass;
fresh detached worktree, Bun 1.3.14; HTTP only, because Aside still reported a newer CLI,
2.26.1210.2014 over the installed 1.26.1126.1735; lane 18180 with the 2026-12-12 lane C env, then
restarted with `SELLER_ONBOARDING_ENABLED=1`, against one Bun stub on 18182): the six storefront
statuses, the listing report and its `upsertOpenReport` count, and for the first time seller
onboarding: `/sell` signed in, the start without `agree` ("Please agree…"), with it a 303 to the
stub's `/stripe` and the onboard body orange received (`country` US), the pending return page with
its refresh to `n=1`, `/sell/refresh`'s 303, the resume with no `agree`, the active return "Seller
setup successful", and an anonymous `/sell/start` 404.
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

- `seller-onboarding`: with `SELLER_ONBOARDING_ENABLED=1` beside `OM_COMMERCE=1` (from source,
  either off makes the three paths answer 404; an anonymous `/sell/start` answers 404 even with
  both on), a signed-in `/sell` shows "Start selling on OpenMarket" and "Not
  selling". `POST /sell/start` (alias `/sell/onboard`; form `csrf`, `agree=on`, `country`) asks
  orange `POST …/marketplace/sellers/onboard` with
  `{"userId","returnPath":"/sell/return?onboarded=1","refreshPath":"/sell/refresh","country"}` and
  answers 303 to the absolute `url` orange returns. Without `agree` it stays on the page: "Please
  agree to the seller terms and Stripe's Connected Account Agreement first." Once orange's
  `GET …/sellers/<userId>/status` reports any status but not-started, the post resumes with no
  `agree`. `GET /sell/return?onboarded=1` reads that status: pending with details submitted shows
  "Verification in progress", "Under review" and a 5-second refresh to `…&n=1` (counting up, from
  source stopping at 24); active with charges and payouts on shows "Seller setup successful". `GET
  /sell/refresh` on a pending seller answers 303 `/sell/return?onboarded=1` (`handleSellStart`,
  `handleSellReturn`, `handleSellRefresh` in `src/server/routes/commerce.ts`).

## How to get to it (user POV)

- A buyer follows a seller's link or a listing's link from the chart app or a share, lands on
  `/store/@handle` or `/store/@handle/<slug>`, and buys in OpenMarket Charts.
- A worried reader clicks "Report this listing" on the listing page.
- A creator opens `/sell` from the account page and clicks through to Stripe's onboarding.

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
- For `seller-onboarding`, add `SELLER_ONBOARDING_ENABLED=1` and two stub routes under
  `/api/v1/internal/marketplace/sellers/`: `POST onboard` answering
  `{"url":"http://127.0.0.1:<stub port>/stripe","stripeAccountId":"acct_stub"}`, and `GET
  <userId>/status` answering 404 (not started) or `{"userId","stripeAccountId","chargesEnabled",
  "payoutsEnabled","detailsSubmitted":true,"currentlyDue":[],"salesFrozen":false,
  "onboardingStatus":"pending"|"active"}`. Let a test-only stub path switch the status between
  steps.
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
- **Onboarding.** Signed in as `dev-token`, open `/sell` and post its form once without the
  agreement box (the page asks for it), then with it and country US: the tab goes to the stub's
  `/stripe`. Second view: the stub received the onboard body. With the stub's status at pending,
  `/sell/return?onboarded=1` reads "Verification in progress"; switch it to active and the same URL
  reads "Seller setup successful". Set the stub back to not started.

## Gotchas

- Orange is the only source: the registry stores no listing. Every page above is one or two stub
  reads; a stub that answers 500 shows the error page instead.
- From source, not driven: `OM_COMMERCE=1` also changes `/me`, which then reads the seller's
  status from `…/sellers/:id/status`; the stub above does not answer it, so leave the account page
  to a lane without commerce.
- From source, not driven: `/sell` and `/sell/list/*` need a signed-in session and orange's seller
  status and scripts reads; on the 2026-12-07 lane, signed out, `/sell` answered the JSON 404.
