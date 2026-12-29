# WebSockets: a watch reads one, a channel sends to one

*Re-driven in part 2026-12-30 (nightly), tree `6d2c4fe4d` (origin/main, v0.519.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`), a hand-written socket server on 18122. No drift: the preview of a talking server, a 401 and a 404; create, show, history; the server stopped and started, and the watch reconnected by itself. Not driven: encodings, listed feeds, keys, a daemon restart, the outbound channel, chat. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261230/r1/` (`cli/20-ws-preview.txt`, `cli/21-ws-recover.txt`, `rig/ws.ts`).*

*Verified: 2026-12-25 (nightly), tree `05f508633` (origin/main, v0.513.0+internal), first drive on main. Guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper from a scratch copy, a decoy `HOME`), a scripted stand-in model on 18121, a hand-written socket server on 18122 and the repo's own `fake-sockets.ts` on 18126. Driven: the terminal preview and its nine answers, `--decode`, `--proto`, `--protocol socketio`, `--feed`, site keys, create, show, edit, recovery, a daemon restart, the outbound channel, the chat cards and the MCP refusal. Not driven: a real model, a public feed, SignalR, a shared or installed socket watch. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261225/r1/` (`cli/`, `tui/`).*

*Driven 2026-12-21 on branch `daryl/websocket` (now on main as `3c6a53392`): the same journeys on a source lane against Kraken's and Bluesky's public feeds and local servers. A Sonnet 5.5 eval passed 5 of 6 journeys; the sixth asked for the person's server address in chat, and the guide was fixed after and not rerun on a real model.*

A person gives om a `ws://` or `wss://` address. om listens for 15 seconds, says
what came, and hands over the command that saves a watch on it. The watch then
stays connected and keeps messages up to a limit. The other direction is a
channel: om sends a watch's updates to the person's own socket server.

## Sub-features

- `preview`: `om watch <ws url>` listens for 15 s and prints what it heard, exit 0 in every case below. JSON has `answer`, `said`, `next`, `address`, `messages`, `per_minute` and `kinds`; the publisher's words sit inside `<untrusted-publisher-text>`.
  - **Messages:** `Connected and heard 21 messages in 15 s, about 84 a minute. Too many to keep one by one.`, then `21 like this:`, the field paths, and `Save every message: om watch create '…' --source 'socket:{…}'`.
  - **Silent:** `Connected, and nothing came in 15 s. The feed probably wants a first message.`, with an `--open` hint.
  - **Refused:** `The server refused the connection (HTTP 401). It wants a key.`, then `Save its key: om setup key <name> --site ws://…` and the same command with `--site-key <name>`. A 404 says `Check the address in the feed's docs.`
  - **Unreadable:** binary says `They came as binary.` with a `--proto` hint, gzip says `They came gzip-compressed.` with `--decode gzip`, Socket.IO says `The messages are Socket.IO packets.` with `--protocol socketio`.
  - **Public `ws://`:** `A public address needs wss://.`
- `preview-flags`: `--open <message>` (repeatable), `--reply <rule>`, `--decode gzip|deflate`, `--proto <file> --proto-type <Message>`, `--protocol socketio|signalr`, `--event <name>`, `--site-key <name>`. A bad value exits 2 and names the flag.
- `known-feeds`: `om watch --feed <name> --blank <blank>=<value>` fills a listed feed's address (`kucoin` and `htx` take `market`, `home-assistant` takes a second blank, `home`). A missing blank exits 2 with `Fill it: om watch --feed kucoin --blank market=BTC-USDT`; an unknown name says `om knows no feed named nosuchfeed.`
- `site-key`: `om setup key <name> --site <ws, wss or https address>` asks for the key in a hidden prompt and sends it as `Authorization: Bearer`. `--as message` sends it inside a message once connected. An unknown name exits 2, `No site key is named nokey on this home.`
- `create`: `om watch create <name> --source 'socket:{"address":…,"socket":{"as":{"kind":"events"}}}' --yes`. A private address needs `"private_network":true`. It works with no model.
- `status-rows`: `om watch show` has `Reads: messages from the socket at …`, `Socket: connected`, `Last message:`, `Kept today:`, and `Skipped today: 12, past the limit of 30 a minute, 2,000 a day` with a `Fix:` row. The list says `12 messages skipped today, past the limit`.
- `keep`: `watch edit … --source 'socket:{"socket":{"keep":[{"path":"$.price","gt":50090}]}}'` keeps only matching messages. A rule is `path` with one of `eq`, `ne`, `gt`, `lt`, `exists`, `contains`.
- `recovery`: with the server gone the row reads `Socket: not connected, the server did not answer` and the watch waits; it reconnects by itself. A daemon restart keeps the history and the day's count. The source row then reads `Status: waiting · websocket did not answer since Dec 30 03:28` (live 2026-12-30).
- `chat`: the `socket_read` card (`READS`, `NETWORK`, `Listen to …?`) appears when the person did not type the address or it is private. The create card has `NAME`, `READS`, `NETWORK`, `BECOMES`, `SENDS TO` and the limit.
- `outbound`: `om setup websocket --socket-url <address> [--allow-private-network] --name <name> [--default]` adds a channel and sends a test message.
- `not over MCP`: `socket_read` is not on MCP or the assistant door. `watch_create` over MCP for a private or keyed socket answers `mcp_socket_refused` (`… is added only on this machine.`).
- `sharing`: following or installing a shared socket watch waits for a registry on contracts 5.94.0 (source only).

## How to get to it (user POV)

- Paste the address after `om watch` at a terminal, or give it to `om chat`.
- For a feed that wants a key, run the `om setup key` command the preview prints, or fill the hidden box `om chat` opens.
- To receive updates, ask `om chat` or run `om setup websocket`.
- Check a saved one with `om watch show <slug>`.
- The dashboard and the `/watches` form cannot create one. `Edit source` on one offers only its name, goal and use.

## Driving it with control-om

No account or real model is needed for steps 1 to 6.

1. **Servers.** `bun packages/cli/test/evals/socket/fake-sockets.ts --port <agent port>` serves gzip, protobuf, Socket.IO and the listed feeds. For plain messages, silence, a 401 without a header and a 404, a 60-line `Bun.serve` with `websocket` is enough. Give every message a new id.
2. **Preview.** `control-om om -- watch ws://127.0.0.1:<port>/<path>` for each case, and once with `--format json`. Assert the first line and the `next` command.
3. **Listed feeds.** Set `OM_SOCKET_FEEDS_BASE_URL=http://127.0.0.1:<fake-sockets port>`, then `om watch --feed kucoin --blank market=BTC-USDT` and `--feed htx --blank market=btcusdt`.
4. **Save and read.** Create with `"private_network":true`, wait a minute, read `watch show` and `watch history`. Add a `keep` rule and check that later rows obey it.
5. **Recovery.** Stop the server, read the `Socket:` row, start it again. Then restart the daemon and compare the row count.
6. **Outbound.** Serve a socket that logs what it gets. `om setup websocket --socket-url ws://127.0.0.1:<port> --allow-private-network --name rig --default`, then `om watch edit <slug> --send each`, and match the ids.
7. **Keyed.** `om setup key wsrig --site ws://127.0.0.1:<port>` needs a terminal (tmux); then preview with `--site-key wsrig` and read the header in the server's log.
8. **Chat.** `om chat --no-workspace` on the scripted model: `socket_read`, yes, then `watch_kit`, then `watch_create`, yes.
9. **Free checks.** `packages/cli/test/evals/socket/journeys.test.ts` (six journeys), and the eval repository's `rehearse:om-socket-journeys` (about 5 minutes). `eval:om-socket-journeys` is paid: ask the operator first.

## Gotchas

- **Reused ids.** om drops a message id it has seen. A test feed that restarts its numbering looks like a dead watch.
- **Nothing sent.** Updates wait for the 08:00 summary unless the watch sends each. `--send each` is a flag of `watch edit`, not of `watch create`.
- **Outbound messages carry up to five updates each.** Count ids, not messages.
- **The limit is 30 messages a minute and 2,000 a day.** A fast test feed shows `Skipped today` at once.
- **`Kept today` can start above zero.** A second watch on the same address starts with the first one's count (README known gaps).
- **`om watch run now` exits 2** with `this source pushes its items to us rather than being polled…`. The dashboard and TUI still offer `Fetch now`, which always fails (README known gaps).
- **`watch edit` drops unknown socket fields** and says `Updated`; `watch create` refuses them (README known gaps).
- **In chat, a yes on the read card moves the read to a background job.** The result comes in a follow-up turn. `watch_create` loads through `watch_kit {request}`, never by name in `tool_search`, so a scripted model must call the kit first.
- **Cards wait while the composer holds text.** Clear it (`ctrl+u`). A `no` opens a second question that Escape closes.
- **Pending cards outlive the chat.** The next chat shows them first, and typed text goes into the card.
