# Sign in

The sign-in card a person sees when OM Chat has no session: the password form
and the device-code door. It is `Login` in
`packages/chat-ui/src/components/Login.tsx:71`, shared by both hosts. The
device-code door is `DeviceCodeDoor` in the same file (`:319-490`). Each host
supplies its own `device-auth` and `voucher` modules through
`@openmarket/chat-host`: `/rooms/` calls `{auth}/api/v2/device-auth/code` and
`/token` (`src/lib/device-auth.ts:37`, `:56`), and `/chat/` calls
`{chatAuthApiUrl}/device-auth/code` and `/token`
(`apps/cloud/src/lib/device-auth.ts:37`, `:56`).

## Sub-features

- **Password form:** **Welcome back!**, the **EMAIL OR USERNAME** and
  **PASSWORD** fields, **Log In**, the line "Password sign-in only. Create an
  account or sign in by email code at openmarket.xyz.", and a link-styled
  button **Use a device code from your om terminal** when `allowDeviceCode` is
  on (`Login.tsx:262-279`).
- **Device code, requesting:** **Log in from your terminal**, "Approve this
  code where om is already logged in.", then "Requesting a code..." while the
  code request is in flight.
- **Device code, waiting:** the user code in large type, "In your terminal,
  run om login approve and enter the code, or open the authorize page on a
  signed-in browser." with a link **the authorize page** to the grant's
  `verificationUriComplete`, and "Waiting for approval...". The door polls
  `/token` every `max(2, interval)` seconds (`Login.tsx:355-392`).
- **Device code, approved:** "Approved! Connecting..." while the approved API
  key is exchanged for a chat voucher and a session connects.
- **Device code, expired:** "That code expired." with **Get a new code**, which
  requests a fresh code.
- **Device code, error:** the request's error (for example "device code request
  failed (500)") with **Try again**.
- **Back to password sign-in** leaves the door from every state.

## How to get to it (user POV)

Open OM Chat signed out. The card shows the password form. To sign in from a
terminal instead, press **Use a device code from your om terminal**, run
`om login approve` where om is signed in, and enter the code shown (or open
the authorize page in a signed-in browser). The card connects once the code is
approved.

## Driving it with control-om-chat

Neither shell fixture shows `Login`: both boot straight into a stub session.
Mount the real component over a fixture page with the page's own React, and
answer the auth endpoints from an init script.

`run-artifacts/vomc-tools/init/device-auth.js` replaces `window.fetch` through
a getter and setter, so it survives the fixture assigning `window.fetch`. It
answers any URL ending in `/device-auth/code` or `/device-auth/token` on either
host, holds `/chat-voucher` forever (so "Approved! Connecting..." stays on
screen), and reads its behaviour from `window.__dc.mode`:
`{code: "ok" | "fail" | "hold", token: "pending" | "approved" | "expired"}`.
It records each call in `window.__dc.calls`.

```bash
agent-browser --init-script "$VOMC_TOOLS/init/device-auth.js" open about:blank
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=room&alerts=quiet')"
agent-browser eval '(async()=>{const names=performance.getEntriesByType("resource").map(e=>e.name);const dep=k=>names.find(n=>n.includes("/node_modules/.vite/deps/"+k+".js"));const rs=names.find(n=>n.includes("/packages/chat-ui/src/"));const root=rs.slice(0,rs.indexOf("/packages/chat-ui/src/"));const React=(await import(dep("react"))).default;const RDC=await import(dep("react-dom_client"));const {Login}=await import(root+"/packages/chat-ui/src/components/Login.tsx");if(window.__vroot)window.__vroot.unmount();let host=document.getElementById("vomc-mount");if(host)host.remove();host=document.createElement("div");host.id="vomc-mount";host.style.cssText="position:fixed;inset:0;z-index:99999;background:var(--bg-primary,#111);display:flex;align-items:center;justify-content:center";document.body.appendChild(host);window.__connected=[];window.__vroot=(RDC.createRoot||RDC.default.createRoot)(host);window.__vroot.render(React.createElement("div",{style:{width:480,display:"flex"}},React.createElement(Login,{initialError:null,onConnected:()=>window.__connected.push(1),allowDeviceCode:true})));return "mounted"})()'
agent-browser find role button click --name "Use a device code from your om terminal"
agent-browser eval '(()=>{window.__dc.mode={code:"ok",token:"approved"};return 1})()'
```

- Take React from the page's own resource list. A second copy of React breaks
  hooks. The vite deps module for `react-dom/client` has `createRoot` only on
  its `default` export.
- The same mount works on `/chat/`: the import root resolves to
  `/chat/@fs/<tree>`, and the host's own `device-auth` module is used.
- Unmount the previous root (`window.__vroot.unmount()`) before mounting again,
  or the old door keeps polling.
- The kept step file `run-artifacts/vomc-tools/steps-n1207.txt`, block
  `n1207-device-code-door` (host `both`), drives every state above in order.

## Gotchas

- **This proves the card, not the boot.** The hosted boot decision
  (`apps/cloud/src/App.tsx`: platform access, `hasInternalPlatformAccount`, the
  voucher mint and `ChatSession.connect`) and the hand-off to `onConnected` need
  real auth and a relay. The hosted sign-in and boot row in the README stays
  pending.
- The poll waits at least 2 s, so read the next state no sooner than about
  2.5 s after a mode change.
- `/token` answers `200` with a `status` field (`pending`, `approved`,
  `slow_down`, `expired`). A non-2xx reply is an error state, not "pending".

### Verification record

**Last verified:** 2026-12-09 (nightly maintenance). **Product commit:** `57781089` (GitLab origin/main; rooms-client 0.127.0; six commits past `86a37374`). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-08 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261209/r1/`.

**Previous record:** 2026-12-08 (nightly maintenance). **Product commit:** `86a37374` (GitLab origin/main; rooms-client 0.127.0). Its tree equals `d7dab2cd`, because `86a37374` reverts the 2026-12-07 redesign and its follow-ups. **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-07 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. The `n1207-device-code-door` block matched the 2026-12-07 log step for step on both hosts. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261208/r1/`.

**Previous record:** 2026-12-07 (nightly maintenance). **Product commit:** `d7dab2cd` (GitLab origin/main; rooms-client 0.127.0; unchanged since the 2026-12-05 pass). **Scope:** `n1207-device-code-door` on `/rooms/` (18186) and `/chat/` (18187), identical on both: the password form; **Use a device code from your om terminal** → ABCD-1234, **the authorize page** → the grant's `verificationUriComplete`, "Waiting for approval..."; an approved poll → "Approved! Connecting..." with the voucher mint requested; an expired poll → "That code expired." and **Get a new code** → a fresh code; a failed code request → "device code request failed (500)" and **Try again** → "Requesting a code..."; **Back to password sign-in** → the form. **Limitations:** the component is mounted standalone over a fixture page; the hosted boot decision, the entitlement gate and the connect hand-off are not driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261207/r1/`.
