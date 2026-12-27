# A dead channel: said once, and its messages held

*Re-driven 2026-12-28 (nightly), tree `afc721de1` (origin/main, v0.513.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`), webhook stub on 18122. No drift: `said-once` on `setup test`, `status`, `doctor` and `watching_overview`; a held row; `released` within a second of `--replace`. Added from source: a dead WebSocket channel. Not re-driven: the two gaps, the dashboard pill. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261228/r1/` (`cli/02-*`).*

*Re-driven 2026-12-22 (nightly), tree `84ba691c6` (origin/main, v0.512.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`), webhook stub on 18122. No drift: `said-once` on `setup test`, `status`, `doctor` and `watching_overview`, `held` (three condition fires, `attempts` 0, no request to the stub) and `released` (all three delivered, `attempts` 1, within 5 s of the re-pair). Not re-driven: the two gaps, inbound fires and the dashboard pill. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261222/r1/` (`cli/d1-*` to `cli/d8-*`).*

*Verified: 2026-12-10 (nightly), tree `bec52bac16` (origin/main, v0.510.0+internal), guest lane on 18160 through `bootstrap.internal.ts` (PR #24's wrapper from a scratch copy, pinned Bun 1.4.3), a loopback webhook stub on 18163 whose answer (200 or 410) a `mode` file sets. Driven: `dead-verdict`, `said-once` on `om setup test`, `om status`, `om doctor` and `watching_overview` (MCP stdio, with no watch and with one), `watch-says-down` (JSON), `held`, `released`, `inbound-not-held` (a product gap), `dashboard-pill` (a product gap, Aside). Not driven: the Discord, Slack, Telegram and SMTP causes (need real platforms), the 7-day give-up, the tick fallback drainer (the daemon's drainer ran), the news destination status. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261210/r1/` (`cli/01`–`22`, `cli/34`, `dashboard/channels-dead*`).*

When a channel's destination is gone (a webhook answers 404 or 410, Discord says Unknown Webhook, Slack says the channel is archived or the token revoked, Telegram lost the chat, a mailbox no longer exists), om says so once, on the channel, with the fix. The watches that send there are not marked broken. Messages for the channel wait for up to 7 days and go out when the channel is paired again under the same name. Source: `runner/channels/delivery-health.ts`, `runner/channels/send.ts`, `runner/delivery-outbox.ts`, `runner/delivery-outbox-store.ts` (`releaseGoneHolds`), `cmd/status.ts`, `cmd/doctor.ts`, `cmd/channels-shared.ts`, `actions/system/watching.ts`, `runner/watching/status-sentence.ts` (#2969, #2975).

## Sub-features

- `dead-verdict`: one send refused with a gone cause makes the channel dead. There is no count or time window: the newest `delivery_log` row decides (`error_cause` `destination_gone`), and a later ok row (a good `om setup test`) clears it. A 5xx or a timeout reads failing, not dead.
- `said-once`:
  - `om setup test <name>` exits 2 with `{"error":"channel_destination_gone","message":"wh1: the webhook endpoint is gone","hint":"fix: om setup webhook --name \"wh1\" (new URL, keeps its watches) or om setup remove \"wh1\""}`.
  - `om status`: `Channels:   ⚠ Webhook connection: wh1 (default, down)`, then `✗ wh1: the webhook endpoint is gone` and the `fix:` row.
  - `om doctor`: check `channels`, `fail`, the same detail and hint; doctor exits 1.
  - `watching_overview`: one attention line, `wh1: the webhook endpoint is gone · fix: …`, even with no watch at all (#2975).
- `watch-says-down`: a watch routed to the dead channel stays `working` in `watch list` and `watching_overview` (the part is chipless). `watch show --format json` carries `status.channel` `{state: "held", why: "sends to wh1, which is down", code: "channel_down"}`. The text `watch show` prints only `channel   wh1`.
- `held`: a fire that goes through the delivery outbox (a condition fire) is held with no send: `watch_delivery_outbox` row `status pending`, `held_at` set, `next_attempt_at` 7 days out, `attempts 0`, `last_error` `the destination is gone`.
- `dead-websocket` (source 2026-12-28, not driven): a WebSocket channel dies with the cause `the WebSocket server says this address is gone`, and its fix asks for a `new address` (`runner/channels/delivery-health.ts:227`).
- `released`: `om setup webhook --name wh1 --webhook-url <good> --allow-private-network --replace` re-addresses the held rows and sends them at once (`status delivered`, `attempts 1`), and `om status` reads `✓ Webhook connection: wh1 (default)`.
- `inbound-not-held` (product gap): an inbound (event) watch's fire does not go through the outbox. Each fire to the dead channel still reaches the endpoint (two 410 POSTs), is logged `notify failed (1/1 channel(s)): wh1: HTTP 410: gone`, writes no outbox row, and is not sent after the re-pair. The send is in `runner/watch-engine/notify.ts` (`deps.channels.send`).
- `dashboard-pill` (product gap): the dashboard's Channels page shows `delivering` (green) for a dead channel. `/rpc/v1/channel/list` answers `delivery.state: "dead"`, but `DeliveryPill` in `apps/dashboard/src/pages/channels.tsx` only handles `unknown` and `failing`. The Watches page's `not delivering` link (`lib/delivery.ts:13`) also matches only `failing` (source).

## How to get to it (user POV)

Delete the Discord webhook (or archive the Slack channel) that a watch sends to. The next send or `om setup test` says the channel is gone and how to fix it. Fix it with `om setup <kind> --name <same name>`, and what was waiting goes out.

## Driving it with control-om

1. Lane up; a stub on a free agent port that answers POSTs with the status in a `mode` file (`Bun.serve`, log each request).
2. Pair while the stub answers 200: `control-om om -- setup webhook --name wh1 --webhook-url http://127.0.0.1:<stub>/h --allow-private-network`. Pairing runs a test send and refuses (`request_failed`, `HTTP 410: gone`, exit 2) when the stub already answers 410.
3. Set the stub to 410; `control-om om -- setup test wh1` (exit 2, `channel_destination_gone`).
4. Read `status`, `doctor --format json` and `watching_overview` over `mcp serve --stdio` (no CLI verb serves it).
5. Held path: `watch create <w> --condition '{"metric":"price","selector":{"exchange":"BINANCE_FUTURES","symbol":"BTCUSDT","interval":"MINUTE"},"op":"gt","value":1}' --yes`; it fires every minute and the stub gets nothing. Read `select id,channel_name,status,held_at,next_attempt_at,attempts,last_error from watch_delivery_outbox` in `<lane home>/om.sqlite`.
6. Pause the condition watch, set the stub to 200, re-pair with `--replace`; the held rows reach the stub within seconds.
7. Inbound path (the gap): `watch create <w> --inbound`, `watch edit <w> --classifier-mode accept_all`, `event push <w> --text …`; the stub logs a 410 POST per push and the outbox stays empty.

## Gotchas

- A new channel's id is what a watch's `notify.channels` stores (`["1"]`); `--replace` keeps it.
- `watching_overview` has no CLI verb (`om watching` is unknown); use MCP stdio.
- The dashboard Channels page is the wrong place to read a dead channel until the pill handles `dead`; read `/rpc/v1/channel/list` or `om status`.
