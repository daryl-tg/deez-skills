# A watch's events on its chart

*Re-driven 2026-12-17 (nightly), tree `c6f2c084d` (origin/main, v0.511.0+internal), first drive on main. Lane on 18140 through `bootstrap.internal.ts`, seeded with the made-up username `priya`, in a sandbox that reaches only local stand-ins: the feed relay and an own search endpoint (18142) and a scripted model (18143). Driven: `events-cli` with every refusal, 150 majors in 2 requests, a tuned-out event withdrawn and put back, a relay outage, a refused sign-in, an old relay, off and on, `events-page`, `events-mcp`, and for the first time `events-create-card` through a whole chat turn and `events-dates` end to end (2 cited dates kept, 1 uncited date left out). Not driven: a date search on a real provider, a chart made on the yes (needs the chart service), the share card's row, a kill in the middle of a send (branch drive, 2026-12-16). Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261217/r1/` (`cli/01` to `cli/05`, `cli/08`, `cli/11`, `cli/12`, `tui/31` to `tui/34`, `tui/46` to `tui/49`).*

*Verified: 2026-12-16, branch build merged the same day as `d3ef3f10` (#3008), sandboxed lane against the real relay code, then live. 132 majors sent in 2 requests; `kill -9` with 100 stored, and the restart sent the other 46 of 146, none twice; an event the owner removed on the chart stayed removed after a restart. Live, 146 majors went from a real home, and the first real date search gave 3 dates, 2 of them that day's news (fix in #3009, its re-run still pending).*

`om` sends a watch's major events and its upcoming dates to OpenMarket beside the watch's feed, and the chart draws them as marks. It is off until the person says yes, once per watch.

## Sub-features

- `events-cli`: `om watch events <watch> [on|off]`. With no word it reads. Typing `on` is the yes. The text is a few rows: `Events: off`, `Events: on, none on its chart yet`, `Events: on, 150 on its chart` or `Events: on, <why it waits>`; then `Next: <title>, Jan 28`, `Dates: <why none show>` and, after `on`, `Chart: add it to any chart from Yours`. JSON adds `sent`, `upcoming {title, at}`, `waits`, `dates` and `chart {status}`.
- `events-waits`: why a watch that is on has nothing on its chart. Live: `OpenMarket's servers did not answer`, `OpenMarket did not accept your sign-in`, `waits for OpenMarket's servers to update`. In source: not signed in, no username, the feed limit, 50 automatic feeds, a deleted feed.
- `events-create-card`: the creation card carries an `EVENTS` block (`off`, three lines on what is kept where) and a key `c` `chart its events`, which flips to `leave its events off the chart`. `y` creates with the choice shown. Only a watch that draws a number gets the block: a market rule, or an inbound source with `readings`.
- `events-page`: `Events on chart` on the watch page in `/watches`. The first turn-on asks `Chart its events?` (`Shows`, `Kept on`, `Uses`, `Asks: once for this watch`); after that it flips with no card. Every watch of your own has the switch, also one with no number: its feed then holds events only.
- `events-lane`: the daemon's `event-track` loop sends majors up to 100 a request, newest 2,000 kept, resumes where it stopped, withdraws an event tuned out, and clears the hosted copy on `off`. Removing the watch deletes its feed.
- `events-dates`: the `event-dates` loop looks up dates once a week with the home's own model and web search, at most 10, up to a year ahead. A date counts only when its page is one the search returned.
- `events-mcp`: `watch_chart_events` reads and switches a watch the person already approved. A first `on` over MCP is refused `events_not_approved` whatever `yes` says, and names `om watch events <watch> on`.
- `events-show`: `om watch show` prints the same rows while events are on.

## How to get to it (user POV)

- Terminal: `om watch events <watch> on`.
- In `om chat`: `/watches`, open a watch, `Events on chart`. Or press `c` on the card that creates a watch.

## Driving it with control-om

1. Seed a lane home with a username and no sign-in, as in [feed-heartbeat-and-chart-reconnect.md](feed-heartbeat-and-chart-reconnect.md). Do not set `OM_API_KEY`.
2. Point `OM_LEDGER_ORIGIN` at a relay stand-in. Under `/api/v2/feeds/<scope>/<name>` it answers `GET /head`, `PUT` (201 `{"feed":{"address","version":1,"values":[…],"floor_s":1}}`), `POST /rows`, `POST /heartbeat`, `PUT /events` (200 `{"stored":N,"skipped":0}`), `DELETE /events/<id>?keep=1` and `DELETE /events?all=1` (204). An unknown feed is 404 `{"code":"feed_not_found"}`, which makes om declare it. `packages/cli/test/_fake-event-relay.ts` is the contract.
3. `watch create chips --inbound --goal "…"`, `watch edit chips --classifier-mode accept_all`, `event push chips --text "…" --values '{"kospi": 4100.5}'`, then `watch events chips on`.
4. Make majors: insert `watch_history` rows with `outcome='major_update'`, `commit_role='source'`, `journal_committed=1`, a rising `committed_seq`, a title, an `https` `source_url` and `source_sort_ms`. The loop picks them up within 60 s. A row in `watch_tune_overrides` with `shown='dropped'` withdraws one.
5. Dates with no provider search: export `OM_WEB_SEARCH_URL` at a stub that answers `GET /search?q=` with `{"results":[{"id","url","title","published","text"}]}`. The scripted model calls `web_search` once, then answers `{"dates":[{"title","starts":"2027-01-28","url","official":true}]}` with a `url` the stub returned. To look again, `update watch_event_tracks set dates_due_at=0` and restart the lane.
6. The creation card: a model stand-in that reports several slots ([self-hosted-models.md](self-hosted-models.md), `one-slot-gate`), auto-approve off (shift+tab), and this order of calls in one turn: `watch_kit`, `watch_compose`, `watch_create {"label","source":{"kind":"inbound","user_goal","readings":{"cadence_s":3600,"columns":[{"key":"temp"}]}}}`. The composer stand-in answers a plan whose `unplaced` row carries `verb: "watch_create"` and `build: {"kind":"inbound","label","readings"}`; without that handoff `watch_create` is `build_refused`. Answer `2` on the compose card and send the request again, or the create runs out of the turn.

## Gotchas

- **A refused sign-in is not tried again for an hour**, and `events <watch> on` does not shorten it. `off`, then `on`, tries at once (seen 2026-12-17).
- `Events: on, 150 …` counts majors and dates together.
- `on` answers `none on its chart yet` at once; read again after a few seconds.
- `events maybe` is `events are on or off, not 'maybe'`, exit 2. A watch name must be exact.
- `Dates: your model cannot search the web` is what a self-hosted model reads with no search endpoint of its own.
- A home opened by an unfinished build keeps that build's table: `CREATE TABLE IF NOT EXISTS` adds no missing column.
- The 2026-12-16 rig against the real relay code is in `~/Documents/dev-notes/chart-watch-events/run-artifacts/rig/`.
