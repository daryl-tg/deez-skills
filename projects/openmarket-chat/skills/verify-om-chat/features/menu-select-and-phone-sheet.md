# Menu select and the phone sheet

The shared `MenuSelect` dropdown (`packages/chat-ui/src/components/MenuSelect.tsx`)
and the bottom sheet every popover becomes on a phone
(`packages/chat-ui/src/shared/ui/Popover.tsx`). Ticket labels and people
pickers in Projects are built on the multi-pick modes.

## Sub-features

- Multi-pick (`f62edd0d`, `45009f94`): a listbox with `aria-multiselectable`,
  a filter input **Filter <label>**, and a menu that stays open after each
  pick. The trigger reads **<label> · N** with the pick count.
- A pick cap: once full, every unchecked row is `aria-disabled`, and the note
  reads "Up to two labels."
- A create row: typing an unknown value offers "Create label '<text>' — Adds
  it to the list and picks it".
- Auto-open on mount, and host ranking of options (the `auto-open` and
  `rank-action` gallery examples).
- The phone sheet (`080c8636`, `e4bb46eb`, `ea399e62`): at 768 px and below,
  a popover opens as a full-width `dialog[aria-modal=true][data-ui-sheet]`
  whatever width its caller sets. Its handle is a button **Close <label>**. A
  tap closes the sheet. A press that moves 8 px or more in any direction is a
  drag and does not close it (`SHEET_TAP_SLOP_PX`). A downward drag of 72 px
  dismisses it. Keyboard Enter always closes it.
- A menu opened low opens above (`d1a25e38`): `MenuSelect` measures the full
  height of its rows (`wantedHeight`, `MenuSelect.tsx:35`, re-measured at
  `:395`) and flips above when they do not fit below and there is more room
  above, keeping its bottom edge on the trigger. Rows grouped under a heading
  in multi-pick are named "<row> <group>". Driven 2026-11-08 on both hosts:
  the switch to above happens, but the menu is not seated above (see
  [Gotchas](#gotchas)). The message **More** menu's flip is in
  [message-actions.md](message-actions.md).
- The message menu's phone sheet ignores the click a long-press lift lands on
  its backdrop; only a press that began on the backdrop, or a click no pointer
  made, closes it (`ContextMenu.tsx:532-545`). Driven 2026-11-08 on both
  hosts.

## How to get to it (user POV)

Open any dropdown that takes several values, such as a ticket's labels. Pick
several: the menu stays open and the button counts them. On a phone the same
menu rises from the bottom. Tap the grab handle to close it.

## Driving it with control-om-chat

The component gallery's **Dropdown** section mounts every mode, one
`[data-kitchen-example]` each: `filterable`, `render-trigger`,
`option-render`, `footer`, `multi` (**Labels**), `multi-max` (**Labels, up
to two**), `rank-action` (**Labels with create**), `auto-open` and `people`
(**Assignee**). It works on both hosts and mounts about 4 s after load.

```bash
agent-browser open "$(control-om-chat url 'tools/visual/fixture.html')"
agent-browser eval '(()=>{document.querySelector("[data-kitchen-example=multi] [role=combobox]").scrollIntoView({block:"center"});return 1})()'
agent-browser find role combobox click --name "Labels" --exact     # trigger reads "Labels · 2"
#   listbox aria-multiselectable="true"; options bug*, mobile*, web, docs, …; input "Filter Labels"
agent-browser find role option click --name "docs"                 # "Labels · 3", menu still open
agent-browser press Escape
agent-browser find role combobox click --name "Labels, up to two"  # bug, mobile picked; the other six aria-disabled
agent-browser press Escape
agent-browser find role combobox click --name "Labels with create"
agent-browser keyboard type "zzq"                                   # "Create label 'zzq' Adds it to the list and picks it"
```

For the sheet, use a fresh session at a phone width:

```bash
export AGENT_BROWSER_SESSION=verify-sheet
agent-browser set viewport 390 844
agent-browser open "$(control-om-chat url 'tools/visual/fixture.html')"
agent-browser find role combobox click --name "Labels" --exact
#   [data-ui-sheet] role=dialog aria-modal=true, width 390, x 0; handle button "Close Labels"
```

To tell a tap from a drag, dispatch `pointerdown`, `pointermove`, `pointerup`
on the handle button (`pointerType:"touch"`) and end with a `click` whose
`detail` is **1**. A 20 px sideways move left the sheet open. A 3 px move
closed it (2026-11-06, `/rooms/`). A downward drag in 20 px steps to 90 px
dismissed the sheet on release; one to 50 px, followed by a `detail: 1` click,
kept it open. Focusing **Close Labels** and pressing Enter closes it
(2026-11-08, both hosts).

For the low flip, scroll the multi-pick trigger to the bottom of a 1440×900
viewport before opening it (`block:"center"` never flips):

```bash
agent-browser eval '(()=>{document.querySelector("[data-kitchen-example=multi] [role=combobox]").scrollIntoView({block:"end"});return 1})()'
agent-browser find role combobox click --name "Labels" --exact
agent-browser eval '(()=>{const s=document.querySelector(".menu-select-menu");const r=s.getBoundingClientRect();
  return JSON.stringify({top:Math.round(r.top),bottom:Math.round(r.bottom),origin:s.style.getPropertyValue("--pop-origin")})})()'
#   trigger 868-900; menu top 850, bottom 1151, origin "bottom left"
agent-browser eval '(()=>{dispatchEvent(new Event("resize"));return 1})()'
#   menu top 563, bottom 864: seated above
```

For the long-press backdrop, use a fresh session at 390×844 on
`shell-fixture.html?view=room&alerts=quiet`. Long-press `msg-ops-104` with
paced touch `PointerEvent`s (the recipe in
[message-actions.md](message-actions.md) under Touch) to get
`.msg-sheet[role=menu][data-mobile-sheet]` with 21 items (22 before `05df35a7`). Then:

```bash
agent-browser eval '(()=>{document.querySelector(".msg-sheet-backdrop").dispatchEvent(new MouseEvent("click",{bubbles:true,detail:1}));return 1})()'
#   the sheet stays open: a lift's click never began on the backdrop
agent-browser mouse move 195 40; agent-browser mouse down; agent-browser mouse up
#   the sheet and the backdrop unmount
```

### Opens by itself, and the host's own ranking (added 2026-12-16)

Mount `MenuSelect` with `filterable`, `autoOpen` and a `rank(query, options)`
(both hosts, `n1216-menuselect-rank`). It opens at once with focus in the
filter, and lists the options in the order `rank` gives, not the order passed.
Typing "zz" calls `rank("zz", …)` and shows what it returns, even an option
whose label does not contain "zz". The Projects pickers that use this were not
driven.

### A menu opened low (added 2026-12-18, fixed 2026-12-29)

Mount a `MenuSelect` at `top: 850px` with 14 options and `autoOpen`
(`n1218b-menuselect-low-above`). On a 900 px viewport the menu opens above its
trigger at once: 567 to 869, against a trigger at 873. A window `resize` does
not move it. Live on both hosts 2026-12-29.

From 2026-11-08 to 2026-12-28 this was a product gap: the menu opened at 855 to
1157, partly off-screen, until a `resize`. The same block still shows that on
`cf5cf18f`. The likely cause of the fix is the base rule `transition-property:
none` from `eb26e93e`, which also fixed the **Agent** flyout (see
[message-actions.md](message-actions.md)).

## Gotchas

- A synthetic `click` with the default `detail: 0` reads as a keyboard press,
  and a keyboard press always closes the sheet (`Popover.tsx`: `spent =
  clickSpent && event.detail > 0`). A drag proof built on `new
  MouseEvent("click")` without `detail: 1` closes the sheet and looks like a
  product bug.
- The real Projects pickers (**Assignee**, **Add a label**, **Status**, **Priority**;
  `n1227n-ticket-pickers`, both hosts) mount on a ticket page with the Projects stub
  (`#/todo/s1/1`, see [projects.md](projects.md)). The gallery's `people`
  example uses its own stub session.
- **A low multi-pick menu does not seat above (product gap, 2026-11-08, both
  hosts).** With the gallery's **Labels** trigger at the viewport bottom,
  `placeAboveIfNeeded` (`MenuSelect.tsx:689-706`) switches the menu to
  `placement: "above"` (`--pop-origin: bottom left`), but the surface stays at
  `top 850`, 18 px above the trigger's top and over it, and runs 251 px past
  the bottom of the viewport. Waiting
  2 s changes nothing; a window `resize` re-seats it at `563`–`864`, and
  reopening repeats the fault. Read the surface's box, not its origin: the
  origin alone reads like a correct flip.

### Verification record

**Last verified:** 2026-12-29 (nightly maintenance). **Product commit:** `d311d7da` (GitLab origin/main; rooms-client 0.131.0, built from its release commit; seven commits past the previous record). **Scope:** New on both hosts: a menu opened low opens above its trigger, compared side by side with `cf5cf18f` (`n1218b-menuselect-low-above`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-28 apart from random values, dates, timing and the changes this guide now describes. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261229/r1/`.

**Previous record:** 2026-12-28 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-27 apart from random values, dates and timing. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261228/r1/`.

**Previous record:** 2026-12-27 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** New on both hosts: the real pickers on a ticket page (`n1227n-ticket-pickers`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-26 apart from random values, dates and timing. **Limitations:** the new steps ran on recorded stubs, not a store or daemon. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261227/r1/`.

**Previous record:** 2026-12-26 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-25 apart from random values, dates and timing. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261226/r1/`.

**Previous record:** 2026-12-25 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; three commits past `3e0ac28e`). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-24 apart from random values, timing and the differences named in the README pass note. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261225/r1/`.

**Previous record:** 2026-12-24 (nightly maintenance). **Product commit:** `3e0ac28e` (GitLab origin/main; rooms-client 0.127.0; one Helm commit past `24f28b9b`). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195, run-owned lanes), because the Aside CLI could not connect to its local daemon: 835 block runs, every block of this guide included. Against 2026-12-23 no step failed; the nine readings that differed are random stand-in values, sampled panel-exit frames and other timings. Two blocks that first misread while three streams ran together matched when re-run alone. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261224/r1/`.

**Previous record:** 2026-12-23 (nightly maintenance). **Product commit:** `24f28b9b` (GitLab origin/main; rooms-client 0.127.0; 11 commits past `6abe757d`). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 to 18193, `/chat/` 18194 and 18195, openscape 18196, run-owned lanes), because the Aside CLI could not reach its local daemon: 786 block runs, every block of this guide included. Against 2026-12-21 and 2026-12-22 no step failed for a product reason; blocks whose readings differed under load, or that the Chat Wrapped banner covered, matched when re-run alone without the banner, or differed only in random ids, sampled exit frames and timings. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261223/r1/`.

**Previous record:** 2026-12-21 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-20 pass). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes), because `aside guide` reported a newer CLI, which only the operator updates: 732 block runs, every block of this guide included. Against 2026-12-20 no step failed for a product reason; blocks whose readings differed under load matched when re-run alone. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261221/r1/`.

**Previous record:** 2026-12-20 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-19 pass). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes), because `aside guide` reported a newer CLI, which only the operator updates: 720 block runs, every block of this guide included. Against 2026-12-19 no step failed for a product reason. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261220/r1/`.

**Previous record:** 2026-12-19 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-18 pass). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes), because Aside could not inspect its windows all night: 706 block runs, every block of this guide included. Blocks whose page did not boot under load were re-run alone. Against 2026-12-18 and 2026-12-17 no step newly failed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261219/r1/`.

**Previous record:** 2026-12-18 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-17 pass). **Scope:** New (both hosts unless the section says otherwise): a menu opened low, re-driven (gap still open). The full scripted re-drive, driven in Aside for the first time (`aside repl` through the step translator `vomc-tools/aside/aside-run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes, storage cleared per block). Every block ran, including those of this guide; the 13 blocks that need a network route or a file upload ran on agent-browser. Against 2026-12-17 no step newly failed. **Limitations:** the new proofs use stub sessions, mounted components and recorded calls, so they cover what the app shows and calls, not the wire. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261218/r1/`.

**Previous record:** 2026-12-17 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; one commit past `3d43e5a7`, which adds `/compact`). **Scope:** The full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186, `/chat/` 18187, openscape 18188, run-owned lanes): all 546 block runs finished, including every block that belongs to this guide, with no new failing step against 2026-12-16. **Limitations:** The others are unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261217/r1/`.

**Previous record:** 2026-12-16 (nightly maintenance). **Product commit:** `3d43e5a7` (GitLab origin/main; rooms-client 0.127.0; one commit past `fc7e2301`, a Docker base-image digest with no source change). **Scope:** New: auto-open and the host's ranking, mounted on both hosts. Also the full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186, `/chat/` 18187, openscape 18188, run-owned lanes): all 459 block runs finished, including every block of this guide, and matched the 2026-12-15 logs step by step apart from last night's load failures, random stand-in values and sampled panel states. **Limitations:** The real Projects pickers. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261216/r1/`.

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

**Previous record:** 2026-11-26 (nightly maintenance). **Product commit:** `0f3fd22c` (GitLab origin/main; rooms-client 0.125.0; 7 commits past `557ee9ed`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time; two read-only judges compared every result with its expectation and each flagged block was re-run alone. This guide's source did not change in the delta. **Limitations:** the `--pop-origin` EVAL breaks the CLI and the synthetic backdrop press is a step fault. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261126/r1/`.

**Previous record:** 2026-11-25 (nightly maintenance). **Product commit:** `557ee9ed` (GitLab origin/main; rooms-client 0.125.0; 11 commits past `9c697d6e`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time; every failing step was re-run alone and compared with this guide. This guide's source did not change in the delta. **Limitations:** the backdrop press in the long-press step is synthetic and no longer closes the sheet (real press needed, as the guide says). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261125/r1/`.

**Previous record:** 2026-11-24 (nightly maintenance). **Product commit:** `9c697d6e` (GitLab origin/main; rooms-client 0.125.0; 22 commits past `4b6f42b4`). **Scope:** the scripted core-path re-drive of this guide's recipes (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world); every failed or disagreeing step was re-run alone. This guide's source did not change in the delta. The long-press sheet closes on a real backdrop press and stays open for a lift's click. **Limitations:** the low multi-pick menu's off-screen box was not re-measured (the probe failed); its box after a resize, 563–864, was. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261124/r1/`.

**Previous record:** 2026-11-22 (nightly maintenance). **Product commit:** `4b6f42b4` (GitLab origin/main; rooms-client 0.124.0; one commit past `84e88e56`). **Scope:** `/rooms/` (18186) gallery: the **Labels** multi-pick (**Labels · 2** → **· 3**, the list staying open), the two-label cap with six disabled options and its note, the create row for `zzq`, and the low menu re-seating at 563-864 after a resize; at 390×844 the full-width sheet, a 20 px sideways drag keeping it, a 90 px drag closing it and Enter on the handle closing it; the long-press sheet staying on a lift's click and closing on a real backdrop press. **Limitations:** the off-screen first position of the low menu was not re-measured tonight (my probe had a syntax error); the resize result matches the recorded gap. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261122/r1/`.

**Previous record:** 2026-11-09 (nightly maintenance). **Product commit:** `82390825` (GitLab origin/main; rooms-client 0.114.0; 49 commits past `08fe407b`). **Scope:** `/rooms/` and `/chat/` gallery `fixture.html`: **Assignee** lists Unassigned, mira, **Dana** and scout from a real `PeopleDirectory` (the picker example's seed since `KitchenSink.tsx:402-428`). **Limitations:** the low-flip recipe and phone sheet not re-driven tonight; `MenuSelect` server-search `status` is reachable only through Projects. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261109/r1/`.

**Previous record:** 2026-11-08 (nightly maintenance). **Product commit:** `08fe407b` (GitLab origin/main; rooms-client 0.112.0; unchanged since the 2026-11-07 pass). **Scope:** `/rooms/` (18183) and `/chat/` (18184) `fixture.html`: a low **Labels** multi-pick switches to above but stays seated at `top 850` until a resize (product gap); at 390×844 a 90 px handle drag dismisses the sheet, 50 px keeps it, and Enter on **Close Labels** closes it; on `shell-fixture.html` the long-press sheet ignores a lift-style backdrop click and closes on a real press. **Limitations:** auto-open, ranking and real touch hardware. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261108/r1/`.

**Previous record:** 2026-11-07 (nightly maintenance). **Product commit:** `08fe407b` (GitLab origin/main; rooms-client 0.112.0; 89 commits past `ea399e62`). **Scope:** `/rooms/` (18180) `fixture.html` at 390×844: **Labels** opens the full-width sheet (`[data-ui-sheet]`, 390 px, x 0, `aria-modal="true"`, **Close Labels**). `/rooms/` (18180) and `/chat/` (18181) message **More** menus: the 16-entry menu flips above at 1440×700 (`top 151`, `bottom 542`), and on `/rooms/` (18180) and `/chat/` (18181) Enter on **Agent** opens the 4-entry flyout with `aria-expanded="true"` while focus stays on the row. **Limitations:** the multi-pick, cap and create rows, the 72 px dismiss, a low `MenuSelect` flip and the long-press lift were not driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261107/r1/`.

**Previous record:** 2026-11-06 (nightly maintenance). **Product commit:** `ea399e62` (GitLab origin/main; rooms-client 0.111.0). **Scope:** `/rooms/` (18180) `fixture.html`: **Labels** multi-pick (count 2 → 3, menu stays open, **Filter Labels**), the **Labels, up to two** cap, the **Labels with create** row; at 390×844 the full-width sheet with **Close Labels**, a 20 px drag kept and a 3 px tap closed. `/chat/` (18181): the gallery mounts the `multi` example. **Limitations:** the `/chat/` picks, the 72 px dismiss, Enter, auto-open and ranking were not driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261106/r1/` (`14`–`16`).
