# Feed heartbeat and chart reconnect

*Re-driven 2026-12-22 (nightly), tree `84ba691c6` (origin/main, v0.512.0+internal), `key-username` only and its first live proof (#3040). Lane on 18130 seeded with an account key that holds no username, auth and relay stand-ins on 18131. Not re-driven: the heartbeat, the chart reconnect, a real key renewal. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261222/r1/` (`cli/h05-*` to `cli/h12-*`, `standin.jsonl`).*

*Re-driven 2026-12-17 (nightly), the heartbeat half only, tree `c6f2c084d` (origin/main, v0.511.0+internal), lane on 18140 seeded with a username, relay stand-in on 18142. `POST …/watch.chips/heartbeat` arrived 11 times over 45 minutes, at boot and about every 5 minutes. A watch whose feed holds only chart events got none. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261217/r1/` (`http/relay-standin.jsonl`).*

*Re-checked 2026-11-22 (nightly), tree `01482928a5` (origin/main, v0.496.0+internal), guest lane on 18188 through `bootstrap.internal.ts`. `/healthz` `loops` listed `feed-heartbeat` and `feed-quiet`, both `inactive`, `not signed in`, `stallAfterMs` 900000, with one enabled inbound watch and after all three watches were paused. The no-watch reason string is corrected from source. Not re-driven: the heartbeat against a relay, the chart reconnect. (`cli/40-*`.) Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261122/r1/`*

*Verified: 2026-11-11 (nightly), tree `0ad4768f66` (origin/main, v0.494.0); #2446 merged as `1570839e71`. The heartbeat half was re-driven on main: a lane on 18185 with a seeded username home against a stub relay on 18186. The lane read `inactive`, `no enabled inbound watch` at boot; one push logged head, declare and rows for `nightlyuser/watch.hb-probe-20261111`; `POST …/heartbeat` arrived at boot + 5 min and the lane read `ok`; after `watch pause` the next pass sent nothing and the lane read `inactive` again. A guest lane with an enabled inbound watch reads `inactive`, `not signed in`. Not re-driven on main: the chart reconnect half. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261111/r1/` (`cli/heartbeat-watch-show.txt`).*

*Driven 2026-11-10 on PR #2446's branch (`2f40f65774`), one lane on 18160 against two local stubs: a relay on 18161 and a chart gateway on 18171. All stopped.*

Two daemon behaviours with no visible surface of their own, proven through stubs because a guest lane has no username, no relay feed and no chart workspace.

## Sub-features

- `feed-heartbeat`: the daemon sends the relay feed of each enabled watch that holds one (an inbound watch, or a watch a chart holds a series of) a heartbeat every 5 minutes, so its chart panes stop reading offline between pushes. A paused watch gets none, nor does one whose data is off (`heartbeat.ts:107-111`, source 2026-12-28). `/healthz` lists the lane as `feed-heartbeat`, with `inactive` and a reason when it has nothing to do (`no enabled watch with a feed`, `not signed in`, `no account username`; the first read `no enabled inbound watch` until the loop widened, `packages/cli/src/runner/feeds/heartbeat.ts:31-33`).
- `chart-reconnect`: a chart connection the gateway closed after the daemon joined (1008, or a same-user replacement) is parked, retried every 10 to 11 minutes, and resumed. `runner.log` names each close, park and resume, and `om chart status --format json` carries `parked` while a chart waits.
- `bars-pane`: an inbound watch's histogram series converts to a saved bars feed pane, as a line does. Not driven.
- `key-username` (#3040; the repair live 2026-12-22, the renewal itself source and unit tests): a renewed account key keeps its username. A home whose active key has none looks it up with no restart: the credential keeper asks `POST <OM_AUTH_BASE_URL>/auth/validate-api-key` at boot, then 1, 5, 15 and 60 minutes after a failure (live: boot, +1 min, +5 min), and every 6 hours when the account really has no username (source, `runner/credentials/username-confirm.ts`). Until then `om watch show` and `om watch events` read `Events: on, waits for your account to have a username`, the readings row reads `Charting waits for a sign-in with a username (om login)`, and `meta` holds `feed_push_outbox.withheld_readings`. On the answer the log says `[credential-refresh] confirmed the account's username (@<name>)`; within 2 s the feed is declared and both held readings go up with their own times; the events follow inside a minute and the `meta` row is gone. A guest key is never looked up.
- `event-dates` (#3042, live on a running daemon 2026-12-22, see [watch-chart-events.md](watch-chart-events.md) `events-dates`): the weekly look keeps the next 4 dates of each repeating event, nearest first, applies the holiday moves the event's page names, and keeps every date found before (`runner/feeds/event-dates.ts`, `event-dates-answer.ts`).

## How to get to it (user POV)

Nothing to open. Push rows into an inbound watch from a signed-in daemon and leave it: the chart pane for that feed keeps reading live between pushes. A chart that lost its connection gets its pushed series back within about 11 minutes with no restart.

## Driving it with control-om

### A lane home with a username and no sign-in

`feedPushScope()` reads `username` off the active key record, and `homeLedgerAuth` returns that record's key with no network call. Seed the lane home before the first `up`:

- Create `<worktree>/.control-om/home-<port>/accounts/guest` and write `guest` to `home-<port>/active`.
- Run a seed script with `OM_HOME=<lane home> OM_BIND=127.0.0.1:<lane port>` that calls `setActiveKey(<JWT-shaped string with sub, jti, exp>)` and `setKeyOwnerIdentity(deriveKeyIdentity(key).keyId, { username, email: null })` from `packages/cli/src/runner/credentials/`.
- Point `OM_BASE_URL`, `OM_AUTH_BASE_URL`, `OM_ROOM_CHAT_API_URL`, `OM_ROOMS_WS_URL` and `OM_ALERT_TOPICS_URL` at a dead port (`http://127.0.0.1:9`), so the boot key probe reads unknown and records no revocation.
- Do not set `OM_API_KEY`. It replaces the stored key.
- `control-om om --` calls carry the caller's environment, not `up --env`. Export the same URLs in the shell.

### A key with no username (`key-username`)

1. Seed as above, but skip `setKeyOwnerIdentity`. `setActiveKey` stores the key as kind `device`. Keep `sessionOrigin` out of its claims, or om reads it as a session and never asks.
2. Point `OM_AUTH_BASE_URL` at a stand-in whose `POST /auth/validate-api-key` answers 500, and `OM_LEDGER_ORIGIN` at the relay stand-in.
3. `up`, then `watch create chips --inbound --cadence 1m --column kospi`, `accept_all`, two `event push chips --text … --values '{"kospi": …}'`, `watch events chips on`. Pass: the waiting rows above and no request to the relay.
4. Make the stand-in answer `{"userId":"<the key's sub>","username":"priya","email":null}`. The next try is on the ladder, so allow up to 5 minutes. Pass: the log line, then `PUT …/priya/watch.chips`, one `POST …/rows` with both readings, and `om watch show` with `Feed: @priya/watch.chips`.

### Heartbeat for an inbound watch's feed

1. Start a stub relay that answers `GET …/head`, `PUT` (declare), `POST …/rows` and `POST …/heartbeat` under `/api/v2/feeds/<scope>/<name>` and logs each request.
2. `control-om up --port <p> --env OM_LEDGER_ORIGIN=http://127.0.0.1:<stub>` plus the dead URLs.
3. `/healthz` `loops` holds `feed-heartbeat`, `inactive`, `no enabled watch with a feed` (source, 2026-11-22; it read `no enabled inbound watch` when driven on 2026-11-11). A guest lane reads `not signed in`: on 2026-11-22 it read that with an enabled inbound watch and again after every watch was paused, with `lastBeatAt` still at boot.
4. `watch create probe --inbound`, `watch edit probe --classifier-mode accept_all`, `event push probe --text reading --values '{"aqi": 40}'`. The stub logs head, declare and rows for `<user>/watch.probe` within seconds.
5. The lane passes at boot and every 300 s. Seen: `POST …/watch.probe/heartbeat` at boot+5 min and boot+10 min, loop `ok`.
6. `watch pause probe`. The next pass sends nothing and the loop reads `inactive` again.

Budget 16 minutes from boot.

### A chart connection that closes after it joined

1. Start a stub gateway that serves the collab websocket at `/ws/collab` and REST 200s. Its first connection gets WELCOME with a human and the agent in the roster, then a close with code 1008 and reason "Policy violation". Later connections get WELCOME and stay open. It must answer `REQUEST_STATE_SYNC` or the liveness probe bounces the second socket.
2. Boot with `--env OM_COLLAB_WORKSPACE_ID=<id> --env OM_COLLAB_WS_URL=ws://127.0.0.1:<stub>/ws/collab --env OM_COLLAB_REST_URL=http://127.0.0.1:<stub>`. The boot selection dials that workspace. The stored key serves as the collab token when its `jti` matches `^[A-Za-z0-9_.:-]+$`.
3. Read `.control-om/lane-<port>.log`. Seen within seconds: `collab ws[<id>]: socket closed 1008: Policy violation` and `collab bridge[<id>]: parked after ws closed 1008: Policy violation`.
4. Wait 600 to 660 s. Seen: `collab ws[<id>]: re-dialing (lazy lifecycle retry)` and `collab bridge[<id>]: resumed after the park on 1008: Policy violation`. The stub logs a second connection.
5. `control-om om -- chart status --format json` reads `state: "open"` with no `parked`.

Both run on one lane. To attach a workspace on a running lane without disconnecting others, POST `{"workspaceId": …}` to `/rpc/v1/collab/attach` with the home's `runner.token`. `chart select` is exclusive.

## Gotchas

- Not driven: the same-user close (1000 "New connection from same user") on a lane. Unit tests cover it.
- Not driven: a real relay head staying `live`, and a real chart getting its series back. Both need a signed-in daemon.
- A histogram series converting to a bars feed pane is not driven on a lane. It needs a chart workspace and the chart frontend that draws bars. The rule is `packages/cli/src/runner/collab/series-feed-convert.ts` (`feed_pane_drawn_differently`).
- A stub relay that answers `PUT` with `{"feed":{"version":1}}` (201), `…/rows` with `{"accepted":1,"replaced":0,"refused":[]}`, `…/head` with 404 `feed_not_found` and `…/heartbeat` with 200 is enough for the heartbeat half.
- A signed-in lane also tries to sync saved watches with the registry. `watch list` on the seeded lane printed `syncing your watches paused · the saved watches could not be read (getaddrinfo ENOTFOUND registry-staging.openmarket.xyz) · retrying`; it does not affect the heartbeat.
