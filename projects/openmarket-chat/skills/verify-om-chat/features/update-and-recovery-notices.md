# Update and recovery notices

The app-level notices that are not about a message: the "a newer build is
ready" toast, the one-time ceremony that asks you to save your sealed
recovery code, and the desktop toasts shown while OM Chat cannot reach its
local service. The update toast is `UpdateNotice.tsx`, mounted at
`packages/chat-ui/src/components/Shell.tsx:4362`. The ceremony is
`RecoveryCeremonyDialog.tsx`, mounted at `Shell.tsx:4796-4810`. The connection
toasts come from `recoverConnection` in `Shell.tsx:2755-2795`.

## Sub-features

- **New version available** (`UpdateNotice.tsx:58-60`): a newer stamped
  bundle sits behind this origin. **Reload** reloads the page. Shell seeds the
  stamp from `staleBundleStamp` and subscribes to `subscribeToBundleStale`
  (`Shell.tsx:2834-2835`).
- **Update ready** (`UpdateNotice.tsx:42-44`): a service worker is waiting.
  **Restart** posts `{type:"SKIP_WAITING"}` to it (`src/lib/pwa.ts:59`). This
  toast wins when both are present. Shell subscribes at `Shell.tsx:1484`.
- **Dismiss update notice** (`UpdateNotice.tsx:85-86`, title "Dismiss until
  the next update") remembers both the worker and the stamp in module memory
  (`:35-38`). A new stamp or a new worker raises the toast again.
- **Recovery-code ceremony**: an `alertdialog` titled **Save your recovery
  code** (`RecoveryCeremonyDialog.tsx:38-42`), shown when
  `session.recoveryCeremony && session.recoveryCodePending`. It shows the code
  in `[data-recovery-code]` and offers **Remind me later**, **Copy** and **I
  saved it**. Focus starts on **Copy** (`initialFocusRef`, `:42`), and a held
  Enter is swallowed (`:24-31`). **Copy** toasts "Recovery code copied"
  (`Shell.tsx:4802`). **I saved it** resolves `"saved"`; **Remind me later**
  resolves `"later"`, which raises the reminder with **Save it now** and
  **Dismiss recovery reminder** (`Shell.tsx:4319-4358`).
- **What starts the ceremony**: `session.noteSealedActivity({justSent:true})`
  (`session.ts:8735`) reads the secrets status, mints a code when none is
  saved, then sets `recoveryCodePending` and `recoveryCeremony`.
- **Desktop connection toasts** (desktop shell only, through
  `window.omShell`):
  - When the connection failure is `client-update-required` or
    `protocol-update-required` (`lib/desktop-connection-failure.ts:53-54`),
    the toast "OM Chat is checking for the signed update needed to reconnect"
    and `requestUpdateAction("checkNow")` (`Shell.tsx:2764-2765`).
  - Otherwise `requestDaemonRecovery` runs with reason `transport-terminal`
    (failed) or `transport-reconnecting` (`:2773-2774`). If it throws: "OM Chat
    could not check its local service. It will keep trying." (`:2787`).
  - The effect fires at once when the connection is `failed` and after 8 s
    otherwise (`:2796-2800`).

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
`window.__om`). The step runner adds `vomc-tools/init/alerts-notes.js` to
every session; only the `/chat/` fixture still needs it (see
[alerts.md](alerts.md), Gotchas). Repaint after a seed with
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

## Gotchas

- **The fixture's `toast` is a no-op outside the persona scene.** Replace
  `__om.toast` with a recorder before the action, or no toast can be read.
- **`recoveryCeremony` is not spelled out in the fixture.** It answers a truthy
  `INERT`, so `recoveryCodePending` alone would mount the dialog. Set
  `recoveryCeremony` explicitly, and set it to `false` before driving the real
  trigger.

### Verification record

**Last verified:** 2026-12-01 (nightly maintenance). **Product commit:** `84f91cfb` (GitLab origin/main; 13 commits past `49bc8c00`: custom server emojis, alert header Notes in both header kinds, the topic list's Resolved view, the Board article card). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-30 logs: apart from timing samples, date drift and flaky steps that also flip on a `49bc8c00` baseline, no step that passed then fails now. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261201/r1/`.

**Previous record:** 2026-11-30 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; no commits past the 2026-11-29 pass). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-29 logs at the same tree: apart from timing samples and date drift, no step that passed then fails now. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261130/r1/`.

**Previous record:** 2026-11-29 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; no commits past the 2026-11-28 pass). **Scope:** `/rooms/` (18186) and `/chat/` (18187): **New version available** with **Reload** and **Dismiss update notice**, re-raised by a new stamp; **Update ready** with **Restart** superseding it and posting `SKIP_WAITING`; dismiss of both; **Reload** reloading the page; the recovery ceremony with the code, focus on **Copy**, the clipboard write and "Recovery code copied", **Remind me later** to the reminder, and **I saved it**; the desktop toasts "OM Chat is checking for the signed update needed to reconnect" (with `update:checkNow`) and "OM Chat could not check its local service. It will keep trying." through `init/omshell-recovery.js`. `/rooms/` only: `noteSealedActivity` setting the ceremony from the `init/secrets.js` mint stub. **Limitations:** the stale stamp and the waiting worker are fed to the modules directly; the session fields, the clipboard, the toast and `window.omShell` are stubs. Not proved: the served-bundle stamp check, a real worker reload, **Save it now** and the reminder's dismiss, the trigger on `/chat/`, and the Electron update and daemon repair. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261129/r1/`.
