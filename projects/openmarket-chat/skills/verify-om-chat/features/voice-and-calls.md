# Voice and calls

Joining a channel's voice room, calling someone from a DM, answering a ring,
and the sounds that go with them. The dock is `VoiceDock.tsx`, mounted at the
bottom of the Shell (`packages/chat-ui/src/components/Shell.tsx:5056`). The
channel header pill is `LiveCallPill.tsx`, the DM header pill is
`DmLiveCallPill` (`ChannelToolbar.tsx:149-165`, mounted at `:465`), and the
ring card is `IncomingCallCard.tsx` (`Shell.tsx:4375`). The tones live in
`lib/ping.ts` and `lib/call-sounds.ts`.

## Sub-features

- **Room pill** (`LiveCallPill.tsx:12-46`): shown only when the app is live,
  the room is joined, and someone is in the call or you are joining. It reads
  **Join voice (N in call)**, **Leave voice (N connected)** or **Cancel
  joining voice** (`:25-29`), with `aria-pressed` true while you are in or
  joining, and `data-voice-joining="true"` while joining (`:34-38`). It sits in
  the topic list header (`TopicListView.tsx:541`) and the chat header
  (`ChatPane.tsx:1374`).
- **Joining dock** (`VoiceDock.tsx:60-79`): `[data-voice-dock]`
  `data-state="joining"`, `role="status"`, `aria-busy="true"`, the kicker
  **Connecting to voice**, "Joining #room" and **Cancel voice join**.
- **Live dock** (`VoiceDock.tsx:108-336`): a kicker (**Voice connected**,
  **Call connected** or **Ringing...**, `:113-122`), the title with an "N in
  voice" count, or "Just you" when nobody else is there, for a room or group
  call (`:158-160`), "Microphone unavailable: <error>" when the mic fails
  (`:201-205`), participant chips, then
  **Click to listen** (`:205-216`), **Mute microphone** / **Unmute
  microphone** (`:223-224`), **Deafen** / **Restore call audio** (`:253-254`),
  **Voice devices** (`:266`) and **Leave voice** (`:325-326`).
- **Ended dock** (`VoiceDock.tsx:90-105`): `data-state="ended"`, "Call ended —
  {reason}", **Rejoin**, and a live region with the same line.
- **DM call**: **Call @peer** in the DM header (**Call <group>** for a group,
  `ChannelToolbar.tsx:102-132`) rings the other side; a pending message
  request hides it. **Join call (N in call)** (`:149-175`) is a second button
  that appears only while someone is already in the call, and joins without
  ringing. After **Call @peer** the dock reads
  **Ringing...** and **Calling @peer**, with no count (`VoiceDock.tsx:132-135`).
  Once the peer answers it reads **Call connected** and **@peer**. A group call
  carries the room-style count.
- **Incoming call card** (`IncomingCallCard.tsx:13-87`): `[data-incoming-call]`
  `role="alert"`, focus on **Accept** at mount (`:20`). A 1:1 ring reads
  "Incoming call..." with **Decline call from {name}**; a group ring reads
  "{name} started a call..." with **Decline call in {group}** (`:55`, `:71`).
- **Call ring and call sounds**: `startCallRing()` plays the `ring` tone now
  and every 2500 ms until its stop handle runs (`ping.ts:102-104`).
  `playCallSound("join" | "leave")` and `startOutgoingCallRing()` play short
  synthesised WAV data URIs, the outgoing ring every 2200 ms
  (`call-sounds.ts:41`, `:209-214`). The real incoming ring starts in
  `presentIncomingCall` (`session.ts:21642`).
- **Share your screen** appears only when you may publish and
  `screenShareSupported()` is true, which is the desktop shell (`VoiceDock.tsx:235-242`). Not driven.

## How to get to it (user POV)

In a channel where people are talking, press **Join voice** in the header. To
start the first call in a quiet channel, open **More channel actions** and
choose **Join voice**; the header pill shows only once someone is in the call
(`LiveCallPill.tsx:21-22`). The dock opens at the bottom with mute, deafen,
devices and leave. In a DM, press **Call @peer** to ring the other person, or
**Join call** to enter a call that is already running. When someone calls you, a card pops up
with **Accept** and **Decline**.

## Driving it with control-om-chat

Every block runs on `tools/visual/shell-fixture.html` at 1440×900 with
`vomc-tools/init/people.js` (the people directory stub) and
`vomc-tools/init/shim.js` (the session-capture shim that exposes
`window.__om`). No `alerts-notes.js` is needed on either host since
`6945438c`. The voice keys (`voice`, `voiceEnded`, `voiceJoining`,
`incomingCall`, `voiceRosterFor`) are own properties of the fixture session,
so `__om.<key> = …` overwrites them. The actions (`joinVoice`, `leaveVoice`,
`acceptIncomingCall`, …) answer `INERT`, so each recipe stubs them to record a
call and change state. Repaint after each seed with
`o.version = Number(o.version) + 1; o.closeConfirm()`. The blocks are in
`run-artifacts/vomc-tools/steps-n1129.txt`.

### Room pill and live dock (`n1129-voice-room-dock`)

Open `shell-fixture.html?view=room&alerts=quiet` on either host. Seed:

- `voiceRosterFor = r => r === "ops" ? [{userId:"u-ana",muted:false},{userId:"u-dax",muted:true}] : []`
- `voiceParticipantName = (r, u) => u.replace("u-", "")` and
  `isFriendUserId = () => false` (both needed; see Gotchas)
- `joinVoice` sets `voice` to `{target:{kind:"room",room}, status:"connected",
  canPublish:true, micEnabled:true, needsListenGesture:true,
  participants:[me, ana], activeSpeakerIds:["u-ana"], deafened:false}`
- `leaveVoice` clears `voice` and sets `voiceEnded = {target:{kind:"room",room:"ops"}, reason:"left"}`
- `toggleVoiceMute`, `toggleVoiceDeafen`, `startVoiceListening`,
  `rejoinEndedVoice` flip the matching field and record the call

Drive: click `[data-live-call-pill]`, then `[aria-label="Mute microphone"]`,
`[aria-label="Deafen"]`, `[aria-label="Leave voice"]`, then the button named
**Rejoin**.

A correct product shows, on both hosts:

- Before joining, the pill reads **Join voice (2 in call)**, text `2`,
  `aria-pressed="false"`, and no dock.
- After the click: calls `["join:ops"]`, dock `data-state="connected"`, kicker
  **Voice connected**, title `#ops` with **2 in voice**, chips for **You** and
  **ana (ops)** marked speaking. The controls read **Click to listen**, **Mute
  microphone**, **Deafen**, **Voice devices**, **Leave voice**. The pill reads
  **Leave voice (2 connected)**, `aria-pressed="true"`. Frames `26-voice-dock-rooms.png`
  and `27-voice-dock-chat.png`.
- Mute and Deafen record `mute`, `deafen`; the buttons turn into **Unmute
  microphone** and **Restore call audio**, both `aria-pressed="true"`.
- **Leave voice**: `data-state="ended"`, text "#ops Call ended — left
  Rejoin", with a live region. **Rejoin** records `rejoin` and the dock goes.

- **Click to listen** (find the button by its text; see Gotchas) records
  `listen` and the button goes (`needsListenGesture` false). Driven 2026-11-30
  on `/rooms/` in the block `n1130-voice-listen`.
- **Voice devices** opens its `details` menu: "Microphone System default",
  "Output System default", "Call volume 80%". Driven 2026-11-30 on `/rooms/`,
  frame `06-voice-devices-rooms.png` of `vomc-nightly-20261130/r1`.

Not proved: choosing a device, the volume slider, **Click to listen** and
**Voice devices** on `/chat/`, and real audio.

### Joining (`n1129-voice-joining`)

Same route. Seed `voiceRosterFor = () => []`, a `leaveVoice` that records
`cancel` and clears `voiceJoining`, and `voiceJoining = {kind:"room",room:"ops"}`.
Both hosts show `data-state="joining"`, `role="status"`, `aria-busy="true"`,
text "CONNECTING TO VOICE Joining #ops Cancel", and the pill **Cancel joining
voice** with `data-voice-joining="true"`. **Cancel voice join** records
`["cancel"]` and the dock goes.

The channel header's ⋯ (**More channel actions**) carries the same verb as its
first row (`ChannelHeaderMenus.tsx`, `voiceAction`). That row exists only in a
joined room. It reads **Join voice** when idle, **Leave voice** in the call
and **Cancel joining voice** while joining. Driven on both hosts
(`n1220-voice-cancel-header-menu`, `?view=room&alerts=quiet#/room/ops`, with
`__om.voice = null` and `leaveVoice` and `joinVoice` recorded):

- Idle, the menu leads with **Join voice**.
- With `voiceJoining = {kind:"room",room:"ops"}`, it leads with **Cancel
  joining voice**, and the **CONNECTING TO VOICE Joining #ops** dock shows.
- Pressing that row calls `leaveVoice()` once.
- In a call (`__om.voiceJoining = null` and `__om.voice` seeded connected to
  `ops` with two participants), the row reads **Leave voice** with the
  sublabel **2 connected**, and pressing it calls `leaveVoice()` once
  (`n1221-leave-voice-header-menu`, both hosts). The dock and the pill carry
  their own **Leave voice** buttons, so match the `menuitem` role.

Open the ⋯ with an `eval` click on `button[aria-label="More channel actions"]`.
The pill alone is proved again by `n1220-voice-cancel-joining`, which reads
`aria-label`, `data-voice-joining`, `aria-busy` and `aria-pressed`, then
`leaveVoice()`.

### DM call (`n1129-dm-call-dock`)

Open `shell-fixture.html?view=dm&dm=ana&alerts=quiet`. Seed
`dmVoiceRosterFor = () => ["u-ana"]` and a `joinDmCall` that records
`joinDm:<id>` and sets `voice` with `target:{kind:"dm", conversationId,
peerUsername:"ana", peerUserId:"u-ana"}` and `call:{callId:"k1",
phase:"ringing", peerEverPresent:false}`.

Both hosts: the DM pill reads **Join call (1 in call)**. Clicking
`[data-live-call-pill]` records one `joinDm:c1`, the kicker reads
**Ringing...**, the title **Calling @ana** with no count, and the pill goes.
Set `voice.call.phase = "connected"`: kicker **Call connected**, title
**@ana**. Set `voice.target = {kind:"group-dm", conversationId:"g1",
label:"Launch crew"}`: the title reads **Launch crew** with **2 in voice**.

### Call or join from a DM header (`n1216-dm-call-doors`, added 2026-12-16)

`?view=dm&dm=ana&alerts=quiet` with the shim: set `o.voice = null`,
`o.voiceJoining = null`, `d.request = undefined`, record `startDmCall` and
`joinDmCall`, and let `dmVoiceRosterFor` answer `[]`. Both hosts: the header
has **Call @ana** and no pill; pressing it calls `startDmCall("ana")`. With one
person in `dmVoiceRosterFor`, **Join call (1 in call)** appears beside it and
calls `joinDmCall` with the conversation id, with no second ring.

### Incoming call card (`n1129-incoming-call-card`)

Open `shell-fixture.html?view=room&alerts=quiet`. Stub `acceptIncomingCall`
and `declineIncomingCall` to record and clear `incomingCall`, then seed
`incomingCall = {conversationId:"c1", callId:"k1", fromUserId:"u-ana",
fromUsername:"ana"}`.

Both hosts: `role="alert"`, text "ana Incoming call... Accept Decline" (`/rooms/`
adds the avatar letter "A" in front), focus on **Accept**, buttons **Accept**
and **Decline call from ana**. Frame `28-incoming-call-rooms.png`. Reseed with
`isGroup:true, groupLabel:"Launch crew"`: text "Launch crew ana started a
call... Accept Decline", buttons **Accept** and **Decline call in Launch
crew**. **Decline call in Launch crew** records `["decline"]` and the card
goes. **Accept** was not pressed. Seeding `incomingCall` paints the card but
does not ring: the ring starts in `presentIncomingCall`.

### Call ring and call sounds (`n1129-tones-modules`)

`/rooms/` only. Load `vomc-tools/init/tones-stub.js` before the first
navigation: it replaces `window.Audio` with a recorder (`window.__audio.plays`
holds `{id, len, volume}` per `play()`) and answers `/api/rooms-tones`. Open
`settings-fixture.html?host=user&page=notifications`, then import the modules
in an eval: `import("/rooms/packages/chat-ui/src/lib/ping.ts")` and
`import("/rooms/packages/chat-ui/src/lib/call-sounds.ts")`.

A correct product shows:

- `playMentionPing()`, `playNotifyPing()` and `startCallRing()` give three
  plays on three distinct elements, volumes `[1,1,1]`.
- About 5.3 s later: five plays on three elements (the ring replays at about
  2.5 s and 5 s). After the stop handle runs, no plays in 3 s.
- `playSoundOnce(playMentionPing, "u1", "ops", key)` twice with the same key
  plays once (the Web Lock claim, `ping.ts:121-123`).
- `playCallSound("join")`, `playCallSound("leave")` and
  `startOutgoingCallRing()` give three plays with short data-URI lengths
  (12670, 13738, 27602). By about 4.6 s there are five plays (join and leave
  once, the outgoing ring three times).

The mention and notify tones and their volume are in
[settings-and-appearance.md](settings-and-appearance.md) (Tone previews).
Not proved: the session call sites that ring on a live frame, and `/chat/`.

## Gotchas

- **A seeded `voiceRosterFor` alone blanks the shell.** The sidebar sorts
  voice names with `localeCompare`, and the fixture's `INERT` stand-in for
  `voiceParticipantName` returns a function. Stub `voiceParticipantName` and
  `isFriendUserId` too. The first run without them found no pill on either
  host.
- **Click to listen has no matching title.** It is a plain text button whose
  title is "Your browser holds audio until you interact. Click to hear the
  room." (`VoiceDock.tsx:211`), so `button[title="Click to listen"]` finds
  nothing. Match it by its text.
- **An unseeded DM pill reads "Join call (undefined in call)".** That is
  `dmVoiceRosterFor` answering `INERT`. Seed it before reading the label.
- Screen share, real audio, device pickers and a real LiveKit room need the
  desktop shell or a live rig. None were driven.

### Verification record

**Last verified:** 2026-12-29 (nightly maintenance). **Product commit:** `d311d7da` (GitLab origin/main; rooms-client 0.131.0, built from its release commit; seven commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-28 apart from random values, dates, timing and the changes this guide now describes. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261229/r1/`.

**Previous record:** 2026-12-28 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-27 apart from random values, dates and timing. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261228/r1/`.

**Previous record:** 2026-12-27 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-26 apart from random values, dates and timing. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261227/r1/`.

**Previous record:** 2026-12-26 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-25 apart from random values, dates and timing. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261226/r1/`.

**Previous record:** 2026-12-25 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; three commits past `3e0ac28e`). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-24 apart from random values, timing and the differences named in the README pass note. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261225/r1/`.

**Previous record:** 2026-12-24 (nightly maintenance). **Product commit:** `3e0ac28e` (GitLab origin/main; rooms-client 0.127.0; one Helm commit past `24f28b9b`). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195, run-owned lanes), because the Aside CLI could not connect to its local daemon: 835 block runs, every block of this guide included. Against 2026-12-23 no step failed; the nine readings that differed are random stand-in values, sampled panel-exit frames and other timings. Two blocks that first misread while three streams ran together matched when re-run alone. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261224/r1/`.

**Previous record:** 2026-12-23 (nightly maintenance). **Product commit:** `24f28b9b` (GitLab origin/main; rooms-client 0.127.0; 11 commits past `6abe757d`). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 to 18193, `/chat/` 18194 and 18195, openscape 18196, run-owned lanes), because the Aside CLI could not reach its local daemon: 786 block runs, every block of this guide included. Against 2026-12-21 and 2026-12-22 no step failed for a product reason; blocks whose readings differed under load, or that the Chat Wrapped banner covered, matched when re-run alone without the banner, or differed only in random ids, sampled exit frames and timings. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261223/r1/`.

**Previous record:** 2026-12-21 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-20 pass). **Scope:** New on both hosts: the channel ⋯ menu's **Leave voice** row in a call, with **2 connected**, calling `leaveVoice()` (`n1221-leave-voice-header-menu`), driven on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18187, `/chat/` 18188, run-owned lanes), because `aside guide` reported a newer CLI, which only the operator updates. **Limitations:** stub sessions and recorded calls, so the proofs cover what the app shows and calls, not the wire. No LiveKit server was reached. Also the full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes): 732 block runs, every block of this guide included; against 2026-12-20 no step failed for a product reason. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261221/r1/`.

**Previous record:** 2026-12-20 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-19 pass). **Scope:** New on both hosts (agent-browser `run.py`): the channel ⋯ menu's voice row, **Join voice** when idle and **Cancel joining voice** while joining, calling `leaveVoice()` (`n1220-voice-cancel-header-menu`); the pill re-proved (`n1220-voice-cancel-joining`). **Limitations:** joins and leaves are stub calls; no LiveKit server was reached. Also the full scripted re-drive on agent-browser (720 block runs, every block of this guide included); against 2026-12-19 no step failed for a product reason. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261220/r1/`.

**Previous record:** 2026-12-19 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-18 pass). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes), because Aside could not inspect its windows all night: 706 block runs, every block of this guide included. Blocks whose page did not boot under load were re-run alone. Against 2026-12-18 and 2026-12-17 no step newly failed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261219/r1/`.

**Previous record:** 2026-12-18 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-17 pass). **Scope:** The full scripted re-drive, driven in Aside for the first time (`aside repl` through the step translator `vomc-tools/aside/aside-run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes, storage cleared per block). Every block ran, including those of this guide; the 13 blocks that need a network route or a file upload ran on agent-browser. Against 2026-12-17 no step newly failed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261218/r1/`.

**Previous record:** 2026-12-17 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; one commit past `3d43e5a7`, which adds `/compact`). **Scope:** The full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186, `/chat/` 18187, openscape 18188, run-owned lanes): all 546 block runs finished, including every block that belongs to this guide, with no new failing step against 2026-12-16. **Limitations:** The others are unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261217/r1/`.

**Previous record:** 2026-12-16 (nightly maintenance). **Product commit:** `3d43e5a7` (GitLab origin/main; rooms-client 0.127.0; one commit past `fc7e2301`, a Docker base-image digest with no source change). **Scope:** Corrected and driven on both hosts: **Call @peer** rings, **Join call** joins. Also corrected from source: how to start a channel call, "Just you", the microphone error and who may share a screen. Also the full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186, `/chat/` 18187, openscape 18188, run-owned lanes): all 459 block runs finished, including every block of this guide, and matched the 2026-12-15 logs step by step apart from last night's load failures, random stand-in values and sampled panel states. **Limitations:** Real LiveKit audio. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261216/r1/`.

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

**Previous record:** 2026-12-02 (nightly maintenance). **Product commit:** `f72bacbc` (GitLab origin/main; 34 commits past `84f91cfb`: the channel topic in the header replacing alert Notes, custom emoji pictures, origin card, drawing in the box, compress and convert, Manage Emojis, DM message links, the stale lazy-surface copy). **Scope:** The re-drive, now without `alerts-notes.js`. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261202/r1/`.

**Previous record:** 2026-12-01 (nightly maintenance). **Product commit:** `84f91cfb` (GitLab origin/main; 13 commits past `49bc8c00`: custom server emojis, alert header Notes in both header kinds, the topic list's Resolved view, the Board article card). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-30 logs: apart from timing samples, date drift and flaky steps that also flip on a `49bc8c00` baseline, no step that passed then fails now. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261201/r1/`.

**Previous record:** 2026-11-30 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; no commits past the 2026-11-29 pass). **Scope:** new tonight: **Click to listen** and the **Voice devices** menu (`/rooms/`). Then the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-29 logs at the same tree: apart from timing samples and date drift, no step that passed then fails now. **Limitations:** the new sections rest on shim seeds and init-script stubs, never a store or daemon round trip; otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261130/r1/`.

**Previous record:** 2026-11-29 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; no commits past the 2026-11-28 pass). **Scope:** `/rooms/` (18186) and `/chat/` (18187): the room pill **Join voice (2 in call)**, the live dock (**Voice connected**, **2 in voice**, You and ana, the five controls), Mute and Deafen to **Unmute microphone** and **Restore call audio**, Leave to **Call ended — left** and **Rejoin**; the joining dock with **Cancel voice join**; the DM pill **Join call (1 in call)**, **Ringing...** / **Calling @ana**, **Call connected**, and the group title; the incoming call card for a 1:1 and a group ring, with Decline. `/rooms/` only: `startCallRing`, `playSoundOnce`, and the join, leave and outgoing call sounds through `init/tones-stub.js`. **Limitations:** every session field and action is a shim seed or stub, and the Audio element is a recorder. Not proved: **Click to listen**, **Accept**, **Voice devices**, screen share (desktop only), the session's real ring on a live frame, and real audio or LiveKit. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261129/r1/`.
