# Which fires and which om notices reach a channel

*Verified: 2026-12-08, branch `daryl/major-fires-first` at `bd78338b10` (not merged). Two bare guest lanes on 18171 and 18175, source build, pinned Bun 1.4.3, a placeholder data key, dead service addresses, a webhook channel `desk` posting to a local capture server, and a scripted stand-in model. Gallery `major-fires-first-20261208/r1`.*

A watch sends a major fire at once. Routine items wait for one summary a day. Of om's own notices, only the ones a person must act on reach a channel.

## Sub-features

- `major-now`: a major item on a watch that is on the daily summary reaches the channel at once. The routine item's history row reads `held for the summary at 08:00`. **Driven.**
- `summary-default`: a new watch with a judged source and no send choice prints `Sends: one summary a day at 08:00`. `om watch edit <watch> --send each` sends what was held and then each item. A rule-only or timer-only watch still reads `each update`. **Driven** for the inbound case.
- `run-message`: a per-item watch that reads several routine items in one run sends one message titled `<label> · N new` that lists every item with its link. A major item in that run is its own message. **Driven** with five feed items.
- `late-major`: a major item that arrives as catch-up or late sends when it is under 24 hours old, with the row `Late: N h old`. Older stays stored as `catch-up (not real-time)`. **Driven.**
- `missed-major`: a major item judged by a process with no notifier (an `om event push` while the daemon is stopped) stays pending and the daemon sends it on start. A major row the daemon finds unsent past the 5 minute live window carries the Late row. **Driven** for the push case; the Late row on recovery is test-only.
- `quiet-breakthrough`: a major item on a watch om holds quiet (`watch_hold:<id>`, reason `all_good`) is sent to the channel the hold names. The watch page reads `held · only major fires go to <channel> until you turn sending on`. **Driven** with a hold stored by hand.
- `switched-off`: a watch with `--no-notify` sends nothing, major included. The list reads `sending is off` and the page reads `major fires are not sent`. **Driven.**
- `sweep`: the first start of the build removes a stored `each` cadence from every watch and sends one notice, `Your watches now send one summary a day`, with the count, `Major fires: still sent at once` and `Per-item again: om watch edit <watch> --send each`. A second start sends nothing. **Driven** by clearing the settings row `watch_summary_default_sweep_at` on a stopped lane.
- `needs-you-notices`: a broken watch sends one message. `runner started` and `runner stopping` are recorded and sent nowhere (`om notis` shows `sends: []`). A fault whose wording changes sends no second message. **Driven.**
- `all-clear`: one row when a fault has been clean for an hour. **Pending**: no knob shortens the hour, and the stand-in model cannot write a summary.
- `stale-reading` and `daemon-was-down` notices. **Pending.**
- `step-card`: a step added with no yes opens one pending owner card within a minute (`[chain-card] <watch>: card opened for chain <id>` in the lane log). `om approvals show` prints `SENDS TO`, `COST` and `Question: Run "<step>" on every new row of "<watch>"?`. Later passes open no second card. `om deny` closes it and it is not asked again until the step changes. **Driven.**
- `step-card-yes`: a yes arms the chain. **Pending** on a lane: `om approve` from an agent harness answers `Answer it on its card`. Test `chain-card-drain.test.ts` covers it through the approval host.
- `step-card-messenger`: the card's copy in a paired Discord, Telegram or Slack chat. **Pending**: needs a real bot pairing.
- `step-terminal-line`: a money chain or a tool-calling step opens no card and sends `Waiting on you: <step> on <watch>` once. **Pending** on a lane.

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

## Traps

- The lane runs the tree it booted with. Restart it after an edit.
- A bare lane with a dummy model key sends `<watch> is broken … the credential was refused` to the channel. That is a real needs-you notice, not noise from the rig.
- The 5 minute live window is measured from the row's creation, so a pushed item with an old `--occurred-at` under 6 hours is live, with no Late row.
