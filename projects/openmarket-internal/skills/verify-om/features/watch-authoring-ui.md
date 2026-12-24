# Watch authoring and management in the dashboard

*Re-driven 2026-12-25 (nightly), tree `05f508633` (origin/main, v0.513.0+internal), guest lane on 18120, a real `build:dashboard` bundle, agent-browser because Aside was not running. `/alerts?create=1` and its eight kinds; the RSS create through to `/alerts/nightly-feed-1225`, then a CLI resume and the stub's `GET /feeds/news.xml`; the three History filters; the batch actions, for the first time; a socket watch's `Edit source`; the TUI `/watches` form. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261225/r1/` (`01-create.png` to `12-receipts.png`, `ui-*.txt`, `tui/`).*

*Re-driven 2026-12-13 (nightly), tree `2586b9c4fb` (origin/main, v0.511.0+internal), guest lane on 18160 through `bootstrap.internal.ts` (PR #24's wrapper), a real `build:dashboard` bundle (701,140 bytes) built before boot, driven through Aside's REPL at 1400x900. `/alerts?create=1` opened `Create a watch` with the eight kinds (prefix match). A paused inbound watch (`/alerts/wa-b`) showed `Resume` and `Edit watch` in its header, the `Watch sections` buttons `Setup`, `History`, `Delivery`, `Settings`, and the `Setup guidance` card `Start when you are ready` with **`Review and resume`**. A timer watch made with `watch create tick-probe --every daily` showed a new card, `Give this schedule something to do` with `Add a step` and `Add a data source`; its source row reads `Schedule · Starts steps waiting Every day at 00:00 · <zone>` with **`Edit schedule`** (dialog `Edit schedule`: `Name`, `Repeat`, `Time`, `Timezone`, `Use this source as`, `Save changes`), and `Add source or schedule` opens `Add a source or schedule` (`Add to tick-probe.`) with the same eight kinds. Not re-driven: the RSS create through to the stub, batch actions, the History filters. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261213/r1/` (`ui/03-wa-b-paused.png`, `ui/04-create-dialog.png`, `ui/07-timer-edit-schedule.png`).*

*Re-checked 2026-11-22 (nightly), tree `01482928a5` (origin/main, v0.496.0+internal), guest lane on 18188 through `bootstrap.internal.ts`. `/alerts?create=1` opened the `Create a watch` dialog with eight kinds: Website, RSS or Atom feed, X account, Search, AI research, Market data, Another watch, Schedule only. Nothing was created. Not re-driven: every form, the editor, Fetch now. (Frame 03; `cli/52-*`.) Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261122/r1/`*

*Re-driven 2026-11-11 (nightly), tree `0ad4768f66` (origin/main, v0.494.0), guest lane on 18181, booted with no guest 429, 1440x900. **Create watch** opened `Create a watch` with its eight kinds (Website, RSS or Atom feed, X account, Search, AI research, Market data, Another watch, Schedule only). Not re-driven: any kind past the first step. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261111/r1/`.*

*Re-driven 2026-11-10 (nightly), tree `c9bc93a355` (origin/main, v0.493.1), guest lane on 18143, booted with no guest 429. `Create watch` opens `Create a watch` with its eight kinds (Website, RSS or Atom feed, X account, Search, AI research, Market data, Another watch, Schedule only). No watch was created from the dialog. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261110/r1/` (`04-create-watch.png`).*

*Re-driven 2026-11-09 (scheduled maintenance), tree `0d3d29cd27` (origin/main, v0.493.0), bare lane on 18145 (dummy `OM_API_KEY`, dead service URLs) with a scripted fake model on 18144. `/alerts?create=1` opens the dialog `Create a watch` with **Close dialog**. The kind picker and a create were not re-driven. Evidence: `http://127.0.0.1:8098/verify-om-maint-20261109/r1/`.*

*Re-driven 2026-11-09 (nightly), tree `5bfa0ccf6` (origin/main, v0.492.0), guest lane on 18143, booted with no guest 429. the Create-watch dialog opens with its eight kinds; no watch is created through it. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261109/r1/` (`create.*`).*

*Re-driven 2026-11-08 (nightly), tree `5590b4d1c` (origin/main, v0.492.0), guest lane on 18141, booted in 2 s with no guest 429. `Create watch` opens `dialog "Create a watch"` with eight kinds (Website, RSS or Atom feed, X account, Search, AI research, Market data, Another watch, Schedule only). Not re-driven: any kind's form or a create. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261108/r1/` (`create.png`, `create.aria.txt`).*

*Re-driven 2026-11-07 (nightly), tree `05f450fc5` (origin/main, v0.492.0), guest lane on 18141, booted with no guest 429. **Create watch** on `/alerts` opened `dialog "Create a watch"` with eight kinds (Website, RSS or Atom feed, X account, Search, AI research, Market data, Another watch, Schedule only). Not re-driven: any create. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261107/r1/` (`06-create-watch.png`, `dash-create.snap.txt`).*

*Re-driven 2026-11-06 (nightly), dialog only, tree `50fcc594b` (origin/main, v0.492.0), guest lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), booted at 19:18Z with no guest 429, host load average 10 falling to about 3.3. `Create watch` opened `Create a watch` with the eight kinds (Website, RSS or Atom feed, X account, Search, AI research, Market data, Another watch, Schedule only) plus `Ask your agent`; `RSS or Atom feed` opened `Set up a feed` with `Name`, `Feed address`, `Which updates should count?`, `Back` and `Review`. Not driven past that step. Evidence: `http://127.0.0.1:8098/vom-nightly-20261106/r1/` (`03-create-rss.png`, `aria/create-*.txt`).*

*Re-driven 2026-11-05 (nightly), tree `3a0ea623e` (origin/main, v0.492.0), guest lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), booted in 2 s at 19:19Z with no guest 429, host load average about 4.4, origin stub on 18166. `Create watch` opened the eight kinds plus `Ask your agent`; `RSS or Atom feed` → `Set up a feed` (Name, Feed address, `Which updates should count?` `All new items`) → `Review your watch` (`heading "RSS or Atom feed"`) → `Create watch` landed on `/alerts/ui-authored-feed`; `watch show --format json` `enabled: false`, card `ui-authored-feed · paused`. `watch resume ui-authored-feed` during the host's challenge hold showed the shared hold (`FAULT source waiting · feed 127.0.0.1: 127.0.0.1 is challenging this machine …`, no feed title yet); once the hold ended the lane logged `first sync swept=10` and the stub saw `ok GET /rss` each minute, and the row then read `summary stopped: the credential was refused` (README gaps). Evidence: `http://127.0.0.1:8098/vom-nightly-20261105/r1/` (`ui-01`…`ui-04`, `cli/ui-feed-*`).*

*Re-driven 2026-11-04 (nightly), tree `9acb5fb56` (origin/main, v0.491.0), guest lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), booted in 2 s at 19:19Z with no guest 429, host load average about 3.5. Stub on 18166. **Create watch** on `/alerts` → `Create a watch` with the eight kinds → **RSS or Atom feed** → `Set up a feed` (`Name`, `Feed address`, `Which updates should count?`) → **Review** → `Review your watch` → **Create watch** → `/alerts/vom-nightly-feed-1104` (H1 `vom nightly feed 1104`); `watch show` `enabled:false`; `watch resume` (with `OM_FEED_ALLOW_LOOPBACK=1`) and the stub logged `ok GET /rss` a minute later, with two stub items in the lane's FIRES. Evidence: `http://127.0.0.1:8098/vom-nightly-20261104/r1/` (`dash/dash-30…33`, `cli/210-211`).*

*Re-driven 2026-11-03 (nightly), tree `777ee7f21` (origin/main, v0.488.0), lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 2.8; the first `up` died on a guest sign-in 429 (35 minutes) and the lane booted in 3 s at 19:55Z. `/alerts?create=1` → the eight kinds → **RSS or Atom feed** → `dialog "Set up a feed"` (filled by snapshot ref) → **Review** → `dialog "Review your watch"` → **Create watch** → `/alerts/vom-nightly-feed-1103` (H1 `vom nightly feed 1103`); `watch show` `enabled:false`. It was not resumed: its host was inside the origin-challenge hold. Evidence: `http://127.0.0.1:8098/vom-nightly-20261103/r1/` (`dash-30…32`, `cli/210`).*

*Re-driven 2026-11-02 (scheduled maintenance), tree `587ce2d0b` (origin/main, v0.480.3), lane on 18168 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 5. Stub on 18169 (`ORIGIN_STUB_PORT`). `/alerts?create=1` → **RSS or Atom feed** → `dialog "Set up a feed"` (textboxes **Name …** and **Feed address …**, filled by snapshot ref) → **Review** → `dialog "Review your watch"` with `heading "RSS or Atom feed"` → **Create watch** → `/alerts/vom-maint-feed-1102`. `watch show --format json` `spec.enabled:false`, card `vom maint feed 1102 · paused`; `watch resume` (with the loopback switch) and the stub logged `ok GET /rss` every minute.*

*Re-driven 2026-11-02 (nightly), tree `2567b7974` (origin/main, v0.480.3), lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 4. `Create watch` on `/alerts` opened `Create a watch` with the eight kinds (`Website`, `RSS or Atom feed`, `X account`, `Search`, `AI research`, `Market data`, `Another watch`, `Schedule only`; each button's accessible name is the kind plus its one-line description, so match a prefix). `RSS or Atom feed` led to `Set up a feed` (`Name`, `Feed address`, `Which updates should count?`, `Back`, `Review`); the two required textboxes filled by role (`find role textbox fill --name "Name"` and `--name "Feed address"`) and `Review` opened `Review your watch` with `heading "RSS or Atom feed"`, `Back` and `Create watch`; `Create watch` landed on `/alerts/ui-authored-feed` (H1 `ui-authored-feed`, `Fetch now`, `Resume`, `Edit watch`, the `Watch sections` navigation, `Start when you are ready` with `Review and resume`). `watch show` read `enabled: false` with the card `ui-authored-feed · paused`, `watch list` `paused`; `watch resume` printed `Resumed event watch ui-authored-feed (ui-authored-feed)`, the stub logged two `ok GET /rss` within a minute, and the row then read `summary stopped: the credential was refused · /setup`. Harness note: a snapshot ref read from `snapshot -i -c` output by regex missed, and the role-based fills worked; an `agent-browser open` of a URL with `?` needs quoting in zsh. Evidence: `http://127.0.0.1:8098/vom-nightly-20261102/r1/` (`authoring-review.png`, `authoring-created.png`, `cli/250-253`).*

*Re-driven 2026-11-01 (nightly), tree `7ce379c45` (origin/main, v0.480.3), lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 2.9. Stub on 18166. `/alerts?create=1` opened `dialog "Create a watch"` with the eight kind buttons; `RSS or Atom feed` (prefix match) opened `dialog "Set up a feed"` with the two `[required]` textboxes (filled by ref) and `combobox "Which updates should count?"` `All new items`; `Review` showed `dialog "Review your watch"` with `heading "RSS or Atom feed"`; `Create watch` landed on `/alerts/ui-authored-feed` (H1 `UI authored feed`, `Fetch now`, `Resume`, `Edit watch`, `heading "Start when you are ready"`). `watch list` read `ui-authored-feed  1 source  paused  never`; `watch show --format json` carried `spec.enabled: false` and a card opening `UI authored feed · paused`; after `watch resume` the stub logged `ok GET /rss` at the resume and once a minute after. Evidence: `http://127.0.0.1:8098/vom-nightly-20261101/r1/` (`dash-author-01`…`04`, `cli/97-99`).*

*Re-driven 2026-10-31 (nightly), tree `dfefe0a21` (origin/main, v0.480.2), lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 1.6, stub on 18166. `/alerts?create=1` opened `dialog "Create a watch"` with the eight kind buttons; the RSS button (name prefix `RSS or Atom feed`) opened `dialog "Set up a feed"` whose textboxes are named `Name A name you will recognize in your watch list` and `Feed address Paste the RSS or Atom feed URL, not the website homepage.` (`[required]`; fill by ref), with `combobox "Which updates should count?"`; `Review` showed `dialog "Review your watch"` with `heading "RSS or Atom feed"`; the dialog's own `Create watch` landed on `/alerts/ui-authored-feed` (H1 `UI authored feed`, `heading "Start when you are ready"`). `watch list` read `ui-authored-feed  1 source  paused  never` and `watch show` carried `spec.enabled: false` with a card opening `UI authored feed · paused`; after `watch resume`, the stub logged `ok GET /rss` once a minute. Evidence: `http://127.0.0.1:8098/vom-nightly-20261031/r1/` (`dash-author-*`, `cli/97-99`).*

*Re-driven 2026-10-30 (scheduled maintenance), tree `3cb50a821` (origin/main, v0.478.0), fresh lane on 18165, host load average about 140. On a lane with `OM_FEED_ALLOW_LOOPBACK=1` and `OM_FEED_POLL_INTERVAL_MS=60000`, with the stub on 18166: **Create watch** → **Create a watch** → **RSS or Atom feed** → Name `UI authored feed` and Feed address `http://127.0.0.1:18166/rss` → **Review** → **Review your watch** / **RSS or Atom feed** → **Create watch** landed on `/alerts/ui-authored-feed`. `watch list --format json` showed it `enabled: false`. After `watch resume`, the stub logged `ok GET /rss` at the resume and a minute later. Evidence: `http://127.0.0.1:8098/verify-om-maint-20261030/r1/` (frames 32-34, `cli/42-origin-stub-requests.log`).*
*Re-driven 2026-10-29 (nightly, smoke depth), tree `32ca0d6c7` (origin/main, v0.467.0), lane on 18104 with the loopback switch, stub on 18112. `Create watch` opened `dialog "Create a watch"` with the same eight kinds. `RSS or Atom feed` opened `Set up a feed`, then `Review your watch` with `heading "RSS or Atom feed"`. `Create watch` opened `/alerts/ui-authored-feed`, and `watch list --format json` showed it `enabled: false`. The resume poll was not re-driven. Evidence: `http://127.0.0.1:8098/vom-nightly-20261029/r1/`.*

*Re-driven 2026-10-28 (scheduled maintenance, smoke depth), tree `186030b63` (origin/main): `/alerts/probe-1028` showed the CLI-set label **Probe 1028** with **Choose how you hear about updates** and **Sources and schedules**. Authoring in the UI was not re-driven. Steps not named here keep the record below. Evidence: `http://127.0.0.1:8098/verify-om-maint-20261028/r1/`.*

*Verified: 2026-10-28, tree `a8fa10974` (origin/main, v0.466.0), fresh lane on 18104 with the loopback switch and the stub on 18111. `Create watch` opened `Create a watch` with the same eight kinds. RSS led through `Set up a feed` (Name, Feed address, `Which updates should count?`) and `Review your watch` / `RSS or Atom feed` to `/alerts/ui-authored-feed`. The detail page showed `Fetch now`, `Resume`, `Edit watch`, the four `Watch sections` buttons, `Start when you are ready` with `Review and resume`, `Sources and schedules` (`127.0.0.1` with `Edit source`, `Pause source` and `Remove source 127.0.0.1`) and `Connected steps` with `Add step`. `watch show` read `enabled: false` with a card `UI authored feed · paused`. `watch list` read `not read yet`, under a `syncing your watches from your account · 0 so far` header (see the confirm step). After `watch resume`, `requests.log` showed `ok GET /rss` at the resume and every minute after. Not driven: batch actions and the History filters (unchanged in source). Previous stamp `8fe6a8432` is an ancestor (10 commits).*

Since v0.400.0 a user can create a watch from the dashboard instead of the CLI.
`Create watch` on `/alerts` opens a dialog that asks what to watch, collects the
fields that kind needs, shows a review, and creates it. The watch it writes is
the same object `om watch create` writes: the CLI sees it immediately, and it
lands **paused**.

## Sub-features

- `kind-picker` offers eight source kinds in one dialog.
- `source-form` collects the fields for the chosen kind.
- `review-step` shows what will be created before anything is written.
- `create` writes the watch and navigates directly to its detail page.
- `lands-paused` leaves the new watch disabled until the user resumes it.
- `detail-page` opens one watch at `/alerts/<id-or-slug>` to manage it.
- `batch-actions` pause, resume, mute, unmute or remove several at once.

## How to get to it (user POV)

- Open the dashboard, go to Watches, press `Create watch`.
- Or, from an empty Overview, the `Create a watch` link in the onboarding block.

## Driving it with control-om

Preconditions:

- A lane the run started, and for the feed kind a reachable feed. The bundled
  stub is the cheapest one, and the lane must carry the loopback switch:
  `control-om up --env OM_FEED_ALLOW_LOOPBACK=1 --env OM_FEED_POLL_INTERVAL_MS=60000`,
  then `mkdir -p /tmp/origin-stub && cd /tmp/origin-stub && echo ok > mode &&
  bun ~/.claude/skills/verify-om/helpers/origin-challenge-stub.ts &`.
- A browser session of your own (`AGENT_BROWSER_SESSION`), viewport 1440x900.

- **Deep link.** `/alerts?create=1` opens the same picker directly; onboarding
  and the News empty states link there.
- **Open the picker.** `agent-browser find role button click --name "Create watch"`
  opens `dialog "Create a watch"` holding eight buttons whose accessible names
  are the kind and its one-line description together, so match on a prefix:
  `Website`, `RSS or Atom feed`, `X account`, `Search`, `AI research`,
  `Market data`, `Another watch`, `Schedule only`.
- **Choose a kind.** Clicking the RSS button opens `dialog "Set up a feed"` with
  `textbox "Name ..."` (required), `textbox "Feed address ..."` (required), a
  `combobox "Which updates should count?"` defaulting to `All new items`, and
  `Back` / `Review`.
- **Fill and review.** Fill the two textboxes, press `Review`, and assert
  `dialog "Review your watch"` with a `heading "RSS or Atom feed"` naming the
  kind, plus `Back` / `Create watch`.
- **Create.** Press `Create watch`. The dialog closes and the new watch's
  detail page opens. Return to `/alerts` to find it in the list.
- **Confirm on the other surface.** `control-om om -- watch list` shows the new
  watch under its slug, so the UI and the CLI are writing the same store.
  **Assert the pause on `watch show`, not on the list's STATUS cell.**
  `watch show <slug> --format json` carries `spec.enabled: false` and a card
  opening `<label> · paused`. The list's cell is `paused` only when no account
  watch-sync is in flight. On 2026-10-27 it read `ui-authored-feed  1 source
  paused  never`. On 2026-10-28 it read `not read yet`, under a header
  `syncing your watches from your account · 0 so far`, while the JSON chip
  still said `paused`. This is the transient sync indicator that
  [watch lifecycle](./watch-lifecycle-cli.md) explains.
- **Confirm it actually works.** `control-om om -- watch resume <slug>`, wait a
  poll interval, and the stub's `requests.log` (in the stub's working
  directory, not its stdout) shows `ok GET /rss`. The authored watch polls like
  any other. Once it is resumed, a guest's list row reads `summary stopped: the
  credential was refused`, because the UI-authored feed carries a summary step.
- **Proof.** Keep the review-step and post-create snapshots, the `watch list`
  output, and the stub log lines that follow the resume.

- **Open one watch.** Clicking a row's `link "<label>"` goes to
  `/alerts/<id-or-slug>`. Its `heading` at level 1 is the watch's own LABEL (so
  it is dynamic — do not assert a fixed string), beside `Pause` (or `Resume`
  on a paused watch) and `Edit watch`, and a `navigation "Watch sections"` of **buttons** (not tabs)
  `Setup` / `History` / `Delivery` / `Settings`; History sets `?tab=history`.
  Its filters are selects named `History type` (default `Events and step
  answers`), `History outcome` (default **`What it kept`** on main, formerly
  `All outcomes`) and `History source`. Rows that a filter tune moved carry a
  `back in` or `tuned out` badge. A guest lane has none. The Setup tab is state-dependent. On a just-authored, still-paused watch it shows `Start when you are ready`, `Sources and schedules` and `Connected steps` (driven 2026-10-27). The mapped form holds `Choose how you hear about updates` with
  `Set up delivery`, and `Sources and schedules` with `Add source or schedule`
  plus one `heading` per source and an `Edit source` button (`Edit schedule` on
  a timer source, which opens a dialog of the same name). Driven at
  `/alerts/ui-authored-feed`.
- **Batch actions** live on the list: selecting rows via the per-row checkboxes
  enables controls named `Pause selected watches`, `Resume selected watches`,
  `Mute notifications`, `Unmute notifications` and `Remove selected watches`
  (driven 2026-12-25).
  - Mute opens `dialog "Mute selected watches"` (`Collection continues while
    notifications are muted.`) with `Confirm`, and clears the selection after.
  - Remove opens `dialog "Remove watches"` with one line per watch, `Remove:
    <label> (<slug>); 90 stored events, 0 summaries, 0 room shares`. Its button
    is **`Remove listed watches`**, not `Confirm`. Use throwaway watches.
- **The TUI form.** In `om chat`, `/watches`, then `n`, opens a ten-row source
  list. For a timer: Enter, `↓` Enter for `a time of day`, `↓` to `next` Enter,
  `s`, Enter to take the name. It ends `Saved: timer / Paused. Nothing runs until
  you say yes.`, and `s` there leaves it paused.

## Gotchas

- **Neither form has a WebSocket kind.** Create one from a terminal or `om chat`
  ([WebSockets](./websocket-watches.md)). Its `Edit source` dialog holds only
  Name, Source goal and Use this source as, with no address.
- **It lands paused.** A driver who creates a watch and waits for a fire will
  wait forever. Resume it first.
- The UI shows the LABEL (`UI authored feed`), the CLI shows the slug
  (`ui-authored-feed`). Same watch — see [watch lifecycle](./watch-lifecycle-cli.md)
  for the slug/label split.
- The eight kind buttons have long accessible names that fold the description in
  (`RSS or Atom feed Collect new articles or updates from a feed address.`).
  Match the whole string or use a prefix; the bare kind name does not match.
- Only the feed kind has been driven end to end on a guest lane. `AI research`
  and `Search` route through a model, so they are `verified-unreachable` without
  an LLM credential; `Market data`, `X account`, `Website`, `Another watch` and
  `Schedule only` are unproven here, not known-broken.
- **`Fetch now` is source-kind dependent.** The button is gated on
  `spec.sources.some(s => s.kind === "listener")` (`pages/watch-detail.tsx`), so
  it renders only for a watch with a feed/listener source. An inbound-only watch
  has no manual-fetch action at all. Driven both ways — present on a feed watch,
  absent on an inbound one. Do not assert it unconditionally. A socket watch
  shows it too, and there it always fails (README known gaps).
- **The UI and the CLI are one code path, not two.** Every
  `POST /rpc/v1/watch/<verb>` route dispatches through the same
  `actions/watch/*` registry objects the CLI and MCP use
  (`runner/http/rpc/watch-management.ts`: "calls the same action as the TUI").
  So the spec shape, slug/label split and pause/resume/remove semantics are
  already covered by [watch lifecycle](./watch-lifecycle-cli.md) and need no
  re-proving here. What is genuinely UI-only, and still unmapped, is the RPC
  envelope itself and three staging flows with no CLI equivalent:
  `arm-prepare`/`arm-confirm`, `edit-prepare`, and
  `source-prepare`/`source-confirm`.
- The dashboard's create always forces `enabled: false` and notifications off,
  which is why an authored watch lands paused. That is a caller-side default on
  the shared schema, not a different create.
- A loopback feed address is refused unless the LANE carries
  `OM_FEED_ALLOW_LOOPBACK=1`. Unlike `om watch page-add`, the UI creates through
  the daemon, so the switch is needed on `up` only — not on a CLI call.
- **The detail page's next-step card follows the watch's state.** A just-created
  watch is paused, and its Setup tab opens `heading "Start when you are ready"`
  with a `Review and resume` button (the header keeps a plain `Resume`). Once
  resumed, the same slot reads `Choose how you hear about updates` with `Set up
  delivery`. A timer watch with no step reads `Give this schedule something to
  do` with `Add a step` and `Add a data source`
  (`components/watches/next-step.tsx`; the timer card driven 2026-12-13). Assert the one that matches the state
  you put it in. Each source row also carries `Pause source`, and a
  `heading "Connected steps"` section follows `Sources and schedules` (driven at
  `42d044b02`).
