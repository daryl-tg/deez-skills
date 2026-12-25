# The daemon's local HTTP doors: who may call, live blocks, import, librarian

*Verified: 2026-12-26 (nightly), tree `f0a3a766d` (origin/main, v0.513.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper), `curl` from the same machine. First drive of these doors. Not driven: the 503 while the daemon restarts, a completed import scan, a librarian refresh, a vault catalog change. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261226/r1/` (`cli/60-doors.txt`, `cli/62-doors2.txt`, `cli/63-cond.txt`, `cli/64-import.txt`).*

The desktop app and the dashboard call the daemon on `127.0.0.1`. The daemon refuses other web pages, and these doors serve live blocks in a library note, the import screen and the librarian's status.

## Sub-features

- `cross-origin-guard`: a web page from another site cannot read or change anything.
  - A foreign or registry `Origin`: 403 `cross_site_blocked` `Cross-origin requests to the local daemon are blocked.`
  - `Sec-Fetch-Site: cross-site` or `same-site`: 403 `Cross-site requests to the local daemon are blocked.` A link followed to a page (`Sec-Fetch-Mode: navigate`) still opens, 200.
  - A malformed `Origin`: 403 `Malformed Origin header.`
  - A `Host` that is not loopback: 403 `host_not_allowed`.
- `registry-open-door`: `/open` alone admits `https://registry.openmarket.xyz`. The preflight answers 204 with that origin; `{}` is 400 `bad_request`; `{"action":"make","words":"…"}` with no chat open is 503 `no_channel` `No om chat is open on this Mac to take the words.`
- `restart-refusal` (source only): changes answer 503 `restarting` while the daemon restarts (`runner/http/listener-gate.ts`).
- `live-block-render`: `POST /api/library/live/render {"body":"verb: alerts\nlimit: 5"}` answers `render` with `status`, `columns` and `rows`.
  - **Verbs:** `tasks`, `docs`, `metric`, `alerts`, `positions`. `tasks` and `docs` need `space`.
  - **`metric`:** `name: price`, `symbol: BTCUSDT`, `exchange: BINANCE_FUTURES` reads a value. `BTC` there is still `ready`, with `unknown_symbol` in the row.
  - **Refused inside a 200:** `malformed_block`, `missing_verb`, `unknown_verb`, `duplicate_field`, `invalid_query`.
  - **`positions` with no venue paired:** 502 `live_query_failed`.
- `import-doors`: `GET /api/import/browse?dir=<path>` lists folders under the home; outside it is `dir_outside_home`. `POST /api/import/scan` needs an absolute `source` and a `spaceId`. A plan never made is 404 `no_plan`.
- `librarian-status`: `GET /api/librarian/status?spaceId=<id>` answers `enabled`, `holders`, `posture`, `self` and `spend` (`cap` 200000). Without `spaceId` it is 400.
- `roster-reads`: `GET /rpc/v1/roster/brains` lists `om`, `claude` and `codex` with their sign-in; `/rpc/v1/roster/registry-connections` is `[]` on a guest lane.

## How to get to it (user POV)

Nobody types these addresses. The desktop app's library notes, import screen and agent settings call them, and a registry page's button calls `/open`.

## Driving it with control-om

1. `control-om up --port <p>`, then `U=http://127.0.0.1:<p>`.
2. The guard: `curl -s -w ' %{http_code}\n' -H 'Origin: https://evil.example' $U/healthz` (403), the same with `-H "Origin: $U"` (200), and `-H 'Host: evil.example'` (403).
3. A live block: `curl -s -X POST -H 'content-type: application/json' -d '{"body":"verb: metric\nname: price\nsymbol: BTCUSDT\nexchange: BINANCE_FUTURES"}' $U/api/library/live/render`.
4. Import: `curl -s $U/api/import/browse`, then with `?dir=/etc` for the refusal.
5. Librarian: `curl -s "$U/api/librarian/status?spaceId=x"`.

## Gotchas

- **Loopback needs no token.** These doors answered plain `curl` calls with no cookie and no token. The guard judges the `Origin`, `Sec-Fetch-Site` and `Host` headers, so a check must send them to see a refusal.
- **A refused live block is a 200.** Read `render.status`, never the HTTP status.
- **Boot the lane with a decoy `HOME`.** `import/browse` lists the daemon user's home.
