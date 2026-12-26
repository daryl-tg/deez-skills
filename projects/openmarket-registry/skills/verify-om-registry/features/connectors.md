# Discord and Whop connectors

An Indicator's owner connects a Discord server and maps its roles to their private packages.
Each sync grants access to the members who hold a mapped role and have linked their OpenMarket
account, and takes it away when they lose the role or the server is disconnected. Whop connects
through a company API key instead. On a lane, fixture files stand in for both vendors.

Re-driven 2026-12-27 on openmarket-registry `579e9af6` (the same tree as 2026-12-26; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside reported a newer CLI; lane 18192 with a Whop stand-in
on 18119 for its API and its OAuth): proved for the first time, `whop-company`, `whop-webhook`,
`whop-member` and `sync-times`. Not driven: the real Whop, and a live Discord.
Re-driven 2026-12-26 on openmarket-registry `579e9af6` (one commit since `364d63cd`; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside could not connect and also reported a newer CLI; lane
18180 with the fixtures and 18112 and 18170 for the Whop boots): proved for the first time,
`member-claim`. The Whop check's three boot lines passed again, the 500 case included.
Re-driven 2026-12-24 on openmarket-registry `3c5d19fc` (the same tree as 2026-12-23; fresh detached
worktree, Bun 1.3.14; HTTP; lane 18180 as C with the fixtures, and 18192 for the Whop boots): proved
for the first time, `sources-by-connection`. The Whop boot check's three answers and both sign-in
failures passed again. Not driven: Whop company keys, members and webhooks.
Re-driven 2026-12-17 on openmarket-registry `25a32e59` (the same product tree as 2026-12-16; fresh
detached worktree, Bun 1.3.14; HTTP only, because Aside still reported a newer CLI,
2.26.1215.1717 over the installed 1.26.1126.1735; lane 18180 with the 2026-12-11 scope again): for
the first time, another account's read of a connection.
Re-driven 2026-12-12 on openmarket-registry `4da4467b` (one CI-only commit since `fc9fa4bf`; `src/`
unchanged; fresh detached worktree, Bun 1.3.14; HTTP only, with Bun `fetch` scripts, because Aside
still reported a newer CLI, 2.26.1210.2014 over the installed 1.26.1126.1735; lane 18168 with the
fixtures): the Discord install, the spent callback's `state_invalid`, the confirm, the mapping, the
sync's 202 and the holder's read with `"via":"discord"`.
Re-driven 2026-12-11 on openmarket-registry `fc9fa4bf` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts, because Aside still reported a newer CLI; lane 18168 with the
fixtures): start, the callback's 302 with a ticket and its replayed `state_invalid`, the confirm
(`active`), the list, the 403 before the sync, the mapping, the sync's 202, the holder's 200 after
it and `"via":"discord"` on the access read. Not re-driven: the Whop boot check.
Re-driven 2026-12-09 on openmarket-registry `caeca839` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts and no browser, because Aside reported a newer CLI and the update is
the operator's call; lane 18160 with the fixtures, lane 18172 against a Whop stub on 18174): the
Discord install, the spent callback's `error=state_invalid`, the confirm's account check (403, then
410), the confirm, the mapping, the sync, the linked holder's read, `…/sources`, the access row
`via` discord, the Whop start's 400 and the disconnect; the Whop boot check's three lines over three
boots with one `POST /token` each and the secret absent from the log, and both sign-in failure
lines.
Re-driven 2026-12-08 on openmarket-registry `3859a2f2` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lanes 18160 and 18172): the Discord fixture's install (the callback's ticket, then
`state_invalid`), confirm, the list, map and sync (403 then 200), `…/access` with `"via":"discord"`,
`…/sources` with `"discord":1`, disconnect (403 again), the Whop start's 503 on the fixture lane;
the Whop boot check's three lines over three boots and both sign-in failure lines against a local
Whop stub, with the secret absent from the log.
Re-driven 2026-12-07 on openmarket-registry `52176278` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lanes 18130 and 18144): the Discord fixture's install (the callback's ticket, then
`error=state_invalid`), confirm, map, sync (403, then 200 `via:"discord"` and `"discord":1` in
`…/sources`), disconnect (204, then 403), the Whop start refusal, the Whop boot check's three lines
over three boots against a local stub and both sign-in failure lines, with the client secret absent
from the lane log.
Re-driven 2026-12-06 on openmarket-registry `5c7fcfd1` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lane 18130 with the connector fixtures, lane 18144 against a Whop stub on 18142):
a Discord install through the fixture callback and its spent state (`error=state_invalid`), the
ticket confirm ("Nightly Traders", `"state":"active"`), the connection list and read, a role mapped
to a private Indicator, a sync that granted the linked member (`"via":"discord"`, `…/sources`
counting `"discord":1`), the disconnect that took the access away, the Whop start refusal (400); the
Whop boot check's REFUSED, ok and not-checked lines over three boots, and both sign-in failure lines
on the 401 stub, with the secret absent from the log. The rest of the scope below was last driven on
the date it names.
Last verified 2026-12-04 on openmarket-registry `9dddc92b` (fresh detached worktree, Bun 1.3.14,
lane 18120 with the seed tokens, Indicators and the connector fixtures among its other envs; lane
18130 with a live Whop app against a local stub on 18128). Scope: a Discord install through the
fixture callback, the ticket confirm ("Nightly Traders", `"state":"active"`), the connection list,
a role mapped to a private Indicator, a sync that granted the linked member (`"via":"discord"`),
the disconnect that took the access away, no boot-check line on the fixtures lane, the Whop
credentials check's three boot lines (refused, ok, not checked), and a member sign-in that names
Whop's refusal of the code exchange and of the callback. Limitations: the callback's one-use state,
the account check on confirm, `"removable":false` and the Whop start refusal were last driven
2026-12-03, and the package's sources count 2026-12-02; the Discord bot token check (its API base
is fixed to discord.com), the Whop company key, member confirm and webhook routes, the sharing
pages in the chart app, a broken or down server and the nightly reconcile
were not driven.

## Sub-features

- `connections-list`: `GET /v1/me/connections` answers `{"connections":[…]}`; with the flag off,
  from source, the routes answer 404 `connectors_off`. An id the caller does not own answers 404
  `unknown_connection` ("no such connection").
- `discord-install`: `POST /v1/me/connections/discord/start` answers `{"authorize_url"}`. In fixture
  mode that URL is the registry's own `/v1/connectors/discord/install/callback?state&code=fixture&external_id`,
  which answers 302 to the chart app with `?sharing=discord&ticket=…`; the same callback again
  answers 302 with `error=state_invalid`. `POST /v1/me/connectors/discord/install/confirm` with
  `{"ticket"}` from the starting account answers the connection (`"state":"active"`, the server's
  name, `members`); another account answers 403 `account_mismatch`, and the ticket is then spent
  (410 `ticket_invalid`).
- `connection-read`: `GET /v1/me/connections/:id` adds the server's `refs` (roles with holders and
  linked counts) and `links`.
- `mappings-and-sync`: `PUT /v1/me/connections/:id/mappings` with
  `{"mappings":[{"ref":"<role>","packages":["@scope/name"]}]}` answers the connection with the
  mapping; `POST …/sync` answers 202 `{"queued":true}`. After the sync the linked holder reads the
  private package (403 before, 200 after), the connection shows `last_sync_ok_at` and
  `"members":{"holders":1,"linked":1}`, `GET /v1/packages/:scope/:name/sources` counts
  `"discord":1`, and `GET …/access`
  lists the person with `"via":"discord"` and `"removable":false`.
- `sources-by-connection`: `PUT /v1/packages/:scope/:name/sources/:connectionId` with
  `{"refs":["<role>"]}` sets which roles or plans of one connection open the package, from the
  package's side; after the sync the linked holder may run it and `…/sources` counts one. `DELETE
  …/sources` detaches them all (204, and 204 again), and the holder reads 403. Another account
  answers 403, an unknown connection 404 `unknown_connection`, and missing refs, an unknown role or
  more than 250 refs 400.
- `member-claim`: `links` in the connection read holds one URL per package, `<chart
  app>/?indicator=<name>&via=<code>`, to post in the server. A member who opens it signed in claims
  with `POST /v1/packages/:scope/:name/connections/claim` and `{"via":"<code>"}`: 200
  `{"has_access":true,"vendor":"discord","ref_names":["VIP"]}`. An unknown code answers 404 and a
  missing one 400. Not driven: a person who has not linked their Discord account.
- `disconnect`: `DELETE /v1/me/connections/:id` answers 204; the member's access ends (403) and the
  list is empty.
- `whop-start`: `POST /v1/me/connections/whop/start` answers 400 `whop_uses_company_key` ("Whop
  connects with a company API key: POST /v1/me/connectors/whop/company").
- `whop-credentials-check`: with live connectors and a Whop app set, boot sends the code
  exchange's own request once with a made-up code, after the `sharing connectors ENABLED (… whop
  live …)` line, and logs one of `registry: whop app credentials REFUSED: invalid_client
  (client_secret is invalid)` (Whop answered 401 `invalid_client`), `registry: whop app
  credentials ok (invalid_grant)` (400 `invalid_grant`) or `registry: whop app credentials not
  checked: Whop answered 500` (anything else, or no answer). It never fails the boot, and the
  secret is in no log line.
- `whop-sign-in-failure`: `POST /v1/me/connectors/whop/member/start` answers `authorize_url` at
  the Whop OAuth base. A callback with that `state` and a `code` whose exchange Whop refuses logs
  `registry: whop member sign-in failed: POST /oauth/token: Whop refused with 401 (invalid_client:
  client_secret is invalid)`; one with `error=access_denied&error_description=nope` logs
  `registry: whop member sign-in refused: access_denied (nope)`. Both answer 302 to the chart app
  with `?error=whop_link_failed`.
- `discord-token-check`: from source (`logBotToken` in `src/connectors/discord/index.ts`), boot
  with a live Discord app reads `GET /users/@me` with the bot token and logs `registry: discord bot
  token ok (bot <id>)`, `… REFUSED: 401 (<message>)`, `… REFUSED: wrong_bot (token is bot <id>,
  configured app is <client id>)` or `… not checked: <reason>`. Live verification pending: the
  Discord base is fixed to `https://discord.com/api/v10`, and a live Discord app also needs the
  orange service key env.
- `whop-company`: `POST /v1/me/connectors/whop/company` with `{"api_key"}` reads the company with
  that key and answers a ticket; `POST …/install/confirm` with it answers the connection, and the
  sharing hub lists the company ("Nightly Co"). The registry then registers a webhook at Whop for
  the four membership events. The key is in no answer. A key Whop refuses answers 400
  `whop_key_invalid` ("Whop does not accept this API key"), and one that lacks a right 400
  `whop_key_permissions` with `"issues":["plan:basic:read"]`.
- `whop-webhook`: a delivery Whop signed with the webhook's secret answers 200 `{"received":true}`,
  and the same delivery again says it is a duplicate. A bad signature, or one more than five minutes
  old, answers 401, and a body over 512 KiB 413.
- `whop-member`: a member's `…/whop/member/start` gives the Whop sign-in address, with a random
  `nonce` that Whop requires. The callback answers 302 to the chart app with `?whop_ticket=…`, and
  the confirm with that ticket answers `{"linked":true}`. The ticket is good once: used again it
  answers 410 `ticket_invalid`. Another account's confirm answers 403 `account_mismatch` and spends
  it, so the member's own confirm then reads 410 too.
- `sync-times`: `GET /v1/me/sharing` shows how often connections sync, `sync_minutes`
  (`OM_REGISTRY_CONNECTOR_SYNC_INTERVAL_MS`: 120000 reads 2) and `reconcile_hour_utc`
  (`OM_REGISTRY_CONNECTOR_RECONCILE_HOUR_UTC`).

## How to get to it (user POV)

- In the chart app's sharing settings, the owner selects Discord, picks a server, and maps roles to
  Indicators. Members link their OpenMarket account through the vendor.

## Driving it with control-om-registry

Preconditions:

- Two fixture files in a scratch directory. `discord.json`:
  `{"links":{"u-200":{"account_id":"acct-other","username":"other"}},"servers":[{"external_id":"srv-1","name":"Nightly Traders","icon_url":null,"member_count":2,"refs":[{"id":"role-vip","name":"VIP","color":"#ff8800","price":null}],"members":[{"vendor_user_id":"u-200","label":"other#0001","refs":[{"id":"role-vip","until":null}]}]}]}`.
  `whop.json`: `{"links":{},"servers":[]}`. The schema is `VendorFixtureSchema` in
  `src/connectors/core/fixture-vendor.ts`, and both files are re-read on every call.
- A lane started with `OM_REGISTRY_CONNECTORS=on OM_REGISTRY_CONNECTORS_FIXTURES=<dir>
  OM_REGISTRY_CHART_APP_URL=http://127.0.0.1:18197/chart REGISTRY_WRUN_KINDS=on` and both seed
  tokens. The boot log prints `sharing connectors ENABLED (…discord fixtures, whop fixtures…)`.
  The chart URL is only a redirect target; nothing needs to answer there.
- `@acme/vol-bands` published with `dev-token` and made private
  ([Private packages and sharing](./private-packages-and-sharing.md)).
- `$CR doctor` passes.

- **Install.** Start with `dev-token`, then fetch the `authorize_url` once with
  `curl -sS -o /dev/null -w '%{redirect_url}'` and read `ticket` from the redirect. Confirm with
  `dev-token`. `GET /v1/me/connections` lists "Nightly Traders".
- **Map and sync.** `GET …/summary` with `other-token` reads 403. Put the mapping, post the sync,
  wait a few seconds. Second view: the summary with `other-token` reads 200, and `…/access` shows
  `"via":"discord"`.
- **Whop boot check.** A Bun stub on a free agent port answers `POST /token` with 401
  `{"error":"invalid_client","error_description":"client_secret is invalid"}`, 400
  `{"error":"invalid_grant"}` or 500, read from a mode file on each call. Start a lane without
  fixtures:
  `OM_REGISTRY_CONNECTORS=on OM_REGISTRY_WHOP_CLIENT_ID=app_nightly OM_REGISTRY_WHOP_CLIENT_SECRET=<any> OM_REGISTRY_CONNECTOR_TOKEN_KEY=<44-char base64 of 32 bytes> OM_REGISTRY_WHOP_OAUTH_BASE=http://127.0.0.1:<stub port> OM_REGISTRY_CHART_APP_URL=http://127.0.0.1:18197/chart`
  plus the seed tokens, and read the `whop app credentials` line in
  `artifacts/.registry-<port>.log` a few seconds after `up`. `$CR down` and `up` once per stub
  mode. Second view: the stub's own log shows one `POST /token` per boot, and `grep -c <secret>`
  over the lane log reads 0.
- **Whop sign-in failure.** On the 401 stub, `POST /v1/me/connectors/whop/member/start` with
  `other-token`, read `state` from `authorize_url`, and `curl -s -o /dev/null -w '%{redirect_url}'`
  the callback `…/v1/connectors/whop/member/callback?state=<state>&code=x`; repeat with a fresh
  state and `&error=access_denied&error_description=nope`. Read both lines in the lane log.
- **Whop company and member.** Start a lane as in the boot check with
  `OM_REGISTRY_WHOP_API_BASE=http://127.0.0.1:<stub port>/api` as well. The stub answers, under
  `/api`, `GET …/accounts` with `{"data":[{"id":"biz_1","title":"Nightly
  Co"}],"page_info":{"has_next_page":false,"end_cursor":null}}`, `…/permissions` with a
  `{"action","granted"}` row for each of `member:basic:read`, `member:email:read`,
  `plan:basic:read`, `developer:manage_webhook` and `webhook_receive:memberships`, `POST …/webhooks`
  with `{"id","webhook_secret"}`, and empty pages for plans and memberships; beside it, `/token`
  with an access token and `/userinfo` with a `sub`. Connect the company, read the secret the stub
  handed out, sign a membership event with it and post it twice, then once with a bad signature. For
  the member, start with `other-token`, fetch the callback once, and confirm the ticket.
- **Disconnect.** `DELETE` the connection; the summary with `other-token` reads 403 again.

## Gotchas

- The callback's `state` and the confirm's `ticket` are each good once. Fetch the callback a
  single time and keep its redirect; a confirm from the wrong account still spends the ticket.
- Boot refuses connectors without `OM_REGISTRY_CHART_APP_URL`, and fixtures refuse
  `NODE_ENV=production`. Leave the Whop app variables unset on a fixtures lane; they demand a token
  key.
- The boot checks run only with live vendors: a lane with `OM_REGISTRY_CONNECTORS_FIXTURES` prints
  neither the Whop nor the Discord line. `OM_REGISTRY_WHOP_OAUTH_BASE` takes `http` only for
  `localhost`, `127.0.0.1` and `[::1]` (`baseUrlEnv` in `src/connectors/core/types.ts`).
- A grant made by a connector is not removable by hand (`"removable":false`); disconnect or change
  the mapping instead.
