# Your Library

Notes that live with the conversation. The Library is **two surfaces sharing
one name**, and conflating them is the most common way a Library proof goes
wrong:

- **`LibraryPanel.tsx`** — the docked right-rail panel, filter box and scope
  switch, reached with `?panel=library`. Fixture-complete: nearly everything
  here drives.
- **`LibraryView.tsx`** — the full-page **Your Library** at `?view=library`,
  with its four lenses. Reachable, but its newest lens is a stub away from
  being provable (see Gotchas).

They are not two renderings of one component and they do not share controls.
Say which one a frame shows, always.

## Sub-features

### The docked panel (`?panel=library`)

- **Filter box**: `input[aria-label="Search Library docs"]`
  (`data-library-filter`), placeholder `Search docs...`.
- **Match count**: a `role="status"` element (`data-library-filter-count`).
  The string carries the query in curly quotes, and a settling suffix:
  `1 note matches “a”` / `2 notes match “a”`, plus `" so far"` while the shelf
  has not settled (`LibraryPanel.tsx:2035-2036`). Measured live as
  `2 notes match “a”` — an `--exact` match on a bare `"2 notes match"` misses.
- **Clear control**: `button[aria-label="Clear search"]`
  (`data-library-filter-clear`), rendered **only when the field is non-empty**.
  Absent on a fresh panel; that is the control working, not a regression.
- **Scope switch**: `role="tablist"` named **"Library scope"**
  (`LibraryPanel.tsx:2044-2045`, `data-library-scope-switch`) with two tabs.
  The server tab (`data-library-scope-server`, `:2106`) is named **"Server"**,
  deliberately not "Server library", to disambiguate from the rail's own
  Library door. Accessible names carry counts: `Server · 3 notes`.
- **Expand / collapse**: `button[aria-label="Open Library full page"]`, which
  becomes `"Collapse Library to side panel"` (`LibraryPanel.tsx:1944-1945`).
  The cheap DOM check is `data-library-presentation` on the panel root
  (`:1813`), which flips `side` → `full`.

### The full page (`?view=library`)

Four sidebar lenses, each stamped `data-home-library-lens-{id}` and carrying
`aria-current="page"` when active: **Todos** (`?lens=todos`), **Shared docs**,
**Agents** (`?lens=agents`), and **Archive** (`?lens=archive`). All four are
present in this lane; Archive is the newest. **`?lens=agents` renders on both
hosts since `e7c375ce`.** It crashed on `/rooms/` through 2026-11-03 ("Your
Library could not load", `TypeError … reading 'tone'` in `LibraryPersonaCard`):
the shell fixture never stubs `session.libraryDaemon`, so the autofill proxy
answers `INERT` (`shell-fixture.tsx:3260-3265`), `LibraryView.tsx:6969` takes the
`ready` branch, and `personaStatusPresentation` matched no state. It now has a
`default` branch, "Unknown status" (`LibraryView.tsx:6164-6196`), and the
production client no longer rejects unlisted states (`src/lib/om-daemon.ts:1465`
checks only that `state` is a string). Driven 2026-11-04 at `ce14d4ba`:
`/rooms/` `?view=library&lens=agents` reaches `#/library/agents` with h1
**Agents**, the access text "Read access lets an agent inspect notes and queue
proposals…", **Open Front Desk**, the **Agent persona note** card with **Sync
now** and **LAST SYNC Unknown status**, and the **Living daily note** card.
"Unknown status" is the fixture's `INERT` report, not a real persona state; a
real state needs `backend=real`. On `/chat/` the same route reaches
`/chat/library/agents` with the same access text.

Archive renders `data-home-library-archive` (`LibraryView.tsx:8725`) with an
"Archived" heading, a **Refresh** button, and per-row **Restore** buttons on
`data-home-archived-doc={docId}` (`:8775`).
- Import a folder into Your Library (`ImportFolderModal.tsx`; `homeImport=open`). The conversation To-dos panel is gone: `05df35a7` deleted `TodosPanel.tsx`, and a channel's right panel now offers only the Projects tickets panel ([projects.md](projects.md) / Channel panel).
- **Canvas docs** (`CanvasPane.tsx`, passed as `renderCanvasBody` at `Shell.tsx:665`, `:721`, `:732`): a doc whose path ends in `.excalidraw` opens as an Excalidraw canvas in the doc pane instead of the Markdown editor (`lib/canvas-doc-kind.ts:68`).
- **Drag a note into a folder** on the full page's tree (`onDragOver={onTreeDragOver}`, `LibraryView.tsx:3445`; the drop ends in `moveTreeItem`, `:2242-2265`, which calls `session.moveDoc`).
- **Bulk move**: two or more selected notes raise a `toolbar` named **N notes selected** with **Move N notes to folder** (`LibraryView.tsx:3390-3409`), which opens `BulkDocMoveModal` (`Modals.tsx:243`, mounted at `LibraryView.tsx:4017-4025`). A note already in the target folder is left alone (`planTreeDocMoves`, `lib/doc-tree-selection.ts:93-112`).

- **Recently deleted** (`LibraryView.tsx:3515-3590`): a fold at the foot of the tree lists deleted notes with the days they have left, **Restore** and **Delete**. Delete asks, then **Delete forever**.
- **Shared with me** (`LibraryView.tsx:7765`, the **Shared docs** lens, and a short list under the tree): notes other people granted you, each marked `read` or `edit`.
- **Flat list** (`LibraryView.tsx:2995-3100`): the list button beside the title swaps folders for one list, sorted by **Last edit** or **Name**.
- **Todos lens actions** (`LibraryView.tsx:7418-7720`): add a todo with a due date, tick one off, and filter **All**, **Open** or **Completed**.
- **Note rail** (`LibraryView.tsx:3780-3900`): Outline, **Links** (outbound, backlinks and plain mentions, with **Link** to turn a mention into a link), History and **Sharing** (who has access, with revoke).
- **Agents lens switches** (`LibraryView.tsx:6496-6860`): the living daily note and the note gardener each turn on or off, and the gardener has a daily token budget.
- **Batch review** (`DocProposals.tsx:560-760`): on the Agents lens, group proposals by **Agent**, press **Review batch**, then **Accept reviewed**. The `/rooms/` fixture holds two of Codex's proposals and the `/chat/` fixture holds one, so expect a different count on each host.

### In the doc pane and in chat

- **Shelves in the docked panel** (`LibraryPanel.tsx:1755-1800`, `:2395-2495`): below a channel's own docs, **shared in** (from personal libraries), **references** (filed elsewhere, listed here) and **referenced here** (linked from messages).
- **Mirror conflict strip** (`MirrorConflictStrip.tsx:61`): when your on-disk copy of a library doc collided with a newer revision, the doc shows "On this computer: your on-disk copy diverges." with **Review and merge**, **✦ Propose merge**, **Use mine**, **Use theirs** and **Skip**. Mounted at `DocPane.tsx:1707` and `LibraryView.tsx:5589`.
- **Local file ahead chip** (`MirrorAheadChip.tsx:53`, `[data-mirror-ahead-chip]`): "local file ahead · not synced" while your file holds edits the library has not synced (`:147-149`). A conflicted doc shows only the strip. Mounted at `DocPane.tsx:1716` and `LibraryView.tsx:5596`.
- **Live-data block with no rows**: the card shows "No matching data right now." (`Markdown.tsx:4193`).
- **Doc link hover peek**: hovering an `om://doc/…` pill in a message opens a card named **Preview of <doc title>** (`useDocPeek`, `DocPeek.tsx:253`; card at `:400-401`; wired in `MessageText.tsx:1853`). Escape or a scroll closes it (`DocPeek.tsx:220-231`).

## How to get to it (user POV)

Open a channel and the Library is the rail panel beside it — the notes for
this channel, or for the whole server if you flip the scope. Type to narrow
them. If you want the whole vault instead, expand it to a full page, where
your to-dos, shared docs, agent notes and the archive each get a lens.

On the full page, drag a note onto a folder to move it, or select several and
press **Move** to file them together. When the copy in `~/OpenMarket` on your
computer drifts from the shared doc, the doc tells you and offers to merge.
Hover a doc link in chat to read its opening lines without leaving the
conversation.

## Driving it with control-om-chat

The panel half is the fixture-complete one. Start there:

```bash
export AGENT_BROWSER_SESSION=verify-library
agent-browser set viewport 1440 900
agent-browser open "$(control-om-chat url \
  'tools/visual/shell-fixture.html?view=room&alerts=quiet&panel=library&scope=server')"
```

`?scope=server` selects the server tab at boot (`shell-fixture.tsx:238`). A
five-observation proof, each step verified live on lane 18116:

```bash
# 1. panel up, server scope selected, no clear control yet
agent-browser eval '(()=>document.querySelector("[data-library-presentation]").dataset.libraryPresentation)()'
#   "side"

# 2. type into the filter, then read the status line
agent-browser eval '(()=>document.querySelector("[data-library-filter-count]")?.textContent)()'
#   "2 notes match “a”"     <- curly quotes, query included

# 3. the clear control appears only now
agent-browser eval '(()=>document.querySelector("[data-library-filter-clear]")?.getAttribute("aria-label"))()'
#   "Clear search"

# 4. expand
agent-browser eval '(()=>document.querySelector("[data-library-presentation]").dataset.libraryPresentation)()'
#   "full"

# 5. browser Back collapses it WITHOUT a route change
agent-browser eval '(()=>JSON.stringify([document.querySelector("[data-library-presentation]").dataset.libraryPresentation, location.hash]))()'
#   ["side","#/room/ops"]
```

Step 5 is the one worth keeping. `#837` made Back collapse the expanded panel
through a same-URL `pushState`/`popstate` pair, so the hash is **unchanged**
across the collapse. A proof that asserts on the route will see nothing happen
and call it broken; assert on `data-library-presentation`.

Other seeding routes confirmed present in the fixture: `?docs=500` (a
509-note corpus with one template, `Templates/Meeting.md`, on `/rooms/` only;
1337 is its random seed; `shell-fixture.tsx:293`), `?list=flat` (**not sticky** — it
writes `localStorage["om.chat.libraryList"]` and the `else` branch at
`:142-143` removes it, so the next load without the parameter clears it;
measured live: `flat`, then `null`), `?note=long|wrapped`, and
`?libraryState=error` (`:5056`, applied only while the active view is library).

### Import folder and the library to-dos lens (added 2026-10-27)

- **Import folder:** `shell-fixture.html?view=home&alerts=quiet&homeImport=open` opens dialog **Import folder into Your Library** on `/rooms/`. On `/chat/` the same URL showed no dialog. `import=<phase>` (`shell-fixture.tsx:5008`) seeds later phases, which were not driven.
- **No conversation To-dos panel.** `05df35a7` removed it, its cached skeleton, the promote popover and the create dialog. The shell's `?panel=todos` mounts the lazy surface `Tickets` (`lazy-surfaces.tsx:308-311`) only on a Projects server (`RightPanels.tsx:453-454`). On a bare fixture it opens nothing: no aside, and no "could not load" text. With the Projects stub it is the **Tickets in #ops** panel. Both were driven 2026-11-15 on both hosts. The gallery's `fixture.html?surface=conversation-qol` now shows only the `#product-feedback` conversation, with no to-dos tab and no **Add a to-do** (driven 2026-11-15, both hosts).

- **Library to-dos lens per host:** `?view=library&lens=todos` routes to `#/library/todos` on `/rooms/`, where the **Todos** heading reads **2 open** and lists "Review the launch checklist" and "Share the customer notes" (driven 2026-11-15). Since `f6a1c31b` the count is the open tasks the lens lists. On `/chat/` it routes to `/chat/library/todos` and shows the cloud fixture's own seed instead: a **Todos** heading with **1 open** beside it and "Share the customer notes". The two read as "Todos · 1 open" on screen but are separate text nodes, so `innerText.includes("Todos · 1 open")` is false; assert "1 open" and "Share the customer notes" (re-measured 2026-11-02 on `/chat/`). Both seeds are fine; assert the right one for each host.

Verified 2026-10-27 at `6c15b0fb` (maintenance pass, fixture lane). Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261027/r1/` (frames 28-30). Re-driven 2026-10-28 at `07f7d04c`, after the todos-lens batching fix in that commit, which changes no fixture-visible behaviour because both fixtures stub `todoBoards` and `ensureTodoBoard`. Results: the shell `?panel=todos` still fails with the `TodoRow` `toLocaleLowerCase` crash on both hosts, conversation-qol still shows **To-dos 4**, **Audit the launch copy** and **Add a to-do**, and the lens results are as above. Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261028/r1/`.

### Doc menu (added 2026-10-29)

On `shell-fixture.html?view=room&alerts=quiet&panel=library&scope=server`,
right-click the **runbook.md** treeitem in the library panel, or focus it and
press the ContextMenu key (`LibraryPanel.tsx:699`, `:1197`). Either one opens
`DocContextMenu` (`DocContextMenu.tsx`, mounted at `Shell.tsx:4706-4712`), a
`menu` with no accessible name and 12 items: Open, Open in floating window,
Edit, History, Share..., Copy link, Export as Markdown..., Copy path, Move /
rename, Make read-only, Archive and Delete. Escape closes it. The full page's
**More note actions** button and doc links in messages open the same menu
(`LibraryView.tsx:5518`, `MessageText.tsx:1889`).

The verbs are not proved: `setDocReadOnly` and `setDocRestriction` are
unstubbed. The `/chat/` fixture stubs `openDocMenu` as a no-op
(`apps/cloud/tools/visual/shell-fixture.tsx:2399`), so no menu opens there.
The **Set topic index...** picker (`DocIndexPicker.tsx`) has no fixture route
(`docIndexPicker: null`, `shell-fixture.tsx:4993`).

Verified 2026-10-29 at `cdfb1b0f` (scheduled maintenance; menu on `/rooms/`, absence on `/chat/`). Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261029/r1/` (`doc-menu-*`).

### Spellcheck in the note menu (added 2026-11-08)

The note menu gains a **Spellcheck** row only for the note open for editing
(`DocContextMenu.tsx:134-141`). Open
`shell-fixture.html?view=library&doc=journal&alerts=quiet` (`doc=journal`
forces edit mode) and press the note head's **More note actions**. Choosing
**Spellcheck** writes `localStorage` `om.chat.editor.spellcheck="off"`
(`lib/editor-spellcheck.ts`), and the open editors drop to
`spellcheck="false"` (turning it back on was not driven). Read the key and the
editor attribute, not the row: the row is a plain `menuitem` with no
`aria-checked`, because the action sets `checked` without `checkbox: true`
(`shared/ui/Menu.tsx:117-118`). That missing state is a product gap for screen
readers. On `/chat/` **More note actions** opens nothing (the no-op
`openDocMenu` above). The desktop spelling suggestions need the Electron shell.
Driven 2026-11-08: the row on `/rooms/`, its absence on `/chat/`.

### Today's note (added 2026-11-01)

The full page's **Today's note ⌘D** button (`[data-library-action="daily-note"]`
with `data-daily-note-day` set to the local day, `LibraryView.tsx:3226-3234`;
the add menu lists it as **Daily note**, `:3762`, `:4133`; the `d` key at
`:1771`) calls `session.openDailyNote()` (`:1602`; `lib/session.ts:37105`),
which the fixture never stubs. On `?view=library&alerts=quiet` the button is
there with `data-daily-note-day="2026-11-01"`, and clicking it opens nothing:
no doc pane, no `.library-daily-note` section (`LibraryView.tsx:6541`), no toast, hash still
`#/library`. Driven 2026-11-01 on `/rooms/` at `936f5b64`. The daily note
itself is live verification pending.

### Canvas docs (added 2026-11-16)

No fixture seeds an `.excalidraw` doc, and `docPane` is a spelled-out getter.
Open a Markdown note, then re-point the pane with the session-capture shim
from [message-actions.md](message-actions.md):

```bash
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=room&doc=journal&alerts=quiet')"
agent-browser eval '(()=>{const o=window.__om,cur=o.docPane;
  const body=JSON.stringify({type:"excalidraw",version:2,source:"om-chat",omSchema:1,elements:[],
    appState:{viewBackgroundColor:"#ffffff",gridSize:null},files:{}});
  const pane={...cur,doc:{...cur.doc,docId:"canvas-1",path:"Boards/plan.excalidraw",
    title:"Boards/plan.excalidraw",content:body},mode:"view",draft:body,dirty:false};
  Object.defineProperty(o,"docPane",{configurable:true,get:()=>pane});o.closeConfirm();return 1})()'
agent-browser wait 6000
# [data-canvas-pane][data-canvas-mode=view] with one .excalidraw stage, header "Plan",
# "in Boards/plan.excalidraw", footer "Synced r4"; no [data-canvas-invalid] or [data-canvas-load-error]
```

`omSchema` must equal `CANVAS_SCHEMA_VERSION` (`lib/canvas-doc.ts:1`, now 1);
a body that fails `parseCanvasBody` renders `[data-canvas-invalid]` instead.
The Excalidraw runtime loads lazily (`lib/excalidraw-loader.ts`), and it
loaded under both vite lanes. Driven 2026-11-16 on both hosts, in view mode
only: **Edit** calls the doc store's autoflush hooks and was not pressed.
Drawing and saving are not proved.

## Doc pane states (`doc=server`)

Three fixture seeds render doc-pane states that no other guide covers. Each needs
`doc=server`: `docState` and `docMode` do nothing without it
(`shell-fixture.tsx:412-478`), and `doc=journal` cannot reconcile because the
conflict model is built against the server doc.

| Route (`shell-fixture.html?view=room&alerts=quiet&doc=server&…`) | What renders |
|---|---|
| (none) | The reader, with **Edit** and **Version history** |
| `docState=reconcile` | A `dialog` named **Two versions of this doc** with **Use every ↓** (twice), **what both started from**, **write it myself**, **Combine** ("1 passage left to settle") and **Later**. **Later** closes it and sets `dataset.fixtureDocReconcile=dismissed` |
| `docState=history` | History mode: a `select` named **Version history** at `9`, revisions r9 / r8 |
| `docAccess=readonly` | The reader keeps **Version history** but drops **Edit** |

`docState=review` (an auto-sync receipt in edit mode) exists too but was not
driven. No fixture seed opens an agent's doc **proposal** in the doc pane
(`DocProposalInlineReview.tsx:248`, "Review <author>'s proposal for <path>"),
so the inline review remains live verification pending. The Agents lens does
seed two proposals (`shell-fixture.tsx:4662-4689`): on
`?view=library&lens=agents` the lens tab's badge reads **2** (driven
2026-11-22 on `/rooms/`). The Needs-you review door for a library edit is in
[om-and-agents.md](om-and-agents.md).

**Full view and floating window.** The pane's header has **Open document full
view** (then **Exit document full view**, `aria-pressed`) and **Pop out into a
floating window** (then **Dock back to the side panel**). Pop out is hidden in full
view (`DocPane.tsx:1264-1300`). Driven 2026-12-17 on `/rooms/`
(`n1217-doc-full-view`).

### Live-data blocks and math in a doc (added 2026-11-22)

A fenced ` ```om ` block in a doc is a live query. The reader asks the daemon
for it (`session.libraryDaemon.renderLiveBlock`, passed in at `DocPane.tsx:1842`)
and draws one of three things (`DocLiveBlock`, `Markdown.tsx:4229-4321`):

- **Loading live data...** while it waits.
- A note, "Live data is unavailable. The authored query is shown instead.",
  with **Retry**, when the daemon gives no answer. A refusal shows the daemon's
  own message in the same note. The authored fence stays visible below it.
- A card (`section` named "<title>, live data") with the title, "Updated
  <time>", **Refresh** and a table. The authored fence is hidden while the card
  shows. A ready card re-asks every 60 s while the tab is visible.

A doc runs at most eight live blocks (`LIBRARY_LIVE_BLOCK_LIMIT`,
`Markdown.tsx:115`); the rest stay authored under a `.doc-live-cap` line.

Math: `$x^2$` inline and a `$$ … $$` block draw through KaTeX, loaded on first
use (`Markdown.tsx:1329`, `:3814`). TeX that fails to parse stays as typed.

The root fixture leaves `libraryDaemon` out, so the session-capture shim can
assign it, and `docPane.doc.content` can be rewritten in place:

```bash
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=room&alerts=quiet&doc=server')"
agent-browser eval '(()=>{const o=window.__om;window.__live={mode:"null"};o.libraryDaemon={renderLiveBlock:async()=>window.__live.mode==="null"?null:window.__live.mode==="refused"?{status:"refused",error:{message:"This query is not allowed here."}}:{status:"ready",title:"Open tasks",asOf:new Date().toISOString(),columns:[{key:"t",label:"Task"},{key:"n",label:"Count",format:"number"}],rows:[{t:"Alpha",n:3},{t:"Beta",n:12}]}};o.docPane.doc.content="# Live\n\n```om\nverb: tasks\n```\n";o.closeConfirm();return 1})()'
#   .doc-live-fallback[role=note]: "Live data is unavailable. The authored query is shown instead." + Retry; pre > code.language-om visible
agent-browser eval '(()=>{window.__live.mode="refused";return 1})()'
agent-browser find role button click --name "Retry" --exact     # the note reads "This query is not allowed here."
agent-browser eval '(()=>{window.__live.mode="ready";return 1})()'
agent-browser find role button click --name "Retry" --exact
#   section.doc-live-card[aria-label="Open tasks, live data"]: "Updated Nov 22, 2026, 4:00 AM", Refresh, Task/Count, Alpha 3, Beta 12; the <pre> is hidden
agent-browser eval '(()=>{const o=window.__om;o.docPane.doc.content="# Math\n\nInline $x^2 + y^2$ here.\n\n$$\nE = mc^2\n$$\n\nBad:\n\n$$\n\\frac{\n$$\n";o.closeConfirm();return 1})()'
#   after ~2 s: .doc-math-slot.doc-math-rendered (inline) and .doc-math-slot.doc-math-block.doc-math-rendered, each holding .katex;
#   the bad block keeps "$$\frac{$$" and gains no doc-math-rendered
```

Keep one renderer function and switch its answer through a flag: the block
re-asks when the function's identity changes, so swapping the function would
hide what **Retry** does. Driven 2026-11-22 at `4b6f42b4` on `/rooms/`. The
answers are the stub's: the daemon's real query, its refusal texts, the eight
block cap and the 60 s refresh were not driven. `/chat/` was not driven (the
cloud fixture sets `libraryDaemon: null`,
`apps/cloud/tools/visual/shell-fixture.tsx:2447`).

**A ready answer with no rows (added 2026-11-29).** Same route and shim.
Answer `{status:"ready",title:"Open tasks",asOf:<now>,columns:[{key:"t",label:"Task"}],rows:[]}`
and rewrite the doc to one ` ```om ` block (`verb: tasks`), then bump
`__om.version` and call `__om.closeConfirm()`. After about 1.5 s,
`section.doc-live-card` is named "Open tasks, live data" and holds
`.doc-live-empty` "No matching data right now." with no `.doc-live-table`
(`Markdown.tsx:4193`). Driven 2026-11-29 at `49bc8c00` on `/rooms/`, and
2026-11-30 on `/chat/` with the same shim seed (the shim assigns
`libraryDaemon` over the cloud fixture's `null`), identical on both, in the
step runner's block `n1129-doc-live-empty`.

### Tasks and tables in the doc reader (added 2026-11-24)

- **Ticks.** Since `b3544ca4` a task in a doc you can edit ticks in view mode
  (`DocPane.tsx:923-936`). The marker is `span.task-list-marker[role=checkbox]`
  named by the task's text, and a click, Enter or Space calls
  `session.toggleTaskInDoc(doc, line)`, which paints at once, saves on the
  head revision with one conflict retry and rolls back with a toast on any
  other refusal. In edit mode, in history, in an attachment preview and in a
  read-only doc the markers stay read-only `role=img`.
- **Tables.** Since `7f67a48f` a table cell keeps its words whole:
  `overflow-wrap: break-word`, not `anywhere`, in message and doc tables and
  in the doc editor's table (`styles.css`, `shared/doc-editor.css`). A table
  wider than its pane scrolls in its own box rather than squeezing columns.

On `/rooms/` (no `/chat/` seed):

```text
?view=room&doc=server&table=tasks            -> 3 checkboxes (Freeze the branch:false, Draft the notes:true,
                                                Ping the desk:false); click Freeze -> true
  &docAccess=readonly                        -> no Edit; 3 role=img markers
  &docMode=edit                              -> CodeMirror, no checkbox
?view=room&doc=server&table=events           -> 2 .agent-md tables; td overflow-wrap break-word, word-break normal;
                                                no word split across lines at 1440 or at 390x844; no page scroll
  &docMode=edit                              -> .doc-editor-table td: break-word / normal
```

Driven 2026-11-24 at `9c697d6e` on `/rooms/`. Wait about 6 s after opening
the `table=tasks` doc before reading the markers; at 3 s they had not mounted.
A tick conflict and a refused save were not driven.

## Doc editor Vim mode

With Settings → Keyboard Shortcuts → **Vim mode** on
([settings-and-appearance.md](settings-and-appearance.md)), the CodeMirror
editor runs `@replit/codemirror-vim` (`editor/vim.ts`). Its root carries
`data-vim="on"` and a bottom `.cm-vim-panel` reads `--NORMAL--` or
`--INSERT--`. Escape changes Vim's mode only; it no longer leaves editing.
`:w` is the surface's Cmd/Ctrl+S (publish in DocPane, quiet flush in Library) and
`:q` is **Done** (`DocPane.tsx:2191-2198`). Toggling the setting reconfigures
open editors live. `?view=room&alerts=quiet&doc=journal` opens straight into
edit mode (**Edit Journal/2026/2026-08-07.md**):

```bash
D='(()=>JSON.stringify({vim:!!document.querySelector("[data-vim=on]"),
  panel:document.querySelector(".cm-vim-panel")?.textContent,
  mode:document.documentElement.dataset.fixtureDocMode}))()'
agent-browser eval "$D"                                   # vim true, --NORMAL--
agent-browser press i; agent-browser eval "$D"             # --INSERT--
agent-browser press Escape; agent-browser press Escape     # --NORMAL--, still editing
agent-browser press :; agent-browser press q; agent-browser press Enter
agent-browser eval "$D"                                   # mode "view", editor gone
```

Send ex commands one key at a time with `press`. `agent-browser keyboard type
":w"` inserts the literal text into the document, because it bypasses the Vim
keymap, even in normal mode. `:w` cannot be proved here. The fixture's
`session.docs` stub (`shell-fixture.tsx:4767-4843`) has no `publish` method, so
`:w`, like the **Publish** button, calls a method that does not exist. Driven,
Publish stayed enabled and `fixtureDocDirty` stayed `true`. (The
"Fixture publish is not configured" stub at `:5124` belongs to the checkpoint
restore store, not to this pane.)

## Doc reader select-all

Since `2a9df60c`, Cmd/Ctrl+A in a doc opened on the right selects only the
document body while the pane is the reader's last place (just opened, or the
last pointerdown or focusin landed inside it). A click or focus elsewhere hands
select-all back to the browser. Text fields (composer, edit-mode CodeMirror,
tag input) keep their own, and a handler that already prevented the chord (the
file tree) wins. Drive it in read mode on
`shell-fixture.html?view=room&alerts=quiet&doc=server` (`doc=journal` and
`note=long` do not mount the reader):

```bash
agent-browser click '[data-doc-pane-document]'
agent-browser press Meta+a
agent-browser eval '(()=>{const s=getSelection(),d=document.querySelector("[data-doc-pane-document]");return JSON.stringify({len:s.toString().length,inDoc:d.contains(s.anchorNode)})})()'
```

Expect the selection to cover the document (200 of its 201 characters at
`cd9f8c72`) with its anchor inside it. On load the composer holds focus, so
click the doc first. For the hand-back, click a `[data-message-row]` and
dispatch a cancelable Meta+A `keydown` on `document.body`: `defaultPrevented`
is `false`. `agent-browser press` does not perform the browser's native
page-wide select-all, so an empty selection after a chat click is a harness
artefact, not a failure.

### Doc tags (added 2026-11-02)

The server doc reader (`shell-fixture.html?view=room&alerts=quiet&doc=server`)
renders a `[data-doc-pane-tag-row]` under the header with a **+ tag** button
(`[data-doc-tag-add]`, `DocPane.tsx`). Clicking it mounts an inline `input`
with the placeholder **add tag**; the seeded doc carries no `.doc-tag-pill`
chips, so the chip title (**Search this server's library for #<key>**) and the
tag search it opens are source-only here. Driven 2026-11-02 on `/rooms/`
(18137).

### Library location explainer (added 2026-11-02)

The docked panel opens with an explainer card the first time each user sees
it: `[data-library-venue-explainer]` titled **Choose where shared work lives**
("This panel shows notes filed under this channel or its server. Your Library
is your personal workspace."), with **Open Your Library** and a dismiss button
named **Dismiss library location explanation** (`LibraryPanel.tsx:2120-2143`).
`?view=room&alerts=quiet&panel=library&scope=server` shows it on a fresh
browser session. Dismissing writes
`om.chat.libraryVenueExplainerAcknowledged:<userId>=1` (`u1` on the fixture,
`LibraryPanel.tsx:110-136`), and the card stays gone after a reload. Use a new
`AGENT_BROWSER_SESSION`, or clear that key, before proving it again: a session
that already dismissed it never shows it.

### Note metadata (added 2026-11-09)

`DocMetadataEditor.tsx:292-309`, mounted at `DocPane.tsx:2242` in edit mode when
the viewer can write, renders a `section` named **Note metadata** with the title
**Metadata**, "Optional fields for filtering and search.", **Remove metadata**
(the YAML frontmatter block, `[data-remove-all-doc-metadata]`), **Add field** and
one row per property. On `shell-fixture.html?view=room&doc=server&docMode=edit&alerts=quiet`,
with the people stub from [README.md](README.md), it lists `owner` **Platform**
with its **Edit** control. Driven 2026-11-09 on both hosts. Adding and removing
fields is driven since 2026-12-26 (see Import a document, metadata writes and your
own words in a conflict).

### Mirror conflict strip (added 2026-11-29)

Route on both hosts: `shell-fixture.html?view=room&doc=server&alerts=quiet`,
with the session-capture shim (`vomc-tools/init/shim.js`, which exposes the
session as `window.__om`). The fixtures spell `mirrorConflictFor` as
`() => null` and leave the three mirror calls inert, so stub all four. The
conflict must match the server doc: `spaceId "space-1"`, `docId
"visual-server-doc"`, path `runbooks/incident-response.md`:

```bash
agent-browser eval '(()=>{const o=window.__om;window.__mr=[];const c={spaceId:"space-1",spaceLabel:"OpenMarket",docId:"visual-server-doc",path:"runbooks/incident-response.md",theirsRev:9,baseRev:7,identical:false,localExists:true};o.mirrorConflictFor=(s,p)=>s==="space-1"&&p===c.path?c:null;o.resolveMirrorConflict=async(x,choice)=>{window.__mr.push(choice);return choice==="mine"||choice==="merge"?{status:"applied",rev:10}:choice==="theirs"?{status:"taken-theirs",rev:9}:{status:"skipped"}};o.mediateMirrorConflict=async()=>({proposal:{merged:"# Incident response\n\nmerged",summaryMine:"Adds a rollback step",summaryTheirs:"Rewords first response",regionMerged:["merged region"]},headRev:9,orphan:false});o.diffMirrorConflict=async()=>({headRev:9,headAuthor:"ana",contents:{base:"# Incident response\n\nbase\n",mine:"# Incident response\n\nmine\n",theirs:"# Incident response\n\ntheirs\n"}});o.version=Number(o.version)+1;o.closeConfirm();return "seeded"})()'
```

Find the strip as the `div.mx-3` around the `<b>` that starts "On this
computer". It reads "On this computer: your on-disk copy diverges. Your file
in ~/OpenMarket carries edits that collided with r9 (both started from r7).
The shared doc shown here is unaffected; only your local file is waiting."
with the buttons **Review and merge**, **✦ Propose merge**, **Use mine**,
**Use theirs** and **Skip**. Then, in one session:

| Press | The strip adds |
|---|---|
| **✦ Propose merge** | "✦ yours: Adds a rollback step", "✦ theirs: Rewords first response", "proposed for 1: merged region"; the button becomes **✦ Apply proposed merge** |
| **Use mine** | "landed as r10; your file and the doc now agree" (`resolveMirrorConflict` got `"mine"`) |
| **Use theirs** | "took the server version (r9); your file was replaced" |
| **Skip** | "left for later" |
| **Review and merge** | a reconcile panel over the doc, "Your on-disk copy and the doc disagree", columns **mine (your file)** and **theirs (r9, ana)**, "passage 1 of 1", **Combine** and **Close**; no "could not read both versions" |

Driven 2026-11-29 at `49bc8c00` on `/rooms/` and `/chat/`, identical on both.
Every outcome is the stub's answer; no file on disk and no library write was
touched.

### Local file ahead chip (added 2026-11-29)

Route on `/rooms/`: `shell-fixture.html?view=room&doc=server&alerts=quiet`,
with the session-capture shim. The chip needs `session.docMirrorState` to be
a function, `session.mode === "home"` and a daemon origin, which `/rooms/`
satisfies by path. Stub `docMirrorState` and a switchable conflict:

```bash
agent-browser eval '(()=>{const o=window.__om;const c={spaceId:"space-1",spaceLabel:"OpenMarket",docId:"visual-server-doc",path:"runbooks/incident-response.md",theirsRev:9,baseRev:7,identical:false,localExists:true};window.__ahead={v:true};window.__conf={v:false};o.mirrorConflictFor=(s,p)=>window.__conf.v&&s==="space-1"&&p===c.path?c:null;o.docMirrorState=async()=>({tracked:true,localAhead:window.__ahead.v,rev:9});o.version=Number(o.version)+1;o.closeConfirm();return "seeded"})()'
#   [data-mirror-ahead-chip] "local file ahead · not synced",
#   title "Your file in ~/OpenMarket carries edits the library has not synced yet"
# window.__conf.v=true, repaint: no chip, the strip shows ("your on-disk copy diverges")
# conflict off, a new docMirrorState answering localAhead:false, repaint, wait 1.2 s: no chip
```

The gates are `MirrorAheadChip.tsx:85` (`mode === "home"`) and `:121`
(`healthStore.daemonOrigin()`). Driven 2026-11-29 at `49bc8c00` on `/rooms/`
only. `/chat/` was not driven: from source, its daemon origin probe reads
`/healthz` from the dev server, so the chip would need a `/healthz` stub there.

### Drag a note into a folder (added 2026-11-29)

Route on both hosts: `shell-fixture.html?view=library&alerts=quiet`, with the
session-capture shim. The tree rows are `[data-tree-key="doc:<id>"]` and
`[data-tree-key="folder:<prefix>"]`; `runbook.md` (`doc:d2`) sits at the root
and `plans/rotation.md` (`doc:d1`) in `plans`. `moveDoc` is not spelled out,
so stub it to record. Expand `folder:plans` if its `aria-expanded` is
`"false"`, then fire synthetic drag events with one shared `DataTransfer`,
about 400 ms apart:

```bash
agent-browser eval '(()=>{const o=window.__om;window.__moves=[];o.moveDoc=async(doc,path)=>{window.__moves.push([doc.docId,path]);return true};return 1})()'
agent-browser eval '(async()=>{const w=ms=>new Promise(r=>setTimeout(r,ms));const dt=new DataTransfer();const src=document.querySelector("[data-tree-key=\"doc:d2\"]");const dst=document.querySelector("[data-tree-key=\"folder:plans\"]");const fire=(el,type)=>el.dispatchEvent(new DragEvent(type,{bubbles:true,cancelable:true,dataTransfer:dt}));fire(src,"dragstart");await w(400);fire(dst,"dragover");await w(400);const over=dst.className;fire(dst,"drop");await w(600);fire(src,"dragend");return JSON.stringify({over,moves:window.__moves})})()'
#   over contains is-tree-drop-target; moves [["d2","plans/runbook.md"]]
```

Driven 2026-11-29 at `49bc8c00` on `/rooms/` and `/chat/`, identical on both.
The drag is synthetic and the move is the stub's; a real pointer drag, a
folder drop and the docked panel's tree were not driven.

### Bulk move of selected notes (added 2026-11-29)

Same route, shim and `moveDoc` stub as the drag above, with `plans` expanded.
The docked panel's server scope holds one doc, so use the full page:

```bash
agent-browser focus '[data-tree-key="doc:d2"]'
agent-browser press Control+a
#   [data-library-selection-bar] named "3 notes selected", button "Move 3 notes to folder"
agent-browser click '[data-library-selection-bar] button[aria-label$="to folder"]'
#   [data-bulk-doc-move-modal]: [data-folder-path] "", "Journal", "Journal/2026", "plans";
#   [data-bulk-move-submit] "Move 3 notes"
agent-browser click '[data-bulk-doc-move-modal] [data-folder-path="plans"] .folder-picker-row'
agent-browser click '[data-bulk-move-submit]'
#   window.__moves = [["visual-doc","plans/2026-08-07.md"],["d2","plans/runbook.md"]]
```

`plans/rotation.md` (`d1`) was selected but not moved: it is already in
`plans`, and `planTreeDocMoves` drops a move that changes nothing
(`lib/doc-tree-selection.ts:111`). Driven 2026-11-29 at `49bc8c00` on
`/rooms/` and `/chat/`, identical on both. The moves are the stub's; a
name clash in the target, a failed move's toast and the docked panel's bulk
bar were not driven.

### Doc link hover peek (added 2026-11-29)

Route on `/rooms/`: `shell-fixture.html?view=room&alerts=quiet`, with the
session-capture shim. No fixture row carries a doc pill, so append one by
copying the seq 104 post. The pill needs a doc id of 8 to 64 characters
followed by U+2063 (`MARKDOWN_DOC_REF_RE`, `MessageText.tsx:120`), so
`visual-doc` works and `d1` does not. `fetchDocPreview` is not spelled out;
stub it:

```bash
agent-browser eval '(()=>{const o=window.__om;o.fetchDocPreview=async()=>({doc:null,excerpt:"Keep the timeline readable while chat stays open."});const r=o.rooms.get("ops");const t=r.entries.find(e=>e.seq===104);r.entries=[...r.entries,{...t,seq:990,ts:Date.now(),clientMsgId:"c990",text:"see om://doc/visual-doc⁣ for the plan"}];o.version=Number(o.version)+1;o.closeConfirm();return 1})()'
#   one .doc-pill, .doc-pill-label "Journal/2026/2026-08-07.md"
agent-browser hover .doc-pill                              # wait 900 ms
#   [data-peek-doc="visual-doc"] named "Preview of Journal/2026/2026-08-07.md", holding the excerpt
agent-browser press Escape
#   no [data-peek-doc]
```

Driven 2026-11-29 at `49bc8c00` on `/rooms/`, and 2026-11-30 on `/chat/` with
the same recipe: one pill **Journal/2026/2026-08-07.md**, the peek **Preview of
Journal/2026/2026-08-07.md**, and no peek after Escape. The excerpt is the stub's; the editor's wikilink peek (`LibraryDocPeek`,
`DocPeek.tsx:479`) was not driven.

### File this into the roster wiki (added 2026-11-30)

An agent's reply that cites a doc can be filed into the roster wiki. **File
this** opens **File this answer** (`RosterWikiFileDialog`, mounted at
`MessageRow.tsx:3574`). Only the message context menu offers it: right-click
on desktop, long-press on touch. Those doors call `onOpenMenu`
(`MessageRow.tsx:2243`), which loads the roster menu module. The hover
toolbar's **More** (`title="More"`, `MessageRow.tsx:3154`, `:3361`) opens the
menu without loading it, so that menu holds none of **File this**, **Always do
this** or **Why did it say that?** (17 items against the context menu's 20).
That is reported as a product gap. Drive the context menu.

The item needs all of these (`roster/message-menu.ts:7`,
`MessageRow.tsx:216-262`, `roster/reply-actions.ts:53`):

- roster support from `/healthz`, with `roster.capabilities.schemaVersions.records`
  at least 1 and `operations` holding `vault.wiki.file` and `vault.wiki-writers`;
- an agent post with roster metadata (`instanceId`, `runId`, an integer
  `threadRoot` of 1 or more) and an `om://doc/` link in its text, with no
  attachments, edits, secret or private topic;
- a live connection, a signed-in user, and the room in exactly one server
  space with public or server access. The root fixture's `ops` qualifies.

Route on `/rooms/`: `shell-fixture.html?policy=off&alerts=quiet&view=room`
with the session-capture shim and `vomc-tools/init/roster-wiki-file.js`. That
script answers `/healthz`, the vault `config` and `wiki-writers` reads (one
candidate, **Scribe**, `inst-scribe`) and `POST /rpc/v1/roster/vault/wiki/runs`.
It records every path in `window.__wiki.calls` and the POST's method, body,
`If-Match` and `Idempotency-Key` in `window.__wiki.posts`.

```bash
agent-browser eval '(()=>{const o=window.__om;const r=o.rooms.get("ops");const t=r.entries.find(e=>e.seq===104);r.entries=[...r.entries,{...t,seq:991,ts:Date.now(),clientMsgId:"c991",isAgent:true,handle:"scribe",text:"Summary filed under om://doc/visual-doc for review",roster:{instanceId:"inst-scribe",runId:"run-1",threadRoot:104}}];o.version=Number(o.version)+1;o.closeConfirm();return 1})()'
# right-click #msg-ops-991: dispatch a contextmenu MouseEvent at its centre
#   the menu items include Always do this, Why did it say that?, File this
agent-browser find role menuitem click --name "File this"
#   .roster-wiki-file-dialog "File this answer"; Synthesis title "Answer from @scribe";
#   Selected librarian: Choose a librarian, Scribe; File answer disabled; config and wiki-writers read
agent-browser select '.roster-wiki-file-dialog select' inst-scribe     # File answer enables
# press File answer (an eval click on the button whose text is "File answer")
#   one POST /rpc/v1/roster/vault/wiki/runs, If-Match "1", a 36-character Idempotency-Key,
#   body {instanceId:"inst-scribe",room:"ops",sourceSeq:991,kind:"file",title:"Answer from @scribe",reply:{seq:991,clientMsgId:"c991"}};
#   .roster-wiki-file-status "Queued for filing"
```

Driven 2026-11-30 at `49bc8c00` on `/rooms/` (18186), step block
`n1130-roster-wiki-file`, frames `01`, `02` and `03` of
`vomc-nightly-20261130/r1`. The answers are the stub's. Not driven: a real
librarian run, a refused or conflicting filing, **Refresh** and **Retry**, and
the touch long-press. `/chat/` was not driven: it reads roster support and the
vault through a registered remote operator (`rosterReach "remote"`,
`lib/remote-operation.ts`), not `fetch`, and the cloud fixture registers one
only for `view=agents` or `agentPicker=1`, without the vault operations.

### The doc outline and the pane's right-click menu (added 2026-12-16)

`shell-fixture.html?view=room&alerts=quiet&doc=server` opens the note in view
mode, where the outline works (`doc=journal` forces edit). `/rooms/`
(`n1216-doc-pane-outline-menu`):

- **Document outline** lists "H1 Incident response" and "H2 First response";
  the second row routes to `#Incident response#First response`. A note with no
  heading reads "No headings in this note." (`DocOutline` mounted alone).
- A right-click on `[data-doc-pane-document]` with text selected offers
  **Copy**, **Copy All as Markdown**, **Copy Doc Link**, **Edit** and **View
  History**; with no selection there is no **Copy**. The two copy rows wrote
  the note with its frontmatter and its link; **View History** switched the
  pane to history.

### Every row of the doc menu (added 2026-12-16)

Mount `DocContextMenu` (`{session, target:{docId,x,y}, onClose}`) with a
recording session (`n1216-doc-menu`, both hosts). The rows depend on the doc:

| Doc | Rows beyond the common ones |
|---|---|
| server doc, in a topic | **File under <topic>**, **File under #ops**, **Reference in channel...**, **Set as channel index**, **Move / rename**, **Make read-only**, **Restrict to #ops**, **Archive** |
| filed, restricted, indexed, read-only | **Unfile from this topic**, **Unfile from this channel**, **Remove channel index**, **Turn off read-only**, **Unrestrict (open server-wide)** |
| your own (HOME) doc | **Add metadata**, **Share...**, **Delete**; no filing rows |
| archived | the common rows and **Restore** only |

The common rows are **Open**, **Open in floating window**, **Edit**,
**History**, **Share to #ops**, **Copy link**, **Export as Markdown...** and
**Copy path**. The driven rows called the matching session verb; nothing was
written to a store.

### Share a doc (added 2026-12-16)

Mount `ShareDocModal` (`{session, doc, onClose, onShared}`) with
`socialConfig()`, `sidebarView()`, `listFriends()` and `dmPeerUserId()` stubbed
and `window.fetch` answering `POST /docs/<id>/shares` (`n1216-share-doc`, both
hosts). **People** lists friends and DM peers; ticking one, switching the mode
and committing sends `{grantee:{kind:"user",id},mode:"edit"}`, marks the row
"shared · edit" and toasts "Document incident-response.md shared". Under
**Places**, a refusal tagged `LIBRARY_UPLOAD_DIAL_OFF` reads "#ops keeps its
shelf closed" on that row.

### Today's note: the chord and the session method (added 2026-12-18)

Both hosts (`n1218b-daily-note-chord-and-session`). With `__om.openDailyNote`
recorded, a `keydown` of `d` with the platform modifier on `window` calls it
once (one of the ⌘ and Ctrl pair matches). The real
`ChatSession.prototype.openDailyNote` on a small context opens an existing note
found by today's path (`d1`); with none it sets `dailyNotePending` to today's
date, creates the note, opens it (`d2`) and clears the pending state.

### The folder menu in the full-page tree (added 2026-12-19)

Right-click a folder in Your Library (`LibraryView.tsx`, `openFolderContextMenu`
and `onTreeContextMenu`). Both hosts, `?view=library&alerts=quiet#/library` on
`[data-tree-key="folder:plans"]` (`n1219-library-folder-menu`,
`n1219-library-folder-rename-dialog`, `n1219-library-folder-delete-confirm`):

- The menu lists **New note here**, **New from template...**, **New folder
  here**, **Rename folder**, **Move folder...**, **Export folder as
  Markdown...**, **Delete folder...** and **Collapse** (**Expand** when
  collapsed). **Collapse** sets the row's `data-folder-state` to `collapsed`.
- **Rename folder** opens a dialog titled "Rename plans", which explains that it
  renames the folder by moving every note under it.
- **Delete folder...** asks `Delete "plans" and its 1 note?` before anything is
  deleted. Confirming, the Restore-all toast and the other items were not
  driven.

### The tree's empty-area menu (added 2026-12-20)

A right-click on the tree's background opens the tree menu
(`LibraryView.tsx`, the `[data-home-library-tree]` `onContextMenu`, which
yields to a row's own handler). The header chevron **Library menu** opens the
same menu. To drive it, dispatch `contextmenu` on `[data-home-library-tree]`
itself on `?view=library&alerts=quiet#/library` (`n1220-library-tree-empty-menu`,
`n1220-library-tree-empty-menu-chat`):

- `/rooms/` lists **New note** ⌘N, **New from template...**, **New folder**,
  **Import document...**, **Import folder...**, **Daily note** ⌘D, **Filter
  notes...**, **Collapse all folders** and **Hide the note list**.
- `/chat/` adds **Export all as Markdown...** after **Import folder...**. It is
  offered only without a library daemon. The cloud fixture sets
  `libraryDaemon: null`, while the root fixture leaves it to a truthy INERT,
  which hides the item.
- **Collapse all folders** sets every folder row's `data-folder-state` to
  `collapsed` (**Journal** and **plans** on `/rooms/`).
- On `/chat/`, with `__om.exportLibraryMarkdown` and `__om.openDailyNote`
  wrapped, **Export all as Markdown...** calls `exportLibraryMarkdown("s1")`
  and **Daily note** calls `openDailyNote()`.

The menu labels carry their shortcut, so the accessible names are `New note ⌘N`
and `Daily note ⌘D`. An `exact` match on **New note** or **Daily note** misses.

The new-note and import items, driven on both hosts
(`n1221-home-tree-new-note-import-r2`). Wrap `__om.createDoc` (return a
promise: the view calls `.catch` on it), `__om.requestDocImport` and
`__om.importHomeLibraryFolder`, and set `__om.libraryDaemon = false`, so
**Import folder...** uses the browser's folder input instead of the daemon's
picker:

- **New note** calls `createDoc("s1", "Untitled.md", …)`.
- **Import document...** opens `input[data-home-library-import-input]`. A file
  set on it calls `requestDocImport(file, {spaceId: "s1", folder: ""})`.
- **Import folder...** opens `input[data-home-library-import-folder-input]`,
  a `webkitdirectory` input. It takes a DIRECTORY path: an `UPLOAD` of a single
  file into it fires no change. With a folder of `a.md` and `b.md` it calls
  `importHomeLibraryFolder([b.md, a.md], "s1", "")`.

These are recorded calls, not a created or imported note.

The template and filter items, driven on both hosts (`n1222-template-*`,
`n1222-tree-filter`):

- **New from template...** opens a picker. A template is any note under
  `Templates/`. With none, it reads "Add notes under Templates/ to create notes
  from them." Neither fixture seeds one by default: add a doc with a
  `Templates/…` path to a wrapped `__om.library.docsFor`, then bump `version`.
- Picking **Standup** opens **New from Standup** ("Template variables expand
  once into the new note…", button **Create note**). `Weekly` calls
  `createDocFromTemplate("s1", "Weekly.md", …)` with `{{title}}` and `{{date}}`
  already filled in. From the **plans** folder menu the path is
  `plans/Sprint.md`.
- **Filter notes...** shows and focuses the **Filter notes** box above the tree.
  `rotation` leaves **plans** and its note; clearing the box brings all six rows
  back; Escape closes it. The match is on the note's path.
- **A filter with no match shows nothing at all:** the tree goes blank under
  **NOTES**, with no message. The docked panel's own filter has a
  no-match line (`LibraryPanel.tsx:2218-2234`, from source).

### The import progress card (added 2026-12-21)

A running folder import shows `LibraryImportProgress` (`[data-library-import-progress]`,
`role="status"`): in the full page for a `home` job, and in the docked panel for
a `server` job, which stays as `[data-library-import-settled]` once settled.
Seed it through the shim with `__om.libraryImports = {job: {id, face, label,
phase, total, done, failures}}`, then bump `version` and `closeConfirm()`.
Driven on both hosts (`n1221-import-progress-home`, `-server`):

- `uploading`, 2 of 5, label `notes`: "Uploading 2 of 5 · notes", tone
  `--active`, the ring's `stroke-dashoffset` 26.39 (0.6 of the 43.98
  circumference).
- `settled`, 5 done, one failure `bad.md`: "Processed 4 of 5 · notes · failed:
  bad.md", tone `--warn`.
- `reading`: "Reading notes...", and the ring has `is-indeterminate`.
- Panel, `server`, settled 3 of 3, label `runbooks`: "Processed 3 of 3 ·
  runbooks", tone `--ok`, inside `[data-library-import-settled]`.

The seed proves what the card shows for each job state, not a real import's
progress events.

### The folder menu in the docked panel (added 2026-12-20)

The channel's Library panel has its own folder menu (`LibraryPanel.tsx`, the
`.doc-tree-folder` rows with `data-library-folder`). Open
`?view=room&alerts=quiet&panel=library&scope=server`, then right-click
`[data-library-presentation="side"] .doc-tree-folder`. Scope the selector to the
panel, because the full page uses the same `data-tree-key` attribute.
Driven on both hosts (`n1220-library-panel-folder-menu`):

- The **Server** scope shows the folders **Journal**, **Journal/2026** and
  **plans**, all open.
- **Journal**'s menu lists **Upload file here...**, **Upload folder here...**,
  **Move folder...**, **Copy folder link**, **Export folder as Markdown...** and
  **Collapse**. The two upload items need server scope and upload rights, and
  both fixtures grant them.
- **Export folder as Markdown...** calls `exportLibraryMarkdown("s1",
  "Journal")`, recorded through a wrapped `__om.exportLibraryMarkdown`.
- **Collapse** sets the row's `data-folder-state` to `collapsed`.

The other items, driven on both hosts (`n1221-folder-link-and-move`,
`n1221-server-upload-inputs`):

- **Copy folder link** writes `om://folder/s1/Journal/?home=server` to the
  clipboard (`buildFolderUri`, `lib/doc-uri.ts`) and toasts "Folder link
  copied". The clipboard call is optional-chained, so headless it fails
  silently: replace `navigator.clipboard` with
  `Object.defineProperty(navigator, "clipboard", {value: {writeText}, configurable: true})`
  to read it.
- **Move folder...** is offered only when every note under the folder passes
  `canManageDoc` (or `canEditDoc`); set `__om.canManageDoc = () => true`. It
  opens **Move Journal** ("Enter the destination folder. Use / to move this
  folder to the Library root.", button **Move folder**). With `archive`
  entered, it calls `moveDoc` once per note:
  `Journal/2026/2026-08-07.md` → `archive/Journal/2026/2026-08-07.md`.
- **Upload file here...** clicks `input[data-server-library-upload-file-input]`.
  A Markdown file set on it is importable, so it calls
  `importServerLibraryFolder(["README.md"], {spaceId: "s1", folder: "Journal"})`.
  Importable means `.md`, `.markdown` or `.txt`. Any other file goes to
  `requestDocImport(file, {kind: "server", folder: "Journal"})`, seen with a
  `.json` and a `.csv` (`n1222-server-upload-importable-vs-not`).
- The real `requestDocImport` then opens the import dialog for a type it can
  convert (`notes.csv`) and refuses the rest: "data.json is not a supported
  document import" (`n1222-request-doc-import-real-path`, the session method on a
  small context).
- **Upload folder here...** clicks
  `input[data-server-library-upload-folder-input]`, which takes a DIRECTORY
  path. A folder of `a.md` and `b.md` calls `importServerLibraryFolder` once
  with both and `folder: "Journal"`. **Add to server library** › **Upload
  folder...** makes the same call with `folder: ""`
  (`n1222-server-upload-folder-door`).

The moves and uploads are recorded calls, not a changed tree.

### Seven more things on the full page, and the panel shelves (added 2026-12-25)

All driven 2026-12-25 on both hosts with the shim (`steps-n1225c.txt`, `-e`,
`-f`, `-h`). The session answers are stubs, so these prove what the page shows
and asks for. The todo list is the fixture's own state.

```text
Recently deleted   __om.homeTrash = () => rows (return ONE held array), restoreTrashedDoc, purgeTrashedDoc
                   [data-home-library-trash-toggle] → "Recently deleted 1 old-plan 12 days Restore Delete"
                   [data-home-library-trash-purge] → "Delete forever" → purgeTrashedDoc(entry, "s1")
Shared with me     __om.sharedWithMe = {state:"ready", docs:[{doc, sharedFromSpaceId, shareMode}]}
                   [data-home-library-lens-shared] → "Shared with me 1 Desk playbook @mira edit"
                   state "error" → "Couldn't load shared docs: store offline" and Retry
Flat list          [data-home-library-list-mode], then [data-home-library-flat-sort-option="name"]
                   give the docs different headAt values first, or both orders look the same
Todos              [data-home-todo-create-text], [data-home-todo-create-due], "Add todo"
                   the open count goes up by one; tick it, then [data-home-todo-filter="completed"]
Links              ?doc=journal, [data-home-library-history-toggle], [data-home-library-rail-tab="links"]
                   "OUTBOUND · 2 … BACKLINKS · 1 … MENTIONS · 1 … Link"
Sharing            stub socialConfig and answer GET /docs/<id>/shares
                   [data-home-share-revoke] → DELETE /docs/<id>/shares/sh1 → "Only you, so far."
Agents lens        __om.libraryDaemon with fetchDailyNote, setDailyNote, fetchGardener, setGardener
                   [data-daily-note-master], [data-gardener-master], #library-gardener-budget, "Save budget"
Batch review       ?lens=agents: "Agent" → "Review batch" → "Accept reviewed"
                   one batchAcceptDocProposals per agent, with its proposal ids
                   (proposal-1 and proposal-2 on /rooms/, proposal-1 on /chat/)
                   answer with counts taken from the ids sent, not a fixed number
Panel shelves      ?view=room&panel=library with __om.sharedInFor, __om.referencedInFor and a doc link in a row
                   "shared in · 1", "references · 1", "referenced here · 1"
```

A shared doc needs `createdByUserId` in its seed. Without it the list under the
tree throws and the whole page falls back to **Try again**.

### Doc drafts, agent runs, canvas names and the shortcuts list (added 2026-12-25)

Driven 2026-12-25 on both hosts with the shim (`steps-n1225p.txt`). Set the value
on `__om.docPane`, then bump the version.

- **An unpublished draft** (`DocPane.tsx:2020`, `n1225-doc-resume-draft`):
  `?doc=server&docMode=edit` with `docPane.resumeOffer` set reads "Unpublished
  draft on this device from … (started at r3)." with **Resume draft** and
  **Discard draft**. Each made its call and the offer left. The restored text was
  not checked.
- **Revert an agent's run** (`DocPane.tsx:2453`, `n1225-doc-run-revert`):
  `?doc=server&docState=history` seeds one run, "✦ run · 1 rev". **Revert run**
  asks "Revert this agent run?" first.
- **Rename a canvas** (`DocPane.tsx:349`, `n1225-canvas-rename`): the header name
  of a doc whose path ends in `.excalidraw` is a button. A refused `moveDoc`
  keeps the box open and marks it invalid; an accepted one shows the new name.
- **Persona note and agent access** (`LibraryView.tsx:6001-6440`,
  `n1225-library-persona-grants`, `/rooms/` only, `steps-n1225q.txt`): on the
  Agents lens, pick the note under **Persona note** and press **Sync now**; the
  card reads "Applied". Under a connected agent choose **Read** or **Read +
  contribute** and how long, then **Grant access**: "Read + contribute access
  saved for 8h." **Revoke** puts it back to "No access". By source, `/chat/` has no
  daemon to ask and says access needs one.
- **Shortcuts and tags** (`LibraryView.tsx:3026`, `:3207`,
  `n1225-library-help-tag`): the **?** button lists the Library keys. Clicking
  `#backend-critical` in a note cuts the tree from 6 rows to 3; the chip titled
  **Clear tag filter** restores it. The tag needs a real pointer click.

### The quick switcher, keyboard selection and view chords (added 2026-12-26)

Driven 2026-12-26 on both hosts with the shim (`steps-n1226a.txt`, `-f`).

- **Jump to a note, or create one** (`LibraryView.tsx:1731`, `:4400-4700`,
  `n1226-library-switcher`): on `?view=library&doc=journal`, Cmd/Ctrl+O opens
  `[data-library-switcher]` with **Recent** and **Notes**, and the line "↑↓ move ·
  Enter opens · Shift Enter creates · > lists commands". Typing `>` lists only
  commands. Typing `zebra plan`, which matches nothing, offers **Create "zebra
  plan"**; Enter calls `createDoc("s1", "zebra plan.md")` and closes the box.
- **Select notes from the keyboard** (`LibraryView.tsx:2059-2095`,
  `n1226-library-keyboard-select`, `n1226-library-shift-select`): focus a note row.
  Cmd/Ctrl+A selects every visible note, and Shift+F10 then opens the bulk menu
  (**Move 3 notes to folder...**, **Delete 3 notes**, **Clear selection**).
  Shift+Down extends the selection, but the first press with nothing selected
  selects only the note it lands on, so the bar appears after the second press
  ("2 notes selected"). The bar never shows for one note.
- **View chords** (`LibraryView.tsx:1745-1785`, `n1226-library-view-chords`):
  Cmd/Ctrl+Alt+E turns source mode on, Cmd/Ctrl+\ hides the note list (247 px to
  0), and Cmd/Ctrl+Shift+\ shows the rail (no tabs, then four).
- **Pictures on a new todo** (`LibraryView.tsx:7590-7720`,
  `n1226-todo-media-paste`): on `?view=library&lens=todos`, pasting a `.txt` into
  the todo box is refused ("Only jpeg, png, webp, gif, mp4, webm, and mov files can
  be attached."). Pasting five pictures keeps four, reads **4/4** and disables the
  attach button. When `captureTodo` answers false, the text and all four pictures
  stay: "Couldn't add this todo. Your draft and attachments are still here."

### Import a document, metadata writes and your own words in a conflict (added 2026-12-26)

Driven 2026-12-26 on both hosts (`steps-n1226a.txt`, `-f`). The session methods were
recorded stubs; nothing reached a store.

- **The import dialog** (`DocImportModal.tsx:189-345`, opened from
  `Shell.tsx:1603`; `n1226-doc-import-dialog`, `n1226-doc-import-refused`): seed
  `__om.docImportRequest` and `consumeDocImportRequest`. A real `.csv` converts in
  the page and shows **Preview**, **This channel** or **Server library**, and
  **Also attach the original file to this message**; **Stage for message** hands
  `completeDocImport` the choices. A damaged `.docx` reads "Couldn’t convert this
  document. The document is malformed or damaged." with **Try again**. The first
  conversion on a cold lane takes several seconds, so poll for
  `[data-doc-import=failure]`; a fixed 2.5 s wait read "Converting locally...".
- **Add and remove note metadata** (`DocPane.tsx:2081-2123`,
  `DocMetadataEditor.tsx:425-590`, `n1226-doc-metadata-write`): on
  `?doc=server&docMode=edit`, **Add field** offers tags, aliases, status, priority,
  due and a custom name. Enter on `project` / `ladder` writes `project: ladder`
  into the frontmatter. **Remove metadata** leaves the text with no frontmatter.
- **Settle a conflict in your own words** (`DocReconcile.tsx:449`, `:660-690`,
  `n1226-doc-reconcile-own-words`): on `?doc=server&docState=reconcile`, **write it
  myself** → type → **Use my words** → Cmd/Ctrl+Enter. `applyReconcile` gets the
  typed line in the finished text, and the dialog closes.

### When the Library, a view or a proposal fails (added 2026-12-27)

Driven 2026-12-27 on both hosts from `steps-n1227c.txt`.

- **The Library itself** (`LibraryView.tsx:3627`, `n1227c-library-didnt-open`): "Your
  Library didn't open", the reason, and **Retry**.
- **Shared with me, Todos, Archived** (`:7806`, `:7450`, `:8754`,
  `n1227c-library-lens-load-failures`): "Couldn't load shared docs: …", "Couldn't load
  your todos: …", "Couldn't load archived notes: …", each with **Retry**. Set the
  state with `Object.defineProperty` on `__om`; these are getters.
- **Agents view with no daemon answer** (`:6381`, `:6571`, `:6803`,
  `n1227c-library-agents-unavailable`): persona settings, daily note automation and
  the note gardener each say they are unavailable.
- **Proposed changes** (`DocProposals.tsx:408-468`, `:624`, `:670`,
  `n1227c-proposal-inbox-failures`, mounted alone): **Review**, **Accept** and
  **Reject** each say the daemon did not answer or did not confirm. A batch reads "The
  daemon did not confirm the batch. No result was assumed." With none left, "Nothing
  is waiting."
- **Archive dialog** (`Modals.tsx:1976`, `:2089`, `n1227c-archive-dialog-states`,
  mounted alone): "No archived channels.", the reason when the list fails, and
  "Restore failed: …".
- **Folder picker** (`FolderPicker.tsx:432`, `n1227c-folder-picker-no-match`): a search
  with no match reads "No matching folders."

## Gotchas

- **Keep backtick fences out of a step-runner `EVAL` line.** In the first
  2026-11-29 run of the live-data empty block, the step line stopped at the
  ` ```om ` fence (it ends `content="# Live\n\n`), so the eval failed with
  "SyntaxError: Invalid or unexpected token". The re-run built the fence from
  `String.fromCharCode(96).repeat(3)` and the newlines from
  `String.fromCharCode(10)`, and passed.
- **The Archive lens renders its chrome and never fills — and it does not
  error either.** `?view=library&lens=archive` lands correctly
  (`aria-current="page"`, `data-home-library-archive` present) and then shows
  exactly `"Archived"` and a `Refresh` button: zero rows, no message, no
  failure text, and it stays that way. `session.archivedDocs` and
  `session.restoreDoc` are **not stubbed anywhere in the fixture**, so
  `LibraryView.tsx:8712`'s `await session.archivedDocs(homeSpaceId)` resolves
  through the `INERT` proxy, which **answers instead of throwing**. `INERT`'s
  iterator is an empty generator, so the list renders empty and the `catch`
  never runs.

  Predict this one from source and you will get it wrong in a specific way: it
  looks like it should land in the error branch with `"Couldn't load archived
  notes"`, and it does not, because unstubbed does not mean broken here — it
  means silently agreeable. This is the INERT trap in its purest form. The
  archive is `verified-unreachable` for content; the unmet prerequisite is a
  stub for those two methods, which is a harness gap worth closing.
- **`scope=server` empties the channel tab's name.** In that route the context
  tab reads `Channel # · 0 notes` — `#` with no channel after it — while the
  server tab reads `Server · 3 notes`. Do not caption a frame as if the
  channel shelf were empty for a seeded room; check the scope you booted with
  before reading anything into the context tab.
- Per-shelf filter memory is a module-level `Map` keyed by user and tenant
  (`server:${spaceId}` or `context:${room}:${topicId}`), so switching scope or
  channel **restores that shelf's own query** rather than clearing it. A
  filter box that is not empty when you arrive is the feature, not residue.
- Server-scope persistence across same-space channel switches lives in
  `packages/chat-ui/src/lib/rooms-hydration.ts`, not in `LibraryPanel.tsx`. Look there when a
  scope fails to survive a channel change.
- The full page is 8800+ lines and its save-state chip
  (`data-home-library-save-state`) has ten values, `idle` through
  `conflict` and `local-error`. `#860` made `local-error` a clickable manual
  flush. Treat the chip as its own proof surface; do not assert it in passing.

### Verification record

**Last verified:** 2026-12-29 (nightly maintenance). **Product commit:** `d311d7da` (GitLab origin/main; rooms-client 0.131.0, built from its release commit; seven commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-28 apart from random values, dates, timing and the changes this guide now describes. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261229/r1/`.

**Previous record:** 2026-12-28 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-27 apart from random values, dates and timing. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261228/r1/`.

**Previous record:** 2026-12-27 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** New on both hosts: failed Library loads, proposals and the archive dialog; the outline, full view and location explainer on `/chat/` (`n1227c-*`, `n1227h-*`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-26 apart from random values, dates and timing. **Limitations:** the new steps ran on recorded stubs, not a store or daemon. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261227/r1/`.

**Previous record:** 2026-12-26 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** New on both hosts: the quick switcher, keyboard selection, view chords, todo pictures, document import, metadata writes and settling a conflict in your own words (`n1226-library-*`, `n1226-todo-media-paste`, `n1226-doc-*`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-25 apart from random values, dates and timing. **Limitations:** the new steps ran on recorded stubs, not a store or daemon. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261226/r1/`.

**Previous record:** 2026-12-25 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; three commits past `3e0ac28e`). **Scope:** New on both hosts: recently deleted, shared with me, flat list, todos, links and sharing, the Agents lens switches, batch review and the panel shelves (`n1225-library-*`); an unpublished draft, reverting an agent's run and renaming a canvas (`n1225-doc-*`, `n1225-canvas-rename`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-24 apart from random values, timing and the differences named in the README pass note. **Limitations:** the new steps ran on recorded stubs, not a store or daemon. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261225/r1/`.

**Previous record:** 2026-12-24 (nightly maintenance). **Product commit:** `3e0ac28e` (GitLab origin/main; rooms-client 0.127.0; one Helm commit past `24f28b9b`). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195, run-owned lanes), because the Aside CLI could not connect to its local daemon: 835 block runs, every block of this guide included. Against 2026-12-23 no step failed; the nine readings that differed are random stand-in values, sampled panel-exit frames and other timings. Two blocks that first misread while three streams ran together matched when re-run alone. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261224/r1/`.

**Previous record:** 2026-12-23 (nightly maintenance). **Product commit:** `24f28b9b` (GitLab origin/main; rooms-client 0.127.0; 11 commits past `6abe757d`). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 to 18193, `/chat/` 18194 and 18195, openscape 18196, run-owned lanes), because the Aside CLI could not reach its local daemon: 786 block runs, every block of this guide included. Against 2026-12-21 and 2026-12-22 no step failed for a product reason; blocks whose readings differed under load, or that the Chat Wrapped banner covered, matched when re-run alone without the banner, or differed only in random ids, sampled exit frames and timings. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261223/r1/`.

**Previous record:** 2026-12-22 (nightly maintenance). **Product commit:** `edff4e7e` (GitLab origin/main; rooms-client 0.127.0; three commits past `6abe757d`). **Scope:** New on both hosts: **New from template...** (empty picker, create, and from a folder), **Filter notes...**, the docked panel's **Upload folder here...** and **Upload folder...**, and the split between an importable file and one that goes to `requestDocImport` (`n1222-template-*`, `n1222-tree-filter`, `n1222-server-upload-*`, `n1222-request-doc-import-real-path`). The `?docs=500` size was corrected (509 notes, `/rooms/`); driven on agent-browser (`run-artifacts/vomc-tools/run.py`, run-owned lanes 18187 and 18188) because `aside guide` reported a newer CLI, which only the operator updates. **Limitations:** recorded calls and stub sessions, so the proofs cover what the app shows and calls, not a stored note. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261222/r1/`.

**Previous record:** 2026-12-21 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-20 pass). **Scope:** New on both hosts: the tree empty-area menu's **New note**, **Import document...** and **Import folder...** (`n1221-home-tree-new-note-import-r2`); the docked panel's **Copy folder link**, **Move folder...** and **Upload file here...** (`n1221-folder-link-and-move`, `n1221-server-upload-inputs`); the import progress card in its uploading, settled and reading states (`n1221-import-progress-home`, `-server`), driven on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18187, `/chat/` 18188, run-owned lanes), because `aside guide` reported a newer CLI, which only the operator updates. **Limitations:** stub sessions and recorded calls, so the proofs cover what the app shows and calls, not the wire. **Upload folder here...** and the template and filter items were not driven. Also the full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes): 732 block runs, every block of this guide included; against 2026-12-20 no step failed for a product reason. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261221/r1/`.

**Previous record:** 2026-12-20 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-19 pass). **Scope:** New on both hosts (agent-browser `run.py`, run-owned lanes 18187 and 18188): the tree's empty-area menu (`n1220-library-tree-empty-menu`, `-chat`) with **Collapse all folders**, and on `/chat/` the **Export all as Markdown...** and **Daily note** calls; the docked panel's folder menu (`n1220-library-panel-folder-menu`) with its export call and **Collapse**. **Limitations:** exports and the daily note are recorded calls, not a download or a created note; **Copy folder link**, **Move folder...**, the uploads and the new-note items were not driven. Also the full scripted re-drive on agent-browser (720 block runs, every block of this guide included); against 2026-12-19 no step failed for a product reason. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261220/r1/`.

**Previous record:** 2026-12-19 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-18 pass). **Scope:** New, both hosts: the folder menu in the full-page tree, its rename dialog and its delete question. Driven on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18187, `/chat/` 18188, run-owned lanes) because Aside could not inspect its windows. **Limitations:** stub sessions and recorded writes, so the proof covers what the app shows and stores, not the wire. Also the full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes), because Aside could not inspect its windows all night: 706 block runs, every block of this guide included. Blocks whose page did not boot under load were re-run alone. Against 2026-12-18 and 2026-12-17 no step newly failed. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261219/r1/`.

**Previous record:** 2026-12-18 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-17 pass). **Scope:** New (both hosts unless the section says otherwise): today's note: the chord and the session method. The full scripted re-drive, driven in Aside for the first time (`aside repl` through the step translator `vomc-tools/aside/aside-run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes, storage cleared per block). Every block ran, including those of this guide; the 13 blocks that need a network route or a file upload ran on agent-browser. Against 2026-12-17 no step newly failed. **Limitations:** the new proofs use stub sessions, mounted components and recorded calls, so they cover what the app shows and calls, not the wire. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261218/r1/`.

**Previous record:** 2026-12-17 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; one commit past `3d43e5a7`, which adds `/compact`). **Scope:** New: the doc pane's full view and floating window (`/rooms/`). Also the full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186, `/chat/` 18187, openscape 18188, run-owned lanes): all 546 block runs finished, including every block that belongs to this guide, with no new failing step against 2026-12-16. **Limitations:** the new proofs use stub sessions, stores and fetch answers, so they cover what the app shows and sends, not the wire. The others are unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261217/r1/`.

**Previous record:** 2026-12-16 (nightly maintenance). **Product commit:** `3d43e5a7` (GitLab origin/main; rooms-client 0.127.0; one commit past `fc7e2301`, a Docker base-image digest with no source change). **Scope:** New: the doc outline and the pane's right-click menu (`/rooms/`), every doc-menu row and the share dialog (both hosts, mounted). Also the full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186, `/chat/` 18187, openscape 18188, run-owned lanes): all 459 block runs finished, including every block of this guide, and matched the 2026-12-15 logs step by step apart from last night's load failures, random stand-in values and sampled panel states. **Limitations:** Store writes; the outline on `/chat/`. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261216/r1/`.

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

**Previous record:** 2026-12-02 (nightly maintenance). **Product commit:** `f72bacbc` (GitLab origin/main; 34 commits past `84f91cfb`: the channel topic in the header replacing alert Notes, custom emoji pictures, origin card, drawing in the box, compress and convert, Manage Emojis, DM message links, the stale lazy-surface copy). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-12-01 logs: apart from timing samples, ids and numbers, and steps known to flip on both trees, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261202/r1/`.

**Previous record:** 2026-12-01 (nightly maintenance). **Product commit:** `84f91cfb` (GitLab origin/main; 13 commits past `49bc8c00`: custom server emojis, alert header Notes in both header kinds, the topic list's Resolved view, the Board article card). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-30 logs: apart from timing samples, date drift and flaky steps that also flip on a `49bc8c00` baseline, no step that passed then fails now. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261201/r1/`.

**Previous record:** 2026-11-30 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; no commits past the 2026-11-29 pass). **Scope:** new tonight: **File this** into the roster wiki from the message context menu (`/rooms/`), and on `/chat/` the live-data empty card and the doc link peek. Then the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-29 logs at the same tree: apart from timing samples and date drift, no step that passed then fails now. **Limitations:** the new sections rest on shim seeds and init-script stubs, never a store or daemon round trip; otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261130/r1/`.

**Previous record:** 2026-11-29 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; no commits past the 2026-11-28 pass). **Scope:** new tonight: the mirror conflict strip (both hosts) and the local-file-ahead chip (`/rooms/`), the live-data block's empty state, dragging a note into a folder and the bulk move (both hosts), and the doc-link hover peek (`/rooms/`); **File this** into the roster wiki was attempted and not offered. Then the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-28 logs at the same tree: apart from timing samples, date drift and last night's fixed steps, every step gave the same result. **Limitations:** the new sections rest on shim seeds and init-script stubs, never a store or daemon round trip; otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261129/r1/`.

**Previous record:** 2026-11-28 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; 12 commits past `5acbd605`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, with the `notesForRoom` init script on every session. Every step was compared mechanically with the 2026-11-27 logs at `5acbd605`; apart from timing, dates and the blocks that crashed then on the `notesForRoom` fixture bug, every step gave the same result, so no regression came from the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261128/r1/`.

**Previous record:** 2026-11-27 (nightly maintenance). **Product commit:** `5acbd605` (GitLab origin/main; rooms-client 0.125.0; 27 commits past `0f3fd22c`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, with a `notesForRoom` init script on every session (see alerts.md, Gotchas). Every block a judge flagged was re-run alone on this tree and on a baseline worktree at `0f3fd22c` (18189/18190); the results matched, so no regression came from the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261127/r1/`.

**Previous record:** 2026-11-26 (nightly maintenance). **Product commit:** `0f3fd22c` (GitLab origin/main; rooms-client 0.125.0; 7 commits past `557ee9ed`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time; two read-only judges compared every result with its expectation and each flagged block was re-run alone. This guide's source did not change in the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261126/r1/`.

**Previous record:** 2026-11-25 (nightly maintenance). **Product commit:** `557ee9ed` (GitLab origin/main; rooms-client 0.125.0; 11 commits past `9c697d6e`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time; every failing step was re-run alone and compared with this guide. This guide's source did not change in the delta. **Limitations:** the library tree context-menu step found no `doc:d2` row and was not re-proved. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261125/r1/`.

**Previous record:** 2026-11-24 (nightly maintenance). **Product commit:** `9c697d6e` (GitLab origin/main; rooms-client 0.125.0; 22 commits past `4b6f42b4`). **Scope:** `/rooms/` (18186): doc reader ticks on `doc=server&table=tasks`, read-only markers with `docAccess=readonly`, none in `docMode=edit`; table cells keeping words whole on `table=events` at 1440 and 390×844 and in the editor table; the core-path re-drive. **Limitations:** a tick conflict and a refused tick save were not driven; `/chat/` has no `table=` seed. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261124/r1/`.

**Previous record:** 2026-11-22 (nightly maintenance). **Product commit:** `4b6f42b4` (GitLab origin/main; rooms-client 0.124.0; one commit past `84e88e56`). **Scope:** `/rooms/` (18186): the location explainer and its dismissal; the scope tabs; the filter count and **Clear search**; full page and back; the 12-item doc menu; the to-dos, archive and agents lenses (badge 2); **Today's note** (inert); the import dialog; the doc pane's **Edit**, **Version history**, tags and select-all; `docState=reconcile` → **Later**; `docState=history`; `docAccess=readonly`; **Note metadata**; **Spellcheck**; Vim in the doc editor. New: live-data blocks (the note, a refusal, the card) and math. `/chat/` (18187): the to-dos and agents lenses. **Limitations:** doc verbs, the archive content, the daily note and canvas docs were not driven tonight. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261122/r1/`.

**Previous record:** 2026-11-20 (nightly maintenance). **Product commit:** `7e3f0cde` (GitLab origin/main; rooms-client 0.122.0; 16 commits past `12f1ea24`). **Scope:** `/rooms/` (18193), `?view=room&alerts=quiet&panel=library`: the panel mounts with `data-library-presentation="side"` and the **Channel 0 / Server 3** scopes. The library routes mounted in the route smoke on both hosts. **Limitations:** a mount check only. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261120/r1/`.

**Previous record:** 2026-11-16 (nightly maintenance). **Product commit:** `96644a29` (GitLab origin/main; rooms-client 0.118.0; unchanged since the 2026-11-15 pass). **Scope:** `/rooms/` (18177) and `/chat/` (18178), people stub and session-capture shim: a `doc=journal` pane re-pointed at `Boards/plan.excalidraw` mounts `[data-canvas-pane]` in view mode with the Excalidraw stage, header **Plan** and **Synced r4**. On `/rooms/`, Esc in the note editor drops to reading, and Esc from `BODY` closes the pane. **Limitations:** canvas edit, draw and save were not driven; the rest of the Library keeps the 2026-11-15 record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261116/r1/` (frame 11).

**Previous record:** 2026-11-15 (nightly maintenance). **Product commit:** `96644a29` (GitLab origin/main; rooms-client 0.118.0; 8 commits past `62fcc01a`). **Scope:** `/rooms/` (18175) and `/chat/` (18176): `?view=library&lens=todos` → `#/library/todos` with **Todos** · **2 open** ("Review the launch checklist", "Share the customer notes") on `/rooms/`, and `/chat/library/todos` with **1 open** ("Share the customer notes") on `/chat/`; `?panel=todos` on a bare fixture opens no panel and no lazy-surface error; `fixture.html?surface=conversation-qol` has no to-dos tab. **Limitations:** the rest of the Library was not re-driven tonight (the 2026-11-09 record stands). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261115/r1/` (frames 06, 18, 19).

**Previous record:** 2026-11-09 (nightly maintenance). **Product commit:** `82390825` (GitLab origin/main; rooms-client 0.114.0; 49 commits past `08fe407b`). **Scope:** `/rooms/` and `/chat/`, with the people stub: `view=library` (`#/library`), `lens=agents` (h1 **Agents**), and the **Note metadata** section on `view=room&doc=server&docMode=edit` on both hosts. **Limitations:** the frontmatter write path was not submitted. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261109/r1/`.

**Previous record:** 2026-11-08 (nightly maintenance). **Product commit:** `08fe407b` (GitLab origin/main; rooms-client 0.112.0; unchanged since the 2026-11-07 pass). **Scope:** `/rooms/` (18183) and `/chat/` (18184) `view=library&lens=agents` → `#/library/agents` (`/chat/library/agents`), h1 **Agents**; `/rooms/` (18183) the note menu's **Spellcheck** (new). **Limitations:** other lenses only by the route smoke; `panel=todos` still reads **Todos could not load** (carried). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261108/r1/`.

**Previous record:** 2026-11-07 (nightly maintenance). **Product commit:** `08fe407b` (GitLab origin/main; rooms-client 0.112.0; 89 commits past `ea399e62`). **Scope:** `/rooms/` (18180) and `/chat/` (18181) `view=library&lens=agents` → `#/library/agents` (`/chat/library/agents`), h1 **Agents**; the route smoke re-confirmed `panel=todos` (**Todos could not load**) on both hosts. **Limitations:** other lenses only by the route smoke. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261107/r1/`.

**Previous record:** 2026-11-06 (nightly maintenance). **Product commit:** `ea399e62` (GitLab origin/main; rooms-client 0.111.0; 74 commits past `873a57ce`). **Scope:** `/rooms/` (18180) and `/chat/` (18181) `view=library&lens=agents` → `#/library/agents` (`/chat/library/agents`) with no error; the route smoke re-confirmed `panel=todos` (**Todos could not load**) on both hosts. **Limitations:** other lenses only by the route smoke. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261106/r1/`.

**Previous record:** 2026-11-05 (nightly maintenance). **Product commit:** `873a57ce` (GitLab origin/main; rooms-client 0.109.1; 17 commits past `ce14d4ba`). **Scope:** `/rooms/` (18170) `view=library&lens=agents` → `#/library/agents`, reading **LAST SYNC** **Unknown status**. **Limitations:** the other lenses only by route smoke. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261105/r1/` (`35`).

**Previous record:** 2026-11-04 (nightly maintenance). **Product commit:** `ce14d4ba` (GitLab origin/main; rooms-client 0.109.1; 16 commits past `ba4389e7`). **Scope:** `/rooms/` (18160): `?view=library` → `#/library`; `?view=library&lens=agents` → `#/library/agents` renders (h1 **Agents**, **LAST SYNC Unknown status**), the crash is gone. `/chat/` (18161): `/chat/library/agents`. **Limitations:** the doc menu, todos and archive lenses were not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261104/r1/` (`lib-01-agents-lens`).

**Previous record:** 2026-11-03 (nightly maintenance). **Product commit:** `ba4389e7` (GitLab origin/main; rooms-client 0.108.0; one CI-only commit past `3f8f24bc`). **Scope:** `/rooms/` (18143) and `/chat/` (18144): the docked panel (`scope=server`, Channel 0 / Server 3) with **Choose where shared work lives**; the full page's **Today's note ⌘D**; the server doc reader (**Edit**, **Version history**); `docState=reconcile` → **Two versions of this doc**; `docState=history` at `9`; `docAccess=readonly` drops **Edit**. `/rooms/` only: right-clicking **runbook.md** opens the 12-item doc menu; `lens=todos` shows **Review the launch checklist**; `homeImport=open` → **Import folder into Your Library**. **Limitations:** unchanged. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261103/r1/` (`lib-*`).

**Previous record:** 2026-11-02 (scheduled maintenance). **Product commit:** `3f8f24bc` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18141): `panel=library&scope=server` presentation `side`; the location explainer shown, dismissed (`om.chat.libraryVenueExplainerAcknowledged:u1=1`) and still gone after a reload; `lens=todos` **Review the launch checklist**; `homeImport=open` **Import folder into Your Library**; `doc=server` **+ tag**. `/chat/` (18142): `panel=library&scope=server` presentation `side`; `lens=todos` **1 open** and **Share the customer notes** at `/chat/library/todos`. **Limitations:** the doc menu, Vim mode, select-all and Today's note were not re-driven in this pass; their nightly records stand. The doc outline toggle flips `aria-expanded` to `true` on `doc=journal`, but the outline renders only in view mode (`DocPane.tsx:1839`), so its body and **No headings in this note.** stay unproved. Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261102/r1/`.

**Previous record:** 2026-11-02 (nightly maintenance). **Product commit:** `3f8f24bc` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18137): `panel=library&scope=server` → runbook.md right-click → the 12-item menu; the full page (`#/library`) with **Today's note ⌘D** (`data-daily-note-day=2026-11-02`); `lens=todos` → `#/library/todos`; `lens=archive` → `#/library/archive` with `data-home-library-archive`; `homeImport=open` → **Import folder into Your Library**; `doc=server` reader (**Edit**, **Version history**, **+ tag** → an **add tag** input), `docState=reconcile` → **Two versions of this doc** (Result / Changes / Use every ↓ ×2 / what both started from / write it myself / **Combine** "1 passage left to settle", **Later**), `docState=history` → **Version history** at 9 (r9 · current · kyle, r8 · om), `docAccess=readonly` drops **Edit**; `/chat/` (18138): the doc menu does not open (`openDocMenu` noop), `lens=todos` → `/chat/library/todos`, `lens=agents` renders **Agents** (`/rooms/` still shows **Your Library could not load**). **Limitations:** `docState` and `docMode` need `doc=server` (without it a run reads as "nothing renders"); the doc reader select-all and the import flow past the dialog were not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261102/r1/`.

**Previous record:** 2026-11-01 (nightly maintenance). **Product commit:** `936f5b64` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18137): `panel=library&scope=server` filter `a` → **2 notes match “a”** with **Clear search**, **Open Library full page** → `full`; `lens=todos` → `#/library/todos` (**Todos** current, "Review the launch checklist"); `lens=archive` → `#/library/archive` with **Refresh**; `lens=agents` → **Your Library could not load**; `?view=home&homeImport=open` → **Import folder into Your Library** (**Browse folders...**, **Continue**); `doc=server` → **Edit**, **Version history**, **Close document**; `docState=reconcile` → **Two versions of this doc**, **Later** → `fixtureDocReconcile=dismissed`; `docState=history` → the **Version history** select (2 options); `docAccess=readonly` → no **Edit**; `doc=journal` with `om.chat.vimMode` → `data-vim=on` and `.cm-vim-panel` **--NORMAL--**; the **Today's note ⌘D** button (inert). `/chat/` (18138): `lens=todos` → `/chat/library/todos` ("Share the customer notes"); `lens=agents` renders (Agents, Agent persona note, Living daily note, Note gardener); `docState=reconcile` and `docState=history`. **Limitations:** the `runbook.md` doc menu was not re-opened (the script's row finder missed on the full page; the 2026-10-31 twelve-item record stands); doc verbs, proposals, `docState=review`, import phases and the daily note itself stay pending. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261101/r1/` (`library-01` to `library-06`, `census-03`, `chat-13`).

**Previous record:** 2026-10-31 (nightly maintenance). **Product commit:** `936f5b64` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18135): `panel=library&scope=server` filter `a` → `2 notes match “a”` with the clear control, **Open Library full page** → `full`; `runbook.md` right-click → 12 items (Open … Delete); `?view=library&lens=todos` → `#/library/todos` with `aria-current`; `lens=archive` → **Archived** and **Refresh**, no rows; `?view=home&homeImport=open` → **Import folder into Your Library**; `doc=server` **Edit** and **Version history**; `docState=reconcile` → **Two versions of this doc**, **Later** → `fixtureDocReconcile=dismissed`; `docState=history` → the **Version history** select; `docAccess=readonly` → no **Edit**; `doc=journal` with `om.chat.vimMode=true` set first → `data-vim=on` and `.cm-vim-panel` **--NORMAL--** (without the pref the editor has no Vim panel). `/chat/` (18136): `lens=todos` → `/chat/library/todos`; `lens=agents` rendered (Agents, Agent persona note, Living daily note, Note gardener); `docState=reconcile` and `docState=history`. **Limitations:** `lens=agents` still crashes on `/rooms/` (smoke, **could not load**); `?panel=todos` crashes on both; doc verbs, proposals, `docState=review`, import phases, the `/chat/` doc menu and the **New doc** entry in the panel's add menu (`LibraryPanel.tsx:1987`) were not driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261031/r1/`.

**Previous record:** 2026-10-30 (scheduled maintenance). **Product commit:** `47cb13bf` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/`: panel search "2 notes match “a”"; **Open Library full page** → `full` and browser Back → `side` with the hash unchanged (wait for the panel's slide-in, or the click lands on the dock); the 12-item `runbook.md` menu (Escape closes it; read `[role=menuitem]` from the DOM); `lens=todos` and `lens=archive` (**Refresh**); `docState=reconcile` → **Two versions of this doc** and `homeImport=open` → **Import folder into Your Library**, each after about 4 s under host load; `lens=agents` still fails ("Your Library failed to load"). `/chat/`: `lens=todos` and `lens=agents` mount. **Limitations:** Doc verbs, proposals. Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261030/r1/` (frames 42-44).

**Previous record:** 2026-10-29 (nightly maintenance). **Product commit:** `cdfb1b0f` (origin/main; rooms-client 0.108.0). **Scope:** `lens=todos` routed to `#/library/todos` with "Review the launch checklist" on `/rooms/`, and to `/chat/library/todos` with "Share the customer notes" on `/chat/`. `lens=agents` still crashes on `/rooms/` (lazy-surface **Try again**) and renders on `/chat/`. `panel=library&scope=server` mounted the panel. **Limitations:** History, the panel filter, import and the doc pane were not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261029/r1/` (frames 18, 35–36, 59–60).

**Previous record:** 2026-10-28 (scheduled maintenance). **Product commit:** `07f7d04c` (origin/main). **Scope:** `lens=todos` on both hosts (per-host seeds above), `lens=agents` rendered on `/chat/` and crashed on `/rooms/`, `?panel=todos` crashed on both hosts, and conversation-qol showed **To-dos 4**. **Limitations:** history, the library panel filter, import and the doc pane were not re-driven at this tree. Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261028/r1/`.

**Previous record:** 2026-10-28 (nightly maintenance). **Product commit:** `2dd7aad1` (origin/main). **Scope:** `lens=todos` routed to `#/library/todos` with "Review the launch checklist"; `doc=server&docState=history` showed a `select` **Version history** at `9` (r9 · current · kyle, r8 · om); `panel=library&scope=server` mounted the **Library** aside (`data-right-panel=library`); `homeImport=open` opened **Import folder into Your Library**. `?panel=todos` showed the lazy-surface error "Todos could not load … Try again / Reload OM Chat", and `fixture.html?surface=conversation-qol` showed tabs **To-dos 4 / Bookmarks / Members / Pins** with "Audit the launch copy". **Limitations:** `lens=agents` (fixture crash), reconcile, read-only, doc Vim, select-all, `:w`, proposals and `/chat/` were not driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261028/r1/` (frame 20). Previous record: 2026-10-27 at `6c15b0fb`.