# Marketplace storefront and listing reports

With commerce on, the registry renders the marketplace's public pages from orange's listings: a
seller's store at `/store/@handle` with each live listing and its price, a listing's page at
`/store/@handle/:slug` with its description, versions, sales count and "Buy it in OpenMarket
Charts", and a "Report this listing" form that files the report into the registry's own triage
queue. `/seller/:id` and `/buy?scriptId=` redirect to the store pages when the listing names its
seller's handle. Unknown sellers and listings get HTML 404 pages. A signed-in creator starts or
resumes Stripe payout onboarding from `/sell`.

Re-driven 2026-12-28 on openmarket-registry `0547318a` (three commits since `579e9af6`; fresh
detached worktree, Bun 1.3.14; HTTP only, because Aside reported a newer CLI; the 2026-12-27 lanes):
the same scope again. With a switch off, `/sell` now answers a browser with an HTML 404 page.
Re-driven 2026-12-27 on openmarket-registry `579e9af6` (the same tree as 2026-12-26; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside reported a newer CLI; lane 18180): proved for the
first time, the purchase count that only the seller reads, and a listing published as a monthly
subscription.
Re-driven 2026-12-26 on openmarket-registry `579e9af6` (one commit since `364d63cd`; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside could not connect and also reported a newer CLI; lane
18180 as C3): it corrected what a signed-out visitor meets on the selling pages: a sign-in redirect
while both switches are on, not a 404.
Re-driven 2026-12-18 on openmarket-registry `106a0dfb` (fresh detached worktree, Bun 1.3.14; the
2026-12-17 lanes again with `OM_REGISTRY_RANK_KEY`, HTTP, and Aside's REPL for the browser steps;
lane 18180 as C, C2 and C3): proved in a browser for the first time (Aside), the seller page on
`/me` as the owner: the listing card's closed `details.listing-drawer`, the two `:target` confirm
modals "Stop listing?" and "Stop this subscription?" with their exact text, and "Stop renewals"
landing on the toast "Renewals stopped. You keep access until 2027-01-05.". Not driven: a modal's
Cancel (a backdrop click did not close it in the REPL), and "N purchases" shown to the seller only
(source, after `805cf4a2`).
Re-driven 2026-12-17 on openmarket-registry `25a32e59` (the same product tree as 2026-12-16; fresh
detached worktree, Bun 1.3.14; HTTP only, because Aside still reported a newer CLI,
2.26.1215.1717 over the installed 1.26.1126.1735; lane 18180 restarted with
`ALLOWED_SELLER_COUNTRIES=US,GB` and an admin, against a stub with the seller's reads and writes):
the 2026-12-14 scope again, and for the first time `seller-panel`, `seller-listing-actions`,
`seller-sale-closed`, `seller-payouts`, `stop-subscription`, `listing-wizard-closed`,
`onboarding-refused`, and a second report of one listing.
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
  2026-12-01 · 1 version", the price, "Buy it in OpenMarket Charts", a Versions table and the link
  "Report this listing". Since `805cf4a2` only the listing's seller, signed in, reads " · 3
  purchases" on that line, on this page and the marketplace buy page (`unitsSold` only when
  `ownListing` in `src/server/routes/commerce.ts`). An unknown slug answers 404 "Listing not found".
- `seller-redirect`: `GET /seller/<24-hex user id>` reads `…/listings?sellerUserId=` and answers
  301 to `/store/@<sellerUsername>` when the listing names one; `GET /buy?scriptId=<id>` answers
  301 to the listing's store page.
- `listing-report`: `GET /buy/report?scriptId=<id>` reads `…/listings/:scriptId/offering` and
  shows h1 "Report <title>", the five reason radios (the package report's), "Details" and "Submit
  report". The `POST /buy/report` (`handleListingReportSubmit` in `src/server.ts`) answers
  "Report received" ("Thanks. \"<title>\" is flagged for review; …"). It shares the package
  report's intake: a report with no client address counts
  `om_registry_kscript_write_attempts_total{op="putReport"}`, and one that carries an address
  (`cf-connecting-ip`) is folded per reporter and counts `op="upsertOpenReport"` instead. The same
  address reporting the listing again reads "Report updated" ("You already reported this; your
  details were added."). An admin handles it on its own case page ([Admin
  moderation](./admin-moderation.md) `listing-case`).

- `seller-onboarding`: with `SELLER_ONBOARDING_ENABLED=1` beside `OM_COMMERCE=1` (from source,
  either off makes the three paths answer 404). Signed out, `GET /sell` answers 302 to
  `/login?next=%2Fsell` and `POST /sell/start` and `/sell/onboard` 302 to `/login`; `GET
  /sell/start` is no route and answers 404. A signed-in `/sell` shows "Start selling on OpenMarket"
  and "Not selling". `POST /sell/start` (alias `/sell/onboard`; form `csrf`, `agree=on`, `country`)
  asks orange `POST …/marketplace/sellers/onboard` with
  `{"userId","returnPath":"/sell/return?onboarded=1","refreshPath":"/sell/refresh","country"}` and
  answers 303 to the absolute `url` orange returns. Without `agree` it stays on the page: "Please
  agree to the seller terms and Stripe's Connected Account Agreement first." Once orange's `GET
  …/sellers/<userId>/status` reports any status but not-started, the post resumes with no `agree`.
  `GET /sell/return?onboarded=1` reads that status: pending with details submitted shows
  "Verification in progress", "Under review" and a 5-second refresh to `…&n=1` (counting up, from
  source stopping at 24); active with charges and payouts on shows "Seller setup successful". `GET
  /sell/refresh` on a pending seller answers 303 `/sell/return?onboarded=1` (`handleSellStart`,
  `handleSellReturn`, `handleSellRefresh` in `src/server/routes/commerce.ts`).
- `onboarding-refused`: `/sell` lists only the countries in `ALLOWED_SELLER_COUNTRIES` (all supported
  ones when unset, from source); a posted country outside them stays on the page with "Selling isn't
  available in that country yet. We'll add you to the waitlist." and never calls orange. When orange
  refuses the onboard with a 4xx the page reads "Stripe can't set up this payout account: <orange's
  message>"; a 5xx answers 503 "Commerce is unavailable". A seller orange calls `restricted` sees
  "Your account needs attention" ("Selling is paused until outstanding requirements are resolved.");
  a `disabled` one sees "Selling is disabled" ("This account can't take payments. Contact support to
  resolve it.").
- `seller-panel`: with commerce on, `/me` adds Purchases, Sales and Selling. A seller who has not
  onboarded reads "Not selling" with "Start selling"; an active one reads "Payouts Active" with "View
  payouts in Stripe", "1 listed", "3 units sold", "$15.00 gross sales", and one card per listing with
  "Stop listing" while it is live or "Relist" while it is paused. Each card is a closed
  `details.listing-drawer`; opened, "Stop listing" is a link to `#confirm-pause-<slug>` that opens
  a CSS `:target` dialog "Stop listing?": "Stop listing Desk Signals? It's removed from the
  marketplace and can't be bought until you relist it. Existing buyers keep what they own.", with
  Cancel and "Stop listing" (`confirmModal` in `src/pages.ts`). From source, the drawer opens by
  itself when the card carries a notice, and its body also holds the package's scripts and "View
  on marketplace ↗".
- `seller-listing-actions`: form posts with the page's `csrf`. `POST /me/listings/publish`
  (`scriptId`, `amount`, `model=one_time|subscription`, `tier=standard`) asks orange to create the
  listing and lands on `/me?published=<scriptId>` ("Congratulations, you've listed your package!").
  A price under $0.50 or over $1,000.00 comes back on the card as "The minimum price is $0.50." or
  "The maximum price is $1000.00." (`OM_LISTING_MIN_AMOUNT` and `OM_LISTING_MAX_AMOUNT`, in cents),
  and words as "Enter a price like 9.99.". A package the seller does not own lands on `/me` with
  nothing done. `pause` and `resume` land with the toasts "Listing paused." and "Listing is live
  again."; a refusal from orange shows its own message. A wrong `csrf` answers 403 "Form not
  verified", signed out 302 to `/login` (`src/server/routes/commerce.ts`). With `model=subscription`
  and an amount of 9.99, orange receives a tier of mode `subscription` at 999 cents.
- `seller-sale-closed`: `POST /me/promotions/sale` always answers "Sales are managed by the money
  service and are not available in the registry.".
- `seller-payouts`: `POST /me/payouts/dashboard` answers 303 to the Stripe dashboard link orange
  gives; when orange fails, the page stays with "Couldn't open your Stripe dashboard. Try again in a
  moment.".
- `stop-subscription`: a purchase bought as a subscription shows the link "Stop subscription",
  which opens the `:target` dialog "Stop this subscription?" ("You keep access until the end of the
  cycle you have already paid for (2027-01-05). Stripe will not charge you again, and you can
  subscribe to this listing again later.") with "Keep subscription" and "Stop renewals". "Stop
  renewals" posts `/me/purchases/stop-subscription` with `orderId` and lands on
  `/me?toast=Renewals stopped. …`, reading "Renewals stopped. You keep access until
  2027-01-05."; a second stop reads "Renewals were already stopped. …", and an empty
  order "That subscription could not be identified.".
- `listing-wizard-closed`: `/sell/list` and `POST /sell/list/convert` answer 410 "kScript sales are
  closed.". The old demo forms (`/sell/mock-stripe`, `/marketplace/mock-checkout`,
  `/sell/mock-dashboard`) have no route and answer 404, with `OM_DEMO` or without it (the switch only
  logs a line, from source).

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
- **Seller panel and actions.** The stub also answers, under `/api/v1/internal/marketplace/`, with the
  session's account id as the seller: `GET sellers/<id>/scripts`
  (`{"scripts":[{"script_id":"scr_1","title","access":"private","code_visibility":"open","version":"1.0.0","access_count":0,"everyone_access":false,"updated_at"}],"cursor":null,"is_last_page":true}`),
  `GET sellers/<id>/sales` (`{"sales":[{"scriptId","units","grossUsdCents"}]}`), `POST
  sellers/<id>/dashboard-link` (`{"url"}`), `GET buyers/<id>/purchases`
  (`{"purchases":[{"orderId":"ord_1","scriptId","tier","source":"subscription","grantStatus":"fulfilled","grossUsdCents","subscriptionCurrentPeriodEnd","subscriptionCancelAtPeriodEnd":false,"purchasedAt"}]}`),
  `POST subscriptions/cancel` (`{"ok":true,"orderId","alreadyScheduled":false,"accessUntil"}`), `POST
  listings` and `PATCH listings/scr_1` (the listing `L` with its new `status`). With the status at
  active and the terms accepted (`POST /v1/me/terms`), read `/me`, take its `csrf`, and post each
  action with `Origin: $O`. Second view: the stub's log of the bodies it received, and `/me` again.
- **Seller page in a browser.** Signed in as the seller in Aside, open `/me`. The listing card is a
  closed `details.listing-drawer`; open it and click "Stop listing": the URL ends
  `#confirm-pause-scr-1` and the dialog "Stop listing?" shows its text. Click the purchase's "Stop
  subscription": the dialog "Stop this subscription?" with "Keep subscription" and "Stop
  renewals". Click "Stop renewals": the tab lands on `/me?toast=Renewals stopped. …` reading
  "Renewals stopped. You keep access until 2027-01-05.". Second view: the stub logged the
  `subscriptions/cancel` body.

## Gotchas

- Orange is the only source: the registry stores no listing. Every page above is one or two stub
  reads; a stub that answers 500 shows the error page instead.
- `OM_COMMERCE=1` also changes `/me`, which then reads the seller's status, scripts, listings, sales
  and purchases from orange. A scripts row without `access` fails that read (from source).
- `/sell` answers 404 ("Page not found" to a browser, JSON to plain `curl`) only while a switch is
  off; signed out with both on it redirects to the sign-in.
- The confirm dialogs are CSS `:target` modals with no script. A click on the backdrop in Aside's
  REPL did not close one; Cancel (a link to the card or `#`) is not yet proved.
- The seller's own listing page shows "N purchases"; read it as another account to see the line
  without it (from source).
