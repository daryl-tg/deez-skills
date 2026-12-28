# Projects

A server's ticket tracker: the **Projects** page with its Table and Board, the
bulk bar, each card's menu, a channel's **Tickets in #channel** panel with its
**New ticket** form, and the single-ticket page with its files, comment box and
home chip, and the **Needs you** strip. The writes are proved up to the call the
page makes; no real store has accepted one yet. See [Gotchas](#gotchas).

## Sub-features

- **Projects page** (`packages/chat-ui/src/components/projects/TodosPage.tsx`,
  mounted by `TodosSurface.tsx` when `session.active.kind` is `"todos"`). The
  heading **Projects**, a counts line ("1 open · 1 in progress"), the buttons
  **Table**, **Board** and **New ticket**, the filter comboboxes **Labels**,
  **Assignee**, **Status**, **Priority**, **Due**, **Channel**, **Group by** and
  **More**, and the searchbox **Search tickets**.
- **Table** (`TodosTable.tsx`). The columns are Select all, TITLE, STATUS,
  ASSIGNEE, LABELS, PRIORITY, DUE, CHANNEL, CREATOR, ASSIGNED BY and UPDATED.
  Each row has a checkbox **Select <title>** and a button **!<n> <title>**, and
  the footer reads "Showing 3 of 3".
- **Bulk bar** (`TodoBulkBar.tsx`). Checking a row shows a `toolbar` named
  **Bulk actions** with **Status**, **Assignee**, **Add labels**, **Remove
  labels** (disabled with no labels), **Priority**, **Due**, **Close as Won't
  do** and **Clear selection**.
- **Board** (`TodosBoard.tsx`). Four `region`s, **Open**, **Assigned**, **In
  progress** and **Done**, each with an H2. Each card is a button named by its
  title, with **More actions for !<n>**, which opens a menu holding **Move
  to…**. On the Board the filter bar has no **Group by**, and **Status** (with
  **Won't do**) moves into **More** (`TodoFilters.tsx:85-98`; driven 2026-12-17,
  both hosts).
- **Opening a ticket**. **!<n> <title>** routes to `#/todo/<spaceId>/<n>`
  (`/chat/todo/<spaceId>/<n>` on the cloud host).
- **Ticket page** (`TodoTicket.tsx`). The breadcrumb **Projects** / `!1`, the
  title `h1.ticket-title` (its **Rename** button), **Follow**, **More actions**,
  the side column's comboboxes **Status**, **Assignee**, **Priority** and **Add a
  label**, **Set due date**, the rows Home channel, Creator and Assigned by, the
  **Followers** region, and the note "Anyone in this server can change this
  ticket. Every change lands in Activity." (`TodoTicket.tsx:317`).
- **Ticket files** (`TodoAttachments.tsx`, `TicketFileTiles.tsx`; tiles since
  `bc11d746`). The files are tiles in `ul[aria-label="Ticket files"]`: an image
  is a button **Open <name>** (Enter from the keyboard opens the media viewer,
  `d7c3baf3`), a video **Play <name>**, a PDF a link **Open <name>**, another file a link
  **Download <name>**. Until its link is signed it is an `aria-disabled` span titled
  **Preparing <name>**, or **<name> is unavailable** once signing failed
  (`TicketFileTiles.tsx:160-190`). A picture marked as a spoiler reads **Reveal
  <name>** until the first press, then **Open <name>** (driven 2026-12-17). Every tile has a × named **Remove <name> from the ticket**; removing
  toasts "Removed <name> from the ticket" with an **Undo** action that adds the
  key back (`TodoAttachments.tsx:236-245`). Below the files sits the button
  **Attach a file to the ticket** (text "Attach a file"). From source, any
  server member gets it, whatever the home channel allows. It renders only while
  the ticket's files plus its non-failed uploads number fewer than ten: at ten
  it is gone, with no disabled stand-in.
- **Paste and drop** (`ticket-file-inputs.tsx`; `8a0fca82`, `bb736b2d`). A file
  pasted anywhere on the page outside a text field joins the ticket's files
  through `todos.upload`; while it uploads its tile reads **Uploading** (×
  **Cancel uploading <name>**), and a failed upload reads **Upload failed** (×
  **Dismiss <name>**). Dragging files over the page raises two veils, "Drop to
  attach to the ticket" on the Description section (`[data-drop-zone=ticket]`)
  and "Drop to attach to the comment" on the comment box
  (`[data-drop-zone=comment]`); a drop elsewhere is refused.
- **Description** (`TodoDescription.tsx`; `dc47fdcb`, `661e05d8`, `bc0babe4`).
  The saved description keeps its line breaks. Each `- [ ]` task is a
  `span.task-list-marker[role=checkbox]` named by the task's text, with
  `aria-checked`; a click or Space ticks it in place through
  `ticket.saveDescription(text, baseRev)`, and a rejected tick toasts "The
  description changed before your tick saved. It shows the latest now." A
  ticket link reads as a pill, `button.ticket-ref` titled "Ticket !2, In
  progress, dax"; a role reads as its `.mention-pill.role-mention`. **Edit
  description** opens a CodeMirror editor where `!` lists the server's tickets
  and `@` its people and roles (`6c903a66`, `35cff699`), with the Vim status
  line at its foot (`a5dc8187`). The same renderer draws every Markdown task in chat
  messages, docs and agent cards. Since `b3544ca4` a task ticks wherever you
  can edit the text: your own saved message, and a doc you can edit, in view
  mode (see [your-library.md](your-library.md) and
  [message-actions.md](message-actions.md)). Everywhere else the marker is a
  read-only `span.task-list-marker[role=img]` named **Checked task** or
  **Unchecked task**, with no `tabindex` (`Markdown.tsx:2369-2382`; on
  `/rooms/`, `shell-fixture.html?view=room&alerts=quiet&tape=lists` posts one
  of each as `dax`; `/chat/` has no `tape=lists` seed).
- **Comment box** (`TodoCommentBox.tsx`). The textbox **Comment** (placeholder
  "Add a comment", or "Comment · @ to mention" on a phone), the icon-only paperclip **Attach a file**, **Mention
  someone**, and **Comment** (disabled while empty). The paperclip caps the
  files staged on one comment at ten; the ticket's own ten-file cap does not
  touch it. A file pasted into the box or dropped on it stages there (its chip
  has **Remove attachment <name>**; "Uploading files for the comment…" while
  it uploads), and **Comment** posts with files and no text (`9cd9cf96`). `!`
  opens **TICKETS MATCHING !<query>** and `@` opens **MEMBERS & ROLES** with the
  server's roles; ArrowDown then Enter inserts the pick, which the backdrop
  paints as a pill (`composer-token-role`). Since `8e4c3b14` a picked person
  is sent as `om://user/<id>` from the comment box and the description editor
  (`components/projects/description-mentions.ts`), and since `6c989fd6` the
  description's pills read the server's people once per pass and follow
  renames. A fixture person needs a 24-hex id for this. Picking **Zed Whole** and
  pressing **Comment** sends `ping om://user/0123456789abcdef01234567` (driven
  2026-12-17 on `/rooms/`, `n1217-ticket-comment-pick-link`). Since
  `3387846a` and `c9c5206d` a typed `@username` that one person on the server
  holds is saved as that link too: in a comment, in a description edit and in
  a new ticket's description (`lib/todos/ticket.ts:277`, `:304`, `:323`,
  `lib/todos/store.ts:488`, through `linkTypedMentions`). Since `5cbe2a54` a
  typed name of one of the server's named roles is saved as the role's link
  the same way; tickets offer no base roles, so `@mod` stays typed
  (`lib/typed-mentions.ts:191-200`). Since `338f0046` a role row's member
  count in the ticket's `@` list follows a role assignment
  (`components/projects/ticket-roles.ts`; unit-tested in
  `packages/chat-ui/test/todo/ticket.test.tsx`, not driven). A title stays as typed, and a comment or
  description saved unchanged converts nothing (`603275fc`). Source and unit
  tests only (read 2026-11-21): the fixture's `people.heldIn` is empty, so no
  name resolves there. With Vim mode on, the box runs the
  shared Vim engine: Escape enters NORMAL (`.ticket-comment-bar
  .composer-vim-mode[data-vim-mode]`), a block cursor `.vim-block-cursor`
  shows outside insert mode (`data-partial` while an operator is pending),
  and Ctrl/Cmd+Enter posts (`4f2accbc`, `a420490b`).
- **Comments** (`TodoActivity.tsx:127-302`). A comment's files are tiles in
  `ul[aria-label="Comment files"]`; one with no body and no surviving file reads
  "The file in this comment is no longer available.". **Edit** opens the shared
  edit box (`textarea[aria-label="Edit message"]`) with the comment's tiles
  (× **Remove <name> from the comment**), the paperclip **Attach a file to the
  comment**, the note "1 file removed · applies when you save" after a ×, and
  the same `!` ticket list.
- **Loading frame** (`TodoTicket.tsx:510-565`, `c99f628c`). While the ticket
  loads on a live connection, the page shows the **Projects** crumb, `!1`, the
  live region "Loading the ticket…" and skeleton bars.
- **Server mute** (`ticket-mute.tsx`). While the viewer is muted in the server,
  a `status` banner reads "You're muted in this server until <time>. You can
  read tickets but can't change them." Both attach buttons stay in place with
  `aria-disabled="true"` and the mute sentence as their description, and the
  **Comment** textbox turns `readOnly`.
- **Home chip** (`lib/todos/homes.ts:52-58`). The Home channel row reads
  `#ops`, **Deleted channel**, **Private channel** (no channel name is known) or
  `#ops (archived)`. The table's CHANNEL column uses the same names.
- **Channel panel** (`ChannelTodosPanel.tsx`, mounted by `RightPanels.tsx` when
  `rightPanel === "todos"` and the server is on Projects, `RightPanels.tsx:453-454`;
  the lazy surface is named `Tickets`, `lazy-surfaces.tsx:308-311`). Off
  Projects `panel=todos` opens nothing: since `05df35a7` there is no legacy
  to-dos panel to fall back to (driven 2026-11-15 on both hosts). It is the
  `complementary` region **Tickets in #ops**, with **New ticket in #ops** and
  one button per open ticket, such as "Fix alert dedupe !1 Open High".
  Pressing a row opens the ticket inside the panel (`ChannelTicket.tsx`,
  `dd968acb`): `complementary` **Ticket !1** with **Back to tickets in #ops**,
  the heading **!1 · #ops**, **Open in Projects**, **Follow** and **Close
  panel**; Escape goes back to the list. A ticket card in chat opens the same
  panel when its room is in the same server (`9ef780c2`).
- **New ticket form** (`TodoCreateForm.tsx`). It has the textboxes **TITLE** and
  **DESCRIPTION**, **Add a label**, **Priority** (No priority), **Due**,
  **Assignee** (Unassigned), **Home channel** (#ops), **Cancel** and
  **Create**. **Create** stays disabled until the title has text. TITLE is
  `aria-required` with an `aria-hidden` `*`; **Home channel** carries one too
  unless the home is fixed, as it is in the panel (`c99f628c`). **Cancel**
  after typing opens the alertdialog **Discard this ticket?** ("What you typed
  here is not kept.") with **Keep editing**, which holds focus, and **Discard**
  (`ac66e963`, `TodoCreateForm.tsx:458`). **Keep editing** returns to the form
  with the title kept; **Discard** closes it and shows the list (driven
  2026-11-24, `/rooms/`, `panel=todos`).
- **Message menu entry.** In records mode a message's **More** menu lists
  **Ticket** (aria "Make a ticket from this message", `MessageRow.tsx:1734-1746`),
  and the hover toolbar shows the same button (`[data-add-todo]`). Off Projects
  there is no promote at all; see [message-actions.md](message-actions.md).
- **Projects switch** (`ProjectsSettings.tsx:70-190`; `b29feb5a`, `8d2014cc`).
  Server Settings → **Projects** holds a `role=switch` named **Projects**
  (`data-projects-switch`). Switching on first reads the mode: while that read
  is out the switch is `aria-disabled="true"` (never `disabled`, so focus
  stays); if to-dos still wait for migration, a `status` line reads "N to-dos
  in this server haven't moved to Projects yet. Ask for the migration to be
  run, then switch on again."; otherwise **Switch on Projects?** confirms.
  Switching off confirms with **Switch off Projects?**.
- **Old to-do marker links** (`TodoMarkerLink.tsx`, `lib/todos/marker-links.ts`).
  On a Projects server, a post that is only a marker (`!todo X`, `!claim`,
  `!done`…) and was posted at or after `TODO_EPOCH_MS` (2026-08-04,
  `lib/todo-markers.ts:11`) but before the server switched to Projects reads
  as a one-line link to its ticket (`isTodoLinkShaped`, `MessageRow.tsx:344-354`;
  the cutoff is `Date.parse(switchedAt)`, `marker-links.ts:37`). The ticket is
  the `!todo` post's own seq, or the reply's `inReplyTo` for other verbs
  (`marker-links.ts:94-101`). A ticket the viewer cannot see reads "a ticket"
  with `is-dead-ref`. `!unassign` and `!edit` draw nothing (`MessageRow.tsx:1240`).
  Off Projects every marker stays literal text.
- **Whole-server people in the pickers** (`components/projects/people-picks.ts`).
  Before anything is typed the Assignee list offers the ticket's own people
  (`usePeoplePicks`, `:54`); a query adds the server's hits from
  `people.searched`, minus app accounts (`:77`), with a status line "1 person"
  or "N people" (`:103-104`). The comment `@` list uses `useTicketMentions`
  (`:112`).
- **Source chip** (`SourceChip`, `TodoTicket.tsx:197-235`, at `:348` and on a
  phone at `:410`). A ticket made from a message shows "From a message by
  <name> in #ops · <date>" as a button that opens the channel at that message.
  A deleted message reads "From a deleted message in #ops" as plain text
  (on a phone, "From a message in #ops", `:203-209`); a
  home the viewer cannot open reads "From a message in a private channel" (or "in a
  deleted channel", `lib/todos/homes.ts:70-74`) as plain text.
  The phone form drops the author and date.
- **No agent without the upload permission** (`TodoTicketFields.tsx:400-427`).
  Picking an agent in the **Agent** combobox when `canAddServerPage` is false
  opens the alertdialog **Can't put your agent on this ticket** with **OK**
  (`NoLibraryUpload`, `:369-399`) and writes nothing. Otherwise it asks **Put
  <agent> on this ticket?** unless you are already the assignee. The picker
  exists only where `rosterReach === "local"` (`:405`), so not on `/chat/`.
- **Drag a card across Board columns** (`TodosBoard.tsx:203-224`, cards
  draggable at `:297`). Dropping an unassigned card on **In progress** shows
  "Drop here: you become the assignee" while over it (`:244-246`) and writes
  `{status:"in_progress", assigneeId:<you>}` (`boardMove`,
  `lib/todos/columns.ts:43-66`).

## How to get to it (user POV)

Press **Projects** in the server's sidebar actions (beside **Focus** and
**Revisit**) to open the page. Switch between **Table** and **Board** at the
top. Tick a row to bring up the bulk bar. Press a ticket's number to open it. In
a channel, press **Tickets** on the dock at the right edge (on a phone, choose
**Tickets** in the channel's `⋯` menu) to see that channel's tickets, and press **+** (**New ticket in #channel**) to make one.

On the Board, drag a card to another column to move it. On a ticket, the
Assignee list finds anyone in the server once you type, a ticket made from a
message links back to it, and putting your agent on a ticket tells you when you
lack the library permission it needs. In an older channel, the `!todo` and
`!claim` posts from before Projects read as links to their tickets.

## Driving it with control-om-chat

Neither shell fixture has a `todos` store, so the page needs three init
scripts: the people stub from [README.md](README.md#stub-the-people-directory-first-required-at-82390825),
an error catcher if you want stacks,
and this Projects stub. Since `d3aebbb5` the shell fixtures spell out their own
`people` and `spaceMutes`, which shadow the prototype ones: the filters now
read an inert, empty `heldIn` (the page loaded with no error on 2026-11-22),
and the stub's `ticketMuted=1` seed no longer mutes anyone. Seed a member or a
mute through the session-capture shim instead (recipes below). It answers `session.todos` with a records-mode store
holding three tickets, a cached ticket controller per ticket (`todos.ticket`),
the `!` lookup (`todos.lookup`) and ticket references (`todos.refs`). It defines
`openTodos` and `openTodo`, which mutate the fixture's live `active` object in
place and repaint through `closeRightPanel()`. It also defines
`knownRoomLabel` and `signingFailedFor`, which neither fixture spells out.
Without `knownRoomLabel` the home chip renders a function, and React logs
"Functions are not valid as a React child" (driven). Without
`signingFailedFor`, `AttachmentView` would treat every file card as failed to
sign (source only).

The stub reads these query parameters:

| Parameter | Effect |
|---|---|
| `ticketFiles=<n>` | ticket 1 holds n files (`file-N.txt`, which sign to null and render as **Preparing file-N.txt**) |
| `ticketFileKind=media` | the first two files are `mosaic-1.svg` and `clip.mov`, which the shell fixture signs, so they render as **Open** / **Play** tiles; with `ticketActivity=1` the comment carries `mosaic-1.svg` too |
| `ticketDesc=1` | ticket 1's description holds two tasks, a ticket link and a second line |
| `ticketActivity=1` | ticket 1 has one comment by the viewer (`u1`), "Blocked on !2 for now", so **Edit** shows |
| `ticketState=loading` | every ticket answers `status:"loading"` (the loading frame) |
| `upload=hold\|fail` | `todos.upload` never settles or rejects (Uploading / Upload failed tiles) |
| `projectsMode=records\|off\|pending\|hold` | what `todos.readMode` and `modeFor` answer, for the Server Settings switch |
| `ticketMuted=1` | muted the viewer in the server until `d3aebbb5`; now use the shim line in the recipe below |
| `ticketHome=deleted\|private\|archived` | changes the home chip |

The ticket controller is stateful: `setFields` applies `removeAttachmentKeys` /
`addAttachmentKeys` and notifies subscribers, and `saveDescription` stores the
text. Every write leaves a mark on `<html>`: `data-fixture-set-fields`,
`data-fixture-saved-description` (all saved texts), `data-fixture-comment`
(the `comment(body, keys, requestId)` arguments), `data-fixture-upload` and
`data-fixture-read-mode`.

```bash
cat > "$SCRATCH/fixture-projects-stub.js" <<'JS'
(() => {
  const S = "s1", R = "ops", ts = "2026-08-09T10:00:00Z";
  const def = (k, v) => Object.defineProperty(Object.prototype, k,
    { value: v, configurable: true, writable: true, enumerable: false });
  const mark = (k, v) => { document.documentElement.dataset[k] = typeof v === "string" ? v : JSON.stringify(v); };
  const q = new URLSearchParams(location.search);
  const desc = q.get("ticketDesc") === "1" ? "- [ ] draft the fix\n- [x] reproduce it\n\nsee om://todo/s1/2\nsecond line" : "";
  const rec = (n, title, status, priority) => ({
    id: `00000000-0000-4000-8000-00000000000${n}`, spaceId: S, number: n, roomId: R,
    topicId: null, title, description: n === 1 ? desc : "", descriptionRev: 1, attachments: [],
    status, assigneeId: n === 2 ? "u-dax" : null, assignedById: null, agent: null,
    priority, dueDate: null, labelIds: [], creatorId: "u-ana", people: {},
    sourceMessage: null, closedById: null, closedAt: null, createdAt: ts,
    updatedAt: ts, lastActivityAt: ts, rev: 1, todoSeq: n, legacy: null,
    legacyAssigneeHandle: null });
  const recs = [rec(1, "Fix alert dedupe", "open", "high"),
                rec(2, "Ship digest", "in_progress", "medium"),
                rec(3, "Close the loop", "done", "none")];
  const files = Number(q.get("ticketFiles") || 0);
  const media = q.get("ticketFileKind") === "media";
  const fileOf = (i) => media && i === 0 ? { key: "mosaic-1.svg", name: "mosaic-1.svg", size: 1200, mime: "image/svg+xml", scanStatus: "clean" }
    : media && i === 1 ? { key: "clip.mov", name: "clip.mov", size: 52000, mime: "video/quicktime", scanStatus: "clean" }
    : { key: `k${i + 1}`, name: `file-${i + 1}.txt`, size: 1200 + i, mime: "text/plain", scanStatus: "clean" };
  recs[0].attachments = Array.from({ length: files }, (_, i) => fileOf(i));
  const byId = new Map(recs.map(r => [r.id, r]));
  const tickets = new Map();
  const comment = q.get("ticketActivity") === "1" ? [{
    type: "comment",
    event: { id: "e9", todoId: recs[0].id, spaceId: S, rev: 2, todoSeq: 2, kind: "comment_added",
      actor: { userId: "u1", isAgent: false, source: "gui" }, changes: {}, at: ts, commentId: "c1" },
    comment: { id: "c1", todoId: recs[0].id, authorId: "u1", body: "Blocked on !2 for now",
      attachments: media ? [{ key: "mosaic-1.svg", name: "mosaic-1.svg", size: 1200, mime: "image/svg+xml", scanStatus: "clean" }] : [],
      mentions: [], createdAt: ts, editedAt: null, deletedAt: null } }] : [];
  const ticketFor = (ref) => {
    const key = ref.todoId ?? `${ref.spaceId}/${ref.number}`;
    if (tickets.has(key)) return tickets.get(key);
    const todo0 = ref.todoId ? byId.get(ref.todoId)
      : recs.find(r => r.spaceId === ref.spaceId && r.number === Number(ref.number));
    const loading = q.get("ticketState") === "loading";
    let state = { status: loading ? "loading" : todo0 ? "ready" : "not-found", todo: loading ? null : todo0 ?? null,
      followers: [], activity: todo0 && todo0.number === 1 ? comment : [],
      olderBefore: null, descriptionRev: todo0?.descriptionRev ?? 0, sourceMessageInfo: null };
    const subs = new Set();
    const set = (patch) => { state = { ...state, ...patch }; subs.forEach((f) => f()); };
    const saved = [];
    const c = { state: () => state, subscribe: (f) => { subs.add(f); return () => subs.delete(f); },
      release() {}, dispose() {}, caughtUp() {},
      retry: async () => {}, loadOlder: async () => {}, todoId: () => todo0?.id ?? null,
      spaceId: () => todo0?.spaceId ?? ref.spaceId ?? null,
      setFields: async (p) => {
        mark("fixtureSetFields", p);
        const t = state.todo; if (!t) return;
        let att = t.attachments;
        if (p.removeAttachmentKeys) att = att.filter((a) => !p.removeAttachmentKeys.includes(a.key));
        if (p.addAttachmentKeys) att = att.concat(p.addAttachmentKeys.filter((k) => !att.some((a) => a.key === k))
          .map((k) => (todo0.attachments.find((a) => a.key === k) ?? { key: k, name: k, size: 10, mime: "image/png", scanStatus: "clean" })));
        set({ todo: { ...t, attachments: att, rev: t.rev + 1 } });
      },
      saveDescription: async (text, baseRev) => { saved.push(text); mark("fixtureSavedDescription", saved);
        set({ todo: { ...state.todo, description: text, descriptionRev: baseRev + 1 }, descriptionRev: baseRev + 1 }); return baseRev + 1; },
      remove: async () => {}, follow: async () => {},
      comment: async (...a) => { mark("fixtureComment", a); }, editComment: async (...a) => { mark("fixtureEditComment", a); }, deleteComment: async () => {} };
    tickets.set(key, c);
    return c;
  };
  const byNumber = (n) => recs.find((t) => t.number === Number(n));
  const refStates = new Map();
  const refStateFor = (key, t) => {
    if (!refStates.has(key)) refStates.set(key, t ? { status: "visible", todo: t, activity: [] } : { status: "hidden" });
    return refStates.get(key);
  };
  const lookupCache = new Map();
  const lookupRows = (space, query) => {
    const k = space + "|" + query.trim();
    if (!lookupCache.has(k)) {
      const needle = query.trim().toLowerCase();
      const rows = needle ? recs.filter((t) => t.spaceId === space &&
        (/^\d+$/.test(needle) ? String(t.number).startsWith(needle) : t.title.toLowerCase().includes(needle)))
        .map((t) => ({ todo: t, exact: String(t.number) === needle })) : [];
      lookupCache.set(k, { status: "ready", rows });
    }
    return lookupCache.get(k);
  };
  const views = new Map();
  const viewFor = (key) => {
    if (!views.has(key)) {
      const needs = String(key).includes("needs-you");
      views.set(key, { status: "ready", ids: needs ? [] : recs.map(r => r.id),
        nextCursor: null, total: needs ? 0 : 3,
        counts: { open: 1, in_progress: 1, done: 1, wont_do: 0 }, error: null, countsError: null });
    }
    return views.get(key);
  };
  const labelList = { labels: [] };
  const inert = new Proxy(function () {}, { get: () => inert, apply: () => inert });
  const uploadMode = q.get("upload");
  const pm = q.get("projectsMode");
  const modeResult = pm === "pending" ? { supported: true, mode: "off", readiness: { legacyTodos: 2, restricted: 1, pending: 3 } }
    : { supported: true, mode: pm === "off" ? "off" : "records", readiness: { legacyTodos: 0, restricted: 0, pending: 0 } };
  def("todos", new Proxy({
    modeFor: () => (pm === "off" || pm === "pending" || pm === "hold" ? "off" : "records"), recordsOn: () => pm !== "off" && pm !== "pending" && pm !== "hold", memberOf: () => true,
    spaceForRoom: () => S, today: () => "2026-08-09", switchedAt: () => "2026-08-01T00:00:00Z",
    record: (id) => byId.get(id), view: viewFor,
    refreshView() {}, releaseView() {}, loadMore() {},
    labels: () => labelList, refreshLabels() {}, watchLabels: () => () => {},
    labelsFailed: () => false, labelCreation: () => null, roomLabel: () => "#ops",
    ticket: ticketFor, homesVersion: () => 0, follow: async () => {},
    ticketTitle: (_s, n) => byNumber(n)?.title,
    readMode: () => { mark("fixtureReadMode", "1"); return pm === "hold" ? new Promise(() => {}) : Promise.resolve(modeResult); },
    setMode: async (_s, m) => mark("fixtureSetMode", m), setLabelCreation: async () => {},
    lookup: { prefetch: async () => {}, rows: lookupRows, release: () => {} },
    refs: { hold: () => () => {}, subscribe: () => () => {}, setFollowing() {},
      title: (_s, n) => byNumber(n)?.title,
      get: (ref) => refStateFor(`${ref.spaceId}/${ref.number}`, ref.spaceId === S ? byNumber(ref.number) : undefined) },
    roomDeleted: () => q.get("ticketHome") === "deleted",
    archivedHome: () => (q.get("ticketHome") === "archived" ? "#ops (archived)" : null), forgetLabel() {},
    upload: (_s, f) => { mark("fixtureUpload", f.name);
      return uploadMode === "hold" ? new Promise(() => {}) : uploadMode === "fail" ? Promise.reject(new Error("upload failed"))
        : Promise.resolve({ key: "k-up", name: f.name, size: f.size, mime: f.type }); },
    badge: () => null, mentionCount: () => 0, mentionTotal: () => 0, subscribe: () => () => {},
  }, { get: (t, k) => (k in t ? t[k] : inert) }));
  const open = function (kind, patch) {
    const a = this.active;
    for (const k of Object.keys(a)) delete a[k];
    Object.assign(a, { kind }, patch);
    this.closeRightPanel();
  };
  def("openTodos", function (spaceId, o) { open.call(this, "todos", { spaceId, ...(o && o.roomId ? { roomId: o.roomId } : {}) }); });
  def("signingFailedFor", () => false);
  def("knownRoomLabel", (n) => (n === R && !q.get("ticketHome") ? "#ops" : null));
  if (q.get("ticketMuted") === "1")
    def("spaceMutes", { until: () => "2099-01-01T00:00:00Z", mute: async () => {}, unmute: async () => {} });
  def("openTodo", function (ref) { open.call(this, "todo", { ref }); });
})();
JS
agent-browser --init-script "$SCRATCH/fixture-people-stub.js" \
  --init-script "$SCRATCH/fixture-projects-stub.js" open about:blank
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=room&alerts=quiet#/projects/s1')"
agent-browser find role button click --name "Board"
agent-browser find role button click --name "Table"
agent-browser find role checkbox click --name "Select Ship digest"   # -> toolbar "Bulk actions"
agent-browser find role button click --name "Clear selection"
agent-browser find role button click --name "!1 Fix alert dedupe"   # -> #/todo/s1/1
```

For the ticket page, open the ticket route directly. Use a fresh query value
each time, because a hash-only change does not reload the fixture:

```bash
T='tools/visual/shell-fixture.html?view=room&alerts=quiet'
agent-browser open "$(control-om-chat url "$T&ticketFiles=2#/todo/s1/1")"
#   two file cards, "Attach a file to the ticket", the comment paperclip "Attach a file"
agent-browser open "$(control-om-chat url "$T&ticketFiles=10#/todo/s1/1")"
#   ten cards, no "Attach a file to the ticket"; the paperclip stays
agent-browser open "$(control-om-chat url "$T&ticketFiles=2#/todo/s1/1")"
agent-browser eval '(()=>{const o=window.__om;o.spaceMutes.until=()=>"2099-01-01T00:00:00Z";o.version=Number(o.version)+1;o.closeConfirm();return 1})()'
#   needs the session-capture shim. The banner reads "You're muted in this server until Jan 1, 8:00 AM. You can read
#   tickets but can't change them."; 14 controls are aria-disabled with that reason (12 on 2026-11-10); Comment readOnly
agent-browser open "$(control-om-chat url "$T&ticketHome=archived#/todo/s1/1")"
#   Home channel "#ops (archived)" (also: deleted, private)
```

The ticket button's name contains the paperclip's, so match **Attach a file**
with `--exact`, or select by `aria-label`.

The fixture seeds the hash only when it is empty, so `#/projects/s1` reaches
`bindRouting`, which calls the stubbed `openTodos` at boot. On `/chat/` (base
`/chat/`, the cloud lane) the same URL works; the fixture then rewrites the
location to `/chat/projects/s1?view=room&alerts=quiet`.

For the channel panel, open `shell-fixture.html?view=room&alerts=quiet&panel=todos`
with the same two stubs and read the `complementary` **Tickets in #ops**. Press
**New ticket in #ops**, fill **TITLE**, and confirm **Create** turns enabled,
then press **Cancel**. The form now holds a title, so Cancel opens **Discard this
ticket?** ("What you typed here is not kept.", **Keep editing**, **Discard**).
Press **Discard** before you touch the list. Under agent-browser the open
confirm's backdrop otherwise swallows the next click on a ticket row
(re-driven 2026-12-20).

Press the row "Fix alert dedupe !1 Open High" in that panel to open the ticket
inside it (`complementary` **Ticket !1**); Escape returns to **Tickets in #ops**.

### Files, paste, drop, tasks and comments (driven 2026-11-13)

Load the people stub, this stub and the session-capture shim
([message-actions.md](message-actions.md#forward-through-the-session-capture-shim-added-2026-11-09))
in that order. The shell fixture's `toast` is a no-op outside the persona
scene, so capture it before driving a remove:

```bash
T='tools/visual/shell-fixture.html?view=room&alerts=quiet'
agent-browser open "$(control-om-chat url "$T&ticketFiles=3&ticketFileKind=media&_s=1#/todo/s1/1")"
#   tiles: "Open mosaic-1.svg", "Play clip.mov", span "Preparing file-3.txt"
agent-browser eval '(()=>{const b=document.querySelector("button[aria-label=\"Open mosaic-1.svg\"]");b.focus();return 1})()'
agent-browser press Enter            # dialog with the image; Escape closes it
agent-browser eval '(()=>{const o=window.__om;window.__toasts=[];o.toast=(t,k,a)=>{window.__toasts.push({t,k,a})};return 1})()'
agent-browser find role button click --name "Remove clip.mov from the ticket"
agent-browser eval 'window.__toasts.at(-1).t'    # "Removed clip.mov from the ticket" (action label Undo)
agent-browser eval 'window.__toasts.at(-1).a.run(); 1'   # clip.mov's tile returns
```

Paste and drop are synthetic events, not OS gestures (see
[README.md](README.md) on OS file drops). Dispatch them on `.ticket-page`, on
`textarea[aria-label=Comment]` or on a `[data-drop-zone]`:

```bash
agent-browser open "$(control-om-chat url "$T&ticketFiles=1&upload=hold&_s=2#/todo/s1/1")"
agent-browser eval '(()=>{const dt=new DataTransfer();dt.items.add(new File(["x"],"a.png",{type:"image/png"}));document.querySelector(".ticket-page").dispatchEvent(new ClipboardEvent("paste",{clipboardData:dt,bubbles:true,cancelable:true}));return 1})()'
#   tile "a.png Uploading" with "Cancel uploading a.png" (upload=fail: "Upload failed", "Dismiss a.png")
agent-browser eval '(()=>{const dt=new DataTransfer();dt.items.add(new File(["x"],"b.png",{type:"image/png"}));const p=document.querySelector(".ticket-page");for(const t of ["dragenter","dragover"])p.dispatchEvent(new DragEvent(t,{dataTransfer:dt,bubbles:true,cancelable:true}));return 1})()'
#   [data-drop-zone=ticket][data-drop] "Drop to attach to the ticket", [data-drop-zone=comment][data-drop] "Drop to attach to the comment"
```

A files-only comment: open `$T&ticketFiles=1#/todo/s1/1`, paste a file on the
**Comment** textbox (the chip reads **Remove attachment d.png**), and click
**Comment** with the text empty. `data-fixture-comment` reads `["",["k-up"],"<request id>"]`.

Description and comments: open `$T&ticketFiles=1&ticketDesc=1&ticketActivity=1&ticketFileKind=media#/todo/s1/1`.

- `find role checkbox click --name "draft the fix"` flips it to
  `aria-checked="true"`, and `data-fixture-saved-description` gains
  `- [x] draft the fix…`. Focusing a marker and pressing Space ticks it too.
- `button.ticket-ref` is titled "Ticket !2, In progress, dax", and the text
  after the link stays on its own line.
- The comment's **Edit** (the button whose name is exactly "Edit") opens
  `textarea[aria-label="Edit message"]` with **Remove mosaic-1.svg from the
  comment** and **Attach a file to the comment**; a × adds "1 file removed ·
  applies when you save". Typing ` !ship` lists **TICKETS MATCHING !ship**;
  ArrowDown then Enter makes the value end in `!2 Ship digest `.
- In the comment box, `ping @dev` → **MEMBERS & ROLES** **@Devops ROLE** →
  ArrowDown, Enter → `ping @Devops ` with a `composer-token-role` chip.
- Vim: `localStorage.setItem("om.chat.vimMode","true")`, reopen, click
  **Comment**, type, press Escape → `.ticket-comment-bar
  .composer-vim-mode[data-vim-mode=normal]` and one `.vim-block-cursor`; `0`,
  `d` → `.composer-vim-pending` and `data-partial`; `w` deletes the word.

`$T&ticketState=loading#/todo/s1/1` shows the live region "Loading the
ticket…". `$T&panel=todos` → **New ticket in #ops** shows TITLE
`aria-required` with one `aria-hidden` `*`.

### A typed username or role name in a comment (added 2026-11-22, changed 2026-11-24)

The comment box paints a mention chip on a typed `@username` that will post as
its holder's link (`TodoCommentBox.tsx:148-151`, `typedMentionReader` for the
server, `lib/typed-mentions.ts:153-220`). Since `5cbe2a54` it also paints a
`composer-token-role` chip on a typed name of one of the server's named roles.
With the three init scripts on `$T&ticketActivity=1#/todo/s1/1`, the text
`ping @Devops and @traders and @mod now` chips `@Devops` and `@traders` and
leaves `@mod` plain: a ticket offers no base roles (driven 2026-11-24,
`/rooms/`). For a username: The
fixture's own `people` holds nobody, so give it a server member with a 24-hex
id through the shim:

```bash
agent-browser open "$(control-om-chat url "$T&ticketActivity=1&_s=5#/todo/s1/1")"
agent-browser eval '(()=>{const o=window.__om,P={userId:"0123456789abcdef01234567",handle:"zed",username:"zed",displayName:"Zed"};o.people.heldIn=()=>[P];o.people.cachedMembers=()=>[P];o.version=Number(o.version)+1;o.closeConfirm();return 1})()'
agent-browser fill 'textarea[aria-label=Comment]' 'ping @zed and @nobody'
agent-browser press Escape     # shut the @ list
#   one .composer-token-mention chip, on @zed; @nobody stays plain
```

Driven 2026-11-22 on `/rooms/`. The link itself is not provable here:
**Comment** hands the stub's `todos.comment` the text as typed
(`data-fixture-comment` read `ping @zed and @nobody`), because the rewrite to
`om://user/<id>` happens behind the store call the stub replaces. That half
was run on its own on 2026-12-17 (both hosts, `n1217-typed-links-and-role-recount`):
the real ticket and store methods turn `@zed` and `@Devops` into links in a comment, a
changed description and a new ticket's description, leave `@mod`, `@nobody`, the title
and an unchanged description as typed, and the `@` list's role counts follow a role
change. A new topic's opening message was not driven.

### The Server Settings Projects switch (driven 2026-11-13)

Same three init scripts, on `tools/visual/settings-fixture.html` (or the
`/chat/` twin) with `?host=server&page=projects&perms=owner`:

- `projectsMode=records`: **Projects** `role=switch`, `aria-checked="true"`.
- `projectsMode=pending`: `aria-checked="false"`. The page reads the mode as it
  opens (`data-fixture-read-mode`) and shows, with no click, the `status` line "3 to-dos in this
  server haven't moved to Projects yet. Ask for the migration to be run, then
  switch on again."
- `projectsMode=hold`: clicking leaves the switch `aria-disabled="true"`,
  unchecked and focused while the read never settles.

The confirmations (**Switch on Projects?**, **Switch off Projects?**) work on
`/rooms/` with `&emojis=1`, which wires `openConfirm` and `toast`
(`settings-fixture.tsx:706-719`); the `/chat/` twin has no such branch. Both
were confirmed 2026-12-16; see "Ticket labels on the Projects page" in
[settings-and-appearance.md](settings-and-appearance.md). Without the
Projects stub the page falls to its error boundary, because the bare
`session.todos` is the inert proxy.

The recipes below were run by the kept step runner with
`vomc-tools/init/people.js` (the people stub), `vomc-tools/init/projects.js`
(this Projects stub) and `vomc-tools/init/shim.js` (the session-capture shim,
which exposes the session as `window.__om`), unless a section says otherwise.

### Old to-do marker links (added 2026-11-29)

Route on `/rooms/`: `$T` with a fresh `_s=` value and no hash. Three things
keep every fixture row plain, so seed around them: fixture timestamps start
in 2025, before `TODO_EPOCH_MS`; the stub's `switchedAt` (2026-08-01) is also
before the epoch, so no time fits between them; and the stub's `refs.get`
keys on `ref.number`, which a legacy ref lacks. Override `switchedAt` and
`refs.get`, and append marker rows dated Aug 6 2026 by copying the seq 104
post:

```bash
agent-browser eval '(()=>{const o=__om,r=o.rooms.get("ops"),t=r.entries.find(e=>e.seq===104),at=(d)=>Date.UTC(2026,7,d,12),vis={status:"visible",todo:o.todos.record("00000000-0000-4000-8000-000000000001"),activity:[]},hid={status:"hidden"};o.todos.switchedAt=()=>"2026-08-08T00:00:00Z";o.todos.refs.get=(ref)=>ref.legacy&&ref.legacy.createSeq===5001?vis:hid;const mk=(seq,d,text,re)=>({...t,seq,ts:at(d),text,clientMsgId:"m"+seq,metadata:undefined,reactions:undefined,inReplyTo:re});r.entries=[...r.entries,mk(5001,6,"!todo Fix alert dedupe"),mk(5002,6,"!claim",5001),mk(5003,6,"!unassign @dax",5001),mk(5004,6,"!done",5099),mk(5005,10,"!todo Late ticket")];o.version=Number(o.version)+1;o.closeConfirm();return r.entries.length})()'
# scroll [data-tape-scroller] to the bottom, wait ~1 s, then read [data-todo-marker-link]:
#   todo  "… created !1 Fix alert dedupe"
#   claim "… claimed !1 Fix alert dedupe"
#   done  "… finished a ticket", with is-dead-ref (5099 is no visible ticket)
#   no row and no text for "!unassign @dax"; "!todo Late ticket" (Aug 10, after the switch) stays literal text
agent-browser click '[data-todo-marker-link="todo"]'
#   location.hash "#/todo/s1/1", h1.ticket-title "Fix alert dedupe"
```

With `projectsMode=off` and the same `!todo` and `!claim` rows, there are no
`[data-todo-marker-link]` rows and "!todo Fix alert dedupe" shows as typed.
Driven 2026-11-29 at `49bc8c00` on `/rooms/`, and 2026-11-30 on `/chat/`: the
same three marker rows, and following one opens **Fix alert dedupe** (on
`/chat/` `location.hash` stays empty while the ticket opens). The ticket states are the stub's answers.

### Whole-server people in the Assignee picker (added 2026-11-29)

Route on `/rooms/`: `$T&_s=<fresh>#/todo/s1/1`. Neither fixture spells out
`isAppAccount`, so the inert stand-in answers truthy and every person is
filtered out as an app account; the fixture's `people` spells out only
`held`, `subscribe` and `version`. Seed through the shim:

```bash
agent-browser eval '(()=>{const o=__om,P=o.people,zed={userId:"0123456789abcdef01234567",handle:"zed",displayName:"Zed Whole"},bot={userId:"0123456789abcdef01234568",handle:"buildbot",isApp:true},hit={status:"ready",people:[zed,bot]},cards={"u-ana":{userId:"u-ana",handle:"ana"}};o.isAppAccount=()=>false;P.card=(s,id)=>cards[id]??null;P.cachedMembers=()=>[];P.search=()=>()=>{};P.generation=0;P.searched=(s,q)=>q.startsWith("ze")?hit:null;o.version=Number(o.version)+1;o.closeConfirm();return 1})()'
agent-browser find role combobox click --name "Assignee" --exact
#   [role=option]: Unassigned, ana (ops), om-91b7aa, dax, mira, kyle, market (no zed yet)
agent-browser fill 'input[placeholder="Search people"]' ze
#   one option, zed; no buildbot (an app account); .menu-select-status "1 person"
```

The seed returns one cached object from `searched` for every query that
matches, as a store would. Driven 2026-11-29
at `49bc8c00` on `/rooms/`, and 2026-11-30 on `/chat/` (the same Assignee
options, and `ze` offers only zed with "1 person").

**The comment box's `@` list (added 2026-11-30).** Same route and seed. Click
`textarea[aria-label=Comment]` and type `@` with real keystrokes
(`agent-browser keyboard type`). A `fill` may not fire the box's `onChange`.
`[role=listbox]` opens under **MEMBERS & ROLES** with the channel people (ana,
dax, kyle, market, mira, om-91b7aa) and three roles (**@Devops**, **@Full
Stack**, **@traders**). Typing `ze` narrows it to the whole-server hit **Zed
Whole** (zed), and Enter inserts `@zed ` and closes the list
(`TodoCommentBox.tsx:216-228`, `:383`). Driven 2026-11-30 on `/rooms/` in the
block `n1130-comment-at-list`, frame `07-comment-at-list-rooms.png`. The
2026-11-29 attempt pressed Escape and then filled the box, and saw no list.
This recipe focuses the box and types real keys. `/chat/` was not driven for
the comment box.

### The source chip (added 2026-11-29)

Route on `/rooms/`: `$T&_s=<fresh>#/todo/s1/1`. The stub's tickets have no
source, but its objects are mutable. Set `sourceMessage` on the record and
`sourceMessageInfo` on the ticket controller's state, then call
`setFields({})` so subscribers repaint:

```bash
agent-browser eval '(async()=>{const o=__om,rec=o.todos.record("00000000-0000-4000-8000-000000000001");rec.sourceMessage={roomId:"ops",seq:105};const c=o.todos.ticket({spaceId:"s1",number:1});c.state().sourceMessageInfo={authorId:"u-ana",postedAt:"2026-08-07T09:00:00Z"};await c.setFields({});return 1})()'
#   .ticket-source is a BUTTON: "From a message by ana (ops) in #ops · Aug 7"
# sourceMessageInfo={deleted:true}, setFields({})
#   a SPAN: "From a deleted message in #ops"
# restore the first seed, then click button.ticket-source
#   html[data-fixture-room-open-target]="ops", html[data-message-jump]="105"
```

At 390x844 the same seed reads "From a message in #ops" (phone form, no
author). Driven 2026-11-29 at `49bc8c00` on `/rooms/`, and 2026-11-30 on
`/chat/`: the author button, the deleted-message span and the jump to `ops`
seq 105 read the same. With `sourceMessage.roomId` set to
`"gone"` and `__om.knownRoomLabel` answering `null` for it, the chip is plain text,
"From a message in a private channel" (`n1217-source-chip-homes`, 2026-12-17, both
hosts).

### No agent without the upload permission (added 2026-11-29)

Route on `/rooms/` only: `$T&_s=<fresh>#/todo/s1/1`, with
`vomc-tools/init/roster-instances.js` added; it answers
`/rpc/v1/roster/instances` with two agents, `claude-desk` and `codex-desk`.
Neither fixture spells out `canAddServerPage`, and the inert stand-in reads
as allowed, so seed the refusal:

```bash
agent-browser eval '(()=>{__om.canAddServerPage=()=>false;__om.version=Number(__om.version)+1;__om.closeConfirm();return 1})()'
#   [aria-label="Agent"] present; no "Couldn't list your agents"
agent-browser find role combobox click --name "Agent" --exact
agent-browser find role option click --name "claude-desk"
#   [role=alertdialog]: "Can't put your agent on this ticket", "Your agent keeps its notes for this
#   ticket as a page in the server library, and adding pages there needs the Upload to Server Library
#   permission.", "Ask a server admin for it, then put the agent on again.", OK
#   no html[data-fixture-set-fields]: nothing was written
agent-browser find role button click --name "OK" --exact      # the dialog closes
agent-browser eval '(()=>{__om.canAddServerPage=()=>true;return 1})()'
# pick codex-desk the same way
#   the page shows "Put codex-desk on this ticket?"
```

Driven 2026-11-29 at `49bc8c00` on `/rooms/`. `/chat/` has no Agent picker:
its `rosterReach` is `"remote"` (`apps/cloud/src/lib/session-host.ts:4`).
Pressing **Assign to me** in the confirmation was not driven.

### Drag a card across Board columns (added 2026-11-29)

Route on `/rooms/`: `$T&_b=1#/projects/s1` with `projects.js` and the shim,
then **Board**. Every column holds all three tickets (see Gotchas), so take
ticket 1 from the Open column. Stub `todos.update` to record and never
settle, then fire synthetic drag events with one shared `DataTransfer`,
about 400 ms apart:

```bash
agent-browser eval '(()=>{const o=window.__om;window.__tcalls=[];o.todos.update=(s,id,patch)=>{window.__tcalls.push([s,id,patch]);return new Promise(()=>{})};return 1})()'
agent-browser eval '(async()=>{const w=ms=>new Promise(r=>setTimeout(r,ms));const dt=new DataTransfer();const card=document.querySelector("[data-board-column=open] [data-ticket-card=\"00000000-0000-4000-8000-000000000001\"]");const col=document.querySelector("[data-board-column=in_progress]");const fire=(el,type)=>el.dispatchEvent(new DragEvent(type,{bubbles:true,cancelable:true,dataTransfer:dt}));fire(card,"dragstart");await w(400);fire(col,"dragover");await w(400);const hint=(col.querySelector(".ticket-board-drop")||{}).textContent;const over=col.dataset.dropOver;fire(col,"drop");await w(500);fire(card,"dragend");return JSON.stringify({hint,over,calls:window.__tcalls})})()'
#   hint "Drop here: you become the assignee", over "true",
#   calls [["s1","00000000-0000-4000-8000-000000000001",{"status":"in_progress","assigneeId":"u1"}]]
```

Driven 2026-11-29 at `49bc8c00` on `/rooms/`, and 2026-11-30 on `/chat/` with
the same hint and call. The drag is synthetic and the write is the stub's. The **Assigned** column's assignee ask, a drop back
to **Open** and a real pointer drag were not driven.

### Needs you (added 2026-12-17)

At the top of the Projects page, **Needs you** gathers the tickets waiting on you
(`TodoNeedsYou.tsx`, `lib/todos/needs-you.ts`). It shows once every list has
answered and at least one holds a ticket. The header counts them, for example "1
overdue · 1+ in progress · 1 update", where "+" means there are more than it shows
(20 at most).

| Section | Row actions |
|---|---|
| **Overdue**, **Due soon** | **Done**, **+1 week** (from today if the date has passed), **Clear deadline**, **Won't do** |
| **Assigned to me** | **Start** |
| **My in progress** | none, unless it has gone quiet |
| **Updates** | none; the row says what changed or who mentioned you |

A ticket of yours with no activity for 14 days asks **Still on it?** with **Keep** (a
check-in) and **Let go** (no assignee, back to Open). **Collapse Needs you** folds the
strip to its header and this device remembers (`om.chat.todoNeedsYouCollapsed`). On a
phone it is one card of sections, the first one open, and a closed section can say "1
asks "Still on it?"".

Driven 2026-12-17 on both hosts, the phone card on `/rooms/` (`n1217-needs-you`,
`n1217-needs-you-phone` in `run-artifacts/vomc-tools/steps-n1217c.txt`). The stub
recorded every action above except **Start**. The failed-list line "Couldn't load
everything waiting on you." with **Try again** is source only.

### Changes the page sends (added 2026-12-17)

Each was driven on `/rooms/` with the Projects stub and a recording store, so it
proves what the page sends and shows, not what the relay does. Blocks are in
`steps-n1217c.txt`.

- **Ticket page** (`n1217-ticket-field-writes-recorded`, `n1217-ticket-follow`):
  **Status**, **Priority** and a new title each send one field; **Follow** sends
  follow.
- **Filters** (`n1217-filters-send-queries`): **Search tickets** and **Priority** go
  into one query together with the status and sort already set.
- **Board** (`n1217-board-move-menu`): **More actions for !1** → **Move to…** →
  **Done** moves the card to the top of Done at once and sends the new status. The
  submenu holds **Open**, **Assigned…**, **In progress**, **Done** and **Won't do**.
- **Bulk bar** (`n1217-bulk-apply-and-refusal`): picking **Done** for two tickets sends
  one change. When one is refused the bar reads "1 ticket couldn't be changed" with the
  reason, "Not found".
- **New ticket** (`n1217-create-similar-and-create`): a title close to an existing
  ticket shows "Looks similar: !1 Fix alert dedupe · #ops · Open" and "A warning,
  never a block. Open that one to add to it instead.", with **Open that one** and
  **Create anyway**. Creating toasts "Ticket !9 created" with **Open**.

### The open @ list repaints after a role change (added 2026-12-18)

`/rooms/` (`n1218c-ticket-role-list-repaint`). On a ticket page
(`#/todo/s1/1`) seed two roles named Ops (`r1`, `r2`) with
`__om.spaceRolesFor`, members with `roleIds` through `__om.spaceMembersFor`,
and `__om.isAppAccount = () => false`. Type "ping @Ops" in the **Comment** box:
the list shows two **Ops** role rows of 1 member each. Give a second member
`r1` in place and bump the version: the open list now reads **2 members** and
**1 member**, with no new typing.

### Delete a ticket (added 2026-12-25)

On a ticket you created, **More actions** → **Delete ticket**
(`TodoTicket.tsx:241-285`) asks "Delete ticket !1?" and warns that it is "deleted
for good". Confirming returns you to Projects. Driven 2026-12-25 on both hosts
(`n1225-ticket-delete`): on `#/todo/s1/1` set the record's `creatorId` to
`__om.auth.userId` and give the controller a `remove`. One call went out and
`__om.active.kind` became `todos`.

### Older ticket activity (added 2026-12-26)

`projects/TodoActivity.tsx:507-537`, `n1226-ticket-older-activity`, mounted alone on
`/rooms/`. **Show older** calls `loadOlder`; a failure toasts "Couldn't load older
activity. Try again." and the button stays. With nothing older it is gone.

### When a ticket, label or Projects change is refused (added 2026-12-27)

Driven 2026-12-27 on both hosts from `steps-n1227d.txt`, with recorded stubs instead
of a store.

- **The Projects switch** (`projects/ProjectsSettings.tsx:95-125`,
  `n1227d-projects-switch-refused`): a refused change toasts "Couldn't switch on
  Projects. Try again." or "Couldn't switch off Projects. Try again.", and the switch
  goes back. With to-dos still to move it reads "3 to-dos in this server haven't moved
  to Projects yet. Ask for the migration to be run, then switch on again."
- **Labels** (`projects/TodoLabelsSection.tsx:193`,
  `n1227d-label-refused-merge-recolor`): if the name saves but the colour does not, the
  dialog reads "The name is saved; the colour isn't. Try again.", and **Save** then
  sends only the colour. A merge says how many tickets move; a refused one keeps its
  dialog open.
- **Ticket fields** (`projects/ticket-copy.ts:85-125`, `n1227d-ticket-write-refused`):
  each refusal has its own words, for example "Only the author can edit this comment"
  or "A ticket holds up to 10 labels". The field goes back to its old value.
- **Copy link, Delete and task ticks** (`n1227d-ticket-copy-delete-tick`): "Couldn't
  copy the ticket link"; "Only the creator or a moderator can delete this", with the
  ticket still open; and "The description changed before your tick saved. It shows the
  latest now.", with the box unticked (`projects/description-ticks.ts:16`).
- **Needs you** (`projects/TodoNeedsYou.tsx:161`, `n1227d-needs-you-refused`): if one
  group fails, "Couldn't load everything waiting on you." with **Try again**, and the
  groups that loaded stay. A refused **Done** can be pressed again.

## Gotchas

- **The ticket page needs `todos.ticket`.** Without it, `#/todo/s1/1` routes
  and then the surface boundary shows **Projects could not load** ("Cannot
  convert object to primitive value"): `todos.ticket(ref)` answers `INERT`
  instead of a `TodoTicketController` (`lib/todos/ticket.ts:158`). The stub's
  controller returns one cached `state` object; a fresh object per read would
  loop `useSyncExternalStore`.
- **The Agent row reads "No agent Couldn't list your agents" with Retry.** The
  fixture lists no agents. That is a stub artefact. On `/rooms/`,
  `vomc-tools/init/roster-instances.js` answers the roster list and the
  picker offers `claude-desk` and `codex-desk` (2026-11-29).
- **The agent confirmation is an alertdialog too.** `openConfirm` renders
  `ConfirmDialog`, which carries `role="alertdialog"` (`ConfirmDialog.tsx:83`),
  the same role as **Can't put your agent on this ticket**. On 2026-11-29 a
  step that expected no alertdialog after picking `codex-desk` with the
  permission granted found one: the confirmation. Tell the two apart by their
  titles.
- **No real upload is proved.** The fixture cannot pick a file through the
  hidden input, and the stub's `upload` answers at once (or holds or fails on
  `upload=`). Paste and drop are synthetic events. Uploading into the server's
  ticket file area, signing through `getRoomTodoAttachmentUrl` and the
  403/404/429 handling (`lib/attachments-seam.ts`) need the daemon lane.
- **The remove toast needs the capture shim.** The shell fixture's `toast` is a
  no-op outside the persona scene, so without the shim a remove shows no
  toast and **Undo** cannot be pressed.
- **A ticket card opens in the panel only with a shim `showRightPanel`.** On
  `/rooms/`, send `om://todo/s1/1` alone (a local send appends the card), then
  set `__om.showRightPanel=(p)=>{__om.rightPanel=p;__om.closeConfirm()}`
  through the capture shim: clicking the card's title **Fix alert dedupe**
  opens **Tickets in #ops** with **Ticket !1** (`TodoRefCard.tsx:73-80`;
  driven 2026-11-13). The root shell fixture does not define
  `showRightPanel`, so without the shim the click does nothing. The ticket
  list closing on send stays source only.
- **On `/chat/`, the first ticket render logs a React warning** about the
  `value` prop of a textarea. The only textarea then has a string value, and
  the warning does not appear on `/rooms/` or with `ticketMuted=1`. Its source
  is not traced.
- **Every column holds every ticket.** The stub returns the same ids for every
  view key, so the Board shows all three tickets under each column. The board
  layout and card menus are real; the per-column split is not.
- **Needs you is hidden until you seed it.** The page queries the `needs-you` keys
  (`overdue`, `due_soon`, `assigned`, `in_progress`, `updates`), and the stub
  answers them empty. Override `__om.todos.view` for those keys; see "Needs you".
- **CHANNEL reads "Deleted channel" without `knownRoomLabel`.** `homeName`
  asks `session.knownRoomLabel` and `todos.roomDeleted`; under `INERT` both
  answer truthy. The stub answers both, so the column reads `#ops`.
- **No write reaches a store.** The stub records or no-ops every write, which
  proves the call the UI makes, not that the relay accepts it. Filters change the
  query the page sends, but the stub returns the same rows for every query. Proving a write needs a daemon-pair lane on a
  records-mode server.
- **The stub keys sit on every plain object.** `todos`, `openTodos` and
  `openTodo` live on `Object.prototype`, so any `x.todos` reads the store. The
  first draft crashed `TopicStream` in `markerCutoffFor` until the store
  answered `switchedAt`. If a new crash names a `todos` reader, add the member
  it reads.
- **Ticket creators must be seeded users.** A record whose `creatorId` is not a
  fixture user (such as `"u1"`) crashed `<Avatar>` with "Functions are not valid
  as a React child" on the first runs. `u-ana` and `u-dax` render "ana (ops)" and
  "D dax".
- **On `/chat/`, do not `reload` after a route change.** The cloud fixture
  rewrites the location to a path (`/chat/room/ops?…`, `/chat/projects/s1?…`).
  A reload then asks the dev server for that path and lands outside the fixture
  (once on `/chart/`). Open the fixture URL again instead.

## Verification record

**Last verified:** 2026-12-29 (nightly maintenance). **Product commit:** `d311d7da` (GitLab origin/main; rooms-client 0.131.0, built from its release commit; seven commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-28 apart from random values, dates, timing and the changes this guide now describes. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261229/r1/`.

**Previous record:** 2026-12-28 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-27 apart from random values, dates and timing. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261228/r1/`.

**Previous record:** 2026-12-27 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** New on both hosts: refused ticket, label and Projects changes, and **Tickets** on the dock (`n1227d-*`, `n1227k-tickets-dock`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-26 apart from random values, dates and timing. **Limitations:** the new steps ran on recorded stubs, not a store or daemon. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261227/r1/`.

**Previous record:** 2026-12-26 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** New on `/rooms/`: a ticket's older activity (`n1226-ticket-older-activity`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-25 apart from random values, dates and timing. **Limitations:** the new steps ran on recorded stubs, not a store or daemon. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261226/r1/`.

**Previous record:** 2026-12-25 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; three commits past `3e0ac28e`). **Scope:** New on both hosts: deleting a ticket (`n1225-ticket-delete`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-24 apart from random values, timing and the differences named in the README pass note. **Limitations:** the new steps ran on recorded stubs, not a store or daemon. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261225/r1/`.

**Previous record:** 2026-12-24 (nightly maintenance). **Product commit:** `3e0ac28e` (GitLab origin/main; rooms-client 0.127.0; one Helm commit past `24f28b9b`). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195, run-owned lanes), because the Aside CLI could not connect to its local daemon: 835 block runs, every block of this guide included. Against 2026-12-23 no step failed; the nine readings that differed are random stand-in values, sampled panel-exit frames and other timings. Two blocks that first misread while three streams ran together matched when re-run alone. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261224/r1/`.

**Previous record:** 2026-12-23 (nightly maintenance). **Product commit:** `24f28b9b` (GitLab origin/main; rooms-client 0.127.0; 11 commits past `6abe757d`). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 to 18193, `/chat/` 18194 and 18195, openscape 18196, run-owned lanes), because the Aside CLI could not reach its local daemon: 786 block runs, every block of this guide included. Against 2026-12-21 and 2026-12-22 no step failed for a product reason; blocks whose readings differed under load, or that the Chat Wrapped banner covered, matched when re-run alone without the banner, or differed only in random ids, sampled exit frames and timings. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261223/r1/`.

**Previous record:** 2026-12-21 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-20 pass). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes), because `aside guide` reported a newer CLI, which only the operator updates: 732 block runs, every block of this guide included. Against 2026-12-20 no step failed for a product reason; blocks whose readings differed under load matched when re-run alone. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261221/r1/`.

**Previous record:** 2026-12-20 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-19 pass). **Scope:** The channel panel recipe now presses **Discard** on the **Discard this ticket?** confirm that a dirty **Cancel** opens; re-driven on `/rooms/` (`projects__projects-panel`), where it had failed every agent-browser night. **Limitations:** unchanged from the previous record. Also the full scripted re-drive on agent-browser (720 block runs, every block of this guide included); against 2026-12-19 no step failed for a product reason. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261220/r1/`.

**Previous record:** 2026-12-19 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-18 pass). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes), because Aside could not inspect its windows all night: 706 block runs, every block of this guide included. Blocks whose page did not boot under load were re-run alone. Against 2026-12-18 and 2026-12-17 no step newly failed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261219/r1/`.

**Previous record:** 2026-12-18 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-17 pass). **Scope:** New (both hosts unless the section says otherwise): the open `@` list repainting after a role change. The full scripted re-drive, driven in Aside for the first time (`aside repl` through the step translator `vomc-tools/aside/aside-run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes, storage cleared per block). Every block ran, including those of this guide; the 13 blocks that need a network route or a file upload ran on agent-browser. Against 2026-12-17 no step newly failed. **Limitations:** the new proofs use stub sessions, mounted components and recorded calls, so they cover what the app shows and calls, not the wire. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261218/r1/`.

**Previous record:** 2026-12-17 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; one commit past `3d43e5a7`, which adds `/compact`). **Scope:** New: the **Needs you** strip and the calls behind the ticket page, filters, Board, bulk bar and new-ticket form. Corrected after a check of the guide against source: the Board's filter bar, file tile names, the private-channel source chip, the pending line that needs no click, and the phone's comment placeholder. Also the full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186, `/chat/` 18187, openscape 18188, run-owned lanes): all 546 block runs finished, including every block that belongs to this guide, with no new failing step against 2026-12-16. **Limitations:** the new proofs use stub sessions, stores and fetch answers, so they cover what the app shows and sends, not the wire. The others are unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261217/r1/`.

**Previous record:** 2026-12-16 (nightly maintenance). **Product commit:** `3d43e5a7` (GitLab origin/main; rooms-client 0.127.0; one commit past `fc7e2301`, a Docker base-image digest with no source change). **Scope:** The phone source chip is corrected from source, and the **Switch on/off Projects?** confirms were driven on `/rooms/`. Also the full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186, `/chat/` 18187, openscape 18188, run-owned lanes): all 459 block runs finished, including every block of this guide, and matched the 2026-12-15 logs step by step apart from last night's load failures, random stand-in values and sampled panel states. **Limitations:** Unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261216/r1/`.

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

**Previous record:** 2026-11-30 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; no commits past the 2026-11-29 pass). **Scope:** new tonight: the comment box's `@` list (`/rooms/`), and on `/chat/` the marker links, the whole-server Assignee picks, the source chip and the board drag. Then the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-29 logs at the same tree: apart from timing samples and date drift, no step that passed then fails now. **Limitations:** the new sections rest on shim seeds and init-script stubs, never a store or daemon round trip; otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261130/r1/`.

**Previous record:** 2026-11-29 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; no commits past the 2026-11-28 pass). **Scope:** new tonight on `/rooms/`: old to-do marker links, whole-server people picks in **Assignee**, the ticket source chip, the no-upload refusal for an agent, and dragging a card across board columns. Then the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-28 logs at the same tree: apart from timing samples, date drift and last night's fixed steps, every step gave the same result. **Limitations:** the new sections rest on shim seeds and init-script stubs, never a store or daemon round trip; otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261129/r1/`.

**Previous record:** 2026-11-28 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; 12 commits past `5acbd605`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, with the `notesForRoom` init script on every session. Every step was compared mechanically with the 2026-11-27 logs at `5acbd605`; apart from timing, dates and the blocks that crashed then on the `notesForRoom` fixture bug, every step gave the same result, so no regression came from the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261128/r1/`.

**Previous record:** 2026-11-27 (nightly maintenance). **Product commit:** `5acbd605` (GitLab origin/main; rooms-client 0.125.0; 27 commits past `0f3fd22c`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, with a `notesForRoom` init script on every session (see alerts.md, Gotchas). Every block a judge flagged was re-run alone on this tree and on a baseline worktree at `0f3fd22c` (18189/18190); the results matched, so no regression came from the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261127/r1/`.

**Previous record:** 2026-11-26 (nightly maintenance). **Product commit:** `0f3fd22c` (GitLab origin/main; rooms-client 0.125.0; 7 commits past `557ee9ed`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time; two read-only judges compared every result with its expectation and each flagged block was re-run alone. The ticket drop zones were re-driven alone with a 400 ms wait: both `[data-drop]` zones show. This guide's source did not change in the delta. **Limitations:** the panel's ticket-page click is still blocked by the modal backdrop in the step (carried). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261126/r1/`.

**Previous record:** 2026-11-25 (nightly maintenance). **Product commit:** `557ee9ed` (GitLab origin/main; rooms-client 0.125.0; 11 commits past `9c697d6e`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time; every failing step was re-run alone and compared with this guide. This guide's source did not change in the delta. **Limitations:** the ticket-open step was covered by a dialog backdrop and `ticketMuted=1` is a dead seed (carried); the ticket page was not re-opened tonight. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261125/r1/`.

**Previous record:** 2026-11-24 (nightly maintenance). **Product commit:** `9c697d6e` (GitLab origin/main; rooms-client 0.125.0; 22 commits past `4b6f42b4`). **Scope:** `/rooms/` (18186) with the Projects stub and the shim: the ticket comment box chipping `@Devops` and `@traders` and not `@mod`; **Cancel** on a typed new ticket → **Discard this ticket?**, **Keep editing**, **Discard**; the pasted upload tile; the core-path re-drive. **Limitations:** the saved links behind the stubbed `todos.comment`, and the ticket role recount after an assignment, were not driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261124/r1/`.

**Previous record:** 2026-11-22 (nightly maintenance). **Product commit:** `4b6f42b4` (GitLab origin/main; rooms-client 0.124.0; one commit past `84e88e56`). **Scope:** `/rooms/` (18186) with the Projects stub and the shim: the table (3 rows), **Board** with its four columns and the card menu, the eight-button bulk bar, the ticket page; three file tiles, a remove with **Undo**, a description task tick, the ticket chip, the comment's **Edit**, a role pick in the comment box, a pasted upload tile, the two drop zones, ten files hiding the ticket attach button, the archived home chip, the loading frame; the channel panel, its **New ticket** form and a ticket opened in the panel; the Server Settings switch refusing with its pending count. New: the mute banner and reasons through the shim, and the typed-username chip in the comment box. `/chat/` (18187): the page at `/chat/projects/s1` with 3 rows. **Limitations:** every write stops at the stub; the saved link for a typed username is behind it. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261122/r1/`.

**Previous record:** 2026-11-15 (nightly maintenance). **Product commit:** `96644a29` (GitLab origin/main; rooms-client 0.118.0; 8 commits past `62fcc01a`). **Scope:** `/rooms/` (18175) and `/chat/` (18176), people stub: with the Projects stub `?panel=todos` renders **Tickets in #ops** with **New ticket in #ops**, and a message offers **Make a ticket from this message** on the toolbar and in **More**; without the stub `panel=todos` opens nothing and no promote shows. **Limitations:** no ticket write; the ticket page, files and editors were not re-driven (the 2026-11-13 record stands). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261115/r1/` (frames 09, 10, 15, 16).

**Previous record:** 2026-11-13 (nightly maintenance). **Product commit:** `504b08d5` (GitLab origin/main; rooms-client 0.117.0; 32 commits past `eae9681d`). **Scope:** people stub, the extended Projects stub above and the session-capture shim, on `/rooms/` (18170) and `/chat/` (18171). Both hosts: tiles **Open mosaic-1.svg** / **Play clip.mov** / **Preparing file-3.txt**, description ticks (`saveDescription` called), the pill "Ticket !2, In progress, dax", the comment `!` list, a page paste reaching `setFields({addAttachmentKeys})` and, in the final re-drive with the published stubs, × remove with the **Undo** toast and a held **Uploading** tile, the channel-panel ticket **Ticket !1** (Back, Escape) and the Server Settings **Projects** switch (on, pending line, held read). `/rooms/` only: keyboard image open, paste → **Upload failed**, the drag veils, a drop and a paste into the comment, a files-only comment, a comment's **Edit** with tiles and the `!` list, `@` roles, the comment box's Vim, the loading frame, the required TITLE mark, and a sent card opening in the panel (shim `showRightPanel`). **Limitations:** no write reaches a store; paste and drop are synthetic; the description editor's lists, the Settings confirmations and Needs you were not driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261113/r1/` (frames 01-12, 26-32, 40).

**Previous record:** 2026-11-10 (scheduled maintenance). **Product commit:** `eae9681d` (GitLab origin/main, rooms-client 0.115.0). **Scope:** the muted ticket (`ticketFiles=2&ticketMuted=1#/todo/s1/1`) on `/rooms/` (18141) and `/chat/` (18142), probed with `[aria-disabled=true][aria-describedby]`: twelve controls on each host (the title, **Status**, **Assignee**, **Add a label**, **Priority**, **Set due date**, **Add description**, **Attach a file to the ticket**, the **Comment** box, **Attach a file**, **Mention someone** and the **Comment** button), every one focusable, none `disabled`, each described by "You're muted in this server until Jan 1, 8:00 AM.". **Limitations:** no write was attempted. Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261110/r1/` (frames 20-21).

**Previous record:** 2026-11-10 (nightly). **Product commit:** `eae9681d` (GitLab origin/main, rooms-client 0.115.0). **Scope:** with the people stub and the extended Projects stub, on `/rooms/` (18186) and `/chat/` (18187): the ticket page for `!1` (title, side-column note, file cards); with `ticketFiles=2`, **Attach a file to the ticket** and the comment paperclip; with `ticketFiles=10`, ten cards and no ticket Attach; with `ticketMuted=1`, the banner "You're muted in this server until Jan 1, 8:00 AM. You can read tickets but can't change them.", both attach buttons `aria-disabled="true"` with the mute sentence, and **Comment** read-only; the Home channel row as `#ops`, **Deleted channel** (both hosts), **Private channel** and `#ops (archived)` (`/rooms/`). On `/rooms/`, the table's CHANNEL column reads `#ops` in all three rows. **Limitations:** no upload, signing, comment or field write; Needs you and the per-column board split are unproved, as before. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261110/r1/`.

**Previous record:** 2026-11-09 (scheduled maintenance). **Product commit:** `16da8ecf` (GitLab origin/main; one CI-only commit past `82390825`). **Scope:** with the people and Projects stubs, on `/rooms/` (18141): **Projects** with "1 open · 1 in progress", the 11-column Table and 3 rows, **Board** with the regions Open, Assigned, In progress and Done, **More actions for !1** → **Move to…**, **Select Ship digest** → **Bulk actions** (8 controls), **!1 Fix alert dedupe** → `#/todo/s1/1`, `panel=todos` → **Tickets in #ops**, and **New ticket in #ops** → the form (with **Create** enabled after a title, then **Cancel**). On `/chat/` (18142): the Table and **Tickets in #ops**. **Limitations:** the ticket page fails to load (no ticket controller stub); no write, filter, move or Needs you item was exercised; the per-column board split is a stub artefact. Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261109/r1/` (`01`–`10`).
