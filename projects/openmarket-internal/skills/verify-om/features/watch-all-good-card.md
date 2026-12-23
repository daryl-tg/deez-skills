# The all-good card on the om chat main page

*Re-driven 2026-12-24 (nightly), tree `a7b07b678` (origin/main, v0.513.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`). Two seeded holds: `start-sweep`, `card`, `tune-first`, `yes`, `release-elsewhere`, no drift in those. **Drift fixed:** a held watch is not silent. A third watch, held for a real webhook channel, sent its major item to the channel and kept its routine one. Not driven: `after-first-read`, `stale-yes`, the owner-DM copy. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261224/r1/` (not published to 8098) (`cli/93-*`, `cli/b0-*` to `cli/c7-*`, `cli/g0-*` to `cli/g7-*`, `logs/stub2.log`).*

*Re-driven 2026-12-10 (nightly) on merged main: tree `bec52bac16` (origin/main, #2983, v0.510.0+internal), guest lane on 18160 through `bootstrap.internal.ts` with a fake openai-compatible model on 18162, `om chat` in a private tmux at 140x40. Three seeded holds (channel `webhook wh1`) gave three cards after one restart (`3 pending: 3 mcp`). `release-elsewhere`: `om watch unmute vag-release` while its card was up, ledger `withdrawn`, transcript `⌛ watch_unmute withdrawn · nothing ran`. `yes`: `✓ approved watch_unmute` and `watch_unmute · Sending to webhook wh1 · approved in om chat`, ledger `done`, the hold row gone. `tune-first`: `t` opened `tune vag-tune` with `what should it keep or drop?`, the row stayed `pending`, and the transcript read `⌛ watch_unmute left open · /approvals shows it again`. The card head read `QUIET  nothing pings webhook wh1 until y` (no `FIRST READ` row: the seeded holds had no opening read). Not driven: `after-first-read`, `stale-yes`, the owner-DM copy. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261210/r1/tui/`.*

*Verified: 2026-12-09, branch `daryl/all-good-card` tree `21183da60e` (on origin/main `12c9de0e9f`, v0.510.0; since merged as `bec52bac16`, #2983), bare lane on 18150 from source (dummy `OM_API_KEY`, every service URL at `http://127.0.0.1:9`), fake openai-compatible model on 18151, `om chat` in a private tmux at 140x40. Driven: `start-sweep`, `card`, `yes`, `release-elsewhere`, `tune-first`. Not driven live: `after-first-read` (needs a compose, which needs a real model; unit-tested in `packages/cli/test/watch-all-good-card.test.ts`), `stale-yes` (unit-tested), the owner-DM copy. Evidence: `http://127.0.0.1:8098/om-all-good-card/r1/`.*

A watch the compose creates with a channel starts held ("quiet until you say all good"): routine items stay home, and a major fire still goes to the channel at once (#2973). Once its first read settles, the daemon opens one owner approval card for the compose run, and om chat shows it on the main page: `Start sending <watch> to <channel>?`, with `y start sending` and `t tune the filter first`. Before this, the question reached only `/notis` when the read finished after the compose reply. Source: `packages/cli/src/runner/watch-engine/all-good-card.ts`, `hold.ts`, `first-read-notice.ts`.

## Sub-features

- `after-first-read`: `recordFirstReadDone` calls `askAllGood` when `allGoodDueAfterRead` says the run's question is due; one card per run (a folder asks after its last read).
- `start-sweep`: at daemon start, every held watch whose read settled and that has no `all_good_carded` mark gets one card per run. Live: two seeded holds, `om approvals list` went from `No pending approvals.` to two `watch_unmute Start sending <watch> to <channel>?` rows (listed as kind `mcp`).
- `card`: a `tool_call` owner row (`origin.surface: "daemon"`), tool `watch_unmute`, `meta.allGoodHold` with `watch_ids`, `channel`, `label`, `tune` and the head rows (`FIRST READ <n> kept, nothing sent` when the opening reads are still on record, `QUIET nothing pings <channel> until y`). Keys `y / enter`, `t`, `esc later`.
- `yes`: runs `watch_unmute`; transcript `watch_unmute · Sending to <channel> · approved in om chat`; the hold marker is deleted and `notify.enabled` is true.
- `release-elsewhere`: `om watch unmute`, the watch page's `y` or any save that turns delivery on withdraws the open card (ledger state `withdrawn`); the card leaves the main page.
- `tune-first`: `t` parks the card (still `pending`, back with `/approvals`) and opens the watch page with the tune field focused (`tune <watch> · what should it keep or drop?`); a folder opens the folder's tune field.
- `stale-yes`: a yes on a card whose watches are no longer held is refused at dispatch (`all_good_released`), settled line `Not started · nothing changed`.
- `held-major` (live 2026-12-24): while held, `watch show` says it correctly, `channel   held · only major fires go to desk until you turn sending on`. The card says `nothing pings <channel> until y`, which is not true for a major fire (README known gaps).

## How to get to it (user POV)

Make a watch in om chat that sends to a channel. When its first read is done, the card comes up on the main page. Answer `y` to start sending or `t` to tune first; `esc` keeps it for `/approvals`.

## Driving it with control-om

1. Bare lane plus fake model as in [chat-shell-mode.md](chat-shell-mode.md) step 1 (export `OM_LANE_PORT`).
2. Seed: `watch create <w> --inbound`, `watch mute <w>`, then insert the hold marker into the lane's `settings` table: key `watch_hold:<w>`, value `{"reason":"all_good","muted_by_hold":true,"held_at":<ms>,"channel":"discord #x","cohort":null}`, `updated_at` in seconds (NOT NULL). With `cohort: null` and no opening read the hold counts as settled.
3. `control-om down` then `up` with the same flags: the start sweep opens the cards. Check `control-om om -- approvals list`.
4. `om chat` in tmux (`tmux -L <name> new-session -d -s p -x 140 -y 40 "bash chat.sh"`); the card is on screen within ~10 s.
5. `send-keys y` / `t`; for `release-elsewhere`, run `control-om om -- watch unmute <w>` while the card is up. Read ledger state with `sqlite3 <lane home>/accounts/guest/om.sqlite "select id,state from approvals"`.
6. `held-major`: run a loopback webhook sink, `setup webhook --webhook-url http://127.0.0.1:<sink>/hook --allow-private-network --name desk --default`, `watch create heldw --inbound --notify-channel desk`, `watch edit heldw --classifier-mode accept_all`, `watch mute heldw`, then the hold row with `"channel":"desk"`. `event push` one plain item and one with `--severity major`. Only the major reaches the sink.

## Gotchas

- The sweep runs only at daemon start; a hold seeded into a running lane gets no card until a restart.
- The lane's `settings` table needs `updated_at`; an insert without it fails with `NOT NULL constraint failed`.
- `om approvals list` labels these `tool_call` rows `mcp`.
