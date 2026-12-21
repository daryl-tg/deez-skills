# WebSockets: a watch reads one, a channel sends to one

New 2026-12-21, branch `daryl/websocket` (not merged when written). Driven on a
source lane with a scripted stand-in model, Kraken's and Bluesky's public feeds,
and local test servers.

## What a person does

| Outcome | Path |
|---|---|
| See what a feed sends | `om watch wss://...`, with `--open '<message>'` and `--site-key <name>` |
| Watch a feed | Give om chat the address. It listens for 15 seconds, then shows one save card |
| Use a feed that wants a key | om chat opens the hidden box after the server refuses, then reads again |
| Send updates to their own server | Ask om chat, or run `om setup websocket` |
| Check it | `om watch show <slug>`: `Socket:`, `Last message:`, `Skipped today:` |

## Recipes

1. **Public feed.** In `om chat --no-workspace`, type
   `Watch wss://ws.kraken.com/v2 and tell me when BTC crosses 50000`. Expect no
   read card, because the person typed the address, then a create card with the
   live price in `BECOMES`.
2. **An address nobody typed.** Ask for a feed by name only. Expect a
   `socket_read` card with the address and what om sends first.
3. **Keyed and private feed.** Serve a feed on 127.0.0.1 that answers 401
   without its header. Expect a read card with `NETWORK`, the hidden box, a second
   read card with `KEY`, then the create card.
4. **Outbound.** Serve a socket that logs messages. Set it up from chat, save a
   watch with `--send each`, and match the ids the server got.
5. **Recovery.** Kill the feed for a minute, then restart the daemon. Expect the
   rows to go on and one alert per cooldown.

## Traps

- **Reused ids.** om drops a message id it has seen. A test feed that restarts its
  numbering looks like a dead watch.
- **Nothing sent.** Updates wait for the 08:00 summary unless the watch sends each.
- **Cards wait while the composer holds text.** Clear it (`ctrl+u`). A `no` opens a
  second question that Escape closes.
- **Pending cards outlive the chat.** The next chat shows them first, and typed
  text goes into the card.

## Automated proof

- `packages/cli/test/evals/socket/journeys.test.ts`, free, six journeys.
- The eval repository's `rehearse:om-socket-journeys`, free, about 5 minutes.
- `eval:om-socket-journeys`, paid. Ask the operator before each full run.

## Pending proof

- Sonnet 5.5 passed 5 of 6 journeys on 2026-12-21. The sixth asked for the person's server address in chat;
  the guide was fixed after and not rerun on a real model.
- Following or installing a shared watch that reads a socket: refused until the
  registry accepts contracts 5.88.0.
- The TUI and dashboard forms for a socket source were not driven.
