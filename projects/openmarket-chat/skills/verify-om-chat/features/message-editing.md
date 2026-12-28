# Message editing

## Sub-features

- Enter and the save button commit changed text.
- An unchanged save closes the editor without a transport request or new edit timestamp.
- Changing text and restoring it before saving also closes without an edit.
- A previously edited message keeps its existing edit metadata on an unchanged save.
- Escape cancels; Shift+Enter adds a newline. A completion menu consumes these keys first. With Vim mode on (`4f2accbc`), Escape enters NORMAL instead, **Shift+Escape** cancels, and Enter in normal or visual mode is a motion that neither saves nor closes. The hint then reads "shift+escape to cancel • enter to save" with the mode badge `.inline-edit-hint .composer-vim-mode[data-vim-mode]` in front (`InlineMessageEditor.tsx:365`, `:885-886`), and a `.vim-block-cursor` shows outside insert mode.
- Saving an empty edit does not save: it opens the **Delete Message** confirm ("This removes the message for everyone in the channel and cannot be undone.", **Delete**) through `requestRoomMessageDelete` (`MessageRow.tsx:472-502`, `:2527-2533`; `d3aebbb5`). A **CharCounter** (`span.composer-char-counter`) shows within 200 characters of the cap and an over-cap save is refused (`InlineMessageEditor.tsx:602`, `:894-895`). In a DM the cap is 10,000 characters (`ChatPane.tsx:4413`): driven 2026-11-21, see "The DM edit cap" below. The room cap is source only.
- Topic labels return to canonical references on save. Empty poll captions stay empty; clearing a nonempty caption remains a real edit.
- A role mention edits as a snug `@Name` chip (`f8baae2a`). The edit box binds the message's `om://role/<id>` references with the room, so the value reads `@Devops` rather than the URI, and the chip is as wide as its name. A colored role gets `composer-token-role-colored` and `--role-color`; since `6a118e07` the colour is read from the link's role, `session.roleByRefId(id).color` (`InlineMessageEditor.tsx:328-329`, painted through `DraftBackdrop.tsx:42`). A role name typed into the edit box paints no chip, and neither does a mention inside code: with `roleEdit=1`, appending `` @traders and `@ana` `` leaves the three seeded chips (`@Devops`, `@ana`, `@dax`) and adds none (driven 2026-11-20 on `/rooms/`). Saving sends the `om://role/…` URI again, and a role picked from the edit box's `@` menu binds the same way.
- Since `ef005693` and `bc08428c` a person picked in the edit box's `@` menu is bound to their id and saves as `om://user/<id>`, as in the composer (source and unit tests; not driven).
- Since `3387846a` a typed `@username` saves as its holder's link too, by the composer's rule ([composer-and-sending.md](composer-and-sending.md), "A typed username goes out as its holder's link"). The box paints `composer-token-mention` on a name that will convert. A ticket's text resolves among the server's people, a room message among the room's, a DM message among the DM's. An unchanged save converts nothing and writes the text back as it was (`603275fc`; `InlineMessageEditor.tsx:586-594`).
- The edit box's `@` menu offers only your own agents and greys them while your om is off (`d08eb47d`; `InlineMessageEditor.tsx:232-245`). With `?view=room&alerts=quiet&roleEdit=1&agentPicker=offline` on `/rooms/`, type ` @arg` at the end of **Edit message**: one option, `argue`, "offline · your om is off", `aria-disabled="true"`, and Tab inserts nothing. With `agentPicker=1` the same Tab leaves `@argue ` (driven 2026-11-18).
- A custom server emoji is drawn in the edit box as in the composer (`bc1b21f8`; `InlineMessageEditor.tsx:861`), and saving writes its link back, never the stand-in character (`outbound.ts`). Source and unit tests only (`packages/chat-ui/test/composer/custom-emoji-typed.test.tsx`); see [custom-emojis.md](custom-emojis.md).
- The edit box's `:`, `@` and `#` list opens beside the line being typed, not off the edge of the whole box (`bf35e635`). The box grows with the whole message, so in a message taller than the chat both edges are off screen. The list hangs off a `.inline-edit-popover-anchor` band that spans the caret's line plus the box's inset (`InlineMessageEditor.tsx:462-494`, `:648-658`; `lib/caret-popover.ts:45-62`, the line measured by `textareaLineAt`, `:99`). It opens on the roomier side of that band, and the list is capped to the room there, between 120 and 490 px. On a first line the band starts at the box's top edge and on a last line it ends at the box's bottom edge, which is where the list always opened. Arrowing through the list scrolls only the list, never the chat (`ComposerAutocomplete.tsx:192-206`). At 768 px and narrower the painted text and the width measure take the textarea's 16 px floor (`inline-message-editor.css:127-132`). Driven 2026-12-09 on both hosts, see "The completion list beside the caret" below.
- A topic's older messages open and save the editor (`57781089`). A busy channel's window holds only its newest rows, so a topic's older rows are held by its lane alone; **Edit**, the save, a checklist tick, delete, pin, link-preview removal and a poll vote all read and write the row wherever it is held (`findHeldRoomRow`, `replaceHeldRoomRow`, `lib/topic-lane.ts:97`, `:118`; `lib/session.ts:30861`, `:30934`). Before, **Edit** on such a row did nothing. Driven 2026-12-09 at the method level on both hosts, see "Editing a topic's older message" below.
- Typing in the edit box no longer writes the box back on each key (`24f28b9b`). The box is uncontrolled: the text is pushed into it only when it differs, as after a completion or an emoji (`InlineMessageEditor.tsx:216-229`). Before, each key restyled the whole page and typing stalled in a server with many topics. Driven 2026-12-23 on both hosts, see "Typing in the edit box" below.
- The editor opens only in the room the edit began in (`4ed7d8e1`, `MessageRow.tsx:1184-1189`, `session.editingRoom`). It matters in a combined channel, whose tape holds several rooms. The shell fixtures do not stub `editingRoom`, so **Edit** opens nothing there until you set `__om.editingRoom = null` (the `channel-kinds` init does).
- The edit box's `@` list says who is away ([away-notes.md](away-notes.md)).

## How to get to it (user POV)

In a channel, click your message and choose Edit in its toolbar. In a DM, click your outgoing message, choose More, then Edit Message. The editor is named Edit message. Its hint buttons are named cancel and save.

The empty composer also offers Arrow Up to edit your last message when the conversation is at the bottom and the composer is in the public plane. Inside a topic, Up picks your newest message among that topic's rows, its older lane-held rows included, not the channel's newest (`lib/session.ts:30872-30897`).

## Driving it with control-om-chat

Open `tools/visual/shell-fixture.html?view=room&alerts=quiet` or the same route with `view=dm`, using the assigned lane and `control-om-chat url`.

Use the channel toolbar button named Edit — with two precisions measured on
lane 18119, because the obvious spelling of each fails.

The row toolbar is `.msg-toolbar hidden group-hover:flex`: a **CSS** hover,
not a JS one. Dispatching synthetic `mouseover`/`mouseenter`/`pointerover` at
the row leaves it hidden, so a probe built that way reports no Edit control and
reads like the feature is gone. Use `agent-browser hover <selector>`, which
drives a real pointer. Mark the row you want first — the fixture has two
outgoing messages, both labelled `Message from kyle`:

```bash
agent-browser eval '(()=>{const r=[...document.querySelectorAll("[data-message-row]")]
  .find(x=>/Message from kyle/.test(x.getAttribute("aria-label")||""));
  r.setAttribute("data-probe","1");return "marked";})()'
agent-browser hover '[data-probe]'
sleep 0.6                      # let the toolbar settle (see Gotchas)
agent-browser find role button click --name "Edit" --exact
```

`--exact` is not optional. The control carries no `aria-label` — its accessible
name comes from `title="Edit"` — and an inexact match also hits the sidebar's
`Edit ops`, `Edit signals`, `Edit macro` and `Edit equities`, which edit
channels rather than messages. Proven: with the hover held and `--exact`, the
click lands and `[aria-label="Edit message"]` mounts focused. On 2026-10-30
(agent-browser 0.33.2) `find role button click --name "Edit" --exact` reported
no match while the hovered toolbar was showing `title="Edit"`. Click it by
selector instead: `agent-browser click '#msg-ops-104 .msg-toolbar button[title="Edit"]'`
(the row's `id` is `msg-<room>-<seq>`). The DM bubble's buttons are also
title-only: hover `#dm-msg-m2` and click `#dm-msg-m2 button[title="More"]`;
`aria-label="More"` matches nothing. For DMs, the row has the accessible label Message from kyle, the bubble toolbar has More, and its menu item is Edit Message. After opening, wait for the textbox named Edit message and focus it before pressing Enter. Use the button named save for the mouse path.

Capture the open editor and the result, including accessibility snapshots. Observe the target message's content and edit metadata and record outbound edits. Include a changed-content control to prove that the save path actually ran.

The 2026-09-09 unchanged-edit run attached actual ChatSession edit methods to the fixture's loaded state with a recording transport. Its reproducible adapter and browser script live in `/Users/dboon/Documents/dev-notes/unchanged-message-edit/`. The channel and DM journeys proved unchanged Enter, reverted Save, and genuine edits. The channel journey also proved preservation of an existing edit timestamp. DM timestamp preservation was covered by the session regression.

### A role mention in the edit box (added 2026-11-07)

`?roleEdit=1` posts kyle's message "**Need from om://role/r-devops**" with a
line of member mentions and opens it already in the edit box
(`tools/visual/shell-fixture.tsx:1550-1561`, `:1885`). It exists on `/rooms/`
only; the `/chat/` fixture has no such seed.

```bash
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=room&alerts=quiet&roleEdit=1')"
agent-browser eval '(()=>{const t=document.querySelector("textarea[aria-label=\"Edit message\"]");return JSON.stringify({value:t.value,toks:[...document.querySelectorAll(".composer-token")].map(e=>e.textContent+"|"+e.className)})})()'
#   value "**Need from @Devops**\n- @ana @dax: please review the retention plan"
#   toks @Devops|composer-token composer-token-role, and nothing else: since `ca24a4b2` a typed @ana or @dax is
#   plain text unless it names a member with a 24-hex id (read again 2026-11-22; they were mention chips before)
```

Driven 2026-11-07 on `/rooms/`: the `@Devops` chip measured 70 px for 66 px
of text with 2 px side padding, and the value held no `om://role`. Do not
test the `@` pick with another role here: the fixture's role-name stub
(`bindComposerUrisFor`, `shell-fixture.tsx:4223-4230`) knows only `r-devops`, so picking
**@traders** shows `@role:r-trader` and the raw URI. That is the stub, not the
product.

### A typed username in the edit box (added 2026-11-21)

With the people stub and the session-capture shim (README), on
`?view=room&alerts=quiet&roleEdit=1` (`/rooms/` only):

```bash
agent-browser eval '(()=>{const o=window.__om,NOVA={userId:"6650a1b2c3d4e5f6a7b8c9d0",username:"nova",handle:"nova",presence:"online",tier:"member"};
  o.membersFor("ops").push(NOVA);o.rosters.get("ops").members.push(NOVA);
  window.__edits=[];const f=o.commitEdit;o.commitEdit=function(...a){window.__edits.push(a[0]);return f.apply(this,a)};
  o.isAppAccount=()=>false;
  o.version=Number(o.version)+1;o.closeConfirm();return 1})()'
# focus the edit box (textarea:not(.composer-field)) and press Enter with nothing changed:
#   __edits ["**Need from om://role/r-devops**\n- @ana @dax: please review the retention plan"]
#   the typed @ana and @dax stay as typed
# reload, seed again, set the box to the same text plus " with @nova", press Escape then Enter:
#   chips @Devops (composer-token-role) and @nova (composer-token-mention)
#   __edits ["…retention plan with om://user/6650a1b2c3d4e5f6a7b8c9d0"]
```

Driven 2026-11-21 at `84e88e56` on `/rooms/`. The session's own second
conversion (`commitEdit`, `editDm`) is stubbed by the fixture and is
unit-tested only.

Since `da90467d` the seed needs `o.isAppAccount=()=>false`. Without it the
fixture answers a truthy stand-in for every roster member, the reader keeps
their names typed, and `@nova` saves as typed with no chip. Re-driven
2026-11-24 at `9c697d6e` on `/rooms/` with the stub: the `@nova` chip and
`…retention plan with om://user/6650a1b2c3d4e5f6a7b8c9d0 now` in `__edits`.

### A typed role name in the edit box (added 2026-11-24)

Since `5cbe2a54` a role name typed in the edit box chips and saves as the
role's link, by the composer's rule ([composer-and-sending.md](composer-and-sending.md),
"A typed role name goes out as the role's link"). The edit box reads a room
message's roles, and a DM message has none (`InlineMessageEditor.tsx:254-271`,
the save at `:593`). On `?view=room&alerts=quiet&roleEdit=1` (`/rooms/` only),
append ` with @traders now` to the box and press Enter:

```text
chips:   @Devops|composer-token composer-token-role, @traders|composer-token composer-token-role
__edits: "**Need from om://role/r-devops**\n- @ana @dax: please review the retention plan with om://role/r-traders now"
```

End the appended text with a word: Escape with no `@` list open cancels the
edit. Driven 2026-11-24 at `9c697d6e` on `/rooms/`.

### A pasted link in the edit box (added 2026-11-27)

Since `82414b0d` the edit box binds a pasted user, role, topic or share link
the way the composer does: `InlineMessageEditor.tsx:710-739` calls
`boundPasteInto`, and the link lands as its name, bound to the link it saves
as. Before this, the edit box bound nothing. On `?view=room&alerts=quiet`, with
the session-capture shim, open the editor with `__om.beginEdit(104)`, put the
caret at the end and paste ` om://role/r-devops`:

```text
prevented: true; the box now ends "… shorter than the backoff. @Devops"
```

Driven 2026-11-27 at `5acbd605` on `/rooms/`. A pasted user link needs the
user-resolver stub from [composer-and-sending.md](composer-and-sending.md),
"A pasted link lands as the name it reads as". The save of a pasted link was
not driven. `/chat/` has no working `beginEdit`.

### The completion list beside the caret (added 2026-12-09)

On `?view=room&alerts=quiet` with the session-capture shim, append an 80-line
message of your own and open it in the editor. Copy an ordinary post as the
template and assign a new array:

```bash
agent-browser eval '(()=>{const o=window.__om,r=o.rooms.get("ops"),t=r.entries.find(e=>e.seq===104);
  const text=Array.from({length:80},(_,i)=>"line "+i+" of a long message").join("\n");
  r.entries=[...r.entries,{...t,seq:900,ts:Date.now(),text,reactions:undefined}];
  o.version=Number(o.version)+1;o.closeConfirm();
  o.beginEdit(900);o.version=Number(o.version)+1;o.closeConfirm();return 1})()'
```

The box (`#msg-ops-900 textarea`) is 1650 px tall in a 785 px tape. Scroll the
tape so line 40 is mid-screen, insert `:smi` after "line 40 " through the
native value setter, set the caret after it and dispatch `input`:

```text
.inline-edit-popover-anchor   style top: 825px; height: 40.625px   (the box is 1670 px)
.composer-autocomplete        10 rows, wholly inside the tape; the box's top and bottom edges are both off screen
ArrowDown x3                  row 3 selected and inside the list; the tape's scrollTop is unchanged (1874 before and after)
```

A short edit keeps the old placement. Open seq 104 (two lines), centre the row
and append ` :smi`: the band is `top: 21px; height: 40px` in a 61 px box, so it
ends at the box's bottom edge, and the list sits 8 px from the band. Replace
the text with `hi :smi`: `top: 0px`, the band starts at the box's top edge.

At 390×844, with seq 104 open: the textarea, `.inline-edit-backdrop` and
`.inline-edit-measure` all compute `font-size: 16px`.

Driven 2026-12-09 at `57781089` on `/rooms/` and `/chat/` (blocks
`n1209-edit-caret-popover`, `n1209-edit-caret-short`, `n1209-edit-backdrop-phone`
and their `-chat` twins in `run-artifacts/vomc-tools/steps-n1209.txt`). On
`/chat/` assign a working `beginEdit` first (Gotchas). Not driven: the list's
own scroll (ten rows fit), `@` and `#` lists (same anchor), and a comparison
with the tree before `bf35e635`.

### Editing a topic's older message (added 2026-12-09)

No fixture builds a topic lane, and both fixtures replace `beginEdit` and
`commitEdit`, so this is proved by calling the real functions on a fixture
page. Import the page's own modules (`/rooms/packages/chat-ui/src/lib/topic-lane.ts`
and `lib/session.ts`; on `/chat/` the path is `/chat/@fs<tree>/packages/chat-ui/src/lib/…`,
where `<tree>` is the worktree's absolute path with its leading slash)
and call `ChatSession.prototype.<method>.call(ctx, …)` on a small object whose
room window lacks seq 50 and whose lane (`topicLanes`, key
`topicLaneKey("ops","t1")`, `olderRows`) holds it:

```text
findHeldRoomRow        window row first; the lane's row for seq 50; undefined for another room's seq
replaceHeldRoomRow     swaps the lane copy and replaces the array; true, and false for an unknown seq
beginEdit(50)          editingSeq 50 and one "timeline" emit; null for another user's row and for a deleted row
beginEditLast()        in the topic: 50 (the lane row, not the window's 200); in the channel: 200
commitEdit("new text", {room:"ops",seq:50}) with a send that throws
                       the lane row reads "new text" at the send, then the prior row object is back;
                       toast "Edit failed: relay closed" (warn); the window is untouched
```

Driven 2026-12-09 at `57781089` on both hosts (`n1209-held-row-module`,
`n1209-topic-older-edit`, `n1209-topic-older-save` and their `-chat` twins).
The save ran through `commitEdit`'s tick form, which skips the typed-mention
rewrite and `cancelEdit`.

The editor itself on such a row (2026-12-24, both hosts,
`n1224-topic-lane-row-edit`): with the real methods grafted onto the topic view,
a row held only by the lane is painted, Up in the empty composer opens its
editor, and Enter paints the new text and sends one `EDIT` with that seq. Not
driven: delete, pin, link-preview removal and a poll vote on a lane row (the same two
helpers; unit-tested in `packages/chat-ui/test/ui/optimistic-message-verbs.test.ts`),
and anything on the wire.

### Typing in the edit box (added 2026-12-23)

Open the box on `#ops` row 104, watch the textarea's own contents, then type:

```js
new MutationObserver((m) => { rewrites += m.length; })
  .observe(box, { childList: true, characterData: true, subtree: true });
```

Ten typed letters read zero rewrites, and `.inline-edit-backdrop` shows them.
Typing ` :smile` and Enter then puts 😄 in the box and leaves the editor open,
still with zero rewrites. `box.defaultValue === box.value` is `false`, which is
the quick tell that the box is uncontrolled. The restyle time itself was not
measured. On `/chat/` assign a working `beginEdit` first (Gotchas).

### The DM edit cap (added 2026-11-21)

On `?view=dm&dm=ana&alerts=quiet`, open your own message for editing through
the shim: `__om.beginDmEdit("ana","m2")`, then a version bump and
`closeConfirm()`. Set the box through the native value setter:

- 9,900 characters: `.composer-char-counter` reads **100**.
- 10,050 characters: it reads **-50** and carries `is-over`. Enter does
  nothing: the box stays open and `commitDmEdit` is not called.
- 10,000 characters: Enter saves and the box closes.

Driven 2026-11-21 at `84e88e56` on `/rooms/`.

## Gotchas

- **Meta+A does not select the edit box's text in headless Chromium.** The
  empty-edit check then saves the old text and closes the editor. Select with
  `agent-browser eval` (`textarea.select()`), then press Backspace and Enter.
- **The empty-edit confirm is `session.openConfirm`.** On the `/rooms/` shell
  fixture it renders the **Delete Message** dialog; wrap `__om.openConfirm`
  with the session-capture shim
  ([message-actions.md](message-actions.md#forward-through-the-session-capture-shim-added-2026-11-09))
  to record its title and button.

The stock shell fixture substitutes commitEdit and commitDmEdit. Its timestamps are fixture behavior and cannot prove session logic. Use actual session methods for a session fix, and state when the transport is recorded rather than live.

On agent-browser 0.33.2, click does not document a --button option. Do not treat a successful command with that option as evidence of a right click. Use the visible toolbar and menu controls.

In the recorded DM journey, reopening the message menu after a save selected an incoming row. Fresh fixture navigations between cases avoided this fixture interaction; they did not prove persistence across reload. The fixture also logged a React invalid textarea value warning. Record it.

**Wait after hovering; do not hover twice.** The row toolbar settles for about
half a second after the pointer arrives (the row grows from 53 to 81 px), and a
`find role button` sent straight after `agent-browser hover` reports **Edit** or
**More** absent even though the button is in the row's `.msg-toolbar`. Scroll the
marked row into view in the marking eval (`r.scrollIntoView({block:"center"})`).
That is required, not tidy-up, for a row you just sent: the newest row sits
under the composer form, and `agent-browser hover` refuses with "covered by
<form.composer-form>". Then
run `agent-browser hover '[data-probe]'` once, wait about 0.6 s (`sleep 0.6`), then
click. Measured 2026-10-26 on both the channel and the DM path. A control of
two back-to-back hovers with no wait failed, so the earlier "hover twice" advice
only worked when command latency happened to supply the wait. On 2026-10-28 that exact sequence still missed **Edit** on the first try,
although `.msg-toolbar` already held the button and the row had grown to 81 px.
When the role lookup misses, read the toolbar directly (`[data-probe]
.msg-toolbar button[title="Edit"]`) and click it by selector, or hover once more
after the wait; never conclude the control is gone.

Full server persistence and other clients receiving the edit require the local auth/relay stack and daemon-pair lane. The fixture cannot prove those outcomes.
- **The inline editor is a lazy surface since `01bf4481`.** After **Edit**, a
  `role=status` skeleton named **Loading message editor**
  (`[data-inline-edit-loading]`) shows first, then the textbox **Edit message**
  mounts. Wait for the textbox; do not assert it synchronously.
- **`/chat/` cannot open the editor in the fixture.** The cloud shell fixture
  stubs `beginEdit` as `noop` (`apps/cloud/tools/visual/shell-fixture.tsx:2015`),
  so **Edit** on `/chat/` does nothing there. That is a harness limit, not a
  product failure. Through the session-capture shim,
  `o.beginEdit=(q)=>{o.editingSeq=q;o.closeConfirm()}` (and `cancelEdit` the
  same way) opens the real editor there (driven 2026-12-09).
- **On `?policy=off` the editor never mounts on either fixture.** `ChatPane`
  hands its rows a `rowRevision` whenever `typeof session.roomDomainStore ===
  "function"` (`ChatPane.tsx:2634`), and a row with a `rowRevision` repaints
  only when that number moves (`MessageRow.tsx:739`). The fixtures leave
  `roomDomainStore` out, the autofill proxy answers a truthy function, and the
  revision never moves: `editingSeq` reads 104 after a real **Edit** click and
  no textbox appears. Use `?view=room`, or assign `__om.roomDomainStore =
  undefined` through the shim before `beginEdit` (driven 2026-12-09: the
  textbox **Edit message** then mounts).
- **The edit box does not shrink on the fixtures.** Both shell fixtures add
  `reduced-motion` to `<html>` (`tools/visual/shell-fixture.tsx:118`,
  `apps/cloud/tools/visual/shell-fixture.tsx:60`), and under that class the box
  keeps its tallest height when text is removed (a product gap, reported
  2026-12-09: 1650 px stays 1650 px after the text becomes "hi"; block
  `n1209-edit-box-reduced-motion` shows 619 px staying 619 px on both hosts). Remove the
  class (`document.documentElement.classList.remove("reduced-motion")`) before
  a proof that needs the box to shrink; it then reads 21 px.

### Verification record

**Last verified:** 2026-12-29 (nightly maintenance). **Product commit:** `d311d7da` (GitLab origin/main; rooms-client 0.131.0, built from its release commit; seven commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-28 apart from random values, dates, timing and the changes this guide now describes. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261229/r1/`.

**Previous record:** 2026-12-28 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-27 apart from random values, dates and timing. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261228/r1/`.

**Previous record:** 2026-12-27 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-26 apart from random values, dates and timing. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261227/r1/`.

**Previous record:** 2026-12-26 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-25 apart from random values, dates and timing. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261226/r1/`.

**Previous record:** 2026-12-25 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; three commits past `3e0ac28e`). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-24 apart from random values, timing and the differences named in the README pass note. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261225/r1/`.

**Previous record:** 2026-12-24 (nightly maintenance). **Product commit:** `3e0ac28e` (GitLab origin/main; rooms-client 0.127.0; one Helm commit past `24f28b9b`). **Scope:** New on both hosts: editing a topic row that only the topic's lane holds (`n1224-topic-lane-row-edit`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195, run-owned lanes), because the Aside CLI could not connect to its local daemon: 835 block runs, every block of this guide included. Against 2026-12-23 no step failed; the nine readings that differed are random stand-in values, sampled panel-exit frames and other timings. Two blocks that first misread while three streams ran together matched when re-run alone. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261224/r1/`.

**Previous record:** 2026-12-23 (nightly maintenance). **Product commit:** `24f28b9b` (GitLab origin/main; rooms-client 0.127.0; 11 commits past `6abe757d`). **Scope:** New on both hosts: typing in the edit box writes nothing back to it, and a completion still reaches it (`n1223-edit-uncontrolled`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 to 18193, `/chat/` 18194 and 18195, openscape 18196, run-owned lanes), because the Aside CLI could not reach its local daemon: 786 block runs, every block of this guide included. Against 2026-12-21 and 2026-12-22 no step failed for a product reason; blocks whose readings differed under load, or that the Chat Wrapped banner covered, matched when re-run alone without the banner, or differed only in random ids, sampled exit frames and timings. **Limitations:** the restyle time per key was not measured. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261223/r1/`.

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

**Previous record:** 2026-12-10 (nightly maintenance). **Product commit:** `00128c25` (GitLab origin/main; rooms-client 0.127.0; three commits past `57781089`: the composer's cross-tab draft lease and ZKP-only password sign-in). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), then the `n1207`, `n1208`, `n1209`, motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-09 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. Line citations into `Composer.tsx` and `lib/session.ts` re-pointed to `00128c25` by the kept remapper, each content-checked. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261210/r1/`.

**Previous record:** 2026-12-09 (nightly maintenance). **Product commit:** `57781089` (GitLab origin/main; rooms-client 0.127.0; six commits past `86a37374`). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-08 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. New on the kept runner (both hosts, `steps-n1209.txt`): `n1209-edit-caret-popover`, `-short` and `-backdrop-phone` prove the edit box's completion list beside the caret (a one-line anchor band at `top: 825px` in a 1650 px edit, the list in view with both box edges off screen, three ArrowDowns leaving the tape's scroll unchanged, the last-line and first-line cases, 16 px fonts at 390); `n1209-held-row-module`, `-topic-older-edit` and `-topic-older-save` prove the lane helpers, `beginEdit`, `beginEditLast` and `commitEdit`'s optimistic swap and rollback on a lane-held row, by calling the real methods on a fixture page. **Limitations:** a real topic view with an older row (no fixture builds a topic lane), the `@` and `#` lists in the edit box and the list's own scroll are not driven; with Reduce motion on, the edit box does not shrink when text is removed (product gap, `n1209-edit-box-reduced-motion`, both hosts); otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261209/r1/`.

**Previous record:** 2026-12-08 (nightly maintenance). **Product commit:** `86a37374` (GitLab origin/main; rooms-client 0.127.0). Its tree equals `d7dab2cd`, because `86a37374` reverts the 2026-12-07 redesign and its follow-ups. **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-07 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261208/r1/`.

**Previous record:** 2026-12-07 (nightly maintenance). **Product commit:** `d7dab2cd` (GitLab origin/main; rooms-client 0.127.0; unchanged since the 2026-12-05 pass). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-06 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261207/r1/`.

**Previous record:** 2026-12-06 (nightly maintenance). **Product commit:** `d7dab2cd` (GitLab origin/main; rooms-client 0.127.0; unchanged since the 2026-12-05 pass). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-05 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261206/r1/`.

**Previous record:** 2026-12-05 (nightly maintenance). **Product commit:** `d7dab2cd` (GitLab origin/main; rooms-client 0.127.0; six commits past `5cf93422`: `/resolve`, resolve-prompt and Add People focus from the topic menu, and badge posting with the auto-send switch removed). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-04 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261205/r1/`.

**Previous record:** 2026-12-04 (nightly maintenance). **Product commit:** `5cf93422` (GitLab origin/main; rooms-client 0.127.0; two commits past `811bbe49`: the category Notification Settings flyout and Create Topic opening from every entrance). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-03 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261204/r1/`.

**Previous record:** 2026-12-03 (nightly maintenance). **Product commit:** `811bbe49` (GitLab origin/main; rooms-client 0.127.0; one commit past `f72bacbc`: the watch Send switch). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-02 logs: apart from timing samples, ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261203/r1/`.

**Previous record:** 2026-12-02 (nightly maintenance). **Product commit:** `f72bacbc` (GitLab origin/main; 34 commits past `84f91cfb`: the channel topic in the header replacing alert Notes, custom emoji pictures, origin card, drawing in the box, compress and convert, Manage Emojis, DM message links, the stale lazy-surface copy). **Scope:** The re-drive; a source-only note that the edit box draws custom emojis. **Limitations:** the edit box's drawn emoji was not driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261202/r1/`.

**Previous record:** 2026-12-01 (nightly maintenance). **Product commit:** `84f91cfb` (GitLab origin/main; 13 commits past `49bc8c00`: custom server emojis, alert header Notes in both header kinds, the topic list's Resolved view, the Board article card). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-30 logs: apart from timing samples, date drift and flaky steps that also flip on a `49bc8c00` baseline, no step that passed then fails now. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261201/r1/`.

**Previous record:** 2026-11-30 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; no commits past the 2026-11-29 pass). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-29 logs at the same tree: apart from timing samples and date drift, no step that passed then fails now. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261130/r1/`.

**Previous record:** 2026-11-29 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; no commits past the 2026-11-28 pass). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-28 logs at the same tree: apart from timing samples, date drift and last night's fixed steps, every step gave the same result. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261129/r1/`.

**Previous record:** 2026-11-28 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; 12 commits past `5acbd605`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, with the `notesForRoom` init script on every session. Every step was compared mechanically with the 2026-11-27 logs at `5acbd605`; apart from timing, dates and the blocks that crashed then on the `notesForRoom` fixture bug, every step gave the same result, so no regression came from the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261128/r1/`.

**Previous record:** 2026-11-27 (nightly maintenance). **Product commit:** `5acbd605` (GitLab origin/main; rooms-client 0.125.0; 27 commits past `0f3fd22c`). **Scope:** new tonight on `/rooms/`: a pasted `om://role/r-devops` in the edit box landing as `@Devops`. Then the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, with a `notesForRoom` init script on every session (see alerts.md, Gotchas). Every block a judge flagged was re-run alone on this tree and on a baseline worktree at `0f3fd22c` (18189/18190); the results matched, so no regression came from the delta. **Limitations:** saving a pasted link and `/chat/` (no working `beginEdit`). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261127/r1/`.

**Previous record:** 2026-11-26 (nightly maintenance). **Product commit:** `0f3fd22c` (GitLab origin/main; rooms-client 0.125.0; 7 commits past `557ee9ed`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time; two read-only judges compared every result with its expectation and each flagged block was re-run alone. The typed-username edit was re-driven with `isAppAccount` stubbed: `__edits` ends `with om://user/6650a1b2c3d4e5f6a7b8c9d0`. This guide's source did not change in the delta. **Limitations:** the step file lacked the stub until tonight. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261126/r1/`.

**Previous record:** 2026-11-25 (nightly maintenance). **Product commit:** `557ee9ed` (GitLab origin/main; rooms-client 0.125.0; 11 commits past `9c697d6e`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time; every failing step was re-run alone and compared with this guide. This guide's source did not change in the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261125/r1/`.

**Previous record:** 2026-11-24 (nightly maintenance). **Product commit:** `9c697d6e` (GitLab origin/main; rooms-client 0.125.0; 22 commits past `4b6f42b4`). **Scope:** `/rooms/` (18186): a typed `@traders` chipping and saving as `om://role/r-traders` in the `roleEdit=1` edit box; an appended `@nova` saving as its link once `isAppAccount` is stubbed; a DM **Edit Message** save; the core-path re-drive. **Limitations:** `/chat/` has no `roleEdit` seed and its `beginEdit` is a no-op. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261124/r1/`.

**Previous record:** 2026-11-22 (nightly maintenance). **Product commit:** `4b6f42b4` (GitLab origin/main; rooms-client 0.124.0; one commit past `84e88e56`). **Scope:** `/rooms/` (18186): **Edit** from the toolbar with focus and the cancel/save hint; an unchanged Enter closing; a changed save; Shift+Enter; an emptied save asking **Delete Message**; `roleEdit=1` with one `@Devops` chip and plain `@ana @dax`; an appended `@nova` (24-hex member) saving as `om://user/…`; the offline agent row in the edit box's `@` list; the DM edit box 50 over its cap and refusing to save. **Limitations:** `/chat/` was not driven (its `beginEdit` is a no-op). Vim in the edit box and ArrowUp-to-edit were not driven tonight. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261122/r1/`.

**Previous record:** 2026-11-21 (nightly maintenance). **Product commit:** `84e88e56` (GitLab origin/main; rooms-client 0.124.0; 33 commits past `7e3f0cde`). **Scope:** `/rooms/` (18193), people stub and session-capture shim. `roleEdit=1`: an unchanged save handed `commitEdit` the original text with its role link and its typed `@ana @dax`; with a 24-hex member `nova`, an appended `@nova` painted a mention chip and saved as `om://user/<id>`. `view=dm`: the edit box's counter at 9,900 (**100**) and 10,050 characters (**-50**, `is-over`), the refused save past the cap and the save at 10,000. An edit that moved a progress bar is in [progress-blocks.md](progress-blocks.md). **Limitations:** `/chat/` has no `roleEdit` seed and was not driven; the session-side conversion, a DM edit of a typed username, the room cap and a picked person were not driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261121/r1/` (frames 07, 32).

**Previous record:** 2026-11-20 (nightly maintenance). **Product commit:** `7e3f0cde` (GitLab origin/main; rooms-client 0.122.0; 16 commits past `12f1ea24`). **Scope:** `/rooms/` (18193), `?view=room&alerts=quiet&roleEdit=1`: the edit box opened with `**Need from @Devops**…` and the three chips (`composer-token-role` **@Devops**, `composer-token-mention` **@ana** and **@dax**); appending `` @traders and `@ana` `` added no chip. **Limitations:** the save was not sent; a coloured role chip needs a role with a colour behind `roleByRefId`, which the fixture's Devops lacks; `/chat/` has no `roleEdit` seed; the rest of this guide was not re-driven tonight. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261120/r1/` (frame 14).

**Previous record:** 2026-11-18 (nightly maintenance). **Product commit:** `c19e2f70` (GitLab origin/main; rooms-client 0.119.0). **Scope:** `/rooms/` (18181), fixture init (README): the edit box's `@arg` under `roleEdit=1&agentPicker=offline` showed `argue` dimmed and Tab inserted nothing; under `agentPicker=1` Tab inserted `@argue `. **Limitations:** no edit was saved, so a picked person saving as a link is source-only; `/chat/` cannot open the editor; the Vim and empty-edit behaviours were not re-driven (the 2026-11-13 record stands). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261118/r1/`.

**Previous record:** 2026-11-13 (nightly maintenance). **Product commit:** `504b08d5` (GitLab origin/main; rooms-client 0.117.0; 32 commits past `eae9681d`). **Scope:** `/rooms/` (18170), people stub and capture shim: with Vim on, the hint reads INSERT then NORMAL with "shift+escape to cancel • enter to save", Enter in NORMAL keeps the editor open, Shift+Escape closes it; with Vim off, an emptied edit + Enter opens **Delete Message** (**Delete**). **Limitations:** the delete was not confirmed; the char counter is source only; `/chat/` cannot open the editor. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261113/r1/` (frames 14, 16).

**Previous record:** 2026-11-09 (nightly maintenance). **Product commit:** `82390825` (GitLab origin/main; rooms-client 0.114.0; 49 commits past `08fe407b`). **Scope:** `/rooms/` (18183) `roleEdit=1`, with the people stub: **Edit message** holds `**Need from @Devops**…`. **Limitations:** saving the edit was not driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261109/r1/`.

**Previous record:** 2026-11-08 (nightly maintenance). **Product commit:** `08fe407b` (GitLab origin/main; rooms-client 0.112.0; unchanged since the 2026-11-07 pass). **Scope:** `/rooms/` (18183) `roleEdit=1`: **Edit message** holds `**Need from @Devops**…` with the tokens **@Devops**, **@ana** and **@dax**. **Limitations:** saving the edit was not driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261108/r1/`.

**Previous record:** 2026-11-07 (nightly maintenance). **Product commit:** `08fe407b` (GitLab origin/main; rooms-client 0.112.0; 89 commits past `ea399e62`). **Scope:** `/rooms/` (18180): toolbar **Edit** on `msg-ops-104` mounts `[aria-label="Edit message"]`; `?roleEdit=1` opens kyle's role message in the edit box with `@Devops` as a `.composer-token-role` chip (70 px for 66 px of text, 2 px padding) and no `om://role` in the value. `/chat/` (18181): **Edit** mounts nothing (the carried no-op). **Limitations:** picking **@traders** in the edit box shows `@role:r-trader`, because the fixture's role-name stub knows only `r-devops`; the save was not sent. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261107/r1/`.

**Previous record:** 2026-11-06 (nightly maintenance). **Product commit:** `ea399e62` (GitLab origin/main; rooms-client 0.111.0; 74 commits past `873a57ce`). **Scope:** `/rooms/` (18180): toolbar **Edit** on `msg-ops-104` mounts `[aria-label="Edit message"]`; `/chat/` (18181): neither the editor nor the loading marker after 2.5 s (the carried no-op). **Limitations:** the DM path not driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261106/r1/`.

**Previous record:** 2026-11-05 (nightly maintenance). **Product commit:** `873a57ce` (GitLab origin/main; rooms-client 0.109.1; 17 commits past `ce14d4ba`). **Scope:** `/rooms/` (18170): hover `msg-ops-104` → toolbar **Edit** mounts `[aria-label="Edit message"]`. `/chat/` (18171): the same click mounts neither the editor nor `[data-inline-edit-loading]` after 4 s (the carried `/chat/` Edit no-op). **Limitations:** the DM **Edit Message** path was not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261105/r1/` (`32`, `44`).

**Previous record:** 2026-11-04 (nightly maintenance). **Product commit:** `ce14d4ba` (GitLab origin/main; rooms-client 0.109.1; 16 commits past `ba4389e7`). **Scope:** `/rooms/` (18160): hover `#msg-ops-104` → `.msg-toolbar button[title="Edit"]` → the **Edit message** box. **Limitations:** save and `/chat/` not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261104/r1/` (`edit-01`).

**Previous record:** 2026-11-03 (nightly maintenance). **Product commit:** `ba4389e7` (GitLab origin/main; rooms-client 0.108.0; one CI-only commit past `3f8f24bc`). **Scope:** `/rooms/` (18143): hover `#msg-ops-104` → `.msg-toolbar button[title="Edit"]` mounts the focused **Edit message** textarea. **Limitations:** a click sent right after another route load missed once and worked when re-driven. Save and wire edits unchanged. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261103/r1/` (`ma-rooms-03-edit`).

**Previous record:** 2026-11-02 (nightly maintenance). **Product commit:** `3f8f24bc` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18137): hover **Message from kyle** → **Edit** (`--exact`) → the **Edit message** textbox mounted focused → typed and Enter → the row shows **(edited)**; `/chat/` (18138): the same **Edit** mounts no editor (the known no-op); **Edit Message** listed in the DM More menu on both hosts. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261102/r1/`.

**Previous record:** 2026-11-01 (nightly maintenance). **Product commit:** `936f5b64` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18137): the toolbar **Edit** on `msg-ops-104` opened the inline **Edit message** editor with **cancel** and **save**; saving replaced the text and appended **(edited)**. In the DM, ana's bubble **More** → **Edit Message** opened the same editor. **Limitations:** relay persistence; the `/chat/` toolbar **Edit** still opens nothing (`beginEdit` no-op, re-confirmed). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261101/r1/` (`edit-01`, `edit-02`).

**Previous record:** 2026-10-31 (nightly maintenance). **Product commit:** `936f5b64` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18135): `msg-ops-104` hover → `.msg-toolbar button[title="Edit"]` → the **Edit message** textbox focused; `?view=dm&dm=ana` `#dm-msg-m2` **More** → **Edit Message** → the **Edit message** textbox focused. **Limitations:** Saving, the `(edited)` label and `fixtureMermaidEdit` were not re-asserted; relay persistence; `/chat/` (`beginEdit` is a no-op there). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261031/r1/`.

**Previous record:** 2026-10-30 (scheduled maintenance). **Product commit:** `47cb13bf` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/`: hovering `msg-ops-104` and clicking `button[title="Edit"]` mounted **Edit message** focused; **save** rendered "edited by maint 1030". In `#/dm/ana`, `dm-msg-m2` → `button[title="More"]` → **Edit Message** mounted the editor focused. **Limitations:** Fixture commit only; `/chat/` stubs `beginEdit`. Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261030/r1/` (frames 26, 26a, 52).

**Previous record (channel path):** 2026-10-29 (nightly maintenance). **Product commit:** `cdfb1b0f` (origin/main). **Scope:** On `/rooms/`, a message just sent from the composer ("nightly 1029 probe") was marked, scrolled to centre, hovered once and given 0.6 s. Then `find role button --name Edit --exact` landed on the first try and opened the **Edit message** textbox with the old text. Typing " edited" plus Enter closed the editor, and the row read "nightly 1029 probe edited (edited)". Without the scroll, `hover` refused: the newest row sits under `form.composer-form`, the click point is covered, and no toolbar appears. **Limitations:** The DM path and `/chat/` were not re-driven; this is local fixture edit state only. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261029/r1/` (frame 30).

**Previous record (channel path):** 2026-10-28 (nightly maintenance). **Product commit:** `2dd7aad1` (origin/main). **Scope:** On `/rooms/`, kyle's `msg-ops-104` → **Edit** opened the **Edit message** textbox; a changed value plus **save** closed the editor, and the row read "edited by nightly 1028 (edited)". The first `hover` plus 0.6 s plus `find role button --name Edit --exact` reported no **Edit**, although `.msg-toolbar` held `button[title="Edit"]` and the row had grown to 81 px. A second hover succeeded. **Limitations:** The DM path and `/chat/` were not re-driven; this is local fixture edit state only. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261028/r1/` (frame 32).

**Previous record (DM path):** 2026-10-27 (maintenance re-drive). **Product commit:** `6c15b0fb286e9dc1b6cb130c9c97cd7e0afa9254` (origin/main). **Scope:** On `/rooms/` `?view=dm&dm=ana`, hovering kyle's last bubble → **More** → menuitem **Edit Message** → textbox **Edit message** → **save** replaced the text and closed the editor. **Open question, not yet a product finding:** no `edited` label rendered on the DM bubble. The fixture's `commitDmEdit` sets top-level `message.editedAt` (`tools/visual/shell-fixture.tsx:4273`), and the bubble label is gated on `flags.bubbles && entry.editedAt` (`MessageRow.tsx:3168`). The session's real DM edit paths write `metadata.editedAt` instead (`lib/session.ts:11928`, `:12307`). Whether a real edited DM shows the label was not traced; prove it on the daemon-pair lane before reporting it. Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261027/r1/` (frame 15).

**Previous record:** verified 2026-10-27. **Product commit:** `6c15b0fb286e9dc1b6cb130c9c97cd7e0afa9254` (origin/main). **Scope:** On `/rooms/`, kyle's `msg-ops-108` **Edit** showed **Loading message editor**, then the **Edit message** textbox; `save` closed it, and the row read the new text plus `(edited)`. On `/chat/`, **Edit** was a no-op (fixture `beginEdit: noop`). **Limitations:** The DM **More** → **Edit Message** path was not re-driven. Local fixture edit state only; relay persistence and other viewers are pending. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261027/r01/` (frames 18-19, 40). Previous record: 2026-10-26 at `5820fbea`.
