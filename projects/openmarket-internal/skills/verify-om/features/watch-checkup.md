# Watch checkup: one suggested change a watch

*Verified: 2026-12-16, PR #3010 (open, branch `daryl/watch-checkup`, tip `05ff7279d` on main `d3ef3f106`, v0.511.0), source lane on 18101, guest home with a model sign-in under fresh keys. The daemon's own pass logged `watch_checkup {"checked":3,"open":3,...}` and raised all three kinds. On the watch page `g` then `y` moved the search from 1800 to 86400 and nothing else; with an OKed ai step the card said `Steps stop until you OK them again`, the chain closed at the yes, and `a` then `y` made it active again; `n` hid the suggestion (`dismissed`). Chat answered "can my watches be any cheaper?" from `watch_checkup`. "watch Black Friday 2027 deals on TVs" showed `Ends: 26 Nov 2027`. Not driven: the summary line on a real channel (read through the real writer in a temp home), the line a week after a yes in a lane. Evidence: http://127.0.0.1:8098/watch-checkup/r1/ and /r2/.*

Once a day om looks at each running watch with fixed rules and keeps at most one suggestion on it. No model call finds or words it.

## Sub-features

- **Rules:** a paid search that runs more often than it finds anything; a whole watch that keeps nothing (change its goal); a source that keeps nothing and costs $0.10 a day or more; a watch past its end date.
- **Surfaces:** `om watch checkup` (`no <watch>`, `ends <watch> <date|never>`, `--stats`), `om watch show`, the watch page (`g`, `n`), chat, one line in the day's first summary, one line a week after a yes.
- **End dates:** `Ends:` on the compose card, stored in `watch_end_dates`, never in the watch file.
- **Off switch:** `om config set watch.checkup off`.

## How to get to it (user POV)

Open a watch in `/watches`. A suggestion sits under STATUS with `g` to do it and `n` to hide it. `om watch checkup` lists them all.

## Driving it with control-om

1. `control-om up`, then seed a sign-in as in [watch-compose-references](./watch-compose-references.md).
2. `control-om om -- watch "Counter-Strike 2" --source https://store.steampowered.com/feeds/news/app/730/ --intent "player counts" --search web --every 30m --silent -y` makes a real paid search (about $0.50).
3. `control-om down`. Set the watch file's `created_at` 45 days back, then seed `llm_rounds` (lane `search`) and `watch_history` with `seedRounds` and `seedItems` from `packages/cli/test/_watch-checkup-rig.ts`, run with `OM_HOME` set to the lane root.
4. `control-om up`, delete the `watch_checkup_at` row from `settings`, and wait up to 5 minutes for a new `watch_checkup` line in `agent.log`.
5. For the steps row, attach an ai step with `"channels":[]` and `om watch arm` it after the backdating.

## Gotchas

- A watch younger than 14 days, with a broken source, or that reaches money gets no suggestion. Remove an X source while the free mirror is down, or the watch reads broken.
- Backdating `created_at` orphans an existing step file: remove the step and add it again.
- The pass runs at first start, so a fresh lane has used its day before anything is seeded.
