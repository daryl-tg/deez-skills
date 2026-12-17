# Watch checkup: one suggested change a watch

*Re-driven 2026-12-17 (nightly), tree `c6f2c084d` (origin/main, v0.511.0+internal), first nightly drive, lane on 18140 with backdated watches seeded from `packages/cli/test/_watch-checkup-rig.ts`. The boot pass logged `watch_checkup {"checked":5,"open":3,…}` and raised `drop`, `goal` and `finished`. On the watch pages `g` then `y` stopped the useless source, `g` on the goal opened its `AI filter` line for editing, `n` hid the finished one. The next pass counted the yes. Every wrong input and the off switch. Not driven: `slower_search` (the seeded search needs a sign-in with hosted search), `filter`, the two summary lines. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261217/r1/` (`cli/06`, `cli/07`, `cli/28`, `tui/23` to `tui/30`).*

*Verified: 2026-12-16, PR #3010 (merged as `64b53a2d0`, same tree as the driven tip `05ff7279d`), source lane on 18101, guest home with a model sign-in under fresh keys. The daemon's own pass logged `watch_checkup {"checked":3,"open":3,...}` and raised all three kinds. On the watch page `g` then `y` moved the search from 1800 to 86400 and nothing else; with an OKed ai step the card said `Steps stop until you OK them again`, the chain closed at the yes, and `a` then `y` made it active again; `n` hid the suggestion (`dismissed`). Chat answered "can my watches be any cheaper?" from `watch_checkup`. "watch Black Friday 2027 deals on TVs" showed `Ends: 26 Nov 2027`. Not driven: the summary line on a real channel (read through the real writer in a temp home), the line a week after a yes in a lane. Evidence: http://127.0.0.1:8098/watch-checkup/r1/ and /r2/.*

Once a day om looks at each running watch with fixed rules and keeps at most one suggestion on it. No model call finds or words it.

## Sub-features

- **Rules,** for a running watch at least 14 days old. One suggestion a watch, the costliest first:
  - `slower_search`: a paid search, run more than once a day, keeps something in fewer than half its runs over 14 days, and costs $1 a day or more (or runs 8 times a day with no price). The new pace is 3, 6, 12 or 24 hours.
  - `keeps_nothing`, one source: 50 or more items judged and none kept in 30 days, at $0.10 a day or more, while another source keeps something. A source you own or poll gets `fix the filter on <source>`, any other `drop <source>`.
  - `keeps_nothing`, whole watch: 50 or more judged, none kept by any source, watch 30 days old: `change what it looks for`, with the last reason an item was turned away.
  - `finished`: three or more days past the watch's end date: `archive it, it ended 10 Dec 2026`.
- **Surfaces:** `om watch checkup` (`no <watch>`, `ends <watch> <date|never>`, `--stats`), `om watch show`, the watch page (`g`, `n`), chat, one line in the day's first summary, one line a week after a yes. Not over MCP: `watch_checkup` is not listed there.
- **Answers:** `no <watch>` prints `<label>: not suggested again for 60 days`. `--stats` counts yes, no and unanswered per rule; a yes counts at the next daily pass. With nothing open the list prints `Nothing to suggest.`
- **End dates:** `Ends:` on the compose card, stored in `watch_end_dates`, never in the watch file.
- **Off switch:** `om config set watch.checkup off`. `/healthz` then reads `watch-checkup` `inactive`, `watch.checkup is off`, at the loop's next turn (up to 5 minutes).

## How to get to it (user POV)

Open a watch in `/watches`. A suggestion sits under STATUS with `g` to do it and `n` to hide it. `om watch checkup` lists them all.

## Driving it with control-om

1. `control-om up`, then seed a sign-in as in [watch-compose-references](./watch-compose-references.md).
2. `control-om om -- watch "Counter-Strike 2" --source https://store.steampowered.com/feeds/news/app/730/ --intent "player counts" --search web --every 30m --silent -y` makes a real paid search (about $0.50).
3. `control-om down`. Set the watch file's `created_at` 45 days back, then seed `llm_rounds` (lane `search`) and `watch_history` with `seedRounds` and `seedItems` from `packages/cli/test/_watch-checkup-rig.ts`, run with `OM_HOME` set to the lane root.
4. `control-om up`, delete the `watch_checkup_at` row from `settings`, and wait up to 5 minutes for a new `watch_checkup` line in `agent.log`.
5. Without a paid search: stop the lane and run a script with `OM_HOME` at the lane root that calls `saveWatch`, `seedRejections` and `seedItems` from that rig file, with feed addresses on a local stub (`OM_FEED_ALLOW_LOOPBACK=1`). A `drop` needs a second source with a kept item. `control-om om -- watch checkup ends <watch> <a past date>` makes `finished`. The model stand-in must answer the item judge with valid JSON, or the watches read broken and get no suggestion.
6. For the steps row, attach an ai step with `"channels":[]` and `om watch arm` it after the backdating.

## Gotchas

- A watch younger than 14 days, with a broken source, or that reaches money gets no suggestion. Remove an X source while the free mirror is down, or the watch reads broken.
- Backdating `created_at` orphans an existing step file: remove the step and add it again.
- `ends <watch> 10-12-2026` is `Input validation failed — ends_on: Invalid ISO date`, exit 2; `no` on a watch with nothing open is `<label> has no open suggestion.`, exit 2; a near name is refused with the exact one to use.
- The pass runs at first start, so a fresh lane has used its day before anything is seeded.

## Goal edits and the judge

*Verified: 2026-12-17, PR #3019 (open, branch `daryl/watch-goal-edit`), source lane on 18101. Evidence: http://127.0.0.1:8098/watch-goal/r1/.*

The judge reads the watch's `goal`, then its `request`, then the source's words. Before #3019 `om watch edit --goal` wrote only the last, so a composed watch printed a goal nobody judged by.

1. `control-om om -- watch create "Storm warnings" --inbound --goal "... 8 to 11 November 2026 only"`, then with the lane down add the same words as `request` in the watch file.
2. `control-om om -- event push storm-warnings --id a1 --title ... --text ...` with a December storm. The row reads `irrelevant`.
3. `control-om om -- watch edit storm-warnings --goal "Any storm warning, on any date"`, push again, and the row is kept. Read `rationale` in `watch_history`, not the printed goal.

A seed script that uses the test rig takes `OM_HOME` as the lane root, not `accounts/guest`, or it writes a second nested home.
