# Watch sunset: a watch that finishes on its end date

*Driven 2026-12-23 (feature run, PR #3066, branch `daryl/watch-sunset` at `4e26305a0`, unmerged), source lane on 18101 from the feature worktree with pinned Bun 1.4.3, `OM_API_KEY=lane-person1`, every om service URL dead except an identity stub on 18122, publishing to a registry source lane on 18120 that carried the registry change. Driven: an end date set by `om watch checkup ends`, `closing · 1 open position`, an open after the cutoff skipped as `watch_ended`, the lot's own exit, the sunset pause about two minutes later, `ended Dec 22`, an unpublished ended watch's `om watch archive` fix run as shown, a real `om watch share --recipe-only` carrying `ends_on`, and the trading record PUT carrying `lifecycle`. Not driven: the `ask_end` checkup row (needs a resolved Polymarket condition source), the daily summary line. Evidence: `http://127.0.0.1:8098/watch-sunset/r1/`.*

A watch can carry an end date (`watch_end_dates.ends_on`, set at compose or with `om watch checkup ends <watch> <YYYY-MM-DD>`). From the first instant of the next day in the watch's zone (its first timer source's `tz`, else the machine zone) it opens nothing new, keeps settling what it holds, then sunsets.

## Sub-features

- **Entry cutoff** (source: `runner/watching/end-cutoff.ts`): an opening order gets the cutoff as `expires_at` (`cap_refused: expired`, a quiet no-action); a paper book skips with `watch_ended` (`om watch history <w> --kind step` shows reason `watch_ended`); a target step opens nothing and still reduces. Close-only legs and the paper exit lane are untouched (live).
- **Closing** (live): `<label> · closing · 1 open position` on `watch show` and `watch list`, `closing · nothing open` after the last lot settles. Every part row repeats the state, as the paused state does. A real-money watch reads `closing · confirm you are flat` with fix `om watch pause <w>` (source).
- **Sunset lane** `watch-sunset` (housekeeping interval, 5 min): pauses a paper watch past its cutoff with no open lot, as a version with reason `sunset`, and stamps `sunset_at`; the lane log reads `[watching] sunset paused 1` (live, 05:13:36Z after a 05:11Z exit). A resumed watch is not paused again; a new end date clears the stamp (source). Never pauses a real-money watch (source).
- **Ended** (live): `<label> · ended Dec 22`. Fix `om watch archive <w>` when the watch is not published (driven: the exact command archived it); no fix when published, so the record stays up.
- **Checkup** (source): `ask_end` asks `All 9 markets resolved. Did this end Dec 11?` when every market condition source resolved and no end date is stored; `finished` and `ask_end` reach broken and money-reaching watches; `finished` offers pause where archive would refuse.
- **Registry** (live): a share carries the recipe's `ends_on` (read in the published tarball's `watches/<slug>.json`); the record push carries `lifecycle {state, ends_on, open_positions}` and pushes on a lifecycle change (`[trading-record-push] PUT ... 200` in the same second as the sunset). Both fields are dropped, never refused, for a registry below contracts 5.91.0 (source).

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

For the registry half, boot the registry lane as in verify-om-registry's watch-pack map, start the om lane with `--env OM_API_KEY=<static token> --env OM_REGISTRY_URL=<registry lane>`, answer `POST /auth/validate-api-key` with `{userId, username}` from a stub on an agent port (`OM_AUTH_BASE_URL`), and share with `om watch share <w> --recipe-only --yes --accept-terms`.

## Gotchas

- `om watch archive` takes no `--yes`.
- The registry lane keeps packages in memory: restarting it loses them; reshare.
- A source lane runs the tree at boot; status is computed by the CLI process, which runs the current tree.
