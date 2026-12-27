# Watch checkup: one suggested change a watch

*Re-driven in part 2026-12-28 (nightly), tree `afc721de1` (origin/main, v0.513.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`): `watch checkup ends` with a past date, and the first live `watch_edit_source_ambiguous`. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261228/r1/` (`cli/18-sunset.txt`, `cli/20-mute-goal.txt`).*

*Re-driven 2026-12-27 (nightly), tree `5a3056f21` (origin/main, v0.513.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`), watches backdated with the rig file. The daily pass logged `watch_checkup {"checked":8,"open":3,…}`; `drop` and `goal` were raised; `no`, a second `no`, `ends` with a past date, a bad date and `never`, and `--stats`. A past end date closed the watch before the suggestion showed (below). Not driven: `ask_end`, `slower_search`, `filter`, the page keys, the summary lines. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261227/r1/` (`cli/10`, `cli/17`, `cli/29`, `cli/30`).*

*Re-driven 2026-12-17 (nightly), tree `c6f2c084d` (origin/main, v0.511.0+internal), first nightly drive, lane on 18140 with backdated watches seeded from `packages/cli/test/_watch-checkup-rig.ts`. The boot pass logged `watch_checkup {"checked":5,"open":3,…}` and raised `drop`, `goal` and `finished`. On the watch pages `g` then `y` stopped the useless source, `g` on the goal opened its `AI filter` line for editing, `n` hid the finished one. The next pass counted the yes. Every wrong input and the off switch. Not driven: `slower_search` (the seeded search needs a sign-in with hosted search), `filter`, the two summary lines. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261217/r1/` (`cli/06`, `cli/07`, `cli/28`, `tui/23` to `tui/30`).*

*Verified: 2026-12-16, PR #3010 (merged as `64b53a2d0`, same tree as the driven tip `05ff7279d`), source lane on 18101, guest home with a model sign-in under fresh keys. The daemon's own pass logged `watch_checkup {"checked":3,"open":3,...}` and raised all three kinds. On the watch page `g` then `y` moved the search from 1800 to 86400 and nothing else; with an OKed ai step the card said `Steps stop until you OK them again`, the chain closed at the yes, and `a` then `y` made it active again; `n` hid the suggestion (`dismissed`). Chat answered "can my watches be any cheaper?" from `watch_checkup`. "watch Black Friday 2027 deals on TVs" showed `Ends: 26 Nov 2027`. Not driven: the summary line on a real channel (read through the real writer in a temp home), the line a week after a yes in a lane. Evidence: http://127.0.0.1:8098/watch-checkup/r1/ and /r2/.*

Once a day om looks at each running watch with fixed rules and keeps at most one suggestion on it. No model call finds or words it.

## Sub-features

- **Rules,** for a running watch at least 14 days old (`finished` and `ask_end` have no minimum age). One suggestion a watch, the costliest first:
  - `slower_search`: a paid search, run more than once a day, keeps something in fewer than half its runs over 14 days, and costs $1 a day or more (or runs 8 times a day with no price). The new pace is 3, 6, 12 or 24 hours.
  - `keeps_nothing`, one source: 50 or more items judged and none kept in 30 days, at $0.10 a day or more, while another source keeps something. A source you own or poll gets `fix the filter on <source>`, any other `drop <source>`.
  - `keeps_nothing`, whole watch: 50 or more judged, none kept by any source, watch 30 days old: `change what it looks for`, with the last reason an item was turned away.
  - `finished`: three or more days past the watch's end date: `archive it, it ended 10 Dec 2026`. A watch that reaches money reads `pause it, …` (source).
  - `ask_end` (source): no end date, and every market the watch follows has resolved: `The market resolved. Did this end Dec 11?` The yes is `om watch checkup ends <watch> <that date>`. `--stats` counts it as `End date asked`.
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
5. Without a paid search: stop the lane and run a script with `OM_HOME` at the lane root that calls `saveWatch`, `seedRejections` and `seedItems` from that rig file, with feed addresses on a local stub (`OM_FEED_ALLOW_LOOPBACK=1`). A `drop` needs a second source with a kept item. `control-om om -- watch checkup ends <watch> <a past date>` makes `finished`, but not at once: the watch reads `closing · nothing open`, within about 5 minutes the log says `[watching] sunset paused 1`, and the status is `ended Dec 20 · om watch archive <watch>`. Run `om watch resume <watch>` to see the suggestion. The model stand-in must answer the item judge with valid JSON, or the watches read broken and get no suggestion.
6. For the steps row, attach an ai step with `"channels":[]` and `om watch arm` it after the backdating.

## Gotchas

- A watch younger than 14 days, with a broken source, or that reaches money gets no suggestion, except the two about its end.
- `watch.checkup off` does not stop an end date from pausing the watch.
- Remove an X source while the free mirror is down, or the watch reads broken.
- Backdating `created_at` orphans an existing step file: remove the step and add it again.
- `ends <watch> 10-12-2026` is `Input validation failed — ends_on: Invalid ISO date`, exit 2; `no` on a watch with nothing open is `<label> has no open suggestion.`, exit 2; a near name is refused with the exact one to use.
- The pass runs at first start, so a fresh lane has used its day before anything is seeded.

## Goal edits and the judge

*Re-driven 2026-12-18 (nightly), tree `9ab251b4a` (origin/main, v0.511.0+internal; #3019 merged as `571e87dce`), first drive on main. Sandboxed lane on 18140 through `bootstrap.internal.ts` with a scripted judge on 18143 that keeps an item only when the prompt carries the words `any date`. Driven: steps 1 to 3 (the December item `irrelevant` under the seeded request, then kept under the edited goal, the waiting item too), the shrink refusal, the shared goal on two sources, a named source's own goal, `watch show`, the share carrying both goals and its refusal for a long request, and the dashboard row. Not driven: the page editor (it opens only from a checkup `goal` suggestion), the digest v8 stop of an OKed step (test only: `watch-edit-goal.test.ts`). Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261218/r1/` (`cli/01` to `cli/04`, `tui/01`, `01-watches.png`).*

*Verified: 2026-12-17, PR #3019 (then open, branch `daryl/watch-goal-edit`), source lane on 18101. Evidence: http://127.0.0.1:8098/watch-goal/r1/.*

The judge reads the watch's `goal`, then its `request`, then the source's words. Before #3019 `om watch edit --goal` wrote only the last, so a composed watch printed a goal nobody judged by.

- **Where `--goal` lands.** On a watch with a `goal` or `request` (one made from a sentence) and no model-run source, `--goal` alone sets `goal` and copies it to every judged source; it also clears `sources_judged_by_own_goal`. `--source-name <name>` (or `--source-id`) with `--goal` on one of several sources changes that source only and adds its id to `sources_judged_by_own_goal`. A watch with no `goal` or `request` keeps the old behaviour: the words go to the source's `instruction.user_goal` only.
- **Text.** The edit prints `Goal: <goal>`, or `Goal (@{<source>}): <goal>` when one source was named or the watch has one source. `om watch show` prints `Goal: <shared>; <source>: <its own goal>`, and the dashboard's Watches row shows the same line.
- **Refusals.** A goal under half the length of the current one is `watch_goal_shrink` (`The new goal is under half the length of the current one (10 characters against 40).`), exit 2, unless `--replace`. Two goal-carrying sources and no shared goal is `watch_edit_source_ambiguous` (live 2026-12-28): `Watch '<w>' has 2 goal-carrying sources ("alpha", "beta"); say which one these fields land on.`, exit 2; `--source-name beta` then edits that one (`Goal (@{beta}): …`).
- **Share.** A recipe share carries each source's own goal (`--with-recipe --dry-run` prints `<label>: <shared>; <source>: <own>`). When the shared words do not fit a source (a request over 4,000 characters) or the copy has blanks, it refuses: `om: 'Long ask' has sources judged by goals of their own, and a request this long cannot carry both.` with `Give the whole watch one goal, then share again. Run om watch edit long-ask --goal "<what you want>" --replace.`, exit 2 (`share_goals_differ`). Following the hint lets the share through.
- **Steps.** The chain digest is version 8 and holds the judged words, so a goal edit closes an OKed step until it is OKed again; an unedited chain is re-stamped with no new yes (source and `watch-edit-goal.test.ts`).
- **Page.** A checkup `goal` suggestion with no source opens `What it looks for, on every source` on the watch page and saves with `replace` (source, `watch-page-actions.ts` `editGoal`). A source's `AI filter` row edits that source's words.

1. `control-om om -- watch create "Storm warnings" --inbound --goal "... 8 to 11 November 2026 only"`, then with the lane down add the same words as `request` in the watch file.
2. `control-om om -- event push storm-warnings --id a1 --title ... --text ...` with a December storm. The row reads `irrelevant`.
3. `control-om om -- watch edit storm-warnings --goal "Any storm warning, on any date"`, push again, and the row is kept. Read `rationale` in `watch_history`, not the printed goal.
4. Multi-source: `watch source add storm-warnings --source feed:<stub>/rss.xml --name wire`, then `watch edit storm-warnings --goal "…" --replace` (both sources take it) and `watch edit storm-warnings --source-name wire --goal "…" --replace` (the file gains `sources_judged_by_own_goal`).
5. The share refusal: a second watch with two sources, the lane down, a `request` of about 4,900 characters written into its file, then `--source-name wire --goal … --replace` and `watch share <watch> --with-recipe --dry-run`. No registry is needed for the refusal; a registry stand-in that answers `/v1/health` keeps the notes short.
6. A scripted judge must answer `{"items":[{"item_id","echo","outcome","confidence","rationale","notify"}]}`; with no `confidence` every answer is refused (`watch_classifier_invalid_result`) and the item waits for a retry.

A seed script that uses the test rig takes `OM_HOME` as the lane root, not `accounts/guest`, or it writes a second nested home.
