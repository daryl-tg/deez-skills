# Compose from a reference to your own data

*Re-driven in part 2026-12-23 (nightly), the refusals only, tree `442ad7834` (origin/main, v0.512.0+internal), guest lane on 18120 through `bootstrap.internal.ts` with a scripted model: `subject_ref_unreadable` (unpaired Hyperliquid positions, an unknown read, a bad watchlist id), `subject_ref_empty` (a folder with nothing in it) and `subject_refs_with_proposal`. No watch was built. Not re-driven: a reference that resolves and its card. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261223/r1/` (`cli/g-refusals.txt`)*

*Verified: 2026-12-09, origin/main `7c1800c67e` (#2972, v0.509.0), source lane on 18101 from a detached worktree, guest home with the LLM sign-in seeded under fresh keys by `formal-watch-compose`'s `bin/seed-vaults.ts` (live keys never copied; live `expires` unchanged), approval mode switched to "asks before every step" with shift+tab. `watch create nvidia --inbound --group Chips` and `watch create broadcom --inbound --group Chips`, then in `control-om om -- chat` (driven in tmux) "set up a news watch for big news on everything in my Chips folder": the model called `watch_kit`, then `watch_compose`, bound as `referenced: origin watches, label your folder Chips`; the card read `Chips` / `nvidia · broadcom` / `From: your folder Chips (2)` with 15 researched sources; `y` built watch `chips` (request verbatim, goals "Watch nvidia: big news" and "Watch broadcom: big news"). Then "watch for big news on my open hyperliquid positions" on the unpaired home: `✗ watch_compose … subject_ref_unreadable`, nothing built, the reply named `/setup` and offered to take coin names. Not driven: watchlist and Polymarket/Hyperliquid references with a paired account (a lane must not hold the chart account or venue keys), the `read` reference with picks. Evidence: http://127.0.0.1:8098/e2e-refs/r1/.*

A sentence that points at the person's own data ("my watchlist", "my open positions", "everything in my folder", "those three" after a read) reaches `watch_compose` as typed `subject_refs`; om reads the names itself and the card says where they came from.

## Sub-features

- **Folder and watches** (`{ref: "watches", group | ids}`): names are the watches' labels. Drivable on a guest lane.
- **Watchlist** (`{ref: "watchlist", id}`) and the composer-side watchlist read on a list cue: needs a chart account.
- **Positions** (`{ref: "positions", venue: hyperliquid | polymarket}`): needs the venue paired; unpaired answers `subject_ref_unreadable`.
- **A read this turn** (`{ref: "read", call_id, pick?}`): picks must be names that read's own reader extracts.
- **Refusals**, each a code at the head of the result line: `subject_ref_unreadable`, `subject_ref_empty` (`your folder Nosuch: it holds nothing. Tell the person; build nothing for it.`), `subject_ref_not_yours`, `subject_ref_pick_not_in_read` (both source), `subject_ref_out_of_reach`, `subject_ref_lists_not_subjects`, `subject_ref_too_many`, `subject_refs_unbound`, `subject_refs_with_proposal`.

## How to get to it (user POV)

In `om chat`, ask for a watch on something you hold or keep in om without naming it. The approval card shows a `From: <where> (N)` row under the subjects. It also says whether the watch's data and events are on (`DATA`, `EVENTS`; `agent/channels/order-approval.ts:996-1012`, source 2026-12-28). A reference om cannot read comes back as a sentence with the fix; nothing is built on the literal phrase.

## Driving it with control-om

1. `control-om up`; make the watches the ask will point at: `control-om om -- watch create nvidia --inbound --group Chips` (and a second).
2. Seed a model sign-in into the lane under fresh keys, only with well over an hour left on `om llm status` `expires`: `OM_SEED_CLI=<worktree>/packages/cli OM_SEED_DEST=<worktree>/.control-om/home-18101/accounts/guest bun ~/.claude/skills/formal-watch-compose/bin/seed-vaults.ts` (with `OM_VAULT_KEY` and `OM_HOME` unset). `control-om om -- llm status` reads `usable`.
3. `tmux new-session -d -s e2e -x 170 -y 55 "cd <worktree> && control-om om -- chat"`; shift+tab (`tmux send-keys -t e2e BTab`) until the footer reads "auto-approve off · asks before every step", or the card is auto-approved and never shown.
4. Send the ask; wait until "finding sources" clears (about 1 to 2 minutes); capture with `tmux capture-pane -p -t e2e -S -400`.
5. Assert the card's `From:` row, answer `y`, then `control-om om -- watch list --format json` shows the new watch; ask the unpaired positions sentence and assert `subject_ref_unreadable` with no new watch.
6. Teardown: `tmux kill-session`, `control-om down`, delete `.control-om/home-18101` (it holds the seeded sign-in).

### The refusals with a scripted model (added 2026-12-23)

No sign-in is needed. Start the stand-in described in [self-hosted-models.md](self-hosted-models.md) (`one-slot-gate`: its `/props` needs `build_info` and four slots), and script one turn per reference: first a `tool_search` call, then `watch_compose` with `request` and `subject_refs`, then a closing text. Run `control-om om -- chat --once "<ask>"` with the same `OPENMARKET_LLM_*` variables as the lane, and read the refusal from the tool row of the model's next request. References to try: `{"ref":"positions","venue":"hyperliquid"}`, `{"ref":"read","call_id":"nope"}`, `{"ref":"watches","group":"Nosuch"}`, `{"ref":"watchlist","id":"1"}`, and `subject_refs` beside `proposal`. `watch list` must not grow.

## Gotchas

- The lane's new watch judges and runs its daily web leg on the copied sign-in, which spends on the operator's plan (the run showed "Chips is 11% of what om spent on your Claude week"): tear down as soon as the evidence is captured.
- The lane dashboard is the stub bundle (`dashboard dist present (693 bytes)`), so there is no dashboard frame; render the tmux captures into a page (with `<meta charset="utf-8">`) and screenshot them through Aside.
- A copy whose token is near expiry can refresh inside the lane and rotate the live refresh token: wait for the daemon's own refresh, then seed.
