# Live order safety and om trading

*Re-driven in part 2026-12-25 (nightly) on merged main, tree `05f508633` (origin/main, v0.513.0+internal), guest lane on 18120, no venue contacted. `trading status` (`Trading: on`, `Position: none open`, `Order: none resting`), `trading stop` (`Trading is stopped.` / `Resume: om trading resume`), the `Trading: stopped since …` row on `om status`, `trading resume` refused off a terminal (exit 2 `Resuming needs a person at a terminal.`) and accepted at one after `Watches and manual orders can open positions again.`, and `trading close` refused off a terminal without `--yes` (exit 2). No drift. Not re-driven: orders, the order card, the daemon sweep. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261225/r1/` (`cli/`, `tui/`).*

*Verified: 2026-12-24 on branch `daryl/live-order-safety` (tree `81c0e73f6` over main `3c6a53392`, v0.513.0+internal), source CLI and source daemon on 18122, a stateful fake Hyperliquid on 18121, `om chat` on a scripted model on 18124. Merged as #3089 (`07e1bc183`). Driven again the same day on the installed binary built from main `9dbd14414d` (0.513.0+internal): every sub-feature below except the daily limit on a modify, plus the chat order and close cards and the daemon sweep, which settled the lost order in 5 minutes without sending it again. No real venue was contacted. Evidence: `http://127.0.0.1:8098/live-order-safety/r1/`*

A yes on a live order covers exactly what is sent, and one command stops
trading. The order card shows the stop and warns when liquidation comes first.
An order whose reply was lost is never sent twice. `om trading stop` refuses
new exposure and cancels opening orders; `om trading close` also closes every
position; `om trading resume` needs a person at a terminal; `om trading status`
lists positions, resting orders and orders with no answer.

## Sub-features

- `order-strict-fields`: a file or stdin order with an unknown field exits 1
  `om: brackets: unknown field "stop_loss"; use "stop_loss_px"`.
- `order-risk-rows`: `Stop-loss:` (`none` when absent) and `Liquidation:
  ~97.4, before your stop` at the terminal; `STOP` and `LIQUIDATION` in chat.
- `lost-reply`: the first order says `the order may be live; do not re-place`.
  The same market and side again is `blocked`, `previous_order_unresolved`,
  exit 3, for five minutes or until the venue answers.
- `lost-reply-settles`: with the daemon up, an order that never arrived becomes
  `error` in `om execute list` on the first sweep after 60 seconds (sweeps are
  five minutes apart), with `not_found_at_venue` in the log.
- `daily-limit`: a TWAP or a modify past the limit exits 1 `Past the daily
  limit: this adds $50000.00, and $0.00 of $10000 is used today. Nothing was
  sent.`
- `trading-stop`: no question. `Cancelled:` and `Left:` rows; exit 1 when
  anything is left. While stopped an opening order is `trading_stopped`, exit
  3, and a reduce-only order still goes out. `om status` gains a `Trading:` row.
- `trading-close`: asks once; in chat the card takes the count typed back. A
  wrong count sends nothing. Stops go once their market is flat.
- `trading-resume`: exit 2 without a terminal.
- `watch-leaves-orders`: `watch pause` and `watch remove` print `Resting on
  Hyperliquid: buy BTC (oid 1202).` and `Any BTC position from its orders stays
  open.`
- Live verification pending (tests only): the managed strategy's automatic
  close after a lost reply, a live watch's lost exit notice, Polymarket, a
  partly refused batch change, a strategy while stopped.

## How to get to it (user POV)

Run `om trading status`, `stop`, `close` or `resume` in a terminal, or ask for
the first three in `om chat`. Place an order with `om order place` or in chat.

## Driving it with control-om

Preconditions: never a real venue. `OM_HL_BASE_URL` sends every Hyperliquid
call to another address, and it must be set on each CLI call and on the lane.
The rig is `~/dev-notes-artifacts/om-agentic-trading-lessons/run-artifacts/live-order-safety/`.

1. `bun fake-hl.ts` listens on 127.0.0.1:18121. `GET /state` shows positions,
   orders, TWAPs and the actions received. `POST /control` takes
   `{"reset":true}`, `{"mode":"normal|lost|lost-but-landed|slow"}` and
   `{"refuseCancel":true}`.
2. Pair a fake account on a scratch home with `pair.ts`, copied into
   `packages/cli/test/`, run and deleted. Copy that home for each scenario: an
   unanswered order from one scenario blocks the next.
3. `lib.sh` holds `om`, `ctl`, `st` and `tty`. `tty y trading close` answers a
   prompt through `expect`.
4. `lost-but-landed`, place, `normal`, place again: the second is blocked and
   `/state` holds one position. `om trading status` shows `No answer:`.
5. `lost`, place, then run the daemon: after the second sweep `om execute list`
   reads `error` and `/state` still holds one `order` action.
6. Two positions, a stop and an opening order: `stop` cancels only the opening
   one, `close` ends with no positions and no orders.
7. `refuseCancel`, `stop` (exit 1, `Left:`), clear it, `stop` (exit 0).
8. Cards: `chat.sh` in a private tmux on `fake-model.ts`, then type `CALL
   trading_close {}`. The model loads the tool and calls it.

## Gotchas

- `installed/omi.sh` in the rig folder runs the installed binary under
  `sandbox-exec` with every address but localhost blocked, so no real venue is
  reachable. Scenes are in `installed/scenes.txt`, `scenes-2.txt`, `chat.txt`.
- A resting order is `--type limit --price`; there is no `--order-type`.
- Without `hyperliquid:network` in settings the CLI answers `Hyperliquid is not
  paired` even when the address is set.
- `om watch create` needs no venue; `seed-watch-order.ts` writes the receipts a
  live watch would have left.
- The liquidation figure is an estimate that ignores margin tiers.
