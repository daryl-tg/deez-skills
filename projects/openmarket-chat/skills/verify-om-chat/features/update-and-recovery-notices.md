# Update and recovery notices

The app-level notices that are not about a message: the "a newer build is
ready" toast, the one-time ceremony that asks you to save your sealed
recovery code, and the desktop toasts shown while OM Chat cannot reach its
local service. The update toast is `UpdateNotice.tsx`, mounted at
`packages/chat-ui/src/components/Shell.tsx:4424`. The ceremony is
`RecoveryCeremonyDialog.tsx`, mounted at `Shell.tsx:4859-4873`. The connection
toasts come from `recoverConnection` in `Shell.tsx:2812-2852`.

## Sub-features

- **New version available** (`UpdateNotice.tsx:58-60`): a newer stamped
  bundle sits behind this origin. **Reload** reloads the page. Shell seeds the
  stamp from `staleBundleStamp` and subscribes to `subscribeToBundleStale`
  (`Shell.tsx:2891-2892`). Since `ed82906a` a failed lazy `import()`
  (`vite:preloadError`, `Shell.tsx:2907`) or a surface that throws
  (`LazySurface.tsx:248`) asks the origin at once through
  `checkForNewerBundle` (`src/lib/update-check.ts:109`,
  `apps/cloud/src/lib/update-check.ts:100`), so the toast can rise with no
  failure screen at all.
- **A surface a deploy broke** (`ed82906a`, `LazySurfaceError`,
  `LazySurface.tsx:515-593`): the block failure reads "<name> could not load",
  then "Your conversation is still connected. This surface can be loaded
  again." with **Try again** as the primary button and **Reload OM Chat** as
  the secondary. Once a newer build is known (`markBundleStale`) the same
  block switches in place to "OM Chat was updated. Reload to open it.", and
  the weights swap: **Reload OM Chat** primary, **Try again** secondary, same
  order. The anchored shape (a dialog's failed surface) always offers **Reload
  OM Chat** and appends the updated sentence when stale; no fixture seeds it.
- **Update ready** (`UpdateNotice.tsx:42-44`): a service worker is waiting.
  **Restart** posts `{type:"SKIP_WAITING"}` to it (`src/lib/pwa.ts:59`). This
  toast wins when both are present. Shell subscribes at `Shell.tsx:1538`.
- **Dismiss update notice** (`UpdateNotice.tsx:85-86`, title "Dismiss until
  the next update") remembers both the worker and the stamp in module memory
  (`:35-38`). A new stamp or a new worker raises the toast again.
- **Recovery-code ceremony**: an `alertdialog` titled **Save your recovery
  code** (`RecoveryCeremonyDialog.tsx:38-42`), shown when
  `session.recoveryCeremony && session.recoveryCodePending`. It shows the code
  in `[data-recovery-code]` and offers **Remind me later**, **Copy** and **I
  saved it**. Focus starts on **Copy** (`initialFocusRef`, `:42`), and a held
  Enter is swallowed (`:24-31`). **Copy** toasts "Recovery code copied"
  (`Shell.tsx:4865`). **I saved it** resolves `"saved"`; **Remind me later**
  resolves `"later"`, which raises the reminder with **Save it now** and
  **Dismiss recovery reminder** (`Shell.tsx:4381-4420`).
- **What starts the ceremony**: `session.noteSealedActivity({justSent:true})`
  (`session.ts:8885`) reads the secrets status, mints a code when none is
  saved, then sets `recoveryCodePending` and `recoveryCeremony`.
- **"Chat is unavailable"** (hosted `/chat/` only): the full-page screen when
  boot fails, with **Return to chart**.
- **Desktop connection toasts** (desktop shell only, through
  `window.omShell`):
  - When the connection failure is `client-update-required` or
    `protocol-update-required` (`lib/desktop-connection-failure.ts:53-54`), a
    shell on a local UI (`usingLocalUi`) first falls back to its bundled
    interface through `requestBundledUiFallback()`, with no toast
    (`Shell.tsx:2813-2820`). Any other shell shows the toast "OM Chat is checking for the signed update needed to reconnect"
    and `requestUpdateAction("checkNow")` (`Shell.tsx:2821-2822`).
  - Otherwise `requestDaemonRecovery` runs with reason `transport-terminal`
    (failed) or `transport-reconnecting` (`:2830-2831`). If it throws: "OM Chat
    could not check its local service. It will keep trying." (`:2844`).
  - The effect fires at once when the connection is `failed` and after 8 s
    otherwise (`:2853-2857`).

## How to get to it (user POV)

When a new build ships, a toast slides in: **New version available** with
**Reload**, or **Update ready** with **Restart** in the installed app. The
first time you send a sealed message without a saved recovery code, a dialog
asks you to save it. In the desktop app, if chat cannot connect, a toast says
what OM Chat is doing about it.

## Driving it with control-om-chat

Every block runs on `tools/visual/shell-fixture.html?view=room&alerts=quiet`
at 1440×900 with `vomc-tools/init/people.js` (the people directory stub) and
`vomc-tools/init/shim.js` (the session-capture shim that exposes
`window.__om`). No `alerts-notes.js` is needed on either host since
`6945438c`. Repaint after a seed with
`o.version = Number(o.version) + 1; o.closeConfirm()`. The blocks are in
`run-artifacts/vomc-tools/steps-n1129.txt`.

### Update toast (`n1129-update-notice`)

No build or stamped bundle is needed. Import the host's own modules in an
eval; the base is `/rooms/` or `/chat/`, read from `location.pathname`:

- `(await import(base + "src/lib/update-check.ts")).markBundleStale("b2b2b2b2")`
  raises the stale toast.
- `(await import(base + "src/lib/pwa.ts")).watchServiceWorkerRegistration({waiting:{postMessage: m => { window.__swPost = m }}, addEventListener(){}})`
  publishes a waiting worker.

Find the toast as the `.ui-toast` whose text has the headline. Drive
`button[aria-label="Dismiss update notice"]` and `.ui-toast button.btn`.

A correct product shows, on both hosts:

- After `markBundleStale`: **New version available** with **Reload** and
  **Dismiss update notice**, whose title is "Dismiss until the next update".
- Dismiss hides it. A new stamp (`c3c3c3c3`) shows it again.
- After the worker is published: one toast, "Update ready Restart". **New
  version available** is gone. Frame `32-update-restart-chat.png`.
- **Restart** posts `{"type":"SKIP_WAITING"}` and the page does not reload.
- Dismiss now hides both headlines. The next stamp (`d4d4d4d4`) raises **New
  version available** again, and **Reload** reloads the document (a
  `window.__marker` set before the click is gone after).

Not proved: the real stamp check against a served bundle and its 5 s / 20 s /
60 s ladder, and a real worker's `controllerchange` reload.

### A surface a deploy broke (`n1202-lazy-stale-copy`, added 2026-12-02)

`shell-fixture.html?view=friends&tab=blocked` (shim INIT) mounts the People
surface's failure block, `[data-lazy-surface-error="People"]`. A correct
product shows, on both hosts:

- Before: "People could not load", "Your conversation is still connected.
  This surface can be loaded again.", buttons `Try again` (`btn`) then
  `Reload OM Chat` (`btn secondary`).
- After `markBundleStale("b2b2b2b2")` (imported as above), with no reload:
  "People could not load", "OM Chat was updated. Reload to open it.", and
  the classes swap (`Try again` `btn secondary`, `Reload OM Chat` `btn`).

Driven 2026-12-02 at `f72bacbc`. Not proved: a real `vite:preloadError` and
the origin answering a newer stamp, and the anchored shape.

### Recovery-code ceremony (`n1129-recovery-ceremony`)

Seed through the shim:

- a clipboard stub: `Object.defineProperty(navigator, "clipboard", {value:{writeText: async t => { window.__clip = t }}, configurable:true})`
- `toast` replaced with a recorder (the fixture's own toast is a no-op)
- `resolveRecoveryCeremony = a => {…}` that records `a`, clears
  `recoveryCeremony`, and either clears `recoveryCodePending` and
  `recoveryNudge` (`"saved"`) or sets `recoveryNudge = true` (`"later"`)
- `recoveryCodePending = {code:"otter-maple-cinder-velvet-harbor-quill", rotated:false}`
  and `recoveryCeremony = true`

Drive the buttons **Copy**, **Remind me later**, then reseed and press **I
saved it**. A correct product shows, on both hosts:

- `[role=alertdialog]` with **Save your recovery code**, the code
  `otter-maple-cinder-velvet-harbor-quill`, buttons **Remind me later**,
  **Copy**, **I saved it**, and focus on **Copy**. Frame
  `31-recovery-ceremony-rooms.png`.
- **Copy** puts the code on the clipboard and toasts `success` "Recovery code
  copied".
- **Remind me later** records `later`, closes the dialog, and shows **Save it
  now** and **Dismiss recovery reminder**.
- After a reseed, **I saved it** records `saved` and closes the dialog.

### What starts the ceremony (`n1129-recovery-ceremony-trigger`)

`/rooms/` only. Add `vomc-tools/init/secrets.js` (a `/secrets/*` fetch stub
that picks a status from `?secretsSeed=`) and open
`shell-fixture.html?view=room&alerts=quiet&secretsSeed=nocode`. In an eval,
import `/rooms/packages/chat-ui/src/lib/session.ts`, set `__om.emit` to a
repaint and `recoveryCeremony = false`, then call
`ChatSession.prototype.noteSealedActivity.call(__om, {justSent:true})` and
wait 800 ms. A correct product sets `recoveryCeremony` to `true` and
`recoveryCodePending.code` to `otter-maple-cinder-velvet-harbor-quill` (the
stub's `recovery/mint` answer).

### Desktop connection toasts (`n1129-desktop-update-required-toast`)

Load `vomc-tools/init/omshell-recovery.js` before the first navigation. It
defines a `window.omShell` with `requestDaemonRecovery` (records
`recover:<reason>`, answers `{kind:"unavailable"}`), `requestUpdateAction`
(records `update:<action>`), `getUpdateStatus` and `onUpdateStatus`, and logs
to `window.__omShellCalls`. Open
`shell-fixture.html?view=room&alerts=quiet&connection=failed`.

1. Replace `__om.toast` with a recorder, then seed `connectionFailure =
   {kind:"client-update-required", detail:"rooms client upgrade required:
   minimum client build 99"}` and repaint.
2. Make `window.omShell.requestDaemonRecovery` reject, set
   `connectionFailure = null` and repaint.

A correct product shows, on both hosts:

- Before step 1, `__omShellCalls` already holds `recover:transport-terminal`
  from the failed-state effect.
- After step 1: `update:checkNow` and the toast `info` "OM Chat is checking
  for the signed update needed to reconnect".
- After step 2: the toast `warn` "OM Chat could not check its local service.
  It will keep trying."

This proves the renderer against a stub bridge. The signed update, the daemon
repair and the `ready` path that reloads the session need the desktop shell.

### "Chat is unavailable" on `/chat/` (added 2026-12-16)

When the hosted app cannot boot, `apps/cloud/src/App.tsx:447-449` shows
`UnavailableView` (`components/BootViews.tsx:237-257`): "Chat is unavailable",
the error or "Unable to connect to chat.", and a **Return to chart** link to
`/chart/`. One error is "Unable to refresh your account while offline."
(`App.tsx:173`). While it boots it shows "Connecting...". Both views were
mounted alone on both hosts (`n1216-unavailable-screen`); the boot paths that
lead there need a real account and were read from source.

### The hosted app's crash card (added 2026-12-17)

When `/chat/` hits a drawing error it cannot recover from, the page becomes
"Well, this is awkward", "Looks like OM Chat has crashed unexpectedly.", a
**Reload** button and "Ctrl+R also works" (`components/ErrorBoundary.tsx:26-52`,
mounted at `apps/cloud/src/main.tsx:48`). `/rooms/` does not mount it; the desktop
app has its own card in [desktop-crash-and-setup.md](desktop-crash-and-setup.md).
Driven 2026-12-17 on both hosts by mounting the boundary over a component that
throws (`n1217-hosted-crash-card`).

## Gotchas

- **The fixture's `toast` is a no-op outside the persona scene.** Replace
  `__om.toast` with a recorder before the action, or no toast can be read.
- **`recoveryCeremony` is not spelled out in the fixture.** It answers a truthy
  `INERT`, so `recoveryCodePending` alone would mount the dialog. Set
  `recoveryCeremony` explicitly, and set it to `false` before driving the real
  trigger.

### Verification record

**Last verified:** 2026-12-29 (nightly maintenance). **Product commit:** `d311d7da` (GitLab origin/main; rooms-client 0.131.0, built from its release commit; seven commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-28 apart from random values, dates, timing and the changes this guide now describes. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261229/r1/`.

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

**Previous record:** 2026-12-17 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; one commit past `3d43e5a7`, which adds `/compact`). **Scope:** New: the hosted app's crash card, mounted on both hosts. Also the full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186, `/chat/` 18187, openscape 18188, run-owned lanes): all 546 block runs finished, including every block that belongs to this guide, with no new failing step against 2026-12-16. **Limitations:** the new proofs use stub sessions, stores and fetch answers, so they cover what the app shows and sends, not the wire. The others are unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261217/r1/`.

**Previous record:** 2026-12-16 (nightly maintenance). **Product commit:** `3d43e5a7` (GitLab origin/main; rooms-client 0.127.0; one commit past `fc7e2301`, a Docker base-image digest with no source change). **Scope:** New: the hosted "Chat is unavailable" and "Connecting..." views, mounted on both hosts; the bundled-interface fallback is added from source. Also the full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186, `/chat/` 18187, openscape 18188, run-owned lanes): all 459 block runs finished, including every block of this guide, and matched the 2026-12-15 logs step by step apart from last night's load failures, random stand-in values and sampled panel states. **Limitations:** The boot failures that lead there. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261216/r1/`.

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

**Previous record:** 2026-12-02 (nightly maintenance). **Product commit:** `f72bacbc` (GitLab origin/main; 34 commits past `84f91cfb`: the channel topic in the header replacing alert Notes, custom emoji pictures, origin card, drawing in the box, compress and convert, Manage Emojis, DM message links, the stale lazy-surface copy). **Scope:** New tonight: the People failure block's stale copy and button weights before and after `markBundleStale`, on both hosts. The rest by the re-drive. **Limitations:** a real `vite:preloadError`, a served stamp and the anchored shape. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261202/r1/`.

**Previous record:** 2026-12-01 (nightly maintenance). **Product commit:** `84f91cfb` (GitLab origin/main; 13 commits past `49bc8c00`: custom server emojis, alert header Notes in both header kinds, the topic list's Resolved view, the Board article card). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-30 logs: apart from timing samples, date drift and flaky steps that also flip on a `49bc8c00` baseline, no step that passed then fails now. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261201/r1/`.

**Previous record:** 2026-11-30 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; no commits past the 2026-11-29 pass). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-29 logs at the same tree: apart from timing samples and date drift, no step that passed then fails now. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261130/r1/`.

**Previous record:** 2026-11-29 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; no commits past the 2026-11-28 pass). **Scope:** `/rooms/` (18186) and `/chat/` (18187): **New version available** with **Reload** and **Dismiss update notice**, re-raised by a new stamp; **Update ready** with **Restart** superseding it and posting `SKIP_WAITING`; dismiss of both; **Reload** reloading the page; the recovery ceremony with the code, focus on **Copy**, the clipboard write and "Recovery code copied", **Remind me later** to the reminder, and **I saved it**; the desktop toasts "OM Chat is checking for the signed update needed to reconnect" (with `update:checkNow`) and "OM Chat could not check its local service. It will keep trying." through `init/omshell-recovery.js`. `/rooms/` only: `noteSealedActivity` setting the ceremony from the `init/secrets.js` mint stub. **Limitations:** the stale stamp and the waiting worker are fed to the modules directly; the session fields, the clipboard, the toast and `window.omShell` are stubs. Not proved: the served-bundle stamp check, a real worker reload, **Save it now** and the reminder's dismiss, the trigger on `/chat/`, and the Electron update and daemon repair. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261129/r1/`.
