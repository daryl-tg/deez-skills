# Calendar scheduling and polling windows

*Re-driven 2026-12-28 (nightly), tree `afc721de1` (origin/main, v0.513.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`). The occurrence recipe with no drift: push, list, show, select, revise, the no-op revise, `cocc_none`, `links`. Not re-driven: polling windows. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261228/r1/` (`cli/01-calendar.txt`).*

*Re-driven 2026-12-22 (nightly), tree `84ba691c6` (origin/main, v0.512.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`). The occurrence recipe with no drift: push, list, show, select, revise, the no-op revise, `cocc_none`, `links`. Not re-driven: polling windows. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261222/r1/` (`cli/60-cal.txt` to `cli/68-cal.txt`).*

*Re-driven 2026-12-13 (nightly), tree `2586b9c4fb` (origin/main, v0.511.0+internal), guest lane on 18160 through `bootstrap.internal.ts` (PR #24's wrapper). The whole review recipe on one minted occurrence (`cocc_86eecc95569e678dcae86ddb`): an empty `calendar list`, the `calendar_candidate` push (`delivery: daemon`), `list` (`scheduled`, `candidate`, revision 1), `show`, `select … --reason verify` (`change_seq` 2), `revise --status cancelled` (`changed: true`, revision 3), the same revise again (`Changed: nothing, it already states this`), `show cocc_none` exit 2 `calendar_occurrence_not_found`, `links watch calendar-probe` `{"links":[]}`, `watch window set` on the inbound source exit 2 `no_polling_block`, and `watch window list` `windows: []`. No drift. Not re-driven: a window on a polled feed source. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261213/r1/` (`cli/ca*`).*

*Re-checked 2026-11-22 (nightly), tree `01482928a5` (origin/main, v0.496.0+internal), guest lane on 18188 through `bootstrap.internal.ts`. `calendar list --format json` answered `{occurrences: [], events: [], truncated: false}`; `calendar show cocc_none` exits 2 `calendar_occurrence_not_found`, `No calendar occurrence cocc_none`, hint ``Run `om calendar list`.`` Not re-driven: a calendar source, selection, revision, polling windows. (`cli/34-calendar.out`, `cli/40-calendar-show.*`.) Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261122/r1/`*

*Re-driven 2026-11-15 (nightly), tree `5a4cb146d4` (origin/main, v0.495.0+internal), guest lane on 18185 started through `bootstrap.internal.ts`, booted with no guest 429. `calendar list` empty (JSON and `no occurrences`); `calendar show cocc_none` exit 2 `calendar_occurrence_not_found`; a `calendar_candidate` push on `calendar-probe` (`delivery: daemon`) admitted `cocc_fe0277f8…` (`scheduled`, `candidate`, revision 1); `show` carried `provider_occurrence_id verify-1115-occ`; `select` `selected` `change_seq 2`; `revise --status cancelled` `changed: true`, revision 3; the same revise again printed `Changed: nothing, it already states this`; `watch window set calendar-probe calendar-probe …` exit 2 `no_polling_block`; `watch window list` `windows: []`. Not re-driven: a window on a polled source. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261115/r1/` (`cli/07-calendar-*.txt`).*

*Re-driven 2026-11-11 (nightly), tree `0ad4768f66` (origin/main, v0.494.0), guest lane on 18181, booted with no guest 429. `calendar list --format json` on an empty home (`occurrences: []`, `events: []`, `truncated: false`). Not re-driven: polling windows. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261111/r1/`.*

*Re-driven 2026-11-10 (nightly), tree `c9bc93a355` (origin/main, v0.493.1), guest lane on 18143, booted with no guest 429. `calendar list` on a fresh home (`occurrences: []`). Windows and links are not re-driven. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261110/r1/` (`cli/cal-list.txt`).*

*Re-driven 2026-11-09 (scheduled maintenance), tree `0d3d29cd27` (origin/main, v0.493.0), bare lane on 18145 (dummy `OM_API_KEY`, dead service URLs) with a scripted fake model on 18144. `calendar list` `no occurrences` only; the push, select and revise were not re-driven. Evidence: `http://127.0.0.1:8098/verify-om-maint-20261109/r1/`.*

*Re-driven 2026-11-09 (nightly), tree `5bfa0ccf6` (origin/main, v0.492.0), guest lane on 18143, booted with no guest 429. `calendar list` empty only. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261109/r1/` (`cli/44`).*

*Re-driven 2026-11-08 (nightly), tree `5590b4d1c` (origin/main, v0.492.0), guest lane on 18141, booted in 2 s with no guest 429. `calendar list --format json` `{occurrences:[], events:[], truncated:false}`. Not re-driven: `calendar links`, the windows. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261108/r1/` (`cli/64`).*

*Re-driven 2026-11-07 (nightly), tree `05f450fc5` (origin/main, v0.492.0), guest lane on 18141, booted with no guest 429, reads only: `calendar list --format json` empty, `calendar links watch lane-probe --format json` `{"links":[]}`. Not re-driven: windows, polling. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261107/r1/` (`cli/78`, `cli/136`).*

*Re-driven 2026-11-06 (nightly), tree `50fcc594b` (origin/main, v0.492.0), guest lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), booted at 19:18Z with no guest 429, host load average 10 falling to about 3.3. A `calendar_candidate` push on `calendar-probe` admitted `cocc_e6078bf0…` (`scheduled`, `candidate`, revision 1); `select` `change_seq 2`; `revise --status cancelled --evidence-url …` `changed:true`, revision 3; `links watch calendar-probe` `[]`. Not re-driven: polling windows. Evidence: `http://127.0.0.1:8098/vom-nightly-20261106/r1/` (`cli/cal-*`).*

*Re-driven 2026-11-05 (nightly), tree `3a0ea623e` (origin/main, v0.492.0), guest lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), booted in 2 s at 19:19Z with no guest 429, host load average about 4.4. `event push calendar-probe --kind calendar_candidate --calendar-candidates '[…]'` → `cocc_425f6d03…` `scheduled`/`candidate`, revision 1; `revise --status cancelled` without `--evidence-url` exit 1 (`required option`), with it `changed:true`, revision 2; `select calendar-probe <cocc> --reason …` `selected`, `change_seq 3`; `links watch calendar-probe` `[]`. A push with no `--calendar-candidates` is accepted and admits nothing. Not re-driven: polling windows. Evidence: `http://127.0.0.1:8098/vom-nightly-20261105/r1/` (`cli/cal-*`).*

*Re-driven 2026-11-04 (nightly), tree `9acb5fb56` (origin/main, v0.491.0), guest lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), booted in 2 s at 19:19Z with no guest 429, host load average about 3.5. `watch create calendar-probe --inbound`; `event push … --kind calendar_candidate` (`delivery: daemon`) → `cocc_86eecc95…` `scheduled`/`candidate`; `show`, `select` (`selected`, `change_seq 2`), `revise --status cancelled` without `--evidence-url` exit 1 (`required option`), with it `changed:true`, revision 3, then `list` `cancelled`; `links watch calendar-probe` `[]`. Polling windows on the dashboard-authored feed (`src_799335a2a81e`): the policy stored, `--every 60s` exit 2 `every_sec … NaN`, `--every 60` → `win_7fc9eb0f…` `scheduled`, `list`, `cancel --source … --origin verify-window` `cancelled:true`, `list` `cancelled`. Evidence: `http://127.0.0.1:8098/vom-nightly-20261104/r1/` (`cli/130-137`, `cli/240-246`).*

*Re-driven 2026-11-03 (nightly), tree `777ee7f21` (origin/main, v0.488.0), lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 2.8; the first `up` died on a guest sign-in 429 (35 minutes) and the lane booted in 3 s at 19:55Z. `calendar_candidate` push on `calendar-probe` (`delivery: daemon`) → `cocc_6d3723b8…` `scheduled`/`candidate`; `show`, `select` (`selected`, `change_seq 2`), `links watch` `[]`; `revise --status cancelled` without `--evidence-url` exit 1 (`required option`), with it `changed:true`, revision 3, and `list` then read `cancelled`. Polling windows on the loopback feed (`src_6d4e31b69218`): the policy stored, `--every 60s` exit 2 `invalid_options`, `--every 60` → `win_4a722994…` `scheduled`, `list`, `cancel --source … --origin verify-window` `cancelled:true`, `list` `cancelled`. Evidence: `http://127.0.0.1:8098/vom-nightly-20261103/r1/` (`cli/120-127`, `cli/240-245`).*

*Re-driven 2026-11-02 (scheduled maintenance), tree `587ce2d0b` (origin/main, v0.480.3), lane on 18168 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 5. `watch create calendar-probe --inbound`; `event push … --kind calendar_candidate --calendar-candidates [...]` `accepted:true`; `calendar list` returned `cocc_7494bf5a…`; `calendar select calendar-probe <cocc> --reason verify` → `decision:"selected"`, `change_seq:2`; `calendar revise <cocc> --status cancelled --evidence-url …` → `changed:true`, `revision:3`, `status:"cancelled"`. Not driven: `show`, `links`, the polling windows.*

*Re-driven 2026-11-02 (nightly), tree `2567b7974` (origin/main, v0.480.3), lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 4. `calendar list` empty; the `calendar_candidate` push admitted `cocc_ad29b405…` (`scheduled`, `candidate`, revision 1); `show` carried `provider_occurrence_id vom-1102-occ`; `select` returned `selected` `change_seq 2`; `revise --status cancelled` `ok:true`; `links watch` `[]`; `list` then read `cancelled`. Polling windows on the loopback feed watch `127-0-0-1-18166-rss-feed` (source `src_8eb8b6c92f7f`): `watch edit --source-id … --polling-json` stored the policy (re-read on `watch show`), `window set … --every 60s` exit 2 `invalid_options` (`every_sec`), `--every 60` returned `win_a9a348a6…` `scheduled`, `window list` showed it with UTC bounds and `origin_kind: operator`, `window cancel --source … --origin verify-window` returned `cancelled: true`, and the list then read `cancelled`. Note `window cancel` without a source id refuses `source_not_found` naming the source by its title (`127.0.0.1: Origin stub`). The window was not waited out. Evidence: `http://127.0.0.1:8098/vom-nightly-20261102/r1/` (`cli/112-120`, `cli/239-246`).*

*Re-driven 2026-11-01 (nightly), tree `7ce379c45` (origin/main, v0.480.3), lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 2.9. A `calendar_candidate` push on `calendar-probe` was `accepted` (`delivery: daemon`); `calendar list` returned the minted `cocc_183e7e23…` with `status: scheduled`, `event_status: candidate`, `revision: 1`; `calendar show` carried `provider_occurrence_id: vom-20261101-occ`; `calendar select` → `decision: selected`, `change_seq: 2`; `calendar revise --status cancelled` → `changed: true`, `revision: 3`, `status: cancelled`, and the list then read `cancelled`; `calendar links watch calendar-probe` → `{"links":[]}`. The polling windows, first re-driven since 2026-10-28, on the dashboard-authored feed `ui-authored-feed` (source `src_9c82a5cecc7a`, after its origin-challenge recovery): `watch edit --source-id … --polling-json <the minimal policy>` stored the `polling` block (`watch show` read it back); `window set … --every 60s` exit 2 `invalid_options` (`every_sec: Invalid input: expected number, received NaN`); `--every 60 --origin verify-window` scheduled `win_bec91aeb…` (`state: scheduled`, `origin_kind: operator`, `revision: 1`); `window list` showed it; `window cancel --source … --origin verify-window` → `cancelled: true`; the list then read `state: cancelled`. The window was two hours in the future and was not waited out. Evidence: `http://127.0.0.1:8098/vom-nightly-20261101/r1/` (`cli/80-86i`).*

*Re-driven 2026-10-31 (nightly), tree `dfefe0a21` (origin/main, v0.480.2), lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 1.6. A `calendar_candidate` push on `calendar-probe` was `accepted` (`delivery: daemon`); `calendar list` returned the minted `cocc_…` with `status: scheduled`, `event_status: candidate`; `calendar show` carried `provider_occurrence_id: verify-1-occ` and `revision: 1`; `calendar select` → `decision: selected`, `change_seq: 2`; `calendar revise --status cancelled` → `changed: true`, `revision: 3`, `status: cancelled`. Evidence: `http://127.0.0.1:8098/vom-nightly-20261031/r1/` (`cli/81-86`).*

*Re-driven 2026-10-30 (scheduled maintenance), tree `3cb50a821` (origin/main, v0.478.0), fresh lane on 18165, host load average about 140. `calendar list --format json` returned no occurrences or events. Evidence: `http://127.0.0.1:8098/verify-om-maint-20261030/r1/`.*
*Re-driven 2026-10-30 (nightly, empty read only), tree `3cb50a821` (origin/main, v0.478.0), lane on 18163: `calendar list --format json` returned `{occurrences:[], events:[], truncated:false}` on a fresh lane. Occurrences, select, revise, reject and the polling windows were not re-driven. Evidence is local only (the `8098` renderer did not answer): `artifacts/vom-nightly-20261030/r1/`.*

*Re-driven 2026-10-29 (scheduled maintenance, smoke depth), tree `7ec575e55` (origin/main, v0.467.0 plus #2194), fresh lane on 18161. `calendar list` returned `{occurrences:[], events:[], truncated:false}`. `calendar links` without its positional argument is refused with `missing required argument 'subject_kind'`. Evidence: `http://127.0.0.1:8098/verify-om-maint-20261029/r1/`.*

*Re-driven 2026-10-29 (nightly, smoke depth), tree `32ca0d6c7` (origin/main, v0.467.0), lane on 18103: `calendar list` returned `{occurrences: [], events: [], truncated: false}`, and `calendar links probe-1029` returned `{links: []}`. Nothing else was re-driven. Evidence: `http://127.0.0.1:8098/vom-nightly-20261029/r1/`.*

*Re-driven 2026-10-28 (scheduled maintenance, smoke depth), tree `186030b63` (origin/main): `calendar list` (empty) and `calendar links watch probe-1028` (`{"links":[]}`). The polling-window edit was not re-driven. Steps not named here keep the record below. Evidence: `http://127.0.0.1:8098/verify-om-maint-20261028/r1/`.*

*Verified: 2026-10-28, tree `a8fa10974` (origin/main, v0.466.0), lane on 18103. A fresh `calendar list` returned empty arrays. A `calendar_candidate` push admitted `cocc_1f7db140…` (`scheduled`, `candidate`, revision 1). `show` carried `provider_occurrence_id vom-1028-occ`, `select` returned `selected` `change_seq 2`, `links watch` returned `[]`, `revise --status cancelled` returned `changed:true` revision 3, `list` then read `cancelled`, and `reject` returned `rejected` `change_seq 4`. Polling windows were driven on a public feed (`https://hnrss.org/frontpage`, `page-add --prefer feed --every 1h`). The `--polling-json` policy was stored, and `window set --every 60s` failed `every_sec … NaN`. `--every 60` scheduled `win_…`, `list` showed `scheduled`, and `cancel` by origin left the row `cancelled`. The window was not waited out. Previous stamp `8fe6a8432` is an ancestor (10 commits).*

`om calendar` lists and manages scheduled occurrences, while `om watch window`
sets bounded read windows on sources with a polling policy. The calendar needs
occurrences before its selection and review actions have anything to operate on
— and the way to get one on a guest lane is the same inbound door
[event ingest](./event-ingest-and-fire.md) already proves, which is what makes
this whole guide drivable without an account.

## Sub-features

- `calendar-list` reads stored occurrences and their current state.
- `calendar-review` shows an occurrence, its links and available choices, then
  selects, rejects or revises it.
- `polling-policy` adds a default cadence and read limits to a polled source.
- `polling-window` schedules, lists and cancels a source's bounded reads.

## How to get to it (user POV)

- Run `om calendar list` to see scheduled occurrences.
- Set a polling policy on a watch source, then run `om watch window set` to
  choose when that source may be read.
- Use `om watch window list` and `om watch window cancel` to review or cancel
  a scheduled window.

## Driving it with control-om

Preconditions:

- A lane the run started. **No account and no LLM credential are needed.** The
  `calendar` command group is wrapped in `requireAuth`, but that is a no-op
  today — a guest credential mints silently on first use, and the real gate
  (`requireNonGuest`) is never applied here. The only real prerequisite is that
  an occurrence exists.

### Admit an occurrence, then review it

A `calendar_candidate` block rides the ordinary inbound push door
(`runner/calendar/blocks.ts`), so one watch and one push is the whole setup:

```bash
control-om om -- watch create calendar-probe --inbound --format json
control-om om -- event push calendar-probe \
  --kind calendar_candidate --text "calendar probe" \
  --calendar-candidates '[{"provider":"verify-om","provider_event_id":"verify-1",
    "provider_occurrence_id":"verify-1-occ","title":"Verify calendar candidate",
    "kind":"macro.release","scheduled_at_ms":<future-epoch-ms>,
    "evidence_url":"https://example.com/verify"}]' \
  --format json
```

`--text` is required whatever the kind, and `evidence_url` must be https.

- **List.** `control-om om -- calendar list --format json` returns the
  occurrence with `status: "scheduled"`, `event_status: "candidate"`,
  `revision: 1`.
- **Use the MINTED id, not yours.** The occurrence comes back under a minted
  `occurrence_id` like `cocc_86eecc95569e678dcae86ddb`; the
  `provider_occurrence_id` you supplied is kept as a field but is NOT the
  handle. Every later verb takes the minted id, and passing your own silently
  finds nothing.
- **Show.** `calendar show <cocc_id> --format json` returns the occurrence plus
  its event, carrying `provider`, `provider_occurrence_id`, `scheduled_at`,
  `evidence_url` and `attributes`.
- **Select.** `calendar select <watch> <cocc_id> --reason "verify" --format json`
  returns `{"ok":true,"decision":"selected","change_seq":2}`.
- **Revise.** `calendar revise <cocc_id> --status cancelled --evidence-url
  https://example.com/verify --format json` returns `changed: true` and
  `revision: 3`; a follow-up `calendar list` shows `status: "cancelled"`.
  The same revise again changes nothing; its text form ends
  `Changed: nothing, it already states this`.
- **An unknown id.** `calendar show cocc_none --format json` exits 2 with
  `calendar_occurrence_not_found`, `No calendar occurrence cocc_none` and the
  hint ``Run `om calendar list`.``
- **Proof.** Keep the push result, the two `calendar list` payloads either side
  of the revise, and the select receipt. The minted occurrence id ties them.
- The selected watch source must support polling. `watch window set <watch>
  <source>` (both are required) refuses a source without one: on the inbound
  `calendar-probe` source it exits 2 with `no_polling_block` and the hint
  `Give the source a polling block first (om watch edit --polling-json), then
  set the window.`

1. Run `control-om om -- calendar list --format json`. A fresh guest lane returns
   an empty `occurrences` and `events` array. Admit an occurrence first (above)
   before proving review actions. `--every` on `window set` is plain seconds
   (`60`): `60s` fails with `every_sec: ... received NaN`, and the window record
   carries `state`, not `status`.
2. Create or use a polled feed source. Add a policy with
   `control-om om -- watch edit <watch> --source-id <source-id> --polling-json
   '<policy-json>' --format json`. A minimal policy is
   `{"default":{"every_sec":60},"bounds":{"fastest_sec":60,"max_window_sec":7200,"max_extension_sec":1800,"max_daily_reads":240,"max_concurrent_windows":2}}`.
3. Re-read `watch show <watch> --format json` and confirm the selected source
   stores the `polling` block.
4. Set a window with future UTC instants:

   ```sh
   control-om om -- watch window set <watch> <source-id> \
     --start <start-iso-utc> --end <end-iso-utc> \
     --every 60 --origin verify-window --format json
   ```

5. Run `watch window list <watch> <source-id> --format json`. Confirm the
   window id, UTC bounds, cadence and `scheduled` state.
6. Cancel by source and origin with
   `watch window cancel <watch> --source <source-id> --origin verify-window
   --format json`; list again and confirm the row remains with state `cancelled`.

The 2026-10-12 guest-lane drive used the `oct12-feed` RSS source. It confirmed
the stored policy and the scheduled-to-cancelled transition. It did not wait
for the scheduled window to run. Occurrence review actions remain unverified
because the guest calendar had no occurrences.
- **Links.** `control-om om -- calendar links watch <watch> --format json`
  lists the watch's occurrence links (`--status pending|verified|mismatch|closed`
  filters them). Driven on `calendar-probe` after a select: `{"links":[]}`.

## Gotchas

- Set a polling block before scheduling a window. The policy's bounds limit
  cadence, duration, extensions, daily reads and concurrent windows; invalid
  values are refused rather than clamped.
- The operator can list an empty calendar on a guest lane, but selecting,
  rejecting or revising an occurrence was not reachable because no occurrence
  existed.
- A scheduled window is not proof that a poll ran. This drive cancelled its
  future window before its start time.
- **The minted occurrence id is derived from content, like `event_id`.** The same
  provider fields (`verify-om` / `vm-1` / `vm-1-occ`) produced
  `cocc_7b9fda6cbfb9ff76e5f54389` on two separate fresh lanes, 2026-10-23 and
  2026-10-26. An id that repeats across runs does not show which run admitted
  it, so put the run id in `provider_event_id` when that matters.
