# A watch's events on its chart

`om` sends a watch's major events and its upcoming dates to the relay list beside its feed. Off until the person says yes, once per watch. Branch `daryl/watch-event-track`, `286c8ab26`, not merged.

## Sub-features

- `events-cli`: `om watch events <watch> [on|off]`. Typing `on` is the yes.
- `events-create-card`: `c` on the creation card turns EVENTS on or off, `y` creates. Terminal only.
- `events-page`: `Events on chart` in the watch page's settings asks once, then flips freely.
- `events-lane`: sends, resumes after a kill, clears when off, withdraws tuned-out events.
- `events-dates`: a weekly web search on the home's own model for upcoming dates.

## Driving it

1. Relay rig as in verify-kiyotaka `feed-events.md`.
2. Lane files: `~/Documents/dev-notes/chart-watch-events/run-artifacts/rig/`. `env.sh` points every service at a dead address and `OM_LEDGER_ORIGIN` at the rig; `box.sb` is a sandbox that allows only the lane's local ports. `seed.ts` makes the `priya` home and watch.
3. `addmajor.py <db> <from> <to>` commits real majors into the journal of `state/home-<port>/accounts/priya/om.sqlite` (not `llm/om.sqlite`). `date.ts` admits an upcoming date.
4. `om watch events <watch> on`, then read the relay's list. `hosted` in `fns.sh` counts it by origin.

## Seen 2026-12-16 (branch, sandboxed lane)

- 132 majors sent in 2 requests. `kill -9` with 100 stored: the restart sent the other 46 of 146, none twice.
- An event the owner removed on the chart stayed removed after a restart. Off cleared the list, also when the relay was down at the time.

## Gotchas

- Run `om` calls with `</dev/null`.
- Pending: the date search against a real model (`run-artifacts/unit-6-live-dates.sh`), the creation card through a full chat turn, and a chart created on yes (needs the chart service).
