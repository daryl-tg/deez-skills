# Desktop crash screen and setup window

Two desktop-only screens that appear instead of the chat.

- **Crash screen:** when the interface throws while drawing, the desktop entry's
  error boundary replaces it with a recovery card. It is
  `packages/chat-ui/src/components/DesktopErrorBoundary.tsx`, wrapped around
  `App` only in the rooms entry (`src/main.tsx:71`). The hosted `/chat/` app has
  no such boundary.
- **Setup window:** before the chat can open, the desktop app may show its own
  setup window to find, install, build or repair the local OpenMarket service.
  Main builds each state (`desktop/src/main.ts`, for example `:1181` and
  `:1195`) and publishes it through `createSetupWindowController`
  (`desktop/src/setup/setup-window.ts`). A small DOM script draws it
  (`desktop/src/setup/setup-renderer.ts`) from `SETUP_HTML` and `SETUP_CSS`
  (`setup-window.ts:43-92`).

## Sub-features

- **Automatic retry:** every crash paints the card at once. The first crash
  also reloads the page after 250 ms and stamps
  `sessionStorage["om.desktop.render-recovery.v1"]`
  (`DesktopErrorBoundary.tsx:18-30`, `:56-59`). A second crash within five
  minutes does not reload, so the card stays. 60 s of stable mounting clears
  the stamp (`:43-49`), and **Try Interface Again** sets it (`:72-79`).
  Corrected 2026-12-16: the card was on screen 69–353 ms after a first crash,
  already reading "tried the interface again once", before the reload landed.
- **Crash card:** "OM Chat could not finish drawing this screen" and "OM Chat
  already tried the interface again once. Your account, messages, and local
  OpenMarket data are unchanged." (`:92`). Buttons:
  - **Restart OM Chat** calls `omShell.restartApp()`, or reloads when the
    bridge has none (`:118`).
  - **Use Signed Bundled Interface** replaces Restart when the bridge reports
    `usingLocalUi` and offers `requestBundledUiFallback` (`:106`). While the
    request runs it reads **Returning...** and every button is disabled.
  - **Try Interface Again** reloads (`:133`).
  - **Quit OM Chat** appears only when the bridge has `quit` (`:148`).
- **Setup window states:** a kicker, title and detail; an optional step list
  (`done` ✓, `now` ●, `todo`); optional commands in code blocks; and action
  buttons whose labels come from the renderer's table (for example
  **Use my own OpenMarket…**, **Show manual steps**, **Back**, **Copy details
  for support**, **Quit**). Pressing any action except **Copy details
  for support** disables every button until the request settles
  (`setup-renderer.ts:203`, `:218-222`). **Copy details for support** returns
  earlier (`:206-216`): it disables nothing, and reads **Copied** for two
  seconds only when the copy succeeded.
- **Malformed state:** the window shows "Fixing things", "OM Chat setup state is
  unavailable." and "Quit OM Chat and reinstall the signed application.", with
  no buttons (`:162`).

## How to get to it (user POV)

- Crash screen: something in the desktop app fails to draw. The app reloads
  once by itself. If it fails again, the recovery card appears.
- Setup window: open the desktop app on a machine where OpenMarket is missing,
  out of date or broken. The setup window asks what to do, shows progress, and
  hands over to the chat when the service is ready.

## Driving it with control-om-chat

Neither screen has a fixture page. Both are driven on the `/rooms/` lane and
prove the renderer only. Agents never launch a visible Electron window.

**Crash screen.** Mount the boundary over any shell fixture page with the
page's own React and a child that throws. Set `window.omShell` before mounting:
the boundary reads the bridge when it renders. Seed the recovery key first, or
the boundary reloads the page.

```bash
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=room&alerts=quiet')"
agent-browser eval '(async()=>{sessionStorage.setItem("om.desktop.render-recovery.v1",String(Date.now()));window.__shellCalls=[];window.omShell={restartApp:()=>window.__shellCalls.push("restart"),quit:()=>window.__shellCalls.push("quit")};const names=performance.getEntriesByType("resource").map(e=>e.name);const dep=k=>names.find(n=>n.includes("/node_modules/.vite/deps/"+k+".js"));const rs=names.find(n=>n.includes("/packages/chat-ui/src/"));const root=rs.slice(0,rs.indexOf("/packages/chat-ui/src/"));const React=(await import(dep("react"))).default;const RDC=await import(dep("react-dom_client"));const {DesktopErrorBoundary}=await import(root+"/packages/chat-ui/src/components/DesktopErrorBoundary.tsx");const host=document.createElement("div");host.style.cssText="position:fixed;inset:0;z-index:99999;display:flex";document.body.appendChild(host);function Thrower(){throw new Error("boom")}(RDC.createRoot||RDC.default.createRoot)(host).render(React.createElement("div",{style:{flex:1,display:"flex",flexDirection:"column"}},React.createElement(DesktopErrorBoundary,null,React.createElement(Thrower))));return "mounted"})()'
agent-browser find role button click --name "Restart OM Chat"
agent-browser eval 'JSON.stringify(window.__shellCalls)'   # ["restart"]
```

For **Use Signed Bundled Interface**, mount with
`window.omShell = {usingLocalUi: true, requestBundledUiFallback: () => new Promise(() => {}), quit}`.
To watch the automatic retry, remove the recovery key and delete
`window.omShell` before mounting: the page reloads within about 250 ms and the
key is set afterwards.

**Setup window.** vite serves the renderer as a module
(`/rooms/desktop/src/setup/setup-renderer.ts`) and the window source as text
(`/rooms/desktop/src/setup/setup-window.ts?raw`). Open any same-origin `?raw`
page, read `SETUP_HTML` and `SETUP_CSS` out of the source, and rewrite the
document: inline the CSS in place of the `/setup.css` link, and in place of the
`/setup-renderer.js` script put a `window.omSetup` stub followed by the module
script. The stub is
`{getState, onState(cb), request(value) => Promise<boolean>}`; keep `onState`'s
callback to push later states. A state must carry exactly the keys
`actionLabels, actions, commands, detail, kicker, note, phase, revision, steps, title, v`
or the renderer shows the unavailable state (`setup-renderer.ts:66-117`).

The kept step file `run-artifacts/vomc-tools/steps-n1207.txt` holds both
recipes in full: blocks `n1207-desktop-crash-screen` and
`n1207-desktop-setup-renderer` (host `rooms`).

## Gotchas

- **These prove the renderers, not the desktop.** The Chromium process crash
  that main recovers, the setup window itself, its preload and IPC, and every
  real install, build or repair action need the Electron shell
  (`cd desktop && bun run probe` / `smoke`).
- The setup states in the step file carry the real copy from `main.ts:1181`
  and `:1195`, but the step list and the order of states are the recipe's own.
- **The crash card's secondary buttons are unreadable on the dark theme
  (product gap, found 2026-12-07).** **Try Interface Again** and **Quit OM
  Chat** keep `.btn`'s `--on-brand` ink and only swap the fill to
  `var(--bg-input)` (`DesktopErrorBoundary.tsx:128`, `:143`; `.btn` in
  `styles.css`). On the default dark theme both are `rgb(8, 10, 13)`, so each
  label draws at 1:1 contrast; on the light theme they read dark on
  `rgb(241, 243, 246)`. `DaemonRecovery.tsx:64` (**Quit OM Chat**) uses the
  same pattern; it was read from source, not driven.
- **Buttons can stay disabled after an action (product gap, found
  2026-12-07).** When a press is accepted, main publishes a state with no
  actions, resolves the waiting decision, and only then answers the request
  (`setup-window.ts:273-305`). A caller that shows its next state at once (for
  example **Show manual steps** → the manual route, `main.ts:1195`) publishes
  that state before the answer arrives, because `show()` publishes
  synchronously. The renderer draws the new state while still pending, so its
  buttons are disabled. When the answer arrives it re-renders only if the
  current revision is still the one that was pressed (`setup-renderer.ts:220-222`),
  so the new state's buttons stay disabled. On the lane, pushing revision 2
  before answering revision 1 left all four buttons disabled; a later push
  re-enabled them. The Electron message order was read from source, not
  observed.

### Verification record

**Last verified:** 2026-12-29 (nightly maintenance). **Product commit:** `d311d7da` (GitLab origin/main; rooms-client 0.131.0, built from its release commit; seven commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-28 apart from random values, dates, timing and the changes this guide now describes. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261229/r1/`.

**Previous record:** 2026-12-28 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-27 apart from random values, dates and timing. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261228/r1/`.

**Previous record:** 2026-12-27 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-26 apart from random values, dates and timing. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261227/r1/`.

**Previous record:** 2026-12-26 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-25 apart from random values, dates and timing. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261226/r1/`.

**Previous record:** 2026-12-25 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; three commits past `3e0ac28e`). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-24 apart from random values, timing and the differences named in the README pass note. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261225/r1/`.

**Previous record:** 2026-12-24 (nightly maintenance). **Product commit:** `3e0ac28e` (GitLab origin/main; rooms-client 0.127.0; one Helm commit past `24f28b9b`). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195, run-owned lanes), because the Aside CLI could not connect to its local daemon: 835 block runs, every block of this guide included. Against 2026-12-23 no step failed; the nine readings that differed are random stand-in values, sampled panel-exit frames and other timings. Two blocks that first misread while three streams ran together matched when re-run alone. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261224/r1/`.

**Previous record:** 2026-12-23 (nightly maintenance). **Product commit:** `24f28b9b` (GitLab origin/main; rooms-client 0.127.0; 11 commits past `6abe757d`). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 to 18193, `/chat/` 18194 and 18195, openscape 18196, run-owned lanes), because the Aside CLI could not reach its local daemon: 786 block runs, every block of this guide included. Against 2026-12-21 and 2026-12-22 no step failed for a product reason; blocks whose readings differed under load, or that the Chat Wrapped banner covered, matched when re-run alone without the banner, or differed only in random ids, sampled exit frames and timings. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261223/r1/`.

**Previous record:** 2026-12-21 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-20 pass). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes), because `aside guide` reported a newer CLI, which only the operator updates: 732 block runs, every block of this guide included. Against 2026-12-20 no step failed for a product reason; blocks whose readings differed under load matched when re-run alone. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261221/r1/`.

**Previous record:** 2026-12-20 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-19 pass). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes), because `aside guide` reported a newer CLI, which only the operator updates: 720 block runs, every block of this guide included. Against 2026-12-19 no step failed for a product reason. `n1216-first-crash-card` was repaired: the 250 ms reload had overtaken its probe under load, so the samples are now saved one by one (card painted at 108 ms with both lines, then the reload). **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261220/r1/`.

**Previous record:** 2026-12-19 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-18 pass). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes), because Aside could not inspect its windows all night: 706 block runs, every block of this guide included. Blocks whose page did not boot under load were re-run alone. Against 2026-12-18 and 2026-12-17 no step newly failed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261219/r1/`.

**Previous record:** 2026-12-18 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-17 pass). **Scope:** The full scripted re-drive, driven in Aside for the first time (`aside repl` through the step translator `vomc-tools/aside/aside-run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes, storage cleared per block). Every block ran, including those of this guide; the 13 blocks that need a network route or a file upload ran on agent-browser. Against 2026-12-17 no step newly failed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261218/r1/`.

**Previous record:** 2026-12-17 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; one commit past `3d43e5a7`, which adds `/compact`). **Scope:** The full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186, `/chat/` 18187, openscape 18188, run-owned lanes): all 546 block runs finished, including every block that belongs to this guide, with no new failing step against 2026-12-16. **Limitations:** The others are unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261217/r1/`.

**Previous record:** 2026-12-16 (nightly maintenance). **Product commit:** `3d43e5a7` (GitLab origin/main; rooms-client 0.127.0; one commit past `fc7e2301`, a Docker base-image digest with no source change). **Scope:** Corrected and driven (`/rooms/`): the crash card paints on the first crash, before the reload. The **Copy details for support** behaviour is corrected from source. Also the full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186, `/chat/` 18187, openscape 18188, run-owned lanes): all 459 block runs finished, including every block of this guide, and matched the 2026-12-15 logs step by step apart from last night's load failures, random stand-in values and sampled panel states. **Limitations:** Unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261216/r1/`.

**Previous record:** 2026-12-15 (nightly maintenance). **Product commit:** `fc7e2301` (GitLab origin/main; rooms-client 0.127.0; three commits past `5549214b`: the server-emoji who-reacted card heading (`d89aa5a2`, `82f04a65`) and whole-role picks in Create Topic (`fc7e2301`)). **Scope:** The full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187, openscape 18188, run-owned lanes). The machine ran at load 15–53, so pages that stayed unbooted were re-run alone (four passes, the later ones waiting for boot) until all 446 block runs had finished on this tree, including every block of this guide. Compared step by step with the 2026-12-14 logs: the same 25 known steps failed; the remaining differences were random stand-in values, sampled sheet and panel states, load races that matched when re-run alone, and the delta changes recorded in the README pass note. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261215/r1/`.

**Previous record:** 2026-12-14 (nightly maintenance). **Product commit:** `5549214b` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-13 pass). **Scope:** The full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18189 in two streams, `/chat/` 18190, openscape 18191, run-owned lanes). All 446 block runs finished, so every block of this guide ran tonight, including the per-night sub-feature blocks that the 2026-12-13 pass did not reach. Each step was compared with the 2026-12-11 logs, and the `n1212` blocks with the 2026-12-13 logs: 3146 steps identical, 531 numbers only, and nine other differences. Those were random custom-emoji stand-in code points and a UUID, three sampled sheet and panel-exit states, and two load races (`sealed-copy-approve` step 09 and `nav-core` step 45) that matched when re-run alone. The same 25 known steps failed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261214/r1/`.

**Previous record:** 2026-12-13 (nightly maintenance). **Product commit:** `5549214b` (GitLab origin/main; rooms-client 0.127.0; one commit past `d1f4be88`: dompurify 3.4.17 → 3.5.0, no source change). **Scope:** A time-boxed scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18189 in two streams, `/chat/` 18190, run-owned lanes), compared step by step with the 2026-12-11 logs. This guide's own blocks all ran. Over the 274 blocks that finished (440 ran on 2026-12-11), 1997 steps were identical and 338 differed only in numbers. The 20 other differences, in six blocks, came from pages that had not booted under load or from sampled panel-exit animation states. Re-running those six blocks alone matched 2026-12-11 apart from the samples. Every other failing step is a known one. **Limitations:** unchanged from the previous record. The older per-night sub-feature blocks that did not finish tonight keep their 2026-12-11 proof. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261213/r1/`.

**Previous record:** 2026-12-11 (nightly maintenance). **Product commit:** `d1f4be88` (GitLab origin/main; rooms-client 0.127.0; three commits past `00128c25`: who may create, move and delete roles (`05bc9354`), the pair scripts signing in through `/auth-v2` (`d1f4be88`), and a CI switch). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), then the `n1207`, `n1208`, `n1209`, `n1210`, motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-10 logs: apart from ids, sampled animation states and the random stand-in characters of custom emojis, nothing changed (streams 3011 steps identical, 16 numbers only, the same 24 known failing steps). **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261211/r1/`.

**Previous record:** 2026-12-10 (nightly maintenance). **Product commit:** `00128c25` (GitLab origin/main; rooms-client 0.127.0; three commits past `57781089`: the composer's cross-tab draft lease and ZKP-only password sign-in). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), then the `n1207`, `n1208`, `n1209`, motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-09 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261210/r1/`.

**Previous record:** 2026-12-09 (nightly maintenance). **Product commit:** `57781089` (GitLab origin/main; rooms-client 0.127.0; six commits past `86a37374`). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-08 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261209/r1/`.

**Previous record:** 2026-12-08 (nightly maintenance). **Product commit:** `86a37374` (GitLab origin/main; rooms-client 0.127.0). Its tree equals `d7dab2cd`, because `86a37374` reverts the 2026-12-07 redesign and its follow-ups. **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-07 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. The `n1207-desktop-crash-screen` and `n1207-desktop-setup-renderer` blocks matched the 2026-12-07 logs step for step. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261208/r1/`.

**Previous record:** 2026-12-07 (nightly maintenance). **Product commit:** `d7dab2cd` (GitLab origin/main; rooms-client 0.127.0; unchanged since the 2026-12-05 pass). **Scope:** `/rooms/` (18186). Crash screen (`n1207-desktop-crash-screen`): with the recovery key set, the card's text with **Restart OM Chat** and **Try Interface Again** and no reload; with a `restartApp`/`quit` bridge, **Restart OM Chat** and **Quit OM Chat** recorded `restart` and `quit`; with a local-UI bridge, **Use Signed Bundled Interface** → **Returning...** with all three buttons disabled; with no key, one automatic reload; on the dark theme the secondary buttons' text and fill both measured `rgb(8, 10, 13)` (product gap above). Setup window (`n1207-desktop-setup-renderer`): the dev-build decision (kicker, title, **Use my own OpenMarket…**, **Show manual steps**, **Quit**); a press disabled every button; the manual route with its steps and four commands; **Copy details for support** → **Copied** → back after two seconds; a malformed state → the unavailable copy; the stuck-disabled order above. **Limitations:** renderer only, no Electron; the screen-share control and the setup window's real states and actions are not driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261207/r1/`.
