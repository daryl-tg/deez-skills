# Channel and topic navigation

Moving between a server's channels, and between a channel and one of its
topics. The most-driven surface in the app and the cheapest one to prove.

## Sub-features

- Channel list in the sidebar, grouped by section (`DESK`), with unread and
  mention counts on each row.
- Expanding and collapsing a channel's topic rows ("Hide this channel's
  topics"); the "6 open topics" count beside it is a `title` only, no longer a
  control (see Gotchas).
- Opening a topic from the rail, and the **Find a topic · N** row that closes the
  channel's block and opens its topic list. Since `4ed7d8e1` the rail shows only
  topics that need you (a mention, or unread in a topic you follow) and the open
  one, five at most (`lib/sidebar-sections.ts:189-259`).
- **Rows that keep their place**, **Unsorted**, and the **Quiet topics** list
  (`4ed7d8e1`): see "The sidebar since the conversation-only list".
- **One row for several channels**: see [combined-channels.md](combined-channels.md).
- The topic view's breadcrumb and its **Back to #channel** return.
- **Channel topic in the header** (`6945438c`, `f68da712`, `9f5d15d9`): under
  the channel's name, every channel's header shows its topic, the description
  set in Channel Settings → Overview, as one ellipsized button
  (`ChannelHeaderTopic`, `ChatPane.tsx:491`; mounted at `:1123` for a `ChatPane`
  channel and at `TopicListView.tsx:537` for a topic channel's list header, not
  inside an open topic). It has no label; its name is "Channel topic: <text>".
  Pressing it opens a dialog named **Channel Topic** with the channel
  (`#ops`) and the full text, closed by **Close channel topic** or Escape. An
  empty or blank topic draws nothing. The text comes from `session.channelTopic`
  (`lib/session.ts:26803`): the landed directory listing's description wins,
  else the room's cached topic. See "Channel topic in the header" below.
- **The Resolved view in the topic list** (`e7422b94`, `f8c77a62`), on the page
  form only (a phone, or a centre under 680 px). A desktop window now draws the
  topic column instead: [topic-work.md](topic-work.md). On the page form the topic
  list's **Filter topics** group has **All**, **Unread**, **Following** and
  **Resolved** (`data-topic-view-filter`, `TopicListView.tsx:1855-1880`).
  **Resolved** lists only closed topics as shelf rows, month-grouped under the
  Recent sort, with one date column, **Reopen** for whoever may resolve the
  topic, and **Load more** when the room's list was cut short. See "The
  Resolved view and Load more".
- The composer retargeting to whatever is open.
- **Mark As Unread** on a channel or topic row (`503a0a4f`), the inverse of
  Mark As Read: the row turns unread again from the newest message in its own
  lane, skipping your own trailing posts. It is offered only on a row that is
  fully read (no unread, no mention) and has a message, and never on a DM
  (`packages/chat-ui/src/lib/mark-latest-unread.ts`). Since `98e10d09` the two
  verbs exclude each other: **Mark As Read** shows only while the row paints
  unread, an empty lane offers neither, and a category header offers **Mark
  As Read** only while one of its channels is unread (`readVerbsOffered`,
  `lib/mark-latest-unread.ts:81`). The channel header ⋯ follows the same rule
  with **Mark as read** / **Mark as unread** (`ChannelHeaderMenus.tsx:134-148`).
- **Move to...** on a channel row (`557ee9ed`): one row with a flyout,
  **Category** › (every category plus **No category**, the current one
  ticked), **Move up** and **Move down**. A move that cannot apply is left out,
  not greyed. It needs `manage-room` on that room. See "Move to..., Mute
  Category and Copy topic link" below.
- **Mute Category** on a category header (`ab3dfb08`, `db9eeed5`): the five
  timed mutes, then **Unmute Category**; the muted header stays dim.
- **Notification Settings** on a category header (`c145ff65`): the category's
  own level, **Use server default** / **All messages** / **Only @mentions** /
  **Silent**. Channels in the category that are left on **Use category
  default** follow it. See "Category Notification Settings, and Create Topic
  opens the new topic" below.
- **Copy topic link** in the channel ⋯ while a topic is open (`dedddfb3`).
- **Pick a whole role in Create Topic** (`fc7e2301`): the people picker lists
  the server's roles above the channel's members, and a role pick adds its
  holders. See "Create Topic: pick a whole role beside people" below.
- The right panel **slides out** on close instead of vanishing (`4453a6b9`):
  see "Right panel slide-out" below.
- **Mark to revisit** on a channel or topic row (`c2933994`): a personal flag,
  separate from read state, that adds the row to a **Revisit** list behind a
  sidebar toggle. It is stored in `om.chat.revisit`, with at most 50 flags
  (`packages/chat-ui/src/lib/revisit.ts`). See Mark to revisit and the Revisit
  list below.
- **Add to Desk** / **Remove from Desk** on a channel row (back since
  `ef0b1869`), stored in `om.chat.desk`.
- **Categories** (since `8c286fa9`, `12f1ea24`): stored order, drag or
  **Move to...** › **Move up** / **Move down** (a move that cannot apply is
  left out, and a lone category has no **Move to...** row), and **Mark as
  alert category**, including from **Create Category**. A marked category
  leaves the list. These need manage-server rights. See Categories: order, move and
  alert mark below.
- **Focus** nests every topic that needs you under its channel (`235ed08e`).
- Reopening a chat whose new messages land late brings the earliest new one
  into view (`5d56fa9f`).
- The channel header, which is **three** separate mechanisms, not one list:
  - a `tablist` named "Channel view" holding **Chat** and **Topics**
    (`[data-topic-view="chat"]` and `[data-topic-view="topics"]`,
    `TopicListView.tsx:548-564`). It renders only in a channel whose topics
    policy is `allowed`, so `?policy=off` shows no tabs. The Topics tab
    carries the open-topic count in its accessible name when the count is
    positive (for example, **Topics 6** in the seeded room);
  - an Inbox `button`, whose name also carries its count
    (`Inbox: 9 unread`);
  - the search cluster — `Open search in #ops`, a `combobox` named
    `Search #ops`, and `Open search panel`
    ([search-and-filters.md](search-and-filters.md)).
  No to-do item is left anywhere in the header: `83b02ee4` retired the
  channel menu's **Show to-dos** / **Hide to-dos** quick toggle with the rest
  of the legacy board (driven 2026-11-15 on both hosts: 13 items, Join voice
  through Copy channel link, none of them a to-do).
  **Pins and bookmarks are no longer menu items**: `#740` gave them rail doors
  and dropped them from here. Menu contents depend on session capabilities and
  state; compact mode adds **Topic inbox** and compact actions, so the menu has
  no fixed item count (the do-verbs at `ChannelHeaderMenus.tsx:377-439`,
  the `More channel actions` trigger at `:445-446`). **Notification
  settings** has its own submenu (`ChannelHeaderMenus.tsx:165`). **Clean up
  topics** is not in this menu. It is in the server menu
  (`packages/chat-ui/src/components/ServerMenu.tsx:168-172`), on daemon builds
  outside away mode only: the `/rooms/` fixture has it and `/chat/` does not.
  See [topic-cleanup.md](topic-cleanup.md).
- The right-panel **dock**, which is no longer in the header at all. `#694`
  moved it out to its own `nav` named **"Panel functions"**
  (`packages/chat-ui/src/components/RightPanels.tsx:276`): a collapse/expand toggle plus one
  button per panel. In the seeded fixture room that is **four** — Library,
  Bookmarks, Members, Pins — carrying `data-slot-tab` values `library`,
  `bookmarks`, `members`, `pins`. The dock filters
  `["todos","library","bookmarks","members","pins","alerts"]` (`RightPanels.tsx:260`)
  against what `rightSlotTabsFor` offers; `alerts` is admitted now, but the
  fixture offers none, so four is still the count here. **To-dos can never appear here**, and not because this room lacks
  one: the personal doors come from `session.rightRailTabs?.(room)`
  (`ChannelToolbar.tsx:229`), which the fixture never stubs, so it resolves
  through the `INERT` proxy — and `INERT[Symbol.iterator]` is an empty
  generator (`shell-fixture.tsx:3235`, the iterator at `:3237-3238`), so
  spreading it yields nothing for every room. Four is the ceiling in this lane, not a seeding accident.
  `"Show or hide side panel"` no longer exists anywhere in `src/`, and the old
  in-panel `tablist` is not merely hidden: every live render site passes
  `showSlotTabs={false}`, so it is dead on every route.
- The **topics primer** on a channel's topic list (`TopicPrimer`,
  `TopicListView.tsx:308`; `div.topic-primer[data-topic-primer]`): "Topics keep
  a long conversation in its own lane, so the channel stays readable. Start one
  below, or from any message with **Turn into topic**." with **New topic** and
  **Dismiss the topics explainer**. Dismissing writes `topicsPrimerSeen` and
  survives reload. Since `cb3e5274` a one-line banner sits on a 28 px row
  (`--topic-primer-row`) with even 12 px padding, and the icon and the dismiss
  glyph both sit 12 px from the edges; on a phone the dismiss hit box is 44 px.
- The desktop rail lives in a `complementary` landmark named **Workspace
  navigation** holding the `nav` **Workspaces, agents and people**, which no
  longer carries `role="toolbar"` (`Shell.tsx:3833`, `:3843`; `01bf4481`). Locate the rail
  by those names, not by a toolbar role.
- Message deep links (`#/room/<name>/msg/<seq>`) jump to and flash the message; the **New topic** draft pane (`TopicDraftPane.tsx`, `panel=topic-draft`).
- **DM message links** (`463424a8`, `fb5535fe`): `#/dms/<conversationId>/msg/<messageId>` on `/rooms/` and `/chat/dms/<conversationId>/msg/<messageId>` on `/chat/` open the viewer's own DM and land on the message (`followDmMessageLink`, `lib/dm-message-link.ts`; `lib/open-dm-message-link.ts`). A 1:1 opens by username, a group by its conversation id. A viewer who is not in it gets one toast, "You can't open this message", and stays put. Following a link lands once; an older navigation it overtook no longer re-applies the address. The link is copied from the DM message menu; see [message-actions.md](message-actions.md).
- **Topic handoff banner** ("This conversation continues in …", **Dismiss** persisted) and the **Alt+Up / Alt+Down** channel chords.
- **Add People to a private topic** (`TopicAddPeoplePopover.tsx`, mounted at `Shell.tsx:4686`): a popover named **Add people to <topic>** with a channel search and one **Add** row per channel member not already in the topic.
- **Channel peek empty, unread and failed states** (`ChannelPeekPopover.tsx`): "No preview available." with an **Open # <channel>** door, "Nothing to preview here yet." with no door (`:161-171`), an unread door "4 unread · open # <channel>" (`:90-94`), and "Couldn't load this preview." with the door (`:134-140`).
- **Focus is clear**: with Focus on and nothing needing you, the tree is replaced by "Focus is clear", "N channels, nothing needs you" and **Show all** (`Sidebar.tsx:1291-1305`), which turns Focus off (`:5338-5340`).
- **A topic card's newest message from the topic list**: a topic whose rows the loaded window never held still previews its newest message and age from the list's `lastEntry` (`TopicListView.tsx:1058-1061`, `TopicActivityCard.tsx:116-117`).
- **The OP chip** on the topic creator's own rows in the topic (`OpChip`, `MessageRow.tsx:606-616`), set only when the topic carries `createdByUserId` (`TopicListView.tsx:3228-3230`).
- **A topic's older messages take every message action** (`57781089`). A busy channel's window holds only its newest rows, so a topic view's older rows come from the topic's lane; since this commit the per-message actions find them there, and Up in an empty composer inside a topic picks your newest message in that topic. Recipe and limits: [message-editing.md](message-editing.md), "Editing a topic's older message".

## How to get to it (user POV)

You are in `#ops`. The sidebar lists your channels; under each one sit its live
topics with unread badges. You click a topic — the pane switches to that
topic's conversation, a breadcrumb appears at the top, and the message box now
says it will post into the topic rather than the channel. You click **Back to
#ops** and you are back where you started, composer included.

Hovering a channel row previews it; a quiet channel says so, and a failed
preview still offers **Open # <channel>**. With Focus on and nothing waiting,
the sidebar says **Focus is clear** and offers **Show all**. In a topic, the
person who started it wears a small **OP** chip on their messages.

## Driving it with control-om-chat

```bash
cd /Users/dboon/gitlab/openmarket-chat
export OM_CHAT_LANE_PORT=<your assigned 18097-18197 port>
control-om-chat up
export AGENT_BROWSER_SESSION=verify-nav
agent-browser set viewport 1440 900
agent-browser open "$(control-om-chat url \
  'tools/visual/shell-fixture.html?view=room&alerts=quiet')"
```

Routes:

| Route | State |
|---|---|
| `shell-fixture.html?view=room&alerts=quiet` | `#ops` with six open topics in the rail |
| `shell-fixture.html?view=topics` | The channel's topic **list** surface |
| `shell-fixture.html?view=topic&topic=cpi-print-aug` | One topic's own chat, entered directly |
| `shell-fixture.html?view=room&channels=many` | Long channel list — sidebar overflow and scroll |
| `shell-fixture.html?view=room&bulk=120` | A loaded tape, for scroll and virtualisation work |
| `shell-fixture.html?view=room&topics=on&peek=cpi-print-aug` (`/chat/`), plus `#/room/ops/topic/cpi-print-aug` on `/rooms/` | Topic peek beside the stream — see Gotchas for why `/rooms/` needs the hash |

Handles that resolve today:

```bash
agent-browser find role treeitem click --name "CPI print — Aug, 2 mentions, 3 unread"
agent-browser find role treeitem click --name "channel ops, 4 unread, 5 unread in topics"
agent-browser find role treeitem click --name "Find a topic, 6 open"
agent-browser find role button   click --name "Back to #ops"
agent-browser find role button   click --name "Hide this channel's topics"
agent-browser find role button   click --name "More channel actions"   # 14 items in #ops since 7e3f0cde (Media and files), no to-dos

# The right-panel dock. This name flips with state — see Gotchas. The dock's
# collapse toggle is NOT driveable here; do not reach for "Expand panel".
agent-browser find role button   click --name "Members"
```

Three independent observations, all cheap:

```bash
agent-browser get url                                   # #/room/ops -> #/room/ops/topic/cpi-print-aug
agent-browser snapshot -c | grep -i heading             # "#ops" -> "Back to #ops Topic CPI print — Aug, followed"
agent-browser snapshot -c | grep -i textbox             # "Message #ops" -> "Message in CPI print — Aug"
```

The composer's accessible name is the side effect worth capturing: it proves
the navigation retargeted the *write* path, not only the read pane.

### Message deep link and New topic pane (added 2026-10-27)

- **Deep link:** load `shell-fixture.html?alerts=quiet#/room/ops/msg/105` with the hash present **at load**; the fixture only seeds a hash when it is empty (`shell-fixture.tsx:3105`). Afterwards `document.documentElement.dataset.messageJump` is `"105"` and the hash is rewritten to `#/room/ops`. On `/chat/`, `messageJump` was also `"105"` but the hash came back empty. An unknown seq should toast "Message link: that message is gone" (`src/lib/routing.ts:691-693`); that was not driven. Push-tap delivery needs the daemon-served rig.
- **DM message link (added 2026-12-02):** neither fixture spells out `jumpToDmMessage`, so stub it through the shim first: `__om.jumpToDmMessage = async (u, m, t, c) => { window.__jump = [u, m, c ?? null]; return true }`. On `/rooms/` set `location.hash = "#/dms/c1/msg/m1"`: the stub is called once with `["ana","m1",null]` (every fixture 1:1 shares conversation id `c1`, so the first 1:1 wins). `#/dms/g1/msg/g1-link-one` calls it with `["g1","g1-link-one","g1"]` (groups `g1`/`g2` are `/rooms/` only). On `/chat/` push `/chat/dms/c1/msg/m1` and dispatch `popstate`: one call, `["ana","m1",null]`. The refusal toast needs a network stub for the inbox, directory and requests, so it is unit-tested only (`packages/chat-ui/test/dm/message-link.test.ts`). A DM message whose text holds `https://openmarket.xyz/chat/dms/c1/msg/m1` draws a `.msg-cite` pill reading "↩ Direct message" with `data-dm-message="c1/m1"` (both hosts; seed `__om.dms.get("ana").messages = [...old, row]` as a NEW array, then bump `version`: a `push` draws nothing). Pressing the pill goes through the same `followDmMessageLink`; it was not pressed.
- **New topic pane:** `shell-fixture.html?view=room&alerts=quiet&panel=topic-draft` mounts an aside named **New topic**. Creating the topic was not driven.
  Since `09833498` and `c18cfa37` the intro a new topic posts from a message ("From … · om://msg/…" plus the quote) is defanged: user and role links become bare names, links in code stay as they are, and a copied provenance is read for links too (`lib/topic-create.ts`, `lib/mention-defang.ts`). The fixture's `submitTopicDraft` is inert, so this is unit-only (`packages/chat-ui/test/topic/draft-submit.test.ts`); live verification pending.

Verified 2026-10-27 at `6c15b0fb` (maintenance pass, fixture lane). Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261027/r1/` (frame 25).

### Channel topic in the header (added 2026-12-02)

No fixture seeds a topic, and neither spells out `channelTopic`, so its inert
stand-in answers truthy and both hosts draw an empty
`[data-channel-header-topic]` button (aria-label "Channel topic: ") on an
unseeded channel. That empty button is a fixture artifact: the real session
returns a string or `null`. Seed through the session-capture shim:

```bash
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?policy=off&alerts=quiet')"
agent-browser eval '(()=>{const o=window.__om;o.channelTopic=id=>id==="ops"?"Page on-call first. Related alerts go to #infra-warning.":null;o.version=Number(o.version)+1;o.closeConfirm();return 1})()'
#   [data-channel-header-topic]: the text, aria-label "Channel topic: Page on-call first…",
#   text-overflow: ellipsis on one line for a 357-character topic
#   click it: a dialog named "Channel Topic", [data-channel-topic-dialog] reads "#ops" then the full text
#   "Close channel topic" closes it; a new channelTopic + version bump repaints the line
#   channelTopic = () => null: the button is gone
```

With `channelTopic` set to `undefined`, `__om.rooms.get("ops").topic` is the
fallback: "From room state." draws, and a blank `"   "` draws nothing. The
same seed on `?view=room&alerts=quiet` puts the line in `TopicListView`'s
header beside the topic tabs. Driven 2026-12-02 on both hosts (step blocks
`n1202-topic-*`). The listing-landed path and a `ROOM_UPDATED` repaint need a
real directory and relay; they are unit-tested in
`packages/chat-ui/test/channel/header-topic.test.tsx`. The **Channel Topic**
box in Channel Settings → Overview has `maxLength` 1000 on both hosts
(`settings-fixture.html?host=channel&page=overview&perms=owner`); saving it was
not driven.

### Topic inbox panel and Resolve (added 2026-10-28)

- **Topic inbox:** `shell-fixture.html?view=room&topics=on&panel=inbox&alerts=quiet` mounts an `aside` named **Inbox** with `data-right-panel="inbox"` (`TopicInbox.tsx:376`, mounted from the `rightPanel === "inbox"` branch at `RightPanels.tsx:451`). It reads "Inbox 9", with a `#OPS` group, a stream row (4), **ETF flows, week of the 28th** (2) and **CPI print — Aug** (3). Its buttons are **Close inbox**, **Mark #ops read**, **Topic <name>, followed** and **Mark <name> read**, and its footer hints `⌘⇧U inbox`, `⌥⇧↓ next unread` and `Esc close`. `?inbox=open` only sets `session.inboxOpen` (`shell-fixture.tsx:3828-3830`), and the fixture's `toggleInbox` flips only that flag (`:4154`). So neither `?inbox=open` nor the **Inbox: 9 unread** button opens the panel here: use `panel=inbox`. `TopicCatchUp` is only the keyboard host for those chords and renders nothing. Driven on `/rooms/` and `/chat/`. The mark-read effects are fixture no-ops.
- **Resolve a topic:** open a topic row's menu as described in Gotchas (Mark As Unread), then choose **Resolve <topic> (closes the conversation; the history stays)** (`TopicPill.tsx:150-153`). It opens a `dialog` named **Resolve <topic>**, for example **Resolve Funding flipped negative on Hyperliquid**. The dialog has an optional "What settled it?" note and **Resolve Topic** (`TopicResolvePopover.tsx:102-103`). The fixture implements `openTopicResolvePrompt` (`shell-fixture.tsx:4301`). **Resolve Topic** was pressed on 2026-10-31: the dialog closes with no toast and no row change, because the fixture's resolve is local. Driven on `/rooms/` and `/chat/`. Since `e5cefe34` the note field ("One line for whoever finds this later") holds focus when the prompt opens from the topic menu, and Escape returns focus to the menu's trigger (`TopicResolvePopover.tsx` registers through `useTopSurfaceFocus`). Since `0ff8092c` typing `/resolve` in a topic opens the same prompt; see "Resolve typed as `/resolve`" below. **Add People...** needs three method stubs; see the next section.

Verified 2026-10-28 at `2dd7aad1` (nightly maintenance, fixture lane). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261028/r1/` (frames 09, 36-37, 41, 43).

What **Resolve Topic** sends (2026-12-17, both hosts, `n1217-resolve-popover-and-store`):
the note typed in the dialog goes with the topic to the store, and the real
`TopicStore` then sends one `TOPIC_RESOLVE` with the trimmed note and what to do with
filed docs. An empty note is left out. A relay was not involved.

### Mute and the sidebar row cluster (added 2026-10-29)

- **Mute a channel:** hover a sidebar channel row and press **More options for
  <name>**. The menu's **Mute** tile is named **Choose how long to mute
  #<name>** (`Sidebar.tsx:460-468`, built by `muteQuickTile` at `:485-510`).
  Clicking it (hover does not open it) opens a submenu with 15m / 1h / 8h / 24h /
  **Until unmuted**; a muted channel also offers **Unmute channel** (`:465`). The
  same verb sits in the channel header menu as **Mute channel**
  (`ChannelHeaderMenus.tsx:185`), as **Mute <topic>** on a topic pill
  (`TopicPill.tsx:133`) and on the server menu's quick bar
  (`ServerMenu.tsx:87-92`).
- **Mute a DM (since `9d16dfed`):** the DM header bell is gone. A DM row's
  right-click menu carries the same **Mute** tile in a quick bar
  (`[data-testid=dm-quickbar]`, `Sidebar.tsx:541-580`), named **Choose how long
  to mute the conversation with <name>** (a group: **Choose how long to mute
  <group>**). Muted, it reads **Muted** (title "Muted until <time>") and the
  flyout adds **Unmute conversation**; a group's flyout adds an **Only
  @mentions** checkbox. The `/rooms/` shell fixture keeps DM mutes in memory
  (`tools/visual/shell-fixture.tsx:1892-1898`, `:4520-4531`), so there the mute
  is driven end to end; `?dmmuted=1` starts every DM muted. The `/chat/`
  fixture's `setDmMuted` is a no-op (`apps/cloud/tools/visual/shell-fixture.tsx:2195`),
  so `/chat/` shows only the offer. Recipe in
  [direct-messages-and-home.md](direct-messages-and-home.md) / DM row menu.
- **What the fixture can show:** on `/rooms/`, `session.setRoomAttention`
  changes the channel's level in memory and drops the end time
  (`roomMuteUntilFor` answers `null`); `?chanlevel=<room>:<level>` seeds a
  level. On `/chat/` the setter is unstubbed and both reads answer `null`, so
  only the offer shows. Since `4ca34c9a`, muting a room this socket never joined (an
  alert channel never opened this session) retries over REST after the relay's
  `NOT_IN_ROOM` refusal (`lib/session.ts:33848`, `:33943`). That path is
  covered only by `packages/chat-ui/test/ui/mute-durations.test.ts`. The topic
  pill's mute is stubbed (`tools/visual/shell-fixture.tsx:3663-3673`, writes
  `data-fixture-topic-attention`), but it is a different code path.
- **Topic chevron on hover (`357b2df5`):** a row's right-edge cluster (badge,
  hover actions, topic chevron) is `shrink-0` (`Sidebar.tsx:3440`), so when the
  hover actions **Invite people to <name>**, **Edit <name>** and **More options
  for <name>** appear, the label truncates and the chevron stays put. No seeded
  name is long enough at the default width. Narrow the sidebar first:

  ```bash
  agent-browser eval '(()=>{localStorage.setItem("om.chat.sidebarWidth","200");return 1})()'
  agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=room&alerts=quiet&channels=many&topics=on')"
  # read .topic-side-toggle getBoundingClientRect().left on the options-flow row,
  # hover the row, read it again: equal before and after (x=232 on 2026-10-29)
  agent-browser eval '(()=>{localStorage.removeItem("om.chat.sidebarWidth");return 1})()'
  ```

  The width key is sticky, like `message=cozy`; remove it before any other
  capture. Hover-action names carry no `#`.

### Channel and DM hover peeks (added 2026-10-29)

A hover peek previews a conversation without opening it or marking it read. It
is desktop only. The fetch starts at 440 ms, the popover shows at 500 ms, and
it closes 120 ms after the pointer leaves (`lib/channel-peek.ts:27-29`).
Keyboard focus on the row opens it too. While a row menu is open, or during a
drag, peeks are off (`Sidebar.tsx:2428-2431`).

- **Channel peek:** on `shell-fixture.html?view=room&alerts=quiet`, run
  `agent-browser find role treeitem hover --name "channel signals, 4 unread, 5 unread in topics"`
  and wait about 1.5 s. This mounts a `dialog` named **Preview of signals**
  (`ChannelPeekPopover.tsx`) with an **Open** head (title "Open the channel"),
  **You're caught up**, the three topic rows and the footer "Peeking never
  marks as read". That is on `/rooms/`, where `peekChannel` is stubbed
  (`shell-fixture.tsx:3525`). The `/chat/` fixture has no `peekChannel`, so the
  same hover leaves the popover on its **Loading preview** skeleton.
- **DM peek:** hover the rail face **Direct message with ana, 2 unread**. This
  mounts dialog **Conversation with ana** (`DmPeekPopover.tsx`) with the two
  seeded messages, a textbox **Reply to ana** and the footer "Enter sends · Esc
  closes · Open marks read". Escape closes it. The head **Open** (title "Open
  the conversation") routes to `#/dm/ana` on `/rooms/` and `/chat/dm/ana` on
  `/chat/`. Driven on both hosts. To reopen it, move the pointer off the face
  and back: hovering the same element again does nothing. Sending from the
  reply box is unproved, because `sendDmTo` is unstubbed.

Verified 2026-10-29 at `cdfb1b0f` (scheduled maintenance). Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261029/r1/` (`peek-*`).

### Remove someone from a topic, and Delete Topic (added 2026-10-30)

`2a49cebf` lets a topic's creator, or anyone holding `remove-member`, take a
person off a **public** topic too; before, only private topics had removal.
Who may remove, and the confirm's words, follow the topic kind
(`lib/topic-member-remove.ts`). There are two doors: the roster row's hover
button **Remove <handle> from this topic** (`RightPanels.tsx:1926-1950`) and
the member menu item **Remove from Topic** (`UserContextMenu.tsx:766`). Since
`82badafc` the menu item draws the person-minus glyph, not trash.

- **Private topic (driveable):** load
  `shell-fixture.html?view=topic&topic=basis-desk-review&panel=members&topics=on&alerts=quiet`.
  The members panel lists **Remove ana / dax / mira from this topic** (none
  for `kyle`, who is you). **Remove ana from this topic** opens an
  `alertdialog` **Remove from private topic?** reading "ana loses access to
  this topic and it disappears from their sidebar. You can add them back any
  time." with **Cancel** and **Remove**. **Remove** closes it and changes
  nothing, because `removeTopicMember` is unstubbed. A failure would toast
  `Remove failed: <userFacingErrorText>` (`1c7c90e7`).
- **Public topic (source-only):** the public confirm is **Remove from topic?**
  ("… leaves this topic's member list and stops getting its notifications.
  They stay in the channel …"). No fixture reaches it. See the Gotchas entry
  on `panel=members` for a public topic.
- **The member menu does not open in the fixture.** The shell fixture sets
  `userMenu: null` and never stubs `openUserMenu`, so a right-click on a
  roster row opens nothing. **Remove from Topic** and its glyph are
  source-only there.
- **Delete Topic:** dispatch `contextmenu` on the topic row's `.channel-row-identity`
  (e.g. **Funding flipped negative on Hyperliquid**), then pick **Delete
  Topic**. The `alertdialog` **Delete ⌗ <topic>** now reads "The topic and all
  of its messages are deleted. This cannot be undone." (`edbb7153`; it used to
  say the messages return to the channel). That commit's real change, keeping
  a removed or deleted topic's messages out of the channel, rides a relay
  `TOPIC_UPDATED` frame and is source-only (`lib/topic-lane.ts`).

Driven 2026-10-30 at `47cb13bf` on `/rooms/` (frames 16-19).

### Sidebar context menus (added 2026-10-31)

Right-click (a `contextmenu` event dispatched on the row's
`.channel-row-identity`) opens the menus below. The permission gate hides the
destructive verbs for the fixture viewer, so these lists are what a member
without manage rights sees. Driven on `/rooms/` (18135) and `/chat/` (18136)
at `936f5b64`.

- **Channel row** (`Sidebar.tsx:5895-6075`), 12 items on `signals` since
  `ef0b1869` (re-driven 2026-11-19 on both hosts): a
  notification tile named **Notification settings for #signals (Use server
  default)** (a submenu), **Link** (**Copy link to #signals**), **Mute**
  (**Choose how long to mute #signals**, a submenu with 15m / 1h / 8h / 24h /
  **Until unmuted**), **Browse Topics**, **Create Topic**, **Convert to
  alerts...** (absent on a channel with a live alert feed since `0f3fd22c`; see
  [alerts.md](alerts.md)), **Edit Channel**, **Mark As Read**, **Mark to revisit** (it
  reads **Done revisiting** once flagged), **Add to Desk** (it reads **Remove
  from Desk** once the channel is on the Desk; `deskMenuAction`,
  `Sidebar.tsx:2650`, used at `:6014`), **Import folder...** and **Copy channel
  ID**. **Add to Desk** works in both fixtures: it writes
  `{"seeded":true,"refs":[{"kind":"channel","id":"signals"}]}` to
  `om.chat.desk`, and the reopened menu reads **Remove from Desk**. Pressing
  that clears the entry and the menu reads **Add to Desk** again (2026-11-19).
  **Mark As Read** is there only because `signals` is unread; a fully read row
  offers **Mark As Unread** instead (`98e10d09`). **Archive Channel**,
  **Delete Channel...** and **Move to...** need `manage-room` on the room
  (`Sidebar.tsx:5890`) and do not render for the fixture viewer. With
  `__om.effectiveRoomActionsFor = () => new Set(["manage-room"])` through the
  shim the same menu lists 15 items, with **Move to...** after **Edit
  Channel** and **Archive Channel** / **Delete Channel...** before **Copy
  channel ID** (2026-11-25).
  **Create Topic** opens the dialog **Create Topic in #signals** with a
  **Make topic private** switch, a people picker (roles above members since
  `fc7e2301`) and **Create Topic** (`CreateTopicModal`, `Modals.tsx:410`).
- **Category header** (`Sidebar.tsx:6083-6314`), 5 items on **category Desk,
  5 channels** in the bare fixtures since `c145ff65`: **Mark As Read** (only
  while a channel in it is unread), **Collapse Category**, **Mute Category**
  (a submenu; **Unmute Category** once muted), **Notification Settings** (a
  submenu, `:6164-6176`) and **Create Channel in Desk**. A pending category
  (a browser-only strip with no channels yet) offers neither Mute nor
  Notification Settings (`:6252`).
  Since `4b377801` someone with manage-server rights also sees **Edit Category
  Permissions** after Mute (`:6109-6111`, `:6253-6264`); see "Edit Category
  Permissions and the channel sync line" below. Since `126e2426` the arrange
  rows are one **Move to...** row, whose flyout holds **Move up** and **Move
  down**, then **Mark as alert category** (`:6115-6120`, `:6177-6211`). They
  need manage-server rights on a store that sends `categories`; the root
  fixture's `?channels=categories` seeds them, see "Categories: order, move
  and alert mark" below. **Rename Category** and **Delete Category** need
  manage rights on every room in the category and do not render. **Delete
  Category** no longer asks for confirmation (`:2813`).
- **Server header** (`.sidebar-server-menu-trigger`, `aria-haspopup="menu"`,
  `ServerMenu.tsx:78-264`), 16 items on `/rooms/`: **Read** (**Mark every
  channel in Thanefield Capital as read · ⇧Esc**), **Mute** (**Mute Thanefield
  Capital until you turn it back on (timed mutes below)**), **Invite**, **Server Settings**,
  **Create Channel**, **Create Category**, **Server Library**, **Open World**,
  **Clean up topics**, **Notification Settings** (a submenu), the flat timed
  mutes **15m** / **1h** / **8h** / **24h** (named **Mute Thanefield Capital
  for 15 minutes** and so on), **Leave Server** and **Copy server ID**. On
  `/chat/` the same menu has 15 items: **Clean up topics** is daemon-only
  ([topic-cleanup.md](topic-cleanup.md)). **Create Channel** opens the dialog
  **Create channel** with a **Private channel** switch.
- **DM row**: see [direct-messages-and-home.md](direct-messages-and-home.md).
- **Topics primer → New topic** (`[data-topic-primer-new]`,
  `TopicListView.tsx:316`) and the topic list's **New topic**
  (`[data-topic-new]`, `:1847`) open the same create dialog, titled **Create
  Topic in #ops**. The topic views pass a label that already starts with `#`
  (`TopicListView.tsx:3632`); since `5cf93422` the modal strips leading `#`s
  before adding its own (`Modals.tsx:527`), so every entrance reads one `#`.
  The **Create Topic in ##ops** nit reported 2026-10-31 is fixed.

Every verb here that changes state (`applyRoomPositions`, the archive and
category writes, leave, the channel and server mute writes) is unstubbed in
both fixtures, so the offer is proved and the effect is pending. Three
exceptions: a stubbed `setSpaceCategories` reaches the category writes (see
below); since `ab3dfb08` the `/rooms/` fixture keeps category and channel
attention in memory (`setSpaceAttention`, `spaceAttentionFor`,
`roomMutedFor`, `tools/visual/shell-fixture.tsx:4486`), so **Mute Category**
really dims the header there; and `/rooms/` records `reorderChannel` calls in
`html[data-fixture-channel-reorder]` (`:3553`) without moving any row. Sidebar
drag-and-drop (`text/om-channel` at `Sidebar.tsx:3117`, `text/om-category` from
the `draggable` header at `:5539`, `text/om-server`) is not driveable with
synthetic `DragEvent`s.

### Move to..., Mute Category and Copy topic link (added 2026-11-25)

Driven on `/rooms/` (18186) and `/chat/` (18187) at `557ee9ed`, with the
session-capture shim where noted.

**Move to...** (`557ee9ed`, `Sidebar.tsx:4225-4262`). Grant the viewer
`manage-room` first, because neither fixture defines
`effectiveRoomActionsFor` and the inert answer hides the row. The menu reads it
at open, so no repaint is needed.

```bash
# INIT the session-capture shim, then on ?view=room&alerts=quiet&channels=groups
agent-browser eval '(()=>{window.__om.effectiveRoomActionsFor=()=>new Set(["manage-room"]);return 1})()'
# right-click [data-row-key="room:signals"] .channel-row-identity
#   one row "Move to..." (aria-haspopup="menu"); no flat Move up / Move down rows
agent-browser find role menuitem click --name "Move to..."
#   [data-flyout-of] lists Category, Move up, Move down  (signals is mid-Desk)
agent-browser find role menuitem click --name "Category"
#   a second [data-flyout-of]: Desk (with .menu-item-check), Testing, No category
```

- The rows are all `menuitem`; the current category carries a
  `.menu-item-check` tick, not `aria-checked`.
- Impossible moves are omitted: `ops` (top of Desk) shows **Category** and
  **Move down**, `macro` (last) **Category** and **Move up**, and `general`
  (alone, no category) only **Category**.
- **Move up** on `signals` writes `{"spaceId":"s1","room":"signals",
  "category":"Desk","index":0}` to `html[data-fixture-channel-reorder]`.
  **Category › Testing** writes `"category":"Testing","index":2` and closes the
  menu. The fixture does not reorder rows, so the live region reads **Moved
  signals to position 2 of 3 in Desk** (it counts the rendered rows after the
  write, `Sidebar.tsx:4217`). The real position change needs a store.
- Escape backs out one level at a time and refocuses the row that opened it:
  from the category flyout focus returns to **Category**, then to **Move
  to...** with the root menu still open. ArrowLeft does the same.
- ArrowRight on **Move to...** opens the flyout with focus on **Category**, a
  second ArrowRight opens its list with focus on the first category (**Desk**),
  and ArrowLeft steps back. Live on `/rooms/` 2026-12-29 (`d2-moveto-keys`).
  Until `eb26e93e` focus stayed on **Move to...**, a recorded product gap.
- `/chat/` lists the same flyout (**Category**, **Move up**, **Move down**);
  its `reorderChannel` is inert, so only the offer is provable there.
- At 390×844 (`?alerts=quiet&channels=groups`, then the **Spaces** tab) the
  same right-click opens the `[data-mobile-sheet]` with a `role=group`
  **Move to...**; its **Category** disclosure (`button[aria-expanded]`) unfolds
  a `role=group` **Category** listing Desk, Testing and No category.

**Mute Category** (`ab3dfb08`, `db9eeed5`; `Sidebar.tsx:6128-6156`,
`lib/attention.ts:161`, `:189-195`). No rights needed; no stub on `/rooms/`.

```bash
# right-click [data-category-spring-key$=":Desk"] .category-separator  (?channels=groups)
agent-browser find role menuitem click --name "Mute Category"
#   For 15 minutes, For 1 hour, For 8 hours, For 24 hours, Until I turn it back on
agent-browser find role menuitem click --name "Until I turn it back on"
#   the menu closes; .category-separator-row.muted; header aria-label
#   "category Desk, 3 channels, muted"; .category-separator opacity 0.55 with
#   focus back on the header; ops, signals, macro rows gain .muted
```

- The header undims only on `:hover` or `:focus-visible` (opacity 1), not
  `:focus-within`, so it stays dim after its menu hands focus back
  (`styles.css:1057-1065`).
- Reopened, the menu reads **Unmute Category** in place of **Mute Category**;
  pressing it removes `.muted` and the `, muted` suffix.
- `?catmuted=Desk&chanlevel=signals:mentions` seeds the state
  (`shell-fixture.tsx:1903-1913`): the header reads muted, `ops` and `macro`
  are muted, and `signals` keeps its own level.
- `/chat/` defines none of the attention functions. Through the shim, stub
  `spaceAttentionFor`, `spaceMuteUntilFor`, `roomMutedFor` and a
  `setSpaceAttention` that bumps `__om.version` and calls `closeConfirm()`;
  **Mute Category → For 1 hour** then reads **category Desk, 5 channels,
  muted**.

**Read verbs.** On both hosts the `signals` row offers only **Mark As Read**,
and the channel ⋯ (**More channel actions**) only **Mark as read ⇧Esc**. Every
channel in the default fixtures carries unread, so **Mark As Unread** on a
channel row needs `?policy=off` (see Gotchas). Both category headers offer
**Mark As Read**, because each holds an unread channel.

**Copy topic link** (`dedddfb3`; `ChannelHeaderMenus.tsx:226-250`,
`lib/copy-share-link.ts`). On `?view=topic&topic=cpi-print-aug`, **More
channel actions** lists 15 items, with **Copy topic link** directly above
**Copy channel link**; on a channel with no topic open only **Copy channel
link** shows. With `navigator.clipboard.writeText` stubbed by `eval`:

- **Copy topic link** writes `https://openmarket.xyz/chat/room/ops/topic/cpi-print-aug`;
  **Copy channel link** writes `https://openmarket.xyz/chat/room/ops`.
- The fixtures' toast does not paint. Wrap `__om.toast` through the shim to
  read it: `["Topic link copied","success"]`, and with a throwing clipboard
  `["Unable to copy topic link","warn"]`. Same on both hosts.

### Category Notification Settings, and Create Topic opens the new topic (added 2026-12-04)

Driven on `/rooms/` (18186) and `/chat/` (18187) at `5cf93422`, through the
session-capture shim. Kept as `vomc-tools/steps-n1204.txt`.

**Category Notification Settings** (`c145ff65`; `Sidebar.tsx:6164-6176`,
`:6252`; `lib/attention.ts:22`, `:79`, `:140`). The flyout's rows are built
by the same `notificationSettingsActions` as the server and channel menus.
The category's **default** row always defers to the server, because nothing
sits between them.

```bash
# INIT the session-capture shim, then on ?view=room&alerts=quiet&channels=groups
# /rooms/ fixture only: its roomAttentionFor answers null for a channel with no
# level of its own, where the real session answers "default"; without this no
# channel radio reads checked and the tile's name drops the inherited level
agent-browser eval '(()=>{const o=window.__om;const f=o.roomAttentionFor;o.roomAttentionFor=r=>f(r)??"default";o.version=Number(o.version)+1;o.closeConfirm();return 1})()'
# right-click [data-category-spring-key$=":Desk"] .category-separator
#   Mark As Read, Collapse Category, Mute Category, Notification Settings, Create Channel in Desk
agent-browser find role menuitem click --name "Notification Settings"
#   four menuitemradio rows in [data-flyout-of]: "Use server default" (sublabel
#   "Only @mentions", the server's level; checked), All messages, Only @mentions, Silent
agent-browser find role menuitemradio click --name "All messages"
#   the menu closes; __om.spaceAttentionFor("s1","Desk") === "follow"; the server stays "default"
```

- Match **Only @mentions** with `--exact`. Without it the first match is
  **Use server default**, whose accessible name includes its sublabel "Only
  @mentions", and the click writes `default`.
- After **All messages**, the `ops` channel tile reads **Notification settings
  for #ops (Use category default: All messages)**. Its flyout is a second
  `[role=menu]` (not `[data-flyout-of]`), with **Use category default**
  (sublabel **Category: All messages**) checked.
- Reopened, the category flyout has **All messages** checked.
- **Silent** writes `mute`. The header reads **category Desk, 3 channels,
  muted**, the `ops`, `signals` and `macro` rows gain `.muted`, and the menu
  then offers **Unmute Category**, with **Notification Settings** still beside it.
- **Use server default** removes the level: `spaceAttentionFor` reads
  `default` and the header loses `.muted`.
- `/chat/` defines no attention functions. Stub them as in "Move to..., Mute
  Category and Copy topic link". The same five-item menu and four radios
  show. **Only @mentions** calls `setSpaceAttention(space, "mentions",
  undefined, "Desk")`, and the reopened flyout has it checked.
- Pushes that use the category level need a store. The fixtures prove the
  menu, the write and the sidebar state.

**Create Topic opens the new topic from every entrance** (`5cf93422`;
`lib/topic-create.ts:36`, `:70`, `:80`). A create with no tags now opens the
new topic (as a peek beside the stream on desktop) from wherever it started.
It stays put only if the creator moved to another view while the create was
in flight. Before, it opened only from the channel's plain stream. Neither
fixture's `topics.createTopic` returns a topic, so stub it and record the
opens:

```bash
agent-browser eval '(()=>{const o=window.__om;window.__opens=[];const p=o.openTopicPeek,r=o.openRoom;o.openTopicPeek=(...a)=>{window.__opens.push(["peek",...a]);return p.apply(o,a)};o.openRoom=(...a)=>{window.__opens.push(["room",...a]);return r.apply(o,a)};o.topics.createTopic=async(room,name)=>({topicId:"etf-flows-week",name,room});return 1})()'
# type a name in .create-topic-modal input.input and press Enter
```

| Entrance (both hosts) | Dialog title | Opens |
|---|---|---|
| `?view=topics`, primer or list **New topic** | Create Topic in #ops | `["peek","ops","etf-flows-week"]`; the peek mounts |
| `?view=topic&topic=cpi-print-aug`, sidebar `ops` row → **Create Topic** | Create Topic in #ops | `["peek","ops","etf-flows-week"]` |
| `?view=room` on `#ops`, sidebar `signals` row → **Create Topic** | Create Topic in #signals | `["peek","signals","etf-flows-week"]` |
| `?view=topics`, create resolving after 3 s, `signals` clicked meanwhile | — | only the creator's own `["room","signals",…]`; the view stays on `#signals` |

- While a topic is open, the channel ⋯ offers no **New topic...**
  (`TopicListView.tsx:659`, stream only). The in-topic entrance is the
  sidebar row's **Create Topic**.
- For an off-room peek, the `/chat/` fixture's `openTopicPeek` falls back to
  `openRoom` (`/chat/room/signals/topic/etf-flows-week`). The `/rooms/` fixture
  records the call but stays on `#/room/ops`. Read the recorded opens, not the
  hash, on `/rooms/`.
- A tagged or private create opened the topic before this change too. It was
  not re-driven tonight.

### Create Topic: pick a whole role beside people (added 2026-12-15)

**What the user sees** (`fc7e2301`; `CreateTopicModal`,
`packages/chat-ui/src/components/Modals.tsx:445-781`; rules in
`packages/chat-ui/src/lib/topic-create-role-picks.ts`):

- Under the name box, **Search roles and members** (just **Search members**
  when no role qualifies) and the picker. A **Roles** group sits above
  **Members** (`.pick-group-label`, `Modals.tsx:664`, `:701`). Each role row
  (`[data-role-option=<roleId>]`, `aria-pressed`) shows a colour dot
  (`.pick-role-swatch`, the role colour or `--interactive-muted`), `@Name` and
  how many of this channel's members hold it, not counting you ("3 members";
  "N loaded members" when the roster is cut short or the server has 500 or
  more members, `Modals.tsx:486-489`). `@everyone`, nameless roles and roles
  no other channel member holds get no row (`topicRoleOptions`,
  `topic-create-role-picks.ts:44`). Rows show only once the roster has loaded
  and the room belongs to a server (`Modals.tsx:662`).
- Search drops a leading `@` and matches role names and people alike, so
  `@ops` keeps **@Ops Crew** and the member "ana (ops)". No match reads "No
  roles or members match." (`Modals.tsx:779-781`).
- Picking a role takes its holders from the channel's loaded roster at that
  moment, ticks them, and puts a chip first in the tray: "@Go Backend · 3"
  (`[data-picked-role]`, label "Remove role Go Backend (3 people)",
  `Modals.tsx:617-627`). The tray's `data-picked-count` counts people, each
  once, so two roles sharing a holder (3 + 2) read 4 and "4 members selected".
- Removing a role chip (or unticking its row) drops only the people that role
  brought who were not also picked on their own or through another picked role
  (`topic-create-role-picks.ts:72`). Unticking a person a role brought takes
  them out of every role; a role left empty loses its chip (`:83`). So pick a
  person on their own BEFORE the role, or the click un-picks them.
- **Create Topic** sends only user ids: `createTopic(room, name,
  {memberUserIds})` in roster order (`Modals.tsx:512-518`,
  `lib/topic-create.ts:39`). No role goes on the wire, and the topic carries no
  live role. Every row is its own Tab stop; there is no arrow-key walking.

**How to drive it** (`n1215-topic-roles-*`, both hosts, `?view=topics`, the
session-capture shim). The stock fixtures offer only their own roles (on
`/rooms/` only `traders`, held by ana), so seed two overlapping roles before
opening the dialog:

```bash
agent-browser eval '(()=>{const o=window.__om;const hold={"u-ana":["rg"],"u-dax":["rg"],"u-mira":["rg","ro"],"u-rho":["ro"]};o.spaceRolesFor=()=>[{roleId:"rg",name:"Go Backend",color:"#3b82f6",position:3},{roleId:"ro",name:"Ops Crew",color:"#d19a3a",position:2}];o.memberRoleIds=(s,u)=>hold[u]||[];o.version=Number(o.version)+1;o.closeConfirm();return 1})()'
# click the list's "New topic"; stub o.topics.createTopic as in the section above to record the call
```

Driven 2026-12-15 on `/rooms/` and `/chat/`, identical results:

- Rows: `rg` "@Go Backend3 members" `rgb(59, 130, 246)` and `ro` "@Ops Crew2
  members" `rgb(209, 154, 58)`, both `aria-pressed=false`, above the
  members ana (ops), dax, mira, rho. `everyone`, a holderless role and a
  blank-named role drew no row. Placeholder "Search roles and members".
- Search `@ops`: roles `[ro]` and one member (ana (ops)); `zzz`: nothing and
  "No roles or members match."
- dax ticked alone, then **@Go Backend**: ana, dax, mira pressed, rho not;
  tray "@Go Backend· 3" plus the dax chip, `data-picked-count` 3. Removing
  the role chip leaves only dax pressed, count 1.
- Both roles: chips "@Go Backend· 3" and "@Ops Crew· 2", count 4, "4 members
  selected". Removing **@Ops Crew** drops rho and keeps mira (still in Go
  Backend), count 3. Enter on the name "Rates desk follow-up" recorded
  `["ops","Rates desk follow-up",{"memberUserIds":["u-ana","u-dax","u-mira"]}]`
  and opened `["peek","ops","etf-flows-week"]`; the dialog closed.
- On a server with 500 or more members, or a cut-off member list, the count reads
  "3 loaded members", because only loaded people are counted and picked
  (`Modals.tsx:485-488`; `n1217-topic-roles-loaded`, 2026-12-17, both hosts).
- Not driven: a role whose holders change between pick and create, and a private
  create with roles.

### Right panel slide-out (added 2026-11-25)

Since `4453a6b9` a closing right panel slides out before it unmounts
(`RightPanels.tsx:688-726`, `shared/right-panel.css:248-270`). The drawer's
`data-state` reads `open`, `closing` or `closed`. While `closing` the drawer
keeps its width (the conversation changes width once), is `inert` and
`aria-hidden="true"`, and its child goes to `opacity: 0` and
`translateX(24px)`. The child's `transform` `transitionend` unmounts it.

```bash
# ?view=room&alerts=quiet&panel=members at 1440x900
#   .right-panel-drawer[data-state=open], 324 wide, child opacity 1, a .column-resize
# sample each animation frame, then click [data-slot-tab="members"]:
#   closing frames hold width 324 with inert/aria-hidden true; the last reads
#   opacity 0 and matrix(1, 0, 0, 1, 24, 0); the drawer is gone by ~300 ms
```

- Escape with focus in the panel (`panel=pins`) also passes through `closing`
  and unmounts.
- At 900×800 (overlay mode, under 1100 px) the drawer takes no layout width,
  has no `.column-resize`, and shows `button.right-panel-scrim` **Close side
  panel**; pressing it goes `closing` → gone.
- The fixtures carry `html.reduced-motion`, which collapses the child's
  transition to `1e-05s`, so only the end states are observable, not the
  300 ms curve.
- **Read the panel child, not the drawer's first child.** The animated element
  is `.right-panel-drawer > :is(.ui-panel, .right-panel-persistent-shell)`;
  the first child can be another element that keeps `opacity: 1` throughout.
  Since `27156df5` both fixtures load `shared/right-panel.css`, so `/chat/`
  needs no import: on 2026-11-26 both hosts reached opacity 0 and
  `matrix(1, 0, 0, 1, 24, 0)` while `closing`, then unmounted.

### One right slot: a swap happens in place (added 2026-12-22)

A right panel, a docked note and the topic peek share one slot. Since `67866414`
taking the slot from another tenant is a swap, not a close and an open.
`rightSlotHolder` (`lib/right-region.ts:82-89`) names the holder;
`RightPanelLayer` (`RightPanels.tsx:534`) and `DockedDocLayer`
(`Shell.tsx:575`) leave in the commit the new tenant arrives in, and the new
one lands at full width.

The fixtures' `openDocRouted` and `openTopicPeek` do not clear `rightPanel`
(only the `/chat/` peek does), but the real session does
(`claimRightSlotForDockedDoc`). Wrap them first, or the panel never yields:

```js
const o = __om, open = o.openDocRouted;
o.openDocRouted = (id, x) => { o.rightPanel = null; return open(id, x); };
document.documentElement.classList.remove("reduced-motion");
```

Sample `.right-panel-drawer` and `.docked-doc-drawer` (`data-state` and width)
with a MutationObserver and on every animation frame. Driven on both hosts at
1440x900 (`n1222-slot-*`):

- Click a note in the Library panel: `panel open 324` → `doc open 560`. Never
  two drawers, and never an empty slot between them.
- A panel takes the slot back from the note: `doc open 560` → `panel open 324`.
- Members to the topic peek, once the peek has loaded: the panel leaves in the
  same commit the peek arrives in, and the two are never on screen together.
- A plain close still slides out (`open 324` → `closing 324` → gone), and an
  open into an empty slot still grows in (`closed 0` → `open 324`).
- At 900x800 the edge sheet keeps its slide (`closed` → `open`).

The same probe on `6abe757d` showed the old fault: `panel closing 324` beside
`doc closed 0`, two drawers at once.

**The first peek of a page load can leave the slot empty for a moment.**
`TopicPeekPane` is a lazy surface (`lazy-surfaces.tsx:313`), so the panel leaves
before the peek's chunk arrives. Seen on both dev-server lanes under heavy load;
not measured on a built bundle.

### Resize handles and the sidebar lens (added 2026-11-01)

Two keyboard-driveable `role="separator"` handles sit in the shell, and a
third demo lives in the gallery (driven 2026-11-01 on `/rooms/` at `936f5b64`):

- **Resize channel sidebar** (`.sidebar-resize`): `aria-valuenow` 240 by
  default, `aria-valuemin` 200, `aria-valuemax` 400. Focus it and press
  **ArrowLeft** three times → 210, written to `om.chat.sidebarWidth`; **Home**
  → 200 (the minimum, not the default). This is the key the chevron recipe
  above seeds by hand.
- **Resize the side panel** (`.column-resize`, `RightPanels.tsx:729`,
  `ColumnResize`): present only while a right panel is open and not in overlay
  mode (`panel=pins` read 304, `panel=members` 324, `panel=search` 364; min
  224, max 464). The commit persists to `om.chat.rightPanelWidth`
  (`RightPanels.tsx:70`, `:154`).
- `fixture.html?surface=resizable-panel` mounts the same `ColumnResize` as
  **Resize the side panel** (280–520, starts at 320) over a `#research` mock,
  with the gallery's `reduced-motion` class removed (`fixture.tsx:1439`).

**Focus renders from its pref, and only from its pref, in this lane.** Since
`788d59ef` the sidebar has one mode besides all channels: **Focus**, a per-server
on/off toggle. The To-dos lens, its toggle and `om.chat.sidebarTodos` are deleted
from source, not merely unreachable. `readSidebarFocus` reads
`om.chat.sidebarFocus`, a JSON array of the space ids where Focus is on
(`lib/prefs.ts:645-668`; `Sidebar.tsx:3846`). Home has no Focus: the icon row
group **Sidebar modes and actions** renders only for a desktop server column
(`Sidebar.tsx:4831-4931`), and on a phone the Focus button sits in the head
instead (`Sidebar.tsx:5198-5214`). Seed the pref and reload at a desktop width:

```bash
agent-browser eval '(()=>{localStorage.setItem("om.chat.sidebarFocus",JSON.stringify(["s1"]));return 1})()'
agent-browser reload
#   [data-focus-toggle] reads aria-pressed="true", "Focus on: show all channels"
#   /rooms/: 26 treeitems -> 16; /chat/: 25 -> 15 (driven 2026-11-15)
```

With Focus on and nothing needing you, the tree is replaced by
`[data-focus-empty]`: **Focus is clear**, "N channels, nothing needs you", and a
**Show all** link (`Sidebar.tsx:1294-1303`). Under the default topics policy
the fixture's unread topics keep the tree full; with `?policy=off` the state
shows. See "Focus is clear" below.

Since `235ed08e` every Focus row is a channel. Each topic that needs you sits
under its channel and is no longer a FOR YOU row of its own
(`focusTopicsFor` and `deriveSidebarFocus` in `lib/sidebar-focus.ts`; the
nested rows render at `Sidebar.tsx:1240`). A channel goes in FOR YOU when it or
any of its topics mentions you, and otherwise in UNREAD. Its nested topics are
every mentioned topic, plus every followed topic with unread unless the channel
is muted, newest first. Each topic wears its own pill, and nested rows have no
**Find a topic** door. A channel whose only signal is a topic mention now gets a
row. Reading a tagged topic holds its channel in place until you move on.

The fixture draws these rows. With Focus seeded on
`shell-fixture.html?view=room&topics=on&alerts=quiet`, FOR YOU lists all five
channels, each named like **channel ops, 4 unread, 5 unread in topics**. Under
each are **CPI print — Aug, 2 mentions, 3 unread** and **ETF flows, week of the
28th, 1 mention, 2 unread** (`data-row-key="topic:<room>:<topic>"`). That is 16
treeitems on `/rooms/`, counting **Open World**, and 15 on `/chat/`. Click a
nested row's `.channel-row-identity`, not the row: the row's first button is
**More options for …**. Clicking it opens **#signals/ETF flows, week of the
28th** with the composer **Message ETF flows, week of the 28th …** (both hosts,
2026-11-19). The mute hold is still `live verification pending`, because
`roomAttentionFor` has no mute seed.

Clicking **Focus: only what needs you** (`Sidebar.tsx:4927-4930`) or pressing
⌘⇧F changes nothing in either fixture. The chord is the `sidebar-focus` keymap
entry (`lib/keymap.ts:84-88`, "Toggle Focus"). The Shell handler is inline
(`Shell.tsx:935-956`): it calls `session.setSidebarFocus(spaceId, …)` for the
rendered server column, and does nothing at Home, where `spaceId` is null.
`setSidebarFocus` (`lib/session.ts:13423`) is unstubbed in both fixtures, so it
resolves to `INERT` and writes no pref (driven 2026-11-15 on both hosts: the
label, `aria-pressed="false"` and the treeitem count were unchanged after
Meta+Shift+F, and `om.chat.sidebarFocus` stayed null). Clear the key before any
frame that should show the full tree.

### Mark to revisit and the Revisit list (added 2026-11-06)

User path: right-click a channel or topic in the sidebar and choose **Mark to
revisit**. A flag appears on the row. The sidebar's icon row has a **Revisit**
toggle that swaps the channel tree for the list of flagged rows. **Done
revisiting**, from the list or the row menu, clears a flag.

Driven on `/rooms/` (18180) at `ea399e62`. On `/chat/` (18181), the flag, the
row name and **Revisit: 1 flagged** were driven, but not the list:

```bash
agent-browser eval 'localStorage.removeItem("om.chat.revisit")'
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=room&alerts=quiet&channels=many')"
#   [data-revisit-toggle] reads "Revisit: 0 flagged", aria-pressed="false"
agent-browser eval '(()=>{const r=[...document.querySelectorAll("[role=treeitem]")].find(e=>/channel signals/.test(e.getAttribute("aria-label")||""));const s=r.querySelector(".channel-row-identity")||r;const b=s.getBoundingClientRect();s.dispatchEvent(new MouseEvent("contextmenu",{bubbles:true,clientX:b.x+20,clientY:b.y+8}));return 1})()'
agent-browser find role menuitem click --name "Mark to revisit"
#   treeitem "channel signals, 4 unread, 5 unread in topics, marked to revisit"
#   a [title="Marked to revisit"] flag on the row; toggle "Revisit: 1 flagged"
#   om.chat.revisit = [{"kind":"channel","roomId":"signals","at":<ms>}]
agent-browser eval '(()=>{document.querySelector("[data-revisit-toggle]").click();return 1})()'
#   toggle "Revisit on: show all channels", aria-pressed="true"
#   section[aria-label=Revisit] reads "REVISIT 1" with
#   "Close Revisit, show all channels", "Open #…, flagged now ago", "Done revisiting #…"
```

- The topic row menu carries the same item (`TopicPill.tsx:407`). On **CPI
  print — Aug** it writes `{"kind":"topic","roomId":"ops","topicId":"cpi-print-aug"}`,
  and the treeitem name ends **, marked to revisit**.
- Pressing **Done revisiting** in the list empties it to "Nothing flagged.
  Right-click a channel or topic and choose Mark to revisit." and deletes the key.
- **The list's row names are blank in the fixture**: **Open #, flagged now
  ago**. `knownRoomLabel` and `topicName` are unstubbed (`SidebarRevisitList.tsx:28`).
  Prove the flag, the toggle, the count, the row name and the pref here, but
  not the list labels. Those need a daemon lane.
- "flagged now ago" is product copy, not a fixture artefact. `relativeAge`
  returns `now` under a minute (`lib/time.ts:73-81`), and the label appends
  " ago" (`SidebarRevisitList.tsx:95`). See the README's product gaps.
- The 50-flag cap toast and opening a flagged row are in "Open a flagged row and
  the 50-flag cap" below.

### The Projects button (added 2026-11-06)

`ProjectsButton.tsx` puts a **Projects** button in the sidebar's icon row when
`session.todos.recordsOn(spaceId)` is true. Its name grows to "Projects, N
tickets with new activity" or ", a ticket is overdue". Because `INERT` answers
that predicate, both fixtures render a bare **Projects** button
(`aria-pressed="false"`, no count). It carries the class `has-dot`: the
unstubbed `badge.deadline` is `INERT` and therefore truthy, so the deadline
dot is a fixture artifact, not a reading of real deadlines. Clicking it calls
the unstubbed `session.openTodos` and the route stays on `#/room/ops`
(re-driven 2026-11-07 on both hosts). With the Projects stub
([projects.md](projects.md)) and a badge seeded through the shim, the button reads
"Projects, 12 tickets with new activity, a ticket is overdue", shows **9+** and the
overdue dot, and a click opens the page with the button pressed
(`n1217-projects-button-badge`, 2026-12-17, both hosts; return the same badge object
on every read, or the shell loops and goes blank). Mentions on rail tiles were not
driven. Since `61daf979`–`08fe407b` the page behind it is no longer empty
on main: the board, the table with its filters and bulk changes, the phone
list, **Needs you** and the new-ticket form are implemented.

### Unread labels past 99 (added 2026-11-02)

`4cd3434f` routes four counts through `formatUnreadCount`
(`lib/animated-count-parts.ts:35-42`): the channel treeitem's aria-label
(`Sidebar.tsx:3365`, **channel <name>, 99+ unread**), the Home headline
(`shared/components/HomeHub.tsx:694`), the channel peek's header and door
(`ChannelPeekPopover.tsx:94`, `:118`: **99+ new since you last read** and
**99+ unread · open #<title>**) and the older-messages banner
(`ChatPane.tsx:3376`, **You're viewing older messages · 99+ new below**). Above
99 the peek's remainder is zero, so its **+N more unread** line becomes
**More unread · open #<title>** (`:83-84`, `:92`). The topic part of the
sidebar label (**N unread in topics**) and the **N mentions** part stay raw.

Only the headline is reachable on the fixture lane: no channel or topic seed
exceeds 99 (`BASE_CHANNELS` tops out at macro's 12, `channels=many` at 20,
topics at 3; `shell-fixture.tsx:1958-1991`, `:2032`, `:2590`), and the
session store is not on `window`, so a count cannot be raised from
`agent-browser eval`. `rail=counts` seeds one DM at 120 (`:2203`): its
`.rail-badge` reads **99+** while the DM treeitem keeps **120 unread** in its
name. See [direct-messages-and-home.md](direct-messages-and-home.md) / The 99+
headline for the headline proof. A `channel("firehose", 150, 0)` seed in
`BASE_CHANNELS` would make the label and peek forms driveable.

### The bottom pin (added 2026-11-02)

The tape keeps the reader on the newest message until a real input gesture
moves them off it (`lib/bottom-pin.ts`: `arm`, `noteGesture`, `bottomPinFor`;
used by `ChatPane.tsx` and `TopicListView.tsx`). The gestures are an upward
wheel, a touch drag, a `mousedown` on the scroller (a scrollbar grab), or a
`keydown` on it (`bottom-pin.ts:128-131`), followed within 400 ms by an upward
scroll the pin did not write itself. While armed, resize and child-list
observers pull the tape back to the bottom.

On `shell-fixture.html?view=room&alerts=quiet&bulk=120` the scroller is
`[data-tape-scroller]` (`overflow-anchor: none`, `tabindex="0"`). It loads at the
bottom (`scrollHeight - scrollTop - clientHeight` is 0). Prove both halves with a
late-growing row, which is the layout change the pin actually reacts to. Add
`&lateImage=1&lateImageDelay=5000`, so a row grows by about 213 px five seconds
after load:

```bash
D='(()=>{const s=document.querySelector("[data-tape-scroller]");return Math.round(s.scrollHeight-s.scrollTop-s.clientHeight)})()'
# armed: a programmatic scroll is not a gesture, so the late image pulls the tape back
agent-browser eval '(()=>{const s=document.querySelector("[data-tape-scroller]");s.scrollTop-=1500;return 1})()'
sleep 6; agent-browser eval "$D"           # 0
# disarmed: reload, then press PageUp on the focused scroller
agent-browser eval '(()=>{document.querySelector("[data-tape-scroller]").focus();return 1})()'
agent-browser press PageUp; agent-browser press PageUp
sleep 6; agent-browser eval "$D"           # 1414, held
```

Driven 2026-11-03 on `/rooms/` at `ba4389e7`.

Three things do **not** work as a proof on this lane:

- **`agent-browser mouse wheel` and `agent-browser scroll up` never reach the
  scroller.** A `wheel` listener on `[data-tape-scroller]` counted zero events
  after both, with the pointer over the tape, and the distance stayed 0.
- **A viewport change does not separate armed from disarmed.** After a
  programmatic `scrollTop` (armed), a 1440×900 → 1100×640 → 1440×900 round trip
  left the tape where it was (2914 px up). So holding position across a resize
  proves nothing about the gesture.
- The dock's **Collapse panel** toggle is INERT on this fixture, so it cannot
  be the layout change either.

### Tab title and favicon (added 2026-11-03)

The router writes `document.title` on every session change, and repaints the
favicon and the PWA app badge from the same counts (`apps/cloud/src/lib/routing.ts:319-324`;
`lib/badge.ts:201-284`). The title is the per-view title
(`routing.ts:110`, `titleForView`). It reads **OM Chat | #ops | Thanefield
Capital** in a channel, **OM Chat | #ops ⌗ CPI print — Aug | Thanefield
Capital** in a topic and **OM Chat | Home** on Home. A **(N)** prefix, or
**(99+)**, appears only for mentions, DMs and pending agent asks; ordinary room
unread is dot-only (`badge.ts:11-28`, `:212-215`). The favicon is
`link#om-chat-favicon`, which the badge painter replaces with a canvas
`data:image/png` URL.

```bash
agent-browser eval '(()=>document.title+" | "+document.querySelector("link#om-chat-favicon").href.slice(0,22))()'
```

Driven on both hosts on 2026-11-03: the title followed the room and the topic,
and the favicon was a data URL. **Not proved:** the **(N)** prefix. No fixture
seed gives a non-zero badge count, so `rail=counts` (`/rooms/`) and `rail=many`
(`/chat/`) both read **OM Chat | Home**. The dot grade (alert or unread) and
`navigator.setAppBadge` cannot be read on the lane.

### Topic handoff banner (added 2026-11-09)

No fixture seeds a handoff candidate, and the `cpi-print-aug` birth entry lacks
`metadata.topicCreated.branched`. Seed both through the session-capture shim
(see [message-actions.md](message-actions.md)) on `?view=room&alerts=quiet`:

```bash
agent-browser eval '(()=>{const o=window.__om;o.topicHandoffs=new Map([["ops",{topicId:"cpi-print-aug",at:Date.now()}]]);const s=o.rooms.get("ops");const e=s.entries.find(x=>x.metadata?.topicCreated?.topicId==="cpi-print-aug");e.metadata.topicCreated.branched={count:2};s.entries=[...s.entries];o.closeConfirm();return 1})()'
# -> [data-topic-handoff]: "This conversation continues in CPI print — Aug", buttons "Continue there" and "Dismiss"
agent-browser find role button click --name "Dismiss" --exact
# -> the banner is gone and localStorage om.chat.handoffDismissed = ["cpi-print-aug"]
```

**Continue there** calls `session.continueInTopic`, which is unstubbed, so in the
fixture it does nothing: the route stays `#/room/ops`.

### Alt+Up and Alt+Down between channels (added 2026-11-09)

From the page body on `#ops`, `press Alt+ArrowDown` moved to `#/room/signals`
and `press Alt+ArrowUp` moved back to `#/room/ops` (`Shell.tsx:1162-1184`).
Both chords also work on `/chat/` (`n1227o-channel-keys-focus`, 2026-12-27).

**Product gap (2026-12-27, both hosts): Alt+Up fails from an empty message box.**
Changing channel puts the focus in the message box. From there Alt+Down moves on,
but Alt+Up stays in the channel and asks to edit your last message instead: it calls
`session.beginEditLast`, which the fixture answers with nothing on screen. The box's "Up edits my last message" branch does not check
for Alt (`Composer.tsx:7432-7444`), and the shell then skips the press as already
used (`Shell.tsx:775-781`). With text in the box, Alt+Up moves as it should.
Reproduce with `n1227p-channel-chord-in-composer` and `n1227q-alt-up-edits-last`. To
drive Alt+Up in another recipe, blur first (`document.activeElement.blur()`).

### Other shell chords (added 2026-11-10)

`handleShellKeydown` (`Shell.tsx:787-1264`) listens on `window` and matches
`event.key` with exact modifiers (`lib/keymap.ts`, `matchesCombo`); mod is
Meta when `navigator.platform` is Mac, which it is in the agent-browser
Chromium. An open `[aria-modal="true"]` blocks every chord but Cmd+K.

```bash
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=room&alerts=quiet&inbox=1')"
agent-browser press Alt+p           # #/connections/online, data-fixture-active-view="friends"
agent-browser press Alt+a           # #/agents, heading "Agents"
agent-browser press Meta+.          # html[data-fixture-lane="on"]
agent-browser press Meta+Shift+u    # html[data-fixture-inbox="open"] (TopicCatchUp mounts only with inbox=)
agent-browser eval '(()=>{window.__om.navigateBack=()=>history.back();return 1})()'
agent-browser press Meta+[          # back to #/connections/online (without the stub: nothing)
```

Driven on `/rooms/` at `eae9681d` (2026-11-10). Cmd+Alt+Down did nothing,
because the fixture's sidebar has one server. From source, the rest stay
pending on this lane: Alt+N needs `news.supported`; Cmd+Shift+A calls a no-op
`toggleBoard` (use `?alerts=board`); Alt+O needs a firing feed; Cmd+E,
Cmd+Shift+O and Alt+C call unstubbed openers; Cmd+Shift+M and Cmd+Shift+D need
`voice`; Shift+Esc, Alt+M and Alt+S call no-op stubs with nothing to see.

### Add People to a private topic (added 2026-11-16)

The topic row menu lists **Add People...** for a private topic when the
viewer may manage the room (`TopicPill.tsx:343`). It calls
`session.openTopicAddPicker`, which neither fixture spells out, and the
fixtures set `topicAddPicker: null` (`tools/visual/shell-fixture.tsx:4001`,
`apps/cloud/tools/visual/shell-fixture.tsx:1823`). Add an init script after
the people stub. Inside it, `this` is the session proxy, so the assignment
lands on the fixture state and `closeConfirm()` repaints:

```bash
cat > "$SCRATCH/topic-add-stub.js" <<'JS'
(function(){
  const def=(k,v)=>Object.defineProperty(Object.prototype,k,{configurable:true,enumerable:false,writable:true,value:v});
  def("openTopicAddPicker",function(t){this.topicAddPicker=t;this.closeConfirm();});
  def("closeTopicAddPicker",function(){this.topicAddPicker=null;this.closeConfirm();});
  def("addTopicMembers",function(r,t,ids){document.documentElement.dataset.fixtureTopicAdd=r+":"+t+":"+ids.join(",");return Promise.resolve();});
})();
JS
agent-browser --init-script "$SCRATCH/fixture-people-stub.js" --init-script "$SCRATCH/topic-add-stub.js" open about:blank
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=room&topics=on&alerts=quiet')"
agent-browser find role tab click --name "Topics 6"
agent-browser find role button click --name "Actions for Basis desk review"
# 12 items: Follow, Mute, Link, Resolve, Open Topic, Add People... (4 members), Manage Members..., ...
agent-browser find role menuitem click --name "Add People..."
# dialog "Add people to Basis desk review": search "Search the channel for people to add", one row: rho / Add
```

Since `c63233d2` the search field ("Search the channel for people to add",
`[data-topic-add-input]`) holds focus when the picker opens from the menu,
so typing lands in it, and Escape returns focus to **Actions for <topic>**.
The private topic's stream bar **+** (`[data-topic-stream-add]`, "Add people
to this topic", `TopicListView.tsx:3418-3430`) also opens it with the search
focused (`/rooms/` `?view=topic&topic=basis-desk-review`; the `/chat/`
fixture draws no **+** there). Driven 2026-12-05 in Aside on both hosts.

Typing `zzz` gives "No one in this channel matches." Pressing **Add** on rho
sets `data-fixture-topic-add="ops:basis-desk-review:u-rho"`, and the popover
stays open, as source says it should. Driven 2026-11-16 on both hosts. The
candidate list and the add call are real product code, but the stubbed
methods stand in for the session, so the member write itself is not proved.
On `/chat/` the topic list row reads **0 members** while the menu says
**4 members**, which is a fixture seeding difference.

### Resolve typed as `/resolve` (added 2026-12-05)

Since `0ff8092c`, `/resolve` is a Room & Presence slash command ("Resolve
this topic (asks for an optional note)", `lib/slash-commands.ts:154-161`).
Inside a topic it opens the topic menu's resolve prompt rather than
resolving (`resolveTopicFromSlash`, `lib/topic-resolve.ts:122-154`, called
from `handleSlash` at `lib/session.ts:41605-41612`); the prompt is seated at
the bottom edge, over the composer. Otherwise it toasts and opens nothing:
"/resolve works inside a topic" (warn) outside a topic, "This topic is
already resolved" (info), and "Only the topic's creator, people it tagged,
or a moderator can resolve it" (warn) without resolve standing
(`canResolveTopic`). A cache-seeded room with no inbox skips the standing
check and lets the store decide.

The fixtures' send is a no-op, so a typed `/resolve` never reaches
`handleSlash`. Call the real method on the fixture state instead (the
session-capture shim gives `window.__om`; wrap `toast` to read toasts; build
the import specifier from parts, because the Aside REPL refuses a literal
dynamic import in probe source):

```js
// /rooms/: "/rooms/packages/chat-ui/src/lib/session.ts"
// /chat/:  "/chat/@fs/<tree>/packages/chat-ui/src/lib/session.ts"
const o = window.__om; window.__toasts = []; o.toast = (m, k) => window.__toasts.push([m, k]);
const { ChatSession } = await import(SESSION_URL);
ChatSession.prototype.handleSlash.call(o, "/resolve");
```

On `shell-fixture.html?view=topic&topic=cpi-print-aug&alerts=quiet` (focus
the composer first) the dialog **Resolve CPI print — Aug** opens with focus
in its note; typed text lands in the note and the composer stays empty;
Escape closes it and focus returns to the composer. With the inbox topic's
`resolved` set true, or with `roomActionAllowed` answering false and
`createdByUserId` someone else's, the matching toast fires and nothing opens.
On `?view=room` the outside-a-topic toast fires. Driven 2026-12-05 in Aside
on `/rooms/` (18186) and `/chat/` (18187); frames
`01-slash-res-list-*.png`, `02-slash-resolve-prompt-*.png` of
`vomc-nightly-20261205/r1`. The same proof, re-driven by the kept step
runner (agent-browser), is `n1205-slash-resolve`; the topic-menu focus
proofs are `n1205-topic-menu-focus` and `n1205-stream-plus-focus`
(`run-artifacts/vomc-tools/steps-n1205.txt`). In agent-browser, clear the
composer through the native `value` setter plus an `input` event: a `FILL`
with empty text is not parsed by the runner.

**From a peek or split composer.** A topic composer outside the active view
sends through `sendToTarget(room, topicId, text)` (`lib/session.ts:14312`,
`:14324`), which hands `/resolve` to `handleSlash` with that composer's room
and topic as `explicitTarget` (`:41607-41614`). The peek composer itself sends
through `sendToTargetDurably`, which passes a typed slash command to
`handleSlash` the same way (`lib/session.ts:14373-14378`).

*Typed in the peek (driven 2026-12-07, both hosts).* Open the peek
(`shell-fixture.html?view=room&topics=on&peek=cpi-print-aug&alerts=quiet`; on
`/rooms/` call `__om.openTopicPeek("ops","cpi-print-aug")` when the route opens
no peek). Through the capture shim, make the fixture's draft setter silent
(see Gotchas), assign `o.handleSlash = ChatSession.prototype.handleSlash`,
`o.maybeAskNotificationPermission = () => {}` and a `sendToTargetDurably`
wrapper that hands slash text to `ChatSession.prototype.sendToTargetDurably`
and anything else to the fixture's own. Then type in the peek's textarea
(placeholder "Message in CPI print — Aug"): text stays in the box and parks
under `room:ops#cpi-print-aug`; `@` opens the member list inside the peek (ana
first); `/resolve` shows the slash list, the first Enter completes it to
`/resolve `, and the second sends `["ops","cpi-print-aug","/resolve"]`.
**Resolve CPI print — Aug** opens with focus in its note, the active view stays
`#ops`, and no toast fires. Block `n1207-peek-type-resolve` in
`run-artifacts/vomc-tools/steps-n1207.txt`.

*At the session seam.* On
`shell-fixture.html?view=room&alerts=quiet`, with the channel active and no
topic, assign `o.handleSlash = ChatSession.prototype.handleSlash` and
`o.maybeAskNotificationPermission = () => {}` (the capture shim's `__om` is
the raw target, which has neither), then call
`ChatSession.prototype.sendToTarget.call(o, "ops", "cpi-print-aug", "/resolve")`.
It returns `{kind: "handled", effectiveTopicId: null}`, the active view stays
`{kind: "room", name: "ops"}`, and **Resolve CPI print — Aug** opens with focus
in its note. With an empty topic id it toasts "/resolve works inside a
topic". **Cache-seeded room:** with `topics.inboxFor` answering null and
`topics.railViewFor` answering the inbox (so the topic is still found),
`roomActionAllowed` false and the creator someone else's, `/resolve` still
opens the prompt and toasts nothing (`lib/topic-resolve.ts:131-138`: no inbox,
no standing check). Driven 2026-12-06 by the kept step runner on both hosts
(`n1206-slash-resolve-target`, `n1206-slash-resolve-cache-seeded` in
`run-artifacts/vomc-tools/steps-n1206.txt`). There is no split pane to drive.
The "split pane" in the comment at `lib/session.ts:41606` names no component, and
the topic peek is the only composer with an explicit target
(`TopicPeekPane.tsx:942`). Its typed `/resolve` is covered above. Not driven: the
resolve itself against a store.

### Categories: order, move and alert mark (added 2026-11-19)

Since `6e8fc705`, `8c286fa9` and `12f1ea24` (rooms-client 0.120.0), a server's
categories have a stored order and an optional alert mark
(`session.categoriesFor`, `setSpaceCategories`, `lib/session.ts:26451`,
`:26464`). Categories render in the stored order, with unlisted names after
and empty pending categories last (`Sidebar.tsx:3875-3876`). Someone with
manage-server rights can do three things:

- drag a category header, which becomes `draggable` (`:5539`) onto a
  `[data-category-drop-gap]` (`:3984-3997`);
- use **Move to...** on the header menu (`126e2426`). Its flyout holds **Move
  up** and **Move down**, built by the same `adjacentMoveRows` helper as a
  channel's (`:884-899`). A move that cannot apply is left out, not greyed:
  the first category has no **Move up**, the last no **Move down**, and a lone
  category has no **Move to...** row. A move puts focus back on the header and
  announces **Moved category X to position N of M** (`:3944`);
- use **Mark as alert category**, still its own row. Since `4ed7d8e1` a marked
  category leaves the list, so its header menu goes with it. Bring it back with
  **Show in the sidebar** on the server's Alerts page (see
  [alerts.md](alerts.md)). **Unmark alert category** (`Sidebar.tsx:6199`) shows
  only where the category is still drawn in the list.

In the categories scene **Testing** is the alert category. The list is **Desk**,
**Research** and **Unsorted**, so **Research** now offers only **Move up** (live
on `/rooms/` 2026-12-29, `d1128-category-menu-rows`).

**Create Category** gains an **Alert category** checkbox, with the hint "Shows
the alert mark and how many of its channels are ringing." (`Modals.tsx:213-226`).
The tick is held in `om.chat.pendingAlertCategories`, and the first channel
that lands in the category writes the mark (`Sidebar.tsx:3896-3917`).

Since `126e2426` the root shell fixture seeds this itself:
`tools/visual/shell-fixture.html?view=room&channels=categories` has three
stored categories, **Desk** (ops, signals), **Research** (macro) and
**Testing** (equities, desk-admin; marked as an alert category), with
`categoriesFor`, `setSpaceCategories` and `spaceActionAllowed: () => true`
(`tools/visual/shell-fixture.tsx:2058-2070`, `:3533-3546`). A move rewrites
the stored order and the headers re-sort, with no init script. The cloud
fixture has no such seed and only a **Desk** category. Neither fixture's
other routes spell out `categoriesFor`, `spaceActionAllowed` or
`setSpaceCategories`. There the `Object.prototype` trick from the README
reaches all three. Pair it with the session-capture shim from
[message-actions.md](message-actions.md), so a write can repaint through
`__om.closeConfirm()`:

```bash
cat > "$SCRATCH/cats-stub.js" <<'JS'
(() => {
  const define = (k, v) =>
    Object.defineProperty(Object.prototype, k, { value: v, configurable: true, writable: true, enumerable: false });
  window.__cats = JSON.parse(sessionStorage.getItem("__cats") || "null");
  define("spaceActionAllowed", () => true);
  define("categoriesFor", () => window.__cats ?? []);
  define("setSpaceCategories", async (id, list) => {
    window.__cats = list; sessionStorage.setItem("__cats", JSON.stringify(list));
    window.__writes = (window.__writes || []).concat([JSON.parse(JSON.stringify(list))]);
    window.__om?.closeConfirm?.();
    return true;
  });
})();
JS
agent-browser --init-script "$SCRATCH/session-capture-shim.js" --init-script "$SCRATCH/cats-stub.js" open about:blank
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=room&alerts=board&channels=groups')"
```

What `?channels=categories` shows (driven 2026-12-29 on `/rooms/`):

- The headers read **Desk**, **Research**, **Unsorted**. **Testing** is an alert
  category, so its header and channels are not in the list since `4ed7d8e1`: the
  **Alerts** row above the list stands for them.
- The **Desk** menu reads: Mark As Read, Collapse Category, Mute Category,
  Notification Settings (since `c145ff65`, re-driven 2026-12-04), Edit Category
  Permissions, **Move to...**, **Mark as alert category**, Create Channel in
  Desk. No **Move category up** or **Move category down**
  row is left. Its **Move to...** flyout holds only **Move down**.
- **Research** is the last one drawn, so it has only **Move up**.
- **Move to...** › **Move down** on **Desk** re-sorts the headers to
  Research, Desk. Focus lands on the **Desk** header, and the live region reads
  **Moved category Desk to position 2 of 2**. Only drawn categories count; the
  stored order is Research, Desk, Testing (`n1229f-category-move`).
- **Mark as alert category** on **Research** takes the header and **macro** out
  of the list. To undo it, open the **Alerts** row and choose **Show in the
  sidebar** in the system's menu.

A lone category, driven 2026-12-20 on `/chat/` (`d1128-category-menu-chat`).
The `cats-stub.js` seed is `[{name:"Desk"}]`, put in `sessionStorage`, and the
fixture is then opened again (not reloaded; see the README on `/chat/`
reloads):

- The only header is **Desk**.
- Its menu reads Mark As Read, Collapse Category, Mute Category, Notification
  Settings, Edit Category Permissions, **Mark as alert category** and Create
  Channel in Desk.
- There is no **Move to...** row, because neither move could apply.

What the stubs showed (driven 2026-11-19 on both hosts, before `126e2426`
merged the two Move rows):

- The headers read `draggable="true"`. Only `/rooms/` with `channels=groups`
  has two categories (**Desk**, 3 channels, and **Testing**, 2). The cloud
  fixture has only **Desk**.
- **Mark as alert category** writes `[{name:"Desk",alert:true},
  {name:"Testing",alert:false}]`. Until `4ed7d8e1` the header then gained
  `.category-alerts-mark` and **1 ringing**. Now the category leaves the list. The
  mark is drawn only where the server's Alerts page cannot open
  (`Sidebar.tsx:5568`).
- **Create Category** from the server menu (`.sidebar-server-menu-trigger`)
  shows the **Alert category** checkbox. Name it `Pager`, tick the box and
  press **Create Category**. The result is an empty **category Pager, empty**
  header, and `om.chat.pendingAlertCategories` is `{"s1":["Pager"]}`. Without
  the stubs the checkbox is absent.

Still `live verification pending`:

- a real drop;
- the mark written when a first channel lands in a pending alert category;
- another viewer's rename or delete landing at once (`d8d296b9`, via
  ROOMS_REORDERED);
- a refused rename keeping its collapse state;
- the old-store fallback (`categoriesFor` answering `undefined`).

These need a store session or more fixture seams.

### Edit Category Permissions and the channel sync line (added 2026-11-28)

Since `4b377801` (rooms-client 0.126.0), a category header's menu offers
**Edit Category Permissions** to someone with manage-server rights on a
real category (`Sidebar.tsx:6109-6111`, `:6253-6264`; the dialog mounts at
`:6554`). It opens a dialog (`settings/CategoryPermissionsModal.tsx:31`):

- The title is **Edit Category Permissions**, with "Who can see the channels
  in X."
- It counts the channels that follow the category: "N channel(s) follow(s)
  this category and take(s) this list.", or "No channels follow this
  category yet." Then "Channels with their own list keep it." or "N
  channel(s) have their own list and keep it." (`:191-198`). Then "Docs
  already filed in these channels stay readable to the whole server."
  (`:200`).
- The access card below is the same `settings/AccessListEditor.tsx` that a
  channel's Access page uses: the **Private category** switch, roles and
  members, the picker and the self-lockout warning.
- Turning **Private** on puts you in the list, so it never locks you out by
  default. An empty private list blocks **Save** with "An empty list would
  open these channels to every server member…" (`:91`, `:243-247`). **Save**
  is disabled until something changes (`:257`).
- Load and save go through `lib/category-access.ts` (`loadCategoryAccess`
  `:46`, `saveCategoryAccess` `:56`), outside `ChatSession`. They call
  rooms-client's `getSpaceCategoryAccess` and `setSpaceCategoryAccess` with
  `session.socialConfig()`: `GET /spaces/<id>/categories/access?name=<cat>`
  and `PATCH /spaces/<id>/categories/access`. A save toasts **Saved
  permissions for X** (`:134`) and closes the dialog.

A channel's Access page shows the matching sync line; see
[settings-and-appearance.md](settings-and-appearance.md), "The channel's
category sync line".

The fixtures answer `socialConfig()` with `{}`, so the dialog's load fails
until it is stubbed. Through the session-capture shim, set
`__om.socialConfig = () => ({ apiUrl: location.origin, apiKey: "k" })` and
replace `window.fetch` at run time for `/categories/access` URLs; it is read
at call time, so no init script is needed. On `/chat/` also set
`__om.spaceActionAllowed = () => true`, which shows the item on the **Desk**
header (no Move rows there, because the cloud fixture stores no
categories). The step block is `d1128-category-permissions-save` in
`run-artifacts/vomc-tools/steps-delta-1128.txt`.

Driven 2026-11-28 on both hosts (`/rooms/` with `?channels=categories`,
`/chat/` with the shim stub):

- With a fetch answer of two synced rooms and no lists, the dialog reads "2
  channels follow this category and take this list. Channels with their own
  list keep it. Docs already filed in these channels stay readable to the
  whole server." **Save** is disabled and **Private category** is off.
- With one synced and one own-list room, it reads "1 channel follows this
  category and takes this list. 1 channel has its own list and keeps it."
  (`/rooms/`, with the **traders** role listed; on **Testing** until
  `4ed7d8e1` took it off the list, on **Research** 2026-12-29).
- Turning **Private** on lists **kyle @kyle YOU** under **MEMBERS · 1** and
  enables **Save**. **Save** sends `PATCH /spaces/s1/categories/access` with
  `{"name":"Desk","allowedRoleIds":null,"allowedUserIds":["u1"]}`, toasts
  **Saved permissions for Desk** and closes the dialog.
- The dialog sent two GETs on open on both hosts. Not traced; most likely
  the fixture's re-render, not a product gap.

Still `live verification pending`: the empty-list block (the private switch
always seeds you, so it needs your own row removed through the picker), a
refused save's 403 and 404 copy (`categoryAccessError`,
`lib/category-access.ts:37`), and a store's real counts.

### Reopening a chat lands on the earliest new message (added 2026-11-19)

Since `5d56fa9f`, reopening a channel or topic whose new messages arrive after
the cached tail scrolls just far enough to bring the NEW divider
(`[data-oldest-unread]`) and about 64 px of the first new message into view.
It never scrolls up and never past the bottom. It stops on reader input, and
after about 600 ms (`useCatchUpLanding` and `revealEarliestNew`,
`lib/tape-backfill.ts:638`, `:720`). The `/rooms/` fixture has a scene for
it (`372a371b`). `/chat/` has none:

```bash
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=room&alerts=quiet&scene=catchup&catchupRows=8&catchupMs=1500')"
agent-browser click '[data-row-key="room:signals"] .channel-row-identity'   # leave #ops
agent-browser click '[data-row-key="room:ops"] .channel-row-identity'       # come back
#   html[data-fixture-catch-up] = "pending", with a [data-tape-catch-up] placeholder
#   after ~1.5 s: "settled". [data-oldest-unread] sits inside the scroller and the
#   "new message 1: the earliest unread one…" row is visible.
```

Driven 2026-11-19 at `12f1ea24`. The divider sat 473 px down a 785 px tape,
the first new row was at 499 px, and the tape stopped 67 px short of the
bottom. `scene=live` is the control case. According to source, it appends
the same rows with no catch-up. It was not driven.


### Scroll to latest messages (added 2026-11-20)

When the tape is scrolled away from its bottom, a round **Scroll to latest
messages** button mounts at the lower right of the conversation
(`[data-scroll-to-latest]`, `ChatPane.tsx:2527`). It is not in the DOM while
the tape sits at the bottom.

```bash
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=room&alerts=quiet')"
agent-browser eval '(()=>{document.querySelector("[data-tape-scroller]").focus();return 1})()'
agent-browser press PageUp
agent-browser press PageUp
agent-browser eval '(()=>{const s=document.querySelector("[data-tape-scroller]"),b=document.querySelector("[data-scroll-to-latest]");return JSON.stringify({top:s.scrollTop,vis:b&&b.dataset.visible,label:b&&b.getAttribute("aria-label")})})()'
#   {"top":0,"vis":"true","label":"Scroll to latest messages"}
agent-browser click '[data-scroll-to-latest]'
#   scrollTop returns to its maximum (606 at 1440x900) and the button unmounts
```

Driven 2026-11-20 at `7e3f0cde` on `/rooms/` (frame 17).

### Jump to last read message, and Mark all as read (added 2026-11-22)

When your last-read position is older than the oldest message loaded, a pill
floats at the top of the conversation instead of the **NEW** divider
(`ChatPane.tsx:3161-3199`; the rule is `unreadDividerState`,
`lib/unread-divider.ts:102-124`). The pill is a `role="button"` named **Jump to
last read message** that reads "Unread messages", and it holds a second button,
**Mark read** (title **Mark all as read**). Clicking the pill, or pressing Enter
or Space on it, jumps to the last-read message. **Mark read** marks the channel
read without jumping, and the pill leaves.

The fixture never sets a read mark above its window, and its `jumpToSeq` and
`markRoomRead` do nothing visible, so seed the mark with an init script and
stub the two calls through the session-capture shim. Use `policy=off`: the
pill belongs to `ChatPane`'s tape only.

```bash
cat > "$SCRATCH/unread-mark-stub.js" <<'JS'
Object.defineProperty(Object.prototype,"unreadMarkSeq",{value:50,writable:true,configurable:true,enumerable:false});
JS
agent-browser --init-script "$SCRATCH/session-capture-shim.js" \
  --init-script "$SCRATCH/unread-mark-stub.js" open about:blank
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=room&alerts=quiet&policy=off')"
#   .unread-dock holds the pill; no [data-oldest-unread] divider (oldest loaded seq is 101, the mark is 50)
agent-browser eval '(()=>{const o=window.__om;window.__jumps=[];o.jumpToSeq=async(r,s)=>{window.__jumps.push([r,s]);return true};o.markRoomRead=(r)=>{o.rooms.get(r).unreadMarkSeq=null;o.closeConfirm()};return 1})()'
agent-browser click '[aria-label="Jump to last read message"] span'
agent-browser eval 'JSON.stringify(window.__jumps)'      # [["ops",50]]; the pill stays
agent-browser click 'button.unread-jump-ack'
#   .unread-dock is gone, the room's unreadMarkSeq is null, and __jumps did not grow
```

Driven 2026-11-22 at `4b6f42b4` on both hosts. The jump and the read
acknowledgement are the stubs above: the backfill to the last-read message and
the real read cursor need a store.

**The same mark in a channel that allows topics draws no pill.** With the stub
loaded, `?view=room&alerts=quiet` (the `TopicListView` stream) shows neither
the pill nor a divider: that view computes the same state
(`TopicListView.tsx:3157-3177`) and uses only its divider half. The 2026-11-21
attempt failed for this reason. Whether a topics channel should offer the pill
is a product question, recorded in the nightly report.

**Mark Unread, the effect.** With `policy=off` and this stub, the message
menu's **Mark Unread** moves the mark and the **NEW** divider
(`.new-divider[data-oldest-unread]`, `ChatPane.tsx:3090`) appears above that
message:

```bash
agent-browser eval '(()=>{const o=window.__om;o.markUnreadFrom=(room,seq)=>{o.rooms.get(room).unreadMarkSeq=seq-1;o.closeConfirm()};return 1})()'
#   right-click #msg-ops-107 (someone else's message: 14 menu entries), then Mark Unread
#   -> the divider "NEW" sits in #msg-ops-107
```

Driven 2026-11-22 on `/rooms/`. The stub stands in for the session's own
`markUnreadFrom`; the sidebar's unread count was not checked.

### Media and files (added 2026-11-20)

The header's **More channel actions** menu carries **Media and files** (or
**Topic media and files** inside a topic) since `7e3f0cde`. The dialog, its
doors and its recipe are in [conversation-media.md](conversation-media.md).

### A deleted topic's card (added 2026-11-26)

A topic's birth card in the channel tape ("<name> started a topic") reads as
deleted when `topics.topicRefState(room, id)` is `"deleted"`
(`MessageRow.tsx:1493`, `:1517`, `:1582`):
- The row gains `is-dead-ref`.
- The name is a plain `span.topic-created-name`.
- A `span.topic-created-dead` reads **deleted** (**unavailable** for a walled-off topic).
- The card body with **Jump in** and **Follow** is dropped.
- The row's label becomes "Topic <name>, topic deleted" instead of "Open topic <name>".

Since `1656f694` this survives a reload. The store marks the birth row
`topicCreated.deleted`; `topicBirthDeleted` (`lib/topic-lane.ts:190`) reads
the mark, and `topicRefState` checks it first (`lib/topics.ts:689`, wired at
`lib/session.ts:6260`). A topic deep link to it reads "This topic was deleted,
along with its messages." (`TopicListView.tsx:3549`). The topic intro hides
**Follow** for a deleted topic.

The fixtures' `topics` is a plain stub, so the reload path cannot run there.
Seed the state through the session-capture shim ([README.md](README.md), "Seed spelled-out keys with the session-capture shim"):

```bash
# shell-fixture.html?view=room&alerts=quiet with the shim init script
agent-browser eval '(()=>{const o=window.__om;o.topics.topicRefState=(r,id)=>id==="basis-desk-review"?"deleted":"live";o.version=Number(o.version)+1;o.closeConfirm();return 1})()'
agent-browser eval '(()=>{const r=document.querySelector("[data-topic-created=basis-desk-review]");return JSON.stringify({dead:r.classList.contains("is-dead-ref"),flag:r.querySelector(".topic-created-dead")?.textContent,aria:r.getAttribute("aria-label")})})()'
#   before the seed: dead false, aria "Open topic Basis desk review"
#   after: dead true, flag "deleted", aria "Topic Basis desk review, topic deleted"
```

Driven 2026-11-26 at `0f3fd22c` on both hosts. The `topicCreated.deleted`
mark after a reload is unit-tested only
(`packages/chat-ui/test/topic/birth-deleted.test.ts`). The intro's hidden
**Follow** and the deep-link copy were not driven.

`6014975c` names a topic that no topic list holds from its birth row
(`topicBirthName`, `lib/topic-lane.ts:161`, as `session.topicName`'s last
fallback). Before that commit the header, the intro and the composer
placeholder read `topic:<id>`. Every fixture topic is in the fixture's list,
and the fixture's `topicName` is the inert stand-in, so this is
unit-tested only (`packages/chat-ui/test/topic/title-fallbacks.test.ts`).
Live verification pending.

### Channel peek empty, unread and failed states (added 2026-11-29)

Route on both hosts: `shell-fixture.html?view=room&policy=off&alerts=quiet`,
with the session-capture shim (`vomc-tools/init/shim.js`, which exposes the
session as `window.__om`; the runner adds `init/people.js` with it). Under the
default topics policy the fixture's unread topic rows fill the peek, so these
states need `?policy=off`. Stub `__om.peekChannel` with one function that
answers from a mode flag, then hover each row:

```bash
agent-browser eval '(()=>{const o=window.__om;window.__peek={mode:"empty"};o.peekChannel=async(room)=>{const m=window.__peek.mode;if(m==="fail")throw new Error("peek failed");if(m==="unread")return {room,mode:"unread",newCount:4,messages:[],moreCount:0,hasMore:false};return {room,mode:"caught-up",newCount:0,messages:[],moreCount:0,hasMore:false,...(m==="nothing"?{emptyChannel:true}:{})}};return "stubbed"})()'
agent-browser hover '[data-row-key="room:macro"]'          # wait 1.5 s
#   .channel-peek aria-label "Preview of macro", .channel-peek-count "You're caught up",
#   .channel-peek-empty "No preview available.", .channel-peek-more "Open # macro"
agent-browser mouse move 900 700                           # wait 700 ms: no .channel-peek left
# mode "nothing", hover room:signals
#   "Nothing to preview here yet.", no .channel-peek-more
# mode "unread", hover room:equities
#   count "4 new since you last read", door "4 unread · open # equities"
# mode "fail", hover room:desk-admin, wait 2.5 s
#   "Couldn't load this preview.", door "Open # desk-admin"
```

The recipe moves the pointer off and waits between rows, and the popover is
gone each time before the next hover. Driven 2026-11-29 at `49bc8c00` on `/rooms/`
and `/chat/`, identical on both. Every answer is the stub's; the real
`peekChannel` fetch and its retry were not driven.

### Focus is clear (added 2026-11-29)

Route on both hosts: `shell-fixture.html?view=room&alerts=quiet&policy=off`,
with the session-capture shim. Neither fixture spells out `setSidebarFocus`,
so stub it to write the pref, seed Focus on for `s1`, and repaint without a
reload:

```bash
agent-browser eval '(()=>{const o=window.__om;o.setSidebarFocus=(id,on)=>{localStorage.setItem("om.chat.sidebarFocus",JSON.stringify(on?[id]:[]));o.version=Number(o.version)+1;o.closeConfirm()};localStorage.setItem("om.chat.sidebarFocus",JSON.stringify(["s1"]));o.version=Number(o.version)+1;o.closeConfirm();return "seeded"})()'
#   [data-focus-empty]: .sidebar-focus-empty-t1 "Focus is clear",
#   .sidebar-focus-empty-t2 "5 channels, nothing needs you", .sidebar-focus-empty-link "Show all"
agent-browser click .sidebar-focus-empty-link
#   no [data-focus-empty], 5 [data-row-key^="room:"] rows, [data-focus-toggle] aria-pressed "false"
```

Driven 2026-11-29 at `49bc8c00` on `/rooms/` and `/chat/`, identical on both.
**Show all** calls `setSidebarFocus(spaceId, false)` (`Sidebar.tsx:5338-5340`);
the write is the stub's. The same seed under the default topics policy did
not show the empty state.

### A topic card's newest message from the topic list (added 2026-11-29)

Route on `/rooms/`: `shell-fixture.html?view=topics&alerts=quiet`, with the
session-capture shim. The fixture topic `offscreen-history` ("Bridge
incident, first pass") has no rows in the loaded window and no `lastEntry`.
`topics.inboxFor("ops").topicFor(id)` returns the live topic object, so set
`lastEntry` on it:

```bash
agent-browser eval '(()=>{const o=window.__om;const t=o.topics.inboxFor("ops").topicFor("offscreen-history");const base=o.rooms.get("ops").entries.find(e=>e.seq===104);t.lastEntry={...base,seq:9001,ts:Date.now()-120000,topicId:"offscreen-history",clientMsgId:"c9001",text:"Bridge incident first pass notes landed"};o.version=Number(o.version)+1;o.closeConfirm();return "seeded"})()'
#   on the page form, the "Bridge incident, first pass" card now reads "kyle Bridge incident first pass notes landed" and "2m ago"
```

Driven 2026-11-29 at `49bc8c00` on `/rooms/`, and 2026-11-30 on `/chat/` with
the same seed and result. A newer loaded row winning over `lastEntry`, and a deleted `lastEntry` being
skipped (`TopicListView.tsx:1061`), were not driven.

### A topic outside every list, named from its birth row (added 2026-11-30)

When a topic is not in any loaded topic list (a store with more than 200
topics, or one deleted), its name comes from the row that created it
(`metadata.topicCreated.name`, `lib/topic-lane.ts:161` `topicBirthName`) and
not `topic:<id>` (`lib/session.ts:24722` `topicName`, `6014975c`). The topic
view reads that name through `session.topicName` (`TopicListView.tsx:456-458`).
The fixture's `topicName` is the inert stand-in, so route it through the
page's own helper with the session-capture shim.

Route on `/rooms/`: `shell-fixture.html?view=room&topics=on&alerts=quiet`.

```bash
agent-browser eval '(async()=>{const o=window.__om;const m=await import("/rooms/packages/chat-ui/src/lib/topic-lane.ts");const id="c72f56a3e1b24d07";const r=o.rooms.get("ops");const t=r.entries.find(e=>e.seq===104);r.entries=[...r.entries,{...t,seq:995,ts:Date.now(),clientMsgId:"c995",text:"started a topic",metadata:{topicCreated:{topicId:id,name:"Born outside the list"}}}];o.topicName=(room,topicId)=>{const ib=o.topics.inboxFor(room);const row=ib&&ib.topicFor&&ib.topicFor(topicId);return (row&&row.name)||m.topicBirthName(o.rooms.get(room)&&o.rooms.get(room).entries,topicId)};o.version=Number(o.version)+1;o.closeConfirm();return 1})()'
#   topicBirthName reads "Born outside the list"; the topic is in no topic list
agent-browser eval '(async()=>{await window.__om.openRoom("ops","c72f56a3e1b24d07");return 1})()'
#   breadcrumb "#ops / Born outside the list", the topic heading "Born outside the list",
#   aria-labels "Topic Born outside the list in ops", composer placeholder "Message in Born outside the list";
#   no "topic:c72f56a3" and no "unknown topic" anywhere
```

Driven 2026-11-30 at `49bc8c00` on `/rooms/` in the block
`n1130-topic-birth-name`, frame `04-topic-birth-name-rooms.png` of
`vomc-nightly-20261130/r1`. This proves the helper and the consumers that read
`topicName`. The session's own `topicName` was not run: a shim stood in for
it, built on the same helper. Not driven: `/chat/`, the draft-context chip
(it needs `agentDraftContext`), and a store with more than 200 topics.

### The Resolved view and Load more (added 2026-12-01)

**This is the page form.** Since `4ed7d8e1` a desktop window draws the topic
column, which has none of these handles. Set the viewport to 900x900 first (or use
a phone). At 900 px on 2026-12-29: chips All, Unread 6, Following, Resolved; "6
open · 13 resolved"; 13 rows (`n1229f-page-form-shelf`). In the column the same
seed gives **Resolved** with 13 rows by month, six with **Reopen**, and 12 after
one (`n1229-shelf-column`).

The topic LIST is a separate route from the channel stream: open it with
`?view=topics` (the fixture routes `{kind:"room", name:"ops", topicList:true}`,
`tools/visual/shell-fixture.tsx:3079-3080`). `?view=room&topics=on` opens the
stream and has no filter chips. `?shelf=mixed` (`:2614-2754`, `/rooms/` only)
adds twelve resolved topics across November and October, some created by the
viewer, and takes the pin right away so only the creator rule decides
**Reopen** (`roomActionAllowed`, `:4298`).

```bash
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=topics&shelf=mixed&alerts=quiet')"
#   [data-topic-view-filter]: All (pressed), Unread 6, Following, Resolved; group "Filter topics"
#   [data-topic-count]: "6 open · 13 resolved"; the All view's fold reads "Resolved (13)"
agent-browser click '[data-topic-view-filter="resolved"]'
#   13 [data-topic-shelf-row], month heads November / October / Earlier (.topic-shelf-month),
#   no open cards, count "13 resolved"
```

- **Rows** (`TopicShelfRow`, `TopicCard.tsx:438`): the open button is named
  "Closed topic <name>, …, resolved <date>"; `[data-topic-shelf-menu]` is
  "Actions for closed topic <name>"; `[data-topic-shelf-reopen]` exists only
  when the viewer may resolve the topic (`canResolveTopic`,
  `lib/topic-resolve.ts:49`: creator, pin right, tagged user or role, or a
  private-topic member) and is `visibility: hidden` until hover or focus.
  Under `?shelf=mixed`, six rows offer **Reopen** and seven do not (including
  the base "Bridge drain postmortem", which has no creator and no date).
- **Date column** (`styles.css` `.topic-shelf-row` grid `minmax(0,1fr) 5rem
  auto`, `.topic-shelf-date` `margin-left:auto`): the dates share one RIGHT
  edge. Their left x varies with the text ("Nov 8" against "Nov 27"), so
  compare right edges. Rows with and without **Reopen** stand the same height.
- **Reopen** calls `session.topics.resolveTopic(room, id, false)`; the fixture
  sets `html[data-fixture-topic-resolved="<id>:false"]`, the row leaves, the
  count drops by one, and the view stays on **Resolved**.
- **A–Z** or **Unread first** (`SELECT [data-topic-sort] name`) drops the month
  heads. Search (`[data-topic-filter]`) stays inside the shelf: "dragonfly" →
  one row, "1 matching"; no hit reads "No resolved topics match “…”."
- **Load more** (`[data-topic-load-more]`, `TopicListView.tsx:1602-1614`)
  shows only in the Resolved view while `pages.canLoadMore(room)` or
  `pages.loading(room)`. With a truncated list the count reads "13 resolved
  loaded" and the banner "Showing the 13 resolved topics loaded. There may be
  more; load more at the end of the list. Search covers these; …". The real
  `loadMore` re-reads the room's topics once with a limit of 500 instead of 200
  (`lib/topic-pages.ts`), with no cursor, and the button never returns for that
  room. The fixture hydrates `truncated:false` and has no `topics.pages`, so
  seed both through the shim:

```js
(()=>{const o=window.__om;const ib=o.topics.inboxFor("ops");window.__lm=[];let busy=false;ib.truncated=true;
 const rp=()=>{o.version=Number(o.version)+1;o.closeConfirm();};
 o.topics.pages={canLoadMore:()=>ib.truncated===true,loading:()=>busy,
   loadMore:async(r)=>{window.__lm.push(r);busy=true;rp();await new Promise(s=>setTimeout(s,900));busy=false;ib.truncated=false;rp();return true}};
 rp();return "seeded"})()
```

  Pressing **Load more** shows "Loading..." (disabled) and records `["ops"]`;
  when it lands, the button and banner go and the count reads "13 resolved".

Driven 2026-12-01 on `/rooms/` (all of the above) and on `/chat/`, where the
cloud fixture has no `shelf=` scene: **Resolved** lists one row, "Bridge drain
postmortem", with **Reopen** (the cloud `roomActionAllowed` answers true) and
no date. The real `loadMore` read is unit-tested in
`packages/chat-ui/test/topic/store.test.ts`, and its failure toast ("Couldn't
load more topics. Try again.") in `packages/chat-ui/test/topic/list-behavior.test.tsx`. The recipe is
`run-artifacts/vomc-tools/steps-n1201.txt`.

### The OP chip (added 2026-11-29)

Route on both hosts:
`shell-fixture.html?view=topic&topic=cpi-print-aug&alerts=quiet`, with the
session-capture shim. Fixture topics carry no `createdByUserId`, so no row
wears the chip until you seed it on the live topic object. Memoised rows do
not repaint on a version bump, so remount the topic with `openRoom`:

```bash
agent-browser eval '(async()=>{const o=__om,t=o.topics.inboxFor("ops").topicFor("cpi-print-aug"),w=(ms)=>new Promise(r=>setTimeout(r,ms));t.createdByUserId="u1";await o.openRoom("ops");await w(500);await o.openRoom("ops","cpi-print-aug");await w(800);const c=document.querySelector(".op-chip");return JSON.stringify({text:c?.textContent,aria:c?.getAttribute("aria-label"),title:c?.getAttribute("title"),n:document.querySelectorAll(".op-chip").length})})()'
#   {"text":"OP","aria":"original poster","title":"Original poster: started this topic","n":1}
```

Read `[data-message-row]` rows for `.op-chip`: before the seed neither topic
row has it; with `u1` only kyle's row (seq 29) has it; with `u-om` only om's
row (seq 30); after `delete t.createdByUserId` and a remount, none. Driven
2026-11-29 at `49bc8c00` on `/rooms/` and `/chat/`, identical on both. The
topic peek pane's chip (`TopicPeekPane.tsx:720-722`) was not driven.

### Copied links in a new topic's intro (added 2026-12-16)

`composeAnchorProvenance` (`lib/topic-create.ts`) with `defangMentionTokens`
(`lib/mention-defang.ts`), run on both hosts (`n1216-topic-intro-defang`): a
source message "ping om://user/<id> and om://role/r-devops and @dax see
om://msg/ops/9" becomes "ping Nova and unknown role and dax see om://msg/ops/9"
under "From ana in #ops · om://msg/ops/104". So a new topic's intro notifies
nobody. The post itself was not driven.

### A cold open waits for its JOIN (added 2026-12-16)

`lib/lane-join-gate.ts`, both hosts (`n1216-lane-join-gate`): a waiter for a
room stays pending until `releaseLaneJoinWaiters(owner, room)` names that room,
and gives up by itself after 4 s (`LANE_JOIN_WAIT_CAP_MS`). With
`__om.topicHistoryLive = () => true`, the topic list asks `openTopicLane` for
`ops` (`n1216-topic-lane-seed`). The real JOIN and HISTORY order needs a
relay.

### Which read verb a row offers, as a rule (added 2026-12-18)

`readVerbsOffered` (`lib/mark-latest-unread.ts:81`) run as a module on both
hosts (`n1218a-read-verbs-table`): a topic with unread offers only **Mark As
Read**; a read topic with messages offers only **Mark As Unread**; a read topic
with mentions offers **Mark As Read**; an empty topic (`lastSeq` 0) offers
neither; a read topic whose alias has unread offers **Mark As Read**. The
sidebar count after a mark still needs a store.

### Mute for a while: the effect (added 2026-12-18)

The `/rooms/` shell fixture now spells out `setRoomAttention` and
`roomAttentionFor` with a local map (`tools/visual/shell-fixture.tsx:4472-4477`).
Wrap `__om.setRoomAttention` through the shim to record its arguments, then
right-click the `#ops` row (`[data-row-key="room:ops"] .channel-row-identity`),
pick **Choose how long to mute #ops** and **1h** (`n1218a-mute-duration-effect`).
The call is `("ops", "mute", <now + 60 min>)`, `roomAttentionFor("ops")` reads
`mute` and the row gets the `muted` class. **Unmute channel** in the same
flyout sends `("ops", "default")` and the class goes. The fixture's stub drops
the end time and `roomMuteUntilFor` answers `null`, so "Muted until HH:MM" on a
channel is not provable there. The `/chat/` fixture still answers `null` and has
no `setRoomAttention`.

### Saved messages in the Bookmarks panel (added 2026-12-18)

`?panel=bookmarks`, both hosts (`n1218a-bookmarks-populated`). Assign
`__om.bookmarks = {rows, settled: true, hasMore: false, loading: false}`, where
a row is `{roomId, seq, createdAt, event: {seq, text, senderId, sender:
{handle, username}, createdAt, visibility: "visible"}}`, then bump the version.
Each row reads "#ops · ana · <time> <text> remove" with
`data-scroll-anchor="bookmark:ops:<seq>"`. **remove** calls
`toggleBookmark("ops", <seq>)` and does not open the row. The console logs a
"Functions are not valid as a React child" error from a key the fixture leaves
inert; the rows draw anyway.

### Who may remove someone from a topic (added 2026-12-18)

`lib/topic-member-remove.ts` run as a module on both hosts
(`n1218a-topic-remove-rules`). In a public topic the creator and a holder of
`remove-member` may remove; a stranger may not. In a private topic
`remove-member` alone is not enough; `manage-room` is. Nobody removes
themselves. The confirm titles are **Remove from topic?** and **Remove from
private topic?**; the body starts "ana leaves this topic's member list and";
confirming calls `removeTopicMember("ops", "t1", "u2")`, and a refusal toasts
"Remove failed: …" as a warning. The member-panel door is still pending (see
the inventory).

### Set a topic's index doc (added 2026-12-18)

Both hosts (`n1218a-index-picker-apply`). Stub `__om.setTopicIndexDoc` and
`__om.closeDocIndexPicker`, then assign `__om.docIndexPicker = {room: "ops",
topicId: "funding-flip"}` and bump the version. The picker lists **None**,
`Journal/2026/2026-08-07.md`, `plans/rotation.md` and `runbook.md`. Picking
`runbook.md` calls `setTopicIndexDoc("ops", "funding-flip", "d2")` and closes the
picker.

### The Focus toggle writes (added 2026-12-18)

Both hosts (`n1218a-focus-toggle-writes`). Stub `__om.setSidebarFocus` with a
function that calls the real `writeSidebarFocus` from `lib/prefs.ts` and
repaints. A click on `[data-focus-toggle]` sends `("s1", true)`, writes
`om.chat.sidebarFocus = ["s1"]`, sets `aria-pressed="true"` and the label
**Focus on: show all channels**, and cuts the tree from 26 to 16 rows on
`/rooms/` (25 to 15 on `/chat/`). A second click sends `("s1", false)`, writes
`[]` and restores every row. ⌘⇧F was not pressed.

### Continue there (added 2026-12-18)

Both hosts (`n1218b-handoff-continue`). Seed `__om.topicHandoffs = new
Map([["ops", {topicId: "cpi-print-aug", at: Date.now()}]])`, set
`branched: {count: 2}` on the `cpi-print-aug` birth entry's `topicCreated`
(assign a new `entries` array) and record `__om.continueInTopic`. The banner
reads "This conversation continues in CPI print — Aug" with **Continue there**;
pressing it calls `continueInTopic("ops", "cpi-print-aug")`. The real
`ChatSession.prototype.continueInTopic`, run on a small context, deletes the
handoff and calls `openTopicPeek("ops", "t1")`. The fixture banner stayed up
after the stub deleted the handoff; that was not traced.

### Open a flagged row and the 50-flag cap (added 2026-12-18)

Both hosts (`n1218b-revisit-open-and-cap`). Flag through `toggleRevisit` from
`lib/revisit.ts` and stub `__om.knownRoomLabel`, `__om.topicName`,
`__om.openRoom` and `__om.topics.topicRow`. The list reads "Open #ops, flagged
2h ago", "Open CPI print in #ops, flagged 2m ago" and "Open #signals, flagged
now ago". Without the `topicRow` stub the topic is missing: a flagged topic that
its channel's loaded topic list does not hold is dropped
(`SidebarRevisitList.tsx:38`), and the fixture's `topics` has no `topicRow`. Pressing a row calls `openRoom("ops")`. After 50 flags, **Mark to
revisit** on another channel toasts "You can flag up to 50 channels and topics.
Clear one with Done revisiting first." as a warning; `toggleRevisit` returned
47 `marked` and 13 `full` for 60 tries on top of three flags.

### A topic's name from its birth row: the session method (added 2026-12-18)

`ChatSession.prototype.topicName` (`lib/session.ts:24722`) run on a small
context on both hosts (`n1218c-topic-name-real-method`): with no list row it
returns the birth row's name ("Born outside the list"); a list row's name wins
("Row wins"); with no birth row, no room, or another topic id it returns
`null`.

### Earlier messages that fail to load (added 2026-12-25)

When an older page fails, the top of the tape offers "Couldn't load earlier
messages. Retry" (`ChatPane.tsx:2078`, `:3312`). Driven 2026-12-25 on both hosts
(`n1225-history-retry`): `&bulk=200`, make `__om.loadOlder` answer `"failed"`,
scroll the tape to the top. Answer `"ok"` and press Retry: the page is asked for
again and the line leaves. The stub does not repaint, so bump the version after
the retry; the real session emits by itself.

### Sort Browse channels; search and sort the topic list (added 2026-12-26)

Driven 2026-12-26 on both hosts (`steps-n1226d.txt`, `-f`).

- **Browse channels** (`BrowseChannels.tsx:50-55`, `:415-426`, `:489`,
  `n1226-browse-sort`): on `?view=channels`, **Activity**, **Online**, **Recent**
  and **Name** each mark themselves current. **Name** puts each category in A to Z
  order. The fixture's data gives the same order under the other three, so what
  they sort by is not proved. A search with no match reads "No channel matches
  that." Desktop rows carry no `data-browse-row`; read `.browse-board .browse-name b`.
- **The open topic list, page form** (`TopicListView.tsx:1815`, `:1884`,
  `n1226-topic-search-sort`; at desktop width the box is **Find a topic**, the third
  sort reads **A to Z** and there is no count): on `?view=topics&topics=on`, `[data-topic-sort]` takes
  `recent`, `unread` and `name`, and **Search topics by name** with `CPI` leaves one
  card and "1 matching". `recent` and `unread` give the same order on the fixture.

### Follow from a topic's intro, and jump to where it branched (added 2026-12-26)

`TopicIntro.tsx:61-66`, `:181-222`, `n1226-topic-intro-follow-branch`, both hosts. On
`?view=topic&topics=on` the intro's button reads **Following**; pressing it reads
**Follow** and writes `cpi-print-aug:default`. When the write throws, the toast is
"Follow failed: <reason>". With `metadata.topicCreated.branched` seeded on the
topic's birth row, **Branched from this channel** calls `jumpToSeq("ops", 3)`.

### Open a saved message, and act on the topic inbox (added 2026-12-26)

Driven 2026-12-26 on both hosts (`steps-n1226e.txt`).

- **Bookmarks** (`n1226-bookmark-open`): pressing a saved row opens the room and
  jumps to its message (`data-message-jump="101"`). A deleted one reads "Message
  unavailable". **Load more** asks for the next page.
- **Topic inbox** (`TopicInbox.tsx:314`, `:401-490`, `n1226-inbox-dismiss`), mounted
  alone over a stand-in inbox: **Dismiss invitation** marks its notification read and
  the row leaves. **Mark ... read** sends the ack for that topic, and the panel then
  reads "You're all caught up". No relay answered.

### A topic is deleted while you are in it (added 2026-12-26)

`lib/session.ts:9666`, `n1226-topic-deleted-frame`, both hosts. The real
`handleFrame` was called with a `TOPIC_UPDATED` deleted frame on a small context.
The topic's messages leave the channel (rows 1 to 3 become 1 and 3), its draft is
dropped, and a person who was viewing it returns to the channel with "⌗ funding was
deleted". Someone elsewhere gets no toast. The frame was hand-made, not a relay's.

### Old and alias addresses (added 2026-12-26)

`src/lib/routing.ts:201-229`, `n1226-alias-bookmarks`, `/rooms/`. `parseHash` still
answers `#/friends`, `#/channels`, `#/library/shared`, `#/library/journal` (the
Library, with no lens) and `#/connections/message-requests` (Requests, filtered to
messages); an unknown address answers null. This proves the parser only. `/chat/`
uses paths and has no `parseHash`.

### When a topic change is refused (added 2026-12-27)

- **Follow** (`n1227i-topic-follow-refused`, both hosts), **Add people**
  (`TopicAddPeoplePopover.tsx:122`, `n1227d-topic-add-refused`, `/rooms/`; "Add failed:
  …", and the popover stays open) and **Reopen** (`TopicListView.tsx:1300`,
  `n1227d-topic-reopen-refused`, `/rooms/`; "Reopen failed: …", and the topic stays in
  **Resolved**) each toast the reason.
- **The Quiet topics list is not remembered.** The saved preference
  (`om.chat.sidebarQuietTopics`) is gone since `4ed7d8e1`. See the next section.

### The sidebar since the conversation-only list (added 2026-12-29)

`4ed7d8e1`, `lib/sidebar-sections.ts`, `Sidebar.tsx:1692-1829`,
`steps-n1229d.txt`. The list now holds conversations only.

- **Rows that keep their place** sit above the list: the red-alerts channel, the
  deploy log and **Alerts**. See
  [red-alerts-and-deploy-log.md](red-alerts-and-deploy-log.md) and
  [alerts.md](alerts.md), "A server's Alerts page".
- **Unsorted** holds channels with no category. It is last and it folds.
- **Quiet topics N** in the bottom rail (`[data-quiet-topics-row]`) swaps the
  channel list for a list of quiet topics by channel, with a close button. It is
  closed again after a reload, and hidden while **Focus** is on.
- **The quick switcher** opens on **Recent**: up to five topics, then three
  channels. Typed words match in any order. Channels in alert categories come last,
  under an **Alerts** divider.

Driven 2026-12-29 on `/rooms/`; the topic rows, **Recent** and the deploy row also
on `/chat/`. The rest of `/chat/` was not driven.

## Gotchas

- **Typing in the topic peek composer blanks both fixtures unless the draft
  setter is silenced** (found 2026-12-06, traced 2026-12-07). It is a fixture
  loop, not a product bug. Both shell fixtures' `setComposerDraftText` calls
  `emit()`, which bumps the fixture version and notifies every subscriber
  (`tools/visual/shell-fixture.tsx:4353-4357`, `:1887-1890`; the `/chat/` twin
  `apps/cloud/tools/visual/shell-fixture.tsx:2084`). The peek passes a new
  `target` object on every render (`TopicPeekPane.tsx:934-943`), so Composer's
  write-through effect (`Composer.tsx:2583-2625`) re-runs on every render, and
  after the first keystroke it calls the setter again: "Maximum update depth
  exceeded" and an empty `#root` on the first character (reproduced on both
  hosts, block `n1207-peek-loop-repro`). The real `ChatSession`
  `setComposerDraftText` only writes its map and schedules a save; it notifies
  nobody (`lib/session.ts:41346-41376`, `:41043-41068`). Stub it after load
  through the shim, before typing:
  `const d=new Map();__om.setComposerDraftText=(k,t)=>{d.set(k,t)};__om.composerDraftText=k=>d.get(k)??"";__om.version=Number(__om.version)+1;__om.closeConfirm()`.
  Typing in the main composer never looped: it passes no `target`.

- **Empty states need `?policy=off`.** Under the default topics policy every
  room's inbox carries the fixture's unread topics, so the channel peek fills
  with topic rows and Focus always has something to show. The peek's empty
  states and **Focus is clear** only appear with `?policy=off` (2026-11-29,
  both hosts).
- **"Hide this channel's topics" is a `title`, not an `aria-label`.**
  `find role button click --name "Hide this channel's topics"` resolves it, but
  `button[aria-label="Hide this channel's topics"]` matches nothing. After the
  click the first channel's button reads `title="Show this channel's topics"`
  with `aria-expanded="false"` (`Sidebar.tsx:3531`); assert on `[title*="this
  channel"]` (re-measured 2026-11-02 on both hosts).
- **`panel=members` on a public topic blanks the whole shell, on both hosts.**
  `?view=topic&topic=cpi-print-aug&panel=members&topics=on` leaves `#root`
  empty. The thrown error, read on `/rooms/`, is `session.topicFollowers(...)?.then is not a
  function` (`RightPanels.tsx:1499-1500`): the fixtures never stub
  `topicFollowers`, so the call answers `INERT`, whose `then` is not a
  function. No error boundary wraps `MemberList`. The same effect line was in
  `cdfb1b0f`, so this predates `2a49cebf`; it is a fixture gap, not that
  commit's regression. Use the private `basis-desk-review` seed for roster
  work.

- **`?room=` is ignored on `?view=room`.** It only applies to
  `?view=public`. `?view=room&room=btc` silently lands on `#ops`, and a
  screenshot captioned "btc" would be wrong.
- The rail renders the **same three topic titles under every channel**. That is
  fixture seeding, not a bug — do not report it, and do not use topic title
  alone to identify which channel you are in.
- `?alerts=` defaults to firing. Without `alerts=quiet` an app-wide strip sits
  above the content card and every vertical measurement below it shifts.
- Topic rows are `treeitem`, not `button` or `link`. `find role button` will not
  match them. **This includes the "Find a topic, N open" row** —
  it looks like a button and is not one, and `find role button` fails on it
  with "none match name".
- **The topic-count control is no longer a control.** It used to be a `button`
  named `6 open topics. Cycle topic rows` that cycled hidden → yours → all.
  `#781` deleted the whole cycling feature — `cycleTopicList`, `TopicListMode`
  and the persisted `topicsAllOpen` state went with it. What is left is a plain
  `<span class="channel-topic-cycle" data-channel-topic-count title="6 open
  topics">`: no role, no `aria-label`, not focusable.
  `find role button --name "6 open topics. Cycle topic rows"` now fails with
  "none match name". Read the `title`, or the `[data-channel-topic-count]`
  attribute, if you need the count. "Hide this channel's topics" is a separate
  control and still works.
- The header has no Alerts control. The old beacon `button` (`Alerts: nothing
  firing`, `Alerts: 3 feeds are ringing`) has not mounted since `dc6a9a47`:
  nothing imports `AlertsBeacon` except the board, for a width constant
  (`AlertsBoard.tsx:53`). This file listed the beacon as a fourth header
  mechanism until 2026-11-22. Alerts are reached through the strip, the board
  and the sidebar rows; see [alerts.md](alerts.md).
- **The channel is drawn by one of two tapes, and they differ.** In a channel
  that allows topics (the fixture default), `TopicListView` draws the stream:
  `?view=room` shows 16 rows, without the topic posts. With `?policy=off`,
  `ChatPane` draws its own tape and shows all 21. The **Jump to last read
  message** pill and the cashtag teach chip exist only on `ChatPane`'s tape
  (driven 2026-11-22), so look for them with `policy=off`.
- **The dock's panel buttons rename themselves.** Each is `"Members"` when that
  panel is shut and `"Close Members"` when it is open — `RightPanels.tsx` builds
  the name as *closes ? "Close " + label : label*. The container classes do
  **not** move with state, whatever an older reading of this file said:
  `.right-panel-dock-standalone > nav.right-panel-dock` is nested and present
  in both states at desktop width, because `#715` hoisted the dock into
  `ConversationRightRegion` where it renders unconditionally. The bare `nav`
  without its wrapper appears only under the mobile overlay
  (`RightPanels.tsx:273`), which is a viewport distinction, not an open one.
  Drive the stable hooks —
  `[data-slot-tab="members"]` and `[data-slot-tab="library"]`, reading
  `aria-pressed` for which panel is open. That pair still works: clicking
  Members flips `aria-pressed` to `true`, renames the button, and puts a
  `.right-panel-drawer` on screen.
- **The dock's collapse toggle is dead in this lane, and lies about its state.**
  It reads `"Collapse panel"` even with the panel plainly shut, `"Expand panel"`
  never appears, `aria-expanded` is not rendered at all, and clicking it changes
  nothing. Do not build a proof on it and do not report it as a product bug.

  `#715` rebuilt the toggle around a right *region* that stays open while the
  panel collapses, so the label now keys on `session.rightRegionOpen()`
  (`RightPanels.tsx:266`) rather than on whether a panel is open. `#715` added
  that seam and `#735` swapped its body to route through `rightRegionTenant`,
  which is why a docked note counts as open and a topic peek does not. The
  fixture stubs none of `rightRegionOpen`, `collapseRightRegion` or
  `expandRightRegion`, so all three fall through to the `INERT` proxy: truthy
  for the label, a no-op for the click, and not a boolean — which is why React
  drops `aria-expanded` instead of printing it. Spelling those three out in
  `tools/visual/shell-fixture.tsx` is what would fix it.

  The split within one dock is the useful lesson. Its panel buttons read
  `rightRegionTenant(session)`, which branches on `session.rightPanel` — a
  **field** the fixture spells out, so it yields real booleans and
  `aria-pressed` works. The toggle calls `session.rightRegionOpen()` — a
  **method** the fixture never mentions, so it yields `INERT`. Stubbed field
  versus unstubbed method, same component, opposite outcomes: when half a
  control works and half does not, that is the first thing to check.
- **The topic peek renders on both hosts, but each host needs its own URL.**
  Found and driven 2026-10-28 (maintenance) at `07f7d04c`, 1440×900:
  - **`/chat/`:** `shell-fixture.html?view=room&topics=on&peek=cpi-print-aug`
    mounts `[data-topic-peek="cpi-print-aug"]`, a 440 px pane beside the
    still-visible `Messages in stream` log, with its own log **Messages in CPI
    print — Aug** (2 rows) and the buttons **Previous topic**, **Next topic**,
    **Open topic and summon your om**, **Open full** and **Close the topic
    peek**.
  - **`/rooms/`:** the same query mounts nothing, because the hash router
    wipes the seed at boot. The fixture writes `#/room/ops`, and
    `src/lib/routing.ts:728-732` closes any open peek when the route equals the
    current view (the Browser-Back rule). Put the peeked topic in the hash
    instead: `shell-fixture.html?view=room&topics=on&peek=cpi-print-aug&alerts=quiet#/room/ops/topic/cpi-print-aug`.
    `routing.ts:714-727` keeps a peek whose topic matches the hash, so the
    pane mounts the same as on `/chat/`.
  - **On both hosts:** Escape closes the pane and returns the route to the
    parent room (`#/room/ops`, `/chat/room/ops`).
  - **Open full works on `/chat/` only.** There it promotes the peek to the full
    topic (heading `#ops/CPI print — Aug`, `/chat/room/ops/topic/cpi-print-aug`).
    The button (`TopicPeekPane.tsx:829-837`, accessible name **Open full**, title
    "Open this topic as the full view") calls `session.promoteTopicPeek`. Only
    the `/chat/` fixture stubs that (`apps/cloud/tools/visual/shell-fixture.tsx:1862`).
    The root fixture does not, so on `/rooms/` the call lands on `INERT`, and the
    pane stays open with heading `#ops`. Measured 2026-10-29 at `cdfb1b0f`, by
    role and by selector. This is a fixture gap, not a product fault; prove
    promotion on `/chat/`.

  Earlier passes recorded this as "renders nothing anywhere" because they only
  tried the bare query on `/rooms/`. The repo's own
  `tools/visual/topic-peek-drop.visual.ts` uses that bare URL, which explains
  its old failure. It was not run this pass. **Clicks that no longer peek:** a
  topic activity card in the stream, including its message count, always
  opens the full topic (`TopicActivityCard.tsx:159-171`). So
  `apps/cloud/tools/visual/topic-peek.visual.ts`, which clicks that count,
  reads as stale against source. It was not run either. In the fixture, the
  inbox panel's **Topic CPI print — Aug, followed** row did not open a peek on
  either host. Dedicated peek callers are the inbox (`TopicInbox.tsx:51-67`)
  and the to-dos panel.
- "Search or jump to…" in the sidebar is **inert** in the fixture. Clicking it
  opens nothing — confirmed live. But that is a fact about the *control*, not
  about the surface: **`?switcher=open` mounts the quick-switcher**
  (`shell-fixture.tsx:3746` seeds `palette`), and it comes up with real
  content — a `div.quick-switcher` carrying `role="combobox"`, an input
  placeheld `Search messages, or jump anywhere...`, and the empty state
  *"Nowhere recent yet. Type to search, or start with @, #, * or ."* with its
  PROTIP line beneath. So there **is** a switcher to drive here; it just does
  not open from the thing that looks like it opens it. Driven at `cd9f8c72`:
  fill the textbox `Search messages, or jump anywhere...` with `#mac`, and the
  listbox offers the macro topics; Enter jumps to
  `#/room/macro/topic/basis-desk-review` with the heading `#macro / Basis desk
  review`. Type through `find role textbox fill --name ...`; a CSS
  `[aria-label=...]` selector does not match, because the name comes from the
  placeholder.
- **Mark As Unread is gated by state, and the click is a no-op here.** The
  sidebar row menu (right-click a channel or topic `treeitem`) spells it
  **Mark As Unread**; the channel header menus spell it **Mark as unread**.
  Since `98e10d09` **Mark As Read** is gated the same way, so a menu shows
  one of the two, never both.
  Match case-insensitively. In the default dial-on fixture every channel row
  carries unread, so no channel row offers it; the fully read topic row
  `Funding flipped negative on Hyperliquid` does, and `CPI print — Aug` (3
  unread) does not. Load `?policy=off` to see it on channel rows and after
  `Mark as read` in `More channel actions`. **Mark as read** does not clear the
  seeded unread either: the fixture stubs `markRoomRead` and `markUnreadFrom`
  as `noop` (`shell-fixture.tsx:4166`, `:4312`). Prove the offer and its gating
  here, never the state change. That needs the daemon-pair lane.
  A synthetic `contextmenu` dispatched on the `treeitem` itself opens nothing;
  dispatch it on the row's `.channel-row-identity` span. A topic `treeitem` is a
  `div` whose only `button` is the hover **More options for <topic>** control
  (re-measured 2026-10-30 on both hosts). The topic row menu then lists Unfollow,
  Mute, Copy link, **Resolve <topic> (closes the conversation; the history
  stays)**, Open Topic, Import Folder..., **Mark As Unread** (only on a fully
  read topic), **Mark to revisit**, Rename, Create Doc from Topic, Set topic
  index... and Delete Topic. On **CPI print — Aug**, which has 3 unread, it
  lists 11 items without **Mark As Unread** (re-driven 2026-11-06 on `/rooms/`).
- **A panel button renames itself when open**, Library included: after the
  click, `Library` reads `Close Library` and `data-library-presentation` is
  `side`.
- The **Open World** row above `DESK` is inert here too. It renders as a
  `treeitem` in its own `tree`, but clicking it leaves the route on
  `#/room/ops` and mounts no canvas — the shell fixture never stubs the world
  session port. Drive that surface from its own harness instead
  ([open-world.md](open-world.md)).
- **The topics primer shows only while `topicsPrimerSeen` is unset.** Once a
  session dismisses it, every later load in that browser hides it. Clear
  `localStorage` before capturing the banner.

### Verification record

**Last verified:** 2026-12-29 (nightly maintenance). **Product commit:** `d311d7da` (GitLab origin/main; rooms-client 0.131.0, built from its release commit; seven commits past the previous record). **Scope:** New: **Unsorted**, the **Quiet topics** list, recents in the quick switcher and topic rows (`n1229-unsorted-heading`, `n1229-quiet-door-list`, `n1229-switcher-*`, `n1229-topic-rows-find-a-topic`), and keyboard focus inside **Move to...** (`d2-moveto-keys`, `/rooms/`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-28 apart from random values, dates, timing and the changes this guide now describes. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261229/r1/`.

**Previous record:** 2026-12-28 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-27 apart from random values, dates and timing. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261228/r1/`.

**Previous record:** 2026-12-27 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** New: refused follow and the remembered Quiet topics toggle on both hosts, refused Add people and Reopen on `/rooms/`; Alt+Up and Alt+Down on `/chat/`, and the Alt+Up fault from an empty message box on both hosts (`n1227i-topic-follow-refused`, `n1227d-topic-*`, `n1227d-quiet-toggle-persists`, `n1227o-channel-keys-focus`, `n1227q-alt-up-edits-last`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-26 apart from random values, dates and timing. **Limitations:** the new steps ran on recorded stubs, not a store or daemon. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261227/r1/`.

**Previous record:** 2026-12-26 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** New: Browse channels sort, topic list search and sort, a topic's intro, opening a bookmark, clearing the topic inbox, a deleted topic's frame and alias addresses (`n1226-browse-sort`, `n1226-topic-*`, `n1226-bookmark-open`, `n1226-inbox-dismiss`, `n1226-alias-bookmarks`; the alias step on `/rooms/` only). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-25 apart from random values, dates and timing. **Limitations:** the new steps ran on recorded stubs, not a store or daemon. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261226/r1/`.

**Previous record:** 2026-12-25 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; three commits past `3e0ac28e`). **Scope:** New on both hosts: retrying an older page that failed (`n1225-history-retry`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-24 apart from random values, timing and the differences named in the README pass note. **Limitations:** the new steps ran on recorded stubs, not a store or daemon. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261225/r1/`.

**Previous record:** 2026-12-24 (nightly maintenance). **Product commit:** `3e0ac28e` (GitLab origin/main; rooms-client 0.127.0; one Helm commit past `24f28b9b`). **Scope:** New on both hosts: a flagged topic's own row in the Revisit list (`n1218b-revisit-open-and-cap`, repaired). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195, run-owned lanes), because the Aside CLI could not connect to its local daemon: 835 block runs, every block of this guide included. Against 2026-12-23 no step failed; the nine readings that differed are random stand-in values, sampled panel-exit frames and other timings. Two blocks that first misread while three streams ran together matched when re-run alone. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261224/r1/`.

**Previous record:** 2026-12-23 (nightly maintenance). **Product commit:** `24f28b9b` (GitLab origin/main; rooms-client 0.127.0; 11 commits past `6abe757d`). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 to 18193, `/chat/` 18194 and 18195, openscape 18196, run-owned lanes), because the Aside CLI could not reach its local daemon: 786 block runs, every block of this guide included. Against 2026-12-21 and 2026-12-22 no step failed for a product reason; blocks whose readings differed under load, or that the Chat Wrapped banner covered, matched when re-run alone without the banner, or differed only in random ids, sampled exit frames and timings. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261223/r1/`.

**Previous record:** 2026-12-22 (nightly maintenance). **Product commit:** `edff4e7e` (GitLab origin/main; rooms-client 0.127.0; three commits past `6abe757d`). **Scope:** New on both hosts: the right-slot swap between a panel, a docked note and the topic peek, the plain close and open beside it, and the edge sheet at 900x800 (`n1222-slot-*`), with the same probe run on `6abe757d` for contrast; driven on agent-browser (`run-artifacts/vomc-tools/run.py`, run-owned lanes 18187 and 18188) because `aside guide` reported a newer CLI, which only the operator updates. **Limitations:** the note and peek doors run through a wrapper that adds the session's own slot claim, because the fixtures leave it out. The first-peek gap was not measured on a built bundle. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261222/r1/`.

**Previous record:** 2026-12-21 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-20 pass). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes), because `aside guide` reported a newer CLI, which only the operator updates: 732 block runs, every block of this guide included. Against 2026-12-20 no step failed for a product reason; blocks whose readings differed under load matched when re-run alone. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261221/r1/`.

**Previous record:** 2026-12-20 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-19 pass). **Scope:** New on `/chat/` (agent-browser `run.py`): the lone category's menu with no **Move to...** row, the fixture re-opened rather than reloaded (`d1128-category-menu-chat`; on 2026-12-19 this block's reload had left the fixture and read nothing). **Limitations:** categories come from the `cats-stub.js` seed. Also the full scripted re-drive on agent-browser (720 block runs, every block of this guide included); against 2026-12-19 no step failed for a product reason. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261220/r1/`.

**Previous record:** 2026-12-19 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-18 pass). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes), because Aside could not inspect its windows all night: 706 block runs, every block of this guide included. Blocks whose page did not boot under load were re-run alone. Against 2026-12-18 and 2026-12-17 no step newly failed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261219/r1/`.

**Previous record:** 2026-12-18 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-17 pass). **Scope:** New (both hosts unless the section says otherwise): which read verb a row offers, a channel mute's effect on `/rooms/`, saved messages in Bookmarks, who may remove someone from a topic, the topic index picker, the Focus toggle's writes, **Continue there**, opening a Revisit row and the 50-flag cap, and the real `topicName`. The full scripted re-drive, driven in Aside for the first time (`aside repl` through the step translator `vomc-tools/aside/aside-run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes, storage cleared per block). Every block ran, including those of this guide; the 13 blocks that need a network route or a file upload ran on agent-browser. Against 2026-12-17 no step newly failed. **Limitations:** the new proofs use stub sessions, mounted components and recorded calls, so they cover what the app shows and calls, not the wire. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261218/r1/`.

**Previous record:** 2026-12-17 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; one commit past `3d43e5a7`, which adds `/compact`). **Scope:** New: the Projects button's badge and click, the "N loaded members" wording and what **Resolve Topic** sends, both hosts. Also the full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186, `/chat/` 18187, openscape 18188, run-owned lanes): all 546 block runs finished, including every block that belongs to this guide, with no new failing step against 2026-12-16. **Limitations:** the new proofs use stub sessions, stores and fetch answers, so they cover what the app shows and sends, not the wire. The others are unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261217/r1/`.

**Previous record:** 2026-12-16 (nightly maintenance). **Product commit:** `3d43e5a7` (GitLab origin/main; rooms-client 0.127.0; one commit past `fc7e2301`, a Docker base-image digest with no source change). **Scope:** New: copied links in a topic intro, the JOIN gate and the topic-lane request, both hosts. The category **Move to...** wording is corrected from source. Also the full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186, `/chat/` 18187, openscape 18188, run-owned lanes): all 459 block runs finished, including every block of this guide, and matched the 2026-12-15 logs step by step apart from last night's load failures, random stand-in values and sampled panel states. **Limitations:** A real relay. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261216/r1/`.

**Previous record:** 2026-12-15 (nightly maintenance). **Product commit:** `fc7e2301` (GitLab origin/main; rooms-client 0.127.0; three commits past `5549214b`: a server emoji drawn large in the who-reacted card (`d89aa5a2`), its name as a quiet caption (`82f04a65`), and whole-role picks in Create Topic (`fc7e2301`)). **Scope:** new section "Create Topic: pick a whole role beside people", driven by the kept step runner on `/rooms/` 18186 and `/chat/` 18187 (run-owned lanes): blocks `n1215-topic-roles-rows`, `-pick-remove` and `-submit`, identical on both hosts (role rows and counts above members, `@` search over roles and people, pick-time expansion, the tray chip, the removal rule, and `memberUserIds` on create). Citations into `Modals.tsx` were moved mechanically (24 endpoints content-checked). The rest of the guide is carried by the full re-drive recorded in the README pass note. **Limitations:** the "N loaded members" wording, a roster change between pick and create, and a private create with roles were not driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261215/r1/`.

**Previous record:** 2026-12-14 (nightly maintenance). **Product commit:** `5549214b` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-13 pass). **Scope:** The full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18189 in two streams, `/chat/` 18190, openscape 18191, run-owned lanes). All 446 block runs finished, so every block of this guide ran tonight, including the per-night sub-feature blocks that the 2026-12-13 pass did not reach. Each step was compared with the 2026-12-11 logs, and the `n1212` blocks with the 2026-12-13 logs: 3146 steps identical, 531 numbers only, and nine other differences. Those were random custom-emoji stand-in code points and a UUID, three sampled sheet and panel-exit states, and two load races (`sealed-copy-approve` step 09 and `nav-core` step 45) that matched when re-run alone. The same 25 known steps failed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261214/r1/`.

**Previous record:** 2026-12-13 (nightly maintenance). **Product commit:** `5549214b` (GitLab origin/main; rooms-client 0.127.0; one commit past `d1f4be88`: dompurify 3.4.17 → 3.5.0, no source change). **Scope:** A time-boxed scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18189 in two streams, `/chat/` 18190, run-owned lanes), compared step by step with the 2026-12-11 logs. This guide's own blocks all ran. Over the 274 blocks that finished (440 ran on 2026-12-11), 1997 steps were identical and 338 differed only in numbers. The 20 other differences, in six blocks, came from pages that had not booted under load or from sampled panel-exit animation states. Re-running those six blocks alone matched 2026-12-11 apart from the samples. Every other failing step is a known one. **Limitations:** unchanged from the previous record. The older per-night sub-feature blocks that did not finish tonight keep their 2026-12-11 proof. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261213/r1/`.

**Previous record:** 2026-12-11 (nightly maintenance). **Product commit:** `d1f4be88` (GitLab origin/main; rooms-client 0.127.0; three commits past `00128c25`: who may create, move and delete roles (`05bc9354`), the pair scripts signing in through `/auth-v2` (`d1f4be88`), and a CI switch). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), then the `n1207`, `n1208`, `n1209`, `n1210`, motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-10 logs: apart from ids, sampled animation states and the random stand-in characters of custom emojis, nothing changed (streams 3011 steps identical, 16 numbers only, the same 24 known failing steps). **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261211/r1/`.

**Previous record:** 2026-12-10 (nightly maintenance). **Product commit:** `00128c25` (GitLab origin/main; rooms-client 0.127.0; three commits past `57781089`: the composer's cross-tab draft lease and ZKP-only password sign-in). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), then the `n1207`, `n1208`, `n1209`, motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-09 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. Line citations into `Composer.tsx` and `lib/session.ts` re-pointed to `00128c25` by the kept remapper, each content-checked. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261210/r1/`.

**Previous record:** 2026-12-09 (nightly maintenance). **Product commit:** `57781089` (GitLab origin/main; rooms-client 0.127.0; six commits past `86a37374`). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-08 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. The `t-panel-escape` phase sample read `["closing"]` once in the stream and `["open","closing"]` on three re-runs alone, as on every earlier night. Added from source (`57781089`): a topic's older rows take the per-message actions; the lane helpers are proved at the method level in message-editing.md. **Limitations:** a real topic view with lane-held rows is not driven; otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261209/r1/`.

**Previous record:** 2026-12-08 (nightly maintenance). **Product commit:** `86a37374` (GitLab origin/main; rooms-client 0.127.0). Its tree equals `d7dab2cd`, because `86a37374` reverts the 2026-12-07 redesign and its follow-ups. **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-07 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. Checked in source: there is no split pane in this tree (only a comment at `lib/session.ts:41376`), so that limitation is gone. **Limitations:** the resolve itself against a store is not driven; otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261208/r1/`.

**Previous record:** 2026-12-07 (nightly maintenance). **Product commit:** `d7dab2cd` (GitLab origin/main; rooms-client 0.127.0; unchanged since the 2026-12-05 pass). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-06 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. New tonight (`n1207-peek-loop-repro`, `n1207-peek-type-resolve` in `steps-n1207.txt`, both hosts): the topic-peek blank traced to both fixtures' emitting `setComposerDraftText`; with it silenced through the shim, text, the `@` list and a typed `/resolve` (second Enter) work in the peek composer, and **Resolve CPI print — Aug** opens with the view left on `#ops`. **Limitations:** a split pane and the resolve itself against a store are not driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261207/r1/`.

**Previous record:** 2026-12-06 (nightly maintenance). **Product commit:** `d7dab2cd` (GitLab origin/main; rooms-client 0.127.0; unchanged since the 2026-12-05 pass). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-05 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. New on the kept runner (both hosts, blocks `n1206-slash-resolve-*`): `/resolve` with an explicit target, through the real `sendToTarget` with the channel active, opens **Resolve CPI print — Aug** with the note focused, and an empty topic toasts; a cache-seeded room (no inbox) opens the prompt with no standing check. Found: typing one character into the topic peek composer blanks the shell on both fixtures ("Maximum update depth exceeded"), the same at `5cf93422`. **Limitations:** anything typed in the peek composer, a split pane, and the resolve itself against a store are pending. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261206/r1/`.

**Previous record:** 2026-12-05 (nightly maintenance). **Product commit:** `d7dab2cd` (GitLab origin/main; rooms-client 0.127.0; six commits past `5cf93422`: `/resolve`, resolve-prompt and Add People focus from the topic menu, and badge posting with the auto-send switch removed). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-04 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. Live in Aside and by the kept runner (`n1205-slash-resolve`, `n1205-topic-menu-focus`, `n1205-stream-plus-focus`), both hosts: `/resolve` opens the prompt with the note focused and its three toasts; the resolve prompt and Add People keep focus when opened from the topic menu and hand it back on Escape. The `nav-scroll` block failed once in the stream and 1 of 3 alone; an A/B on `5cf93422` (18189) failed the same step, so it was a step fault (no settle after PageUp) and is fixed: 6 of 6 green on both trees. **Limitations:** `/resolve` from a peek or split composer, a cache-seeded room, and the resolve against a store are pending; the `/chat/` fixture draws no stream-bar **+**. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261205/r1/`.

**Previous record:** 2026-12-04 (nightly maintenance). **Product commit:** `5cf93422` (GitLab origin/main; rooms-client 0.127.0; two commits past `811bbe49`: the category Notification Settings flyout and Create Topic opening from every entrance). **Scope:** New tonight on both hosts: the category header's **Notification Settings** flyout (`/rooms/`: All messages, then the `ops` tile's **Use category default: All messages**, Silent muting the header and its channels, Use server default clearing it; `/chat/` through shim stubs: Only @mentions), the five-item category menu, the eight-item `?channels=categories` menu (`/rooms/`), and Create Topic opening the new topic from the topic list, from inside an open topic and from another channel's sidebar row, with one `#` in its title, while a creator who moved mid-create stays put (stubbed `topics.createTopic`). The rest by the re-drive, compared step by step with the 2026-12-03 logs. **Limitations:** the create and the category level rest on shim stubs; pushes that follow the category level, a tagged or private create, and the pending-category omission were not driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261204/r1/`.

**Previous record:** 2026-12-03 (nightly maintenance). **Product commit:** `811bbe49` (GitLab origin/main; rooms-client 0.127.0; one commit past `f72bacbc`: the watch Send switch). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-02 logs: apart from timing samples, ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261203/r1/`.

**Previous record:** 2026-12-02 (nightly maintenance). **Product commit:** `f72bacbc` (GitLab origin/main; 34 commits past `84f91cfb`: the channel topic in the header replacing alert Notes, custom emoji pictures, origin card, drawing in the box, compress and convert, Manage Emojis, DM message links, the stale lazy-surface copy). **Scope:** New tonight: the channel topic in the header on both hosts and both header kinds (seeded `channelTopic`, ellipsis, the **Channel Topic** dialog, repaint, the room-state fallback, a blank topic), and DM message links on both hosts (stubbed `jumpToDmMessage`: a 1:1 once, a `/rooms/` group by id, the pasted-link pill). The rest by the re-drive. **Limitations:** the landed-listing source, `ROOM_UPDATED`, and the DM refusal toast need a store or network. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261202/r1/`.

**Previous record:** 2026-12-01 (nightly maintenance). **Product commit:** `84f91cfb` (GitLab origin/main; 13 commits past `49bc8c00`: custom server emojis, alert header Notes in both header kinds, the topic list's Resolved view, the Board article card). **Scope:** the scripted re-drive, plus new tonight: the Resolved view on `/rooms/` (`?view=topics&shelf=mixed`: chips, count, month groups, the date column, Reopen allowed and not, A–Z, search, Load more through a shim-seeded `topics.pages`) and its one-row base case on `/chat/`. The scroll-to-latest step flipped on this tree and on a `49bc8c00` baseline alike (step timing). **Limitations:** the real wide read is unit-tested only; `/chat/` has no `shelf=` scene. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261201/r1/`.

**Previous record:** 2026-11-30 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; no commits past the 2026-11-29 pass). **Scope:** new tonight: a topic outside every list named from its birth row (`/rooms/`), and a topic card's newest message on `/chat/`. Then the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-29 logs at the same tree: apart from timing samples and date drift, no step that passed then fails now. **Limitations:** the new sections rest on shim seeds and init-script stubs, never a store or daemon round trip; otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261130/r1/`.

**Previous record:** 2026-11-29 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; no commits past the 2026-11-28 pass). **Scope:** new tonight: the channel peek's empty, unread and failed states and **Focus is clear** with **Show all** (both hosts, `?policy=off`), a topic's newest-message preview from `lastEntry` (`/rooms/`) and the **OP** chip (both hosts). Then the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-28 logs at the same tree: apart from timing samples, date drift and last night's fixed steps, every step gave the same result. **Limitations:** the new sections rest on shim seeds and init-script stubs, never a store or daemon round trip; otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261129/r1/`.

**Previous record:** 2026-11-28 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; 12 commits past `5acbd605`). **Scope:** new tonight on `/rooms/`: the category header menu on `?channels=categories` (one **Move to...** row, the flyout's omitted moves at the ends, **Move down** re-sorting the headers with focus and the announcement), and on both hosts the **Edit Category Permissions** dialog with `socialConfig` and `fetch` stubbed (the counts copy, **Private** seeding you, the PATCH and toast). Then the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, with the `notesForRoom` init script on every session. Every step was compared mechanically with the 2026-11-27 logs at `5acbd605`; apart from timing, dates and the blocks that crashed then on the `notesForRoom` fixture bug, every step gave the same result, so no regression came from the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261128/r1/`.

**Previous record:** 2026-11-27 (nightly maintenance). **Product commit:** `5acbd605` (GitLab origin/main; rooms-client 0.125.0; 27 commits past `0f3fd22c`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, with a `notesForRoom` init script on every session (see alerts.md, Gotchas). Every block a judge flagged was re-run alone on this tree and on a baseline worktree at `0f3fd22c` (18189/18190); the results matched, so no regression came from the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261127/r1/`.

**Previous record:** 2026-11-26 (nightly maintenance). **Product commit:** `0f3fd22c` (GitLab origin/main; rooms-client 0.125.0; 7 commits past `557ee9ed`). **Scope:** new tonight on both hosts: the deleted topic face with `topics.topicRefState` stubbed; the right panel's slide-out on `/chat/` with no stylesheet import (read from the panel child). Then the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time; two read-only judges compared every result with its expectation and each flagged block was re-run alone. **Limitations:** the reload path of the deleted mark and the birth-row topic name are unit-tested only; the topics primer and the `d-moveto-effect`/`d-moveto-phone` blocks are step faults (the `d2-moveto-category` and `d4-phone` blocks passed). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261126/r1/`.

**Previous record:** 2026-11-25 (nightly maintenance). **Product commit:** `557ee9ed` (GitLab origin/main; rooms-client 0.125.0; 11 commits past `9c697d6e`). **Scope:** new tonight on `/rooms/` (18186) and `/chat/` (18187): **Move to...** with its **Category** flyout, the omitted moves, the reorder write, Escape and ArrowLeft one level at a time, and the 390 sheet (`/rooms/`); **Mute Category** with the dim and its `, muted` label, **Unmute Category**, and the `catmuted=` seed (`/rooms/`; `/chat/` through stubs); the exclusive read verbs on the row, the header ⋯ and the category header; **Copy topic link** with its clipboard text and toasts; the right panel slide-out (`data-state` closing, width held, inert), Escape and the overlay scrim. The rest of the guide was re-driven by the kept step runner. **Limitations:** the reorder, mute and copy writes are fixture stubs; the fixture does not move rows, so the move announcement counts the old order; **Mark As Unread** on a channel row needs `policy=off`; the slide-out runs under `reduced-motion`, so only end states were seen; the topics primer step (`[data-topic-view="topics"]`) missed again and was not re-proved. Product gap: keyboard focus does not enter the **Move to...** flyout on the first ArrowRight or Enter. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261125/r1/`.

**Previous record:** 2026-11-24 (nightly maintenance). **Product commit:** `9c697d6e` (GitLab origin/main; rooms-client 0.125.0; 22 commits past `4b6f42b4`). **Scope:** the scripted core-path re-drive of this guide's recipes (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world); every failed or disagreeing step was re-run alone. This guide's source did not change in the delta. **Limitations:** the topics primer step (`[data-topic-view="topics"]`) was not re-run after a load-related Alt+ArrowUp miss; Alt+ArrowUp itself was re-proved alone. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261124/r1/`.

**Previous record:** 2026-11-22 (nightly maintenance). **Product commit:** `4b6f42b4` (GitLab origin/main; rooms-client 0.124.0; one commit past `84e88e56`). **Scope:** `/rooms/` (18186): topic open and **Back to #ops**; **Hide/Show this channel's topics**; the 14-item channel menu; the Members dock button; Alt+Down and Alt+Up between `#ops` and `#signals`; the 12-item channel row menu with **Add to Desk** and **Mark to revisit**; the Revisit list; the **Topics** tab to `#/room/ops/topics` with the primer; the 16-item server menu; the topic handoff banner and **Dismiss** through the shim; **Scroll to latest messages**. New tonight, on both hosts: **Jump to last read message** and **Mark read** with `policy=off` and a seeded read mark, and that the same mark draws no pill on a topics-allowed channel; on `/rooms/`, **Mark Unread** moving the **NEW** divider through a stub. `/chat/` (18187): the topic peek and **Open full**. **Limitations:** the jump and both read calls are stubs. Categories, the topic inbox, Resolve, Add People, Delete Topic, the hover peeks, the switcher, the bottom pin, the resize handles and the tab title were not re-driven tonight; their earlier records stand. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261122/r1/`.

**Previous record:** 2026-11-20 (nightly maintenance). **Product commit:** `7e3f0cde` (GitLab origin/main; rooms-client 0.122.0; 16 commits past `12f1ea24`). **Scope:** `/rooms/` (18193) and `/chat/` (18194): **More channel actions** lists 14 items with **Media and files** on both hosts, and **Topic media and files** inside `cpi-print-aug` on `/rooms/`; the topics list header (`#/room/ops/topics`) carries the same row. On `/rooms/`, two **PageUp** presses on the focused tape mounted **Scroll to latest messages**, and a click returned the tape to 606 of 606 and unmounted it. The route smoke mounted every literal route of this guide on both hosts. **Limitations:** **Jump to last read message** and **Mark all as read** have no seed and were not driven; last night's category, Focus, Desk and catch-up recipes were not re-driven; the JOIN wait before a lane's first read (`0f49534c`) needs a relay. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261120/r1/` (frames 01, 17, 18).

**Previous record:** 2026-11-19 (nightly maintenance). **Product commit:** `12f1ea24` (GitLab origin/main; rooms-client 0.120.0; 12 commits past `c19e2f70`). **Scope:** `/rooms/` (18191) and `/chat/` (18192). The bare fixtures need no init script, and they proved: the channel menu's **Add to Desk** ↔ **Remove from Desk** with its `om.chat.desk` write (both hosts); Focus with nested mention topics, 16/15 treeitems, and a nested topic opening (both hosts); and the catch-up landing scene (`/rooms/`). With the category stubs and the shim: the Move and Mark items, the alert mark, a menu move with its announcement (`/rooms/` `channels=groups`), and the **Alert category** checkbox in **Create Category** (both hosts). **Limitations:** the category writes are stubbed, so no store round trip happened; no real drag; the rename and delete races are not reachable; `scene=live` was not driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261119/r1/` (frames 02–05 and 08–13).

**Previous record:** 2026-11-16 (nightly maintenance). **Product commit:** `96644a29` (GitLab origin/main; rooms-client 0.118.0; unchanged since the 2026-11-15 pass). **Scope:** `/rooms/` (18177) and `/chat/` (18178), people stub plus the topic-add stub: **Topics 6** → **Actions for Basis desk review** (12 items) → **Add People...** → **Add people to Basis desk review** with the one candidate rho; `zzz` → "No one in this channel matches." and **Add** → `ops:basis-desk-review:u-rho` (`/rooms/`). The Esc ladder's topic → channel and topic-peek rungs were driven for [composer-and-sending.md](composer-and-sending.md). **Limitations:** the member write is a stub; the other navigation recipes keep the 2026-11-15 record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261116/r1/` (frames 03-05).

**Previous record:** 2026-11-15 (nightly maintenance). **Product commit:** `96644a29` (GitLab origin/main; rooms-client 0.118.0; 8 commits past `62fcc01a`). **Scope:** `/rooms/` (18175) and `/chat/` (18176), people stub: the sidebar's only mode button is **Focus: only what needs you** (no To-dos toggle); Meta+Shift+F left it unpressed with the tree unchanged; the seeded `om.chat.sidebarFocus=["s1"]` gives **Focus on: show all channels** with 26 → 16 treeitems on `/rooms/` and 25 → 15 on `/chat/`; **More channel actions** lists 13 items with no to-do entry. **Limitations:** the Focus toggle's effect stays pending (`setSidebarFocus` unstubbed); the other navigation recipes were not re-driven, so the 2026-11-13 record stands for them. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261115/r1/` (frames 01, 04, 07).

**Previous record:** 2026-11-13 (nightly maintenance). **Product commit:** `504b08d5` (GitLab origin/main; rooms-client 0.117.0; 32 commits past `eae9681d`). **Scope:** the DM row mute tile on `/rooms/` (18170) and `/chat/` (18171); every guide route load-smoked by DOM probe on both hosts. **Limitations:** channel, topic and server mute effects stay unstubbed; channel history paging and the cold search jump (`d3aebbb5`) need a relay lane. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261113/r1/`.

**Previous record:** 2026-11-10 (scheduled maintenance). **Product commit:** `eae9681d` (GitLab origin/main, rooms-client 0.115.0). **Scope:** `/rooms/` (18141) with the people stub and the session-capture shim, `?view=room&alerts=quiet&inbox=1`: Alt+P → `#/connections/online`, Alt+A → `#/agents`, Cmd+. → lane on, Cmd+Shift+U → inbox open, Cmd+[ (with a `navigateBack` stub) → back to `#/connections/online`; Cmd+Alt+Down a no-op with one server. **Limitations:** `/chat/` not driven for these chords; the chords listed as pending in the section stay pending. Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261110/r1/` (frames 26-27).

**Previous record:** 2026-11-09 (scheduled maintenance). **Product commit:** `16da8ecf` (GitLab origin/main; one CI-only commit past `82390825`). `/rooms/` (18141), with the people stub: the **CPI print — Aug** treeitem → `#/room/ops/topic/cpi-print-aug`, **Back to #ops**; Alt+ArrowDown → `#/room/signals` and Alt+ArrowUp → `#/room/ops` from the body; the topic handoff banner and its **Dismiss** (persisted). `/chat/` (18142): the handoff banner. **Limitations:** **Continue there** is inert in the fixture; topic `panel=members` is still blank on both hosts (route smoke). Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261109/r1/`.

**Previous record:** 2026-11-09 (nightly maintenance). **Product commit:** `82390825` (GitLab origin/main; rooms-client 0.114.0; 49 commits past `08fe407b`). **Scope:** `/rooms/` (18183) and `/chat/` (18184), with the people stub: the **CPI print — Aug** treeitem → `#/room/ops/topic/cpi-print-aug` (`/chat/room/ops/topic/cpi-print-aug`), composer **Message in CPI print — Aug**, **Back to #ops**. **Limitations:** `panel=members` on a topic still renders blank (carried). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261109/r1/`.

**Previous record:** 2026-11-08 (nightly maintenance). **Product commit:** `08fe407b` (GitLab origin/main; rooms-client 0.112.0; unchanged since the 2026-11-07 pass). **Scope:** `/rooms/` (18183) and `/chat/` (18184): the **CPI print — Aug** treeitem → `#/room/ops/topic/cpi-print-aug` (`/chat/room/ops/topic/cpi-print-aug`), composer **Message in CPI print — Aug**, **Back to #ops**; the route smoke on both hosts. **Limitations:** the topic `panel=members` still renders blank (carried). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261108/r1/`.

**Previous record:** 2026-11-07 (nightly maintenance). **Product commit:** `08fe407b` (GitLab origin/main; rooms-client 0.112.0; 89 commits past `ea399e62`). **Scope:** `/rooms/` (18180) and `/chat/` (18181) `view=room`: the **CPI print — Aug, 2 mentions, 3 unread** treeitem → `#/room/ops/topic/cpi-print-aug` (`/chat/room/ops/topic/cpi-print-aug`) and the composer **Message in CPI print — Aug**; the sidebar **Projects** button (`aria-pressed="false"`, class `has-dot`) in place of the To-dos toggle, its click leaving the route unchanged; the route smoke (176 and 145 routes). **Limitations:** Mark to revisit, the lenses and the Projects page not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261107/r1/`.

**Previous record:** 2026-11-06 (nightly maintenance). **Product commit:** `ea399e62` (GitLab origin/main; rooms-client 0.111.0; 74 commits past `873a57ce`). **Scope:** `/rooms/` (18180) and `/chat/` (18181): **CPI print — Aug, 2 mentions, 3 unread** → `#/room/ops/topic/cpi-print-aug` (path route on `/chat/`) and **Back to #ops**; the 11-item channel row menu with **Mark to revisit** on both hosts; flag, row name, **Revisit: 1 flagged**, the Revisit list and **Done revisiting** on `/rooms/`; the topic row's **Mark to revisit**; the inert **Projects** button; the Focus seed (26 → 16) and the To-dos seed that no longer renders. **Limitations:** Revisit list labels are blank in the fixture; the 50-flag cap and opening a flagged row were not driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261106/r1/`.

**Previous record:** 2026-11-05 (nightly maintenance). **Product commit:** `873a57ce` (GitLab origin/main; rooms-client 0.109.1; 17 commits past `ce14d4ba`). **Scope:** `/rooms/` (18170) `view=room`: treeitem **CPI print — Aug, 2 mentions, 3 unread** → `#/room/ops/topic/cpi-print-aug`, h1 `#ops / CPI print — Aug`; **Back to #ops** → `#/room/ops`. `/chat/` (18171): the same click lands on the path route `/chat/room/ops/topic/cpi-print-aug`. **Limitations:** the switcher, topics route and mobile doors were covered only by the route smoke. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261105/r1/` (`30`, `smoke/`).

**Previous record:** 2026-11-04 (nightly maintenance). **Product commit:** `ce14d4ba` (GitLab origin/main; rooms-client 0.109.1; 16 commits past `ba4389e7`). **Scope:** `/rooms/` (18160): treeitem **CPI print — Aug, 2 mentions, 3 unread** → `#/room/ops/topic/cpi-print-aug` with **Message in CPI print — Aug**, **Back to #ops** → `#/room/ops`; `switcher=open` mounts the palette ("Search messages, or jump anywhere..."); `view=topics` → `#/room/ops/topics`. `/chat/` (18161): the topic route `/chat/room/ops/topic/cpi-print-aug` with the same composer name. **Limitations:** the bottom pin, mute and mark-unread were not re-driven; their 2026-11-03 records stand. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261104/r1/` (`nav-01-topic`).

**Previous record:** 2026-11-03 (nightly maintenance). **Product commit:** `ba4389e7` (GitLab origin/main; rooms-client 0.108.0; one CI-only commit past `3f8f24bc`). **Scope:** `/rooms/` (18143) and `/chat/` (18144). Sidebar → **CPI print — Aug** retargets the composer to **Message in CPI print — Aug** (`#/room/ops/topic/cpi-print-aug`); **Back to #ops**; **All 6 topics in ops**; `#/room/ops/msg/105` sets `messageJump=105`; the seven `panel=` asides (**New topic**, **Inbox**, **Pinned**, **Bookmarks**, **Members**, **Results**, **Library**); the **Preview of signals** and **Conversation with ana** peeks; **Remove ana from this topic** → **Remove from private topic?**; the 11-item topic row menu, **Delete ⌗ …** and **Resolve …**; the 10-item channel row menu and the mute submenu (15m / 1h / 8h / 24h / **Until unmuted**); **Resize channel sidebar** 240 → 210; the Focus lens (16 treeitems); both halves of the bottom pin with `lateImage`; the tab title and favicon. On `/chat/`: the topic route, the topic peek, and no **Remove …** buttons on `basis-desk-review`. **Limitations:** the bottom pin's touch and scrollbar disarms are source-only; no seed gives the title's **(N)** prefix; the 99+ channel label is still unseeded. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261103/r1/` (`nav-*`, `pin-*`, `sig-01`).

**Previous record:** 2026-11-02 (scheduled maintenance). **Product commit:** `3f8f24bc` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18141) and `/chat/` (18142): **CPI print — Aug, 2 mentions, 3 unread** → `#/room/ops/topic/cpi-print-aug` on `/rooms/` and the composer **Message in CPI print — Aug** on both; **Back to #ops** → `#/room/ops`; **Hide this channel's topics** → `title="Show this channel's topics"`, `aria-expanded="false"` on both; **Resize channel sidebar** present; `view=topics` mounts; `rail=counts` shows **99+** on `/rooms/`. **Limitations:** the peeks, the bottom pin and the right-panel dock were not re-driven; their nightly records stand. Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261102/r1/`.

**Previous record:** 2026-11-02 (nightly maintenance). **Product commit:** `3f8f24bc` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18137) and `/chat/` (18138): **CPI print — Aug, 2 mentions, 3 unread** → `#/room/ops/topic/cpi-print-aug` (`/chat/room/ops/topic/cpi-print-aug`) and **Back to #ops**; **Hide this channel's topics** → **Show this channel's topics** with `aria-expanded="false"` (level-2 rows 20 → 18 on `/rooms/`); the channel-row menu (10 entries) and its **Choose how long to mute #ops** tile → **15m / 1h / 8h / 24h / Until unmuted**; the server menu (the sweep entry and the four timed-mute chips on `/rooms/`; 25 entries, five mute entries and no **Clean up topics** on `/chat/`); the topic-row menu (11 entries, **Mark As Unread** and **Set topic index...** listed) → **Resolve <topic>** dialog (**What settled it? · optional**, **Resolve Topic**, **Enter resolves · Esc cancels**) and the **Delete ⌗ <topic>** alertdialog (**Cancel** / **Delete**); `switcher=open` → the `.quick-switcher` combobox, `#mac` → 9 options → Enter landed `#/room/macro/topic/basis-desk-review`; the #macro hover peek (**You're caught up**, **Peeking never marks as read**); **Resize channel sidebar** 240 → 270 (`om.chat.sidebarWidth` 270) and **Resize the side panel** by keyboard after an `eval` focus; the topics primer on both hosts (**Create Topic in ##ops** still doubled; **Dismiss the topics explainer**); **Remove ana from this topic** → **Remove from private topic?** on `/rooms/` (the `/chat/` members panel renders no Remove buttons); the Home headline **99+ unread across 4 conversations.** under `rail=counts`; the bottom pin across a viewport change. **Limitations:** `find role separator` has no `focus` action, focus the separator with `eval` first; `panel=members` on the public topic `cpi-print-aug` still blanks both hosts; the 99+ channel label and peek forms have no seed; the deep link, the DM and topic peeks and the New topic pane were load-smoked only. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261102/r1/`.

**Previous record:** 2026-11-01 (nightly maintenance). **Product commit:** `936f5b64` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18137): **CPI print — Aug, 2 mentions, 3 unread** → `#/room/ops/topic/cpi-print-aug` with the composer **Message in CPI print — Aug** → **Back to #ops**; dock **Members**; the topic row menu (10 items: Following, Mute, Link, Resolve, Open Topic, Import Folder..., Rename, Create Doc from Topic, Set topic index..., Delete Topic); the channel-row menu (10) and its **Create Topic** → **Create Topic in #signals** with **Make topic private**; the **Desk** category menu (3); the server menu (16, with **Clean up topics**) → **Create Category** and **Create Channel** → **Create channel**; the topic peek under the hash (**Topic CPI print — Aug (peek)**, **Open full**), the DM hover peek (**Conversation with ana**) and the channel hover peek (**Preview of signals**, caught up); the switcher (`#mac` → `#/room/macro/topic/basis-desk-review`); the deep link `#/room/ops/msg/105` flashing row 105; the inbox, New topic, Pinned and Bookmarks panels; the two resize separators and the seeded Focus and To-dos lenses. `/chat/` (18138): topic open and **Back to #ops**, the channel-row menu (10), the server menu (15, no **Clean up topics**), **Create Category**, the DM row menu, the DM hover peek, the topic peek's **Open full** promoting to `/chat/room/ops/topic/cpi-print-aug`, the four panels and the switcher. **Limitations:** **Hide this channel's topics**, Mark As Unread (the `topic in ops` row's menu tonight listed no such entry), **Resolve Topic**, Mute durations and the remove/delete confirms were not re-driven; their 2026-10-31 records stand. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261101/r1/` (`nav-01` to `nav-10`, `peek-01` to `peek-03`, `panels-01`, `lens-01`/`02`, `census-04`, `chat-01` to `chat-05`).

**Previous record:** 2026-10-31 (nightly maintenance). **Product commit:** `936f5b64` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18135): CPI treeitem → `#/room/ops/topic/cpi-print-aug` and **Message in CPI print — Aug**, **Back to #ops** → `#/room/ops`; **Hide this channel's topics** → **Show this channel's topics** (16 level-2 rows); dock **Members** → **Close Members** with `aria-pressed=true` and `.right-panel-drawer`; topic row menu (11 items), **Resolve Funding flipped negative on Hyperliquid** and **Resolve Topic** pressed (closes, no change), **Delete ⌗ …** alertdialog; switcher `#mac` → `#/room/macro/topic/basis-desk-review`; deep link `msg/105` → `data-message-jump=105`; channel-row **Mute** submenu (five durations); **Preview of signals** and **Conversation with ana** hover peeks; topic peek with the hash and Escape back to `#/room/ops`; **Remove from private topic?**; primer **New topic** → **Create Topic in ##ops**; the channel row, category and server menus and **Create Topic** / **Create Channel** dialogs. `/chat/` (18136): topic → `/chat/room/ops/topic/cpi-print-aug` and back; `peek=cpi-print-aug` plus **Open full** → the full topic; DM peek; the channel peek stays **Loading preview**; switcher → `/chat/room/macro/topic/basis-desk-review`; `panel=inbox` aside **Inbox**; `panel=topic-draft` aside **New topic**; the three sidebar menus (server 15 items). **Limitations:** Every menu verb's effect, public-topic removal, the dock collapse toggle and **Add People...**. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261031/r1/`.

**Previous record:** 2026-10-30 (scheduled maintenance). **Product commit:** `47cb13bf` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18153): CPI treeitem → `#/room/ops/topic/cpi-print-aug` and **Message in CPI print — Aug**, **Back to #ops** → `#/room/ops`; **Hide this channel's topics** flipped to **Show**; topic row menu (11 items) via `contextmenu` on `.channel-row-identity`; Delete Topic copy; **Resolve Funding flipped negative on Hyperliquid** dialog; **Choose how long to mute #signals** → 15m/1h/8h/24h; **Remove from private topic?** on `basis-desk-review`; deep link `messageJump=105`; topic peek with the hash; `panel=inbox` (**Close inbox**, **Mark #ops read**); `switcher=open`; `panel=pins|bookmarks|topic-draft` asides. `/chat/` (18154): topic navigation and Back, the 11-item topic row menu and Delete Topic. **Limitations:** The `/chat/` fixture has no private `basis-desk-review` topic (the route lands on `#ops` Members). Effects of mute, unread, resolve and delete are fixture no-ops. Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261030/r1/` (frames 05-07, 10-13).

**Previous record:** 2026-10-30 (nightly maintenance). **Product commit:** `47cb13bf` (GitLab origin/main; rooms-client 0.108.0). **Scope (`/rooms/`):** On the private topic `basis-desk-review` with `panel=members`, **Remove ana from this topic** opened **Remove from private topic?**, and **Remove** closed it with no change. The topic row menu's **Delete Topic** showed the new `edbb7153` body. `panel=members` on the public `cpi-print-aug` blanked the shell on `/rooms/` and `/chat/` with the `topicFollowers` error in Gotchas. **Limitations:** Only the delta above was driven tonight; the rest of this guide keeps its 2026-10-29 proof. Public-topic removal, the member menu and the glyph are source-only. Evidence is local only: `artifacts/vomc-nightly-20261030/r1/` (frames 16-19).

**Previous record:** 2026-10-29 (nightly maintenance). **Product commit:** `cdfb1b0f` (origin/main; rooms-client 0.108.0). **Scope:** Topic peek on `/rooms/` (`?view=room&topics=on&peek=cpi-print-aug&alerts=quiet#/room/ops/topic/cpi-print-aug`) mounted `[data-topic-peek="cpi-print-aug"]`, 440 px, with log **Messages in CPI print — Aug**. Escape returned `#/room/ops`. **Open full** did nothing on `/rooms/` (fixture gap, see Gotchas), and on `/chat/` it promoted the peek to `/chat/room/ops/topic/cpi-print-aug`, heading `#ops/CPI print — Aug`. Sidebar chevron (`357b2df5`): with `om.chat.sidebarWidth=200` and `?view=room&channels=many&topics=on`, hovering **options-flow** revealed **Invite people to options-flow**, **Edit options-flow** and **More options for options-flow**. The topic chevron stayed at x=232 while the label truncated (89→40 px on `/rooms/`, 86→40 px on `/chat/`). Channel row **More options for signals** → **Mute** (accessible name **Choose how long to mute #signals**) opened 15m / 1h / 8h / 24h / Until unmuted on both hosts. **Until unmuted** closed the menu with no visible state change and no toast. **Limitations:** Mark As Unread, the quick switcher, the deep link and the inbox were not re-driven. The mute effect, including the `4ca34c9a` REST fallback for never-joined rooms, is unit-test only, because `setRoomAttention` is unstubbed. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261029/r1/` (frames 05, 20–23, 48).

**Previous record:** 2026-10-28 (scheduled maintenance). **Product commit:** `07f7d04c` (origin/main). **Scope:** Topic peek on both hosts: `/chat/` `?view=room&topics=on&peek=cpi-print-aug` and `/rooms/` with `#/room/ops/topic/cpi-print-aug` mounted `[data-topic-peek="cpi-print-aug"]` beside the stream, with log **Messages in CPI print — Aug**; Escape closed it back to the parent room; **Open full** promoted it to `#ops/CPI print — Aug`. `?panel=inbox` rendered the inbox rows on both hosts. **Limitations:** Peek **Previous topic** / **Next topic**, the peek composer and drop target, and channel or DM hover peeks were not driven. The inbox topic row opened no peek in the fixture. The quick switcher, deep link, topic row menu and dock were not re-driven at this tree. Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261028/r1/` (`*-topic-peek-*.png`).

**Previous record:** 2026-10-28 (nightly maintenance). **Product commit:** `2dd7aad1` (origin/main). **Scope:** The CPI topic treeitem gave `#/room/ops/topic/cpi-print-aug` and the composer **Message in CPI print — Aug**; **Back to #ops** gave `#/room/ops`. `?switcher=open` mounted `.quick-switcher` (`role=combobox`, placeholder "Search messages, or jump anywhere...", "Nowhere recent yet."), and `#mac` then Enter reached `#/room/macro/topic/basis-desk-review`. The deep link `#/room/ops/msg/105`, present at load, set `messageJump=105` and rewrote the hash to `#/room/ops`. `panel=topic-draft` mounted the **New topic** aside. `?view=topics` showed the primer with 12 px padding. The topic row menu offered **Mark As Unread** on the read topic, and the inbox panel and Resolve dialog rendered (section above), on both hosts. **Limitations:** The topic peek was recorded as rendering nothing (corrected above), the dock was not re-driven, and Mark As Unread effects are fixture no-ops. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261028/r1/` (frames 01, 04, 08-09, 36-37, 41, 43). Previous record: 2026-10-27 at `6c15b0fb`.