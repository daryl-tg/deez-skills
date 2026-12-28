# Profiles

Opening a person's profile from a DM or a name, and reading what the drawer
says about them.

## Sub-features

- **Profile drawer** (`packages/chat-ui/src/components/ProfilePanel.tsx`): a
  right-panel drawer with **Close profile** (`:325`, `:342`, `:430`), the avatar,
  the display name and handle, **Copy username** (`:452`), and the action
  buttons **Message** (`:477`), **Mention** (`:486`), **Follow** / **Following**
  / **Requested** (`:505`) and **Cancel request** (`:511`); on your own profile,
  **Edit profile** (`:464`).
- **Profile sections** tablist (`:544`): **Info** (selected by default),
  **Media** and **Links**. The To-dos tab went with the legacy board
  (`05df35a7`); driven 2026-11-15 on `/rooms/`, the tablist holds exactly three
  tabs.
- **Info** content: About, **Roles** when the person holds any
  (`ProfilePanel.tsx:692`), Mutual servers with a count and chips, Member since,
  Connections (follower count), and at its foot **Report user** (`:791`, only
  when the person has a DM conversation with you) and **Block user** /
  **Unblock user** (`:803`). The `?profile=1` seed has no DM conversation id,
  so it shows **Block user** without **Report user**.
- The DM header's identity button (`A Online ana`) opens the same drawer.
- The floating identity card (`?card=1`, `shell-fixture.tsx:3755`): a `dialog`
  named **Profile for ana** (`.profile-popover`) with the avatar, name, the
  about line, ROLES (traders), `2 mutual servers · 128 followers` and the
  buttons **View ana (ops)'s full profile**, **Message**, **Mention**,
  **Follow**, **Block ana** and **Send to ana**. Driven 2026-10-31 on
  `/rooms/` (`?view=dm&dm=ana&alerts=quiet&card=1`). A person whose handle is
  unknown gets none of **Message**, **Mention** and **Send to**
  (`ProfilePopover.tsx:884-909`; driven 2026-12-29, `n1229f-profile-no-handle`).
  Someone who is away has their note on the card: [away-notes.md](away-notes.md). The name popover
  (`ProfilePopover.tsx`) is source-only.
- **Working on**, an agent's live status in its card (`513bc114`, `23a7fb3d`,
  `AgentProfileCard.tsx:271`). It is a `region` **Working on**, with a counts
  line such as "1 working · 1 waiting", one `li[data-state]` per item, a state
  dot (`role=img` named by the state), the title, room chip, step and age, and
  an **Open <title>** link for https links. A note line reads "Paused for the
  deploy window · 4m", or "No recent activity". It appears only once the relay
  answers `agent_status` (`ProfilePopover.tsx`), and opened from an agent's
  message it shows only that agent. The live subscription is **live
  verification pending**: `?card=1` is the human `ana`, and no shell fixture
  stubs `observeAgentStatus`. The gallery renders the card itself; see
  Driving it.
- **Admin actions from the user menu** (`UserContextMenu.tsx`). A server
  owner sees **Promote to Admin** (or **Demote to Member**, `:502`) and
  **Kick from Server** (`:550`) on another member. A promote toasts "<name>
  is now admin" (`:506`). A kick asks first: a dialog **Kick <name>**, "They
  will be removed from every channel in this server. They can rejoin with a
  new invite.", **Cancel** and **Kick** (`:554`); then it toasts "<name> was
  kicked" (`:560`). Driven 2026-11-29 on both hosts.
- **Report a person** (`openDmReportDialog`, `lib/session.ts:11631-11681`).
  Doors: **Report user** in the profile drawer (`ProfilePanel.tsx:784-791`),
  **Report** in the user menu (`UserContextMenu.tsx:370-374`), and **Report**
  on a DM message-request banner (`ChatPane.tsx:5505-5510`). The drawer and
  the menu need the DM conversation id; the banner needs the peer's user id.
  The dialog is **Report @<handle>**, "Tell us what
  happened.", radios **Harassment** (checked), **Spam or scam** and
  **Other**, a "Details (optional)" box, the checkbox **Also block
  @<handle>** (ticked), **Cancel** and **Report**. Submitting reports the
  conversation, blocks the person when the box is ticked, and toasts "Report
  submitted" (or "Report failed", "Report submitted; block failed"). Driven
  2026-11-29 on `/rooms/` through the drawer and the request banner.

## How to get to it (user POV)

In a DM, click the person's name at the top of the conversation. The profile
slides in on the right. Switch between Info, Media and Links, then close it
with the × button.

On a member's name menu, a server owner can promote them to admin or kick
them from the server; the kick asks first. From a person's profile, or the
banner on a message request, **Report** asks what happened and offers to
block them too.

## Driving it with control-om-chat

```bash
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=dm&dm=ana&alerts=quiet&profile=1')"
agent-browser find role tab click --name "Media" --exact      # aria-selected moves; hash stays #/dm/ana
agent-browser find role button click --name "Close profile"   # the tablist unmounts
```

Without stubs, the agent **Working on** card renders only in the component gallery, in its
"Agent-native" section (`KitchenSink.tsx`). It works on both hosts and mounts
about 4 s after load:

```bash
agent-browser open "$(control-om-chat url 'tools/visual/fixture.html')"
agent-browser eval '(()=>JSON.stringify([...document.querySelectorAll("[aria-label=\"Working on\"]")].map(s=>s.innerText.replace(/\n/g," / "))))()'
#   three regions on both hosts; text read on /rooms/ (2026-11-06, ea399e62):
#   "WORKING ON / 1 working · 1 waiting / Backfilling CME options / #cme-data / Day 3 of 10 / 4m / Open / …"
#   "WORKING ON / No recent activity"
#   "… 1 working · 1 waiting · 1 blocked …" (the redacted card: rooms read "a private room")
#   state dots img "working", "waiting", "blocked"; link "Open Backfilling CME options" (https)
```

**A live status (2026-12-17, both hosts, `n1217-agent-status`).** Open an agent's
card through the shim (`__om.openProfileCard`) with `agentStatusSupported`,
`agentStatusFor`, `agentStatusNow` and `observeAgentStatus` stubbed: the card
reads "1 working · 1 blocked", each item with its step and age, and an **Open**
link. When the status expires the card changes to "No recent activity" by itself.
The card starts watching the person when it opens. A relay sending real status was
not driven.

`?profile=1` seeds the drawer for ana (`shell-fixture.tsx:3762`, origin
`dm:ana`) and sets `rightPanel` to `profile` (`:3820`). Use it on the DM view;
the room view has no matching origin. The user path is the header button:
open `?view=dm&dm=ana&alerts=quiet` and click
`find role button --name "A Online ana"`. `Close profile` appears.

Assert the Info content through the drawer's text, e.g. walk up from
`[aria-label="Close profile"]` to the element holding the tablist and match
`Ops rotation, scanner duty, funding prints.`, `MUTUAL SERVERS · 2`,
`Jan 2025`, `128 followers` and `Block user`.

### Presence dots (added 2026-11-02)

`tools/visual/person-presence-fixture.html` is an ordinary fixture, not a
spec-only harness: it mounts one `[data-person-presence-fixture]` board with the
four `PresenceDot` specimens (`shared/ui/PresenceDot.tsx`, rendered by
`Avatar.tsx` and `HomeHub.tsx`), each labelled by its state: **Presence
unknown** (`data-presence-source="unknown"`, a hollow ring), **Offline**
(`leased`, dimmed), **Idle** and **Online on mobile** (`live`, the mobile
glyph). Read them with
`agent-browser eval '(()=>JSON.stringify([...document.querySelectorAll("[data-presence-source]")].map(d=>d.getAttribute("aria-label")+"/"+d.dataset.presenceSource)))()'`.
Driven 2026-11-02 on `/rooms/` (18137). Live presence transitions still need a
relay.

### Promote to Admin and Kick from Server (added 2026-11-29)

Either host, with the session-capture shim. The fixtures leave the role
reads to the inert stand-in, so the viewer is not an owner and the target
reads as blocked. Seed them, then open the menu by assigning `userMenu`:

```bash
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=room&alerts=quiet')"
agent-browser eval '(()=>{const o=window.__om;window.__toasts=[];window.__calls=[];
  const t0=o.toast;o.toast=(...a)=>{window.__toasts.push(a);return t0&&t0.apply(o,a)};
  o.cachedSpaceRole=()=>"owner";o.spaceRoleOf=()=>"member";o.resolvedRoomRoleFor=()=>"member";
  o.spaceActionAllowed=()=>true;o.isBlockedUser=()=>false;
  o.changeMemberRole=async(...a)=>{window.__calls.push(["role",...a])};
  o.removeMember=async(...a)=>{window.__calls.push(["kick",...a])};
  o.userMenu={userId:"u-ana",username:"ana",x:420,y:300,isAgent:false,spaceId:"s1"};
  o.version=Number(o.version)+1;o.closeConfirm();return 1})()'
#   [role=menuitem]: Profile, Message, Mention, Change Server Username, Invite to server, Roles,
#   Promote to Admin, Promote to Librarian, Mute in #ops, Channel Role, Kick from Channel,
#   Ban from Channel, Kick from Server, Follow, Block, Copy username
agent-browser find role menuitem click --name "Promote to Admin"
#   toast ["ana is now admin","success"]; __calls [["role","s1","u-ana","admin"]]
agent-browser find role menuitem click --name "Kick from Server"
#   alertdialog "Kick ana They will be removed from every channel in this server. They can rejoin
#   with a new invite."; buttons Cancel, Kick; no kick call yet
agent-browser find role button click --name "Kick" --exact
#   toast ["ana was kicked","success"]; __calls ends with ["kick","s1","u-ana"]; the dialog closes
```

The menu stays open behind the dialog: the fixtures leave `closeUserMenu`
inert. The step block is `n1129-admin-role-kick` in
`run-artifacts/vomc-tools/steps-n1129.txt`. Driven 2026-11-29 on `/rooms/`
(18186) and `/chat/` (18187) with the same results, frames
`03-kick-confirm-rooms.png` and `04-kick-confirm-chat.png`. The role change
and the kick are the stubs above, not the store's.

### Report a person (added 2026-11-29)

`/rooms/` only. The fixtures leave `openDmReportDialog` to the inert
stand-in, so a **Report** press builds no dialog. Point it at the product's
own `ChatSession.prototype.openDmReportDialog`, called on a small context
that routes its `confirmDialog` through the fixture's `openConfirm`, with the
relay calls stubbed. Then give the drawer a DM conversation id:

```bash
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=dm&dm=ana&profile=1&alerts=quiet')"
agent-browser eval '(async()=>{const o=window.__om;
  const {ChatSession}=await import("/rooms/packages/chat-ui/src/lib/session.ts");
  window.__toasts=[];window.__reports=[];window.__blocks=[];
  const ctx={confirmDialog:null,emit(){o.openConfirm(ctx.confirmDialog)},toast:(m,k)=>{window.__toasts.push([m,k])},
    reportDmConversation:async(id,input,opts)=>{window.__reports.push({id,input,sub:!!(opts&&opts.submissionId)});return {ok:true,reportId:"r1"}},
    blockUserById:async(u,n)=>{window.__blocks.push([u,n])},submitDmReport:ChatSession.prototype.submitDmReport};
  o.openDmReportDialog=(t)=>ChatSession.prototype.openDmReportDialog.call(ctx,t);
  o.profilePanel={userId:"u-ana",username:"ana",origin:"dm:ana",dmConversationId:"c1"};
  o.version=Number(o.version)+1;o.closeConfirm();return "ready"})()'
agent-browser find role button click --name "Report user"
#   alertdialog: "Report @ana", "Tell us what happened.", radios Harassment (checked), Spam or scam, Other;
#   "Details (optional)"; checkbox "Also block @ana" (checked); Cancel, Report
agent-browser find role button click --name "Report" --exact
#   __reports [{"id":"c1","input":{"reason":"harassment"},"sub":true}]; __blocks [["u-ana","ana"]];
#   the last toast is "Report submitted"
```

The message-request door: on `?view=dm&dm=ana&alerts=quiet`, install the
same context, then set `d=o.dmFor("ana")`, `d.request={requestedBy:"u-ana"}`,
`d.peerUserId="u-ana"` and `o.dmRequestPendingForMe=()=>true`, and repaint.
`[data-dm-request-banner]` shows **Accept**, **Ignore**, **Decline**,
**Report** and **Block**. Its **Report** (`button.dm-request-act.danger`,
the first of the two) opens the same **Report @ana** dialog.

The step blocks are `n1129-report-person` and
`n1129-report-message-request-door`. Driven 2026-11-29 on `/rooms/` (18186),
frame `07-report-dialog-rooms.png`. This drives the real dialog definition
and submit code; only the relay calls are stubs. On `/chat/` (2026-11-30) the
request door works too: import the session module from the cloud lane's own
URL, `/chat/@fs/<tree>/packages/chat-ui/src/lib/session.ts` (read it from
`performance.getEntriesByType("resource")`). The banner shows **Accept**,
**Ignore**, **Decline**, **Report** and **Block**, and **Report** opens
**Report @ana**. Not proved: the profile door on `/chat/` (no **Report user**
button appeared there), the user-menu door, the Friends-pane door, a submit from the
request banner, and the failure toasts.

The report dialog also carries a note, "Blocks @ana everywhere, removes your
connection, and closes your DM. They won't be told." If the report lands but
the block fails, the toast reads "Report submitted; block failed" with **Retry
block** (2026-12-16, `/rooms/`, `n1216-report-protip`, through
`ChatSession.prototype.openDmReportDialog`).

## Gotchas

- The sections have no `role="tabpanel"`. A query for the panel finds nothing,
  so read the drawer's text instead.
- The content is fixture seeding (`profileFor` at `shell-fixture.tsx:3690`). It
  proves layout and the tab and close mechanics, not that a real profile fetch
  works. Media was not asserted for content.
- **Links lists the links a person posted, and skips a URL written as code
  (driven 2026-11-22 on `/rooms/`).** The tab reads the open conversation's
  messages (`ProfilePanel.tsx:50-58`, `:617`). With the session-capture shim,
  append a post by `u-ana` to `#ops` on `?view=room&alerts=quiet&profile=1`
  whose text is ``see https://example.com/live and `https://example.com/in-span` ``
  followed by a fenced block holding `https://example.com/in-fence`, then
  press **Links**: `[data-testid=profile-links]` lists one row, title
  `example.com` and `.profile-share-sub` `https://example.com/live`. The two
  coded URLs are not listed. `/chat/` cannot open the drawer.
- Blocking is not exercised: the fixture does not persist it, and the Blocked
  tab under Connections crashes (see
  [direct-messages-and-home.md](direct-messages-and-home.md)).
- **An agent's name is its owner's, with the persona beside it** (`DisplayName.tsx:78-194`, since `52a968b3`; this replaced the persona-handle-only rule of `01bf4481`). An agent row reads `<owner name> · <persona>`, for example "Daryl Boon · researcher" (`:157-161`; `test/ui/display-name-degraded.test.tsx:122`). With no picked persona it reads the owner's name alone. A degraded handle, the auto-wired badge's stock name `openmarket-chat` (`lib/wired-agent.ts:6`) and a name equal to the owner's name or account do not count as personas. If the owner has not loaded, the old handle-based name stays. Owner nicknames never relabel an agent, and the hover title keeps the handle. The shell fixture seeds one agent post, `#ops` seq 191 (`userId` `u-bot-4c81aa`, degraded handle `om-4c81aa`, `isAgent: true`; `tools/visual/shell-fixture.tsx:1217-1229`). It renders **om-mod-bot started a topic** with no ` · ` suffix on both hosts. No fixture seeds an agent with a picked persona, so the `Owner · persona` form is unit-test only.
- **`profile=1` is a `/rooms/` seed only.** The `/chat/` shell fixture never
  reads `profile`, so `?view=dm&dm=ana&profile=1` there opens the DM with no
  drawer (measured 2026-10-29). The DM header button **ana Online ana** does not open it there either
  (2026-10-31): the cloud fixture sets `profilePanel: null` and stubs no
  `openProfilePanel` (`apps/cloud/tools/visual/shell-fixture.tsx:1638`). Prove
  the drawer on `/rooms/`.

### Verification record

**Last verified:** 2026-12-29 (nightly maintenance). **Product commit:** `d311d7da` (GitLab origin/main; rooms-client 0.131.0, built from its release commit; seven commits past the previous record). **Scope:** New: a profile without a handle (`n1229f-profile-no-handle`, both hosts). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-28 apart from random values, dates, timing and the changes this guide now describes. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261229/r1/`.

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

**Previous record:** 2026-12-17 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; one commit past `3d43e5a7`, which adds `/compact`). **Scope:** New: a live agent status in the card, and its expiry, both hosts. Also the full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186, `/chat/` 18187, openscape 18188, run-owned lanes): all 546 block runs finished, including every block that belongs to this guide, with no new failing step against 2026-12-16. **Limitations:** the new proofs use stub sessions, stores and fetch answers, so they cover what the app shows and sends, not the wire. The others are unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261217/r1/`.

**Previous record:** 2026-12-16 (nightly maintenance). **Product commit:** `3d43e5a7` (GitLab origin/main; rooms-client 0.127.0; one commit past `fc7e2301`, a Docker base-image digest with no source change). **Scope:** New: the report note and **Retry block** (`/rooms/`); the **Roles** group is added from source. Also the full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186, `/chat/` 18187, openscape 18188, run-owned lanes): all 459 block runs finished, including every block of this guide, and matched the 2026-12-15 logs step by step apart from last night's load failures, random stand-in values and sampled panel states. **Limitations:** A real report. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261216/r1/`.

**Previous record:** 2026-12-15 (nightly maintenance). **Product commit:** `fc7e2301` (GitLab origin/main; rooms-client 0.127.0; three commits past `5549214b`: the server-emoji who-reacted card heading (`d89aa5a2`, `82f04a65`) and whole-role picks in Create Topic (`fc7e2301`)). **Scope:** The full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187, openscape 18188, run-owned lanes). The machine ran at load 15–53, so pages that stayed unbooted were re-run alone (four passes, the later ones waiting for boot) until all 446 block runs had finished on this tree, including every block of this guide. Compared step by step with the 2026-12-14 logs: the same 25 known steps failed; the remaining differences were random stand-in values, sampled sheet and panel states, load races that matched when re-run alone, and the delta changes recorded in the README pass note. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261215/r1/`.

**Previous record:** 2026-12-14 (nightly maintenance). **Product commit:** `5549214b` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-13 pass). **Scope:** The full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18189 in two streams, `/chat/` 18190, openscape 18191, run-owned lanes). All 446 block runs finished, so every block of this guide ran tonight, including the per-night sub-feature blocks that the 2026-12-13 pass did not reach. Each step was compared with the 2026-12-11 logs, and the `n1212` blocks with the 2026-12-13 logs: 3146 steps identical, 531 numbers only, and nine other differences. Those were random custom-emoji stand-in code points and a UUID, three sampled sheet and panel-exit states, and two load races (`sealed-copy-approve` step 09 and `nav-core` step 45) that matched when re-run alone. The same 25 known steps failed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261214/r1/`.

**Previous record:** 2026-12-13 (nightly maintenance). **Product commit:** `5549214b` (GitLab origin/main; rooms-client 0.127.0; one commit past `d1f4be88`: dompurify 3.4.17 → 3.5.0, no source change). **Scope:** A time-boxed scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18189 in two streams, `/chat/` 18190, run-owned lanes), compared step by step with the 2026-12-11 logs. This guide's own blocks all ran. Over the 274 blocks that finished (440 ran on 2026-12-11), 1997 steps were identical and 338 differed only in numbers. The 20 other differences, in six blocks, came from pages that had not booted under load or from sampled panel-exit animation states. Re-running those six blocks alone matched 2026-12-11 apart from the samples. Every other failing step is a known one. **Limitations:** unchanged from the previous record. The older per-night sub-feature blocks that did not finish tonight keep their 2026-12-11 proof. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261213/r1/`.

**Previous record:** 2026-12-11 (nightly maintenance). **Product commit:** `d1f4be88` (GitLab origin/main; rooms-client 0.127.0; three commits past `00128c25`: who may create, move and delete roles (`05bc9354`), the pair scripts signing in through `/auth-v2` (`d1f4be88`), and a CI switch). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), then the `n1207`, `n1208`, `n1209`, `n1210`, motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-10 logs: apart from ids, sampled animation states and the random stand-in characters of custom emojis, nothing changed (streams 3011 steps identical, 16 numbers only, the same 24 known failing steps). **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261211/r1/`.

**Previous record:** 2026-12-10 (nightly maintenance). **Product commit:** `00128c25` (GitLab origin/main; rooms-client 0.127.0; three commits past `57781089`: the composer's cross-tab draft lease and ZKP-only password sign-in). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), then the `n1207`, `n1208`, `n1209`, motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-09 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. Line citations into `Composer.tsx` and `lib/session.ts` re-pointed to `00128c25` by the kept remapper, each content-checked. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261210/r1/`.

**Previous record:** 2026-12-09 (nightly maintenance). **Product commit:** `57781089` (GitLab origin/main; rooms-client 0.127.0; six commits past `86a37374`). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-08 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261209/r1/`.

**Previous record:** 2026-12-08 (nightly maintenance). **Product commit:** `86a37374` (GitLab origin/main; rooms-client 0.127.0). Its tree equals `d7dab2cd`, because `86a37374` reverts the 2026-12-07 redesign and its follow-ups. **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-07 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261208/r1/`.

**Previous record:** 2026-12-07 (nightly maintenance). **Product commit:** `d7dab2cd` (GitLab origin/main; rooms-client 0.127.0; unchanged since the 2026-12-05 pass). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-06 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261207/r1/`.

**Previous record:** 2026-12-06 (nightly maintenance). **Product commit:** `d7dab2cd` (GitLab origin/main; rooms-client 0.127.0; unchanged since the 2026-12-05 pass). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-05 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261206/r1/`.

**Previous record:** 2026-12-05 (nightly maintenance). **Product commit:** `d7dab2cd` (GitLab origin/main; rooms-client 0.127.0; six commits past `5cf93422`: `/resolve`, resolve-prompt and Add People focus from the topic menu, and badge posting with the auto-send switch removed). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-04 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261205/r1/`.

**Previous record:** 2026-12-04 (nightly maintenance). **Product commit:** `5cf93422` (GitLab origin/main; rooms-client 0.127.0; two commits past `811bbe49`: the category Notification Settings flyout and Create Topic opening from every entrance). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-03 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261204/r1/`.

**Previous record:** 2026-12-03 (nightly maintenance). **Product commit:** `811bbe49` (GitLab origin/main; rooms-client 0.127.0; one commit past `f72bacbc`: the watch Send switch). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-02 logs: apart from timing samples, ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261203/r1/`.

**Previous record:** 2026-12-02 (nightly maintenance). **Product commit:** `f72bacbc` (GitLab origin/main; 34 commits past `84f91cfb`: the channel topic in the header replacing alert Notes, custom emoji pictures, origin card, drawing in the box, compress and convert, Manage Emojis, DM message links, the stale lazy-surface copy). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-12-01 logs: apart from timing samples, ids and numbers, and steps known to flip on both trees, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261202/r1/`.

**Previous record:** 2026-12-01 (nightly maintenance). **Product commit:** `84f91cfb` (GitLab origin/main; 13 commits past `49bc8c00`: custom server emojis, alert header Notes in both header kinds, the topic list's Resolved view, the Board article card). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-30 logs: apart from timing samples, date drift and flaky steps that also flip on a `49bc8c00` baseline, no step that passed then fails now. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261201/r1/`.

**Previous record:** 2026-11-30 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; no commits past the 2026-11-29 pass). **Scope:** new tonight: the message-request **Report** door on `/chat/`. Then the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-29 logs at the same tree: apart from timing samples and date drift, no step that passed then fails now. **Limitations:** the new sections rest on shim seeds and init-script stubs, never a store or daemon round trip; otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261130/r1/`.

**Previous record:** 2026-11-29 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; no commits past the 2026-11-28 pass). **Scope:** new tonight: **Promote to Admin** and the **Kick from Server** confirm from an owner's user menu (both hosts), and **Report @ana** from the profile and from a message request (`/rooms/`). Then the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-28 logs at the same tree: apart from timing samples, date drift and last night's fixed steps, every step gave the same result. **Limitations:** the new sections rest on shim seeds and init-script stubs, never a store or daemon round trip; otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261129/r1/`.

**Previous record:** 2026-11-28 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; 12 commits past `5acbd605`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, with the `notesForRoom` init script on every session. Every step was compared mechanically with the 2026-11-27 logs at `5acbd605`; apart from timing, dates and the blocks that crashed then on the `notesForRoom` fixture bug, every step gave the same result, so no regression came from the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261128/r1/`.

**Previous record:** 2026-11-27 (nightly maintenance). **Product commit:** `5acbd605` (GitLab origin/main; rooms-client 0.125.0; 27 commits past `0f3fd22c`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, with a `notesForRoom` init script on every session (see alerts.md, Gotchas). Every block a judge flagged was re-run alone on this tree and on a baseline worktree at `0f3fd22c` (18189/18190); the results matched, so no regression came from the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261127/r1/`.

**Previous record:** 2026-11-26 (nightly maintenance). **Product commit:** `0f3fd22c` (GitLab origin/main; rooms-client 0.125.0; 7 commits past `557ee9ed`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time; two read-only judges compared every result with its expectation and each flagged block was re-run alone. This guide's source did not change in the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261126/r1/`.

**Previous record:** 2026-11-25 (nightly maintenance). **Product commit:** `557ee9ed` (GitLab origin/main; rooms-client 0.125.0; 11 commits past `9c697d6e`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time; every failing step was re-run alone and compared with this guide. This guide's source did not change in the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261125/r1/`.

**Previous record:** 2026-11-24 (nightly maintenance). **Product commit:** `9c697d6e` (GitLab origin/main; rooms-client 0.125.0; 22 commits past `4b6f42b4`). **Scope:** the scripted core-path re-drive of this guide's recipes (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world); every failed or disagreeing step was re-run alone. This guide's source did not change in the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261124/r1/`.

**Previous record:** 2026-11-22 (nightly maintenance). **Product commit:** `4b6f42b4` (GitLab origin/main; rooms-client 0.124.0; one commit past `84e88e56`). **Scope:** `/rooms/` (18186) `?view=dm&dm=ana&profile=1`: the drawer text, the three tabs, **Media** and **Links** selection, the action buttons and **Close profile**; the header button opening the drawer; `card=1`; the presence fixture's four specimens; three **Working on** cards in the gallery. New: the **Links** tab listing a posted URL and skipping one in a code span and one in a fence. `/chat/`: `profile=1` opens nothing (no seed). **Limitations:** Media content, Report and Block effects were not driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261122/r1/`.

**Previous record:** 2026-11-20 (nightly maintenance). **Product commit:** `7e3f0cde` (GitLab origin/main; rooms-client 0.122.0; 16 commits past `12f1ea24`). **Scope:** `/rooms/` (18193), `?view=dm&dm=ana&alerts=quiet&profile=1`: tabs **Info**, **Media** and **Links** with **Info** selected; **Links** takes the selection; **Close profile** unmounts the tablist. **Limitations:** the Links tab's skipping of URLs in code (`7fbe9218`, `ProfilePanel.tsx`) is source only, because the fixture panel rendered no link rows; **Working on** and the header entry were not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261120/r1/`.

**Previous record:** 2026-11-15 (nightly maintenance). **Product commit:** `96644a29` (GitLab origin/main; rooms-client 0.118.0; 8 commits past `62fcc01a`). **Scope:** `/rooms/` (18175) `view=dm&dm=ana&alerts=quiet&profile=1`, people stub: the **Profile sections** tablist holds **Info** (selected), **Media** and **Links**, and **Links** takes the selection; the drawer's buttons read **Close profile**, **Copy username**, **Message**, **Mention**, **Follow** and **Block user**. **Limitations:** `/chat/` has no `profile=1` seed; **Report user** needs a DM conversation id the seed lacks; the card, Working on and Block effects were not re-driven (2026-11-09 stands). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261115/r1/` (frames 14, 20).

**Previous record:** 2026-11-09 (nightly maintenance). **Product commit:** `82390825` (GitLab origin/main; rooms-client 0.114.0; 49 commits past `08fe407b`). **Scope:** `/rooms/` (18183) `view=dm&dm=ana&alerts=quiet&profile=1` with the people stub: the `tablist` **Profile sections** with **Info**, **Media**, **Links** and **To-dos**. `/chat/`: no drawer (carried cloud fixture limit). **Limitations:** the popover and user menu; names from the new people cards (`431f630e`) are source only: a `people.held` seed for `u-ana` did not change the tape's name, and it was not root-caused. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261109/r1/`.

**Previous record:** 2026-11-08 (nightly maintenance). **Product commit:** `08fe407b` (GitLab origin/main; rooms-client 0.112.0; unchanged since the 2026-11-07 pass). **Scope:** `/rooms/` (18183) `view=dm&dm=ana&profile=1`: **Profile sections**. `/chat/` (18184): no drawer (carried cloud fixture limit). **Limitations:** the popover and user menu. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261108/r1/`.

**Previous record:** 2026-11-07 (nightly maintenance). **Product commit:** `08fe407b` (GitLab origin/main; rooms-client 0.112.0; 89 commits past `ea399e62`). **Scope:** `/rooms/` (18180) `?profile=1`: **Profile sections** Info, Media, Links, To-dos. **Limitations:** the `/chat/` fixture has no `profile` seed; the **Working on** gallery and the live agent-status subscription not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261107/r1/`.

**Previous record:** 2026-11-06 (nightly maintenance). **Product commit:** `ea399e62` (GitLab origin/main; rooms-client 0.111.0; 74 commits past `873a57ce`). **Scope:** `/rooms/` (18180) `?profile=1`: **Profile sections** Info, Media, Links, To-dos. `fixture.html` on both hosts: three **Working on** regions; on `/rooms/` the counts, the state dots and **Open Backfilling CME options**. **Limitations:** the live agent-status subscription is pending. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261106/r1/`.

**Previous record:** 2026-11-05 (nightly maintenance). **Product commit:** `873a57ce` (GitLab origin/main; rooms-client 0.109.1; 17 commits past `ce14d4ba`). **Scope:** `/rooms/` (18170) `view=dm&dm=ana&profile=1`: tablist **Profile sections** reads Info, Media, Links, To-dos. **Limitations:** `/chat/` only by route smoke. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261105/r1/` (`33`).

**Previous record:** 2026-11-04 (nightly maintenance). **Product commit:** `ce14d4ba` (GitLab origin/main; rooms-client 0.109.1; 16 commits past `ba4389e7`). **Scope:** `/rooms/` (18160) `?view=room&profile=1`: the **Profile sections** tablist mounts. **Limitations:** the tabs and `card=1` were not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261104/r1/`.

**Previous record:** 2026-11-03 (nightly maintenance). **Product commit:** `ba4389e7` (GitLab origin/main; rooms-client 0.108.0; one CI-only commit past `3f8f24bc`). **Scope:** `/rooms/` (18143) `?view=dm&dm=ana&profile=1`: **Profile sections** (Info*, Media, Links, To-dos) → **Media** selected, hash stays `#/dm/ana`; **Close profile** unmounts the tablist within 1.2 s (at 1 s it still read as mounted). `person-presence-fixture.html` renders the four specimens. `/chat/` has no `profile=1` seed (as documented). **Limitations:** unchanged. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261103/r1/` (`prof-*`, `pres-01`).

**Previous record:** 2026-11-02 (nightly maintenance). **Product commit:** `3f8f24bc` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18137) `?view=dm&dm=ana&alerts=quiet&profile=1`: **Profile sections** (Info, Media, Links, To-dos) → **Media** selected with the hash still `#/dm/ana`; **Close profile** clicked; `card=1` → **Profile for ana**; `person-presence-fixture.html` → the four presence specimens. **Limitations:** 400 ms after **Close profile** the `Profile sections` tablist still read as mounted, so the unmount was not re-proved tonight (the 2026-11-01 reading stands); the `/chat/` DM header still has no profile button. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261102/r1/`.

**Previous record:** 2026-11-01 (nightly maintenance). **Product commit:** `936f5b64` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18137): `profile=1` opened the drawer with tabs **Info**, **Media**, **Links** and **To-dos**; **Media** became selected with the hash unchanged; **Close profile** unmounted the tablist; `card=1` showed **Profile for ana** with **View ana (ops)'s full profile**, **Message**, **Mention**, **Follow**, **Block ana** and **Send to ana**. `/chat/` (18138): `profile=1` still opens no drawer (fixture gap re-confirmed). **Limitations:** the name popover, the user context menu, tab contents beyond Info and real profile fetches. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261101/r1/` (`profiles-01`, `profiles-02`).

**Previous record:** 2026-10-31 (nightly maintenance). **Product commit:** `936f5b64` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18135) `?view=dm&dm=ana&alerts=quiet&profile=1`: tab **Media** selected, hash stayed `#/dm/ana`, **Close profile** present; `&card=1` mounted the **Profile for ana** dialog with its six buttons. `/chat/` (18136): the header button **ana Online ana** opened nothing (no **Close profile**, no **Profile sections**). **Limitations:** Block, Follow, Message and Report effects; the name popover; `/chat/` drawer (fixture gap). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261031/r1/`.

**Previous record:** 2026-10-30 (scheduled maintenance). **Product commit:** `47cb13bf` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` `?view=dm&dm=ana&profile=1`: tab **Media** selected with the hash still `#/dm/ana`; **Close profile** removed the **Profile** aside and its four tabs (check after about 0.6 s). **Limitations:** Name popover, user menu and `/chat/`. Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261030/r1/` (frames 27-28).

**Previous record:** 2026-10-29 (nightly maintenance). **Product commit:** `cdfb1b0f` (origin/main; rooms-client 0.108.0). **Scope:** On `/rooms/`, `?view=dm&dm=ana&profile=1` opened the drawer with tabs Info / Media / Links / To-dos and **Close profile**. On `/chat/` the same URL opens no drawer: the cloud fixture never reads `profile` (see Gotchas). **Limitations:** Name popover, user context menu and tab contents beyond Info. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261029/r1/` (frames 14, 34, 63).

**Previous record:** 2026-10-28 (nightly maintenance). **Product commit:** `2dd7aad1` (origin/main). **Scope:** `?view=dm&dm=ana&profile=1` opened the drawer with tabs Info (selected) / Media / Links / To-dos and **Close profile**. The seeded agent post `msg-ops-191` read "om-mod-bot started a topic" on `/rooms/` and `/chat/`, with no persona suffix (the degraded-handle path of `52a968b3`). **Limitations:** The `Owner · persona` form has no seed. Links selection, tab contents beyond Info, `?card=1`, the name popover, block effects and real fetches were not driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261028/r1/` (frames 03, 16).

**Previous record:** 2026-10-27. **Product commit:** `6c15b0fb286e9dc1b6cb130c9c97cd7e0afa9254` (origin/main). **Scope:** On ana's DM, the header **A Online ana** opened the drawer with Info selected (tabs Info / Media / Links / To-dos) and **Close profile** present. **Limitations:** Links selection, tab contents beyond Info, `?card=1`, the name popover, agent display names, block effects, real fetches and `/chat/`. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261027/r01/` (frame 22). Previous record: 2026-10-26 at `5820fbea`.
