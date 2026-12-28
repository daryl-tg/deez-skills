# Message actions

The message menu and the hover toolbar on a sent message: copy, link, bookmark,
pin, save to the library, forward, mark unread, delete, and the **Agent**
submenu that hands a message to an agent. Editing has its own guide,
[message-editing.md](message-editing.md); forwarding's modal and reactions are
covered in the README inventory and [polls-and-reactions.md](polls-and-reactions.md).

## Sub-features

- **Hover toolbar** on a channel row (`.msg-toolbar`, a CSS hover): React 👍 /
  🔥 / 😂, **Add reaction**, **Reply**, **Edit** (own message), **Turn into
  topic**, **Make a ticket from this message** (a Projects server only) and
  **More**. Every button is named by `title` only. There is no to-do promote
  any more: `05df35a7` removed **Add to Channel To-dos** with the legacy board.
- **Message menu** (`MessageRow.tsx:3392-3573`). Opened by a right-click on
  kyle's `#ops` row it lists 18 items off Projects (19 on a Projects server,
  where **Make a ticket from this message** follows **Turn into topic...**):
  four quick reactions, **Add Reaction**, **Reply**, **Turn into topic...**, **Forward**,
  **Edit Message**, **Copy Text**, **Copy Message Link**, **Bookmark
  Message**, **Save to Your Library** (`:3481`), **Pin Message**, **Mark
  Unread**, **Agent**, **Delete Message** and **Copy Message ID** (`:3563`). Opened from the hover
  toolbar's **More** it lists the same entries: the tile row (`MenuQuickBar`,
  `:3397-3401`, with the four recent emoji above it) is unconditional, so the
  quick tiles sit in the menu whether or not the toolbar is showing (measured
  2026-11-02 on both hosts, by a real click and by `eval`). The 11-entry
  reading recorded on 2026-10-31 and 2026-11-01 did not reproduce; read the
  whole menu after it has settled rather than trusting a count.
- **Reply quotes say what the original carried** (`6f4e0db7`, `ccaa2b89`). A
  quote of text plus an attachment ends with a glyph
  (`[data-reply-glyph="image|video|file"]`, `role="img"` named **Image
  attached**, **Video attached** or **File attached**; the first attachment
  picks, a held one draws the paperclip). It shows on the room quote line and
  bubble quote (`ReplyQuote`, `MessageRow.tsx:4088-4252`), the DM quotes
  (`ChatPane.tsx:3889-3904`) and the composer's **Replying to** strip
  (`Composer.tsx:6593-6602`). A text-less poll is quoted as italic
  "Poll: <question>" with an `aria-hidden` poll glyph, a poll with text keeps
  the text and adds `role="img"` **Poll**, and a quote with nothing nameable
  reads "Click to see message" (`lib/attachment-quote-hint.ts`,
  `lib/quote-preview.ts:68-76`). No fixture seeds a poll, so the poll and
  empty quotes are unit-tested only
  (`packages/chat-ui/test/message/preview-surfaces.test.tsx`).
- **Menus stay on screen** (since `bcff299e`): opened near the bottom or right
  edge, the menu flips up or left instead of running off the viewport, and
  keeps its side as lazy rows land (`shared/ui/Popover.tsx`,
  `useMenuPosition`). The same placement serves the sidebar, channel, topic,
  user and People-pane menus and the **Agent** flyout.
- **Agent submenu** (`MessageRow.tsx:2157-2208`): **Copy for Agent**, **Mark
  for agent** or **Unmark for agent** for this message (⌥M is a separate
  chord for the newest message, `lib/keymap.ts:182-185`), **Ask about this...** and **Capture to doc from here**.
  **Copy for Agent** and **Copy for Agent (since here)** need the host's
  `daemonFeatures` (`MessageRow.tsx:2162`, `:2170`; `d3aebbb5`): true on
  `/rooms/` (`src/lib/session-host.ts:3`), false on `/chat/`
  (`apps/cloud/src/lib/session-host.ts:3`). So on `/chat/` the flyout reads
  **Mark for agent**, **Ask about this...** and **Capture to doc from here**
  only (both hosts driven 2026-11-13: open **More**, then `find role menuitem
  hover --name "Agent"`).
  **Copy for Agent (since here)** and **Summarize thread** appear only in
  their states (a later run of messages; a message with replies). **File as
  source** (`:3382`) appears only when the roster's source-capture scope is
  active.
- **DM bubble menu**: the same verbs in a shorter list, 14 items on kyle's DM
  message: four quick reactions, **Add Reaction**, **Copy Text**, **Reply**,
  **Mark Unread**, **Forward**, **Pin Message**, **Edit Message**, **Delete
  Message**, **Copy Message Link** and **Copy Message ID**. **Copy Message
  Link** is new in `463424a8` (`ChatPane.tsx:5040`): it copies
  `https://openmarket.xyz/chat/dms/<conversationId>/msg/<messageId>`, a link
  that names the conversation, not a username, so it works for everyone in a
  1:1 or group (driven 2026-12-02 on both hosts with `init/clip.js`:
  `https://openmarket.xyz/chat/dms/c1/msg/m2`). Following one is in
  [channel-and-topic-navigation.md](channel-and-topic-navigation.md). The DM
  flat layout's Shift toolbar also gains a **Copy Message Link** button
  (`title="Copy Message Link"`, `:4702-4717`); on the fixture's default DM
  layout no such button was found with Shift held, so it is source only.
- **Remove Link Previews** (`MessageRow.tsx:3540`) shows only on a message
  with `unfurls`, which no fixture seeds.
- **Forward** from the message menu opens **Forward message** with a **Comment** box (needs the session-capture shim; see the Forward section).
- **Keys on a focused row** (`lib/message-keyboard.ts:12-30`, `MessageRow.tsx:2041-2095`):
  ArrowUp/ArrowDown walk the rows, **R** replies, **E** edits your own
  message, **Delete** asks to delete it (Shift+Delete asks too; only Shift held on
  the toolbar's trash button or the menu item skips the confirm,
  `MessageRow.tsx:2083`, `:3349`, `:3556`),
  **+** or **=** opens the emoji picker, **M** opens the message menu, **P**
  opens the author's profile card and **Enter** opens the row's first link or
  image. Alt, Ctrl or Meta held turns them off.
  Shift+Delete on `msg-ops-104` opened **Delete Message** and deleted nothing
  (2026-12-16, both hosts).
- **Image right-click menu** (`lib/image-menu.ts`, `MediaGallery.tsx:1388`):
  **Copy Image**, **Save Image** and **Open in Browser**. Copy stays greyed
  ("Available after security scan") while the scan is pending.
- **Nothing renders for an attachment still being scanned**
  (`ScanState.tsx:31`, `MediaGallery.tsx:1328`): `ScanPendingCard` returns
  `null`, so the row keeps its text and shows no placeholder and no Retry.
- **@role pill → role popover** (`MessageRow.tsx:2567-2581`, `RolePopover.tsx`,
  `Shell.tsx:4761`): clicking a role mention opens **<Role> role members**
  with "<Role> — <n>" and one row per known holder.
- **Actions reach a topic's older messages** (`57781089`). Edit, a checklist tick, delete, pin, link-preview removal and quote read the row from the channel window or, for a topic row the window no longer holds, from the topic's lane, and an optimistic change or its rollback lands on that copy (`lib/topic-lane.ts:97`, `:118`; `lib/session.ts:31391`, `:31426`, `:31464`, `:33130`). The two helpers and the edit path were driven at the method level on 2026-12-09 ([message-editing.md](message-editing.md), "Editing a topic's older message"); delete, pin and link previews on a lane row are source and unit tests only.

## How to get to it (user POV)

Hover a message and use the small toolbar, or press **More** for the full
menu. In a DM, hover the bubble and press **More**. Point at **Agent** to hand
the message to an agent: copy it in an agent-ready form, mark it for the next
agent run, ask about it, or capture the conversation from here into a doc.

From the keyboard, focus a message and press **R**, **E**, **Delete**, **+**,
**M**, **P** or **Enter**. Right-click an image to copy, save or open it.
Click an **@role** mention to see who holds the role.

## Driving it with control-om-chat

```bash
export OM_CHAT_LANE_PORT=<assigned-port>
control-om-chat doctor && control-om-chat up
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=room&alerts=quiet')"
agent-browser eval '(()=>{const r=document.getElementById("msg-ops-104");
  r.scrollIntoView({block:"center"}); r.setAttribute("data-probe","1"); return 1})()'
agent-browser hover '[data-probe]'
sleep 0.8
agent-browser click '#msg-ops-104 .msg-toolbar button[title="More"]'
```

Read the menu through the DOM. This pass did so throughout, because `snapshot -i`
listed none of the library doc menu's `menuitem`s on the same lane:

```bash
agent-browser eval '(()=>JSON.stringify([...document.querySelectorAll("[role=menuitem]")]
  .map(m=>m.textContent.trim())))()'
```

For the Agent submenu, mark the **Agent** item and hover it with a real
pointer (`aria-haspopup="menu"`), then read the second `[role=menu]`:

```bash
agent-browser eval '(()=>{const a=[...document.querySelectorAll("[role=menuitem]")]
  .find(m=>m.textContent.trim()==="Agent"); a.setAttribute("data-probe-agent","1"); return 1})()'
agent-browser hover '[data-probe-agent]'
```

The DM path is `?view=dm&dm=ana&alerts=quiet`: hover `#dm-msg-m2`, then click
`#dm-msg-m2 button[title="More"]`.

### Hover toolbar: Reply, Turn into topic, Ticket (added 2026-10-31)

Open `shell-fixture.html?view=room&alerts=quiet&reply=1`. The composer shows
the reply strip **Replying to dax** with a **Cancel reply** button
(`Composer.tsx:6616`; the fixture seeds seq 103, `shell-fixture.tsx:3125`).
Scroll `#msg-ops-104` into view, hover it, and click
`#msg-ops-104 .msg-toolbar button[title="Reply"]`: the strip retargets to
**Replying to kyle: @ana the alert fired twice last night …** and the composer
textarea takes focus. Driven on `/rooms/` and `/chat/` at `936f5b64`.

To see the attachment glyph, reply the same way to `#msg-ops-110` (dax's video
and PDF): the strip reads **Replying to dax: recording of the retest, plus the
notes** followed by `[data-reply-glyph="video"]` named **Video attached**. Type
a reply and press Enter: the echoed row's quote line (`┌ dax  recording of the
retest…`) carries the same glyph. On `/rooms/`, `&lateImage=1` gives
`#msg-ops-101` an image, and its quote ends in **Image attached**. Driven on
both hosts at `c19e2f70`.

**Turn into topic** (`[data-turn-into-topic]`, `MessageRow.tsx:3266`) calls
`session.openTopicDraft`, which the shell fixture leaves unstubbed, so it
resolves to `INERT` and nothing opens: no aside, no dialog, no route change.
Prove the offer (the button renders by `title`) and leave the effect pending.
The quick reactions **React 👍 / 🔥 / 😂** were not pressed.

The only promote left is the Projects ticket. On a server whose tickets run in
records mode, the toolbar button (`[data-add-todo]`, `MessageRow.tsx:3279`) and
the menu entry read **Ticket**, with aria and title "Make a ticket from this
message" (`MessageRow.tsx:1734-1746`), for any member of the server, a
read-only channel included (`08dea2dd`); a visitor to a public channel sees
neither. The entry also needs a sent row in a channel with a space, and a row
that is not itself a to-do marker. Everywhere else there is no promote at all:
`05df35a7` removed the legacy **To-do** / **Add to Channel To-dos** fallback
and `openTodoPromote`'s popover. Both fixtures leave `session.todos`
unstubbed, so the bare fixture shows no promote. With the Projects stub from
[projects.md](projects.md) (`modeFor` "records", `memberOf` true) it appears.
Driven 2026-11-15 on both hosts: `#msg-ops-104` **More** lists 18 entries bare
and 19 with the stub, and `#msg-ops-110` (not kyle's) lists 15 and 16. The
toolbar shows no `[data-add-todo]` bare, and one titled "Make a ticket from
this message" with the stub.

**Hold Shift (2026-12-17, both hosts, `n1217-shift-toolbar`).** With Shift held over
a channel message the bar swaps to **Copy Text**, **Copy Message Link**, **Mark
Unread**, **Pin Message**, **Delete Message** and **More**; letting go brings
**Reply** and the reactions back (`MessageRow.tsx:3287-3368`). Pin shows only if you
may pin or the message is yours, Delete only if it is yours or you may delete. A
Delete pressed with the mouse while Shift is held skips the question; from the
keyboard it always asks (source). Bubbles layout draws no bar.

#### A ticket from a message that opens with a user link (added 2026-11-17)

Since `09833498` a message whose first word is `om://user/<id>` prefills that
person as **Assignee**, with the note "the person the message addressed" beside
it (`components/projects/TodoCreateForm.tsx:146-155`, `:620`). Only a member
row the session holds for the server counts (`people.cachedMembers`, `:223`),
and never an app account. A link to anyone else leaves **Unassigned**, and
nothing is searched. The title drops the link and a polite lead-in, so
"`om://user/<nova> could you rerun the job`" becomes **Rerun the job**.

The toolbar button calls `session.openTodoPromote` (`MessageRow.tsx:3280`),
and both fixtures spell out `todoPromote: null` (`tools/visual/shell-fixture.tsx:3788`,
cloud `:1656`), so the click opens nothing until the shim stubs it. The
fixture also leaves `isAppAccount` out, so the autofill proxy answers a truthy
`INERT` and every person reads as an app account until it is stubbed too:

```bash
# people stub + session-capture shim + Projects stub (projects.md), ?view=room&alerts=quiet
agent-browser eval '(()=>{const o=window.__om,NOVA="6650a1b2c3d4e5f6a7b8c9d0";
  o.membersFor().push({userId:NOVA,username:"nova",handle:"nova",presence:"online",tier:"member"});
  o.people.cachedMembers=()=>[{userId:NOVA,username:"nova",handle:"nova"}];
  o.isAppAccount=()=>false;
  o.openTodoPromote=(t)=>{o.todoPromote=t;o.closeConfirm()};o.closeTodoPromote=()=>{o.todoPromote=null;o.closeConfirm()};
  const r=o.rooms.get("ops");r.entries=r.entries.map(e=>e.seq===110?{...e,text:`om://user/${NOVA} could you rerun the job`}:e);
  o.closeConfirm();return 1})()'
agent-browser hover '#msg-ops-110'
agent-browser eval '(()=>{document.querySelector("#msg-ops-110 .msg-toolbar button[title=\"Make a ticket from this message\"]").click();return 1})()'
# dialog "Make a ticket": title "Rerun the job", Assignee set, "the person the message addressed"
```

The Assignee face reads **Unknown member** because the people stub's `held`
answers null; the note and the picker's value are the proof. With the link
pointing at a non-member id the same dialog reads **Unassigned** and no note.
Since `97a926de` the dialog's source quote names links the way the tape does
(`.ticket-create-source-text`, `TodoCreateForm.tsx:741-749`): with the seed
above plus `, cc om://role/admin` it read `@nova could you rerun the job, cc @admin`
(2026-11-18), where it used to print the `om://` text.

### Touch: long-press sheet and swipe to reply (added 2026-11-01)

`MessageTouchRow` (`MessageTouchRow.tsx:41-145`) spreads `useRowTouch`'s
pointer handlers onto every `[data-message-row]` that is not pending
(`MessageRow.tsx:2233`), and those handlers act only on `pointerType ===
"touch"` (`lib/touch.ts:108-200`). There is no coarse-pointer or
`maxTouchPoints` gate, so a synthetic `PointerEvent` with `pointerType:
"touch"` drives both gestures, **provided the dispatches are paced**: React
flushes a `pointermove` update after the event, not inside it, so read the
row after an `await`, and keep one `pointerId` across the sequence. Driven
2026-11-01 at 390×844 on `/rooms/` (`936f5b64`):

```bash
agent-browser eval '(async()=>{const w=ms=>new Promise(r=>setTimeout(r,ms));const r=document.getElementById("msg-ops-104");
  const b=r.getBoundingClientRect();const x=b.left+40,y=b.top+b.height/2;
  const p=(t,cx)=>r.dispatchEvent(new PointerEvent(t,{pointerType:"touch",pointerId:6,isPrimary:true,bubbles:true,cancelable:true,clientX:cx,clientY:y,button:0,buttons:1}));
  p("pointerdown",x);await w(30);p("pointermove",x+20);await w(30);p("pointermove",x+45);await w(80);
  const mid=r.style.transform;p("pointermove",x+70);await w(80);const far=r.style.transform;p("pointerup",x+70);await w(500);
  return JSON.stringify({mid,far,after:r.style.transform})})()'
#   {"mid":"translateX(45px)","far":"translateX(60.9px)","after":""}
#   "after" is translateX(0px) only while the row settles, then the style is cleared
#   with .swipe-reply-hint visible mid-swipe and the composer strip reading
#   "Replying to kyle: @ana the alert fired twice…" plus a Cancel reply button
```

Past `SWIPE_COMMIT_PX` (56) the pull gains resistance (70 → 60.9), and the
release past the commit calls `session.setReplyTarget`, which the fixture
implements (`shell-fixture.tsx:4176`). A long press is `pointerdown`, a 700 ms
wait, `pointerup` on the same row: it opens the row menu as a sheet,
`div.msg-sheet[role=menu][data-mobile-sheet]` behind `.msg-sheet-backdrop`,
21 menu items for `msg-ops-104` (22 until `05df35a7` removed the to-do entry;
counted 2026-11-22: four reaction tiles, React, Reply, Topic, Forward, Edit
Message, Copy Text, Copy Message Link, Bookmark Message, Save to Your Library,
Pin Message, Mark Unread, the four Agent entries, Delete Message and Copy
Message ID); Escape closes it.

**Pull to refresh did not fire.** `usePullToRefresh` (`lib/touch.ts:227-290`)
listens for native `touchstart`/`touchmove` on the `[data-tape-scroller]` and
calls `history.backfill` when the pull passes 56 px. Synthetic `TouchEvent`s
reached that element (a capturing listener on `document` saw `touches.length`
1 with the scroller as target, `scrollTop` 0 throughout), but the hook's
`touchmove` never called `preventDefault` and no `.ptr-pull` spacer rendered,
on three attempts including a synchronous one. Pending: either the hook is not
bound (its effect reads `scrollerRef.current` once, keyed on `[enabled,
scrollerRef]`, so a scroller that mounts after the first commit never binds)
or the lane needs real touch emulation. Drive it on a device or with CDP touch
before calling it a product gap.

### Menus flip at the viewport edge (added 2026-11-05)

There is no `data-side` attribute; read the `role=menu` box and its inline
`--pop-origin`. Size the viewport short before the first navigation, then
scroll the tape so a member's row sits near the bottom:

```bash
agent-browser open about:blank && agent-browser set viewport 1440 700
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=room&alerts=quiet')"
agent-browser eval '(()=>{const s=document.querySelector("[data-tape-scroller]");const r=document.querySelector("#msg-ops-110");s.scrollTop-=(560-r.getBoundingClientRect().top);return 1})()'
agent-browser hover "#msg-ops-110"
agent-browser click '#msg-ops-110 .msg-toolbar button[title="More"]'   # the button has a title and no aria-label
agent-browser eval '(()=>{const m=document.querySelector("[role=menu]").getBoundingClientRect();return [m.top,m.bottom,innerHeight]})()'
```

Driven 2026-11-05 on both hosts: **More** at y 546 opened the 16-entry menu
upward, `top 151`, `bottom 542` (4 px above the button), `--pop-origin:
bottom right`, ending in **Agent** and **Copy Message ID**. A `contextmenu` at
y 681 flipped to `bottom 679` (2 px above the cursor). The last rows of `#ops`
(`msg-ops-190`–`192`) are a system line and topic cards with no **More**
button, so use `msg-ops-110`. Since `05df35a7` that row's menu has 15 entries
off Projects (driven 2026-11-15), so the rect numbers above are a beat taller
than tonight's menu; re-read the box rather than reusing them.

Re-driven 2026-11-07 on both hosts after `d1a25e38` (a menu now measures its
full row height and flips when there is more room above): the same `top 151`,
`bottom 542`, `--pop-origin: bottom right`. On `/chat/` the **More** button
sits at x 1364, so after the click the pointer rests over the flipped menu's
**Agent** row and its flyout opens on hover (4 entries, `top 534`, `bottom
676`, `--pop-origin: top right`). Move the pointer away
(`agent-browser mouse move 700 60`) before reading the root menu's box, and
read every `[role=menu]`, not the first.

The People-pane menu, mounted alone at the bottom right corner
(`FriendsPaneMenu`, `{x, y, actions, onClose}` with `x` and `y` 6 px inside the
viewport), opened above and left of the cursor and stayed on screen on both
hosts (2026-12-16, `n1216-menu-edge-flip`).

### The **Agent** flyout by keyboard (added 2026-11-07, fixed 2026-12-29)

Enter, Space or ArrowRight on a submenu row opens its flyout and puts focus on
the first enabled row. ArrowLeft or Escape inside the flyout closes it back
onto the row (`ContextMenu.tsx:437-452`, `:168-173`). Open **More** on
`msg-ops-104`, move the mouse away, press ArrowDown until
`document.activeElement` is **Agent** (`data-submenu-index="11"`), then press
ArrowRight. Prove the flyout by focus position, not by its mount.

Live on both hosts 2026-12-29 (`n1218b-agent-flyout-keyboard-focus`): focus
lands on the first enabled row (**Copy for Agent** on `/rooms/`, **Mark for
agent** on `/chat/`), and ArrowLeft returns it to **Agent**.

This was a recorded product gap from 2026-11-07 to 2026-12-28: the flyout
opened but focus stayed on **Agent**, because `focus()` ran while the flyout
was still `visibility: hidden`. The same block run side by side shows the old
result on `cf5cf18f` and the new one on `d311d7da`. The likely cause is the
base rule `transition-property: none` that `eb26e93e` added to `styles.css`:
before it, a `visibility` written now read back old for a frame.
`test/context-menu-submenu.test.ts:110-116` runs under happy-dom, which does
not enforce `visibility`, so it passed throughout.

### Forward, through the session-capture shim (added 2026-11-09)

Both fixtures spell out `openForward: noop` and `forwardSource: null`, so no
click opens the modal and an `Object.prototype` stub cannot reach a spelled-out
key. The session-capture shim can: it wraps `window.Proxy`, keeps the
`autofill` target as `window.__om`, and lets you assign over spelled-out keys.
Any `__om` mutation repaints only after `__om.closeConfirm()`, which sets
`confirmDialog = null` and calls the fixture's `emit()`.

```bash
cat > "$SCRATCH/session-capture-shim.js" <<'JS'
(() => {
  const P = Proxy;
  window.Proxy = new P(P, { construct(t, a) {
    const r = Reflect.construct(t, a);
    const [g, h] = a;
    if (g && typeof g === "object" && h && typeof h.has === "function" && "getVersion" in g) window.__om = g;
    return r;
  } });
})();
JS
agent-browser --init-script "$SCRATCH/fixture-people-stub.js" \
  --init-script "$SCRATCH/session-capture-shim.js" open about:blank
```

```bash
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=room&alerts=quiet')"
agent-browser eval '(()=>{const o=window.__om;o.openForward=(s)=>{o.forwardSource=s;o.closeConfirm()};o.closeForward=()=>{o.forwardSource=null;o.closeConfirm()};return 1})()'
agent-browser hover '#msg-ops-104'
agent-browser click '#msg-ops-104 .msg-toolbar button[title="More"]'
agent-browser find role menuitem click --name "Forward"
# -> heading "Forward message", textbox "Comment", button "Forward" (disabled until a destination is picked)
```

The source handed to `openForward` carries `kind`, `room`, `seq`, `handle`,
`preview`, `text`, `ts`, `attachments`, `authorUserId`, `authorDisplayName` and
`authorHandle`. Picking a destination and sending were not driven.

Since `93add6b6` the source card names user and role links by the source
room's people (`ForwardModal.tsx:635`, `forwardSourcePeople` in `lib/forward.ts`).
A DM origin reads them as unknown members. To see it, first rewrite
`#msg-ops-110`'s text through `__om.rooms.get("ops")` to
`ping om://user/<hex id of a pushed member> and om://role/admin about the print`
(the seeding is in [composer-and-sending.md](composer-and-sending.md), user
links), then open **Forward** from its **More** menu. The last rows in `#ops`
have no **More**. On 2026-11-17 the `[data-forward-source-preview]` card read
"ping **@Nova Reyes** and **@admin** about the print". The sent text is
defanged (`2f5c22a7`): links become bare names, and the result is rescanned so
nothing can re-form a link. The fixture's `forwardMessage` is inert, so that
part is unit-only (`packages/chat-ui/test/ui/forward-defang.test.ts`).

### Keys on a focused row (added 2026-11-10)

Each row is `[data-message-row]` with `tabIndex=-1` and the name "Message
from <author>". The handler ignores any key whose target is not the row
itself, so focus the row, not a button inside it. kyle is the viewer: his
rows in `#ops` are `#msg-ops-104` and `#msg-ops-108`.

```bash
# people stub + session-capture shim (README), ?view=room&alerts=quiet
agent-browser eval 'document.getElementById("msg-ops-104").focus()'
agent-browser press ArrowDown          # activeElement -> msg-ops-105
agent-browser press r                  # "Replying to kyle: …" with Cancel reply
agent-browser eval 'document.getElementById("msg-ops-108").focus()'
agent-browser press e                  # textarea "Edit message" in msg-ops-108 (mounts ~1 s later)
agent-browser press Delete             # alertdialog "Delete Message"
agent-browser press +                  # dialog "Choose an emoji", "Search emoji" focused
#   pick the button titled ":100:" -> html[data-fixture-reaction="ops:108:💯"]
agent-browser press m                  # message menu (Forward, Edit Message, Copy Text, …)
```

**P** calls `session.openProfileCard`. The `/rooms/` fixture defines it, so the
card opens there (`n1227j-row-p-profile`, 2026-12-27). The `/chat/` fixture does not: the key
is consumed (`defaultPrevented`) and nothing opens. Stub it there through the shim
(`profileCard` is a spelled-out field, so redefine it with a getter):

```bash
agent-browser eval '(()=>{const o=window.__om;let c=null;
  Object.defineProperty(o,"profileCard",{get:()=>c,configurable:true});
  o.openProfileCard=(t)=>{c=t;o.closeConfirm()};o.closeProfileCard=()=>{c=null;o.closeConfirm()};return 1})()'
agent-browser eval 'document.getElementById("msg-ops-105").focus()'
agent-browser press p                  # dialog "Profile for ana"
```

On `/chat/` the cloud fixture spells `beginEdit: noop` and `editingSeq: null`,
so **E** opens nothing until you stub both:
`o.beginEdit=(s)=>{o.editingSeq=s;o.closeConfirm()}` (and `cancelEdit` the
same way). The editor then mounts in the row, empty. **Enter** needs a row
with a link or image: with `&tape=mosaic5`, focusing `#msg-ops-116` and
pressing Enter opens the image viewer "mosaic-1.svg · 1/5".

**E** on someone else's row is not consumed: the shell's printable-key branch
moves it into the composer (`data-fixture-draft="e"`).

### Image right-click menu (added 2026-11-10)

Only the root fixture seeds images. `&tape=mosaic5` adds dax's five-image post
(`#msg-ops-116`, `mosaic-1.svg`…, `scanStatus: "clean"`, data-URL
`signedUrlFor`). Dispatch `contextmenu` on the tile and spy the effects:

```bash
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=room&alerts=quiet&tape=mosaic5')"
agent-browser eval '(()=>{window.__opened=[];window.open=(...a)=>{window.__opened.push(a);return null};
  window.__dl=[];HTMLAnchorElement.prototype.click=function(){window.__dl.push(this.download)};
  window.__om.attachmentBlob=async()=>new Blob(["<svg/>"],{type:"image/svg+xml"});
  const img=document.querySelector("#msg-ops-116 img.cursor-pointer"),r=img.getBoundingClientRect();
  img.dispatchEvent(new MouseEvent("contextmenu",{bubbles:true,cancelable:true,clientX:r.x+20,clientY:r.y+20}));return 1})()'
# menu: Copy Image, Save Image, Open in Browser (all enabled for a clean image)
agent-browser find role menuitem click --name "Open in Browser"   # __opened: [data:image/svg+xml…, "_blank", "noopener,noreferrer"]
# reopen, then Save Image -> __dl ["mosaic-1.svg"]
# reopen, then Copy Image -> navigator.clipboard.write gets one ClipboardItem of image/svg+xml
```

`attachmentBlob` is unstubbed in both fixtures. Without the stub above, Save
throws on `URL.createObjectURL`, and Copy showed no toast on the lane.

### An attachment still being scanned (added 2026-11-10)

`ScanPendingCard` renders `null` by design. To see the difference, keep the
late image's URL from ever arriving and flip its scan status through the shim:

```bash
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=room&alerts=quiet&lateImage=1&lateImageDelay=99999999')"
#   msg-ops-101: "Image unavailable" with Retry (clean, no URL)
agent-browser eval '(()=>{const o=window.__om,rs=o.rooms.get("ops");
  rs.entries=rs.entries.map(e=>e.seq===101?{...e,attachments:e.attachments.map(a=>({...a,scanStatus:"pending"}))}:e);
  o.closeConfirm();return 1})()'
#   msg-ops-101: text only, no media node, no Retry
```

Replace the arrays rather than mutating them, or memoised rows keep the old
attachment. The cloud fixture has no `lateImage` seed, and an attachment
injected there stays on "Loading <name>" in both states, so this is `/rooms/`
only.

### @role popover (added 2026-11-10)

`&roleEdit=1` seeds kyle's post with `om://role/r-devops`, but opens it in the
editor; cancel the edit first. Neither fixture defines `openRoleCard`, and both
spell `roleCard: null`, so stub through the shim:

```bash
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=room&alerts=quiet&roleEdit=1')"
agent-browser eval '(()=>{const o=window.__om;o.cancelEdit();
  o.openRoleCard=(a)=>{o.roleCard={role:{roleId:a.roleId,name:"Devops",color:"#d19a3a"},
    holders:[{userId:"u-ana",username:"ana"},{userId:"u-dax",username:"dax"}],knownHolders:2,
    directoryTruncated:false,spaceId:a.spaceId,room:a.room,x:a.x,y:a.y};o.closeConfirm()};
  o.closeRoleCard=()=>{o.roleCard=null;o.closeConfirm()};o.closeConfirm();return 1})()'
agent-browser click '.mention-pill.role-mention'   # "@Devops" -> dialog "Devops role members", "Devops — 2", ana, dax
agent-browser press Escape                         # closes; roleCard back to null
```

The cloud fixture has no `roleEdit` seed and resolves only
`01j8x4kq7m2v9p3r6t0w5y8z1a` (Full Stack); `r-devops` there reads "@unknown
role". Set an entry's `text` to `ping om://role/01j8x4kq7m2v9p3r6t0w5y8z1a`
through `__om.rooms.get("ops")`, add the same stubs, and the pill opens **Full
Stack role members**.

### Tick a checklist in your own message (added 2026-11-24)

Since `b3544ca4` a Markdown task in a message ticks wherever the row offers
**Edit**: your own message, saved (not pending), not deleted, with its rendered
text equal to the stored text (`MessageRow.tsx:2713-2725`; DM rows through
`ChatPane.tsx:3412`). The marker is then `span.task-list-marker[role=checkbox]`
with `aria-checked`, `tabindex="0"`, `data-task-line` and the task's text as
its name (`Markdown.tsx:2369-2382`). A click, Enter or Space flips exactly
that line (`components/message-ticks.tsx:30-60`; a line inside a fence never
flips) and saves it as an edit: `session.commitEdit(next, {room, seq})` for a
room message, `session.editDm(username, id, next, true)` for a DM, so the row
gains "(edited)". A refused tick rolls back and toasts. Someone else's message,
an agent's, a pending send, a pin, a search result or a quote keeps the
read-only `role=img` markers (see [projects.md](projects.md), Description).

`?view=room&alerts=quiet&tape=checklist` (`/rooms/` only;
`tools/visual/checklist-fixture.ts`) posts the same checklist as kyle (the
viewer) and as ana:

```text
kyle's row: 3 checkboxes  Freeze the branch:false  Draft the notes:true  Ping the desk:false
ana's row:  3 role=img    Unchecked task  Checked task  Unchecked task (no tabindex)
the fenced "- [ ] this line is code" stays code in both rows
click "Freeze the branch"  -> aria-checked true, focus stays on the box, the row reads "(edited)"
focus "Ping the desk", press Enter, press Enter -> true, then false; focus stays on the box
```

**Space** ticks the box too, but then focus moves to the composer: Shell's
just-start-typing handler (`Shell.tsx:1191-1225`) hands any one-character key
pressed outside an editable field to the composer. Enter keeps focus because
it is not one character. That is a product gap, reported 2026-11-24. Driven
2026-11-24 at `9c697d6e` on `/rooms/`. Not driven: the DM tick (the fixture's
`editDm` is not wired for ticks), a refused tick, and `/chat/`, which has no
checklist seed. Unit tests: `packages/chat-ui/test/message/checklist-ticks.test.tsx`.

### Turn into topic hands off (added 2026-12-18)

Both hosts with `?topics=on` (`n1218b-turn-into-topic-door`). Record
`__om.openTopicDraft`, hover `#msg-ops-110` and press `[data-turn-into-topic]`:
the call is `{room: "ops", anchorSeq: 110}`. The context menu's **Turn into
topic...** calls it a second time (the argument was not read). The real `ChatSession.prototype.openTopicDraft`, run
on a small context, sets `topicDraft` to `{room, anchorSeq, generation: 1,
phase: "idle", error: null}`, opens the `topic-draft` right panel and emits
`shell`. The ticket verb is now labelled **Ticket** (aria "Make a ticket from
this message", `MessageRow.tsx:1743`) and shows only when
`session.todos.modeFor(space) === "records"` (`:1739`).

### Forwarded text carries no live links (added 2026-12-18)

`composeForwardedMessage` (`lib/forward.ts`) run as a module on both hosts
(`n1218c-forward-defang-module`): in the plain-DM fallback the copied text has
no `om://` link and a known member reads by name ("ping Zed Whole and …"); the
sender's own comment keeps its link; with no fallback only the comment is sent.
The dialog's send is still inert in the fixture.

### Delete a message and the files it links (added 2026-12-24)

When a message links library docs that you may manage, **Delete Message** asks
which to remove (`MessageRow.tsx:472-526`): **Delete message only**, or **Delete
message and remove linked file “plans/basis.md” from Library**. The second also
archives each linked doc.

`n1224-delete-linked-file`, both hosts, with the shim: seed `library.lookup`,
`spaceIdOfRoom` and `canManageDoc`, append an own row whose text is
`see om://doc/<24-hex id>`, right-click it and press **Delete Message**. The
first choice calls `deleteEntry`; the second calls `deleteEntry`, then
`archiveDoc`. Recorded stubs; the store was not reached.

### Names in agent text (added 2026-12-18)

`AgentMarkdown` (`components/agent-md-components.tsx`) mounted on both hosts
(`n1218c-agent-markdown-link-names`): "Ask om://user/<known> and
om://user/<unknown> about it" reads "Ask @Zed Whole and @unknown member about
it", with no raw link. Docs, the draft dock and the topic anchor are still
pending.

### Act on the messages marked for your om (added 2026-12-25)

**Mark for agent** puts a bar over the composer (`Composer.tsx:466-656`) that
reads "✦ 2 marked". Press it to list the marked messages, jump to one or remove
it. Type an instruction, name a doc if the answer should go into one, and press
**Send to ✦**; or clear the set.

Driven 2026-12-25 on both hosts (`n1225-marked-bar`) with the shim. The fixture
has no marks of its own: borrow `marksFor`, `toggleMark` and `clearMarks` from
`ChatSession.prototype`, give `__om` a `marks` Map, an empty `ensureMarksLoaded`
and `saveMarks`, and an `emit` that bumps the version. Two marks list two
previews; removing one leaves "✦ 1 marked"; Send handed over
`["summarize these","notes/recap"]`. The send is recorded, so no agent ran.

## Gotchas

- **A mid-session `set viewport` can leave the hover toolbar dead.** A scripted
  session that drove the 390 px composer, switched back to 1440×900 and then
  hovered `#msg-ops-104` got **More** to "click" with zero `menuitem`s, and
  **Edit** mounted no editor. The same steps in a fresh session gave the
  19-item menu and the **Edit message** box. Start a new
  `AGENT_BROWSER_SESSION` after any viewport change before driving hover
  surfaces (2026-11-02, `/rooms/`).
- **The toolbar buttons have no `aria-label`.** Their names come from
  `title`, `find role button --name "Edit" --exact` reported no match on
  2026-10-30, and `button[aria-label="More"]` matches nothing. Click by
  `button[title="…"]` inside the row's `id` (`msg-<room>-<seq>`, or
  `dm-msg-<id>` in a DM).
- **Every verb is a fixture no-op except the clipboard.** The shell fixture
  stubs `toggleBookmark`, `togglePin`, `markUnreadFrom`, `removeUnfurls`,
  `askAgentAboutMessage`, `summarizeThreadWithAgent` and `captureFromSeq`
  as `noop` or `asyncNoop` (`shell-fixture.tsx:4219-4316`), and `openForward` never sets
  `forwardSource`. Prove the offer here; the effects need the daemon-pair lane.
  The copy verbs write to the clipboard, which this lane did not read back.
- A data attribute set by `eval` can vanish when React re-renders the row.
  Prefer the row's `id` in selectors after the hover.

## Verification record

**Last verified:** 2026-12-29 (nightly maintenance). **Product commit:** `d311d7da` (GitLab origin/main; rooms-client 0.131.0, built from its release commit; seven commits past the previous record). **Scope:** New on both hosts: ArrowRight on **Agent** moves focus into its flyout and ArrowLeft returns it, compared side by side with `cf5cf18f` (`n1218b-agent-flyout-keyboard-focus`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-28 apart from random values, dates, timing and the changes this guide now describes. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261229/r1/`.

**Previous record:** 2026-12-28 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** New on `/rooms/`: **Edit Message** from a message menu keeps the cursor in the edit box, in a room and in a DM (`n1228y-edit-room-*`, `n1228v-edit-dm-focus`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-27 apart from random values, dates and timing. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261228/r1/`.

**Previous record:** 2026-12-27 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** New: **P** on a message row (`n1227j-row-p-profile`, both hosts). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-26 apart from random values, dates and timing. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261227/r1/`.

**Previous record:** 2026-12-26 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** Corrected: a swiped row's style is cleared once it settles, so the reading is an empty string. The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-25 apart from random values, dates and timing. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261226/r1/`.

**Previous record:** 2026-12-25 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; three commits past `3e0ac28e`). **Scope:** New on both hosts: the bar for messages marked for your om (`n1225-marked-bar`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-24 apart from random values, timing and the differences named in the README pass note. **Limitations:** the new steps ran on recorded stubs, not a store or daemon. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261225/r1/`.

**Previous record:** 2026-12-24 (nightly maintenance). **Product commit:** `3e0ac28e` (GitLab origin/main; rooms-client 0.127.0; one Helm commit past `24f28b9b`). **Scope:** New on both hosts: deleting a message together with the files it links (`n1224-delete-linked-file`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195, run-owned lanes), because the Aside CLI could not connect to its local daemon: 835 block runs, every block of this guide included. Against 2026-12-23 no step failed; the nine readings that differed are random stand-in values, sampled panel-exit frames and other timings. Two blocks that first misread while three streams ran together matched when re-run alone. **Limitations:** the file deletes were recorded calls, not store writes. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261224/r1/`.

**Previous record:** 2026-12-23 (nightly maintenance). **Product commit:** `24f28b9b` (GitLab origin/main; rooms-client 0.127.0; 11 commits past `6abe757d`). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 to 18193, `/chat/` 18194 and 18195, openscape 18196, run-owned lanes), because the Aside CLI could not reach its local daemon: 786 block runs, every block of this guide included. Against 2026-12-21 and 2026-12-22 no step failed for a product reason; blocks whose readings differed under load, or that the Chat Wrapped banner covered, matched when re-run alone without the banner, or differed only in random ids, sampled exit frames and timings. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261223/r1/`.

**Previous record:** 2026-12-21 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-20 pass). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes), because `aside guide` reported a newer CLI, which only the operator updates: 732 block runs, every block of this guide included. Against 2026-12-20 no step failed for a product reason; blocks whose readings differed under load matched when re-run alone. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261221/r1/`.

**Previous record:** 2026-12-20 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-19 pass). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes), because `aside guide` reported a newer CLI, which only the operator updates: 720 block runs, every block of this guide included. Against 2026-12-19 no step failed for a product reason. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261220/r1/`.

**Previous record:** 2026-12-19 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-18 pass). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes), because Aside could not inspect its windows all night: 706 block runs, every block of this guide included. Blocks whose page did not boot under load were re-run alone. Against 2026-12-18 and 2026-12-17 no step newly failed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261219/r1/`.

**Previous record:** 2026-12-18 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-17 pass). **Scope:** New (both hosts unless the section says otherwise): **Turn into topic**'s hand-off, the Agent flyout by keyboard (gap still open), forwarded text with no live links, and names in agent text. The full scripted re-drive, driven in Aside for the first time (`aside repl` through the step translator `vomc-tools/aside/aside-run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes, storage cleared per block). Every block ran, including those of this guide; the 13 blocks that need a network route or a file upload ran on agent-browser. Against 2026-12-17 no step newly failed. **Limitations:** the new proofs use stub sessions, mounted components and recorded calls, so they cover what the app shows and calls, not the wire. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261218/r1/`.

**Previous record:** 2026-12-17 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; one commit past `3d43e5a7`, which adds `/compact`). **Scope:** New: the Shift-held button set, both hosts. Also the full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186, `/chat/` 18187, openscape 18188, run-owned lanes): all 546 block runs finished, including every block that belongs to this guide, with no new failing step against 2026-12-16. **Limitations:** the new proofs use stub sessions, stores and fetch answers, so they cover what the app shows and sends, not the wire. The others are unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261217/r1/`.

**Previous record:** 2026-12-16 (nightly maintenance). **Product commit:** `3d43e5a7` (GitLab origin/main; rooms-client 0.127.0; one commit past `fc7e2301`, a Docker base-image digest with no source change). **Scope:** Shift+Delete on a focused row asks first (both hosts; corrected), the **Mark for agent** chord is corrected, and the People-pane menu flips at the corner. Also the full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186, `/chat/` 18187, openscape 18188, run-owned lanes): all 459 block runs finished, including every block of this guide, and matched the 2026-12-15 logs step by step apart from last night's load failures, random stand-in values and sampled panel states. **Limitations:** The user menu and **Agent** flyout flips. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261216/r1/`.

**Previous record:** 2026-12-15 (nightly maintenance). **Product commit:** `fc7e2301` (GitLab origin/main; rooms-client 0.127.0; three commits past `5549214b`: the server-emoji who-reacted card heading (`d89aa5a2`, `82f04a65`) and whole-role picks in Create Topic (`fc7e2301`)). **Scope:** The full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187, openscape 18188, run-owned lanes). The machine ran at load 15–53, so pages that stayed unbooted were re-run alone (four passes, the later ones waiting for boot) until all 446 block runs had finished on this tree, including every block of this guide. Compared step by step with the 2026-12-14 logs: the same 25 known steps failed; the remaining differences were random stand-in values, sampled sheet and panel states, load races that matched when re-run alone, and the delta changes recorded in the README pass note. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261215/r1/`.

**Previous record:** 2026-12-14 (nightly maintenance). **Product commit:** `5549214b` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-13 pass). **Scope:** The full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18189 in two streams, `/chat/` 18190, openscape 18191, run-owned lanes). All 446 block runs finished, so every block of this guide ran tonight, including the per-night sub-feature blocks that the 2026-12-13 pass did not reach. Each step was compared with the 2026-12-11 logs, and the `n1212` blocks with the 2026-12-13 logs: 3146 steps identical, 531 numbers only, and nine other differences. Those were random custom-emoji stand-in code points and a UUID, three sampled sheet and panel-exit states, and two load races (`sealed-copy-approve` step 09 and `nav-core` step 45) that matched when re-run alone. The same 25 known steps failed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261214/r1/`.

**Previous record:** 2026-12-13 (nightly maintenance). **Product commit:** `5549214b` (GitLab origin/main; rooms-client 0.127.0; one commit past `d1f4be88`: dompurify 3.4.17 → 3.5.0, no source change). **Scope:** A time-boxed scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18189 in two streams, `/chat/` 18190, run-owned lanes), compared step by step with the 2026-12-11 logs. This guide's own blocks all ran. Over the 274 blocks that finished (440 ran on 2026-12-11), 1997 steps were identical and 338 differed only in numbers. The 20 other differences, in six blocks, came from pages that had not booted under load or from sampled panel-exit animation states. Re-running those six blocks alone matched 2026-12-11 apart from the samples. Every other failing step is a known one. **Limitations:** unchanged from the previous record. The older per-night sub-feature blocks that did not finish tonight keep their 2026-12-11 proof. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261213/r1/`.

**Previous record:** 2026-12-11 (nightly maintenance). **Product commit:** `d1f4be88` (GitLab origin/main; rooms-client 0.127.0; three commits past `00128c25`: who may create, move and delete roles (`05bc9354`), the pair scripts signing in through `/auth-v2` (`d1f4be88`), and a CI switch). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), then the `n1207`, `n1208`, `n1209`, `n1210`, motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-10 logs: apart from ids, sampled animation states and the random stand-in characters of custom emojis, nothing changed (streams 3011 steps identical, 16 numbers only, the same 24 known failing steps). **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261211/r1/`.

**Previous record:** 2026-12-10 (nightly maintenance). **Product commit:** `00128c25` (GitLab origin/main; rooms-client 0.127.0; three commits past `57781089`: the composer's cross-tab draft lease and ZKP-only password sign-in). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), then the `n1207`, `n1208`, `n1209`, motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-09 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. Line citations into `Composer.tsx` and `lib/session.ts` re-pointed to `00128c25` by the kept remapper, each content-checked. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261210/r1/`.

**Previous record:** 2026-12-09 (nightly maintenance). **Product commit:** `57781089` (GitLab origin/main; rooms-client 0.127.0; six commits past `86a37374`). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-08 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. Added from source (`57781089`): pin, delete, link-preview removal and quote now reach a topic's older rows; the lane helpers are proved at the method level in message-editing.md. **Limitations:** pin, delete, link-preview removal and quote on a real older topic row are not driven; otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261209/r1/`.

**Previous record:** 2026-12-08 (nightly maintenance). **Product commit:** `86a37374` (GitLab origin/main; rooms-client 0.127.0). Its tree equals `d7dab2cd`, because `86a37374` reverts the 2026-12-07 redesign and its follow-ups. **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-07 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261208/r1/`.

**Previous record:** 2026-12-07 (nightly maintenance). **Product commit:** `d7dab2cd` (GitLab origin/main; rooms-client 0.127.0; unchanged since the 2026-12-05 pass). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-06 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261207/r1/`.

**Previous record:** 2026-12-06 (nightly maintenance). **Product commit:** `d7dab2cd` (GitLab origin/main; rooms-client 0.127.0; unchanged since the 2026-12-05 pass). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-05 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261206/r1/`.

**Previous record:** 2026-12-05 (nightly maintenance). **Product commit:** `d7dab2cd` (GitLab origin/main; rooms-client 0.127.0; six commits past `5cf93422`: `/resolve`, resolve-prompt and Add People focus from the topic menu, and badge posting with the auto-send switch removed). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-04 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261205/r1/`.

**Previous record:** 2026-12-04 (nightly maintenance). **Product commit:** `5cf93422` (GitLab origin/main; rooms-client 0.127.0; two commits past `811bbe49`: the category Notification Settings flyout and Create Topic opening from every entrance). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-03 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261204/r1/`.

**Previous record:** 2026-12-03 (nightly maintenance). **Product commit:** `811bbe49` (GitLab origin/main; rooms-client 0.127.0; one commit past `f72bacbc`: the watch Send switch). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-02 logs: apart from timing samples, ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261203/r1/`.

**Previous record:** 2026-12-02 (nightly maintenance). **Product commit:** `f72bacbc` (GitLab origin/main; 34 commits past `84f91cfb`: the channel topic in the header replacing alert Notes, custom emoji pictures, origin card, drawing in the box, compress and convert, Manage Emojis, DM message links, the stale lazy-surface copy). **Scope:** New tonight: the DM bubble menu's 14 entries with **Copy Message Link**, copying `https://openmarket.xyz/chat/dms/c1/msg/m2`, on both hosts. The rest by the re-drive. **Limitations:** the DM Shift toolbar button was not found on the default DM layout. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261202/r1/`.

**Previous record:** 2026-12-01 (nightly maintenance). **Product commit:** `84f91cfb` (GitLab origin/main; 13 commits past `49bc8c00`: custom server emojis, alert header Notes in both header kinds, the topic list's Resolved view, the Board article card). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-30 logs: apart from timing samples, date drift and flaky steps that also flip on a `49bc8c00` baseline, no step that passed then fails now. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261201/r1/`.

**Previous record:** 2026-11-30 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; no commits past the 2026-11-29 pass). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-29 logs at the same tree: apart from timing samples and date drift, no step that passed then fails now. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261130/r1/`.

**Previous record:** 2026-11-29 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; no commits past the 2026-11-28 pass). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-28 logs at the same tree: apart from timing samples, date drift and last night's fixed steps, every step gave the same result. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261129/r1/`.

**Previous record:** 2026-11-28 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; 12 commits past `5acbd605`). **Scope:** the `actions-rooms` block was fixed for Escape closing one menu level at a time and re-run green. Then the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, with the `notesForRoom` init script on every session. Every step was compared mechanically with the 2026-11-27 logs at `5acbd605`; apart from timing, dates and the blocks that crashed then on the `notesForRoom` fixture bug, every step gave the same result, so no regression came from the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261128/r1/`.

**Previous record:** 2026-11-27 (nightly maintenance). **Product commit:** `5acbd605` (GitLab origin/main; rooms-client 0.125.0; 27 commits past `0f3fd22c`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, with a `notesForRoom` init script on every session (see alerts.md, Gotchas). Every block a judge flagged was re-run alone on this tree and on a baseline worktree at `0f3fd22c` (18189/18190); the results matched, so no regression came from the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261127/r1/`.

**Previous record:** 2026-11-26 (nightly maintenance). **Product commit:** `0f3fd22c` (GitLab origin/main; rooms-client 0.125.0; 7 commits past `557ee9ed`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time; two read-only judges compared every result with its expectation and each flagged block was re-run alone. This guide's source did not change in the delta. **Limitations:** the reply-strip readback was not re-proved (step fault, carried). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261126/r1/`.

**Previous record:** 2026-11-25 (nightly maintenance). **Product commit:** `557ee9ed` (GitLab origin/main; rooms-client 0.125.0; 11 commits past `9c697d6e`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time; every failing step was re-run alone and compared with this guide. This guide's source did not change in the delta. **Limitations:** the reply strip readback after **Reply** returned nothing in the step (the toolbar sat under the recent-emoji strip); 18-entry **More** menu, Delete confirm and the touch sheet (21 items) re-proved. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261125/r1/`.

**Previous record:** 2026-11-24 (nightly maintenance). **Product commit:** `9c697d6e` (GitLab origin/main; rooms-client 0.125.0; 22 commits past `4b6f42b4`). **Scope:** `/rooms/` (18186): own-message checklist ticks on `tape=checklist` (click and Enter keep focus; Space moves it to the composer), ana's read-only markers, the role card through the shim ("Devops — 2", ana, dax), **Reply** and **Cancel reply**, the core-path re-drive incl. the long-press sheet and swipe. **Limitations:** the DM tick, a refused tick and `/chat/` ticks (no seed) were not driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261124/r1/`.

**Previous record:** 2026-11-22 (nightly maintenance). **Product commit:** `4b6f42b4` (GitLab origin/main; rooms-client 0.124.0; one commit past `84e88e56`). **Scope:** `/rooms/` (18186): the hover toolbar; the 18-entry **More** menu and the four-entry **Agent** flyout; **Forward** through the shim; the 18-entry right-click menu on an own message and 14 on someone else's; focused-row keys (ArrowDown, R, E, Delete, +); the 13-entry DM message menu; the Devops role popover through the shim; the image menu and **Open in Browser**; at 390×844 the long-press sheet (21 entries) and the swipe (45 px, 60.9 px). **Limitations:** the toolbar **Reply** click raced the forward dialog in tonight's run and was not re-read; **R** proved the same strip. Menu effects are fixture no-ops. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261122/r1/`.

**Previous record:** 2026-11-20 (nightly maintenance). **Product commit:** `7e3f0cde` (GitLab origin/main; rooms-client 0.122.0; 16 commits past `12f1ea24`). **Scope:** `/rooms/` (18193): kyle's `#msg-ops-104` **More** lists 18 entries off Projects (React ×4, Add Reaction, Reply, Turn into topic..., Forward, Edit Message, Copy Text, Copy Message Link, Bookmark Message, Save to Your Library, Pin Message, Mark Unread, Agent, Delete Message, Copy Message ID); another author's `#msg-ops-110` lists 15. **Limitations:** a re-read of the menu only; no item was pressed and `/chat/` was not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261120/r1/` (frame 22).

**Previous record:** 2026-11-18 (nightly maintenance). **Product commit:** `c19e2f70` (GitLab origin/main; rooms-client 0.119.0; 28 commits past `c18cfa37`). **Scope:** `/rooms/` (18181) and `/chat/` (18182), fixture init (README): toolbar **Reply** on `#msg-ops-110` put **Video attached** after the quoted text in the strip and on the sent row's quote line on both hosts; on `/rooms/` `lateImage=1` `#msg-ops-101` gave **Image attached**. On `/rooms/`, with the session-capture and Projects stubs, **Make a ticket** quoted a link-led `#msg-ops-110` as `@nova could you rerun the job, cc @admin`. **Limitations:** the poll quote, "Click to see message", the DM quotes and the file glyph were not driven (no seed); menu counts were not re-driven (the 2026-11-15 record stands). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261118/r1/`.

**Previous record:** 2026-11-17 (nightly maintenance). **Product commit:** `c18cfa37` (GitLab origin/main; rooms-client 0.119.0; 14 commits past `96644a29`). **Scope:** `/rooms/` (18171), people stub, session-capture shim and Projects stub: **Forward** on `#msg-ops-110`, rewritten to carry a user link and `om://role/admin`, showed a source card naming **@Nova Reyes** and **@admin**. **Make a ticket from this message** on a link-led `#msg-ops-110`, with `openTodoPromote` and `isAppAccount` stubbed, opened **Make a ticket** with title **Rerun the job**, the Assignee set and "the person the message addressed". A link to a non-member read **Unassigned**. **Limitations:** no ticket was created and no forward sent; the defang of forwarded text is unit-only; `/chat/` was not driven for these two (shared code); the menu counts and the Agent flyout were not re-driven (the 2026-11-15 record stands). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261117/r1/` (frames 09, 10).

**Previous record:** 2026-11-15 (nightly maintenance). **Product commit:** `96644a29` (GitLab origin/main; rooms-client 0.118.0; 8 commits past `62fcc01a`). **Scope:** `/rooms/` (18175) and `/chat/` (18176), people stub, and the Projects stub where named: the hover toolbar has no to-do promote on a bare fixture and **Make a ticket from this message** with the stub; kyle's `#msg-ops-104` **More** lists 18 entries bare and 19 with the stub; `#msg-ops-110` lists 15 and 16. **Limitations:** no menu verb was pressed; the Agent flyout and the menu flip were not re-driven (2026-11-13 and 2026-11-05 records stand). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261115/r1/` (frames 02, 08, 09, 15, 16).

**Previous record:** 2026-11-13 (nightly maintenance). **Product commit:** `504b08d5` (GitLab origin/main; rooms-client 0.117.0; 32 commits past `eae9681d`). **Scope:** `/rooms/` (18170) and `/chat/` (18171), people and Projects stubs: the **More** menu (19 entries, **Ticket** in place of **To-do**); the **Agent** flyout with **Copy for Agent** on `/rooms/` and without it on `/chat/`; `tape=lists` task markers as `role=img`. **Limitations:** no menu verb's effect was driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261113/r1/` (frames 21-23).

**Previous record:** 2026-11-10 (scheduled maintenance). **Product commit:** `eae9681d` (GitLab origin/main, rooms-client 0.115.0). **Scope:** `/rooms/` (18141) and `/chat/` (18142) with the people stub and the session-capture shim. Focused-row keys on both hosts: ArrowDown, **R** (reply strip), **Delete** (**Delete Message**), **+** (**Choose an emoji**, then `:100:` stamped `ops:108:💯`), **M** (the menu: 11 items read 0.8 s after the key on `/rooms/`, 19 on `/chat/`; see the settling note under Sub-features), **P** (**Profile for ana**, with the `openProfileCard` stub), **E** (**Edit message**; on `/chat/` only with the `beginEdit` stub, and empty). On `/rooms/` only: **Enter** on the mosaic row opens the viewer; the image menu's three items with their window.open, download and clipboard effects; the pending-scan branch rendering nothing where a clean URL-less image shows "Image unavailable" and Retry. The @role popover on both hosts (`r-devops` on `/rooms/`, Full Stack injected on `/chat/`). **Limitations:** no real clipboard read-back; the disabled **Copy Image** state is not reachable (a pending attachment has no URL); Shift+Delete, and the menu verbs' effects, not driven; `/chat/` lacks the image, late-image and role seeds. Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261110/r1/`.

**Previous record:** 2026-11-09 (scheduled maintenance). **Product commit:** `16da8ecf` (GitLab origin/main; one CI-only commit past `82390825`). `/rooms/` (18141) and `/chat/` (18142), with the people stub and the session-capture shim: `#msg-ops-104` **More** → **Forward** opens **Forward message** with **Comment** and a disabled **Forward**, on both hosts; on `/rooms/`, 19 menu entries on the same row. **Limitations:** no destination was picked and nothing was forwarded. Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261109/r1/`.

**Previous record:** 2026-11-09 (nightly maintenance). **Product commit:** `82390825` (GitLab origin/main; rooms-client 0.114.0; 49 commits past `08fe407b`). **Scope:** `/rooms/` and `/chat/`, with the people stub: `#msg-ops-104` toolbar **More** lists 19 entries on both hosts (Forward, Edit Message, Copy Text, Copy Message Link, Bookmark Message, Save to Your Library, Pin Message, Mark Unread, Agent, Delete Message, Copy Message ID, …). **Limitations:** keyboard flyout not re-driven tonight (unchanged since 2026-11-08). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261109/r1/`.

**Previous record:** 2026-11-08 (nightly maintenance). **Product commit:** `08fe407b` (GitLab origin/main; rooms-client 0.112.0; unchanged since the 2026-11-07 pass). **Scope:** `/rooms/` (18183) and `/chat/` (18184): the keyboard **Agent** flyout re-driven with `focus()` instrumented (the call lands while the flyout is `visibility: hidden`); at 390×844 the long-press sheet with 22 items. **Limitations:** every verb is a fixture no-op. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261108/r1/`.

**Previous record:** 2026-11-07 (nightly maintenance). **Product commit:** `08fe407b` (GitLab origin/main; rooms-client 0.112.0; 89 commits past `ea399e62`). **Scope:** `/rooms/` (18180) and `/chat/` (18181): `msg-ops-104` **More** lists 19 entries; the hover toolbar's to-do button is titled **Add to Channel To-dos**; at 1440×700 `msg-ops-110` **More** (button top 546) opens the 16-entry menu at `top 151`, `bottom 542`, `--pop-origin: bottom right` on both hosts. Keyboard: Enter or ArrowRight on **Agent** opens the flyout (`aria-expanded="true"`, 4 entries) but focus stays on **Agent**, on both hosts. **Limitations:** **Make ticket** needs a records-mode server; the flyout's ArrowLeft/Escape close could not be reached by keyboard. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261107/r1/`.

**Previous record:** 2026-11-06 (nightly maintenance). **Product commit:** `ea399e62` (GitLab origin/main; rooms-client 0.111.0; 74 commits past `873a57ce`). **Scope:** `/rooms/` (18180) and `/chat/` (18181) `msg-ops-104` toolbar **More**: 19 entries on both (four quick tiles, React … Copy Message ID); no revisit or ticket item was added. **Limitations:** menu flips and the **Agent** flyout not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261106/r1/`.

**Previous record:** 2026-11-05 (nightly maintenance). **Product commit:** `873a57ce` (GitLab origin/main; rooms-client 0.109.1; 17 commits past `ce14d4ba`). **Scope:** `/rooms/` (18170) and `/chat/` (18171) at 1440×700: `msg-ops-110` **More** near the bottom flips the 16-entry menu up to end 4 px above the button; a right-click at y 681 flips it to end 2 px above the cursor (`/rooms/`); a sidebar `contextmenu` dispatched below the fold (y 917) seated its 3-entry menu (**Create Category**, **Invite People**) at `bottom 692`, inside the 8 px margin. **Limitations:** the user, People-pane and **Agent** flyout flips were not driven; the late-row re-placement is proved only by `test/context-menu-position.test.ts`. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261105/r1/` (`18`–`22`).

**Previous record:** 2026-11-04 (nightly maintenance). **Product commit:** `ce14d4ba` (GitLab origin/main; rooms-client 0.109.1; 16 commits past `ba4389e7`). **Scope:** `/rooms/` (18160) and `/chat/` (18161): right-click on `msg-ops-104` (kyle) lists the 19 `menuitem`s; on `/rooms/` a row from dax lists 16 (no Edit Message, Pin Message or Delete Message). **Limitations:** the **Agent** submenu was not opened. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261104/r1/` (`msg-02-menu`, `msg-03-menu-104`).

**Previous record:** 2026-11-03 (nightly maintenance). **Product commit:** `ba4389e7` (GitLab origin/main; rooms-client 0.108.0; one CI-only commit past `3f8f24bc`). **Scope:** `/rooms/` (18143) and `/chat/` (18144): the `msg-ops-104` hover toolbar (nine title-named buttons); **More** opens 19 entries; the **Agent** submenu (**Copy for Agent**, **Mark for agent ⌥M**, **Ask about this...**, **Capture to doc from here**); `reply=1` reads **Replying to dax**; the `dm-msg-m2` bubble menu has 13 items on both hosts. **Limitations:** the `/rooms/` bubble menu missed twice before opening, so re-read after a short wait. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261103/r1/` (`ma-*`).

**Previous record:** 2026-11-02 (scheduled maintenance). **Product commit:** `3f8f24bc` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18141) and `/chat/` (18142): hover `#msg-ops-104` → toolbar **More** → 19 `menuitem`s on both (👍, 🔥, 😂, ❤️, React, Reply, Topic, To-do, Forward, Edit Message, Copy Text, Copy Message Link, Bookmark Message, Save to Your Library, Pin Message, Mark Unread, Agent, Delete Message, Copy Message ID); `reply=1` → **Replying to dax** with **Cancel reply** on both. **Limitations:** the DM menu, right-click, swipe and long-press were not re-driven; a first scripted attempt after a viewport change returned 0 items (new gotcha). Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261102/r1/`.

**Previous record:** 2026-11-02 (nightly maintenance). **Product commit:** `3f8f24bc` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18137) and `/chat/` (18138): the hover toolbar (React 👍 / 🔥 / 😂, Add reaction, Reply, Edit, Turn into topic, Add to Channel To-dos, More, all `title`-named); **Reply** focuses the composer with **Cancel reply**; **More** and a right-click each list 19 entries (👍 🔥 😂 ❤️, React, Reply, Topic, To-do, Forward, Edit Message, Copy Text, Copy Message Link, Bookmark Message, Save to Your Library, Pin Message, Mark Unread, Agent, Delete Message, Copy Message ID); **Agent** → Copy for Agent, Mark for agent ⌥M, Ask about this..., Capture to doc from here (`/rooms/`); the DM More menu (13, with **Edit Message**); at 390×844 on `/rooms/` the paced touch swipe (45 px hint, 60.9 px, settle to 0, **Replying to kyle**) and the 700 ms long press → `.msg-sheet[role=menu][data-mobile-sheet]` with 22 items. **Limitations:** the toolbar **More** listed 19, not the 11 recorded on 2026-10-31 and 2026-11-01, on both hosts and with a real click (see the Message menu bullet); pull to refresh was not re-attempted. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261102/r1/`.

**Previous record:** 2026-11-01 (nightly maintenance). **Product commit:** `936f5b64` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18137) on `msg-ops-104`: a right-click lists 19 items (the four quick emoji, React, Reply, Topic, To-do, then the eleven verbs through **Copy Message ID**) and the hover toolbar's **More** lists the eleven verbs; the **Agent** submenu (Copy for Agent, Mark for agent, Ask about this..., Capture to doc from here); the toolbar (React 👍 / 🔥 / 😂, Add reaction, Reply, Edit, Turn into topic, Add to Channel To-dos, More); toolbar **Reply** → **Replying to kyle: …** with the composer focused and **Cancel reply**; `?reply=1` → **Replying to dax**; at 390 a long press opened the 22-item sheet and a swipe past 56 px set the same reply target (section above). `/chat/` (18138): the right-click and **More** menus, the **Agent** submenu and the toolbar **Reply**. **Limitations:** every verb is still a fixture no-op; **Turn into topic** and **Add to Channel To-dos** stay inert; pull to refresh did not fire. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261101/r1/` (`actions-01` to `actions-06`, `touch-01`, `touch-02`, `chat-10`, `chat-11`).

**Previous record:** 2026-10-31 (nightly maintenance). **Product commit:** `936f5b64` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18135): hover `msg-ops-104` → toolbar **React 👍 / 🔥 / 😂**, **Add reaction**, **Reply**, **Edit**, **Turn into topic**, **Add to Channel To-dos**, **More**; **More** → 11 items; a right-click on the row → 19 items; **Agent** → **Copy for Agent**, **Mark for agent** ⌥M, **Ask about this...**, **Capture to doc from here**; `?reply=1` strip and **Reply** retarget; **Turn into topic** inert. `?view=dm&dm=ana`: `#dm-msg-m2` **More** → 13 items. `/chat/` (18136): the same toolbar, **More** → 11, **Agent** submenu (4), DM **More** → 13, `?reply=1` and the **Reply** retarget. **Limitations:** Every verb is a fixture no-op; the clipboard was not read back; **File as source**, **Summarize thread** and **Remove Link Previews** have no seed. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261031/r1/`.

**Previous record:** 2026-10-30 (scheduled maintenance). **Product commit:** `47cb13bf` (GitLab origin/main; rooms-client 0.108.0). **Scope (`/rooms/`, fixture lane):** On `#ops` `msg-ops-104`, the hover toolbar showed its nine title-named buttons, and **More** opened the 19-item menu listed above. Hovering **Agent** opened the submenu with **Copy for Agent**, **Mark for agent ⌥M**, **Ask about this...** and **Capture to doc from here**. On `#/dm/ana`, `dm-msg-m2`'s **More** opened the 13-item DM menu, and **Edit Message** opened the focused editor. **Limitations:** No verb was pressed for its effect (every one is a fixture no-op), the clipboard was not read, and `/chat/` was not driven. **File as source**, **Summarize thread** and **Remove Link Previews** have no seed. Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261030/r1/` (frames 49-50, 52).
