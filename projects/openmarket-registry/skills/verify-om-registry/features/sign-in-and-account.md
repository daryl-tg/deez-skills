# Sign-in and the account page

A person signs in to the registry with their OpenMarket account: "Sign in" goes to the chart app,
which sends the browser back with a one-use ticket. They land on their account page, and from there
reach what they own: their watches and agents, the cover editor for a package's artwork, and the
listing editors. Signing out ends the browser session and shows a signed-out page. SSO is the only
way in: the key door at `/login` was deleted in `34ba4c34`, and a box without SSO has no sign-in.

Re-driven 2026-12-28 on openmarket-registry `0547318a` (three commits since `579e9af6`; fresh
detached worktree, Bun 1.3.14; HTTP only, because Aside reported a newer CLI; the 2026-12-27 lanes):
the same scope again. Without SSO, `/login` and `/me` now answer a browser with an HTML 404 page.
Re-driven 2026-12-27 on openmarket-registry `579e9af6` (the same tree as 2026-12-26; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside reported a newer CLI; lanes 18170 and 18166, and lane
18104 with `OM_REGISTRY_GRANT_REVOKE_SWEEP_MS=2000`; lane 18172 for the cover): proved for the first
time, the revoke sweep's retry, `sign-out-edges`, `safe-next`, the exchange's own limit, a cover's
caching and limits, and where a terms acceptance says it came from.
Re-driven 2026-12-26 on openmarket-registry `579e9af6` (one commit since `364d63cd`; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside could not connect and also reported a newer CLI;
lanes 18102 and 18166): proved for the first time, that `/sso` shares the sign-in limit, and the
token delete with no bearer.
Re-driven 2026-12-24 on openmarket-registry `3c5d19fc` (the same tree as 2026-12-23; fresh detached
worktree, Bun 1.3.14; because Aside could not connect to its browser, the browser steps ran on
`agent-browser`; lane 18104): the follows grant's renewal, outage and end of session again, and for
the first time the session-ended notice as a rendered page. Not driven: the revoke sweep's retry and
a session minted before the grant was switched on.
Re-driven 2026-12-18 on openmarket-registry `106a0dfb` (fresh detached worktree, Bun 1.3.14; the
2026-12-17 lanes again with `OM_REGISTRY_RANK_KEY`, HTTP, and Aside's REPL for the browser steps;
lanes 18172, 18176 and 18180): proved in a browser for the first time (Aside), the cover editor's
Shuffle (four presses, four library covers, the preview following each) and Upload end to end (a
256x256 PNG with the alt "A blue square" saved to `…/artwork?saved=1`, second view over HTTP
`GET …/artwork` reading `"mode":"upload"`), and the header's `account-menu` signed in. Also driven:
`/me`'s sort options (Newest, Oldest, Name) and `/me?sort=installs` answering 200 with Newest
selected. Not driven: the `/me` profile line "N packages" and the agents table's columns (Agent,
Type, Version), both from source after `805cf4a2`.
Re-driven 2026-12-17 on openmarket-registry `25a32e59` (the same product tree as 2026-12-16; fresh
detached worktree, Bun 1.3.14; HTTP only, because Aside still reported a newer CLI,
2.26.1215.1717 over the installed 1.26.1126.1735; lanes 18172 and 18180): proved for the
first time, `login-limit`, `cover-by-bearer` and the `OM_REGISTRY_API_ORIGINS` list.
Re-driven 2026-12-15 on openmarket-registry `7ddf6303` (two commits since `4da4467b`, among them
!359; fresh detached worktree, Bun 1.3.14; HTTP only, because Aside still reported a newer CLI,
2.26.1213.1715 over the installed 1.26.1126.1735; lane 18172 with the community off against the
orange stub on 18174, lane 18176 with it on against the stub on 18178): the 2026-12-12 scope again,
plus `/me` as the profile shell on both lanes (`h1.pf-name`, the Manage tab current, "My
watches", "My agents", and the Account section with "Signed in as", "Account ID" and Sign out) and
the community header's account menu. `account-page` below was corrected: "Your profile", "View
public profile", the "Account details" disclosure and "Manage what you share." are gone.
Re-driven 2026-12-12 on openmarket-registry `4da4467b` (one CI-only commit since `fc9fa4bf`; `src/`
unchanged; fresh detached worktree, Bun 1.3.14; HTTP only, with Bun `fetch` scripts, because Aside
still reported a newer CLI, 2.26.1210.2014 over the installed 1.26.1126.1735; lane 18160 against the
orange stub on 18162; lane 18168 for web tokens): SSO to `/me`, the four refusal pages, `POST
/login` 404, the cover editor's library pick, sign-out by the `/logout` form. Web tokens with
`OM_REGISTRY_WEB_TOKEN_TTL_SEC=600`: the exchange (`"expires_in":600`), a bearer read of
`/v1/me/packages`, the 400, the 401 `exchange_denied`, the 503 `exchange_unavailable`, the CORS
preflight from the chart origin, the revoke's 204 and the revoked token's 503.
Re-driven 2026-12-11 on openmarket-registry `fc9fa4bf` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts, because Aside still reported a newer CLI; lane 18160 against an
orange stub on 18162): SSO to `/me`, the `D`, `G`, `M` and `U` refusals, the deleted key door's 404,
the cover editor's post with `artwork_mode` read back, and sign-out (303 to `/signed-out`). The
account page still has no "Guide" link. Not re-driven: web tokens, the follows grant and the listing
editors.
Re-driven 2026-12-10 on openmarket-registry `f87db906` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts; no browser, since Aside still reported a newer CLI). Lane 18160
against the orange stub: `/login` 303 to the chart app, `/sso` 303 to `/me` with a session, `/me`
("Your profile", "My watches"), the refusals for orange 404, 410 and 409 (403) and 500 (503), `POST
/login` 404, the cover editor's library pick (303 to `?saved=1`, the summary naming
`night-400.webp`), both listing editors' pages (not saved), `/me?q=desk`, the sign-out's 403 on a
wrong `csrf` and 303 to `/signed-out`.
Re-driven 2026-12-09 on openmarket-registry `caeca839` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts that send cookies by hand; lanes 18160, 18164, 18168 and 18172
against an orange stub on 18170). No browser was driven: Aside reported a newer CLI and the update
is the operator's call, so nothing below was checked as a rendered page this run. Proved for the
first time: the key door is gone (`key-door-removed`: `OM_REGISTRY_KEY_LOGIN=1` is ignored, `POST
/login` answers 404, a stale key cookie is cleared, and a lane without SSO answers 404 for `/login`
and `/me`), the fifth refusal page (an orange 409, "started in another tab or window") and the
follows grant (`follows-grant`: its boot lines, the boot refusal beside web tokens, the 503 for an
exchange with no grant, a renewal, the dead grant's "Your sign-in ended." and the revoke on
sign-out). Re-driven: `/login` to the chart app and `/sso` to `/me` with the cookies' attributes,
the five refusal pages, the account page for a plain and an internal session, "Search watches"
("Showing 5 watches", `return_to` on each Edit), both listing editors and the cover editor's
library pick by form post, sign-out to `/signed-out`, and web tokens (exchange, the 400, 401 and
503, a bearer read, the CORS preflight, revoke and the revoked token's 503).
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

- `key-door-removed`: there is no key form. `OM_REGISTRY_KEY_LOGIN=1` is ignored (the lane boots and
  logs no `key sign-in door` line), `POST /login` answers the JSON 404 `not_found`, and a browser
  that still holds `__Host-om_registry_key` gets it cleared (`Max-Age=0`) on its next sign-in.
  Without `OM_REGISTRY_SSO` the header shows no "Sign in", and `/login` and `/me` answer 404, "Page
  not found" to a browser.
- `sso-sign-in`: with `OM_REGISTRY_SSO=1` (and its all-or-none config, which now includes
  `OM_REGISTRY_PUBLIC_URL`; the wrapper sets it), the header shows "Sign in". `/login?next=/me`
  answers 303 to `<chart app>/registry-sso?challenge=<43 chars>&registry=<the registry's origin>`
  and sets `__Host-om_registry_sso` (`HttpOnly; Secure; SameSite=Lax; Max-Age=600`). The chart app
  sends the browser back to `/sso?ticket=<43 chars>`; the registry posts `{ticket, verifier}` to
  orange's `POST /api/v1/internal/marketplace/sso-exchange` (with `X-Service-Token`), and on 200
  `{"userId","username",…}` answers 303 to `next` (default `/me`), sets
  `__Host-om_registry_session` (`HttpOnly; Secure; SameSite=Lax`, 30 days) and clears the
  transaction cookie. `/login` with a live session answers 302 to `next`; anonymous, `/me` answers
  302 to `/login` (`handleLogin`, `handleSso` in `src/server.ts`; `src/sso-login.ts`). The boot log
  reads `web login enabled (chart-session SSO via <chart app>, exchange <orange>, identity
  self-signed (dev))`.
- `sso-refused`: every refusal is a "Sign-in did not complete" page with "Try again" and "Back to
  the registry": a ticket that is not 43 characters answers 400 "This sign-in link is not valid."
  without calling orange; an orange 404 or 410 answers 403 "This sign-in link expired or was
  already used."; an orange 409 answers 403 "This sign-in was started in another tab or window;
  start again."; an orange 500 answers 503 "The sign-in service is temporarily unavailable; try
  again in a moment."; a good ticket with no `__Host-om_registry_sso` cookie answers 400 "This
  sign-in did not start in this browser, or it took longer than ten minutes."
- `safe-next`: a `next` that leaves the site (`//evil.example`, or one with a backslash) is dropped,
  and the person lands on `/me`.
- `login-limit`: after 60 sign-in starts from one address, `/login` answers 429 "Too many sign-in
  attempts" ("The registry is rate-limiting sign-ins right now; try again in a minute.") with
  `retry-after: 60`; another address still gets its redirect. Coming back from the chart app counts
  against the same 60: `/sso` then answers 429 "Sign-in did not complete" ("The registry is
  rate-limiting sign-ins right now; wait a minute, then start again."). From source, all addresses
  together share a ceiling of 600.
- `follows-grant`: with `OM_REGISTRY_SSO_FOLLOWS_GRANT` on (`1`, `true` or `on`) and its three
  companions (`OM_REGISTRY_SESSION_TOKEN_KEY`, a base64 key of 32 bytes;
  `OM_REGISTRY_SESSION_TOKEN_KEY_ID`; `OM_REGISTRY_FOLLOWS_AUTH_URL`), each SSO session holds a
  follow-only token that never reaches the browser. The exchange must answer
  `"follows":{"accessToken","accessExpiresAt","refreshToken","refreshExpiresAt"}`; an exchange
  without it answers the 503 refusal page and sets no session. The registry sends the access token
  as the bearer on the person's own people-graph calls ([Community](./community.md) `follow`),
  renews it with `POST <auth URL>/api/v2/chat-voucher/follows/renew` (`{"refreshToken"}`,
  `X-Service-Token`) when the graph answers 401, and revokes it with `…/follows/revoke` on sign-out
  (a second or two after the answer). A renewal the auth service refuses (401) ends the session: 303
  to `<next>?notice=session-ended`, the session cookie cleared, and the page reads "Your sign-in
  ended. Sign in again.". A renewal that gets no answer shows a 503 page, "Temporarily unavailable",
  "The sign-in service did not answer. Try again in a moment.", and keeps the session. The boot log
  reads `follows grant ENABLED (each SSO session holds a follow-only token, renewed at <auth URL> as
  the SSO service identity, sealed under kid <id>.<hash>)` and `grant revoke sweep on (every
  <OM_REGISTRY_GRANT_REVOKE_SWEEP_MS, default 60000>ms: follows grants whose revoke did not go
  through)`. The grant refuses to boot beside web tokens: `OM_REGISTRY_SSO_FOLLOWS_GRANT=1 refuses
  OM_REGISTRY_WEB_TOKENS=on: a web token is a bearer the browser holds, and the grant registry keeps
  every credential server-side` (`src/follows-grant.ts`). While the auth service does not answer a
  revoke, sign-out still answers 303 and the log reads `follows grant revoke left pending: Error`;
  the sweep tries again (`grant revoke sweep revoked 0 follows families, 1 left pending`) until it
  lands (`revoked 1 follows family, 0 left pending`).
- `account-page`: `/me` is the profile shell with the tab Manage current: `h1.pf-name` with the
  username (or the account id when the session has none), the handle, "N packages" with no
  install count (`factsHtml` in `src/community/people/profile-shell.ts`, from source), "Share
  profile", then "My watches" (`h2#my-watches`: searchbox "Search watches", "Apply", comboboxes
  for visibility and sort, "Showing N watches", and per pack "Edit" and "View →"). The sort offers
  Newest, Oldest and Name, with no "Most installs"; `watch_sort` takes only `oldest` or `name`, so
  any other value reads Newest (`/me?sort=installs` answers 200 with Newest selected). Then "My
  agents" (`h2#my-agents`, "Edit how each agent is listed without publishing a new version.", a
  table Agent, Type, Version with "Edit" and "View" per agent, from source), `#selling` only when it
  has content, and "Account" (`h2#account`: "Signed in as <username>", "Account ID <id>" and a
  "Sign out" button). Only an internal session (the exchange answered `"internal":true`)
  also gets "YOUR PACKAGES" with each package's `om install` line and "(used by om access grant)"
  beside the account id. Anonymous, `/me` answers 302 to `/login`.
- `cover-editor`: an owner's package page shows the link "Edit" (`a.pk-edit-artwork`,
  `aria-label="Edit artwork"`), which opens `/@scope/name/artwork`: h1 "Cover artwork", radios
  "Automatic", "Choose artwork" and "Upload", "Shuffle", "Cancel" and "Save cover". "Choose
  artwork" shows h2 "The artwork collection" with a radio per artwork ("Night Shift", "Glass
  Whale", …). Saving (`mode=library`, `artwork_id=<id>` and `csrf`) answers 303 to
  `…/artwork?saved=1` with the status "Cover saved."; anonymous, the editor answers 302 to
  `/login?next=…`. "Shuffle" picks another library cover on each press (from night, four presses
  gave pixel-pasture, bubble-ramen, lantern-fox and pancake-planet) and the preview follows.
  "Upload" shows "PNG, JPG or WebP, up to 5 MB. Square images work best.", the button "Choose an
  image", "Image description (optional)", the status "Choose an image to upload." and "Save cover"
  disabled until a file is chosen. Saving an image lands on `…/artwork?saved=1` with "Cover
  saved. Choose a replacement image to change it.", and `GET /v1/packages/:scope/:name/artwork`
  then reads
  `{"mode":"upload","image_url":"/v1/packages/<scope>/<name>/artwork/image?size=thumb&v=…","alt":"…",…}`.
- `cover-by-bearer`: `PUT /v1/packages/:scope/:name/artwork` under the owner's bearer takes
  `{"mode":"library","artwork_id":"night","alt":"…"}` or `{"mode":"automatic"}` as JSON, or the raw
  bytes of a PNG, JPEG or WebP with that `content-type` and `?alt=…`; it answers the same view as
  `GET …/artwork` (`mode`, `image_url`, `alt`, `updated_at`). A multipart form or another type
  answers 415 `unsupported_artwork`, an unknown artwork or bytes that are not an image 422
  `invalid_artwork`, more than 5 MB 413 `artwork_too_large`, and another account or a service key
  403 `owner_only` (`putArtwork` in `src/server/routes/artwork.ts`). An `alt` over 300 characters
  answers 422 `invalid_artwork` ("Describe the image in up to 300 characters."), and so does an
  image over 16 megapixels.
- `cover-reads`: `GET /v1/packages/:scope/:name/artwork/image` serves the cover in full, or smaller
  with `?size=thumb`, `card` or `row`; any other size serves it in full. With the `v` that
  `image_url` names it is `public, max-age=31536000, immutable`; without one it is `private,
  no-cache` with an `ETag`, and `If-None-Match` answers 304. `?owner_preview=1` answers 401 to a
  signed-out reader.
- `terms-via`: `POST /v1/me/terms` may say where the person accepted in `"via"`: `cli`, `web` or
  `agent`; another word answers 400, and a service key 403.
- `agent-listing-editor`: `/me/agents/@scope/name/edit` shows h1 "Edit listing" with "Name",
  "Tagline", "Tags", "What it does", "Save changes" and a "How the card looks now" preview. Saving
  (a POST of `csrf`, `display_name`, `keywords`, `description` and `jobs`) returns to `/me`.
- `watch-listing-editor`: a watch's "Edit" in "My watches" opens
  `/me/watches/<scope>/<name>/edit?return_to=%2Fme`: h1 "Edit listing", a link to the package, the
  textboxes "Title" and "Description", "Edit cover", "Cancel" and "Save changes". Saving (a POST of
  `csrf`, `return_to`, `display_name` and `description`) returns to the `return_to` page (`/me`,
  or the searched `/me?watch_q=…` when the Edit came from a search), and the package summary
  carries the new description.
- `my-watches-search`: "Search watches" and "Apply" land on
  `/me?watch_q=<term>&watch_visibility=all&watch_sort=newest`, list only the packs whose title or
  description holds the term (`src/server/routes/commerce.ts`), and add a "Clear" link.
- `account-menu`: with the community on, the header's account menu, signed in as a person with no
  scope ("victor"), reads "victor View profile", Saved, Following, Your watches, Your agents, the
  Theme group (Auto, Light, Dark), Account and Sign out.
- `sign-out`: "Sign out" posts `/logout` with the session's CSRF (a wrong one answers 403) and
  lands on `/signed-out` (303): h1 "Signed out", "Your registry session on this browser has
  ended.", links "Sign in again" and "Browse packages". The old session's `/me` then answers 302
  to `/login`.
- `sign-out-edges`: `POST /logout` with no session answers 303 to `/`, and `/signed-out` opened
  while signed in goes to `/me`.
- `web-tokens`: with `OM_REGISTRY_WEB_TOKENS=on` and SSO, `POST /v1/auth/exchange` with
  `{"ticket","verifier"}` (43 base64url characters each) answers
  `{"token","expires_in":3600,"account":{"id","username","internal"}}` (`expires_in` follows
  `OM_REGISTRY_WEB_TOKEN_TTL_SEC`: 600 on a lane that sets it to 600); the token is a bearer for
  `GET /v1/me/packages`. A malformed body answers 400 `{"error":"invalid_request"}`, an orange
  answer with no `username` 401 `{"error":"exchange_denied"}`, an orange 500 503
  `{"error":"exchange_unavailable"}`. `DELETE /v1/auth/token` with no bearer answers 401
  `unauthorized`; with the bearer it answers 204, and the revoked token then answers 503
  `verifier_not_configured` on a seed-token lane, like any unknown bearer
  (`src/server/routes/web-tokens.ts`). The boot log reads `web tokens ENABLED (POST
  /v1/auth/exchange, ttl 3600s, bearer CORS for <chart app>)`. A preflight `OPTIONS /v1/me/packages`
  from the chart app's origin with `access-control-request-headers: authorization` answers 204 with
  `access-control-allow-origin` set to that origin and `authorization` among the allowed headers,
  and a bearer read from that origin carries the same `access-control-allow-origin`. From another
  origin the preflight answers 204 with `access-control-allow-origin: *`. `OM_REGISTRY_API_ORIGINS`
  replaces the chart app's origin with its own list; a listed origin is echoed only on the preflight
  and on a read that carries a bearer, and every other read, and every page, answers `*`. A web
  token's publishing name is judged on the account's current username ([Publish a
  package](./publish-a-package.md) `current-username`). The exchange has a limit of its own: after
  about 300 posts at once from one address it answers 429 `{"error":"rate_limited"}` with
  `retry-after: 1`.

## How to get to it (user POV)

- Select "Sign in" in the header. The chart app signs the person in with their OpenMarket account
  and sends them back to the registry.
- On the account page, select "Edit" beside a watch or an agent. On a package they own, select
  "Edit" on the cover.
- Open the header's account menu and select "Sign out", or use "Sign out" in the Account section
  of `/me`.

## Driving it with control-om-registry

Preconditions:

- A Bun stub on a free agent port that answers `POST /api/v1/internal/marketplace/sso-exchange`
  from the ticket's first letter (`D` 404, `G` 410, `M` 409, `U` 500, `N` 200 with no `username`,
  `I` 200 with `"internal":true`, anything else 200
  `{"userId":"u-alice","username":"alice","email":"alice@example.invalid","internal":false}`). Give
  one letter the `userId` of a seed token's account (`acct-dev`): that web session is then the same
  account as the bearer and owns what the bearer published.
- A throwaway key in the scratch directory:
  `openssl ecparam -name prime256v1 -genkey | openssl pkcs8 -topk8 -nocrypt > es256.pem`. Delete it
  at cleanup.
- A lane started with `OM_REGISTRY_SSO=1
  OM_REGISTRY_CHART_APP_URL=http://127.0.0.1:<unused port>/chart
  OM_REGISTRY_ORANGE_URL=http://127.0.0.1:<stub port>
  OM_REGISTRY_ORANGE_SERVICE_PRIVATE_KEY="$(cat es256.pem)" OM_REGISTRY_ORANGE_SERVICE_KID=k1
  OM_REGISTRY_SSO_ALLOW_SELF_SIGNED=1 REGISTRY_WRUN_KINDS=on
  OM_REGISTRY_RANK_KEY="$(openssl rand -base64 32)"` and both seed tokens. Add
  `OM_REGISTRY_WEB_TOKENS=on` for web tokens, or the four grant names for `follows-grant`, never
  both.
- `@acme/vol-bands` published with `dev-token` ([Publish a package](./publish-a-package.md)); for
  the editors, the agent-plugin and a watch pack too.
- `$CR doctor` passes.

- **Sign in.** With `curl`: `GET /login?next=/me` (303 to the chart app; keep the
  `__Host-om_registry_sso` cookie), then `GET /sso?ticket=<a letter plus 42 characters>` with that
  cookie (303 to `/me`, session cookie), then `/me` with the session cookie (200). In a browser:
  `goto $O/login?next=/me` (the chart app's port refuses the connection, but the cookie is set),
  then `goto $O/sso?ticket=…`: the tab lands on `/me` as "alice". Save the pair.
- **Refusals.** Repeat `/sso` with a 10-character ticket, with `D`, `G`, `M` and `U` tickets, and
  with a good ticket and no cookie; read the status and the sentence of each page. `curl -X POST
  $O/login -d key=dev-token` answers 404.
- **Follows grant.** On a community lane with the four grant names, let the stub mint a grant per
  exchange and register its access token with the people relay
  ([Community](./community.md)). Read the two boot lines. Sign in with a letter whose exchange
  carries no `follows`: the 503 refusal page. Make the relay forget the access token, follow
  someone: the stub's log shows one `follows/renew` and the follow lands. Stop the stub's renew
  answer and follow again: the 503 page. Make renew answer 401: 303 with `notice=session-ended`
  and the session cookie cleared. Sign out with another session: the log shows `follows/revoke`
  with that session's refresh token. Start a lane with the grant and `OM_REGISTRY_WEB_TOKENS=on`:
  it exits with the refusal line.
- **Cover editor.** On `/@acme/vol-bands`, click the cover's "Edit". Click the "Choose artwork"
  text, then "Night Shift". Confirm that the checked radios read `mode=library` and
  `artwork_id=night`. Click "Save cover". The status reads "Cover saved.". Second view:
  `GET /v1/packages/acme/vol-bands/summary` reads `"artwork_url":"/artwork/v1/night-400.webp"`
  and `"artwork_mode":"library"`, and the package page's `img.pk-cover` names `night-400.webp`.
  Over HTTP, post the editor's form (`csrf`, `mode=library`, `artwork_id=night`) with the session
  cookie, `Origin: $O` and `sec-fetch-site: same-origin`.
- **Shuffle and Upload.** On the editor, press "Shuffle" four times and read the chosen artwork
  after each press: four different library covers, and the preview's image follows. Pick "Upload":
  "Save cover" is disabled. In Aside's REPL set a 256x256 PNG on the file input, fill "Image
  description (optional)" with "A blue square" and click "Save cover": the URL is
  `…/artwork?saved=1` and the page reads "Cover saved. Choose a replacement image to change it.".
  Second view: `GET /v1/packages/acme/vol-bands/artwork` reads `"mode":"upload"`, an `image_url`
  under `…/artwork/image?size=thumb` and `"alt":"A blue square"`.
- **Account menu.** On a community lane, signed in, open the header's account menu and read its
  items (`account-menu`).
- **Sort my watches.** Read the sort combobox's options on `/me`, then open `/me?sort=installs`:
  200, Newest selected.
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
- **Sign out.** Click the button "Sign out"; the URL is `/signed-out`. Save the pair.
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
- Opening `/login` while signed in skips the chart app and goes to `next` (302). Sign out first to
  change accounts.
- A form post needs the page's `csrf`, the session cookie, `Origin` equal to the lane's origin and
  `sec-fetch-site: same-origin`; without them the answer is 403.
- The header shows "Devices" only to an internal session, and the account page's own header shows
  neither "Guide" nor "Devices" ([Devices](./devices.md)).
- A seed-token lane has no real follows token. The stub must register each minted access token
  with the people relay, or every follow answers 401 and the session ends at the first renewal.
- Aside's REPL `fetch()` does not share the tab's cookies: start the SSO sign-in by navigating the
  tab to `/login`, not with `fetch`, or `/sso` answers "This sign-in did not start in this
  browser".
- To hold a revoke, let the stub answer `…/follows/revoke` with an error behind a switch, sign out,
  wait for two sweeps, then clear the switch. `OM_REGISTRY_GRANT_REVOKE_SWEEP_MS=2000` keeps the
  wait short.
