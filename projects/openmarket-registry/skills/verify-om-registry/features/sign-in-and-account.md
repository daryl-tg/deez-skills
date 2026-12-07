# Sign-in and the account page

A person signs in to the registry with their om key, lands on their account page, and from there
reaches what they own: their packages, the cover editor for a package's artwork, and the listing
editor for an agent. Signing out ends the browser session and shows a signed-out page. On a box
without SSO, the key door at `/login` is the only way in.

Re-driven 2026-12-08 on openmarket-registry `3859a2f2` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lanes 18160 and 18168): the key door in the browser and its four `curl` answers
(403, 403, 503, 303 with both cookies), `/me` with "My watches" and its search ("Showing 6 watches",
`return_to` on each Edit), both listing editors read back, the cover editor's library pick, sign-out
to `/signed-out`; SSO by `curl` (303 to the chart app, `/sso` to `/me` as alice, the four refusal
pages) and in the browser (alice, the refusal page, sign-out); web tokens (exchange, a bearer read,
the CORS preflight, the 400, 401 and 503, revoke and the revoked token's 503).
Re-driven 2026-12-07 on openmarket-registry `52176278` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lanes 18130 and 18138): the key door in the browser and its refusals (403, 503,
403, then 303 to `/devices`), the account page and "Search watches" ("Showing 5 watches"), both
listing editors, the cover editor, sign-out; SSO over `curl` and in the browser, all four refusal
pages, and web tokens (the exchange, its 400, 401 and 503, a bearer read, the CORS preflight from
the chart origin and the revoke's 503).
Re-driven 2026-12-06 on openmarket-registry `5c7fcfd1` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lanes 18130, 18134 and 18138): the key door to `/me`, the cover editor's library
pick and "Cover saved." (summary `night-400.webp`, `library`), the agent listing's "Desk Tutor", the
watch listing's description, "Search watches" for `desk` ("Showing 4 watches", the Edit links
carrying `return_to`), sign-out to `/signed-out`, and on lane 18138 against an orange stub the SSO
sign-in in the browser, its refusal pages, sign-out, and the web-token exchange, use and revoke
(`sso-sign-in`, `sso-refused`, `web-tokens`, proved for the first time). The rest of the scope below
was last driven on the date it names.
Last verified 2026-12-03 on openmarket-registry `83624184` (fresh detached worktree, Bun 1.3.14,
lane 18150 with `OM_REGISTRY_KEY_LOGIN=1`, `REGISTRY_WRUN_KINDS=on`, watch packs and both seed
tokens; sign-out from "Account details" on `/me` on the community lane 18152). Scope: the anonymous
redirect, the key form in Chromium, the CSRF, origin and wrong-key refusals and the `next` redirect
by `curl`, the account page with its "My watches" and "My agents" regions, a "My watches" search,
the watch listing editor's save, the cover editor's library pick and save, the agent listing
editor's save, sign-out and `/signed-out`. Limitations: SSO sign-in (`OM_REGISTRY_SSO`) needs the
chart app and orange and was not driven; the cover editor's Upload mode and Shuffle were not
pressed; the "My watches" Visibility and Sort comboboxes were left at their defaults.

## Sub-features

- `key-door`: with `OM_REGISTRY_KEY_LOGIN=1` and SSO off, the header shows "Sign in". `/login`
  shows h1 "Sign in with your OM key", the textbox "Your OM key (OM_API_KEY, or the active key in
  ~/.openmarket/accounts/<name>/credentials.json)" and the button "Sign in". A seed token is a key.
  Success answers 303 to `next` (default `/me`) and sets `__Host-om_registry_session` and
  `__Host-om_registry_key` (`HttpOnly; Secure; SameSite=Lax`, 30 days).
- `key-refused`: a CSRF mismatch or a foreign `Origin` answers 403; a key the verifier does not
  know answers 503 on a seed-token lane (the same `verifier_not_configured` gap as the API).
- `account-page`: `/me` shows h1 "@scope" (or the account id when it owns no scope), "View public
  profile", the "Account details" disclosure and "YOUR PACKAGES" with each package's row and its
  `om install` line. An owner of a watch pack also gets the region "My watches" (searchbox "Search
  watches", "Apply", comboboxes "Visibility" and "Sort", and per pack "View @scope/name", "Edit"
  and "View"); an owner of an agent gets the region "My agents" with "Edit" and "View" per agent.
  Anonymous, `/me` answers 302 to `/login`.
- `cover-editor`: an owner's package page shows "Edit artwork", which opens
  `/@scope/name/artwork`: h1 "Cover artwork", radios "Automatic", "Choose artwork" and "Upload",
  "Shuffle", "Cancel" and "Save cover". "Choose artwork" shows h2 "The artwork collection" with a
  radio per artwork ("Night Shift", "Glass Whale", …). Saving lands on `…/artwork?saved=1` with
  the status "Cover saved."; anonymous, the editor answers 302 to `/login?next=…`.
- `agent-listing-editor`: `/me/agents/@scope/name/edit` shows h1 "Edit listing" with "Name",
  "Tagline", "Tags", "What it does", "Save changes" and a "How the card looks now" preview. Saving
  returns to `/me`.
- `watch-listing-editor`: a watch's "Edit" in "My watches" opens
  `/me/watches/<scope>/<name>/edit?return_to=%2Fme`: h1 "Edit listing", a link to the package, the
  textboxes "Title" and "Description", "Edit cover", "Cancel" and "Save changes". Saving returns to
  the `return_to` page (`/me`, or the searched `/me?watch_q=…` when the Edit came from a search),
  and the package summary carries the new description.
- `my-watches-search`: "Search watches" and "Apply" land on
  `/me?watch_q=<term>&watch_visibility=all&watch_sort=newest`, list only the packs whose title or
  description holds the term (`src/server/routes/commerce.ts`), and add a "Clear" link.
- `sign-out`: "Sign out" posts `/logout` with the session's CSRF and lands on `/signed-out`: h1
  "Signed out", "Your registry session on this browser has ended.", links "Sign in again" and
  "Browse packages". `/me` then answers with the sign-in page again.
- `sso-sign-in`: with `OM_REGISTRY_SSO=1` (and its all-or-none config), `/login?next=/me` answers
  303 to `<chart app>/registry-sso?challenge=<43 chars>` and sets `__Host-om_registry_sso`. The
  chart app sends the browser back to `/sso?ticket=<43 chars>`; the registry posts the ticket to
  orange's `POST /api/v1/internal/marketplace/sso-exchange` (with `X-Service-Token`), and on 200
  `{"userId","username",…}` answers 303 to `next` with `__Host-om_registry_session`. `/me` then
  reads h1 "alice" (the username) and "Account u-alice". "Sign out" lands on `/signed-out`, and
  the old session's `/me` answers 302 to `/login` (`handleLogin`, `handleSso` in `src/server.ts`;
  `src/sso-login.ts`).
- `sso-refused`: every refusal is a "Sign-in did not complete" page with "Try again": a ticket that
  is not 43 characters answers 400 "This sign-in link is not valid." without calling orange; an
  orange 404 answers 403 "This sign-in link expired or was already used."; an orange 500 answers
  503 "The sign-in service is temporarily unavailable; try again in a moment."; a good ticket with
  no `__Host-om_registry_sso` cookie answers 400 "This sign-in did not start in this browser, or it
  took longer than ten minutes."
- `web-tokens`: with `OM_REGISTRY_WEB_TOKENS=on` and SSO, `POST /v1/auth/exchange` with
  `{"ticket","verifier"}` (43 base64url characters each) answers
  `{"token","expires_in":3600,"account":{"id","username","internal"}}`; the token is a bearer for
  `GET /v1/me/packages`. A malformed body answers 400 `{"error":"invalid_request"}`, an orange
  answer with no `username` 401 `{"error":"exchange_denied"}`, an orange 500 503
  `{"error":"exchange_unavailable"}`. `DELETE /v1/auth/token` with the bearer answers 204, and the
  revoked token then answers 503 `verifier_not_configured` on a seed-token lane, like any unknown
  bearer (`src/server/routes/web-tokens.ts`). The boot log reads `web tokens ENABLED (POST
  /v1/auth/exchange, ttl 3600s, bearer CORS for <chart app>)`. A preflight `OPTIONS
  /v1/me/packages` from the chart app's origin with `access-control-request-headers:
  authorization` answers 204 with `access-control-allow-origin` set to that origin and
  `authorization` among the allowed headers, and a bearer read from that origin carries the same
  `access-control-allow-origin`. From another origin the preflight answers 204 with
  `access-control-allow-origin: *`. A web token's publishing name is judged on the account's
  current username ([Publish a package](./publish-a-package.md) `current-username`).

## How to get to it (user POV)

- Select "Sign in" in the header, paste the om key and press "Sign in".
- With SSO, "Sign in" goes to the chart app, which signs the person in with their OpenMarket
  account and sends them back to the registry.
- On the account page, follow a package; as its owner, select "Edit artwork". For an agent, select
  "Edit" beside it.
- Open the header's account controls and select "Sign out".

## Driving it with control-om-registry

Preconditions:

- A lane started with
  `OM_REGISTRY_KEY_LOGIN=1 REGISTRY_WRUN_KINDS=on OM_REGISTRY_STATIC_TOKENS='{"dev-token":{"account_id":"acct-dev","tier":"pro"},"other-token":{"account_id":"acct-other","tier":"pro"}}' $CR up`,
  with `OM_REGISTRY_SSO` unset. The boot log prints `key sign-in door ENABLED`.
- `@acme/vol-bands` published with `dev-token` ([Publish a package](./publish-a-package.md)); for
  the agent editor, the agent-plugin too.
- `$CR doctor` passes.

- **Sign in.** `$CR browser open $O/me`; the URL becomes `/login`. Fill the key textbox by its ref
  with `dev-token`, click "Sign in" by its ref; the URL is `/me`. Save the pair.
- **Refusals.** `curl -c jar $O/login` and read `login_csrf` from the form. Then `POST /login` with
  `-H "Cookie: __Host-om_registry_login=<csrf>"`, `--data-urlencode key=…` and
  `--data-urlencode login_csrf=…`: a wrong `login_csrf` or `-H 'Origin: https://evil.example'`
  answers 403, `key=nope` answers 503, and `key=dev-token` with `next=/devices` answers 303 to
  `/devices` with both session cookies.
- **Cover editor.** On `/@acme/vol-bands`, click "Edit artwork". Click the "Choose artwork" text
  with `find text "Choose artwork" click --exact`, then `find text "Night Shift" click --exact`.
  Confirm with an `eval` that the checked radios read `mode=library` and `artwork_id=night`.
  Click "Save cover". The status reads "Cover saved.". Second view:
  `GET /v1/packages/acme/vol-bands/summary` reads `"artwork_url":"/artwork/v1/night-400.webp"`
  and `"artwork_mode":"library"`, and the package page's `img.pk-cover` names `night-400.webp`.
- **Agent listing.** Open `/me/agents/@acme/desk-tutor/edit`, fill "Name" with "Desk Tutor", click
  "Save changes". Second view: the owner's `GET …/desk-tutor/summary` reads
  `"display_name":"Desk Tutor"`.
- **Watch listing.** With a watch pack published (the guide's `@dboon333/weather-kit` or
  [Watch pack page](./watch-pack-and-trading-record.md)'s `@acme/desk`), click its "Edit" in "My
  watches", fill "Description" by its ref, click "Save changes"; the URL is `/me`. Second view:
  `GET /v1/packages/<scope>/<name>/summary` carries the new description.
- **Search my watches.** Fill "Search watches" with `desk`, click "Apply"; the region reads
  "Showing N watches" and lists only the packs whose title or description holds the term
  (`@acme/desk`, `@acme/desk-paid` when the priced desk is published, and `@acme/combo`, whose
  description reads "Composite dip desk"). Its "Edit" links carry the search as
  `return_to`.
- **Sign out.** `$CR browser find role button click --name "Sign out" --exact`; the URL is
  `/signed-out`. Save the pair.

- **SSO.** A lane of its own, against a Bun stub on a free agent port that answers
  `POST /api/v1/internal/marketplace/sso-exchange` from the ticket's first letter (`D` 404, `U`
  500, `N` 200 with no `username`, anything else 200
  `{"userId":"u-alice","username":"alice","email":"alice@example.invalid","internal":false}`).
  Generate a throwaway key in the scratch directory with
  `openssl ecparam -name prime256v1 -genkey | openssl pkcs8 -topk8 -nocrypt > es256.pem`, then
  start the lane with `OM_REGISTRY_SSO=1 OM_REGISTRY_CHART_APP_URL=http://127.0.0.1:<unused port>
  OM_REGISTRY_ORANGE_URL=http://127.0.0.1:<stub port>
  OM_REGISTRY_ORANGE_SERVICE_PRIVATE_KEY="$(cat es256.pem)" OM_REGISTRY_ORANGE_SERVICE_KID=k1
  OM_REGISTRY_SSO_ALLOW_SELF_SIGNED=1 OM_REGISTRY_WEB_TOKENS=on` and a seed token. The boot log
  reads `web login enabled (chart-session SSO via …, exchange …, identity self-signed (dev))`.
  With `curl`: `GET /login?next=/me` (keep the `__Host-om_registry_sso` cookie), then
  `GET /sso?ticket=<A plus 42 characters>` with that cookie (303 to `/me`, session cookie), then
  `/me` with the session cookie (200). In the browser: `goto $O/login?next=/me` (the chart app's
  port refuses the connection, but the cookie is set), then `goto $O/sso?ticket=…`: the tab lands
  on `/me` as "alice". Repeat with a `D` ticket for the refusal page. Delete the key at cleanup.
- **Web tokens.** `POST /v1/auth/exchange` with
  `{"ticket":"<A…>","verifier":"<43 characters>"}`, then `GET /v1/me/packages` with
  `authorization: Bearer <token>`, `DELETE /v1/auth/token` with it, and the same read again.

## Gotchas

- Chromium keeps the `Secure`, `__Host-` session cookie on `http://127.0.0.1`. For `curl`, send the
  cookie by hand with `-H 'Cookie: …'`; do not count on a cookie jar over http.
- Cookies are kept per host, not per port. Two signed-in lanes on 127.0.0.1 share one cookie name,
  so give each lane its own browser session (`AGENT_BROWSER_SESSION`).
- With the community on, the header's "Sign out" sits in a closed menu. Click
  `details.ui-menu > summary` (named "Open account menu") first; the menu's summary is not in
  `snapshot -i`.
- Opening `/login` while signed in skips the form and goes to `next`. Sign out first to change
  accounts.
- The key door turns itself off when `OM_REGISTRY_SSO` is set, and refuses to boot under
  `NODE_ENV=production`.
- Signed in, the header also shows "Devices" when the share origin is https
  ([Devices](./devices.md)).
- Aside's REPL `fetch()` does not share the tab's cookies: start the SSO sign-in by navigating the
  tab to `/login`, not with `fetch`, or `/sso` answers "This sign-in did not start in this
  browser".
