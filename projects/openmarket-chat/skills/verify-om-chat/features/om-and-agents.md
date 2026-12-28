# Your om and the Agent Center

The two agent doors in the rail. **Your om** is your own daemon-backed
assistant; **Agents** is the Agent Center, where other people's agents ask for
access and yours are wired up. `#653` grew the om side enormously — session
rail, settings and a watches surface, some 13k lines — and almost none of it is
reachable from the fixture lane. Read the gotchas before planning a proof.

## Sub-features

**The Agents page (on origin/main since `3e9c88f3`).** The Map and Grid
redesign replaced the old Agent Center: `components/agents/*` and
`lib/agents/*` are new, and `AgentCenterPane.tsx` was rewritten. The old
**Roster** h1, the **Roster sections** nav and **Waiting on you** are gone from
main. Driven on main at `47cb13bf` (2026-10-30).

- **Home.** h1 **"Agents"**, a **Map / Grid** segmented toggle (`aria-pressed`),
  **Templates**, **New agent**, **How agents work** and **Inbox**. The sidebar
  `aside` is **"Agents sidebar"** (`AgentCenterPane.tsx:1156`). Its `nav`
  **"Agents sections"** (`:1203`) holds **All agents, N**, **Needs you, N** and
  **Running, N** (counts in the names; 8 / 9 / 3 on the default
  `agent-center-fixture`). PERSONA is unchanged, and AGENTS lists every agent
  with om first (`Open <name>, <state>`, e.g. **Open argue, 2 need you**).
  Map is the default above the shell's inclusive 768px phone query, and Grid is
  the default at or below it. The choice is device-local under
  `om.chat.agentsView`. Search and the Map's **+N** cards show Grid without
  writing it. Ready markers are `.agents-map.is-ready` and
  `.agents-grid-view.is-ready`.
- **Map.** A region named **"Agents map"**. Node ids sit on `data-node` (`you`,
  `b-om`, `cl-chat`, `ag-<id>`, `r-<roomId>`, `ask-<key>`), and hover or focus
  traces one hop. Regions **House agents**, **Chat agents**, **Work agents**,
  **Connected agents**, **Rooms** (`Open #<room>`), **Library** and
  **Projects**. Ask cards carry only **Review** and a decline (**Deny**,
  **Forget**, **Keep argue at 1.0.0**), each named for its ask, e.g.
  **Review, claude code asks for access**. There is no approve on the Map by
  design. **Show all 9 in Needs you** leads to the feed.
- **Grid.** A region named **"Agents grid"**: a `your om` card, an h2 **Your
  agents**, filter toggles **All / Chat / Work / Connected**, a combobox
  **Sort agents** (default **Name**) and one card per agent with an h3 name.
  The **Get work agents running** setup checklist sits above it. It stays
  hidden until both reads answer, offers **Guide** (Claude Code or Codex) and
  **Link** (a project), puts **Retry** on a step whose read failed, ticks a
  finished step, and goes away when both are done or on **Dismiss setup**
  (`agents/SetupChecklist.tsx`; driven 2026-12-17).
- **Needs you.** `#/agents/waiting`, h1 **"Needs you"**. A pending `@om-skills`
  update renders here as a region **Update for <name>** with **Approve <name>
  update** and **Keep <name> at <version>** (`agents/NeedsYou.tsx:894`). The
  consent rows' labels are `Allow`, `Accept` and `Reject`
  (`agents/NeedsYou.tsx:280-317`); on `?roster=none` the visible pair is
  **Allow** / **Deny**. On the default fixture the feed's buttons read, in
  order: **Review**; **Approve argue update** / **Keep argue at 1.0.0**;
  **Allow** / **No** (two knocks); **Yes, remember it** / **No, forget it**;
  **Dismiss: <text>** (two); a **Coding Plan review** region with **Review
  Plan**; and, for the doc proposal, **Review the edit to
  playbooks/momentum.md** then **Accept** / **Reject**. Pressed
  2026-10-30 on `/rooms/`: **Allow** took **Needs you** from 9 to 8, **Approve
  argue update** and **Yes, remember it** to 6, and a **Dismiss** to 5. Each
  row settles after about a second. **Accept** changed nothing, because the
  fixture scripts no proposal accept route.
- **A library edit opens what it changes** (`657100e5`). The doc proposal row
  (`[data-testid="pending-edit-row"]`, "research bot proposed an edit ·
  playbooks/momentum.md") shows its path as a link-styled door:
  `button.needs-door[data-testid="pending-edit-review"]`, named **Review the
  edit to <path>**, titled "See what this edit changes", with an eye icon
  (`EditDoor`, `AgentCenterWork.tsx:506`; Needs you `agents/NeedsYou.tsx:844-852`).
  The Grid's Needs you strip shows the same door without the "proposed an edit
  ·" words (`agents/NeedsYou.tsx:729-738`). A click opens the shared proposal
  review over the Agents page, not Your Library: a `role="dialog"` **Review the
  agent's proposal** with **Result** / **Changes** tabs, **Accept merge**,
  **Later**, and **Keep current note (reject)** inside the **Other ways out of
  this** disclosure (`useProposalReview`, `DocProposals.tsx:387`, hosted at
  `AgentCenterPane.tsx:353`). The fixture has no `proposals/review` route, so
  on the bare fixture the click does nothing visible; the recipe below stubs it.
- **Agent page.** `#/agents/a/<id>` on `/rooms`, `/chat/agents/a/<id>` on cloud.
  Old `#/agents/badge/<id>` addresses rewrite there (`src/lib/routing.ts:310-313`).
  Top bar: **Back to agents**, h1 `<name>`, a `switch` **Run <name>** and a
  **More actions for <name>** menu (**Review replies first**, **Check
  routing**, **Review what it learned**). Its `tablist` holds **Overview,
  Activity, Access, Settings**; every panel is in the DOM and the unselected
  ones are `hidden`, so read the visible `tabpanel`. Since `8c4c54d3` (!232) the
  centre is the your-om chat on that agent's lane: a thread rail (**New
  session**, **Search chats**), a header with the agent's face and a state chip
  (**running** / **thinking**), and the shared composer `textarea.composer-input`
  with placeholder **Message <name>**. A send shows your bubble at once, the
  your-om thinking row while it waits, then the reply with the agent's face,
  rendered markdown and **Thought for Ns**. The old **Talk to <name>** /
  **Ask <name> something** / **Try it** preview and its "Trying..." line are gone.
  Since `5c8a20a4` (!237) the right sidebar (`aside.agent-side`) is a property
  panel: no card per section (only the Needs you callout and the Settings
  **Danger zone** are boxed), one 12px muted section header, two-column label /
  value rows, ghost selects. Overview: stat strip (turns today, routed right,
  rooms; a badge shows rooms and sessions) then State / Type / Source / Runs on.
  Activity: **Work** rows with a refresh icon and relative times, or
  **Sessions** for a badge. Access (roster): **Rooms** with a **+** named **Add a
  channel for <name>** that opens the **Channel for <name>** select and **Allow
  <name> in selected channel** inline, **Can do**, **Limits** (Turns an hour,
  Model, **Reply checks** that expand per check). Access (badge): one **Rooms**
  list with each room's modes, then **Reads / Speaks / Posting / Never** as
  labelled rows (the old Places chips and per-band room rows are merged; the
  expiry clock, copy-id and stop-one-mode menu live only on the settings Agent
  access page). Settings: Memory meter and rows; a badge's **Disconnect** sits
  in the Danger zone.
- **New agent.** A dialog named **New agent** on desktop and a bottom sheet on
  phone. Groups **Agent type** (**Chat agent**, **Work agent**) and **Agent
  templates** (explain, fact-check, argue, debugger, feature), **Start blank**
  (chat only), **Cancel**, **Import** and **Continue**. Escape closes it and
  returns focus to **New agent**. **Continue** opens the inline **Create an
  agent** form ([agent-creator.md](agent-creator.md)). Cloud shows a hosted
  notice instead.

**Recipe.** On `agent-center-fixture.html` (the roster host is seeded on main,
`tools/visual/agent-center-fixture.tsx:824`), use `?theme=light` for light.
Media emulation alone does not switch the theme. The cloud host is
`/chat/tools/visual/shell-fixture.html?view=agents&alerts=quiet`. It routes to
`/chat/agents`. Since MR !244 the cloud fixture seeds a remote roster on the
agents view only (`apps/cloud/tools/visual/agents-desk.ts` over the shared
`@openmarket/chat-ui/test-support/coding-work-desk`), so Grid shows the Coding
work panel instead of the old "Create and manage your agents in the local app"
notice. Other views of that fixture are unchanged.

**Recipe (agent page and its chat).** Since `149ea33c` the
`agent-center-fixture` opens agent pages: it spreads `composerSessionFields()`
into its session and scripts `/chat/conversations`, `/chat/history` and
`/chat/turn`. Open an agent by clicking its rail row (the text starts with the
agent's emoji, so match with `includes`, not `startsWith`); the
`#/agents/a/<id>` hash on first load did not open it. `?hold=<ms>` holds the
turn's stream so the thinking state can be captured:
`agent-browser fill "textarea.composer-input" "hi"; agent-browser press Enter`,
screenshot after ~1.5 s, then again after the hold. Live verified 2026-11-10
(dark and light, argue / debugger / claude code; gallery
`http://127.0.0.1:8098/agent-sidebar/r2/`).

**Trap.** Viewport screenshots of the fixture came back solid black while the
DOM was full (the app stylesheet stops the page scrolling). Screenshot an
element instead: `agent-browser screenshot "main#root" out.png` for the pane,
`"aside.agent-side"` for the sidebar, with a tall viewport
(`set viewport 1280 1800`) so nothing sits below the fold.

**Trap.** A worktree whose `node_modules` is a symlink to another worktree
serves that other worktree's `@openmarket/chat-ui` through vite (tests still
pass, because they resolve through tsconfig paths). Give a capture worktree its
own `bun install --frozen-lockfile`; the bunfig reads `NPM_READ_TOKEN` and
`ORANGECHARTS_NPM_READ_TOKEN`, and the `.env` copies 404 (seen 2026-11-10).

**Trap.** `agent-center-remote.test.tsx` runs under the cloud config in CI
(`verify:shared` and `verify:cloud`), where `rosterReach` is `remote`; a run
with the root tsconfig takes the desk path and misses its failures. Run CI's
lanes with `bun --tsconfig-override ./tsconfig.json tools/test-fast.ts --lane
shared|cloud --no-gates <path filters>`.

**Trap.** The phone sheet (New agent, an agent's details) drags only from
`[data-sheet-grip]` or the dialog header (`lib/agents/sheet-drag.ts`).
`agent-browser mouse down/move/up` on the grip did not move it at 390 px.
In-page `PointerEvent`s did: `pointerdown` on the grip, then `pointermove` and
`pointerup` on `window`. A pull of about half the sheet's height dismisses it,
and a short pull springs back. Under host load the exit can take several
seconds, so re-check before you call a dismiss failed.

**Trap.** The Map / Grid choice is sticky, like `message=cozy`. Pressing
**Grid** writes `om.chat.agentsView` to `localStorage`, and every later load on
that origin opens on Grid. That includes `agent-center-fixture` with another
query and the shell's `?view=agents`. Remove the key before you capture a
default frame:
`agent-browser eval 'localStorage.removeItem("om.chat.agentsView")'`.

**Trap.** "Activity" names two controls on an agent page: the PERSONA rail row
and the page tab. A text match clicks the rail row and lands on
`#/agents/activity`. Use `find role tab click --name "Activity"`.

**Trap.** `tools/visual/mobile-release-readiness.visual.ts` needs a live stack
behind `/api`. On an agent lane with the parity stack down, `GET /api/away`
502s from Shell and ChatPane, and the health contract fails the navigation case
before the matrix runs. That is the environment, not the product.

**Agent creation, import, sharing and guided work are on origin/main since
`01bf4481`.** `AgentCenterSurface.tsx`, `components/roster/` and
`lib/roster-*.ts` landed there; see [agent-creator.md](agent-creator.md) for
the creator, its fixture door (`agent-center-fixture.html` → **New agent**)
and the live-lane prerequisites. **+ Wire an agent** (`AgentCenterPane.tsx:1454`)
still opens Agent Settings; it is not the creator entry point. The `/rooms/`
shell fixture's `?view=agents` scripts no roster host. The page opens on
**Map**; **Grid** shows only the `your om` card, **+ Wire an agent** and "server
apps live in server settings →" (`/chat/` adds the desk's agents; both hosts,
2026-12-27).

- The rail doors: `button` **"Your om"** and `button` **"Agents"**, joined by
  **"Browse features"** since `#846` added its feature-catalog tile — but both
  names move with state, and the two doors do not move the same way.
  **"Your om"** becomes **"Your om, not running"** when
  `session.mode === "away"` (the fixture sets it with `?mode=away`), on
  desktop and mobile alike. **"Agents"** differs by chrome: the mobile segment
  reads **"Agents, not running"**, while the desktop rail reads
  **"Agents, needs your om running"**. An armed count does not mask away: the
  desktop label states both, **"Agents, N armed, your om is not running"**,
  and only a connected, armed om reads the bare **"Agents, N armed"**
  (`Shell.tsx:3178-3193`; mobile segments `Shell.tsx:3719-3764`). So an
  `--exact` match on the bare name misses several different ways, and matching
  the mobile string on desktop misses too. Away is a whole-app state, a
  different thing from the daemon not running.

  On desktop there is a **third** state neither of those covers:
  `#829` made the rail label its destinations during a reconnect, so both
  doors carry a `railUnsettled` spelling — **"Your om, reconnecting"**
  (`Shell.tsx:3897`) and, crossing armed × away × reconnecting,
  **"Agents, N armed, reconnecting"** / **"Agents, reconnecting"**
  (`Shell.tsx:3184`, `:3189`). Two states is the old shape; matching on it
  during a flaky connect misses silently.

  **Away has a remote-control spelling too.** When the session is away and a
  remote device answers over the relay, the doors read
  **"Your om, connected remotely"** and **"Agents, connected remotely"**, or
  **"…, remote control off"** when a device is reachable but none is selected
  (`Shell.tsx:1615`; accessible names at `:3191`, `:3731`, `:3756`,
  `:3859`). The tooltips spell it with a colon instead, "Agents: connected
  remotely" (`:3142`, `:3841`), so match the name, not the tooltip. The shell fixture cannot show it: its session stub
  answers `remoteControl: () => null` (`shell-fixture.tsx:4992`). The pane
  those labels point at is driven standalone; see **Remote control** below.

  `#846` made rail zone 1 customizable, which raises an obvious question about
  these two doors: the answer is that **Agents cannot be unpinned**.
  `REQUIRED_RAIL_FEATURE_IDS = ["rail-agents"]` (`rail-layout.ts:24`) holds it
  in place while the rest became optional. `RAIL_FEATURE_IDS` is
  `rail-agents`, `rail-library`, `rail-news`, `rail-alerts`,
  `rail-browse-channels` (`rail-layout.ts:17-23`).

  **Browse channels has been retired and restored within a week — do not trust
  either memory of it.** `38d0c72d`'s T145 retired it from the catalog; `#940`'s
  F64 reversed that on request, making it *"pinnable and unpinned by default,
  like Library"*. Driven at `f7d7c987`, the "Browse features" popover ("Add to rail") offers
  **Library**, **Alerts** and **Browse channels**. Unpinned is its default, so
  an absent Browse tile on the rail is correct; an absent catalog *entry* is
  not. A missing Agents door is a regression, never a layout preference.

  `#940`'s T103 also extended folders to zone 1: feature tiles can now be
  grouped exactly like spaces, because `RailLayout.features` holds the same
  `RailNode` union (`item` or `group`) as `spaces`. The seeding recipe below
  works for both — put the `group` node in `features` instead. Proven at
  `f7d7c987`: a `features` group of `rail-library` and `rail-alerts` named
  "Tools" renders as one collapsed `[data-rail-group-id="fg1"]` in zone 1.
- **Collapsible space groups** in the rail, new in `38d0c72d` (T102). Space
  tiles can be collected into a folder: a collapsed group renders one tile with
  a 2x2 preview and a single aggregated mention badge, expands in place, and
  persists device-locally while the server keeps the flattened order. Markers
  are `data-rail-group-id`, `data-rail-group-collapsed` (present only while
  collapsed) and `.rail-group-open` on the expanded container
  (`Shell.tsx:4142-4195` for spaces; the zone-1 feature folders use the same
  markers at `Shell.tsx:3962-4000`).

  **It takes two steps to reach, and neither is a query parameter.** The
  fixture seeds one space, so there is nothing to group, and the layout is
  device-local rather than fixture-seeded. Both halves are solvable:

  ```bash
  # 1. populate the rail — ?rail=many gives s1..s7
  agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?rail=many')"

  # 2. write the layout under the fixture user, then reload
  agent-browser eval '(()=>{localStorage.setItem("om.chat.railLayout.device.u1",
    JSON.stringify({version:1,features:[{kind:"item",id:"rail-agents"}],
    spaces:[{kind:"group",id:"g1",name:"Work",members:["s2","s3","s4","s5"]},
            {kind:"item",id:"s1"},{kind:"item",id:"s6"},{kind:"item",id:"s7"}],
    collapsed:["g1"]}));return "seeded";})()'
  ```

  The key is `om.chat.railLayout.device.<userId>` and the fixture's Kyle is
  **`u1`** (`shell-fixture.tsx:1057` maps the `kyle` handle to `u1`; every
  other handle becomes `u-<handle>`). Write it under the wrong id and nothing
  happens, silently. Proven end to end on lane 18118: after the reload one
  `[data-rail-group-id="g1"]` renders collapsed and labelled *"Work"*, and
  clicking it drops `data-rail-group-collapsed`, mounts `.rail-group-open`,
  and reveals member tiles `s2`–`s5`.

  Like `message=cozy`, this write is **sticky** — it is the app's own
  persistence, not a fixture seed, so it survives every later load in that
  browser session. Remove the key before capturing any other rail frame.
- Your om: the running conversation, and its *not-running* empty state.
- The running om's **three** sub-surfaces, held in one local `surface` state:
  **conversation** (the chat), **compose** (the new-session landing), and
  **watches** (`ChatPane.tsx:562`). Settings used to be the fourth and is not
  any more: `c40dbc5d` moved it to the global Settings dialog, and
  `38d0c72d`'s F18 then **removed the OM settings and Persona rows from the om
  home rail entirely** as duplicates. `ChatPane` no longer calls
  `requestSettings` at all, and `surface === "settings"` appears nowhere.
  The only way in is Settings itself (below). `#783` collapsed the
  original alerts and schedules panes into watches — `OmAlertsSurface.tsx` and
  `OmSchedulesSurface.tsx` are deleted, `OmWatchesSurface.tsx` replaces both.
  Watches has its own file, [your-om-watches.md](your-om-watches.md).
- The Agent Center roster: your agents, their access level, and
  **"+ Wire an agent"**. This page has had a door bolted on and torn off twice
  in a fortnight, so trust the routes below rather than any remembered control:
  `#792` gave `?view=agents` a `role="tab"` pair, `#807` replaced it with a
  `nav` named "Agent pages" holding a span and a "Voice & away" button, and
  `#830` removed that nav altogether. On `40c7ff0f` there is **no** "Agent
  pages" nav, no tablist and no "Voice & away" button anywhere on
  `?view=agents`.

  On product HEAD `231c95f4`, **+ Wire an agent** opens Settings → Agent
  Settings (the source fixture shows the install-OM notice). It is not the
  creator's entry point: creating and importing an agent start at **New agent**
  (see [agent-creator.md](agent-creator.md)).

  **Since `#978` persona lives inside Agents, not beside it.** Since
  `3e9c88f3` the context rail is an `aside` named **"Agents sidebar"**
  (`AgentCenterPane.tsx:1156`) holding, top to bottom:

  - a `searchbox` **Search agents**;
  - a `nav` named **"Agents sections"** (`:1203`) — **All agents, N**, **Needs
    you, N**, **Running, N** (the counts ride the accessible names);
  - a group named **"Persona"** (`:1248`) holding a `nav` named **"Persona
    sections"** (`:1252`) — **Voice**, **Away coverage, off** (state in the
    name again, `:262-276`; with no away snapshot after a load has failed or
    finished it reads **Away coverage, status can't tell right now** and the
    visible text **Can't tell**, which the agent-center fixture and the
    shell's unmocked routes show; the shell's mocked
    `?view=agent&panel=voice|away|activity` routes read **Away coverage, on,
    78 minutes left** / **On · 78m**, re-driven 2026-11-04 at `ce14d4ba`),
    **Activity**;
  - the AGENTS list — **Open your om, <state>**, then one `Open <name>,
    <state>` row per agent.

  The standalone **"Persona" button** that `#830` added is **gone**; the three
  persona rows replaced it. Every section and every agent has its own route:
  `#/agents`, `#/agents/waiting`, `#/agents/progress`,
  `#/agents/voice|away|activity`, and `#/agents/a/<id>` for an agent's own page.
  The older `#/agents/badge/<id>` still resolves there. Read the trap in the
  Gotchas before clicking any of it from a `?view=agents` load.

  Routing is still what survives churn, but the hash moved: persona is now
  **`#/agents/<section>`**, plural, where it was `#/agent/<section>`. The
  heading is **"Persona"**. Since `417164da` each page is a `SettingsSection` of dense
  settings rows (`.ui-settings-row`, 46 px) under an uppercase section title:
  `voice` reads **VOICE** with **Edit** and **Try it**, `away` reads **AWAY**
  with a status pill (**ON**, **PAUSED**, **STOPPING** or **OFF**), and
  `activity` reads **ACTIVITY** with **Handled all**. Re-driven 2026-11-04 on
  the mocked routes at `ce14d4ba`. "Research om is covering you" and "Away
  activity" are gone. Row handles are in
  [persona-setup-and-editing.md](persona-setup-and-editing.md).

  **"Your voice could not be loaded. Try again in a moment." is the
  diagnostic.** Since `417164da` the loading and load-failed states keep the
  **Voice** section title (`PersonaPanel.tsx:482`, `:831`); the old `h1`
  "Your voice" is gone. The failure copy and a **Retry** button sit inside the
  section, so a Voice page with no rows and that line is the panel telling you
  the profile did not load. On this lane that almost always means the route
  problem below (re-driven 2026-11-04 on `?view=agents&panel=persona`).

  **Where the three persona tabs render has now moved three times** — the
  panel's own strip, then the om session rail (`.om-session-persona-nav`,
  deleted by `38d0c72d`), then the panel's strip again, and since `#978` the
  Agents sidebar's "Persona sections" group. Driven at 1440x900 on
  `?view=agent&panel=voice`: `.persona-hub-tabs` is **absent** and
  `.om-session-persona-nav` is absent; the only persona controls are the
  sidebar rows. `.persona-hub-tabs` still exists in source
  (`PersonaPanel.tsx:110`) behind `navigation = "inline"` (`:71`), but no route
  in this lane renders it. Match the sidebar group by name, not either class.
  "Away coverage" survives as a *row* label after ceasing to be a heading, so
  matching it proves the sidebar, not the panel you landed on.
- The consent queue: agents asking for access, with Allow / No, and the
  review pair Accept / Reject.
- Entry points out: "Message", "Agent settings", "How agents work", and the
  pointer that server apps live in server settings.
- **OM Settings, through Settings.** `c40dbc5d` added **OM Settings** and
  **Persona** rows to the Agents group of user settings; `#978` then **retired
  the Persona row** ("now that Agents is its home"), so only **OM Settings**
  remains (`UserSettings.tsx:295-299`), supplied by `Shell.tsx:4654`. That is
  why the shell's settings nav is **nineteen** entries while the settings
  fixture shows eighteen — the settings fixture does not pass `omPage`. Open
  it through the shell instead:
  `shell-fixture.html?view=settings&settingsPage=appearance` renders all
  nineteen, OM Settings included (counted 2026-12-16 on both hosts). See
  [settings-and-appearance.md](settings-and-appearance.md).
- **Remote Control `operation` verb (on origin/main since `2a737b9e`).** Beside turns and the session rail, an away session can run named persona/away operations on the selected device: `remoteOperation(name)` in `packages/chat-ui/src/lib/remote-operation.ts`; the operator registry it reads (`registerRemoteOperator`) moved to `lib/remote-operator-registry.ts` and is re-exported. With no registered operator every call answers 503 `remote_offline`. A device advertises `operation.v1` in `hello_ack`; the daemon answers `operation.accepted` then `operation.response` parts, and the client gives up after 8 s without an accept and re-checks the desk at most every 15 s. See persona-setup-and-editing.md "Hosted /chat/ over Remote Control" for the rig.
- **Remote control (away).** `RemoteHome` in `RemoteControlPane.tsx` is the om
  pane of an away session that drives a desktop's om over the relay. It
  reuses the session rail with **no Watches destination**
  (`showWatches={false}`, `RemoteControlPane.tsx:142`: the cloud pane has no
  watch RPC), the shared tool-activity presentation, and a composer with an
  **"Add context"** button that opens `OmComposerContextPopover` for picking
  a doc, channel or topic reference. That button renders only on a private om
  composer with no lane toggle and no target (`Composer.tsx:6484-6485`),
  so the shell fixture's not-running om never shows it.

  Relay-history tool rows now prefer non-empty `personText` (the result phrased
  for the person) and fall back to `content` when it is missing or blank. Open
  **Expand tool activity** in `remote-home-fixture.html?state=live` to inspect
  the shared presentation (`tool-result-text.ts:4`, `remote-control.ts:1961,
  1914`). That seed does not provide a `personText` comparison.
- **Agent access consent card** (`AgentConsentCard.tsx:594-840`, one per
  pending request at `Shell.tsx:4433`). The shell polls the daemon's pending
  asks (`useAgentGrants`, `Shell.tsx:1618`). The card reads "Agent asks for
  access" when a post capability or a whole room is asked, otherwise "Agent
  asks to read" (`AgentConsentCard.tsx:608`). It shows the badge and session,
  the quoted reason, and one checkbox row per resource. Since `d7dab2cd` a
  room's read, contribute and post entries collapse into ONE row tagged
  `room` (`askRowsOf`, `:65-83`) whose `[data-testid=room-access]` reads
  "read and post", or "read, posts wait as drafts" / "read only, posting is
  off" when the badge's send mode is pinned (`:663-667`,
  `lib/agent-deputy-policy.ts`). Then the **Grant expiry** radiogroup
  (`:776`; 1 hour, 8 hours, 7 days, Never), **Deny**, and **Approve**, or
  **Approve N of M** when a row is unticked, M counting rows
  (`:822-833`). A posting ask (one `deputy` entry for `posting`) draws
  instead "Let <badge> post on its own?", a `POSTS` row "as itself, anywhere
  you can post", **Keep as is** and **Yes** (`:543`, `:582`). Resolving toasts
  "Agent access approved" or "Agent access denied" (`Shell.tsx:4446-4448`).
  `/rooms/` only: `apps/cloud/src/lib/om-daemon.ts:320-322` returns null for
  `fetchPendingGrantRequests`.
- **Agent draft reason line** (`AgentDraftReason.tsx`, the dock's `reason`
  slot at `Composer.tsx:5493-5494` and `:5577-5578`). When the badge's
  posting policy is not `allow`, or a post block covers the room, a line
  under the dock head reads "<badge> is set to draft", "<badge> is set to
  block posts" or "<badge> never posts in this channel"
  (`AgentDraftReason.tsx:23-27`, `[data-agent-dock-reason]`). The first two
  offer **Let it post on its own** (`:93`), which sets the posting policy to
  `allow` and toasts "<badge> posts on its own now" (`:73`). The auto-send
  switch is gone since `d7dab2cd`. `/rooms/` only: the cloud
  `fetchAgentDeputyPolicy` returns null (`apps/cloud/src/lib/om-daemon.ts:443-447`),
  so no line is drawn there.
- **Where a badge never posts.** The badge page's **Access** tab lists
  "Never posts in" places with **Add a room or server** (a picker named
  "Rooms and servers") and a **Remove** per row named "Allow posting in
  <place>" (`settings/PostBlockList.tsx:65`, `:76`, `:142`; mounted at
  `settings/BadgeDetail.tsx:1669`). A channel's **Your agents...** dialog
  offers **Never post in this channel** and, once blocked, **Allow posting
  in this channel** (`AgentExceptions.tsx:239-247`). Both write the badge's
  `postExclude` list and toast "Never posts in <place>" / "Posts in <place>
  again" (`AgentExceptions.tsx:754`).
- **Keep a channel or server out of Away coverage.** **More channel actions**
  holds one Away entry (`ChannelHeaderMenus.tsx:391-402`): **Exclude from Away
  coverage**, **Include in Away coverage** once excluded, or a disabled
  **Excluded from Away by server** with "Include the server from Voice & away"
  when the whole server is out. The **Where** directory of the Away panel has
  **Exclude server** / **Include server** on each server group
  (`AwayPanel.tsx:1520`); an excluded server's rooms are disabled with
  "Excluded with this server; include the server to restore it." (`:1556`).
- **"Away coverage ended" toast** (`Shell.tsx:1419`, `useAwayRecapNotice` at
  `lib/away-store.ts:545`). When an active session ends on its own (no stop
  from you), the next poll (every 5 s, `LIVE_POLL_MS`, `:18`) toasts "Away
  coverage ended. Your Activity recap is ready." and the Away indicator
  leaves.
- **Server vault** (`components/roster/RosterVaultSection.tsx:363`, mounted by `AgentCenterSurface.tsx:407`): a collapsed panel at the foot of the Agents grid, beside Coding work. A **Server channel** select picks one of your server channels; with none it reads "Join a server channel to view its vault." A chosen channel shows up to four panels, each with its own refresh: **Vault map** (`roster/RosterVaultMapPanel.tsx:531-571`: how many contributions await review, then one row per public page with its path, kind, status, assignee, an **Open <title>** button and a **Warnings** disclosure), **Chat guidance** (a **Use server guidance in chat** switch with **Save preference**, `RosterVaultSection.tsx:230-260`), **Vault settings** and **Server catalog**. A panel that cannot reach the daemon's vault service reads "Vault service is unavailable." Driven 2026-12-09 on `/rooms/`, see "The Server vault panel" below.

- **How Away replies** (`AwayPanel.tsx:1248`): direct messages and mentions each
  take "All conversations" or "Questions and requests only", with a switch that
  acknowledges messages that need you. **Total reply limit** is set before a start.
- **One Away activity row** (`AwayPanel.tsx:1851`): opens to what was asked, why
  it was left, and what to do next, with **Open** and its own **Handled** box.
- **OM Settings** (`OmSettingsSurface.tsx:845`, `:1147`, `:1185`) also adds a
  webhook, sets one shared daily ceiling for every venue, and has **Act without
  asking**.
- **Needs you kinds** (`roster/RosterInbox.tsx:93`, `:278`): besides remember and
  near-miss, a learned change with **Compare** and **Accept the change**, a rule
  with **Where this rule applies** and **Accept this rule**, and a suggestion
  with **Mute suggestions like this**.
- **A posting window for a badge** (`settings/BadgeDetail.tsx:539`, `:2183`): the
  badge page's **Access** tab lets it post in chosen places for a set time.
- **Connect your om** (`RemoteControlPane.tsx:391`): Remote control with no
  computer found shows the enable command to copy and **Check again**.

## How to get to it (user POV)

Top of the rail there are two faces. **Your om** opens your own assistant —
or tells you it is not running and how to start it. **Agents** opens a board of
everything agentic around you: who is waiting on a decision, which agents you
have wired, and what each is allowed to touch.

When an agent asks for access, a card appears in the app: tick what to allow,
pick how long, then Approve or Deny. In a channel with an agent draft from a
badge set to draft, **Let it post on its own** lets it post without you; the
badge page's **Access** tab and a channel's **Your agents...** dialog keep it
from posting in chosen places. A channel's `…` menu
keeps it out of Away coverage, and the Away panel's **Where** list does the
same for a whole server. When Away runs out by itself, a toast says so.

## Driving it with control-om-chat

Three harnesses, and they reach different parts.

| Route | State |
|---|---|
| `shell-fixture.html?view=agent` | Your om — the not-running empty state, unless `/healthz*` is stubbed (see Gotchas) |
| `shell-fixture.html?view=agent&omSessions=drafts` | Local Research A/B draft seed. Reaches the rail reproducibly with the `**/healthz*` route stub (see [your-om-drafts.md](your-om-drafts.md)) |
| `shell-fixture.html?view=agent&omSessions=daemon` | Real `OmSessionState` adapter for a daemon-served lane; it does not bypass presence or provide watch data |
| `shell-fixture.html?view=agents` | The Agents page in the shell, h1 **Agents**, `#/agents`: **Map** / **Grid**, **Templates**, **New agent**, the **All agents** / **Needs you** / **Running** filters, PERSONA nodes **Voice**, **Away coverage** and **Activity**, and under AGENTS `your om`, with **OM daemon**, **Claude Code** and **Codex** each reading "can't tell" (no roster host, so no other agent; measured 2026-10-31) |
| `shell-fixture.html?view=agent&panel=voice` | Agents → `#/agents/voice`, **VOICE** rows for the card "Current" v4, mocked and loaded |
| `shell-fixture.html?view=agent&panel=away` | Agents → `#/agents/away`, **AWAY** **ON** with **Pause** and **I'm back**, "Replies as Current" |
| `shell-fixture.html?view=agent&panel=activity` | Agents → `#/agents/activity`, **ACTIVITY** with **Handled all** and the **Away session** combobox |
| `shell-fixture.html#/agents/voice` | The same Voice page from the bare hash — mocked, loads |
| `shell-fixture.html#/agents/away` | **Not** the seeded coverage: reads "Away coverage unavailable". Use `?view=agent&panel=away` |
| `shell-fixture.html?view=agents&panel=persona` | **Legacy.** Lands on `#/agents/voice` unmocked — see Gotchas |
| `shell-fixture.html#/agent/voice` | **Legacy** singular hash. Same unmocked failure |
| `agent-center-fixture.html` | The Agents page standalone with a scripted roster host: Map (default at 1440), Grid, **Needs you, 9**, agent pages, **New agent** and a pending update for argue. Also takes `connections=none`, `roster=none`, `identity=anonymous`, `theme=light` and `zoom=200`. The old `roster=work-builder\|work-proof\|projects` values are gone; any `roster=` other than `none` renders the default (see [agent-creator.md](agent-creator.md)) |
| `agent-center-fixture.html#/agents/a/inst_argue` | An agent's own page: h1 **argue**, **Run argue**, **More actions for argue**, tabs Overview / Activity / Access / Settings. `#/agents/badge/<id>` rewrites to `#/agents/a/<id>` |
| `agent-center-fixture.html?roster=none` | No roster host: **Needs you** (Allow / Deny rows), the `your om` card and the connected agents only |
| `remote-home-fixture.html?state=<s>` | The away remote-control pane. `snapshot`, `older` (Load older), `recovering`, `approval` (Approve / Deny), `live` (Stop), `empty` (greeting and prompts), `unsupported` ("Conversation history is not supported by this device") |

Handles that resolve today, in the shell at `?view=agents`:

```bash
agent-browser find role button click --name "Your om"
agent-browser find role button click --name "Agents"
agent-browser find role button click --name "How agents work"
agent-browser find role button click --name "Agent settings"
agent-browser find role button click --name "+ Wire an agent"

# Persona rows sit in the sidebar's "Persona sections" group (#978), but
# clicking them from a ?view=agents load fails — see Gotchas. Use the routes.
```

And in the standalone `agent-center-fixture.html`, which is where the
decision surface actually has content:

```bash
agent-browser find role button click --name "Grid" --exact
agent-browser find role button click --name "Needs you, 9" --exact   # -> #/agents/waiting
agent-browser find role button click --name "Open argue, 2 need you" --exact  # -> #/agents/a/inst_argue
agent-browser find role tab    click --name "Access" --exact
agent-browser find role button click --name "More actions for argue" --exact
agent-browser find role button click --name "Back to agents" --exact
agent-browser find role button click --name "New agent" --exact
```

**The fixture lands on the Map, not the queue.** Open
`agent-center-fixture.html`, then click the sidebar button **Needs you, 9**
(or load `#/agents/waiting`) before driving the consent controls. The page's h1
becomes **Needs you**. On the Map, each ask card offers only **Review** and a
decline, named for the ask (**Review, claude code asks for access**, **Deny,
claude code asks for access**). The AGENTS rail names its doors with their
state: `Open your om, idle`, `Open claude code, 2 need you`, `Open backtest
helper, connected`.

The old `Waiting on you · 4` header and its uppercase trap are gone with the
Roster page; nothing under `components/` renders that string at `47cb13bf`.

### Invite an agent to a channel (added 2026-10-28)

In a channel, open **More channel actions** (the header `…`). Its menu has 14 items on the default fixture: Join voice, Brief, Invite people, **Invite agent**, Your agents..., New topic..., Summon your om, Media and files, Channel settings, Mark as read, Notification settings, Mute channel, Convert to alerts..., Copy channel link (re-read 2026-11-20 at `7e3f0cde` on both hosts: **Hide to-dos** is gone off Projects, and **Media and files** is new). Since `0f3fd22c` **Convert to alerts...** is left out on a channel with a live alert feed, so such a channel has 13 (see [alerts.md](alerts.md)). **Invite agent** (`ChannelHeaderMenus.tsx:123`; absent in away mode) opens a dialog named **✦ Invite your agent to #ops**. With no badge wired, it reads "No agent badge is wired yet. Run the command below: it wires your Claude Code, asks for read access to this channel, and the consent card appears right here.", then shows `om claude "#ops"` with **Copy**, **Open Front Desk** and **How agents work**. No daemon is needed for this state.

`find role menuitem click --name "Invite agent"` missed the item once while the menu was still opening. Take a snapshot and click the item by its ref instead. Driven on `/rooms/` and `/chat/` 2026-10-28 at `2dd7aad1` (frames 13, 42). The wired-badge state, the consent card and the **Channel agents** panel need a daemon with a wired badge.

### The Agents page on /chat/ through the desk (on main since `39f5b49a`)

The hosted `/chat/` Agents page reads and drives the owner's agents on their own daemon over Remote Control, with nothing desk-only. Every roster RPC has a `roster.*` operation name (`packages/rooms-client/src/roster/remote-routes.ts`, monorepo `c7c8c6f95`), the cloud host's roster transports send them through `remoteOperation` (`apps/cloud/src/lib/roster-desk.ts`), and roster support on `/chat/` comes from `roster.capabilities` instead of `/healthz` (`packages/chat-ui/src/lib/roster-support-state.ts`, `roster-desk-support.ts`). `/rooms` is unchanged.

- **What a user sees on `/chat/agents`.** The desk's agents in the Map and Grid; **Templates** and **New agent** enabled; `your om` reads idle when the desk answers. The brain chips wear the om mark (**OM daemon**) and the official Claude and OpenAI marks (**Claude Code**, **Codex**; faded when not set up).
- **Desk offline.** "Your desk is offline. Your agents load when om at your desk is running." within about 5 s of the lane stopping; it recovers by itself about 10 s after the desk returns. Not opted in reads "Remote control is off at your desk. Turn it on with om agent remote enable."
- **Fixture lane (no relay), driven 2026-11-04 on main at `ce14d4ba`.** `/chat/tools/visual/shell-fixture.html?view=agents&alerts=quiet` lands on `/chat/agents` with **Map**, **Grid**, **Templates** and **New agent**, and the page read "Your desk is offline. Your agents load when om at your desk is running." (`remote-unavailable.ts`, passed as the Agents notice at `AgentCenterSurface.tsx:374`). That was true until `3426f0db`: the cloud fixture now registers a scripted desk on this view (`apps/cloud/tools/visual/shell-fixture.tsx:131`, `agents-desk.ts`), so the offline notice no longer shows on this route. Driven 2026-11-22 at `4b6f42b4`: the page lists **your om** with **OM daemon, ready**, **Claude Code, ready** and **Codex, not set up**, and its foot reads "your desk · running". The sidebar's **Away coverage** still reads "Can't tell". The offline notice and the other desk states (off, outdated, busy, no answer) need a stopped lane, a registered operator or the rig.
- **Driven 2026-11-03 on the branch rig** (a branch receipt; the rig pass was not repeated on main) (`/Users/dboon/Documents/dev-notes/om-agents-cloud-parity/rig/README.md`: relay 18120, store 18121, lane 18123, fake model 18124, cloud vite 4178 with `/chat/api` → store): **Run explain** paused and resumed explain on the desk; **Try it** returned the reply and three checks; **Check routing** ran `roster.instances.eval` ("Routes correctly 67%"); **Allow** granted explain into **ACP Rig / ops** ("explain can read and reply in ACP Rig / ops"); `@explain what is a funding rate` posted in `#general` from `/chat/` got explain's reply threaded under it within 3 s (run `door: mention`). `/rooms` Agents matched origin/main by pixel diff (60 px, status dots). Evidence: `http://127.0.0.1:8098/agents-cloud-parity/u7-r5/` (and `u7-r3`).
- **Pending live (tests only):** work-run live polling (3 s, at most three runs), run Pause and Steer, vault and catalog writes, Needs-you decisions and **File as source** on `/chat/` (the rig had no work runs, vault, inbox items or room with history for them).

Rig gotchas: run the cloud vite from the realpath `/Users/dboon/gitlab/...` (a `/Gitlab/` path splits vite's module graph and the Remote Control registry reads empty, so every operation answers `remote_offline` with zero frames); a fake model must send `post_reply` with `room` and `replyTo` or the desk refuses "Roster posts must stay in room <id>"; the first sidebar load marked never-read rooms `joined:false` (fixed on the branch at chat `c3f5ced0`), which empties the Allow picker.

### Agent page panels and Fleet health (added 2026-10-31)

On `agent-center-fixture.html`, **Grid** ends in a `details.agents-health`
whose `summary` reads **Fleet health · last 24 hours** (`agents/FleetHealth.tsx:22-28`).
It is closed by default; clicking the summary opens eleven measures: duplicate
posts, recovered runs, completed per recovery, posts refused by checks, queue
wait (typical and 95%), runs interrupted, time to cancel, owner interventions
per run, updates rolled back, suggestions accepted ("not measured yet") and an
estimated API-equivalent cost.

An agent page (`#/agents/a/inst_argue`) has four tabs, **Overview**,
**Activity**, **Access** and **Settings** (there is no Sessions tab). Since
`5c8a20a4` its side reads as one property panel: every block is a
`section.agent-section` with an `h2.agent-section-h` heading, drawn by
`Section` (`agents/AgentPanels.tsx:227-248`); a selector on the old
`.agent-box-h` finds nothing. Each tab's panel stays mounted but hidden, so
read `offsetParent` or the selected tab, not a bare count. For `argue`:
**Overview** shows the sections **At a glance** and **Details** (the
**About** lead, `:264`, renders only when the agent has one); **Activity**
shows **Work** (`section[aria-label="Work for argue"]`); **Access** shows
**Rooms**, **Can do** and **Limits** (`Access for argue`, `What argue can
do`, `Limits for argue`); **Settings** shows **Memory** (`:301`) with a
`role="meter"` named **Memory used** (`:316`; `aria-valuenow` 29, not a
progressbar). The **Today** box is gone. **This hour** (`:441`), **Agent
settings** (`:339`), **Full access** (`:493`) and the **Stop access to
<label>** chips (`:402`) did not render for `argue`. Use `find role tab`,
because **Activity** is also a rail row. Driven 2026-11-13 on `/rooms/`
(18170) at `504b08d5`; frames `34-rooms-agent-page-*`.

At 390×844 the agent page is full-screen (header **argue · Idle · Chat agent**,
composer **Message argue**) and its side panels live behind the kebab
**Details for argue** (`aria-haspopup="dialog"`, `AgentPage.tsx:128-146`),
which raises the **argue details** sheet: `role="dialog"` with
`.agent-sheet-head[data-sheet-grip]` and **Close details**, 591 px tall. The
sheet drags with synthetic pointer events (`lib/agents/sheet-drag.ts`):
`pointerdown` on the grip, then `pointermove` and `pointerup` on `window` with
the same `pointerId`, paced with short awaits. A 60 px pull sprang home
(`translateY(60px)` → 52.7 → 17.5 → 2.6 → `""`) and a pull past half the
height left the screen (531 → 578 → unmounted). Driven 2026-11-01 at
`936f5b64` on `/rooms/` (18137).

**The spring needs a visible page.** The settle runs on
`requestAnimationFrame`, and a page that is not the most recently created one
in the shared headless browser reports `document.hidden === true` with no rAF
ticks: there the sheet followed the finger and then froze mid-air on release.
Open a fresh session for the drag, or check `document.visibilityState` first.
The fixture also forces the `reduced-motion` class on `<html>`.

**Update for argue** is the `RosterUpdateNotice` section (`roster/RosterUpdateNotice.tsx:78`)
and mounts in the **Needs you** feed (`agents/NeedsYou.tsx:894`), not on the
argue card or the agent page. The Grid's own **Needs you** summary at the top
of the page also lists it, as the row "argue wants to update to 1.1.0" with
**Approve** and **Keep** (accessible names **Approve argue update** and **Keep
argue at 1.0.0**; seen 2026-11-22). The fixture's
`decideUpdate` clears the offer (`agent-center-fixture.tsx:733-740`), but
pressing **Approve argue update** leaves the section on screen. **That is the
fixture, not the product** (traced 2026-12-27, `n1227a-argue-approve-gap`): the
fixture returns the same `instances` array on every read (`:687`), and the page
rebuilds **Needs you** only when it gets a new one
(`lib/agents/use-agents-page.ts:421-433`). A daemon's answer is always new. Flip
any agent's **Run** switch, which makes a new array, and the answered section
leaves.
**More actions for argue** listed two items tonight, **Check routing** and
**Review what it learned**; the 2026-10-30 record counted three.

### Agent post faces (added 2026-11-04)

Since `d7cc0c8f` an agent's post wears a face that says whose agent it is
(`Avatar.tsx:190-230`):

- **The owner's picture with the agent mascot in the corner** when the entry
  carries its owner's `userId` and the owner has a picture: the image plus
  `span.avatar-agent-mark[data-agent-mark]`, which moves to the top corner when
  a presence dot is shown.
- **The mascot on the agent's coloured tile** (`span[data-avatar-face]` holding
  `svg[data-agent-mascot="mono"]`, coloured by the agent's name) when the owner
  has no picture or the id is an app account (`@om-agent` and similar).

Faces show only in the cozy layout: the default chassis rows render no
`[data-avatar-face]`. On `shell-fixture.html?view=topic&topic=cpi-print-aug&message=cozy&alerts=quiet`
the **om** (**AGENT**) post "target unchanged 4.25-4.50%…" wears the mono mascot
on a tile with no corner mark, on `/rooms/` and `/chat/` (driven 2026-11-04 at
`ce14d4ba`, `avatar-01-agent-tile`; re-driven 2026-11-05 at `873a57ce`). Since
`b99778ec` the mascot has no headset: the `svg` holds only the blob `path`, the
visor `rect` and two eye `circle`s.

**The AGENT chip** (since `b99778ec`; ink since `713f95f4`). An agent's name
carries `span.agent-chip.agent` reading **AGENT** (it read "✦ APP"), with
`aria-label` **OM Agent** and a one-colour mascot glyph
(`.agent-chip-glyph.is-mascot`). Verified agents read **AGENT** after a check
and are labelled **Verified Agent**. A webhook still reads a grey **APP** and a
system post **SYSTEM**; the shell fixture seeds no webhook row, so the APP chip
needs a row seeded through the shim ("Deploy bot APP", driven 2026-12-17 on both hosts). The chip prints `--on-agent`: on the
cpi-print-aug **om** post it measured ink `rgb(8, 10, 13)` on `rgb(147, 161,
175)` in dark and `rgb(241, 243, 246)` on `rgb(78, 90, 102)` with `theme=light`,
the same on both hosts. There is no `data-*` on the chip; assert the class and
text. Clear `om.chat.messageDisplay` after (see
the README). The owner-picture face was driven 2026-12-17 on both hosts by
mounting `Avatar` with an owner who has a picture (`n1217-owner-face`): an agent
shows the picture with the mark, the same person posting shows the picture with
no mark, and an app account shows the mascot only. No fixture seeds such a
message row.

### Review a library edit from Needs you (added 2026-11-14)

`agent-center-fixture.html` answers `GET /api/library/proposals` with `prop_1`
but has no `/api/library/proposals/review` or `/accept` route, and it assigns
`window.fetch` itself. An init script that wraps that assignment answers both:

```bash
cat > "$SCRATCH/fixture-proposal-review-stub.js" <<'JS'
(() => {
  const proposal = { id: "prop_1", docId: "doc_1", spaceId: "s1", path: "playbooks/momentum.md", baseRev: 4,
    credentialId: "agcr_research", agentName: "research bot", runId: null, note: "", createdAt: Date.now() - 1860000 };
  const routes = {
    "/api/library/proposals/review": () => ({ proposal, base: "# Momentum\n\nEnter on breakout.\n", mine: "# Momentum\n\nEnter on breakout.\n",
      theirs: "# Momentum\n\nEnter on breakout with volume.\n", headRev: 4, headAuthor: "kyle", headNote: "", archived: false }),
    "/api/library/proposals/accept": () => ({ result: { status: "published", rev: 5, path: "playbooks/momentum.md", unchanged: false } }),
  };
  const seen = (window.__proposalCalls = []);
  const wrap = (f) => (i, o) => {
    const u = String(typeof i === "string" ? i : (i && (i.url || i.href)) || "");
    const p = u.replace(/^https?:\/\/[^/]+/, "").split("?")[0];
    const hit = Object.keys(routes).find((k) => p.endsWith(k));
    if (hit) { seen.push(hit); return Promise.resolve(new Response(JSON.stringify(routes[hit]()), { status: 200, headers: { "content-type": "application/json" } })); }
    return f(i, o);
  };
  let inner = window.fetch.bind(window);
  Object.defineProperty(window, "fetch", { configurable: true, get: () => wrap(inner), set: (v) => { inner = v; } });
})();
JS
agent-browser --init-script "$SCRATCH/fixture-proposal-review-stub.js" open about:blank
agent-browser open "$(control-om-chat url 'tools/visual/agent-center-fixture.html#/agents/waiting')"
agent-browser eval '(()=>{const l=document.createElement("link");l.rel="stylesheet";l.href="/rooms/packages/chat-ui/src/components/doc-review.css";document.head.appendChild(l);return 1})()'
agent-browser find role button click --name "Review the edit to playbooks/momentum.md"
# dialog "Review the agent's proposal": "Both changes fit. Nothing to choose." and Accept merge
agent-browser find role button click --name "Accept merge"
# window.__proposalCalls: ["/api/library/proposals/review", "/api/library/proposals/accept"]; the dialog closes
```

Driven 2026-11-14 on `/rooms/` (18173). Without the stub the click makes no
request the fixture answers and no dialog opens. The `eval` line adds
`doc-review.css`, which both apps' `main.tsx` import but
`agent-center-fixture.tsx` does not; without it the dialog renders as unstyled
text below the feed instead of covering the page (a fixture gap, not product
behavior). The row stays after **Accept
merge** because the fixture's proposal list is static. Not driven: **Keep
current note (reject)**, **Later**, a conflict pick, and the Grid strip's door.

### A busy daemon no longer blocks the page (added 2026-11-25)

Since `28629ae6` every `/rooms/` daemon call goes through one door,
`@openmarket/chat-host/lib/daemon-fetch` (`src/lib/daemon-fetch.ts`). Finite
reads, meaning GET/HEAD plus the POSTs the daemon classes as reads
(`DAEMON_READ_POSTS`, `:88`), are laned: at most 2 in flight across every tab
(Web Locks `om-daemon-read-<slot>`, `DAEMON_READ_LANE`, `:58`), first in first
out, with a 20 s deadline that counts queue time (`:54`). Writes and `long`
calls skip the lane. A user sees no new text: the page, the relay and static
files simply stop queueing behind a stalled daemon. `/healthz` reads time out
at 15 s (`packages/chat-ui/src/lib/om-health.ts:62`). `/chat/` resolves the
door to a plain `fetch` (`apps/cloud/src/lib/daemon-fetch.ts`), so it has no
lane and no deadline.

Driven on `/rooms/` (18186) `agent-center-fixture.html` at `557ee9ed`. The
fixture assigns `window.fetch` itself, so an init script that defines
`window.fetch` as a getter/setter wraps the fixture's routes from the outside,
holds every `/rpc/v1/`, `/api/library/` and `/healthz` request for N ms, and
logs start, end, abort and the in-flight count (`agent-browser --init-script
<file> open about:blank`, then open the fixture):

- With a 3 s hold the door's reads went out strictly in pairs:
  `agent-credentials/list` + `agent-grants/list`, then `agent-tokens/list` +
  `agent-grants/requests`, then `integrations/status` + `agent-remote/status`,
  then `/healthz` + `/api/library/proposals`, about 3.1 s apart. The page
  rendered its rail and lists while they queued. The in-flight peak read 4 only
  because the fixture's own roster IO (`GET /rpc/v1/roster/brains`, `.../projects`,
  `tools/visual/agent-center-fixture.tsx:663`) does not use the door.
- With a 25 s hold, `agent-credentials/list` and `agent-grants/list` aborted at
  20,093 ms, and the page still showed **Agents**, the persona column, **OM
  daemon, ready** and the agent rows.

Still `live verification pending`: the shared boot reads (`SettledShare`,
`lib/settled-share.ts`), which need a real roster transport; the news boot
retry after 30 s (`lib/news.ts`, use `grep -a`), because the shell fixture's
news store is inert; the import stepper's 20 s GET deadline; and a truly busy
daemon, which needs the daemon-served rig.

### The agent access consent card (added 2026-11-29)

`/rooms/` only. The kept init script
`run-artifacts/vomc-tools/init/agent-grants.js` answers
`/rpc/v1/agent-grants/<verb>` (`requests`, `list`, `resolve`, `add`,
`revoke-capability`) through a `window.fetch` getter and setter, records
every call in `window.__agentGrants.calls`, and with `?grantAsk=1` seeds one
pending ask, `req-1` from `cred-claude` (session `tag-a`): post on `#ops`,
read on `#deploys`, reason "Reply to the deploy question". Below, `$T` is
`run-artifacts/vomc-tools`, and `init/shim.js` is the session-capture shim.

```bash
agent-browser --init-script "$T/init/shim.js" --init-script "$T/init/agent-grants.js" open about:blank
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=room&alerts=quiet&grantAsk=1')"
# wrap __om.toast to record, then read [data-testid=agent-consent-card]
#   "Agent asks for access", "cred-claude · tag-a", "Reply to the deploy question";
#   since d7dab2cd one [data-testid=consent-row] per room, "#ops room read and post" and
#   "#deploys room read and post" ([data-testid=room-access]), no capability chips;
#   radios 1 hour, 8 hours, 7 days, Never (Never checked);
#   buttons Manage or revoke grants in Front Desk, Deny, Approve
# click the second input[type=checkbox] in the card -> the button reads "Approve 1 of 2" (rows, not entries); click it again
agent-browser find role radio click --name "7 days"
agent-browser find role button click --name "Approve" --exact
#   the card leaves; toast ["Agent access approved","success"];
#   resolve body {"id":"req-1","approve":"all","ttlMs":604800000,"resolvedBy":"gui"}
```

For the deny path reload, then `find role button click --name "Deny" --exact`:
the card leaves, the toast is `["Agent access denied","info"]`, and the
resolve body is `{"id":"req-1","approve":[],"ttlMs":null,"resolvedBy":"gui"}`.
The step blocks are `n1129-consent-card-approve` and
`n1129-consent-card-deny` in `steps-n1129.txt`. Driven 2026-11-29 on
`/rooms/` (18186). `/chat/` is not proved: its `fetchPendingGrantRequests`
returns null (`apps/cloud/src/lib/om-daemon.ts:320-322`), so no card can
appear there.

**More asks than fit.** Three consent cards show at most; the rest sit behind
one button, "2 more agent asks waiting · review in Front Desk" ("1 more agent
ask waiting…"), which opens Front Desk (`AgentConsentCard.tsx:846-889`; driven
2026-12-17 on both hosts, `n1217-consent-overflow`).

### An agent that hit its hourly limit (added 2026-12-17)

When your agent runs into one of its hourly limits, a card appears beside the
consent cards: "Your agent hit its 20 posts/hour cap in #ops", then "claude-code
waits until 04:56 AM. Raising takes effect now." (`AgentBudgetNotice.tsx`,
mounted at `Shell.tsx:4472`). A reads limit names no channel.

- **Raise** doubles the limit, up to 1,000,000, toasts "Posts cap is now
  40/room/hour" (or "Reads cap is now N/hour") and closes the card. Past that
  ceiling the card has no **Raise**.
- If the hour is already over, **Raise** changes nothing, toasts "That hour
  already rolled, so the cap reset on its own." and closes the card.
- If om does not confirm, the card stays and toasts "The om daemon did not
  confirm the new cap." On `/chat/` that is always the answer, because the
  hosted app has no such door.
- **Front Desk** opens the agent access page; **Dismiss** closes the card.

Driven 2026-12-17 by mounting the card (`n1217-budget-raise`,
`n1217-budget-notice-reads-and-dismiss` in
`run-artifacts/vomc-tools/steps-n1217b.txt` and `steps-n1217c.txt`). On
`/rooms/` **Raise** posts `{"id":"cred-claude","postsPerRoomPerHour":40}` to
`/rpc/v1/agent-credentials/budgets-set`. The live event that raises the card was
not driven.

### What an agent page says is blocking the agent (added 2026-12-17)

An agent's own page opens with a **<name> needs you** region while something
stops it from working (`agents/AgentBlockers.tsx`, reasons in
`lib/agents/blockers.ts`). Each reason is a sentence, a "Fix:" line when there is
one, and at most one button:

- **Allow in #ops** (named "Allow Nova in #ops") when the agent is not allowed
  in the channel.
- **Link a project**, which opens the Projects panel in place.
- **Resume** (named "Resume Nova") after repeated failures, or while the agent
  is paused. An agent that is off but not paused gets no button.

A refusal shows under the row in its own words; an unreachable desk reads "Could
not reach your desk." Driven 2026-12-17 on both hosts with the component mounted
(`n1217-agent-blockers` in `steps-n1217b.txt`). The agent-center fixture seeds no
blocker, so the region does not show there.

### Your om on the hosted app, without a desk (added 2026-12-17)

On `/chat/`, opening your om with no desk to reach shows "connected without your
om" and **Your om lives at home**: what works in this browser, what waits for
home, and how to get om (`ChatPane.tsx:661-694`, `AgentPane.tsx:379-405`). When
the desk answers that remote control is off, it adds "Remote control stays off
until it is switched on…" and a disclosure "I run om — how do I switch it on?".
Driven 2026-12-17 on `/chat/` with `mode = "away"` and a `remoteControl` stub
(`n1217-om-away`).

### A dropped om reply is picked back up (added 2026-12-22)

The resume also ran against a real daemon on 2026-12-28
(`n1228w-dropped-stream-resumes`, `/rooms/`): one `POST turn`, one `GET turn?turnId=…`,
and the whole answer once.

Since `08013b6d` a reply survives a lost connection, a reload or a session
switch. The daemon names the turn in a `turn.accepted` frame; the browser
remembers it in `sessionStorage` under `om.chat.turn.open:<thread>` and asks
`GET /chat/turn?turnId=…` for the rest (`lib/agent.ts`, `lib/agent-turn-stream.ts`).

What a person sees in your om:

- **While the connection is down:** the partial reply stays, and
  `[data-agent-live-status]` under it reads **Reconnecting...**. The browser
  retries after 0.5, 1, 2 and 4 s, then every 5 s, for up to 10 minutes.
- **When it comes back:** the reply finishes in the same bubble, with no
  repeated words and no error.
- **After a reload:** the question and the whole reply come back.
- **When om restarted and the reply is gone:** a card reads **That turn hit a
  problem**, "This reply was lost when om restarted. Send it again.", with
  **Retry**. Retry sends the lost question.
- **Retry from here** no longer borrows an earlier turn's question. A resumed
  reply with no question row of its own offers no retry button.

Drive it on `/rooms/` only, with a stubbed stream
(`run-artifacts/vomc-tools/init/turn-stub.js`, `n1222-om-turn-*`). Open
`?view=agent&g1=spacer&alerts=quiet` with the `**/healthz*` stub: only
`g1=spacer` makes `__om.agent` a real `AgentThread`. The stub answers
`/chat/turn` (POST and GET), `/chat/turns` and `/chat/history`, and the fixture
never resumes by itself:

```js
const h = { onUpdate: () => { __om.version = Number(__om.version) + 1; __om.closeConfirm(); },
            onAnswer: (text, aborted) => { window.__ans = [text, aborted]; } };
__om.agent.run("What is the desk long?", h);   // stream drops after event 3
// [data-agent-live-status] "Reconnecting..."; every GET carries Last-Event-ID 3
// let a GET succeed: "The desk is net long gold." once, no [data-agent-entry=error]
__om.agent.resumeOpenTurn(h);                   // after a second open of the page
```

- A reload asks from event 0, not from the last one seen: the new page has no
  partial reply to continue, so it needs the whole turn again. The stub replays it.
- With nothing stored, opening your om reads `GET /chat/turns` and joins a
  running turn that matches the thread. That reply has no question row, and it
  marks your om unread, refreshes the session list and checks library proposals.
  A room lane resumes the same way but never marks unread
  (`openAgentThread`, `openLaneThread` in `lib/agent-turn-hooks.ts`, called on
  real threads; `n1222-om-turn-doors`).
- `6abe757d` on the same stub ended at "The reply was cut off before it
  finished." with an error card and no second request.
- **`/chat/` has none of this.** Its transport refuses every call
  (`apps/cloud/src/lib/agent-transport.ts`), so a resume does nothing and a send
  answers "The hosted app has no local agent transport", with no request sent
  (`n1222-om-turn-hosted`).
- The connection strip and the voice dock also say **Reconnecting...**. Scope
  the match to `[data-agent-live-status]`.

- **A session switch** (`lib/om-sessions.ts:187`) joins the running turn of the
  conversation you switch to, and **an agent's own conversation**
  (`lib/agents/agent-conversations.ts:125`) brings back its stored question and
  the whole reply. Both were called on their real classes over the same stub
  (`n1222-om-turn-switch-and-roster`).

Not driven: a real daemon's stream.

### Badge posting after one room yes (added 2026-12-04, on main since `d7dab2cd`)

Merged as `d7dab2cd` (GitLab !387). The consent card, the draft dock's reason
line and the post block list below are what main draws; the auto-send toggle
(recipe removed 2026-12-05) is deleted. `/rooms/` only: `/chat/` renders,
shows no card, no reason line and no auto-send switch, and makes no daemon
call.

**Aside has no `addInitScript`**, so an init script cannot ride the open
call. Boot through a text page instead, so no app module runs before the
stub: open `<lane>/rooms/tools/visual/shell-fixture.tsx?raw`, `replaceState`
to the fixture URL, fetch that HTML and `document.write` it with the stub as
the first script in `<head>`. Do not start from the app, an image or
`@vite/client`: the app's CSS modules run once per window and the page comes
back unstyled, an image document cannot be written, and `@vite/client` falls
back to the app. `$T/aside/mkprobe.py <suffix> <probe.js> [init.js]` wraps a
probe with `boot<suffix>(port, url)`, `main<suffix>(page, code)` (runs in the
page's own world, where `window.__om` lives; `page.evaluate` cannot see it),
`text<suffix>`, `calls<suffix>` and `shot<suffix>`; `$T/aside/decode.py`
writes the `SHOT` lines to disk. This boot works for every `--init-script`
recipe in this file.

Since 2026-12-05 the same init script also rides `agent-browser
--init-script` (its `document.documentElement` write is guarded; unguarded it
threw before the fetch stub was installed, so no card drew). The kept step
blocks are `n1205-badge-*` in `run-artifacts/vomc-tools/steps-n1205.txt`.

`$T/init/open-badge.js` is the shim plus a stub for
`/rpc/v1/agent-grants/*` and `/rpc/v1/agent-credentials/{list,policy,policy-set}`.
Query: `ask=room|posting` seeds one pending ask from `cred-claude`,
`mode=draft|allow|block` sets the badge's send mode, `postExclude=<id,...>`
seeds its post block list (since 2026-12-06), `pinned=draft|block` marks the
ask, `only=policy` leaves grants and the badge list to the fixture. Resolve
and policy-set bodies land in `document.documentElement.dataset.openBadgeCalls`.

| Route | You see | Press | Sent |
|---|---|---|---|
| `shell-fixture.html?view=room&alerts=quiet&ask=room` | `[data-testid=agent-consent-card]`: one row per room, `#deploys room read and post`, `#ops room read and post`; no post chip, no "Not requested" extra | button **Approve** | `resolve {id: "req-1", approve: "all", ttlMs: null, resolvedBy: "gui"}` |
| `…&ask=room&pinned=draft` (or `block`) | rows read `read, posts wait as drafts` (or `read only, posting is off`) | | |
| `…&ask=posting&mode=draft` | `Let claude-code post on its own?`, `POSTS` / `as itself, anywhere you can post`, **Keep as is**, **Yes** | button **Yes** | `resolve {approve: "all"}` |
| `…&mode=draft`, lanes seeded through the shim (below) | `[data-agent-dock-reason]`: `claude-code is set to draft`, **Let it post on its own**; no `[data-agent-autosend-switch]` | that button | `policy-set {id: "cred-claude", postingPolicy: "allow"}`; the row leaves |
| `…&mode=block`, same lane seed | `[data-agent-dock-reason=block]`: `claude-code is set to block posts`, **Let it post on its own** | that button | `policy-set {id: "cred-claude", postingPolicy: "allow"}`; the row leaves |
| `…&mode=allow&postExclude=ops`, same lane seed | `[data-agent-dock-reason=blocked-here]`: `claude-code never posts in this channel`, no button | | |
| `…&mode=allow`, same lane seed | the draft, and no `[data-agent-dock-reason]` | | |
| `agent-center-fixture.html?only=policy&mode=allow#/agents/badge/agcr_claude`, tab **Access** | Posting section, `[data-testid=post-block]`: `Never posts in: none`, **Add a room or server** | the first option (`*Markets server`) | `policy-set {id: "agcr_claude", postExcludeAdd: ["s1"]}`; the row gains **Remove** (named `Allow posting in *Markets`) |
| `shell-fixture.html?view=room&alerts=quiet&mode=allow`, **More channel actions**, **Your agents...** | dialog `Your agents in #ops`: **Never post in this channel**, `It can still draft here for you to send.` | that button, then **Allow posting in this channel** | `postExcludeAdd: ["ops"]`, then `postExcludeRemove: ["ops"]`; status reads `granted · never posts here` between them |

Seed the dock's lane through the shim after load (`window.__om` is the
fixture state the init script captured):

```js
const o = window.__om; o.agentDraftLoadedFor = () => null;
o.agentLanesFor = () => [{ credentialId: "cred-claude", credentialName: "claude-code", room: "ops",
  versions: [{ draftId: "d1", text: "Deploy is green; shipping now.", topicId: null, sessionTag: null, createdAt: Date.now(), ordinal: 1 }],
  dismissed: false, updatedTick: 0, nextOrdinal: 2 }];
o.version = Number(o.version) + 1; o.closeConfirm();
```

A build before `d7dab2cd` shows the `ask=posting` request as `Deputize this
agent?`, so the GUI lands with or before the daemon. Driven 2026-12-04 in
Aside on the branch (`/rooms/` 18143, base `0392cb82` on 18144, `/chat/`
18145; gallery `open-badge-posting-20261204/r1`), and again 2026-12-05 in
Aside on main `d7dab2cd` (`/rooms/` 18186, `/chat/` 18187): every row of the
table above matched, both pinned wordings drew on both rows, and `/chat/`
with the same seed drew the dock with no reason line and no switch (frames
05-10 of `vomc-nightly-20261205/r1`). The `block`, `blocked-here` and
no-line rows were driven 2026-12-06 on `/rooms/` (18186) by the kept step
runner, blocks `n1206-badge-reason-*` in
`run-artifacts/vomc-tools/steps-n1206.txt`.

**A server-level block draws the same line.** A `postExclude` entry that equals
the channel's server id marks the channel as blocked through its parent
(`agent-policy-places.ts:45`), and the dock shows the room-level
`blocked-here` line: "claude-code never posts in this channel", no button
(`AgentDraftReason.tsx:12-21`, `:26`). The dock passes the server id from
`Composer.tsx:5494-5498`; in the shell fixture `#ops` sits in `s1`
(`spaceIdOfRoom("ops")` answers `"s1"`). Load
`shell-fixture.html?view=room&alerts=quiet&mode=allow&postExclude=s1` with
`init/open-badge.js`, seed the lane as above, and read
`[data-agent-dock-reason]`. `&postExclude=s2` draws no line and the draft still
shows. Driven 2026-12-08 on `/rooms/` (18186) by the kept step runner, blocks
`n1208-server-post-block-s1` and `-s2` in
`run-artifacts/vomc-tools/steps-n1208.txt`.

**The push line for a pinned badge.** This is not a dock line. When a badge
asks for access, `ChatSession.notifyAgentAsk` (`lib/session.ts:38319-38358`)
raises an OS notification built by `agentAskPushPayload`
(`lib/agent-ask-push.ts:190-208`). The title is "claude-code asks for access".
For a whole-room ask on `#ops` the body follows the pinned send mode
(`agent-deputy-policy.ts:164-181`):

| `pinned_send_mode` | Body |
|---|---|
| `draft` | Read #ops (posts wait as drafts) |
| `block` | Read #ops (posting is off) |
| `allow` or absent | Read and post in #ops |

The tag is `agent-grant:<request id>`, and the data is
`{hash: "#/settings/agent-access", kind: "agent_grant"}`. The method raises nothing
in four cases (`shouldNotifyAgentAsk`, `agent-ask-push.ts:227-242`): the same
request id again, a focused window, the notify setting switched off, or a
permission other than `granted`. A click calls `requestSettings("agent-access")`
and closes the notification. `/rooms/` only: the cloud host sets
`daemonFeatures = false` (`apps/cloud/src/lib/session-host.ts:3`), so the method
returns at once there.

The fixtures stub the session, so no knock reaches the method. Drive it in two
parts on any `/rooms/` fixture page:
- Payload: `await import("/rooms/packages/chat-ui/src/lib/agent-ask-push.ts")`, then
  call `agentAskPushPayload({request_id, credential_id: "cred-claude",
  credential_name: "claude-code", resources: [{kind: "room", resource: "ops"}],
  requested_at, pinned_send_mode})`.
- Raise: load the page with the init script `init/notify-recorder.js`. It
  replaces `Notification` with a recording class whose permission is
  `granted`, and makes `document.hasFocus()` read `window.__focused`. Import
  `lib/session.ts`. Call `ChatSession.prototype.notifyAgentAsk.call(me, event)`
  with `me = {quietHoursSetting: null, requestSettings: (t) => …}`. Then read
  `window.__notes`.

Driven 2026-12-08 on `/rooms/` by the kept step runner (blocks
`n1208-ask-push-payload` and `n1208-ask-push-notify`). Every wording and all
four suppressions matched, and the click asked for `agent-access`. Not driven:
the knock reaching the method (`agentGrants.onKnock`, `Shell.tsx:1625-1630`, from an
`agent_grant_requested` event on `/events/v1`), a real OS notification, and any
of this against a real daemon.

### Keeping a channel or server out of Away coverage (added 2026-11-29)

**The channel menu, `/rooms/` only.** The kept init script
`run-artifacts/vomc-tools/init/away-policy.js` answers `/api/away` with an
active session and a policy at version 7, records `/api/away/policy` posts in
`window.__away.calls`, and with `?awayInherit=1` starts with server `s1`
excluded.

```bash
agent-browser --init-script "$T/init/shim.js" --init-script "$T/init/away-policy.js" open about:blank
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=room&policy=off&alerts=quiet')"
agent-browser eval '(()=>{document.querySelector("[aria-label=\"More channel actions\"]").click();return 1})()'
#   one Away entry: "Exclude from Away coverage"; press it (eval click on the button.menu-item)
#   window.__away.calls [{"expectedVersion":7,"excludedRoomIds":["ops"],"excludedSpaceIds":[],"includeDms":true}]; version 8
# open the menu again: the entry reads "Include in Away coverage"
```

With `&awayInherit=1` the entry reads "Excluded from Away by server" with
"Include the server from Voice & away", and it is disabled. The step blocks
are `n1129-away-channel-menu` and `n1129-away-channel-menu-inherited`. Driven
2026-11-29 on `/rooms/` (18186), frames `08-away-menu-exclude-rooms.png` and
`09-away-menu-inherited-rooms.png`. `/chat/` is not proved: the cloud away
client goes through `remoteOperation`, not `fetch`, and the cloud fixture has
no away stub.

**A whole server, `/rooms/` only, no init script.** Open
`tools/visual/away-panel-fixture.html`, press the **Where** button (it reads
"9088 covered · 671 excluded"), and the region **Where Away covers** lists
the groups "Direct messages", "Server 01", "Server 02", "Server 03". Press
**Exclude server** in the "Server 01" head and expand the group: the head
reads **Include server**, and each room row's checkbox is disabled with
"Excluded with this server; include the server to restore it." and the
status "excluded". The step block is `n1129-away-where-exclude-server`.
Driven 2026-11-29 on `/rooms/`, frame `10-away-where-server-rooms.png`.

### "Away coverage ended" (added 2026-11-29)

`/rooms/` only. The persona scene's away stub keeps the session active
unless you stop it, and a stop routes to the recap with no toast. The kept
init script `run-artifacts/vomc-tools/init/away-end.js` wraps `fetch` and,
once `window.__awayEnd` is true, answers `GET /api/away` with the session
`phase: "expired"`.

```bash
agent-browser --init-script "$T/init/shim.js" --init-script "$T/init/away-end.js" open about:blank
agent-browser set viewport 1440 900
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=agent&panel=away&alerts=quiet')"
#   .away-indicator data-away-phase "active", text "Research om Away coverage active · 78m remaining I'm back"
agent-browser eval 'window.__awayEnd=true'
# wait about 7 s (one 5 s poll)
#   document.documentElement.dataset.fixtureRestoreToast "Away coverage ended. Your Activity recap is ready.";
#   the toast text is on the page; .away-indicator is gone
```

The persona scene's toast writes `data-fixture-restore-toast`
(`tools/visual/shell-fixture.tsx:5108`), so read it there. The step block is
`n1129-away-ended-toast`. Driven 2026-11-29 on `/rooms/` (18186), frame
`33-away-ended-rooms.png`. `/chat/` is not proved: it was not driven, and the
cloud fixture has no away stub.

### The Server vault panel (added 2026-12-09)

`agent-center-fixture.html` mounts the real `RosterVaultSection` with the
production vault client (`tools/visual/agent-center-fixture.tsx:865-876`), so
without a stub every read fails closed. Press **Grid**, then click the summary
"Server vault" (a closed `details`, after "Coding work"):

```text
Server channel: Choose a channel | Markets / alerts | Markets / ops | Markets / research | Markets / trading
```

`agent-browser select 'section[aria-label="Server vault"] select' r_ops` (the
option values are room ids, `r_ops`; a label does not select). Three sections
appear, `Vault map for r_ops`, `Shared vault for r_ops` (heading **Vault
settings**) and `Server catalog for r_ops`. Each shows an alert "Vault service
is unavailable." and a refresh button (**Refresh map**, **Refresh**,
**Refresh**).

For the loaded map, start the session with the kept init script
`run-artifacts/vomc-tools/init/roster-vault-map.js`. It defines `window.fetch`
as a getter/setter, so the fixture's own assignment lands inside it, and
answers `GET /rpc/v1/roster/vault/map?room=…` with two pages. The client
checks the answer strictly (`@openmarket/rooms-client/roster/vault-client`):
the envelope is exactly `{ok, result}`, every path starts with `vault/`, and
`totalUnverifiedCount` equals the sum of the pages' counts. A shape that fails
reads "Vault response could not be verified."

```text
Vault map | Refresh map | 3 unverified contributions awaiting review. |
Showing part of this vault. Refresh to check for changes. | 1 public page could not be verified. |
Desk plan | vault/wiki/plan.md | Kind wiki | 2 unverified contributions |
Rotate the relay keys | vault/tasks/rotate-keys.md | Kind task | Status open | Assignee ana | 1 unverified contribution | Warnings
buttons: Refresh map, Open Desk plan, Open Rotate the relay keys
```

**Refresh map** reads the map again (`window.__vault.mapReads` 1 → 2) and
redraws both rows.

Driven 2026-12-09 at `57781089` on `/rooms/` (`n1209-server-vault-unavailable`,
`n1209-server-vault-map`).

**The rest of the panel (added 2026-12-24).** That fixture turns on the map and
the catalog only, so mount the section with every flag instead. On a shell page
with `init/mount-helper.js` and `init/roster-vault-loaded.js`, call
`await __openVault()`, then select `r_ops` in `#vomc-mount select`. The real
vault client runs over a stub; `__take()` returns the calls since the last read.
Blocks: `n1224-vault-*` in `run-artifacts/vomc-tools/steps-n1224c.txt`. The
mount is unstyled there; read text, not looks.

```text
Vault map       Open Desk plan → onOpenDoc("doc-plan-1"); a failure reads
                "This vault document could not be opened. Try again."
                Load more pages → the count goes from "3 … in these pages." to "7 … awaiting review."
                Status for Rotate the relay keys = Resolved, Save status → "Status saved."
Review sections Mark verified → "Verification saved."; Clear verification → "Verification cleared."
                a section no agent wrote has no buttons
Chat guidance   Use server guidance in chat, Save preference → "Saved preference"
Vault settings  Place notes, Save sources automatically…, Selected librarian, Save vault settings
                → "Vault settings saved."
                Review vault/wiki/plan.md → before, after, sources; Accept change → "Change accepted."
Server catalog  Review publication → Accept publication → "Publication accepted."
                Review revocation, a reason, Revoke publication → "Publication revoked."
```

**Product gap (reported 2026-12-24): on `/chat/`, saving vault settings,
deciding a proposed change and changing the catalog send no revision, and the
daemon requires one.** The client puts the revision in an `If-Match` header.
`apps/cloud/src/lib/roster-desk.ts` (`answer`) forwards only the query, body,
`accept` and the idempotency key. Read live at the relay hand-off
(`n1224-vault-hosted-revision`): `roster.vault.config.set` and
`roster.vault.proposal.decide` carry `accept`, `body`, `name` and `query`, and no
revision. By source, the daemon answers 400 "If-Match header is required."
(openmarket-internal `a7b07b678`, `packages/roster/src/http/roster-api.ts:1098`,
`:1174`; `roster-catalog-api.ts:383`). Deciding an agent update uses the same
header (`roster-api.ts:5586`), by source only. The refusal itself was not seen,
because no real daemon was driven. `/rooms/` sends the header.

Not driven: **Reject change**, and a real daemon. This panel's stub refuses a
catalog install; that is driven alone since 2026-12-26 (Set Away up, and the server
catalog, Plans and projects).

### Away replies, OM Settings, Needs you and posting windows (added 2026-12-25)

Driven 2026-12-25 on `/rooms/` (`steps-n1225d.txt`, `-g`); the Needs you cards and
**Connect your om** on both hosts.

```text
away-panel-fixture.html?view=away       "Direct message reply behavior" → "Questions and requests only", then
                                        "Acknowledge messages that need me"
                                        <html data-away-requests>: policy:v7->v8:dm=questions_only…, v8->v9:…ack=false
…?view=away&state=empty                 "Total reply limit" → No limit, Set a limit…
…?view=activity                         [data-away-item="activity-3"] button → Asked, Reason, Next, Open, Handled
                                        tick Handled → the row gains is-handled; Open → data-away-navigation
agent-center-fixture.html#/agents/badge/agcr_claude   Access tab, [data-testid=own-open], tick #alerts, "Open window"
                                        POST …/agent-credentials/arm {"scope":[{"kind":"room","resource":"alerts"}],
                                        "durationMs":7200000,"postAs":"self"}
OmSettingsSurface, mounted              "Add webhook" → channel/create; the ceiling box, Enter → venue/set-ceiling 250,
                                        "Daily ceiling saved"; "Act without asking" → setApprovalMode("auto")
RosterInboxCard, mounted                proposal: Compare → "Run the comparison" → current and proposed answers
                                        → "Accept the change"; rule → scope global; suggestion → mute its family
RemoteHome, mounted with no device      "om agent remote enable", Copied, "Check again" → reprobe
```

The mounted three use a stand-in session: they prove the component, not the
daemon. With no venue paired, the page has no saved ceiling to compare with, so
Enter and then leaving the box sends the same ceiling twice.

### Pin a feature from the rail catalog (added 2026-12-19)

The rail's **Browse features** tile (`[data-testid="rail-catalog"]`,
`Shell.tsx`, `RailCatalog.tsx`) opens the "Add to rail" popover. Both hosts,
`?view=room&alerts=quiet#/room/ops` (`n1219-rail-catalog-pin`): its rows read
**Library**, **Alerts** and **Browse channels**. Browse channels starts
unpinned (**Pin Browse channels**). Pressing the pin flips it to **Unpin Browse
channels** with `aria-pressed="true"`. Opening a feature from its row and
unpinning were not driven.

### Project delivery and catalog updates (added 2026-12-25)

No fixture page reaches either one, so both are mounted alone with stub answers,
on both hosts (`steps-n1225n.txt`).

- **Delivery settings** (`roster/RosterProjectDelivery.tsx`,
  `n1225-project-delivery`): **View delivery settings** → **Open a review** →
  **Save delivery setting** → "Delivery updated". Without a token it then says
  "Connect a project token before opening a review." **Connect project token**
  takes a provider and a token, and reads "Project token connected."
- **Manage installed agents** (`roster/RosterCatalogTransitions.tsx`,
  `n1225-catalog-transitions`): choose an agent and a release, then **Review
  update**. **Apply update** stays off until you keep or drop each of your own
  notes. Then "Updated argue to 1.1.0.", and **Review rollback** → **Apply
  rollback** → "Rolled back argue to 1.0.0."

### Paused conversations, what each Away row asks for, and agent exceptions (added 2026-12-26)

Driven 2026-12-26 with stand-in answers (`steps-n1226c.txt`).

- **Resume a conversation you took over** (`AwayPanel.tsx:1360-1462`,
  `n1226-away-resume-paused`, `/rooms/`): on `away-panel-fixture.html?state=takeover`,
  the paused count opens **Owner activity**, "When you reply, Away pauses only that
  conversation for 5 minutes", with Maya Chen, the resume time and **Resume Away
  here**. It sends one `resume:` request and the row leaves. In
  `state=takeover-error` the row stays with "You replied here again. Refresh and
  retry."
- **Activity rows** (`AwayPanel.tsx:1727-1745`, `n1226-away-activity-next-action`,
  `/rooms/`): needs you reads **Reply**, could not answer **Answer this yourself**,
  confirming **Check it arrived**, and replied **No action needed**.
- **Exceptions after a revoke or a veto** (`AgentExceptions.tsx:269-320`,
  `n1226-exception-revive`, both hosts, the rule run as a module): a revoked channel
  offers the "cover again" action first and a vetoed one "un-veto"; posting stays off until then.
  The clicks were not driven.
- **Your agents in a channel** (`ChannelAgentsPanel.tsx:51`, `n1226-channel-agents`,
  mounted alone on `/rooms/` with `INIT open-badge`): a granted badge lists its
  switches for the channel. With none, the panel gives the command `om claude "#ops"`,
  **Copy**, **Open Front Desk** and **How agents work**.
- **Delete an om chat that outside chats use** (`AgentSessionRail.tsx:84-160`,
  `n1226-delete-bound-chats`, both hosts, run as a module): a second question,
  "Delete conversation from these chats?", names each one (telegram: 4411, slack: C9).

### Set Away up, and the server catalog, Plans and projects (added 2026-12-26)

Driven 2026-12-26 from `steps-n1226i.txt`. Each component was mounted alone with
stand-in answers; no daemon, forge or model took part. Away is `/rooms/` only, the
rest both hosts. The catalog and Plan panels draw without their stylesheet on a shell
page, so their frames show behavior, not looks.

- **What Away says when it cannot start** (`AwayPanel.tsx:185-194`, `:280-385`,
  `n1226-away-setup-blockers`):
  - no model: "Away needs a model. Connect one in OM Settings." with **Connect a
    model**
  - no badge: "You have no agent badge yet. Wire an agent, then let it cover for
    you." with **Wire an agent**
  - a badge that cannot cover: "No agent badge can cover for you yet.", then under
    **Set up a deputy** its reason and **Fix in Agents**
  - a badge whose deputy access is off: **Let Research om cover for me** asks first.
    **Not now** sends nothing. **Set up Research om** sends `policy-set` with
    `readMirror` and `dmRead`, and reads "Research om can now cover for you." If the
    daemon's answer fails validation, it reads "The om daemon did not confirm the
    change." and stays open; a stub policy without `postingPolicy` does exactly that.
- **Publish to a server's catalog** (`RosterCatalogPanel.tsx:979-1067`,
  `n1226-catalog-publish`): choose the installed release and **Listed** or
  **Recommended**, then **Publish release**: "Release submitted for curator review."
- **Install from the catalog** (`RosterCatalogPanel.tsx:1081-1151`,
  `n1226-catalog-install`): **Review installation** lists the publisher, brains,
  tools, vault, network and secrets access, locked checks and files. **Install in
  shadow mode** applies the plan that was reviewed: "Installed in shadow mode."
- **Reject a Plan** (`RosterWorkPlan.tsx:456-464`, `n1226-plan-reject`): **Review
  Plan** → **Reject Plan** sends `denied`, reads "Plan rejected." and leaves no
  approve button. The panel draws nothing without an `identityKey`.
- **Project settings** (`RosterProjects.tsx:208-262`, `n1226-project-advanced`):
  **Edit project** saves Plan approval, the CLI setup, rebase before a run and the
  uncommitted files to include, with the project's revision: "Project updated".

### When agent work, a Plan or a request is refused (added 2026-12-27)

Driven 2026-12-27 from `steps-n1227a.txt` and `-f` on `/rooms/`
(`agent-center-fixture.html`). Each component was mounted alone and its answers were
scripted; no daemon took part.

- **Work list** (`RosterWorkRuns.tsx:798-1010`, `n1227a-work-runs-states`,
  `n1227f-older-work-retry`): with nothing to show it reads "No work yet."; a failed
  read shows the daemon's words. An unanswered **Cancel** reads "Cancellation has not
  been confirmed." with **Retry cancellation**, which sends the same request key.
  Until that settles, **Older work** is disabled. A failed older page offers **Retry
  older work**, and the rows already loaded stay.
- **Plan** (`RosterWorkPlan.tsx:436-503`, `n1227a-work-plan-refusals`): an unanswered
  approval reads "This Plan request has not been confirmed. Retry the same request."
  with **Retry Plan request**, again on the same key. An older daemon reads "Plan
  decisions are unavailable in this daemon." If the run moved on: "The work list
  changed. Refresh Plan before taking an action."
- **Inbox card** (`RosterInbox.tsx:409-423`, `n1227a-inbox-card-states`): **View the
  attempt** shows the rejected text; a refused **Dismiss** keeps the card and shows
  the reason. **Run again** on a recovered run is disabled, with "Running again from
  Agent Center is not available yet."
- **Agent update** (`RosterUpdateNotice.tsx:54`, `n1227a-update-notice-unsent`): an
  answer that never arrives reads "Could not send your answer."; pressing again
  resends the same key.
- **Panels that cannot load:** installed catalog agents ("No installed server-catalog
  agents are available."), projects ("Could not load projects. Refresh and try
  again."; with no server, "Join a server before linking a project."), repo requests
  and work settings (each names the reason and has its own **Retry**). An approval the
  daemon refuses, such as "Already decided.", leaves the request listed.
  `n1227a-installed-agents-empty`, `-projects-unavailable`,
  `-repo-requests-and-settings-fail`.

### OM Settings on a real daemon (added 2026-12-28)

`/rooms/`, on the lane in README.md / "Drive the fixtures on a real, isolated daemon".

- **Webhooks** (`n1228c-webhook-life`, `n1228s-webhook-edit-refuse`): **Send test** reads
  "Test delivered" and the receiver got it. Editing with the address left blank ("Leave
  blank to keep the stored URL") saves and keeps the webhook as the default. A loopback
  address is refused: "Webhook URL target is blocked by OpenMarket's network guard."
- **Shared daily ceiling** (`n1228q-ceiling`, `n1228r-ceiling-reopen`). **Product gaps,
  with no venue paired:** Enter and then Tab saves the same amount twice, and after
  reopening the page the box is blank, although the daemon accepted the save. The page
  compares with, and draws, what `venue/list` returns, and that is empty for an
  unpaired venue (`OmSettingsSurface.tsx:604-636`, `:1152`).
- **Approval mode** (`n1228t-approval-mode-real`): the app's own
  `ChatSession.setApprovalMode` moved the daemon from ask to auto and back, with its
  toasts. The **Act without asking** switch is not proved here: the shell fixture stubs
  the calls behind it.
- **Connect Codex** (`n1228q-codex-connect-real`) shows the daemon's raw words "foreign
  home" on this lane, because its home is not `~/.openmarket`. Nothing was written to
  the operator's Codex or Claude settings.
- **Voice** and **Away** on a new om (`n1228i-voice-away-look`): "Choose a voice first"
  and "Away needs your voice before it can reply."

### When OM Settings, Away or an agent page says no (added 2026-12-27)

Driven 2026-12-27 from `steps-n1227b.txt`, with scripted daemon answers.

- **Webhooks** (`OmSettingsSurface.tsx:585`, `:988`, `n1227b-om-webhook-refusals`,
  `/rooms/`): a refused **Test** shows the daemon's words on the row, a refused save
  shows them in the form. Removing a webhook that is in use asks "Remove desk
  webhook?" and names what it routes: "This webhook routes alert BTC breakout, watch
  CPI watch. Removing it stops those deliveries."
- **Daily ceiling and Act without asking** (`:1127`, `:1193`,
  `n1227b-om-ceiling-approval-refusals`, `/rooms/`): each refusal shows its own
  alert, and the switch stays off.
- **Start away coverage** (`AwayPanel.tsx:105-119`, `n1227b-away-start-refused`,
  `/rooms/`): "That badge cannot cover for you right now. Pick another badge, or fix
  it in Agents."; "Away could not look up your account, so it would miss your
  mentions. Try again in a moment."; any other code reads "Away could not start
  (<code>)."
- **An agent page that is gone** (`settings/BadgeDetail.tsx:1011-1016`,
  `n1227b-agent-page-gone`, `/rooms/`): "This agent no longer exists." with **Back to
  Agents**. With no daemon behind the page, it says agent grants live on your OM
  daemon and cannot be shown from here.
- **Setup card** (`settings/WiringCard.tsx:152-300`, `n1227b-wiring-card-states`, both
  hosts): "No coding agents detected", "Waiting for OpenMarket sign-in", "Not wired",
  "Opted out via OM_NO_AGENT_WIRING", and "This page cannot reach OpenMarket on your
  computer, so wiring cannot be shown here."

On `/chat/`, the OM Settings and Watches loads always fail: that host's
`daemonRequest` rejects every call with "This operation requires a connected daemon"
(`apps/cloud/src/lib/daemon-request.ts`). These stubs never reach them there, so
the refusals above are `/rooms/` only.

## Gotchas

- **No query parameter bypasses the running-om gate; a route stub does.** `?view=agent` renders the empty
  state — `h1` *"om isn't running"*, *"No recent daemon snapshot is available on
  this device"* on this lane. The gate is `presence.running === false`
  (`ChatPane.tsx:602`), fed by `fetchOmHealth()` (`lib/om-health.ts`), which
  reads any 4xx except 429, or a non-JSON 200, as down. The fixture has two
  session modes: `omSessions=drafts` seeds Research A/B locally, and
  `omSessions=daemon` wires real session-list/history operations. Neither fakes
  `presence.running`. Stub it in the browser instead: `agent-browser network
  route "**/healthz*" --body '<health JSON>'` before the first open (the exact
  body is in [your-om-drafts.md](your-om-drafts.md)). The `*` also covers the
  `/healthz?lite=1` poll, which otherwise 404s and drops the gate about 30 s in.
  Proved on 2026-10-27 (maintenance re-drive). The single nightly session that
  passed without a stub was the `running === null` window, before the first
  poll answer or while the tab is hidden (`ChatPane.tsx:283`). Do not plan a
  proof on that window. The stub answers health only, so Watches still need
  daemon watch RPCs and QA watch data, and unread still needs daemon events.
- **On `/rooms/`, persona is unreachable from a `view=agents` page load — by any control,
  not just the old query.** (On `/chat/` the same Voice click reaches the hosted
  page and reads the desk-offline copy; see
  [persona-setup-and-editing.md](persona-setup-and-editing.md).) The fixture decides whether to mock persona
  **once, at page load** (`shell-fixture.tsx:207-219`): it mocks when the query
  is `view=agent&panel=voice|away|activity` *or* the hash is already
  `#/agents/voice|away|activity`. Anything that only *arrives* at those hashes
  after load finds the real, un-mocked client and reads *"Your voice could not
  be loaded. Try again in a moment."*

  That rules out every in-page path. Driven at `f7d7c987` from a `?view=agents`
  load, the sidebar's **Voice** row moves the hash to `#/agents/voice` and
  fails. So does the legacy `?view=agents&panel=persona`, and so does the old
  singular hash `#/agent/voice`: both are rewritten to `#/agents/voice` after
  load, too late for the mock. (The fixture's own comment says nothing in it
  redirects an old hash; something does, observably — believe the drive.)

  That failure is the route, not the lane, and not the control. Driven side by
  side: the Voice row lands on `#/agents/voice` with the load failure, while
  opening `#/agents/voice` directly lands on the same hash and renders a
  **LOADED PROFILE**. Same hash, opposite outcome. If you see Retry or an `h1`
  of "Your voice", fix the URL you opened — do not click, and do not conclude
  anything about the product.
- **`agent-center-fixture.html` is a real harness, despite where it sits.**
  It opens standalone and renders the consent queue with content. Its query
  vocabulary is `state=desk-off`, `theme` and `zoom` — no `?view=`, no
  `?panel=` — but since `#978` it also routes **hashes**:
  `#/agents/badge/agcr_claude`, `agcr_backtest` or `agcr_research` opens that
  helper's `BadgeDetail` page (rename, "Live now · on desk", the ledger), with
  the three helpers listed in the sidebar's "Agents" nav. It is the only lane
  here that seeds helper badges; the shell fixture's roster holds om's card
  alone, so badge pages are unreachable there. `tools/visual/agent-center.visual.ts`
  is the maintained recipe.
- **Two "Agents" strings, different things.** The rail door is `"Agents"`; the
  user-settings page is `"Agent Settings"`; the Agent Center's own link out is
  `"Agent settings"` in sentence case. An `--exact` match on the wrong one
  drives the wrong surface.
- Server-side apps are deliberately not here — the Agent Center says so itself
  ("server apps live in server settings →"). A missing app is a correct
  outcome, not a regression.
- On a phone both `agent` and `agents` classify to the single **om** root tab
  (see [mobile-shell-navigation.md](mobile-shell-navigation.md)); there is no
  sixth root and no takeover.
- **`agent-grants.js` must be the real script.** With an empty file the
  first 2026-11-29 run showed no consent card and no auto-send calls, and
  every read of `window.__agentGrants` threw. Check the file before blaming
  the product.
- **The channel menu's Away entry needs `?policy=off` and an eval click.**
  On `?view=room&alerts=quiet` without `policy=off` the menu listed no Away
  entry (2026-11-29). With it, a pointer click on **More channel actions**
  lands on the `.away-indicator`, which covers the button at its click point.
  Call `.click()` on the button in an `eval` instead.

### Verification record

**Last verified:** 2026-11-14 (nightly maintenance). **Product commit:** `62fcc01a` (GitLab origin/main; 9 commits past `504b08d5`). **Scope:** `/rooms/` (18173) `agent-center-fixture.html#/agents/waiting`: the doc proposal row's **Review the edit to playbooks/momentum.md** door; with the review stub it opens **Review the agent's proposal** and **Accept merge** posts the accept. **Limitations:** reject, Later and the Grid strip door; the fixture's proposal list does not refresh. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261114/r1/`.

**Previous record:** 2026-11-13 (nightly maintenance). **Product commit:** `504b08d5` (GitLab origin/main; rooms-client 0.117.0; 32 commits past `eae9681d`). **Scope:** `/rooms/` (18170) `agent-center-fixture.html`: the agent page tabs (`h2.agent-section-h`: At a glance, Details, Work, Rooms, Can do, Limits, Memory with **Memory used** 29; no Today), the agent chat with `?hold=4000` ("churning · working out the next move", then the reply), and **Coding work** on main; `/chat/` (18171) `view=agents`: **Coding work** with the one-line repo requests notice. **Limitations:** the thinking row and agent-tag shimmer in rooms have no fixture seed; desk writes answer from the fixture only. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261113/r1/` (frames 34-38).

**Previous record:** 2026-11-09 (nightly maintenance). **Product commit:** `82390825` (GitLab origin/main; rooms-client 0.114.0; 49 commits past `08fe407b`). **Scope:** `/rooms/` (18183) `away-panel-fixture.html` (**AWAY**, **Pause**, **I'm back**), `agent-center-fixture.html`, and `?view=agent&omSessions=drafts` with the `/healthz*` and people stubs (**Research A**, **Research B**, **Watches**). **Limitations:** daemon-backed agents. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261109/r1/`.

**Previous record:** 2026-11-08 (nightly maintenance). **Product commit:** `08fe407b` (GitLab origin/main; rooms-client 0.112.0; unchanged since the 2026-11-07 pass). **Scope:** `/rooms/` (18183) `away-panel-fixture.html` (**AWAY**, **Pause**, **I'm back**), `agent-center-fixture.html` (h1 **Agents**), and `?view=agent&omSessions=drafts` with the `/healthz*` stub (**Research A**, **Research B**, **Watches**). **Limitations:** daemon-backed agents. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261108/r1/`.

**Previous record:** 2026-11-07 (nightly maintenance). **Product commit:** `08fe407b` (GitLab origin/main; rooms-client 0.112.0; 89 commits past `ea399e62`). **Scope:** `/rooms/` (18180) `away-panel-fixture.html` reads **AWAY** **ON** with **Pause**, **I'm back** and "Replies as Maya's voice"; `agent-center-fixture.html` h1 **Agents**; `?view=agent&omSessions=drafts` with the `/healthz*` stub shows **Research A**, **Research B** and the **Watches** door. `/chat/` (18181): the **Watches** door. **Limitations:** daemon-backed sessions not driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261107/r1/`.

**Previous record:** 2026-11-06 (nightly maintenance). **Product commit:** `ea399e62` (GitLab origin/main; rooms-client 0.111.0; 74 commits past `873a57ce`). **Scope:** `/rooms/` (18180) `away-panel-fixture.html` reads **AWAY** **ON** with **Pause**, **I'm back**, **Replies as**; `agent-center-fixture.html` h1 **Agents** with Map, Grid, Needs you; `?view=agent&omSessions=drafts` with the `/healthz*` stub shows **Research A**, **Research B** and the **Watches** door; `/chat/` the same om rail. **Limitations:** daemon-backed sessions not driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261106/r1/`.

**Previous record:** 2026-11-05 (nightly maintenance). **Product commit:** `873a57ce` (GitLab origin/main; rooms-client 0.109.1; 17 commits past `ce14d4ba`). **Scope:** `/rooms/` (18170) and `/chat/` (18171) `view=topic&topic=cpi-print-aug`: the **om** post's chip reads **AGENT** / **OM Agent** with the mascot glyph, and its ink in dark and `theme=light`; with `message=cozy` the mono mascot tile has no headset; the Appearance preview's Helper Agent carries the same chip. `persona-panel-fixture.html` and `away-panel-fixture.html` mount (route smoke and a text probe). **Limitations:** the webhook APP chip has no fixture row; the owner-picture face is still pending. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261105/r1/` (`16`, `17`, `36`).

**Previous record:** 2026-11-04 (nightly maintenance). **Product commit:** `ce14d4ba` (GitLab origin/main; rooms-client 0.109.1; 16 commits past `ba4389e7`). **Scope:** `/rooms/` (18160): the shell `?view=agent&panel=voice|away|activity` pages (**VOICE**, **AWAY** **ON**, **ACTIVITY**); `away-panel-fixture` states; the legacy `view=agents&panel=persona` failure copy; the om (APP) mascot tile under `message=cozy`; `remote-home-fixture?state=approval` (**Approve**, **Deny**); the `**/healthz*` stub lane for drafts and watches. `/chat/` (18161): Agents Map and Grid with the desk-offline notice; Voice and Away desk-offline. **Limitations:** the owner-picture agent face; the desk rig was not repeated on main. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261104/r1/` (`away-*`, `om-01`, `avatar-01`, `chat-01` to `chat-04`).

**Previous record:** 2026-11-03 (nightly maintenance). **Product commit:** `ba4389e7` (GitLab origin/main; rooms-client 0.108.0; one CI-only commit past `3f8f24bc`). **Scope:** `/rooms/` (18143): `view=agents` (**Map**, **Grid**, **Templates**, **New agent**, **All agents, 1**, **Needs you, 0**, **Running, 0**); `panel=voice|away|activity` route to `#/agents/*`; the `agent-center-fixture` (**Needs you, 9**); `#/agents/a/inst_argue` (Overview / Activity / Access / Settings, **Run argue**, **Memory used** 29); `roster=none`; seven `remote-home-fixture` states (`unsupported` reads **not supported by this device**); four `agent-presentation-fixture` states; `away-panel-fixture`. `/chat/`: **Agents** and the offline Voice page. **Limitations:** unchanged. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261103/r1/` (`ag-*`).

**Previous record:** 2026-11-02 (nightly maintenance). **Product commit:** `3f8f24bc` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18137) `agent-center-fixture.html`: **Needs you, 9** → `#/agents/waiting` **Needs you** (three Allow / Deny rows) → **Allow** → **Needs you, 8**; `#/agents/a/inst_argue` → **argue**, tabs Overview / Activity / Access / Settings, **Run argue**, **More actions for argue** (**Check routing**, **Review what it learned**), the **Memory** box with the **Memory used** meter (`aria-valuenow` 29) on **Settings**; **Grid** → **Fleet health · last 24 hours**; at 390×844 **Details for argue** → the **argue details** sheet (591 px, `[data-sheet-grip]`); `roster=none` renders om and the connected agents; with the `**/healthz*` stub `?view=agent&omSessions=drafts` → **Add context** → **Channels** listbox (14); `remote-home-fixture` approval (Stop / Approve / Deny) and unsupported; `away-panel-fixture` (**Research om is covering you**, 20 controls); `agent-presentation-fixture?state=failed` (**Collapse tool activity**); `/chat/` (18138): `?view=agents` → **Agents** with Map / Grid / Templates / New agent; `?view=agent&panel=voice` → **om isn't running** with the `om serve` copy. **Limitations:** the sheet's spring drag was not re-driven (its page was `document.hidden` after a mid-session `set viewport`); approvals and roster writes stay fixture-local. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261102/r1/`.

**Previous record:** 2026-11-01 (nightly maintenance). **Product commit:** `936f5b64` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18137) `agent-center-fixture.html`: **Needs you, 9** → `#/agents/waiting`; **Allow**, **Approve argue update**, **Yes, remember it**, **Dismiss: stayed quiet in #trading…** and **Accept** settled the count 9 → 8 → 7 → 6 → 5 (**Accept** is the fixture no-op); **Grid** → **Fleet health · last 24 hours** opened to its measures; `#/agents/a/inst_argue` → **argue**, four tabs, **About**, then **Memory** with the **Memory used** meter (29) on Settings; at 390 **Details for argue** raised the **argue details** sheet, which sprang back from a 60 px pull and left on a far pull; **New agent** at 390 as a sheet (**Chat agent**, **Work agent**, templates, **Start blank**, **Import**). Shell: `?view=agents` on both hosts (smoke), `/chat/` **Voice** and **Away coverage** desk-offline copy; `remote-home-fixture` `approval` (**Approve**, **Deny**, **Stop**, **Add context**), `live` (**Stop**, **Add context**) and `unsupported`; `away-panel-fixture` (**1h 18m remaining · This Mac**, 20 controls); `agent-presentation-fixture?state=failed` (**1 failed**). **Limitations:** authenticated roster actions, the daemon-served roster, real touch; **Invite agent** was not re-driven (2026-10-28 stands). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261101/r1/` (`agents-01` to `agents-14`, `away-01`).

**Previous record:** 2026-10-31 (nightly maintenance). **Product commit:** `936f5b64` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18135) `agent-center-fixture`: Map ready; **Grid** ready with **Fleet health · last 24 hours** opened; **Needs you, 9** → `#/agents/waiting` (Approve argue update, Keep argue at 1.0.0, Allow, Yes, remember it, No, forget it, Dismiss, Accept, Reject present); **Open argue, 2 need you** → `#/agents/a/inst_argue`, h1 **argue**, tabs, **Run argue**, **More actions for argue** (3 items), the About / Today / Memory boxes; **New agent** (groups **Agent type**, **Agent templates**; Escape returns focus); `?roster=none` Allow / Deny; `?state=desk-off` **Loading agents**; **Update for argue**. Shell: `?view=agent&panel=voice|away|activity` → `#/agents/voice|away|activity` with their copy; `?view=agents` as in the route table; `remote-home-fixture` approval / live / unsupported; `omSessions=drafts` with the `**/healthz*` stub. `/chat/` (18136): `?view=agents` → `/chat/agents`, Map with om only and the local-app copy; **Voice** → `/chat/agents/voice` and **Away coverage** → `/chat/agents/away`, both desk-offline. **Limitations:** Consent buttons not pressed this pass (pressed 2026-10-30); authenticated roster actions; the rail spellings for away, reconnecting and remote; the 390 px sheet drag. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261031/r1/`.

**Previous record:** 2026-10-30 (scheduled maintenance). **Product commit:** `47cb13bf` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` `agent-center-fixture`: **Needs you, 9** → `#/agents/waiting`, the consent buttons pressed as listed under Needs you (9 → 8 → 6 → 5; **Accept** no-op); **Grid** wrote `om.chat.agentsView=grid`; **Open argue** → `#/agents/a/inst_argue` with **Run argue**, Overview / Activity / Access / Settings and **Ask argue something**. `/chat/` `?view=agents`: **Persona sections** → **Voice** (`/chat/agents/voice`) and **Away coverage** (`/chat/agents/away`) read the desk-offline copy. **Limitations:** Authenticated roster actions. Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261030/r1/` (frames 04, 30-33).

**Previous record:** 2026-10-30 (nightly maintenance). **Product commit:** `47cb13bf` (GitLab origin/main; rooms-client 0.108.0), the first main tree with the `3e9c88f3` Agents redesign. **Scope (fixture lane):** On `/rooms/` `agent-center-fixture.html`, the Map showed **Agents map** with its House, Chat, Work and Connected agent regions, Rooms, Library, Projects and the named ask cards. **Grid** showed **Agents grid**, **Your agents**, **Sort agents** and seven agent h3s. **Needs you, 9** led to `#/agents/waiting` (h1 **Needs you**) with region **Update for argue** (**Approve argue update**, **Keep argue at 1.0.0**). **Open argue, 2 need you** led to `#/agents/a/inst_argue` (h1 **argue**, **Run argue** checked, **More actions for argue** → Review replies first / Check routing / Review what it learned). All four tabs switched. **Back to agents** returned to `#/agents`. **New agent** opened its dialog (Agent type, Agent templates, Start blank, Import, Continue), and Escape returned focus to **New agent**. `?roster=none` showed the Allow / Deny feed with om and the connected agents only. `?state=desk-off` read "Loading agents" and "your desk · not answering". `shell-fixture.html?view=agents` showed h1 **Agents** with `your om` and **+ Wire an agent** (on Grid, the view stored earlier in the session). On `/chat/` it routed to `/chat/agents` and showed the Map with om only and the local-app copy. At 390 px the **New agent** sheet followed in-page pointer drags, sprang back from a short pull and dismissed from a long one. **Limitations:** Allow, Accept and Reject were not pressed. The Voice, Away and Activity rows, `away-panel-fixture` and `remote-home-fixture` were not re-driven tonight; the host load averaged 170-350. Real relay and daemon actions are pending. Evidence is local only (the `8098` renderer was unreachable): `artifacts/vomc-nightly-20261030/r1/` in the product worktree, frames 01-06, 11-15.

**Previous record:** 2026-10-29 (nightly maintenance). **Product commit:** `cdfb1b0f` (origin/main; rooms-client 0.108.0). **Scope:** `agent-center-fixture` default showed the Roster h1, **Waiting on you** and **+ Wire an agent**. `#/agents/badge/agcr_claude` showed **claude code**, **Live now** and a `role=img`. `away-panel-fixture` read "Research om is covering you" and `remaining · This Mac`. `remote-home-fixture` `approval` showed **Approve**, **Deny** and **Stop** (named by their text) and **Add context** (named by `aria-label`). `unsupported` showed its copy. **Limitations:** The rail label spellings (away, reconnecting, remote) cannot be seeded on the shell fixture; real relay and daemon actions are pending. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261029/r1/` (frames 46–47, 69–70).

**Previous record:** 2026-10-28 (nightly maintenance). **Product commit:** `2dd7aad1` (origin/main). **Scope:** `agent-center-fixture` default showed the Roster h1, **Waiting on you** and **+ Wire an agent**; `#/agents/badge/agcr_claude` showed **claude code**, **Live now** and a `role=img`. `away-panel-fixture` read "Research om is covering you" and `remaining · This Mac`. `remote-home-fixture` `approval` showed **Approve** / **Deny** / **Stop**, `live` showed **Stop** and **Add context** (both `aria-label`-named, so filter on the label, not `innerText`), and `unsupported` showed its copy. `settings-fixture.html?host=user&page=agent-access` rendered Agent Settings, Agents, Devices and Recent Logbook. **Invite agent** opened its no-badge dialog on both hosts. **Limitations:** `?view=agents`, `desk-off` and the `/chat/` Voice/Away copy were not re-driven. Roster shelf cards (`2dd7aad1`) have no fixture (see [agent-creator.md](agent-creator.md)). Authenticated roster actions, daemon sessions and remote-control effects are pending. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261028/r1/` (frames 13, 26, 28, 42).

**Previous record:** 2026-10-27. **Product commit:** `6c15b0fb286e9dc1b6cb130c9c97cd7e0afa9254` (origin/main). **Scope:** `agent-center-fixture` default showed the Roster h1, **Waiting on you, 4** → `#/agents/waiting`, and `desk-off` read "assembling the roster". `#/agents/badge/agcr_claude` showed h1 **claude code**, **Live now** and a `role=img` badge. In the shell, `?view=agents` showed the Roster h1 and **+ Wire an agent**, with no roster section. Both fixtures named the persona row **Away coverage, status can't tell right now**. `away-panel-fixture` read `1h 18m remaining · This Mac`, and remote `approval` showed Approve / Deny. `settings-fixture.html?host=user&page=agent-access` rendered Agent Settings, Agents, Devices and Recent Logbook with no error. On `/chat/`, `?view=agents` showed **Agent management** with the local-app copy, and **Voice** / **Away coverage** showed the desk-offline copy. **Limitations:** The **Wire an agent** click was not re-driven. Authenticated roster actions, daemon sessions, watches and remote-control effects are pending. The `userFacingErrorText` toast copy in `6c15b0fb` is source-only. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261027/r01/` (frames 04, 11-13, 30, 41-42). Previous record: 2026-10-26 at `5820fbea`.

## Tag an agent from the composer and allow it the room (MR !158, driven 2026-11-04)

The composer's `@` picker lists your own agents from the daemon's instance list (name and owner; a description is optional, the daemon's instance list never carries one). Since `b69d4f49` another member's agent is left out, and while your om does not answer your agents stay listed, dimmed with "offline · your om is off" (see [composer-and-sending.md](composer-and-sending.md), Agents in the `@` menu). An agent not yet allowed in the room keeps a selectable row under the **agents** group reading `<name> can't post here yet · Enter allows it`; Enter calls `roster.instances.grant` for that agent and room, re-reads readiness and inserts `@<name> `. A refused grant puts the daemon's words on the row and inserts nothing; a host without `instances.grant` in the roster capabilities keeps the dimmed `aria-disabled` row.

Recipe, needs a daemon-backed lane (the fixture lane has no roster): the agents cloud-parity rig (`~/Documents/dev-notes/om-agent-mention-rooms/rig/`, relay 18120, store 18121, fake model 18124, lane daemon 18123 with `ACP_ROOMS_GUI_DEV_URL` pointing at a rooms vite on 18126; cloud app on 4178 with `tokens/browser-seed.js` evaluated once on `/chat/`). Create a server from the rail (the seed's `room create` makes no server), open `#general`, then:

- `agent-browser fill "textarea" "@lib"` (typing through `type` does not reach the composer; `fill` does) and read the rows with `eval` on `.composer-autocomplete-row` (`snapshot` can hang while the popover is open on `/chat/`): one row, `aria-disabled` null, the allow hint.
- `agent-browser press Enter`: the textarea reads `@librarian ` and `GET /rpc/v1/roster/readiness?instance=<id>&room=<room id>` on the lane answers `[]` where it answered `no_grant` before. With openmarket-internal #2325 the relay log shows `om_room_joined` for the room within seconds of the grant.
- `fill "textarea" "@explain what is a funding rate"`, `press Escape`, `press Enter`: explain's fake reply lands threaded under the mention within 25 s. argue and fact-check launch a run too, but their own `cites-source` reply check holds the fake model's reply (`GET /rpc/v1/roster/inbox` lists `verify_failed`), so use explain for a visible reply.

Proven on both hosts at chat `14509e60` with lane daemon `4f4db0510`. Rig owner handle is empty, so rows read `| argue` there; a real daemon sends the owner's handle.

## Agents in rooms and on the Agents page (chat !231 !232, internal #2432–#2434, relay !255 !256)

*Live-driven 2026-11-09/10 on a local rig, both hosts. Rig: `~/Documents/dev-notes/om-agent-thinking-indicator/rig` (Mongo 18122, store 18121 from a tharamine worktree detached at `13445d10`, relay 18120 from `RELAY_TREE`, fake model 18124 started with `FAKE_HOLD_MS=6000 FAKE_HOLD_WHEN=post_reply` so a mention run shows "thinking" for a few seconds, lane 18123 via `lane-start.sh` with `ACP_ROOMS_GUI_DEV_URL=http://127.0.0.1:18126`, rooms vite 18126 and cloud vite 4178 from the GUI tree).*

- **Thinking row.** Grant an agent the room (`POST /rpc/v1/roster/instances/<id>/grant` with the lane's runner token), send "@argue ..." in the composer; `.composer-thinking` reads "⚖️ <owner> · argue is thinking..." and its label carries `.text-shimmer`.
- **Agent tags.** `.agent-mention` spans (teal text, transparent background). While that agent thinks, only its NEWEST @mention in each view gains `.text-shimmer` (since `!242`, merged 2026-11-11): the room tape, the topic-dial stream (newest among the rows it shows) and the topic peek pane (its own scope; newest among the topic's rows) each pick their own; an unsent echo counts as newest; older mentions stay plain teal. Channels with topics on render through TopicListView, so check there too. Live verified 2026-11-11 with real `Markdown` + tag contexts in Chromium (dark and light; `http://127.0.0.1:8098/agent-tag-newest/r1/`); stream, topic-dial and peek wiring by DOM tests.
- **Reply to an agent.** Post with `inReplyTo` = the agent's message seq (rig/reply-probe.ts); expect exactly one new `reply_tag` row in `roster_invocations` and no further rows from the agent's own answers.
- **Agent chat.** `#/agents` → open the agent → send in "Message <agent>": bubbles on lane `agent-chat:<instance>:<thread>`; on cloud the same thread continues over Remote Control (`agent-chat.v1`).
- **Needs you.** Grant a coding agent (feature) a room with no linked project: its Overview lists the missing brain and "no project for this server" with a Link a project button.

### Gotchas
- Vite pre-bundles the linked `@openmarket/chat-ui`; after merging new GUI commits restart both vites with `--force`, and open a fresh agent-browser session (an old session keeps stale modules).
- In this rig the daemon's owner handle is empty, so agents assert "| <name>" and agent posts arrive `isAgent=false` under the owner; the GUI's `agentOwnName` and the daemon's own-post guard cover both.
- A fake model that holds every call long makes the run fail as a provider hiccup; hold only `post_reply` turns, for a few seconds.
- The room post budget throttles an agent for the hour after a burst; switch agents for fresh captures.

## Agent tag card (`b2692dfd`, driven 2026-11-17)

Clicking an `@agent` tag (`.agent-mention[data-handle]`, `role="link"`, named
"@debugger, agent") opens a compact card, not the full profile
(`MessageRow.tsx:2589-2599`, `lib/agents/agent-tag-card.ts`). The card is a
dialog named **Agent <name>** (`AgentTagPopover.tsx:31`). It shows the name
and an **AGENT** chip over "<owner>'s agent", with the owner's face. The owner
comes from the room's agent directory: the account an agent posts as
(`<owner>___<agent>`) tells the room whose it is. When the room cannot say,
for example when two owners each run a `debugger`, the line reads just
**agent** (`AgentProfileCard.tsx:80`). With a known owner, the row is a
button named "<name>, <owner>'s agent. View full profile" (`:116`,
`[data-profile-door]`) that opens the agent's profile panel.

`/rooms/` seeds both cases (`tools/visual/shell-fixture.tsx:1563-1583`; card
handlers `openProfileCard` and `openMentionCard` at `:4119-4134`). The `/chat/`
fixture has neither the seed nor the handlers, so the card is `/rooms/` only.

```bash
# people stub, then:
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=room&alerts=quiet&agentTag=1')"
agent-browser scrollintoview '.agent-mention[data-handle="debugger"]'
agent-browser click '.agent-mention[data-handle="debugger"]'
# dialog "Agent debugger": "debugger AGENT … ana's agent"
agent-browser click '[data-profile-door]'
# right panel: "ana · debugger AGENT", "Message Agent"
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=room&alerts=quiet&agentTag=unknown&_s=2')"
# click the LAST .agent-mention[data-handle=debugger]: the card reads "debugger AGENT agent", no door
```

**Last verified:** 2026-12-29 (nightly maintenance). **Product commit:** `d311d7da` (GitLab origin/main; rooms-client 0.131.0, built from its release commit; seven commits past the previous record). **Scope:** Repeated on `/rooms/` against a real, isolated om daemon (v0.514.0, `steps-daemon-lane.txt`): webhooks, the shared daily ceiling and the approval mode. The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-28 apart from random values, dates, timing and the changes this guide now describes. **Limitations:** **Connect Codex** was not repeated. The model behind the daemon was a local stand-in, and there was no account or relay. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261229/r1/`.

**Previous record:** 2026-12-28 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** New on `/rooms/`, against a real, isolated om daemon: OM Settings webhooks, the shared daily ceiling, the approval mode and **Connect Codex** (`n1228c`, `n1228q` to `n1228t`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-27 apart from random values, dates and timing. **Limitations:** the model behind the daemon was a local stand-in, and there was no account or relay. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261228/r1/`.

**Previous record:** 2026-12-27 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** New: refused agent work, Plans, OM Settings and Away starts on `/rooms/`; the setup card on both hosts; why an approved argue update stays listed (`n1227a-*`, `n1227b-om-*`, `n1227b-away-start-refused`, `n1227b-agent-page-gone`, `n1227b-wiring-card-states`, `n1227f-older-work-retry`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-26 apart from random values, dates and timing. **Limitations:** the new steps ran on recorded stubs, not a store or daemon. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261227/r1/`.

**Previous record:** 2026-12-26 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** New: Away's paused conversations, row labels and setup blockers on `/rooms/`; agent exceptions, channel agents, deleting a bound om chat, the server catalog, rejecting a Plan and a project's advanced settings (`n1226-away-*`, `n1226-exception-revive`, `n1226-channel-agents`, `n1226-delete-bound-chats`, `n1226-catalog-*`, `n1226-plan-reject`, `n1226-project-advanced`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-25 apart from random values, dates and timing. **Limitations:** the new steps ran on recorded stubs, not a store or daemon. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261226/r1/`.

**Previous record:** 2026-12-25 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; three commits past `3e0ac28e`). **Scope:** New on `/rooms/`: Away reply rules and one activity row, the OM Settings controls and a badge's posting window; on both hosts, the other Needs you cards, **Connect your om**, project delivery and catalog updates (`n1225-project-delivery`, `n1225-catalog-transitions`, `n1225-away-*`, `n1225-om-settings-webhook-ceiling`, `n1225-badge-posting-window`, `n1225-needs-you-kinds`, `n1225-connect-your-om`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-24 apart from random values, timing and the differences named in the README pass note. **Limitations:** OM Settings, the Needs you cards, **Connect your om**, project delivery and catalog updates were mounted with stand-in answers; no daemon answered. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261225/r1/`.

**Previous record:** 2026-12-24 (nightly maintenance). **Product commit:** `3e0ac28e` (GitLab origin/main; rooms-client 0.127.0; one Helm commit past `24f28b9b`). **Scope:** New on both hosts: the Server vault's map controls, sections, guidance settings and catalog decisions (`n1224-vault-*`); on `/chat/`, the raw request its saves send, which carries no revision (`n1224-vault-hosted-revision`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195, run-owned lanes), because the Aside CLI could not connect to its local daemon: 835 block runs, every block of this guide included. Against 2026-12-23 no step failed; the nine readings that differed are random stand-in values, sampled panel-exit frames and other timings. Two blocks that first misread while three streams ran together matched when re-run alone. **Limitations:** the daemon's refusal of a `/chat/` save without a revision was read in source, not seen. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261224/r1/`.

**Previous record:** 2026-12-23 (nightly maintenance). **Product commit:** `24f28b9b` (GitLab origin/main; rooms-client 0.127.0; 11 commits past `6abe757d`). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 to 18193, `/chat/` 18194 and 18195, openscape 18196, run-owned lanes), because the Aside CLI could not reach its local daemon: 786 block runs, every block of this guide included. Against 2026-12-21 and 2026-12-22 no step failed for a product reason; blocks whose readings differed under load, or that the Chat Wrapped banner covered, matched when re-run alone without the banner, or differed only in random ids, sampled exit frames and timings. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261223/r1/`.

**Previous record:** 2026-12-22 (nightly maintenance). **Product commit:** `edff4e7e` (GitLab origin/main; rooms-client 0.127.0; three commits past `6abe757d`). **Scope:** New: a dropped om reply on `/rooms/` (the **Reconnecting...** row, the finish without repeats, the reload, the lost-reply card and its **Retry**, the retry button's question, and the your-om, lane, session-switch and agent-conversation resume doors) and the hosted no-op on `/chat/` (`n1222-om-turn-*`, `n1222-om-retry-user-text`), with the drop and retry blocks also run on `6abe757d` for contrast; driven on agent-browser (`run-artifacts/vomc-tools/run.py`, run-owned lanes 18187 and 18188) because `aside guide` reported a newer CLI, which only the operator updates. **Limitations:** the stream is a fetch stub, not a daemon, and the resume doors were called on their real classes rather than clicked. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261222/r1/`.

**Previous record:** 2026-12-21 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-20 pass). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes), because `aside guide` reported a newer CLI, which only the operator updates: 732 block runs, every block of this guide included. Against 2026-12-20 no step failed for a product reason; blocks whose readings differed under load matched when re-run alone. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261221/r1/`.

**Previous record:** 2026-12-20 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-19 pass). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes), because `aside guide` reported a newer CLI, which only the operator updates: 720 block runs, every block of this guide included. Against 2026-12-19 no step failed for a product reason. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261220/r1/`.

**Previous record:** 2026-12-19 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-18 pass). **Scope:** New, both hosts: pinning a feature from the rail catalog. Driven on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18187, `/chat/` 18188, run-owned lanes) because Aside could not inspect its windows. **Limitations:** stub sessions and recorded writes, so the proof covers what the app shows and stores, not the wire. Also the full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes), because Aside could not inspect its windows all night: 706 block runs, every block of this guide included. Blocks whose page did not boot under load were re-run alone. Against 2026-12-18 and 2026-12-17 no step newly failed. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261219/r1/`.

**Previous record:** 2026-12-18 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-17 pass). **Scope:** The full scripted re-drive, driven in Aside for the first time (`aside repl` through the step translator `vomc-tools/aside/aside-run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes, storage cleared per block). Every block ran, including those of this guide; the 13 blocks that need a network route or a file upload ran on agent-browser. Against 2026-12-17 no step newly failed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261218/r1/`.

**Previous record:** 2026-12-17 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; one commit past `3d43e5a7`, which adds `/compact`). **Scope:** New: the hourly-limit card, what blocks an agent on its page, the consent overflow button, the setup checklist's states, your om on the hosted app with no desk, and the owner-picture face. Most of the guide was checked against source (not its last 125 lines) and nothing was found wrong. Also the full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186, `/chat/` 18187, openscape 18188, run-owned lanes): all 546 block runs finished, including every block that belongs to this guide, with no new failing step against 2026-12-16. **Limitations:** the new proofs use stub sessions, stores and fetch answers, so they cover what the app shows and sends, not the wire. The others are unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261217/r1/`.

**Previous record:** 2026-12-16 (nightly maintenance). **Product commit:** `3d43e5a7` (GitLab origin/main; rooms-client 0.127.0; one commit past `fc7e2301`, a Docker base-image digest with no source change). **Scope:** The settings nav count is corrected and counted on both hosts; the **Chat guidance** panel is added from source. Also the full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186, `/chat/` 18187, openscape 18188, run-owned lanes): all 459 block runs finished, including every block of this guide, and matched the 2026-12-15 logs step by step apart from last night's load failures, random stand-in values and sampled panel states. **Limitations:** Unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261216/r1/`.

**Previous record:** 2026-12-15 (nightly maintenance). **Product commit:** `fc7e2301` (GitLab origin/main; rooms-client 0.127.0; three commits past `5549214b`: the server-emoji who-reacted card heading (`d89aa5a2`, `82f04a65`) and whole-role picks in Create Topic (`fc7e2301`)). **Scope:** The full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187, openscape 18188, run-owned lanes). The machine ran at load 15–53, so pages that stayed unbooted were re-run alone (four passes, the later ones waiting for boot) until all 446 block runs had finished on this tree, including every block of this guide. Compared step by step with the 2026-12-14 logs: the same 25 known steps failed; the remaining differences were random stand-in values, sampled sheet and panel states, load races that matched when re-run alone, and the delta changes recorded in the README pass note. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261215/r1/`.

**Previous record:** 2026-12-14 (nightly maintenance). **Product commit:** `5549214b` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-13 pass). **Scope:** The full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18189 in two streams, `/chat/` 18190, openscape 18191, run-owned lanes). All 446 block runs finished, so every block of this guide ran tonight, including the per-night sub-feature blocks that the 2026-12-13 pass did not reach. Each step was compared with the 2026-12-11 logs, and the `n1212` blocks with the 2026-12-13 logs: 3146 steps identical, 531 numbers only, and nine other differences. Those were random custom-emoji stand-in code points and a UUID, three sampled sheet and panel-exit states, and two load races (`sealed-copy-approve` step 09 and `nav-core` step 45) that matched when re-run alone. The same 25 known steps failed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261214/r1/`.

**Previous record:** 2026-12-13 (nightly maintenance). **Product commit:** `5549214b` (GitLab origin/main; rooms-client 0.127.0; one commit past `d1f4be88`: dompurify 3.4.17 → 3.5.0, no source change). **Scope:** A time-boxed scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18189 in two streams, `/chat/` 18190, run-owned lanes), compared step by step with the 2026-12-11 logs. This guide's own blocks all ran. Over the 274 blocks that finished (440 ran on 2026-12-11), 1997 steps were identical and 338 differed only in numbers. The 20 other differences, in six blocks, came from pages that had not booted under load or from sampled panel-exit animation states. Re-running those six blocks alone matched 2026-12-11 apart from the samples. Every other failing step is a known one. **Limitations:** unchanged from the previous record. The older per-night sub-feature blocks that did not finish tonight keep their 2026-12-11 proof. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261213/r1/`.

**Previous record:** 2026-12-11 (nightly maintenance). **Product commit:** `d1f4be88` (GitLab origin/main; rooms-client 0.127.0; three commits past `00128c25`: who may create, move and delete roles (`05bc9354`), the pair scripts signing in through `/auth-v2` (`d1f4be88`), and a CI switch). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), then the `n1207`, `n1208`, `n1209`, `n1210`, motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-10 logs: apart from ids, sampled animation states and the random stand-in characters of custom emojis, nothing changed (streams 3011 steps identical, 16 numbers only, the same 24 known failing steps). **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261211/r1/`.

**Previous record:** 2026-12-10 (nightly maintenance). **Product commit:** `00128c25` (GitLab origin/main; rooms-client 0.127.0; three commits past `57781089`: the composer's cross-tab draft lease and ZKP-only password sign-in). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), then the `n1207`, `n1208`, `n1209`, motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-09 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. Line citations into `Composer.tsx` and `lib/session.ts` re-pointed to `00128c25` by the kept remapper, each content-checked. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261210/r1/`.

**Previous record:** 2026-12-09 (nightly maintenance). **Product commit:** `57781089` (GitLab origin/main; rooms-client 0.127.0; six commits past `86a37374`). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-08 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. New on the kept runner (`/rooms/`, `steps-n1209.txt`): `n1209-server-vault-unavailable` and `-map` drive the Agents page's **Server vault** panel (the door, the channel select, "Vault service is unavailable." in all three panels, and with `init/roster-vault-map.js` the loaded **Vault map**: counts, two page rows, **Warnings**, **Refresh map** re-reading). **Limitations:** the vault's **Open <title>**, task status, **Review sections**, loaded **Vault settings** and **Server catalog**, **Chat guidance** and `/chat/` are not driven; otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261209/r1/`.

**Previous record:** 2026-12-08 (nightly maintenance). **Product commit:** `86a37374` (GitLab origin/main; rooms-client 0.127.0). Its tree equals `d7dab2cd`, because `86a37374` reverts the 2026-12-07 redesign and its follow-ups. **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-07 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. New on the kept runner (`/rooms/`, blocks `n1208-server-post-block-*`, `n1208-ask-push-*` in `steps-n1208.txt`): a server-level post block (`&postExclude=s1`) draws the `blocked-here` line and `s2` draws none; the ask notification's payload and `notifyAgentAsk` with a recording `Notification` (draft and block bodies, the four suppressions, the click to `agent-access`). **Limitations:** the knock reaching `notifyAgentAsk`, a real OS notification and any real daemon are pending; `/chat/` has no card, reason line, post block list or ask notification (cloud stubs, `daemonFeatures = false`). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261208/r1/`.

**Previous record:** 2026-12-07 (nightly maintenance). **Product commit:** `d7dab2cd` (GitLab origin/main; rooms-client 0.127.0; unchanged since the 2026-12-05 pass). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-06 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261207/r1/`.

**Previous record:** 2026-12-06 (nightly maintenance). **Product commit:** `d7dab2cd` (GitLab origin/main; rooms-client 0.127.0; unchanged since the 2026-12-05 pass). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-05 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. New on the kept runner (`/rooms/` with `init/open-badge.js`, blocks `n1206-badge-reason-*`): the dock's `block` line ("claude-code is set to block posts" with **Let it post on its own**, which sends `postingPolicy: "allow"`), the `blocked-here` line (`&postExclude=ops`: "claude-code never posts in this channel", no button), and no line for `&mode=allow`. **Limitations:** the pinned badge's push line, a server-level post block and any real daemon are pending; `/chat/` has no card, reason line or post block list (cloud stubs). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261206/r1/`.

**Previous record:** 2026-12-05 (nightly maintenance). **Product commit:** `d7dab2cd` (GitLab origin/main; rooms-client 0.127.0; six commits past `5cf93422`: `/resolve`, resolve-prompt and Add People focus from the topic menu, and badge posting with the auto-send switch removed). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-04 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. Live in Aside on `d7dab2cd` (`/rooms/` with `init/open-badge.js`, `/chat/`): every row of the badge-posting table, both pinned wordings, the dock's draft reason line and **Let it post on its own**, the post block list and the **Your agents...** block/allow pair; the same as kept step blocks `n1205-badge-*` (green on both hosts). The re-drive's `n1129-consent-card-approve` now reads one row per room and no capability chips (expected); the `n1129-autosend-toggle` block was retired because `d7dab2cd` deleted the switch. **Limitations:** the `block` and `blocked-here` reason lines, the pinned badge's push line and any real daemon are pending; `/chat/` has no card, reason line or post block list (cloud stubs). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261205/r1/`.

**Previous record:** 2026-12-04 (nightly maintenance). **Product commit:** `5cf93422` (GitLab origin/main; rooms-client 0.127.0; two commits past `811bbe49`: the category Notification Settings flyout and Create Topic opening from every entrance). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-03 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261204/r1/`.

**Previous record:** 2026-12-03 (nightly maintenance). **Product commit:** `811bbe49` (GitLab origin/main; rooms-client 0.127.0; one commit past `f72bacbc`: the watch Send switch). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-02 logs: apart from timing samples, ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261203/r1/`.

**Previous record:** 2026-12-02 (nightly maintenance). **Product commit:** `f72bacbc` (GitLab origin/main; 34 commits past `84f91cfb`: the channel topic in the header replacing alert Notes, custom emoji pictures, origin card, drawing in the box, compress and convert, Manage Emojis, DM message links, the stale lazy-surface copy). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-12-01 logs: apart from timing samples, ids and numbers, and steps known to flip on both trees, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261202/r1/`.

**Previous record:** 2026-12-01 (nightly maintenance). **Product commit:** `84f91cfb` (GitLab origin/main; 13 commits past `49bc8c00`: custom server emojis, alert header Notes in both header kinds, the topic list's Resolved view, the Board article card). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-30 logs: apart from timing samples, date drift and flaky steps that also flip on a `49bc8c00` baseline, no step that passed then fails now. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261201/r1/`.

**Previous record:** 2026-11-30 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; no commits past the 2026-11-29 pass). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-29 logs at the same tree: apart from timing samples and date drift, no step that passed then fails now. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261130/r1/`.

**Previous record:** 2026-11-29 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; no commits past the 2026-11-28 pass). **Scope:** new tonight on `/rooms/`: the agent access consent card (approve and deny), the auto-send switch (on, off, expired), the Away exclusion entry in the channel menu and in the **Where** directory, and the **Away coverage ended** toast. Then the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-28 logs at the same tree: apart from timing samples, date drift and last night's fixed steps, every step gave the same result. **Limitations:** the new sections rest on shim seeds and init-script stubs, never a store or daemon round trip; otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261129/r1/`.

**Previous record:** 2026-11-28 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; 12 commits past `5acbd605`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, with the `notesForRoom` init script on every session. Every step was compared mechanically with the 2026-11-27 logs at `5acbd605`; apart from timing, dates and the blocks that crashed then on the `notesForRoom` fixture bug, every step gave the same result, so no regression came from the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261128/r1/`.

**Previous record:** 2026-11-27 (nightly maintenance). **Product commit:** `5acbd605` (GitLab origin/main; rooms-client 0.125.0; 27 commits past `0f3fd22c`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, with a `notesForRoom` init script on every session (see alerts.md, Gotchas). Every block a judge flagged was re-run alone on this tree and on a baseline worktree at `0f3fd22c` (18189/18190); the results matched, so no regression came from the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261127/r1/`.

**Previous record:** 2026-11-26 (nightly maintenance). **Product commit:** `0f3fd22c` (GitLab origin/main; rooms-client 0.125.0; 7 commits past `557ee9ed`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time; two read-only judges compared every result with its expectation and each flagged block was re-run alone. The header `…` menu note gains the live-feed exception (13 items). **Limitations:** **More channel actions** at `view=agent` is a step fault (no channel header there). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261126/r1/`.

**Previous record:** 2026-11-25 (nightly maintenance). **Product commit:** `557ee9ed` (GitLab origin/main; rooms-client 0.125.0; 11 commits past `9c697d6e`). **Scope:** new tonight on `/rooms/` (18186): the daemon door's two-read lane and its 20 s deadline on `agent-center-fixture` under a held `fetch` (see "A busy daemon no longer blocks the page"); the rest of the guide by the kept step runner. **Limitations:** shared reads, the news retry and a real busy daemon are pending; `/chat/` has no door. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261125/r1/`.

**Previous record:** 2026-11-24 (nightly maintenance). **Product commit:** `9c697d6e` (GitLab origin/main; rooms-client 0.125.0; 22 commits past `4b6f42b4`). **Scope:** the scripted core-path re-drive of this guide's recipes (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world); every failed or disagreeing step was re-run alone. This guide's source did not change in the delta. **Limitations:** **Approve argue update** still changes nothing on screen (carried from 2026-11-22). On `/chat/` the Agents page shows no desk-offline notice, as the guide says since 2026-11-22. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261124/r1/`.

**Previous record:** 2026-11-22 (nightly maintenance). **Product commit:** `4b6f42b4` (GitLab origin/main; rooms-client 0.124.0; one commit past `84e88e56`). **Scope:** `/rooms/` (18186): the agent-center Map, **Grid**, **Needs you, 9** → `#/agents/waiting`, the argue agent page, its **Access** tab and **More actions** (Check routing, Review what it learned); the library-edit review door (**Accept merge**, two proposal calls); the shell's Voice and Away pages; the `@agent` tag card; the Your om pane with the health stub. `/chat/` (18187): the Agents page over the fixture's scripted desk. **Limitations:** pressing **Approve argue update** changed nothing on screen tonight (see the section above). **Invite agent**, Fleet health, the agent chat and the remote-home states were not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261122/r1/`.

**Previous record:** 2026-11-17 (nightly maintenance). **Product commit:** `c18cfa37` (GitLab origin/main; rooms-client 0.119.0). **Scope:** `/rooms/` (18171), people stub: `agentTag=1` opened **Agent debugger** reading "ana's agent", whose door opened the **ana · debugger** profile panel; `agentTag=unknown` read just "agent" with no door. **Limitations:** `/chat/` has no seed; the card's look in light theme and on a phone width was not captured. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261117/r1/` (frames 01–03).

## Coding work panel (MR !244, driven 2026-11-11)

*Driven 2026-11-11 on branch `daryl/agent-center-work-repos` (`c3782c78`, rebased to `4b9a7513` on `9ef780c2`), rooms-client 0.117.0, run-owned vite lanes on 18110 (`/rooms`) and 18111 (`/chat/`), a fresh agent-browser session per host. Evidence: `http://127.0.0.1:8098/agent-center-coding-work/r3/`. Not driven: the daemon-pair lane, so nothing here proves the wire beyond the fixture's seeded routes.*

*Re-driven 2026-11-13 on main (`504b08d5`, where `3426f0db` landed it), run-owned lanes 18170 (`/rooms/`) and 18171 (`/chat/`).* On `/rooms/tools/visual/agent-center-fixture.html` → **Grid** → the summary "Coding work", the panel shows the headings **Projects**, **Repo requests**, **Work settings**, **Brains** and **Coding agents**, with **Approve /Users/owner/code/openmarket-chat-app** / **Deny …**, **Link project**, **Edit project …** / **Unlink project …** for two checkouts, **Save Repo roots**, **Save Repo choice confidence** and **Copy install command for Codex**. On `/chat/tools/visual/shell-fixture.html?view=agents&alerts=quiet` the same panel has no **Repo requests** heading and reads "Repo requests: answer them in the desktop app." with no Approve or Deny, and adds **Copy sign-in command for Codex**. Frames `35-rooms-coding-work.png`, `35-chat-coding-work.png` in `http://127.0.0.1:8098/vomc-nightly-20261113/r1/`.

**Sub-features.** A collapsed **Coding work** panel (a `details` whose summary reads "Coding work") at the foot of the Agents grid, beside Server vault. It opens onto:
- **Projects.** Every repo a server holds (name, path, server, branch, note). **Link project** takes server, **Checkout path** and an optional note. Each row has **Edit project <path>** and **Unlink project <path>**; unlink asks **Confirm unlink** or **Cancel**.
- **Repo requests.** Inside Projects, one row per pending agent request with **Approve <path>** and **Deny <path>**. Hidden when nothing waits. On `/chat/` it is one row, "Repo requests: answer them in the desktop app.", with no controls.
- **Work settings.** Seven rows: **Repo grants**, **Repo roots**, **Workspace**, **Delivery**, **Setup**, **Coding agent**, **Repo choice confidence**, each with a source chip (`default`, `you`, `server`, `repo`). **Applies to** picks you, a server or a repo. Selects save on change; text and number fields have **Save** and a **Default** that clears the level.
- **Brains.** The OM daemon row, then one **Coding agents** list (state, version, Official or Added by you, setup instructions when not ready) and an "Auto order" line.

**Recipe.** `/rooms/tools/visual/agent-center-fixture.html` (or the `/chat/` URL above) → **Grid** → click the text "Coding work" (open it by text; it is a `summary`, not a button) → mark it for element screenshots with `agent-browser eval` setting `data-verify` on the `details`, then `agent-browser screenshot '[data-verify="coding-work"]' <abs path>`. Drive: **Approve /Users/owner/code/openmarket-chat-app** (the repo joins the list), `agent-browser select` on the **Delivery** select (re-reads with chip `you`), **Link project** → fill **Checkout path** and the note → **Save project** (status "Project linked"), **Unlink project <path>** → **Confirm unlink** (status "Project unlinked").

**Gotchas.**
- The repo request's Approve and Deny share the page with the Needs-you strip's own **Approve**/**Deny**; match the full accessible name with the path.
- The confidence spinbutton's accessible value reads `0.8500000238418579`; the input's `value` and the screen read `0.85`. Assert on `input.value`.
- After adding an export to `@openmarket/chat-ui` mid-session, vite re-optimised and the page died with React's "invalid hook call / more than one copy of React". `control-om-chat down` then `up` on the same port fixed it with no code change.
- The `/chat/` frames carry an unrelated "Couldn't load the last 24 hours. Retry" alert from another shell surface the fixture leaves unseeded.
- A failed project mutation ("The project request could not be confirmed.") deliberately locks every Edit and Unlink until it is retried; the fixture's link/unlink routes must answer the 0.117.0 shapes or that lock fires.
