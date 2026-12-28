# Open World

A per-server 2D space you walk around in: an avatar, click-to-walk movement,
presence bubbles for whoever else is there, and a channel bound to the place
you are standing in. The newest surface in the app, and the only one the shell
fixture cannot reach.

## Sub-features

- The **Open World** entry row in the sidebar, above the channel sections.
- The world canvas: avatar rendering, click-to-walk, camera follow.
- Presence: other occupants and their bubbles.
- Agent activity visualization: agent avatars can read, write, or search with
  the shared book controller. `tools/openscape-preview/activity.html` exercises
  scripted renderer states; authenticated activity still needs live observations.
- The bound channel for a location, including the "No #world channel" state.
- The chat pane and HUD: **Hide** / **Open chat**, the channel nav, the
  composer and its delivery ladder (pending → confirmed, failed → **Retry** /
  **Discard**), **Earlier messages**, the pane resize handle, nameplates with
  role titles, the emote wheel, and the camera controls. Driveable only in
  `tools/openscape-preview/` (see below); the solo harness shows the shell of
  the pane with no occupants.
- Links in world chat (`97a926de`): a user link reads as the person's pill
  (`.mention-pill.world-message-mention`, which opens their card) and a role
  link as the role's name (`WorldChatPane.tsx:121-167`); speech bubbles read
  both as names (`world/bubbles.ts`, wired at `WorldView.tsx:543-547`). The
  preview harness passes no room people, so there only the **@unknown member**
  fallback can show. With the pane mounted and a person supplied, the link reads
  **@Zed Whole** and a press opens their card, an unknown link reads "@unknown
  member", and with no card door both are plain names (`n1217-world-names`,
  2026-12-17, both hosts). The speech bubbles are unit-tested only
  (`test/world-view-lifecycle.test.tsx`). A typed
  `@handle` in world chat is plain text, and nothing typed there is converted
  to a link.
- The world composer's `@` list (`WorldChatPane.tsx:167-211`, `:566-580`): up
  to ten people, no roles, with the hints "↑↓ choose", "↵ / Tab mention",
  "Esc dismiss" and the empty line "No matching members or agents." The box
  holds 200 characters. An `@everyone` without the permission reads "@everyone
  won’t notify anyone without mass-mention permission."; a user link to
  someone outside the channel holds the send with "Dax cannot be notified in
  this channel.", **Send anyway** and **Back**. **Product gap (2026-12-16):**
  a pick inserts plain `@nova`, and the pane sends it as plain text
  (`WorldView.tsx:652-657`), so a picked "mention" mentions nobody. See "The
  world composer's `@` list" below.
- The unavailable-world refusal when there is no connected daemon: show
  "Open World requires a connected daemon" and leave the canvas unmounted
  (`WorldView.tsx:160,289-297,719-724`).
- Transport connect / retry, and the offline banner when it cannot reach the
  relay.
- A resizable channel column beside the world (`#948`): a handle
  `[data-world-channel-resize]` (`WorldChatPane.tsx:341-372`) that drags,
  moves with the arrow keys, and resets on Home or double-click. Width is
  76–280px and persists to `localStorage` key `om.chat.world.channelWidth`
  (`channelWidth.ts`). It is present in `mocks/world-solo/index.html?worldprobe=1`
  (measured at `f7d7c987`).
- A **"Open World chat"** group in Settings → Appearance with a **"Chat pane
  font size"** range, 12–24px (`WorldChatPreferences.tsx`), mounted only for a
  home session (`Shell.tsx:4652`; lazy import at `:257`). Reach it through
  `shell-fixture.html?view=settings&settingsPage=appearance`, not
  `settings-fixture.html`; see
  [settings-and-appearance.md](settings-and-appearance.md).
- **Sidebar occupancy**: the Open World row's **N walking** count (`/rooms/` only; needs a `worldPresenceFor` stub).

## How to get to it (user POV)

Under a server in the sidebar, above your channels, there is an **Open World**
row. You click it and the pane becomes a place rather than a list of messages —
your avatar standing in a room, other people's avatars where they are, and a
channel for talking to whoever is nearby.

## Driving it with a standalone source Vite lane

**Not through the shell fixture.** `?view=` has no `world` value, and the shell
fixture never stubs the world session port, so the sidebar row is inert there.
Clicking it leaves the route on `#/room/ops` and mounts nothing.

The wrapper lane serves the solo harness directly. At `afabb11c`,
`agent-browser open "$(control-om-chat url 'mocks/world-solo/index.html?worldprobe=1')"`
rendered it with no invalid-hook error, even after that lane had served a dozen
other fixtures. An earlier pass (`cd9f8c72`) hit a React invalid-hook error in
`WorldCanvas` on the wrapper lane. If `agent-browser console` shows one, fall
back to a fresh standalone root Vite process. From the product repo root, use
a free assigned port in the 18097–18197 range and preflight it. The example
below uses 18102:

```bash
world_port=18102
bun x vite --port "$world_port" --strictPort --host 127.0.0.1
```

Then open the standalone fixture in the browser:

```bash
export AGENT_BROWSER_SESSION=verify-world
agent-browser set viewport 1440 900
agent-browser open "http://127.0.0.1:${world_port}/rooms/mocks/world-solo/index.html?worldprobe=1"
```

That mounts `WorldView` directly over a stub session port. **`#946` rebuilt
this surface** — the OpenScape 3D town and channel-chat alpha, then `#947`,
`#948` and `#953` on top — so the observations below replace the older ones.
Re-driven on the source fixture at product commit `f8b68bf7`:

```bash
agent-browser eval '(()=>document.querySelectorAll("canvas").length)()'
#   2, not 0   (unchanged)
agent-browser eval '(()=>document.querySelector(".world-status")?.textContent.trim())()'
#   "world offline, retrying"
agent-browser eval '(()=>document.querySelector(".world-chat-connection")?.textContent.trim())()'
#   "Chat: reconnecting"
agent-browser eval '(()=>document.querySelector(".world-conversation")?.textContent.trim())()'
#   "HideNo #world channel"
```

**Do not reach for `.world-status-area` as the cheap second observation any
more.** The element still exists (`WorldView.tsx:829`) but it is filled through
a **ref**, imperatively, from the running renderer — so with the solo harness
offline it stays **empty**, and an assertion on `#west-bank-street` now fails
against a perfectly healthy rig. Use `.world-status` for liveness instead.

**`.world-chat` and `.world-chat-empty` are gone.** The string *"Create a
#world channel to talk here"* appears nowhere in the source; only an orphaned
`.world-chat-empty` rule survives in `world.css:213`, which is why a grep for
the class still finds something. The unbound state now reads **"No #world
channel"** inside `.world-conversation`, beside a **Hide** control — `#960`
removed its Expand button as redundant, so a recipe that clicks Expand now
finds nothing — and the chat is an overlay (`.world-chat-overlay`) with a
separate connection line (`.world-chat-connection`).

New in the same rebuild, all present in the solo harness: a `.world-minimap`,
two `.world-view-control` buttons named **"Follow player"** and **"Enter
fullscreen"**, and five `.world-look` swatches — **Wayfarer, Ranger,
Surveyor, Violet, Rust** (`packages/chat-ui/src/world/scene/characterModel.ts`, Wayfarer at `:11`).

**Hide** collapses the chat pane and the control then reads **Open chat**
(`WorldChatPane.tsx:398`); **Enter fullscreen** reads **Exit fullscreen** once
the browser grants fullscreen. The headless lane refused it on 2026-10-31; on
2026-11-22 the click was granted (the button read **Exit fullscreen** and
`document.fullscreenElement` was set), so do not assert that the label stays. Open the harness under the lane's `/rooms/` base, as
`control-om-chat url` does: a bare `/mocks/world-solo/index.html` answers with
vite's base-URL notice ("did you mean to visit /rooms/mocks/…") and no canvas,
and a smoke that reads only the HTTP status calls that a mount.

The shared renderer's scripted Agent activity study is a second local harness:
run `bun x vite --config tools/openscape-preview/vite.config.ts --port <assigned-free-port> --strictPort --host 127.0.0.1`, then open
`http://127.0.0.1:<assigned-free-port>/rooms/tools/openscape-preview/activity.html`.
Select a scenario and inspect `window.__activityPreview.sample()` or seek with
the Timeline. This preview uses scripted observations; it does not prove that
live agent cues arrive over the world transport.

`#970` and `#974` also added nameplates — `.world-nameplate` with a role-derived
title and `data-kind` marking agents — but they draw over *occupants*, and the
solo harness has none, so it renders zero nameplates. That is the harness, as
below: proving them needs the relay and a second occupant.

### The chat pane and HUD in `tools/openscape-preview/` (added 2026-11-01)

The solo walk harness above has no occupants and no transport, so it never
shows the chat pane doing anything. `tools/openscape-preview/` does: it mounts
`WorldCanvas`, `WorldSim` and `WorldChatPane` over local fixtures with 32
occupants, five seeded rows and a scripted delivery ladder. It is a separate
Vite config whose server block pins **port 8098, the review renderer's port**
(`tools/openscape-preview/vite.config.ts:38`), so always pass a port:

```bash
world_port=18139                                   # a free agent slot, preflighted
bun x vite --config tools/openscape-preview/vite.config.ts \
  --host 127.0.0.1 --port "$world_port" --strictPort
# base is already /rooms/; / and /rooms/ 302 to the harness, keeping the query
agent-browser open "http://127.0.0.1:${world_port}/rooms/tools/openscape-preview/index.html?worldprobe=1"
```

It runs only under the dev server (`entry.tsx` throws outside `import.meta.env.DEV`),
needs no daemon and no `@cli/*`, and `?worldprobe=1` exposes `window.__omWorld3D`
(`characters()`, `camera()`, `project()`, `render()`, `roofs()`;
`packages/chat-ui/src/world/WorldCanvas.tsx:207-249`). Wait for
`[data-world-renderer][data-world-ready="true"]`; headless Chromium renders the
WebGL town here, and `characters().length` reads 32 (driven 2026-11-01 at `936f5b64`).

**Harness controls** (section **Preview scenarios**): selects **Reading crowd**,
**Character look**, **Movement mode** and **Preview state**; toggles **Preview
titles** and **Role colors** (`aria-pressed`); buttons **Toggle Rowan agent
snapshot**, **Nearby / Shared / Roof / Distant speech** and **Confirm locally**.
Drive the selects with `agent-browser select 'select[aria-label="Preview state"]'
<value>`, not `find role combobox` (which has no `select` action). The
**Preview state** values and what each does to the pane's `role="status"` line:
`conversation` (default, **History loaded**), `channels` (80 channels,
`#world` plus `#channel-1` to `#channel-79`), `delivery` (one **Awaiting
confirmation** row and one **Not sent** row with **Retry** and **Discard**),
`loading` (**Loading history**), `error` (**History unavailable**), `offline`
(**Showing saved history**), `empty` (the status stays **History loaded**;
the `role="log"` reads **No messages yet.**, `WorldChatPane.tsx:456`), `missing` (**No
#world channel**, no composer) and `readonly` (the textarea is `disabled`).
Every status line ends in the `<strong>` **Simulated chat**.

**The pane** is `section.world-conversation[aria-label="#world conversation"]`:

- **Hide** collapses it (class `is-collapsed`, `aria-expanded="false"`, the
  `role="log"` and the resize handle unmount) and the control reads **Open
  chat**; clicking that restores both.
- The composer is `textarea[data-testid="world-chat-input"]` named **Message
  #world** (`maxLength` 200), with a **Send** button (`title` **Send
  message**) that is disabled while the draft is empty. Enter sends. A send
  appends `article.world-conversation-message[data-delivery="pending"]`
  reading **Awaiting confirmation** under `You:`, clears the draft and disables
  Send again; the harness's **Confirm locally** flips it to
  `data-delivery="confirmed"` and raises a `.world-speech[data-speaker="solo"]`
  bubble with the same text over the player's nameplate.
- **Earlier messages** appends 18 older rows after about 500 ms (5 → 24).
- `nav[aria-label="OpenMarket chat channels"]` holds one
  `button.world-conversation-channel` per channel with `aria-current="page"` on
  the selected one. Under the `channels` state, clicking **#channel-2** moves
  `aria-current`, renames the section **#channel-2 conversation**, the log
  **#channel-2 message history** and the composer **Message #channel-2**; the
  rows do not change, because the harness shares one row list.
- The pane resizes from `button.world-chat-resize` (**Resize chat**, `title`
  **Drag to resize · Arrow keys adjust size · Home or double-click resets**).
  The handle is `visibility: hidden` until focus is inside the pane
  (`.world-conversation:focus-within`, `world.css:686-701`), so focus the
  composer first; a bare `.focus()` on the handle lands on `BODY` and the
  arrow keys do nothing (found 2026-11-22).
  Arrow keys move 16 px: two **ArrowUp** presses wrote
  `--world-chat-width: 420px; --world-chat-height: 212px` on the section and
  `om.chat.world.paneSize` `{"width":420,"height":212}`; **Home** cleared both.
  The channel-column divider is the `role="separator"` **Resize the channel
  list** from the solo harness; at 1440×900 it reads `aria-valuenow` 96 with
  `aria-valuemin` 76 and `aria-valuemax` **238** (the 280 constant is clamped
  by the pane's width).
- Under `delivery`, **Retry** moves the failed row to `data-delivery="retrying"`
  (**Retrying**) and **Discard** removes it.

**Nameplates and titles.** All 32 `span.world-nameplate[data-player][data-kind]`
render here: `solo` is **Town_Visitor** with the subtitle **Builder**, the two
agents are `data-kind="agent"` with the six-hex name (**aaaaaa**, **bbbbbb**),
the owner as subtitle and a `.world-agent-marker` whose screen-reader text is
**Agent**. **Preview titles** adds **Blacksmith** under Rowan and **Echelon IX**
under agent `bbbbbb`.

**Emote wheel.** It arms in this harness because the sim is "connected". Focus
`.world-renderer` (`tabIndex` 0), dispatch `keydown` `{key:"e", code:"KeyE"}`
on it, and `div.world-emote-wheel[role="dialog"][aria-modal="true"][aria-label="Emotes"]`
opens with `.world-emote-choice` buttons **Read**, **Write**, **Search**,
**Greet** and **Sit** and the help line **Release E or click to select · Center
to cancel**. Move the real pointer over the option's `.world-emote-label`
(`agent-browser mouse move <x> <y>`; the choice reads `data-active="true"`)
while E is still "held", then dispatch `keyup` E on `window`: the wheel closes,
`__omWorld3D.characters()` shows `solo` with `emote: "read"` and
`animation.bookVisible`, and the next wheel lists a sixth option, **Stop**.
Escape closes an open wheel. Typing E into the composer does nothing, by design.
Two traps from 2026-11-22: in a fresh session a `keydown` sent before any
pointer move opened no wheel, so run `agent-browser mouse move 900 300` first;
and `agent-browser click` on a label followed by `keyup` selected nothing
(the choice's centre is covered by `.world-emote-center`), where the pointer
move and release did.

**Camera and look.** `button[aria-label="Follow player"]` toggles
`aria-pressed` (true → false on click); `button[aria-label="Enter fullscreen"]`
became **Exit fullscreen** in the headless lane on 2026-11-22 (it kept its
label on earlier nights). The **Character look** select (values
`0`–`4`) writes `characters()[solo].preset`; it is the harness's substitute for
the real **Your look** `role="group"` in `WorldView.tsx:833-844`.

**Not here:** the `.world-minimap`, the real **Your look** swatches, the
sidebar **Open World** row, mention warnings, and anything over a relay. Those
stay with the solo harness or the authenticated rig. `tools/openscape-preview/
check.ts` is the repo's own agent-browser driver for this harness and a good
template for its waits.

### Occupancy on the sidebar row (added 2026-11-09)

The Open World sidebar row shows a walker count from `session.worldPresenceFor`
(`Sidebar.tsx:4594-4625`). Neither shell fixture stubs it, and only `/rooms/`
mounts the row (`daemonFeatures` is false on `/chat/`). Seed it with an
`Object.prototype` stub beside the people stub:

```bash
cat > "$SCRATCH/fixture-world-stub.js" <<'JS'
Object.defineProperty(Object.prototype, "worldPresenceFor", { configurable: true, writable: true, enumerable: false,
  value: () => ({ count: 3, sample: [] }) });
JS
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=room&alerts=quiet')"
# -> [data-testid=world-presence-count] with aria-label "3 walking" and text "3"
```

The server's rail tile says it too (`Shell.tsx:3327-3332`), on both hosts: hovering
`[data-server-id=s1]` shows the tooltip "Thanefield Capital · 3 walking", and just
the server's name when nobody is walking (`n1217-rail-tooltip-and-peek`,
2026-12-17; seed `__om.worldPresenceFor` through the shim).

### The world composer's `@` list (added 2026-12-16)

Mount `world/WorldChatPane.tsx` with `{spaceName, entries:[], history:"ready",
draft, mentions, onDraft, onSend}`, where `onDraft` re-renders with the new
draft and `mentions` holds `members`, `roles`, `selfHandle`, `memberHandles`,
`effectiveActions` and `roleRefs`. Both hosts (`n1216-world-mention-picker`; the
pane's stylesheet loads lazily, so the mount is unstyled): `@no` lists "Nova
Reyes nova" with no role, Enter leaves `hi @nova ` and sends nothing, `@zz`
reads "No matching members or agents.", `@everyone` shows the mass-mention
line, and a user link to someone outside the channel holds the send behind
**Send anyway** and **Back**.

**Product gap.** `ChatSession.sendToTargetDurably(…, "plain-text")`, the call
the world pane makes, posts `hi @nova ` as typed, and that text does not match
`mentions:@nova` while `om://user/<id>` does (`n1216-world-mention-wire`, both
hosts). Since `ca24a4b2` only the link mentions someone, so picking a person
here notifies nobody. The channel composer converts such a pick; the world pane
does not.

## Gotchas

- **"The 3D town could not load" on the first open of a fresh lane is the dev
  server, not the app.** Vite bundles Three.js on first use and swaps it while the
  page loads, so two copies meet and the world gives up (the lane log says
  "optimized dependencies changed. reloading", then "Multiple instances of
  Three.js"). Open the page again before you call it a fault. Seen 2026-12-29:
  the first open on each of two lanes failed, the next seven were ready in about
  2 seconds.
- **The solo harness has no transport.** It comes up reading *"world offline,
  retrying"*, *"Chat: reconnecting"* and *"No #world channel"*. That is the harness,
  not a regression — it proves rendering, layout, and the bound-channel empty
  state, and nothing about movement sync, presence, or the wire. Anything about
  two occupants seeing each other needs a real relay.
- The solo route has a stub world endpoint, so it exercises offline/retry.
  The distinct no-daemon-URL refusal hides the canvas and requires a connected
  daemon; do not infer it from the offline banner.
- **Emotes and nameplates need the preview harness.** In the solo harness
  the wheel never arms and no nameplate renders; in `tools/openscape-preview/`
  both work (section above). The rest of this bullet describes the solo
  harness.
- **Emotes are unreachable here, twice over.** The wheel offers Read, Write,
  Search, Greet, Sit and Stop, and opens by **holding `E`** (a menu named "Emotes";
  releasing picks the highlighted one — `WorldEmoteWheel.tsx`). The wheel only
  arms when `status.state === "connected"` and the player is human
  (`WorldView.tsx`), and the solo harness is always offline, so it never
  opens. Even on a connected rig, `agent-browser` has no hold-a-key command —
  `press` is down-and-up — so drive it with a dispatched `keydown` carrying
  `code: "KeyE"`, and do not read a closed wheel off a synthetic event as a
  broken feature.
- **Two canvases, not one.** Assert `>= 1` or exactly 2; a `querySelector`
  written as if there were a single canvas will still pass while testing the
  wrong layer.
- **The world's real source root is `packages/chat-ui/src/world/`.** Both
  `src/world/WorldView.tsx` and `apps/cloud/src/world/WorldView.tsx` are
  one-line re-export shims, so `#946`'s stat showing a dozen `apps/cloud/src/
  world/*` files changed by one line each is the shims being written, not the
  feature. Read the 934-line `packages/chat-ui/src/world/WorldView.tsx`.
- The sidebar row is a `treeitem` inside its own `tree` named "Open World", not
  a button and not part of the `DESK` tree. `find role button` will not match
  it, and in the shell fixture matching it buys you nothing anyway.
- This file is the exception to the map's "three fixture entry points" table.
  If you are verifying a change that touches both the world and ordinary chat,
  you need two harnesses and two sets of frames.

### Verification record

**Last verified:** 2026-12-29 (nightly maintenance). **Product commit:** `d311d7da` (GitLab origin/main; rooms-client 0.131.0, built from its release commit; seven commits past the previous record). **Scope:** New: the first open on a fresh lane can fail because of the dev server. The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-28 apart from random values, dates, timing and the changes this guide now describes. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261229/r1/`.

**Previous record:** 2026-12-28 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-27 apart from random values, dates and timing. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261228/r1/`.

**Previous record:** 2026-12-27 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-26 apart from random values, dates and timing. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261227/r1/`.

**Previous record:** 2026-12-26 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-25 apart from random values, dates and timing. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261226/r1/`.

**Previous record:** 2026-12-25 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; three commits past `3e0ac28e`). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-24 apart from random values, timing and the differences named in the README pass note. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261225/r1/`.

**Previous record:** 2026-12-24 (nightly maintenance). **Product commit:** `3e0ac28e` (GitLab origin/main; rooms-client 0.127.0; one Helm commit past `24f28b9b`). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195, run-owned lanes), because the Aside CLI could not connect to its local daemon: 835 block runs, every block of this guide included. Against 2026-12-23 no step failed; the nine readings that differed are random stand-in values, sampled panel-exit frames and other timings. Two blocks that first misread while three streams ran together matched when re-run alone. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261224/r1/`.

**Previous record:** 2026-12-23 (nightly maintenance). **Product commit:** `24f28b9b` (GitLab origin/main; rooms-client 0.127.0; 11 commits past `6abe757d`). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 to 18193, `/chat/` 18194 and 18195, openscape 18196, run-owned lanes), because the Aside CLI could not reach its local daemon: 786 block runs, every block of this guide included. Against 2026-12-21 and 2026-12-22 no step failed for a product reason; blocks whose readings differed under load, or that the Chat Wrapped banner covered, matched when re-run alone without the banner, or differed only in random ids, sampled exit frames and timings. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261223/r1/`.

**Previous record:** 2026-12-21 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-20 pass). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes), because `aside guide` reported a newer CLI, which only the operator updates: 732 block runs, every block of this guide included. Against 2026-12-20 no step failed for a product reason; blocks whose readings differed under load matched when re-run alone. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261221/r1/`.

**Previous record:** 2026-12-20 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-19 pass). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes), because `aside guide` reported a newer CLI, which only the operator updates: 720 block runs, every block of this guide included. Against 2026-12-19 no step failed for a product reason. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261220/r1/`.

**Previous record:** 2026-12-19 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-18 pass). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes), because Aside could not inspect its windows all night: 706 block runs, every block of this guide included. Blocks whose page did not boot under load were re-run alone. Against 2026-12-18 and 2026-12-17 no step newly failed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261219/r1/`.

**Previous record:** 2026-12-18 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-17 pass). **Scope:** The full scripted re-drive, driven in Aside for the first time (`aside repl` through the step translator `vomc-tools/aside/aside-run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes, storage cleared per block). Every block ran, including those of this guide; the 13 blocks that need a network route or a file upload ran on agent-browser. Against 2026-12-17 no step newly failed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261218/r1/`.

**Previous record:** 2026-12-17 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; one commit past `3d43e5a7`, which adds `/compact`). **Scope:** New: the rail tile's walker tooltip, and names in world chat with the pane mounted, both hosts. Also the full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186, `/chat/` 18187, openscape 18188, run-owned lanes): all 546 block runs finished, including every block that belongs to this guide, with no new failing step against 2026-12-16. **Limitations:** the new proofs use stub sessions, stores and fetch answers, so they cover what the app shows and sends, not the wire. The others are unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261217/r1/`.

**Previous record:** 2026-12-16 (nightly maintenance). **Product commit:** `3d43e5a7` (GitLab origin/main; rooms-client 0.127.0; one commit past `fc7e2301`, a Docker base-image digest with no source change). **Scope:** New: the world composer's `@` list, its warnings and what a pick sends, mounted on both hosts; the old "plain text only" bullet is corrected. Also the full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186, `/chat/` 18187, openscape 18188, run-owned lanes): all 459 block runs finished, including every block of this guide, and matched the 2026-12-15 logs step by step apart from last night's load failures, random stand-in values and sampled panel states. **Limitations:** The pane inside a running world. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261216/r1/`.

**Previous record:** 2026-12-15 (nightly maintenance). **Product commit:** `fc7e2301` (GitLab origin/main; rooms-client 0.127.0; three commits past `5549214b`: the server-emoji who-reacted card heading (`d89aa5a2`, `82f04a65`) and whole-role picks in Create Topic (`fc7e2301`)). **Scope:** The full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187, openscape 18188, run-owned lanes). The machine ran at load 15–53, so pages that stayed unbooted were re-run alone (four passes, the later ones waiting for boot) until all 446 block runs had finished on this tree, including every block of this guide. Compared step by step with the 2026-12-14 logs: the same 25 known steps failed; the remaining differences were random stand-in values, sampled sheet and panel states, load races that matched when re-run alone, and the delta changes recorded in the README pass note. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261215/r1/`.

**Previous record:** 2026-12-14 (nightly maintenance). **Product commit:** `5549214b` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-13 pass). **Scope:** The full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18189 in two streams, `/chat/` 18190, openscape 18191, run-owned lanes). All 446 block runs finished, so every block of this guide ran tonight, including the per-night sub-feature blocks that the 2026-12-13 pass did not reach. Each step was compared with the 2026-12-11 logs, and the `n1212` blocks with the 2026-12-13 logs: 3146 steps identical, 531 numbers only, and nine other differences. Those were random custom-emoji stand-in code points and a UUID, three sampled sheet and panel-exit states, and two load races (`sealed-copy-approve` step 09 and `nav-core` step 45) that matched when re-run alone. The same 25 known steps failed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261214/r1/`.

**Previous record:** 2026-12-13 (nightly maintenance). **Product commit:** `5549214b` (GitLab origin/main; rooms-client 0.127.0; one commit past `d1f4be88`: dompurify 3.4.17 → 3.5.0, no source change). **Scope:** A time-boxed scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18189 in two streams, `/chat/` 18190, run-owned lanes), compared step by step with the 2026-12-11 logs. This guide's own blocks all ran. Over the 274 blocks that finished (440 ran on 2026-12-11), 1997 steps were identical and 338 differed only in numbers. The 20 other differences, in six blocks, came from pages that had not booted under load or from sampled panel-exit animation states. Re-running those six blocks alone matched 2026-12-11 apart from the samples. Every other failing step is a known one. **Limitations:** unchanged from the previous record. The older per-night sub-feature blocks that did not finish tonight keep their 2026-12-11 proof. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261213/r1/`.

**Previous record:** 2026-12-11 (nightly maintenance). **Product commit:** `d1f4be88` (GitLab origin/main; rooms-client 0.127.0; three commits past `00128c25`: who may create, move and delete roles (`05bc9354`), the pair scripts signing in through `/auth-v2` (`d1f4be88`), and a CI switch). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), then the `n1207`, `n1208`, `n1209`, `n1210`, motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-10 logs: apart from ids, sampled animation states and the random stand-in characters of custom emojis, nothing changed (streams 3011 steps identical, 16 numbers only, the same 24 known failing steps). **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261211/r1/`.

**Previous record:** 2026-12-10 (nightly maintenance). **Product commit:** `00128c25` (GitLab origin/main; rooms-client 0.127.0; three commits past `57781089`: the composer's cross-tab draft lease and ZKP-only password sign-in). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), then the `n1207`, `n1208`, `n1209`, motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-09 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261210/r1/`.

**Previous record:** 2026-12-09 (nightly maintenance). **Product commit:** `57781089` (GitLab origin/main; rooms-client 0.127.0; six commits past `86a37374`). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-08 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261209/r1/`.

**Previous record:** 2026-12-08 (nightly maintenance). **Product commit:** `86a37374` (GitLab origin/main; rooms-client 0.127.0). Its tree equals `d7dab2cd`, because `86a37374` reverts the 2026-12-07 redesign and its follow-ups. **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-07 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261208/r1/`.

**Previous record:** 2026-12-07 (nightly maintenance). **Product commit:** `d7dab2cd` (GitLab origin/main; rooms-client 0.127.0; unchanged since the 2026-12-05 pass). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-06 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261207/r1/`.

**Previous record:** 2026-12-06 (nightly maintenance). **Product commit:** `d7dab2cd` (GitLab origin/main; rooms-client 0.127.0; unchanged since the 2026-12-05 pass). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-05 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261206/r1/`.

**Previous record:** 2026-12-05 (nightly maintenance). **Product commit:** `d7dab2cd` (GitLab origin/main; rooms-client 0.127.0; six commits past `5cf93422`: `/resolve`, resolve-prompt and Add People focus from the topic menu, and badge posting with the auto-send switch removed). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-04 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261205/r1/`.

**Previous record:** 2026-12-04 (nightly maintenance). **Product commit:** `5cf93422` (GitLab origin/main; rooms-client 0.127.0; two commits past `811bbe49`: the category Notification Settings flyout and Create Topic opening from every entrance). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-03 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261204/r1/`.

**Previous record:** 2026-12-03 (nightly maintenance). **Product commit:** `811bbe49` (GitLab origin/main; rooms-client 0.127.0; one commit past `f72bacbc`: the watch Send switch). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-02 logs: apart from timing samples, ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261203/r1/`.

**Previous record:** 2026-12-02 (nightly maintenance). **Product commit:** `f72bacbc` (GitLab origin/main; 34 commits past `84f91cfb`: the channel topic in the header replacing alert Notes, custom emoji pictures, origin card, drawing in the box, compress and convert, Manage Emojis, DM message links, the stale lazy-surface copy). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-12-01 logs: apart from timing samples, ids and numbers, and steps known to flip on both trees, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261202/r1/`.

**Previous record:** 2026-12-01 (nightly maintenance). **Product commit:** `84f91cfb` (GitLab origin/main; 13 commits past `49bc8c00`: custom server emojis, alert header Notes in both header kinds, the topic list's Resolved view, the Board article card). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-30 logs: apart from timing samples, date drift and flaky steps that also flip on a `49bc8c00` baseline, no step that passed then fails now. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261201/r1/`.

**Previous record:** 2026-11-30 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; no commits past the 2026-11-29 pass). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-29 logs at the same tree: apart from timing samples and date drift, no step that passed then fails now. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261130/r1/`.

**Previous record:** 2026-11-29 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; no commits past the 2026-11-28 pass). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-28 logs at the same tree: apart from timing samples, date drift and last night's fixed steps, every step gave the same result. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261129/r1/`.

**Previous record:** 2026-11-28 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; 12 commits past `5acbd605`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, with the `notesForRoom` init script on every session. Every step was compared mechanically with the 2026-11-27 logs at `5acbd605`; apart from timing, dates and the blocks that crashed then on the `notesForRoom` fixture bug, every step gave the same result, so no regression came from the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261128/r1/`.

**Previous record:** 2026-11-27 (nightly maintenance). **Product commit:** `5acbd605` (GitLab origin/main; rooms-client 0.125.0; 27 commits past `0f3fd22c`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, with a `notesForRoom` init script on every session (see alerts.md, Gotchas). Every block a judge flagged was re-run alone on this tree and on a baseline worktree at `0f3fd22c` (18189/18190); the results matched, so no regression came from the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261127/r1/`.

**Previous record:** 2026-11-26 (nightly maintenance). **Product commit:** `0f3fd22c` (GitLab origin/main; rooms-client 0.125.0; 7 commits past `557ee9ed`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time; two read-only judges compared every result with its expectation and each flagged block was re-run alone. This guide's source did not change in the delta. **Limitations:** the openscape resize and emote steps are step faults; the headless browser refuses fullscreen. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261126/r1/`.

**Previous record:** 2026-11-25 (nightly maintenance). **Product commit:** `557ee9ed` (GitLab origin/main; rooms-client 0.125.0; 11 commits past `9c697d6e`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time; every failing step was re-run alone and compared with this guide. This guide's source did not change in the delta. **Limitations:** the openscape lane was first started from the wrong directory (activity harness unreachable); restarted with `--config` and both openscape blocks re-run alone; the chat-pane resize handle and the emote wheel need focus and a real mouse move (step faults). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261125/r1/`.

**Previous record:** 2026-11-24 (nightly maintenance). **Product commit:** `9c697d6e` (GitLab origin/main; rooms-client 0.125.0; 22 commits past `4b6f42b4`). **Scope:** the scripted core-path re-drive of this guide's recipes (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world); every failed or disagreeing step was re-run alone. This guide's source did not change in the delta. Headless fullscreen and the resize handle behaved as the guide says. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261124/r1/`.

**Previous record:** 2026-11-22 (nightly maintenance). **Product commit:** `4b6f42b4` (GitLab origin/main; rooms-client 0.124.0; one commit past `84e88e56`). **Scope:** `/rooms/` (18186) solo harness in a fresh visible session: ready, two canvases, the offline and no-channel text, five looks, the minimap, **Follow player**, **Enter fullscreen** → **Exit fullscreen**, **Hide** / **Open chat**; the sidebar's **3 walking** through the world stub; the chat pane font slider in Appearance. Openscape preview (18188): 32 characters and nameplates, a send with **Confirm locally**, **Earlier messages** (24 rows), **Retry** and **Discard**, 80 channels and a channel switch, the read-only and missing states, the resize handle once focus is in the pane (420 × 212, **Home** clearing it), the emote wheel with a pointer-highlighted **Read** selected on release and **Stop** offered after, the look select, and the activity page's scenario select. **Limitations:** presence between two people, movement and a connected world need a relay. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261122/r1/`.

**Previous record:** 2026-11-13 (nightly maintenance). **Product commit:** `504b08d5` (GitLab origin/main; rooms-client 0.117.0; 32 commits past `eae9681d`). **Scope:** `tools/openscape-preview/index.html?worldprobe=1` on 18172 (`__omWorld3D.characters()` 32, **Agent activity**) and `mocks/world-solo/index.html?worldprobe=1` on `/rooms/` 18170 (`data-world-ready` true, two canvases), each in a fresh session. **Limitations:** no multiplayer or transport. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261113/r1/` (frames 41-42).

**Previous record:** 2026-11-09 (scheduled maintenance). **Product commit:** `16da8ecf` (GitLab origin/main; one CI-only commit past `82390825`). `/rooms/` (18141) `mocks/world-solo/index.html?worldprobe=1`: two canvases, `__omWorld3D` present, "world offline, retrying" and "No #world channel"; the shell sidebar's **3 walking** count with the `worldPresenceFor` stub. **Limitations:** the openscape preview and the rail tooltip were not re-driven; the authenticated world not driven. Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261109/r1/`.

**Previous record:** 2026-11-09 (nightly maintenance). **Product commit:** `82390825` (GitLab origin/main; rooms-client 0.114.0; 49 commits past `08fe407b`). **Scope:** `/rooms/` (18183) `mocks/world-solo/index.html?worldprobe=1`: two canvases, "world offline, retrying" and "No #world channel"; `tools/openscape-preview/` (18185, under `/rooms/`): `__omWorld3D.characters()` 32 and **Message #world**; `activity.html` (**Agent activity**, the **Scenario** and **Camera** selects). **Limitations:** the authenticated world not driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261109/r1/`.

**Previous record:** 2026-11-08 (nightly maintenance). **Product commit:** `08fe407b` (GitLab origin/main; rooms-client 0.112.0; unchanged since the 2026-11-07 pass). **Scope:** `/rooms/` (18183) `mocks/world-solo/index.html?worldprobe=1`: two canvases, "world offline, retrying" and "No #world channel"; `tools/openscape-preview/` (18185, under `/rooms/`): `__omWorld3D.characters()` 32 and **Message #world**, and `activity.html` (**Agent activity**, the **Scenario** and **Camera** selects). **Limitations:** the authenticated world. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261108/r1/`.

**Previous record:** 2026-11-07 (nightly maintenance). **Product commit:** `08fe407b` (GitLab origin/main; rooms-client 0.112.0; 89 commits past `ea399e62`). **Scope:** `/rooms/` (18180) `mocks/world-solo/index.html?worldprobe=1`: two canvases, "world offline, retrying" and "No #world channel"; `tools/openscape-preview/` (18182, under `/rooms/`): `__omWorld3D` with 32 characters and **Message #world**, and `activity.html` (**Agent activity**, the Scenario select with Quick read / write / search). **Limitations:** no emote, camera or delivery drive this pass. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261107/r1/`.

**Previous record:** 2026-11-06 (nightly maintenance). **Product commit:** `ea399e62` (GitLab origin/main; rooms-client 0.111.0; 74 commits past `873a57ce`). **Scope:** `/rooms/` (18180) `mocks/world-solo/index.html?worldprobe=1`: two canvases, "world offline, retrying" and "No #world channel"; `tools/openscape-preview/` (18182): `__omWorld3D` present, the log and **Message #world**, and `activity.html` (**Agent activity**, Quick read / write / search). **Limitations:** no emote, camera or delivery drive this pass. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261106/r1/`.

**Previous record:** 2026-11-05 (nightly maintenance). **Product commit:** `873a57ce` (GitLab origin/main; rooms-client 0.109.1; 17 commits past `ce14d4ba`). **Scope:** `/rooms/` (18170) `mocks/world-solo/index.html?worldprobe=1` in a fresh visible session: `data-world-ready`, two canvases. `tools/openscape-preview/` (18172) mounts one canvas with the Town_Visitor, Rowan, Mira and Ash nameplates. **Limitations:** HUD, emotes and camera not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261105/r1/` (`40`, `41`).

**Previous record:** 2026-11-04 (nightly maintenance). **Product commit:** `ce14d4ba` (GitLab origin/main; rooms-client 0.109.1; 16 commits past `ba4389e7`). **Scope:** `/rooms/` (18160) `mocks/world-solo/index.html?worldprobe=1` in a fresh session: `data-world-ready="true"`, two canvases; `tools/openscape-preview/` (18162) mounts its canvas and chat pane. **Limitations:** emotes, nameplates, camera and the chat pane controls were not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261104/r1/` (`world-01`, `scape-01`).

**Previous record:** 2026-11-03 (nightly maintenance). **Product commit:** `ba4389e7` (GitLab origin/main; rooms-client 0.108.0; one CI-only commit past `3f8f24bc`). **Scope:** `mocks/world-solo/index.html?worldprobe=1` on `/rooms/` (18143): two canvases, `data-world-ready="true"`, **No #world channel** with **Hide** → **Open chat**, **Follow player** / **Enter fullscreen**, five looks. `tools/openscape-preview/` (18145): **#world conversation** **History loaded**; the `error`, `offline`, `missing` and `readonly` states; for `empty`, the log reads **No messages yet.** while the status stays **History loaded**; a local send shows **Awaiting confirmation** and **Confirm locally** clears it; **Hide** collapses. **Limitations:** the emote wheel, nameplates and camera were not re-driven; their 2026-11-01 records stand. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261103/r1/` (`world-*`).

**Previous record:** 2026-11-02 (nightly maintenance). **Product commit:** `3f8f24bc` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18137) `mocks/world-solo/index.html?worldprobe=1` in a fresh browser session: `data-world-ready="true"`, **Resize the channel list** at 96 / max 238, **Hide** → `is-collapsed` with no `role=log`, **Open chat** restores it; `tools/openscape-preview/` on its own lane (18139): ready, `characters().length` 32, 32 nameplates (`human`, `agent`), **Preview titles** → **Blacksmith** under Rowan and **Echelon IX** under agent bbbbbb, a send → **Awaiting confirmation** → **Confirm locally** → `data-delivery="confirmed"` with the solo speech bubble, **Earlier messages** 6 → 24, **Preview state** `channels` → 80 channel buttons → **#channel-2** renames the section and composer, the **Emotes** wheel (Read, Write, Search, Greet, Sit) on a held E. **Limitations:** a page that is not the browser's most recently created one reports `document.hidden` and never reaches `data-world-ready` (the first attempt tonight, in a session that had changed viewport); the **Read** choice closed the wheel but its status line was not captured; camera and look were not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261102/r1/`.

**Previous record:** 2026-11-01 (nightly maintenance). **Product commit:** `936f5b64` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `tools/openscape-preview/` on its own Vite lane (18139, `--host 127.0.0.1 --port 18139 --strictPort`): the `/` → `/rooms/tools/openscape-preview/index.html` redirect, `data-world-ready="true"` with 32 `characters()`; the chat pane end to end (send → **Awaiting confirmation** → **Confirm locally** → confirmed with a `.world-speech` bubble; **Earlier messages** 5 → 24; **Hide** ↔ **Open chat**; keyboard resize to 420×212 with `om.chat.world.paneSize` and **Home** reset; the **Resize the channel list** separator 96 in 76–238); **Preview state** `channels` (80 channels; **#channel-2** retargets the nav, section, log and composer), `delivery` (**Retry** → retrying, **Discard** removes), `offline`, `readonly` (disabled textarea), `empty`, `error`, `loading` and `missing` status lines; 32 nameplates with agent markers and **Preview titles** (**Blacksmith**, **Echelon IX**); the emote wheel (**Emotes** dialog, five options, **Read** selected → `emote: "read"`, **Stop** on the next open); **Follow player** toggled; **Character look** preset 0 → 2. Solo harness `mocks/world-solo/index.html?worldprobe=1` load-smoked under the `/rooms/` base on the wrapper lane (18137). **Limitations:** the minimap, the real **Your look** group, movement sync, mention warnings, the sidebar row and anything over a relay; the solo harness was not re-driven beyond the smoke. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261101/r1/` (`world-01` to `world-11`).

**Previous record:** 2026-10-31 (nightly maintenance). **Product commit:** `936f5b64` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18135) `mocks/world-solo/index.html?worldprobe=1` (under the `/rooms/` base): 2 canvases, `.world-status` **world offline, retrying**, `.world-chat-connection` **Chat: reconnecting**, **No #world channel**, `[data-world-channel-resize]`, `.world-minimap`, five `.world-look` swatches, **Follow player**, **Enter fullscreen** (label unchanged after the click) and **Hide** → **Open chat**. **Limitations:** Movement, occupants, nameplates, the emote wheel, relay and transport, and the `tools/openscape-preview/` HUD harness (not driven). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261031/r1/`.

**Previous record:** 2026-10-30 (scheduled maintenance). **Product commit:** `47cb13bf` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` `mocks/world-solo/index.html?worldprobe=1`: two canvases, `.world-status` "world offline, retrying", "Chat: reconnecting", "No #world channel", `[data-world-channel-resize]`, **Follow player**, **Enter fullscreen** and **Hide**. **Limitations:** Movement, occupants, relay. Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261030/r1/` (frame 41).

**Previous record:** 2026-10-29 (nightly maintenance). **Product commit:** `cdfb1b0f` (origin/main; rooms-client 0.108.0). **Scope:** `mocks/world-solo/index.html?worldprobe=1` on the wrapper lane showed 2 canvases and "world offline, retrying". **Limitations:** Movement, occupants and relay. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261029/r1/` (frames 10, 40).

**Previous record:** 2026-10-28 (nightly maintenance). **Product commit:** `2dd7aad1` (origin/main). **Scope:** `mocks/world-solo/index.html?worldprobe=1` on the wrapper lane showed 2 canvases and "world offline, retrying". **Limitations:** **Hide** / **Open chat**, follow player, fullscreen, movement, occupants, emotes, relay and the width drag were not driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261028/r1/` (frame 30).

**Previous record:** 2026-10-27. **Product commit:** `6c15b0fb286e9dc1b6cb130c9c97cd7e0afa9254` (origin/main). **Scope:** `mocks/world-solo/index.html?worldprobe=1` on the wrapper lane showed 2 canvases and "world offline, retrying". **Limitations:** **Hide** / **Open chat**, follow player, fullscreen, movement, occupants, emotes, relay and the width drag were not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261027/r01/` (frame 31). Previous record: 2026-10-26 at `5820fbea`.
