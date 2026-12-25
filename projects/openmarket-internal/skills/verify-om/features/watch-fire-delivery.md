# Which fires and which om notices reach a channel

*Re-driven 2026-12-26 (nightly), tree `f0a3a766d` (origin/main, v0.513.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper), a webhook channel `desk` on a local stub: the pairing test post, a routine item `held for the summary at 08:00`, a major item sent at once, and one 8 hours old sent with `Late: 8 h old`. No drift. From source: the daily summary can also carry end-date lines and one checkup suggestion (`runner/watch-engine/daily-send.ts`). Not driven: the 08:00 send, `--send each`. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261226/r1/` (`cli/30-*`).*

*Re-driven on main 2026-12-15 (nightly), tree `97744ed86` (origin/main, v0.511.0+internal; #2973, #2994 and #2995 merged), one bare lane on 18140 through `bootstrap.internal.ts` (PR #24's wrapper from a scratch copy, pinned Bun 1.4.3, dummy data key, dead service URLs), the stand-in model on 18143 for the daemon, and a webhook channel `desk` posting to a capture server on 18141. Driven: `major-now` (the routine row `held for the summary at 08:00`, the major sent alone a second after its push), `summary-default` (`Sends: one summary a day at 08:00` on a new inbound watch), `--send each` (the held row sent as `deskA · 1 new`, then each item alone), `switched-off`, `late-major` (`Late: 8 h old`), `step-card` and `om deny`, one `is broken` needs-you notice, and the `daemon-was-down` notice for a simulated machine sleep. Not re-driven: `sweep`, `missed-major`, `quiet-breakthrough`, `run-message` with several items, `feed-tag-major`, `credit-line-once`, the 08:00 summary itself. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261215/r1/` (`cli/00-*` to `cli/28-*`).*

*Verified: 2026-12-08, branch `daryl/major-fires-first` at `bd78338b10` (not merged). Two bare guest lanes on 18171 and 18175, source build, pinned Bun 1.4.3, a placeholder data key, dead service addresses, a webhook channel `desk` posting to a local capture server, and a scripted stand-in model. Gallery `major-fires-first-20261208/r1`.*

A watch sends a major fire at once. Routine items wait for one summary a day. Of om's own notices, only the ones a person must act on reach a channel.

## Sub-features

- `major-now`: a major item on a watch that is on the daily summary reaches the channel at once. The routine item's history row reads `held for the summary at 08:00`. **Driven.**
- `summary-default`: a new watch with a judged source and no send choice prints `Sends: one summary a day at 08:00`. `om watch edit <watch> --send each` sends what was held and then each item. A rule-only or timer-only watch still reads `each update`. **Driven** for the inbound case.
- `run-message`: a per-item watch that reads several routine items in one run sends one message titled `<label> · N new` that lists every item with its link. A major item in that run is its own message. **Driven** with five feed items.
- `late-major`: a major item that arrives as catch-up or late sends when it is under 24 hours old, with the row `Late: N h old`. Older stays stored as `catch-up (not real-time)`. **Driven**, again on main 2026-12-15: `om event push … --severity major --occurred-at <8 h ago>` answered the note `occurred_at is behind this watch's live moment: stored as history, in source-time order, with no live notification`, and the channel still got the item with `8h ago` and `Late: 8 h old`.
- `missed-major`: a major item judged by a process with no notifier (an `om event push` while the daemon is stopped) stays pending and the daemon sends it on start. A major row the daemon finds unsent past the 5 minute live window carries the Late row. **Driven** for the push case; the Late row on recovery is test-only.
- `quiet-breakthrough`: a major item on a watch om holds quiet (`watch_hold:<id>`, reason `all_good`) is sent to the channel the hold names. The watch page reads `held · only major fires go to <channel> until you turn sending on`. **Driven** with a hold stored by hand.
- `switched-off`: a watch with `--no-notify` sends nothing, major included. The list reads `sending is off` and the page reads `major fires are not sent`. **Driven.**
- `sweep`: the first start of the build removes a stored `each` cadence from every watch and sends one notice, `Your watches now send one summary a day`, with the count, `Major fires: still sent at once` and `Per-item again: om watch edit <watch> --send each`. A second start sends nothing. **Driven** by clearing the settings row `watch_summary_default_sweep_at` on a stopped lane.
- `needs-you-notices`: a broken watch sends one message. `runner started` and `runner stopping` are recorded and sent nowhere (`om notis` shows `sends: []`). A fault whose wording changes sends no second message. **Driven.**
- `all-clear`: one row when a fault has been clean for an hour. **Pending**: no knob shortens the hour, and the stand-in model cannot write a summary.
- `daemon-was-down`: a machine sleep of 5 minutes or more while `om run` stays up (#2998, macOS) sends one notice titled `Your machine was asleep for <n> min`, body `Your machine was asleep from <from> to <to> (<n> min). While it slept: <n> updates on <n> watches; no steps ran, no money moved.` **Driven** on main 2026-12-15 with the simulated sleep clock ([daemon-lifecycle-and-health.md](daemon-lifecycle-and-health.md), `machine-sleep`). The daemon stopped for 10 minutes or more is **pending** on a lane.
- `stale-reading` notice. **Pending.**
- `step-card`: a step added with no yes opens one pending owner card within a minute (`[chain-card] <watch>: card opened for chain <id>` in the lane log). `om approvals show` prints `SENDS TO`, `COST` and `Question: Run "<step>" on every new row of "<watch>"?`. Later passes open no second card. `om deny` closes it and it is not asked again until the step changes. **Driven**, again on main 2026-12-15: `approvals list` reads `watch_arm Confirm unattended schedule` with the card's expiry 24 hours out, `COST: one fake run per row, your self-hosted model server`, and after `om deny` the lane log reads `[chain-card] <watch>: declined`.
- `step-card-yes`: a yes arms the chain. **Pending** on a lane: `om approve` from an agent harness answers `Answer it on its card`. Test `chain-card-drain.test.ts` covers it through the approval host.
- `step-card-messenger`: the card's copy in a paired Discord, Telegram or Slack chat. **Pending**: needs a real bot pairing.
- `step-terminal-line`: a money chain or a tool-calling step opens no card and sends `Waiting on you: <step> on <watch>` once. **Pending** on a lane.
- `missed-major-overnight`: a major row left unsent for more than 6 hours is still sent while the fire is under 24 hours old, and its `Late:` row gives the fire's age, not the time in the queue. **Pending** on a lane; `watch-engine-notify.test.ts` covers it.
- `judged-at-once`: a watch on a send cadence, or one om holds quiet, is judged at once. Only a watch the person switched off waits up to 30 minutes for a bigger batch. **Pending** on a lane; `watch-engine-held-gather.test.ts` and `watch-engine-shared-gather.test.ts` cover it.
- `step-answer-summary`: a step's answer on a routine item of a summary watch waits for 08:00. On a major item it sends at once. **Pending** on a lane; `step-hold.test.ts` covers it.
- `mute-ends-hold`: `om watch mute` on a watch om holds quiet removes the hold, so its major fires stop until `om watch unmute`. **Pending** on a lane; `watch-mute-folder.test.ts` covers it.
- `judge-fault-line`: a model fault the person must fix (refused credential, no model, a model the plan does not serve, an unread store) sends one line for the whole home, then `<watch>: the model is judging updates again` once. Quota, unreachable, slow and malformed stay in `om notis`. **Pending** on a lane beyond the first line, which the bare lane's dummy key already shows; `watch-engine-judge-fault-notice.test.ts` covers it.
- `housekeeping-quiet`: a new om build, the archive sweep, the library mirror, the relay outage card, a start after an unclean stop and alerts paused or resumed are recorded and sent nowhere. A crash is still sent. **Pending** on a lane; `notice-reach.test.ts` and `lifecycle-notifier.test.ts` cover it.
- `repair-told-once`: a repair that needs the person is told once while its fault stands, and again only when the fault cleared and came back. **Pending** on a lane; `watch-repairs.test.ts` covers it.
- `step-card-resume`: pausing a watch withdraws its pending step card, and resuming opens one again. A declined card is not asked again. **Pending** on a lane; `chain-card-drain.test.ts` covers it.
- `feed-tag-major`: a major item on an OpenFeed whose feed marks it not urgent (`openfeed_tier: digest`) sends at once with its card, on an each-update and a daily watch alike. Any other `digest` item still reads `held for the summary at 08:00 · not urgent`. **Pending** on a lane; `openfeed-tier.test.ts` and `watch-delivery-lane.test.ts` cover it. Seen live, see below.
- `credit-line-once`: a plan with a dead balance sends `<plan> is out of credit · top up to resume` once. A renewed 30 minute hold and a hold that ran out send nothing. `<plan> is back` follows only a call that succeeded. **Pending** on a lane; `plan-pressure-notice.test.ts` covers it. Seen live, see below.

### Seen on a live home, 2026-12-14

Read-only on the operator's own daemon, after #2973 (`939a130e30`), #2994 (`50bbe639dc`) and #2995 (`936c6f5a23`) merged. No lane, no change to a watch. Evidence is the home's `om notis` rows, its history rows and its log.

- `sweep`: the first start moved 34 watches (`[watching] summary default moved 34 each watch(es) to the summary`) and sent one notice. The second start sent none.
- Routine items: every accepted routine row read `held for the summary at 08:00 · not urgent` or `classifier notify=false`. None was sent alone in 478 judged items.
- `housekeeping-quiet`: `runner started`, the unclean-stop line, catch-up rows and a library save refusal were recorded with `sends: []`.
- `all-clear`: `✅ <watch> is working again`, body `<watch>: fixed after 9h`, delivered once to the watch's channel.
- `step-card`: the first pass logged `[chain-card] first pass: 25 chains already waiting, recorded as asked` and opened no card.
- `feed-tag-major`: before #2995 a `digest` major read `held for the summary at 08:00 · not urgent`. After it, a `digest` major on a watch with no send choice was judged at 05:50:15Z and sent at 05:50:16Z (`notified=1`, one channel).
- `credit-line-once`: before #2994 the home got 43 out-of-credit lines and 10 back lines in a day. After it, a hold renewed at 05:38:56Z and one that ran out at 05:08:54Z sent nothing.
- `repair-told-once`: the first start after #2973 told one standing repair again, because its fault code had changed from `source_lagging` to `provider_silent`. Expect one such line per watch on upgrade.

Not seen live: `late-major`, `missed-major`, `quiet-breakthrough`, the 08:00 summary of a moved watch, `step-card-yes`, `step-card-messenger`.

## How to get to it (user POV)

- Nothing to run. A new watch on feeds, pages or pushed items takes the daily summary and still sends major fires at once.
- `om watch edit <watch> --send each` for one message per run.
- `om watch edit <watch> --no-notify` to switch a watch off, major included.
- `om approvals list` to see a step waiting on a yes.

## Driving it with control-om

Scripts are in `~/dev-notes-artifacts/om-watch-discord-signal-noise/run-artifacts/rig/`.

| Port | Piece | Script |
|---|---|---|
| 18171, 18175 | lanes | `up.sh <port>`, `down.sh <port>` |
| 18172, 18176 | capture webhooks | `sink.ts` |
| 18173 | feed server | `feed.ts`, `mkfeed.py` |
| 18174 | stand-in model | `fake-model.ts` |

- Pair the channel with `om setup webhook --webhook-url http://127.0.0.1:<sink>/hook --allow-private-network --name desk --default`.
- Make a watch judge by severity with `om watch edit <watch> --classifier-mode accept_all`. Then `om event push <watch> --text … --severity major` grades major and the default grades routine. No model is needed.
- A push with `--occurred-at` more than 6 hours back lands as catch-up. That is the lane's way to reach `late-major`.
- A hold is the settings row `watch_hold:<watch id>` with `{"reason":"all_good","muted_by_hold":true,"held_at":<ms>,"channel":"desk","cohort":"<any>"}` on a watch with `--no-notify`.
- Add an unarmed step with `om watch action add <watch> --ai "…" --tools none --label <name>` from a CLI process that has no model configured. The daemon needs a model in its env, or the card is never opened.
- Drive logic belongs in bash script files. zsh does not word-split variables and `source` of a bash lib breaks its paths.

## Gotchas

- The lane runs the tree it booted with. Restart it after an edit.
- `om event push` takes the watch's slug. A watch created as `deskA` has the slug `deska`, and `event push deskA` exits 2 `not_found` `no inbound event watch: deskA`. `watch create` prints the slug.
- `om notis list` is not a command. `om notis` reads the rows, with `--watch`, `--kind`, `--scope` and `--format json`.
- The stand-in model cannot write the overview. About four minutes after the first item (two failed retries a minute apart), the watch reads `broken` with `summary stopped: the model's answers could not be read`, and one `⚠️ <watch> is broken` notice goes to the channel. Before that, `watch list` reads `summary catching up`. Both come from the rig, not from the product.
- A bare lane with a dummy model key sends `<watch> is broken … the credential was refused` to the channel. That is a real needs-you notice, not noise from the rig.
- The 5 minute live window is measured from the row's creation, so a pushed item with an old `--occurred-at` under 6 hours is live, with no Late row.
