# Your om unread sessions

## Sub-features

- A new assistant/watch reply marks its conversation unread, including unopened sessions.
- A round soft static glow appears at the row end, clear of pin/menu actions. The row name includes “unread”; its timestamp is hidden. The dot does not animate.
- Unread sessions sort first within the existing Pinned and Chat lists, preserving served order within read/unread groups. There is no separate Unread heading.
- Opening a visible conversation acknowledges its rendered transcript cursor. A later reply remains unread.
- Watches, settings, the new composer, hidden tabs, and the open mobile drawer do not consume unread replies.
- Unread survives reload; reconnect/focus recover missed events. Upgrade seeds old history read.

## How to get to it (user POV)

Open Your om. An unread session has a soft right-side dot in Chat or Pinned. Select it to read the reply. On a phone, use Open om conversations, then choose that session.

## Driving it with control-om-chat

Run doctor on an assigned source lane. Serve the candidate through an isolated daemon with a real AgentRuntime, conversation registry, and SQLite store; open `/rooms/tools/visual/shell-fixture.html?view=agent&omSessions=daemon` on that daemon origin. This fixture uses the real session model and wire routes; never point it at operator state.

Seed distinct conversations, keep one selected, and append an assistant reply to another through the daemon process so its conversation_updated event reaches the browser. Verify `[data-om-conversation-id] [data-om-session-unread]`, then select the row by its full accessible name. Verify the reply appears and the dot clears. With Watches open, append to the selected conversation and verify the dot remains. Select a different conversation and reload to prove persistence. Repeat selection at 390px via Open om conversations; append while the drawer covers the selected chat and verify unread remains. Save paired screenshots/accessibility snapshots and the authoritative list response.

## Gotchas

- The old global thread boolean misses cold sessions. Updated timestamps count renames and user messages; they are not read cursors.
- Read acknowledgements must use the cursor captured by the rendered pane, not the latest server head or later-mutated thread state.
- KeepMountedOmPane retains hidden content. Checking selection alone is insufficient; connected DOM and hidden/inert ownership must agree.
- Fixture reload/HMR can leave detached React roots. They must never acknowledge messages. The fixture’s duplicate-createRoot console diagnostic is existing debt.
- Assistant input injected through the store proves real HTTP/SSE/read persistence, not vendor evaluation or model execution. Native mobile verification is separate.
- Row actions have existing nested-interactive accessibility debt. Preserve explicit unread labeling and record scoped axe findings honestly.

- The shell fixture forces the reduced-motion class on the root. Remove that fixture class only for normal-motion verification, then test OS reduced motion separately. Sample the actual CSS animation or record a video; a screenshot cannot prove heartbeat timing.

### Verification record

**Last verified:** 2026-12-01 (nightly maintenance). **Product commit:** `84f91cfb` (GitLab origin/main; 13 commits past `49bc8c00`: custom server emojis, alert header Notes in both header kinds, the topic list's Resolved view, the Board article card). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-30 logs: apart from timing samples, date drift and flaky steps that also flip on a `49bc8c00` baseline, no step that passed then fails now. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261201/r1/`.

**Previous record:** 2026-11-30 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; no commits past the 2026-11-29 pass). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-29 logs at the same tree: apart from timing samples and date drift, no step that passed then fails now. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261130/r1/`.

**Previous record:** 2026-11-29 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; no commits past the 2026-11-28 pass). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-28 logs at the same tree: apart from timing samples, date drift and last night's fixed steps, every step gave the same result. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261129/r1/`.

**Previous record:** 2026-11-28 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; 12 commits past `5acbd605`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, with the `notesForRoom` init script on every session. Every step was compared mechanically with the 2026-11-27 logs at `5acbd605`; apart from timing, dates and the blocks that crashed then on the `notesForRoom` fixture bug, every step gave the same result, so no regression came from the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261128/r1/`.

**Previous record:** 2026-11-27 (nightly maintenance). **Product commit:** `5acbd605` (GitLab origin/main; rooms-client 0.125.0; 27 commits past `0f3fd22c`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, with a `notesForRoom` init script on every session (see alerts.md, Gotchas). Every block a judge flagged was re-run alone on this tree and on a baseline worktree at `0f3fd22c` (18189/18190); the results matched, so no regression came from the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261127/r1/`.

**Previous record:** 2026-11-26 (nightly maintenance). **Product commit:** `0f3fd22c` (GitLab origin/main; rooms-client 0.125.0; 7 commits past `557ee9ed`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time; two read-only judges compared every result with its expectation and each flagged block was re-run alone. This guide's source did not change in the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261126/r1/`.

**Previous record:** 2026-11-25 (nightly maintenance). **Product commit:** `557ee9ed` (GitLab origin/main; rooms-client 0.125.0; 11 commits past `9c697d6e`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time; every failing step was re-run alone and compared with this guide. This guide's source did not change in the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261125/r1/`.

**Previous record:** 2026-11-24 (nightly maintenance). **Product commit:** `9c697d6e` (GitLab origin/main; rooms-client 0.125.0; 22 commits past `4b6f42b4`). **Scope:** the scripted core-path re-drive of this guide's recipes (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world); every failed or disagreeing step was re-run alone. This guide's source did not change in the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261124/r1/`.

**Previous record:** 2026-11-22 (nightly maintenance). **Product commit:** `4b6f42b4` (GitLab origin/main; rooms-client 0.124.0; one commit past `84e88e56`). **Scope:** `/rooms/` (18186) with the health stub, `omSessions=daemon`: "Conversations are out of reach" and no unread dot, which is all the fixture lane can show. **Limitations:** every unread behaviour needs an isolated daemon; none was driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261122/r1/`.

**Previous record:** 2026-11-09 (nightly maintenance). **Product commit:** `82390825` (GitLab origin/main; rooms-client 0.114.0; 49 commits past `08fe407b`). **Scope:** `/rooms/` (18183) `?view=agent&omSessions=daemon` with the stubs: "out of reach". **Limitations:** unread rows need a daemon origin. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261109/r1/`.

**Previous record:** 2026-11-08 (nightly maintenance). **Product commit:** `08fe407b` (GitLab origin/main; rooms-client 0.112.0; unchanged since the 2026-11-07 pass). **Scope:** `/rooms/` (18183) `?view=agent&omSessions=daemon` with the stub: "out of reach", zero unread rows. **Limitations:** unread rows need a daemon origin. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261108/r1/`.

**Previous record:** 2026-11-07 (nightly maintenance). **Product commit:** `08fe407b` (GitLab origin/main; rooms-client 0.112.0; 89 commits past `ea399e62`). **Scope:** `/rooms/` (18180) `?view=agent&alerts=quiet&omSessions=daemon` with the `**/healthz*` stub: **Conversations are out of reach** after 12 s and zero `[data-om-session-unread]` rows. **Limitations:** unchanged; unread rows need an isolated daemon origin. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261107/r1/`.

**Previous record:** 2026-11-04 (nightly maintenance). **Product commit:** `ce14d4ba` (GitLab origin/main; rooms-client 0.109.1; 16 commits past `ba4389e7`). **Scope:** `/rooms/` (18160) `?view=agent&alerts=quiet&omSessions=daemon` with the `**/healthz*` stub: **Conversations are out of reach** after about 11 s, and zero `[data-om-session-unread]` rows. **Limitations:** unchanged; unread rows need an isolated daemon origin. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261104/r1/`.

**Previous record:** 2026-11-03 (nightly maintenance). **Product commit:** `ba4389e7` (GitLab origin/main; rooms-client 0.108.0; one CI-only commit past `3f8f24bc`). **Scope:** `/rooms/` (18143) `?view=agent&alerts=quiet&omSessions=daemon` with the `**/healthz*` stub: **Conversations are out of reach** about 9.5 s after load, and zero `[data-om-session-unread]` rows. **Limitations:** unchanged; unread rows need an isolated daemon origin. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261103/r1/`.

**Previous record:** 2026-11-02 (nightly maintenance). **Product commit:** `3f8f24bc` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18137) `?view=agent&alerts=quiet&omSessions=daemon` with the `**/healthz*` stub: **Conversations are out of reach** with **Try again** about 8.5 s after load, zero `[data-om-session-unread]` rows. **Limitations:** unchanged. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261102/r1/`.

**Previous record:** 2026-11-01 (nightly maintenance). **Product commit:** `936f5b64` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18137) `?view=agent&alerts=quiet&omSessions=daemon` with the `**/healthz*` stub: the gate passed and, about eight seconds after load, **Conversations are out of reach** with **Try again** and zero `[data-om-session-unread]` rows. **Limitations:** unread rows and their actions need an isolated daemon origin with real sessions; a read at 3.5 s saw neither the gate text nor the error, so wait. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261101/r1/` (`om-05`).

**Previous record:** 2026-10-31 (nightly maintenance). **Product commit:** `936f5b64` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18135) `?view=agent&alerts=quiet&omSessions=daemon` with the `**/healthz*` stub: the gate passed, then **Conversations are out of reach** with zero `[data-om-session-unread]` rows. **Limitations:** Everything else: unread rows and their actions need an isolated daemon origin with real sessions. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261031/r1/`.

**Last attempted:** 2026-10-30 (scheduled maintenance) at `47cb13bf` (GitLab origin/main; rooms-client 0.108.0). With the `**/healthz*` stub, `?view=agent&omSessions=daemon` passed the gate and read "Conversations are out of reach", with zero `[data-om-session-unread]` rows. Unread still needs a daemon origin. Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261030/r1/` (frame 40).

**Previous attempt:** 2026-10-29 (nightly maintenance) at `cdfb1b0f` (origin/main; rooms-client 0.108.0). With the `**/healthz*` stub, `?view=agent&omSessions=daemon` got past the not-running gate and showed "Conversations are out of reach" / "Agent request failed (404)" with **Try again**: the conversation list is a daemon call the stub does not answer. Unread replies remain `live verification pending`. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261029/r1/` (frame 57).

**Previous attempt:** 2026-10-27 at `6c15b0fb286e9dc1b6cb130c9c97cd7e0afa9254` (origin/main). Without a stub, `?view=agent&omSessions=daemon` stopped at "om isn’t running" (`/healthz` 404). The `**/healthz*` route stub from [your-om-drafts.md](your-om-drafts.md) now passes that gate. It does not help here, though: unread needs `conversation_updated` events and read cursors from a real AgentRuntime, which a stubbed health answer cannot supply. **Live verification pending.** It needs an isolated daemon origin with a real AgentRuntime. Last real verification: none on main.
