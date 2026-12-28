# Combined channels

A server can show two to five channels as one row. The reader sees one name in
the sidebar, one page with a tab per channel, and one tape that merges them.
The channels stay separate underneath: members, history and links do not move.

## Sub-features

- **One sidebar row** for the group (`Sidebar.tsx:3641-3663`), named like
  "combined channel announcements, 2 parts, 3 unread". Unread and mentions are
  the sum of the parts. A click opens **All**.
- **Tabs** (`CombinedChannelView.tsx:751-900`): **All**, then one per part.
  A restricted part reads "Office, restricted". A part with news you have not
  seen adds ", unread". The mouse opens a tab on press. On the keyboard the
  arrows only move focus; Enter opens.
- **All** merges the parts in time order (`lib/combined-tape.ts:122`). Each part
  keeps its own unread line, "New messages in <part>".
- **The "To:" control** (`CombinedChannelView.tsx:913-1010`). On **All** it is a
  menu of parts with people counts. On a part's tab it is fixed text.
- **Drafts**: **All** shares the draft of the part it writes to. Other parts
  keep their own.
- **A part you cannot post in** says "You can't post in Office here. Your text
  stays with it. Pick another part to post there."
- **Each tab keeps its place** in the tape (`lib/kept-tape.ts`).
- **A part still loading** shows its own loading list, and **All** says
  "Couldn't load Office. Retry" when one part fails.
- **Parts with topics** get the Chat and Topics switch, a topic list with no
  message box, and **Follow** on an open topic.
- **Phone**: the tabs take their own row under the name.
- **Combine with...** and **Split...** in the row's menu, for people who may
  manage the server (`CombineChannelsDialog.tsx`, `Sidebar.tsx:5970`).

## How to get to it (user POV)

Click a row that stands for several channels. Read everything under **All**, or
press a tab to read one channel. Pick who the message goes to with **To:**.

To make one, right-click a channel, choose **Combine with...**, pick a second
channel and press **Combine**. **Split...** in the same menu undoes it.

## Driving it with control-om-chat

`/rooms/` has a scene (`tools/visual/combined-scene.ts`):

```bash
control-om-chat doctor
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=room&message=cozy&alerts=quiet&combined=plain&rows=30')"
agent-browser eval '(()=>{__combined.open();return 1})()'
#   [data-channel-group] is the sidebar row; .combined-tabs [role=tab] are the tabs
#   .combined-target-face reads "To: Everyone · 5"; .combined-target-fixed is the plain text on a part tab
```

`combined=topics` seeds parts with topics. `__combined.say(part, text)` posts
into a part. The scenes need the session-capture shim for the steps below.

- **Unread**: stub `__om.streamUnreadFor = (r) => r === "announcements-office" ? 3 : 0`
  and bump the version. Editing the sidebar snapshot's `unread` does nothing,
  because the count is read through `roomNavigationUnread`.
- **Menu**: grant `__om.effectiveRoomActionsFor = () => new Set(["manage-room"])`
  and add `channels=categories`. The menu then reads Edit Channel, Split...,
  Move to..., Mark As Read (only with unread), Notification Settings. **Edit
  Channel** and **Notification Settings** open a flyout with one row per part.
- **Combine dialog**: also set `__om.channelGroupsSupported = () => true`. Both
  buttons stay off until a second channel is picked. The name fills itself in.
  Channels in an alert category, and channels already in a group, are not offered.
- **Without the right**: the menu keeps only Edit Channel and Notification
  Settings.

On `/chat/` there is no scene. A stubbed `channelGroupFor` over **ops** and
**signals** shows the tabs, the merged tape and "To: Ops · 5"
(`n1229-chat-combined-seed`).

Recipes: `run-artifacts/vomc-tools/steps-n1229a.txt`.

## Gotchas

- **Known gap: a move can stop halfway.** **Move to...** on a combined row
  writes one channel after another. When the second write is refused, the first
  channel has already moved and nothing puts it back. The row's parts then sit
  in different categories. Driven with a scripted refusal on 2026-12-29
  (`n1229f-combined-partial-move`).
- `/chat/` draws a combined page for every ordinary room unless the fixture's
  `channelGroupFor` is stubbed. See the README, "Stub the channel kinds first".
- The fixture's `setChannelGroups` is a stub. A refusal there proves the dialog
  and the toast, not the server's own rule.
- A reload that returns to **All** is not proved. The scene's `openRoom` never
  records which tab was open.

### Verification record

**Last verified:** 2026-12-29 (nightly maintenance, first pass). **Product commit:** `d311d7da` (GitLab origin/main; rooms-client 0.131.0, built from its release commit). **Scope:** `/rooms/`: tabs by mouse and keyboard, the target menu, drafts, the blocked reply, a failed and a loading part, kept place and arrivals, unread on the tab and the row, the combine dialog and its refusal, the menu, Split and its refusal, the menu without the right, topics and the 390 px layout (`n1229-combined-*`, `n1229-combine-dialog`, `n1229h`). `/chat/`: the page over a stubbed group. **Limitations:** no store wrote a group; the return to **All** after a reload is not proved. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261229/r1/`.
