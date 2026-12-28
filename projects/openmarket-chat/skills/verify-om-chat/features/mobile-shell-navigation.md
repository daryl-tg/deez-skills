# Mobile shell navigation

The phone-width information architecture: five labelled roots, one pane at a
time, one Back to the owning root. Mobile is the **same bundle rendered
responsively**, not a separate app — so every mobile claim is a claim about the
web bundle at a narrow viewport.

## Sub-features

- The five-root tab bar: Home, Chats, Spaces, Library, om.
- One-pane contract: a root shows a list; opening an item replaces it with a
  detail pane. No tab bar beside conversation detail.
- One **Back** control per detail, returning to the owning root.
- Session-owned restoration: reopening a detail restores its tape position and
  its draft.
- Touch-target floor (44px) and control reachability inside scroll clips.
- Takeovers: the doc pane, the settings shell and the om session list open as
  `[data-mobile-takeover]` dialogs with one Close or Back control each.
- Keyboard-inset behavior when the on-screen keyboard is up.

## How to get to it (user POV)

On a phone you get a tab bar along the bottom with five destinations. Tapping
**Chats** lists your conversations. Tapping one opens it full-screen with a
**Back to Chats** control at the top — the tab bar gets out of the way. Going
back returns you to the list where you left it.

## Driving it with control-om-chat

```bash
export AGENT_BROWSER_SESSION=verify-mobile
agent-browser set viewport 390 844
agent-browser open "$(control-om-chat url \
  'tools/visual/shell-fixture.html?view=home&alerts=quiet')"
```

The widths the navigation suite gates at are **320, 360, 390, 430, 768**. Drive
the matrix, not just 390 — 320 is where controls overflow their clips. Other
mobile suites in the repo use a shorter list (320, 360, 390, 430, no 768), so
match the suite you are defending rather than assuming one canonical matrix.

Handles that resolve today:

```bash
agent-browser find role button click --name "Chats"   --exact
agent-browser find role button click --name "Spaces"  --exact
agent-browser find role button click --name "Library" --exact
agent-browser find role button click --name "om"      --exact
agent-browser find role treeitem click --name "Direct message with ana, 2 unread"
agent-browser find role button click --name "Back to Chats"
```

The tab bar itself is `navigation` named **"Mobile navigation"**; scope to it
when a label is ambiguous.

The one-pane contract is checkable directly, and this is the assertion worth
capturing:

```bash
# On a root: exactly one root marker, zero detail markers, no Back control.
agent-browser eval 'document.querySelector("[data-mobile-root]")?.getAttribute("data-mobile-root")'
agent-browser eval 'document.querySelectorAll("[data-mobile-detail]").length'   # 0 on a root, 1 in a detail

# In a detail: exactly one Back, and the tab bar is gone.
agent-browser snapshot -c | grep -iE 'Back|Mobile navigation'
```

Useful modifiers: `?keyboard=<px>` raises a simulated keyboard inset,
`?text=200` doubles the root font size, `?bulk=120` loads a long tape,
`?draft=<text>` seeds a composer draft so restoration is observable.

### Takeovers: doc pane, settings shell, om conversations (added 2026-11-01)

At 768 px and below (`lib/viewport.ts:10`: `MOBILE_QUERY` is `(max-width: 768px)`,
so 768 itself is mobile and shows the tab bar) three surfaces leave the
one-pane detail path and open as a `[data-mobile-takeover]` dialog instead.
Each was driven at 390×844 on `/rooms/` at `936f5b64`:

| Route | Takeover | Proof |
|---|---|---|
| `shell-fixture.html?view=room&doc=journal&alerts=quiet` | The doc pane (`DocPane.tsx:1064-1080`) | `[role=dialog][aria-modal=true][data-mobile-takeover][data-mobile-presentation="takeover"]` named after the note (**2026-08-07**), a `[data-doc-pane-header]` with **Close document**, the tab bar gone. **Close document** removes the dialog and the room stays the `[data-mobile-detail]`. |
| `shell-fixture.html?view=settings&settingsPage=account&alerts=quiet` | The settings shell (`settings/SettingsShell.tsx:212-252`) | `[data-settings-presentation="takeover"][data-mobile-takeover]`, role `dialog` **Settings**, class `is-page` with heading **My Account** and a **Back to settings** button. **Back to settings** flips the class to `is-index`, shows the 20-item nav and the `.settings-mobile-header` with **Close settings**, which closes the dialog back to `#/room/ops`. The room's own **Back to Spaces** is also on screen, so match **Back to settings** exactly. |
| `shell-fixture.html?view=agent&omSessions=drafts&alerts=quiet` with the `**/healthz*` route stub installed first | The om session rail (`AgentSessionRail.tsx:1150-1159`) | The header button **Open om conversations** (`title` **Chats**) appears only on the `om` root with the rail closed. It opens a dialog whose header reads **Chat** / **Shared with your om TUI**, class `ui-mobile-surface om-session-mobile`, leading control `[data-mobile-surface-leading="close"]` named **Back to conversation**, listing the seeded sessions. **Back to conversation** removes it. |

Without the health stub the om root renders its not-running state and the
opener never mounts; with it, the session list is the one Your om takeover the
fixture lane reaches. The om **settings** and **watches** variant of **Back to
conversation** (not a takeover) still needs the same stub plus the rail.

## Gotchas

- Viewport is `agent-browser set viewport <w> <h>`. There is no bare
  `viewport` command; it fails with "Unknown command" and leaves you at
  1280×633, which is not a phone.
- The root marker is `[data-mobile-root="<root>"]` and detail is
  `[data-mobile-detail]` — attribute selectors, not roles. Quote them carefully
  through the shell.
- **`[data-mobile-detail]` does not cover every detail.** It is set only for
  `room`, `dm`, `world`, `todos` (the Projects page) and `todo` (a ticket;
  `mobileConversation`, `packages/chat-ui/src/components/Shell.tsx:486-497`; `todos` and
  `todo` read back at 390×844 on both hosts, 2026-12-27, `n1227o-mobile-projects-detail`
  and `n1227e-mobile-detail-projects`). Library notes and settings open through a
  different full-screen path marked `[data-mobile-takeover]`. Four files set
  that attribute independently on their own root — `Panel.tsx`,
  `MobileSurface.tsx`, `DocPane.tsx` and `SettingsShell.tsx`. It is a shared
  naming convention, not one component delegating to another, so do not go
  hunting for the wrapper that stamps it. Asserting
  `[data-mobile-detail].length === 1` there reads 0 while the UI is correctly
  in a one-pane detail — check the takeover marker instead.
- **The om root is not a takeover.** `agent` and `agents` both classify to the
  `om` root tab, and that surface renders inside the root card with the tab bar
  still mounted — no Back control, no `[data-mobile-takeover]` anywhere in
  `AgentPane` or `AgentCenterPane`. The per-agent detail panel went away in
  Agent Center v6, so there is no om thread left to take the screen; an
  individual agent DM is an ordinary `dm` detail.
- The Open World tab is **not** a sixth root. It classifies under **Spaces**,
  so the tab bar stays five.
- Switching roots does **not** always change the URL hash meaningfully
  (`Chats` lands on `#/`). Assert the DOM marker, not the route, for root
  switches — the route *is* reliable for detail opens.
- A "one Back" assertion must allow three spellings: `Back`, `Back to X`, and
  `Back to conversation`. The third comes from the om surface, and it has two
  different shapes, which is why a blanket count of Back controls misleads:
  - Opening om **settings** or **watches** from inside Your om renders a
    `Back to conversation` control that is *not* gated on `useIsMobile()`, so it
    appears at phone width too — no takeover, no detail marker, still inside the
    om root card with the tab bar mounted.
  - Opening the session list (the button named **"Open om conversations"**,
    title "Chats", `AgentPane.tsx:327`) renders a control with the same
    accessible name that
    behaves the opposite way: it **is** gated on `useIsMobile()` and **does**
    render as a `[data-mobile-takeover]` dialog, the name belonging to a close
    icon rather than to visible text (`AgentSessionRail.tsx` via
    `MobileTakeover`).

  Without the `**/healthz*` route stub Your om is stuck on its not-running
  empty state ([om-and-agents.md](om-and-agents.md)) and neither mounts. With
  the stub, the session-list takeover is reachable in the fixture (see the
  Takeovers section); the settings/watches variant still needs the stub and
  then **Watches** from inside that takeover ([your-om-watches.md](your-om-watches.md)).
- This is the phone-width **web** UI, and a green matrix here is a
  `web-bundle` claim only. Since `3c9cbf7b` this repo has no native app: the
  Capacitor iOS/Android shell, `docs/mobile-native-release-checklist.md` and
  (`e807aca7`) the `om:native-back` hardware-Back listener in `Shell.tsx` are
  gone. The store app is the separate Expo app in `openmarket-chat-app`,
  proved with `verify-openfloor`, not here. There is no native Back to drive.

### Verification record

**Last verified:** 2026-12-29 (nightly maintenance). **Product commit:** `d311d7da` (GitLab origin/main; rooms-client 0.131.0, built from its release commit; seven commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-28 apart from random values, dates, timing and the changes this guide now describes. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261229/r1/`.

**Previous record:** 2026-12-28 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-27 apart from random values, dates and timing. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261228/r1/`.

**Previous record:** 2026-12-27 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** New at 390×844 on both hosts: the Projects page and a ticket as phone details (`n1227o-mobile-projects-detail`, `n1227e-mobile-detail-projects`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-26 apart from random values, dates and timing. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261227/r1/`.

**Previous record:** 2026-12-26 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-25 apart from random values, dates and timing. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261226/r1/`.

**Previous record:** 2026-12-25 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; three commits past `3e0ac28e`). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-24 apart from random values, timing and the differences named in the README pass note. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261225/r1/`.

**Previous record:** 2026-12-24 (nightly maintenance). **Product commit:** `3e0ac28e` (GitLab origin/main; rooms-client 0.127.0; one Helm commit past `24f28b9b`). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195, run-owned lanes), because the Aside CLI could not connect to its local daemon: 835 block runs, every block of this guide included. Against 2026-12-23 no step failed; the nine readings that differed are random stand-in values, sampled panel-exit frames and other timings. Two blocks that first misread while three streams ran together matched when re-run alone. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261224/r1/`.

**Previous record:** 2026-12-23 (nightly maintenance). **Product commit:** `24f28b9b` (GitLab origin/main; rooms-client 0.127.0; 11 commits past `6abe757d`). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 to 18193, `/chat/` 18194 and 18195, openscape 18196, run-owned lanes), because the Aside CLI could not reach its local daemon: 786 block runs, every block of this guide included. Against 2026-12-21 and 2026-12-22 no step failed for a product reason; blocks whose readings differed under load, or that the Chat Wrapped banner covered, matched when re-run alone without the banner, or differed only in random ids, sampled exit frames and timings. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261223/r1/`.

**Previous record:** 2026-12-21 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-20 pass). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes), because `aside guide` reported a newer CLI, which only the operator updates: 732 block runs, every block of this guide included. Against 2026-12-20 no step failed for a product reason; blocks whose readings differed under load matched when re-run alone. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261221/r1/`.

**Previous record:** 2026-12-20 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-19 pass). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes), because `aside guide` reported a newer CLI, which only the operator updates: 720 block runs, every block of this guide included. Against 2026-12-19 no step failed for a product reason. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261220/r1/`.

**Previous record:** 2026-12-19 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-18 pass). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes), because Aside could not inspect its windows all night: 706 block runs, every block of this guide included. Blocks whose page did not boot under load were re-run alone. Against 2026-12-18 and 2026-12-17 no step newly failed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261219/r1/`.

**Previous record:** 2026-12-18 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-17 pass). **Scope:** The full scripted re-drive, driven in Aside for the first time (`aside repl` through the step translator `vomc-tools/aside/aside-run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes, storage cleared per block). Every block ran, including those of this guide; the 13 blocks that need a network route or a file upload ran on agent-browser. Against 2026-12-17 no step newly failed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261218/r1/`.

**Previous record:** 2026-12-17 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; one commit past `3d43e5a7`, which adds `/compact`). **Scope:** The full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186, `/chat/` 18187, openscape 18188, run-owned lanes): all 546 block runs finished, including every block that belongs to this guide, with no new failing step against 2026-12-16. **Limitations:** The others are unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261217/r1/`.

**Previous record:** 2026-12-16 (nightly maintenance). **Product commit:** `3d43e5a7` (GitLab origin/main; rooms-client 0.127.0; one commit past `fc7e2301`, a Docker base-image digest with no source change). **Scope:** The full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186, `/chat/` 18187, openscape 18188, run-owned lanes): all 459 block runs finished, including every block of this guide, and matched the 2026-12-15 logs step by step apart from last night's load failures, random stand-in values and sampled panel states. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261216/r1/`.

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

**Previous record:** 2026-11-26 (nightly maintenance). **Product commit:** `0f3fd22c` (GitLab origin/main; rooms-client 0.125.0; 7 commits past `557ee9ed`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time; two read-only judges compared every result with its expectation and each flagged block was re-run alone. This guide's source did not change in the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261126/r1/`.

**Previous record:** 2026-11-25 (nightly maintenance). **Product commit:** `557ee9ed` (GitLab origin/main; rooms-client 0.125.0; 11 commits past `9c697d6e`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time; every failing step was re-run alone and compared with this guide. This guide's source did not change in the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261125/r1/`.

**Previous record:** 2026-11-24 (nightly maintenance). **Product commit:** `9c697d6e` (GitLab origin/main; rooms-client 0.125.0; 22 commits past `4b6f42b4`). **Scope:** the scripted core-path re-drive of this guide's recipes (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world); every failed or disagreeing step was re-run alone. This guide's source did not change in the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261124/r1/`.

**Previous record:** 2026-11-22 (nightly maintenance). **Product commit:** `4b6f42b4` (GitLab origin/main; rooms-client 0.124.0; one commit past `84e88e56`). **Scope:** `/rooms/` (18186) at 390×844: the five roots through the tab bar (home, chats, spaces, library, om); a DM as a detail with **Back to Chats** and no tab bar; a `draft=keepme` draft kept across leaving and reopening the DM; the doc takeover and **Close document**; the Settings takeover, **Back to settings** (`is-index`) and **Close settings**. At 320×700 with `text=200` the five tab buttons measured 56 px tall. **Limitations:** `keyboard=<px>`, the om session-rail takeover and the 360, 430 and 768 widths were not driven tonight; nothing on `/chat/`. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261122/r1/`.

**Previous record:** 2026-11-09 (nightly maintenance). **Product commit:** `82390825` (GitLab origin/main; rooms-client 0.114.0; 49 commits past `08fe407b`). **Scope:** `/rooms/` and `/chat/` at 390×844, with the people stub: `[data-mobile-detail]` mounted with 16 rows. **Limitations:** gesture navigation not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261109/r1/`.

**Previous record:** 2026-11-08 (nightly maintenance). **Product commit:** `08fe407b` (GitLab origin/main; rooms-client 0.112.0; unchanged since the 2026-11-07 pass). **Scope:** `/rooms/` (18183) at 390×844 `view=room`: `[data-mobile-detail]` mounted. **Limitations:** `/chat/` not re-driven at phone width. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261108/r1/`.

**Previous record:** 2026-11-07 (nightly maintenance). **Product commit:** `08fe407b` (GitLab origin/main; rooms-client 0.112.0; 89 commits past `ea399e62`). **Scope:** `/rooms/` (18180) at 390×844 `view=room` mounts `[data-mobile-detail]`. **Limitations:** tab-bar doors only by the route smoke. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261107/r1/`.

**Previous record:** 2026-11-06 (nightly maintenance). **Product commit:** `ea399e62` (GitLab origin/main; rooms-client 0.111.0; 74 commits past `873a57ce`). **Scope:** `/rooms/` (18180) at 390×844 `view=room` mounts `[data-mobile-detail]`; the phone sheet is in [menu-select-and-phone-sheet.md](menu-select-and-phone-sheet.md). **Limitations:** tab-bar doors only by the route smoke. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261106/r1/`.

**Previous record:** 2026-11-05 (nightly maintenance). **Product commit:** `873a57ce` (GitLab origin/main; rooms-client 0.109.1; 17 commits past `ce14d4ba`). **Scope:** `/rooms/` (18170) at 390×844, sized before the first navigation: `view=room` renders `[data-mobile-detail]`. **Limitations:** the tab bar, takeovers and touch paths were not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261105/r1/` (`42`).

**Previous record:** 2026-11-04 (nightly maintenance). **Product commit:** `ce14d4ba` (GitLab origin/main; rooms-client 0.109.1; 16 commits past `ba4389e7`). **Scope:** `/rooms/` (18160) at 390×844 in a session sized before the first navigation: `?view=room` mounts `[data-mobile-detail]`; the Voice page keeps seven 46 px rows with no sideways scroll. **Limitations:** the tab bar, takeovers and touch paths were not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261104/r1/` (`mobile-01`, `mobile-02-voice`).

**Previous record:** 2026-11-03 (nightly maintenance). **Product commit:** `ba4389e7` (GitLab origin/main; rooms-client 0.108.0; one CI-only commit past `3f8f24bc`). **Scope:** `/rooms/` (18143) and `/chat/` (18144) at 390×844: `[data-mobile-root]` home → spaces / library / om / chats; the ana DM detail (one detail, no tab bar, **Back to Chats**) and back; 320, 360, 430 and 768 keep the tab bar with no horizontal overflow (768 is mobile, since `MOBILE_QUERY` is inclusive); the doc takeover (**2026-08-07**) and the settings takeover on both hosts; `/rooms/` **Open om conversations** mounts a `[data-mobile-takeover]` `dialog` with the health stub. **Limitations:** the om takeover's content and **Back to conversation** were not re-read; the 2026-11-01 record stands. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261103/r1/` (`mob-*`).

**Previous record:** 2026-11-02 (nightly maintenance). **Product commit:** `3f8f24bc` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18137) and `/chat/` (18138) at 390×844: `?view=home` → `[data-mobile-root="home"]` with **Mobile navigation** (Home, Chats, Spaces, Library, om); `?view=room` is a detail (`[data-mobile-detail]` 1, **Back to Spaces**, no tab bar); `doc=journal` → the doc takeover dialog (`aria-modal`, `data-mobile-presentation="takeover"`, named **2026-08-07**); the settings shell takeover `is-page` → **Back to settings** → `is-index` with **Close settings** (both hosts); with the `**/healthz*` stub `?view=agent&omSessions=drafts` → **Open om conversations** → the **Chat** takeover dialog (`/rooms/`). **Limitations:** the 390 room detail has no sidebar, so open a topic from the Spaces root; the width matrix (320/360/430/768) was not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261102/r1/`.

**Previous record:** 2026-11-01 (nightly maintenance). **Product commit:** `936f5b64` (GitLab origin/main; rooms-client 0.108.0). **Scope:** 390×844 on `/rooms/` (18137) and `/chat/` (18138): `?view=home` → **Chats** (`data-mobile-root="chats"`, five tabs) → **Direct message with ana, 2 unread** (`#/dm/ana` and `/chat/dm/ana`, one `[data-mobile-detail]`, bar gone, one **Back to Chats**) → back to `chats`. The three takeovers on `/rooms/`: the doc pane dialog **2026-08-07** with **Close document**; the settings shell `is-page` **My Account** → **Back to settings** → `is-index` → **Close settings**; and, with the `**/healthz*` stub, **Open om conversations** → the **Chat** / **Shared with your om TUI** dialog → **Back to conversation**. **Limitations:** other widths, Spaces detail, the takeovers on `/chat/`, the om settings/watches **Back to conversation** variant. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261101/r1/` (`mobile-01` to `mobile-05`, `chat-16`).

**Previous record:** 2026-10-31 (nightly maintenance). **Product commit:** `936f5b64` (GitLab origin/main; rooms-client 0.108.0). **Scope:** 390×844 on `/rooms/` (18135) and `/chat/` (18136): `?view=home` → **Chats** gave `data-mobile-root="chats"` with the five-tab **Mobile navigation**; **Direct message with ana, 2 unread** → `#/dm/ana` (`/chat/dm/ana`), one `[data-mobile-detail]`, the bar gone and one **Back to Chats**; **Back to Chats** restored `chats` and the bar. **Limitations:** Other widths, Spaces detail, the om root detail and the takeovers (`MobileSurface.tsx`). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261031/r1/`.

**Previous record:** 2026-10-30 (scheduled maintenance). **Product commit:** `47cb13bf` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/chat/` at 390×844 on `?view=home`: **Chats** / **Spaces** / **Library** / **om** tabs, **Chats** → **Direct message with ana, 2 unread** → `/chat/dm/ana` with `[data-mobile-detail]` and no tab bar, **Back to Chats** → `[data-mobile-root]`. **Limitations:** `/rooms/` mobile was not re-driven this pass (nightly 2026-10-29 stands). Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261030/r1/` (frame 08).

**Previous record:** 2026-10-29 (nightly maintenance). **Product commit:** `cdfb1b0f` (origin/main; rooms-client 0.108.0). **Scope:** At 390×844 on `/rooms/` and `/chat/`: `?view=home` showed the tab bar Home, Chats, Spaces, Library and om. **Chats** moved `data-mobile-root` to `chats`. **Direct message with dax** gave `data-mobile-detail=dm` (`#/dm/dax`, `/chat/dm/dax`), with the tab bar hidden and exactly one Back, **Back to Chats**. Pressing it returned to the `chats` root with the tab bar. **Limitations:** Other widths, Spaces detail and takeovers not driven; there is no native Back any more (`e807aca7`). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261029/r1/` (frames 25–27, 65).

**Previous record:** 2026-10-28 (nightly maintenance). **Product commit:** `2dd7aad1` (origin/main). **Scope:** At 390×844, `?view=home` showed the tab bar Home, Chats, Spaces, Library and om; **Chats** moved `data-mobile-root` from `home` to `chats`. **Limitations:** The DM detail and **Back to Chats**, other widths, Spaces detail, takeovers and native Back were not driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261028/r1/` (frame 35).

**Previous record:** 2026-10-27. **Product commit:** `6c15b0fb286e9dc1b6cb130c9c97cd7e0afa9254` (origin/main). **Scope:** At 390×844 the tab bar listed Home, Chats, Spaces, Library and om; `data-mobile-root` went `home` → `chats` after **Chats**. **Limitations:** The DM detail and **Back to Chats**, other widths, Spaces detail, takeovers and native Back were not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261027/r01/` (frame 32). Previous record: 2026-10-26 at `5820fbea`.
