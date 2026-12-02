# Discord and Whop connectors

An Indicator's owner connects a Discord server and maps its roles to their private packages.
Each sync grants access to the members who hold a mapped role and have linked their OpenMarket
account, and takes it away when they lose the role or the server is disconnected. Whop connects
through a company API key instead. On a lane, fixture files stand in for both vendors.

Last verified 2026-12-03 on openmarket-registry `83624184` (fresh detached worktree, Bun 1.3.14,
lane 18150, which carried the seed tokens `dev-token` and `other-token`, Indicators, the guide,
watch packs, live-series feeds against a relay stub, the key door, admin, reach, the service keys
and the connector fixtures at once). Scope: a Discord install through the fixture callback, its
one-use state, the ticket confirm, the connection list, a role mapped to a private Indicator, a sync
that granted the linked member (`"via":"discord"`, `"removable":false`), the disconnect that took
the access away and the Whop start refusal. Limitations: the account check on confirm and the
package's sources count with a live connection were last driven 2026-12-02; the Whop company key,
member and webhook routes, the sharing pages in the chart app, `…/connections/claim`, a broken or
down server and the nightly reconcile were not driven.

## Sub-features

- `connections-list`: `GET /v1/me/connections` answers `{"connections":[…]}`; with the flag off,
  from source, the routes answer 404 `connectors_off`.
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
- `disconnect`: `DELETE /v1/me/connections/:id` answers 204; the member's access ends (403) and the
  list is empty.
- `whop-start`: `POST /v1/me/connections/whop/start` answers 400 `whop_uses_company_key` ("Whop
  connects with a company API key: POST /v1/me/connectors/whop/company").
- Whop company keys, members and webhooks: live verification pending. From source
  (`src/connectors/whop/oauth.ts`), the member sign-in URL now carries a random `nonce`, which
  Whop requires, and a refused callback logs `registry: whop member sign-in refused: <error>
  (<description>)` while the member still lands on `error=whop_link_failed`.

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
- **Disconnect.** `DELETE` the connection; the summary with `other-token` reads 403 again.

## Gotchas

- The callback's `state` and the confirm's `ticket` are each good once. Fetch the callback a
  single time and keep its redirect; a confirm from the wrong account still spends the ticket.
- Boot refuses connectors without `OM_REGISTRY_CHART_APP_URL`, and fixtures refuse
  `NODE_ENV=production`. Leave the Whop app variables unset; they demand a token key.
- A grant made by a connector is not removable by hand (`"removable":false`); disconnect or change
  the mapping instead.
