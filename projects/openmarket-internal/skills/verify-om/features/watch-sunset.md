# Watch sunset: a watch that finishes on its end date

*Re-driven 2026-12-28 (nightly), tree `afc721de1` (origin/main, v0.513.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`): **the paper half on main for the first time**. A judge-fed book watch with one open lot, given a past end date, read `closing · 1 open position` on every row; the next opening signal was skipped, history reason `watch_ended`; `paper reset --yes` emptied the account and the row read `closing · nothing open`. Not re-driven: the pause itself, `ended`, the lot's own exit, the registry. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261228/r1/` (`cli/18-sunset.txt`, `cli/19-ended.txt`).*

*Re-driven 2026-12-24 (nightly), tree `a7b07b678` (origin/main, v0.513.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`). First drive on main (#3066 merged as `9eed6ddab`). Driven: `checkup ends <w> <past date>` (`sale: ends 22 Dec 2026`), `closing · nothing open` at once on every part row and in `watch list`, a daemon restart whose first pass logged `[watching] sunset paused 1`, a second watch paused by the five-minute pass of a running daemon, `sale · ended Dec 22 · om watch archive sale`, `never` (`has no end date`), a bad date (exit 2), `resume` and `archive`. **Drift fixed:** the pause covers any watch with no real-money step, not only paper ones, and the time zone rule. Not driven: a paper position, the registry half. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261224/r1/` (not published to 8098) (`cli/81-*` to `cli/92-*`, `cli/a2-*`, `cli/a3-*`, `cli/a6-*`).*

*Driven 2026-12-23 (feature run, PR #3066, branch `daryl/watch-sunset` at `4e26305a0`, unmerged), source lane on 18101 from the feature worktree with pinned Bun 1.4.3, `OM_API_KEY=lane-person1`, every om service URL dead except an identity stub on 18122, publishing to a registry source lane on 18120 that carried the registry change. Driven: an end date set by `om watch checkup ends`, `closing · 1 open position`, an open after the cutoff skipped as `watch_ended`, the lot's own exit, the sunset pause about two minutes later, `ended Dec 22`, an unpublished ended watch's `om watch archive` fix run as shown, a real `om watch share --recipe-only` carrying `ends_on`, and the trading record PUT carrying `lifecycle`. Not driven: the `ask_end` checkup row (needs a resolved Polymarket condition source), the daily summary line. Evidence: `http://127.0.0.1:8098/watch-sunset/r1/`.*

A watch can carry an end date (`watch_end_dates.ends_on`, set at compose or with `om watch checkup ends <watch> <YYYY-MM-DD>`). From the first instant of the next day in the watch's zone (its first timer source's `tz`, UTC when that timer names none, the machine zone when it has no timer) it opens nothing new, keeps settling what it holds, then sunsets.

## Sub-features

- **Entry cutoff** (source: `runner/watching/end-cutoff.ts`): an opening order gets the cutoff as `expires_at` (`cap_refused: expired`, a quiet no-action); a paper book skips with `watch_ended` (`om watch history <w> --kind step` shows reason `watch_ended`); a target step opens nothing and still reduces. Close-only legs and the paper exit lane are untouched (live).
- **Closing** (live): `<label> · closing · 1 open position` on `watch show` and `watch list`, `closing · nothing open` after the last lot settles. Every part row repeats the state, as the paused state does. A real-money watch reads `closing · confirm you are flat` with fix `om watch pause <w>` (source).
- **Sunset lane** `watch-sunset` (housekeeping interval, 5 min): pauses any watch past its cutoff that has no real-money step and no open lot (live 2026-12-24 on an inbound watch with no money step at all), as a version with reason `sunset`, and stamps `sunset_at`; the lane log reads `[watching] sunset paused 1` (live, 05:13:36Z after a 05:11Z exit). A resumed watch is not paused again (live: the next pass, 19:35:08Z, left it running); a new end date clears the stamp (source). Never pauses a real-money watch (source).
- **Ended** (live): `<label> · ended Dec 22`. Fix `om watch archive <w>` when the watch is not published (driven: the exact command archived it); no fix when published, so the record stays up.
- **Checkup** (source): `ask_end` asks `All 9 markets resolved. Did this end Dec 11?` when every market condition source resolved and no end date is stored; `finished` and `ask_end` reach broken and money-reaching watches; `finished` offers pause where archive would refuse.
- **Registry** (live): a share carries the recipe's `ends_on` (read in the published tarball's `watches/<slug>.json`); the record push carries `lifecycle {state, ends_on, open_positions}` and pushes on a lifecycle change (`[trading-record-push] PUT ... 200` in the same second as the sunset). Both fields are dropped, never refused, for a registry below contracts 5.91.0 (source).
- **Words** (live 2026-12-24): `ends` prints `<label>: ends 22 Dec 2026`, `never` prints `<label>: has no end date`, and a bad date exits 2 with `ends_on: Invalid ISO date`. `watch create` has no end-date flag; a compose stores one from the plan and its card shows `Ends:` (source).
- **After a resume** (live 2026-12-24): a resumed ended watch reads like any running watch, with no `ended` or `closing`, though it still opens nothing (source).

## How to get to it (user POV)

`om watch checkup ends <watch> <date>` on a watch that trades on paper, then `om watch show <watch>`.

## Driving it

```bash
control-om om -- paper create sunset-acct --yes --format json            # note account.id
# import a watch with one inbound accept_all source and one paper book step (paper-accounts.md), then:
control-om om -- watch arm sunset-book --yes
control-om om -- event push sunset-book --text '{"op":"open","market":{"venue":"hyperliquid","coin":"BTC"},"side":"long","limit_price":200000,"exit":{"max_hold_secs":420}}'
control-om om -- watch checkup ends sunset-book <yesterday>              # closing · 1 open position
control-om om -- event push sunset-book --text '{"op":"open",...ETH...}' # step book: watch_ended
# wait for the exit, then up to one 5-minute lane pass:
control-om om -- watch show sunset-book                                  # ended <date>
```

Without paper (driven 2026-12-24, two minutes): `watch create sale --inbound`, `watch checkup ends sale <a past date>`, `watch show sale` (`closing · nothing open`), then `control-om down` and `up`. The first pass runs at boot, so `watch show sale` reads `ended <date>` at once.

For the registry half, boot the registry lane as in verify-om-registry's watch-pack map, start the om lane with `--env OM_API_KEY=<static token> --env OM_REGISTRY_URL=<registry lane>`, answer `POST /auth/validate-api-key` with `{userId, username}` from a stub on an agent port (`OM_AUTH_BASE_URL`), and share with `om watch share <w> --recipe-only --yes --accept-terms`.

## Gotchas

- `om watch archive` takes no `--yes`.
- The registry lane keeps packages in memory: restarting it loses them; reshare.
- A source lane runs the tree at boot; status is computed by the CLI process, which runs the current tree.
