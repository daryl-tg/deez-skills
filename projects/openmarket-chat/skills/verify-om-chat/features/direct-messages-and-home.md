# Direct messages and Home

The personal half of the app: the Home landing surface, the DM list, one
conversation, and the friends surfaces that feed it.

## Sub-features

- Home as a landing surface: unread summary, recent destinations, a
  "Waiting for you" queue, and the agent entry points.
- The DM list with per-conversation unread counts and presence.
- **The DM hover peek** (`DmPeekPopover.tsx`, from `Sidebar.tsx`). Hovering a
  DM row opens a preview of the conversation. An empty one reads "No
  messages yet. Say something." (`:202`). A failed fetch with no live
  conversation to fall back on reads "Couldn't load this preview." (`:190-192`;
  the live fallback is `session.dmFor`, `:51`). Both driven 2026-11-29 on both
  hosts.
- One direct or group DM conversation: header, tape, composer, and group
  members panel.
- A typed `@username` in a DM goes out as its holder's `om://user/<id>` link
  (`3387846a`, `97833bf3`, `47997903`): a participant's name is theirs, and a
  name no participant holds resolves among everyone else the session holds. A
  person picked from the DM's `@` list sends the same link (`c4028edb`,
  `ed73acae`). The recipe and what stays as typed are in
  [composer-and-sending.md](composer-and-sending.md) ("A typed username goes
  out as its holder's link"). Driven 2026-11-21 on both hosts.
- The edit box in a DM stops at 10,000 characters, with a counter near the
  cap ([message-editing.md](message-editing.md), "The DM edit cap").
- The DM header's **Media and files** button (`[data-conversation-media]`,
  after **Nudge**; `7e3f0cde`) opens the shared-items dialog. Its recipe is in
  [conversation-media.md](conversation-media.md). On `?view=dm&dm=ana` the
  header buttons read: ana's profile, the call buttons, Pinned messages, Inbox,
  Nudge ana, Media and files, then the two search buttons (2026-11-20,
  `/rooms/`).
- Editing your own DM: More -> Edit Message -> inline editor -> save/cancel.
- Connections: the Connections / Requests / Blocked chips, and their
  empty states.
- The public-channel browse board.
- Inbox and message search openers — **mobile only**, see Gotchas.
- Edit a group DM's name and picture, and add a mutual connection to it (`RenameGroupDmModal.tsx`, `AddGroupMemberModal.tsx`). Since `5607d23e` any member who may rename can also set or remove a group picture, which `GroupFaces` draws on the DM list row, the conversation header and the rail tile instead of the stacked member faces; with no picture, or a picture that fails to load, the stacked faces stay. Since `4b6f42b4` the dialog has three doors: the group's title in the conversation header, **Edit group settings** in the group's sidebar row menu, and **Edit group settings** in its Members panel. A 1:1 row has no such item.
- **Typing indicator**: "ana is typing..." above a DM composer (needs an `ephemeral` stub; `dmTyping=peer` is stale).
- **Change Name** (`NameEditModal`, `Modals.tsx:825`, mounted at `Shell.tsx:4888`): your display name everywhere, or a nickname in one server, with **Save** and **Clear nickname** (**Clear name** for the everywhere scope, `Modals.tsx:1027`).
- **Emoji in the DM tape** (`c21a22f6`, `46a36074`, `f1b152fc`): an emoji-only DM line draws at 48 px (`.jumbo-emoji` on the body, `dm-jumbo` on the row), and emoji beside text draw at the channel's 1.375 ratio through `.msg-emoji-text` (`ChatPane.tsx:3878`, `:4431`; `styles.css:3675`). Wrapped DM lines no longer get an extra emoji margin. Driven 2026-12-02 on `/rooms/` only (`tape=dm-emoji` and `tape=emoji-text` are root-fixture seeds): `?view=dm&dm=ana&tape=dm-emoji&serverEmojis=16` gives emoji-only rows with `dm-jumbo` and a 48 px font; `tape=emoji-text` gives text rows with `msg-emoji-text` and `--letter-tile-scale` 1.375, and with the relay stub's pictures a DM emoji is 22 px with a `-2.1px` top margin at 14 px text, where the channel's is 24 px and `-2.25px` at 15 px: the same 0.15 em, no DM-only margin. See [composer-and-sending.md](composer-and-sending.md), "Emoji size".
- **Copy Message Link** on a DM message and following a DM message link: see [message-actions.md](message-actions.md) and [channel-and-topic-navigation.md](channel-and-topic-navigation.md).

## How to get to it (user POV)

You open the app and land on Home: what is unread, who is waiting, where you
were last. The rail on the left has your DMs; clicking one opens the
conversation with that person's presence in the header. From Home you can also
add a friend, start a DM, or browse public channels. Rest the pointer on a
DM in the list to peek at it without opening it.

## Driving it with control-om-chat

```bash
export AGENT_BROWSER_SESSION=verify-dm
agent-browser set viewport 1440 900
agent-browser open "$(control-om-chat url \
  'tools/visual/shell-fixture.html?view=home&alerts=quiet')"
```

Routes:

| Route | State |
|---|---|
| `?view=home` | Home landing surface |
| `?view=dm&dm=ana` | One DM conversation (`dm=` picks the peer; defaults to `ana`) |
| `?view=dm&dm=OM%20chatters` | Seeded group DM with link/file messages and a driveable Members panel (`/rooms/` only: the `/chat/` fixture has no OM chatters seed, so the same query opens an empty DM that reads **Loading messages in OM chatters**, 2026-11-19) |
| `?view=dm&dm=OM%20chatters&panel=members` | The same group DM with Members already open |
| `?view=friends&tab=connections` | Connections — the default, an empty state |
| `?view=friends&tab=requests` | Requests (what this file used to call Pending) |
| `?view=friends&tab=blocked` | Blocked — **currently crashes**, see Gotchas |
| `?view=channels` | Public-channel browse board (Subscribe to / Unsubscribe from rows) |
| `?view=channels&directory=empty` | Empty directory: "This workspace has no public channels yet." |
| `?view=channels&directory=loading` | Loading skeleton, `role=status` named "Loading channels" (any `directory` value except `empty`) |
| `?view=channels&directory=loading&connection=offline` | Unreachable: "The channel directory is out of reach" (any `connection` value except `live`). There is no separate fetch-error state |
| `?view=empty` | No destination selected |
| `?dmTyping=peer` | Nothing visible since the composer reads `session.ephemeral`; see "Typing indicator in a DM" below for the stub that shows the line |
| `?inbox=open` | Topic inbox dialog open over the surface |

Handles that resolve today:

```bash
agent-browser find role treeitem click --name "Direct message with ana, 2 unread"
agent-browser find role treeitem click --name "Group message OM chatters, 7 members"
agent-browser find role button   click --name "Members"
agent-browser find role button   click --name "Home: DMs and connections, 1 pending follow request"
agent-browser find role button   click --name "New DM"
agent-browser find role button   click --name "Follow someone"
agent-browser find role button   click --name "See connections"
agent-browser find role button   click --name "Create or Join Server"
```

To drive a DM edit, hover your own seeded message (`"yep, watching the next
print"`), open `More`, choose `Edit Message`, then use the inline controls:

```bash
agent-browser find role button click --name "More"
agent-browser find role menuitem click --name "Edit Message"
agent-browser find role textbox fill --name "Edit message" "replacement text"
agent-browser find role button click --name "save"
agent-browser eval 'document.documentElement.dataset.fixtureMermaidEdit'
```

The last command returns the literal `dm-saved` (`shell-fixture.tsx:4278`); a
channel edit writes `channel-saved` to the same key (`:4254`). There is no
`fixtureDmEdit` key, and the value carries no conversation or message id.
Measured at `f7d7c987`. `More` only appears while the row is hovered, so mark
the row first, then hover it:

```bash
agent-browser eval '(()=>{const r=[...document.querySelectorAll("[data-message-row]")]
  .find(e=>/yep, watching the next print/.test(e.textContent));
  r.setAttribute("data-probe","1"); r.scrollIntoView({block:"center"}); return "ok"})()'
agent-browser hover '[data-probe]'
```

Wrap the lookup in an IIFE. A bare top-level `const` persists in the page, so
a second eval on the same load throws `Identifier ... has already been
declared`.

On the Connections surface the chips are `button`, not `tab`: `"Connections 0"`
(the chip now carries its count, so match it non-exactly), `"Requests"` and
`"Blocked"`. That is three, and only three, in this lane. The product
also has a second row of `.cx-chip.is-mini` filters (All / Followers /
Following) and a `role="tablist"` "Request type" switch, but both render only
once `tab === "connections"` or a real request filter is active, and the
fixture's tab normalisation (below) never gets there. Measured live: three
`.cx-chip`, zero `.cx-chip.is-mini`, no tablist. There is **no Friends chip** — `#697` cut the surface
down to three (`FriendsPane.tsx:105-109`). Opening Requests adds two more chips
beside them, `"Incoming"` and `"Sent"`. Requests (`?view=friends&tab=requests`)
also renders the **Request type** tablist (**All**, **Followers NaN**,
**Messages 0**) and the headers **FOLLOWER REQUESTS — NAN** and **MESSAGE
REQUESTS — 0**. The NaN is fixture seeding: `session.pendingIncomingRequests`
and `pendingOutgoingRequests` are unstubbed (`FriendsPane.tsx:241-242`), so two
`INERT` lengths add to NaN. Do not report it as a product bug (re-measured
2026-10-30 on `/rooms/`).

`#697` renamed the friend vocabulary to follow vocabulary throughout, and the
map's old handles went with it: **"Add Friend" is now "Follow someone"**,
**"See all friends" is now "See connections"**, and the sidebar door reads
**"Home: DMs and connections, N pending follow request"**. The *concept* of a
friend survives only internally — a mutual follow is still `rel === "friends"`
in `FriendsPane.tsx`, but every row that used to say "Friends" now says
"Following", and the "Friends" chips on the profile panel and popover were
deleted. Do not expect the word anywhere in the UI.

Observations worth capturing:

```bash
agent-browser get url                            # #/home, and the DM's own route on open
agent-browser snapshot -c | grep -i heading      # "Home" -> "A Online ana"
agent-browser snapshot -c | grep -i textbox      # composer retargets to "Message ana · $ for markets · …"
```

The DM header's presence string (`"A Online ana"`) is a real side effect of the
seeded presence state — a good second observation alongside the route.

### Group DM name, picture and add (added 2026-10-27; picture since `5607d23e`)

The `/rooms/` shell fixture seeds a group DM named **OM chatters**, owned by the viewer `u1` (`shell-fixture.tsx:2452-2458`).

```bash
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=dm&dm=OM%20chatters&alerts=quiet')"
agent-browser find title "Edit group name and picture" click   # header button (ChatPane.tsx:1096); dialog "Edit group"
agent-browser snapshot -i -c                             # well "Set group picture", textbox "Group name", "Save", "Cancel"
agent-browser upload '[data-group-picture] input[type=file]' <image>   # well -> "Change group picture", "Remove picture" appears
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=dm&dm=OM%20chatters&alerts=quiet&panel=members')"
agent-browser find role button click --name "Add someone"   # dialog "Add to group", textbox "Search mutual connections"
```

`addGroupDmMember` and rename resolve to INERT no-ops, so a name save proves nothing. The dialog was **Rename group** until `5607d23e`; a `find title "Rename group"` now misses.

**Group picture.** Each face cluster is `.group-faces` with `data-faces="picture"` or the member count (`data-faces="2"` for OM chatters). The fixture's `session.groupIcons` stub (`shell-fixture.tsx:4049-4060`) keeps the picture locally, because there is no relay:

- Choosing a file previews it in the well (`img.icon-well-img`, a `blob:` URL). **Save** closes the dialog and the header cluster switches to `data-faces="picture"`; the DM list row and the rail tile keep the stacked faces until the next load, because the stub does not notify the list. That is a fixture limit, not the product.
- **Remove picture** then **Save** puts the header back to `data-faces="2"`.
- `&groupPicture=1` seeds the picture at load: the DM row (**Group message OM chatters, 7 members, 3 unread**), the header and, with `&rail=group`, the rail tile all read `data-faces="picture"`.
- Not provable here: the relay multipart upload and its 256 px webp downscale, `DM_GROUP_UPDATED` propagation, and the transcript line "<name> changed the group picture" (`group-events.ts`), which needs a seeded group event.

Driven 2026-11-04 at `ce14d4ba` on `/rooms/` (`gdm-01` to `gdm-05`). The `/chat/` fixture has no **OM chatters** seed (`/chat/dm/OM%20chatters` renders no `.group-faces`). Verified 2026-10-27 at `6c15b0fb` (maintenance pass, fixture lane). Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261027/r1/` (frames 20-21).

**Three doors, one dialog (since `4b6f42b4`; driven 2026-11-22 on `/rooms/`).**
The dialog renders in one place only, `GroupSettingsHost`
(`GroupSettingsHost.tsx`, mounted once at `Shell.tsx:4784`), and every door
calls `openGroupSettings` (`lib/group-settings.ts:47`):

- **The header title** (`ChatPane.tsx:1093-1101`), as above. It opens **Edit
  group** with **Group name** holding `OM chatters`, the picture well
  (**CHANGE**), **Save** and **Cancel**. Escape closes it.
- **The sidebar row menu** (`Sidebar.tsx:6468`). Open the group row's menu and
  pick **Edit group settings**. The app opens the group first and then the
  dialog (`openGroupSettingsFromRow`, `lib/group-settings.ts:57`), so the route
  changes to the group. This is the only door that navigates. An unnamed group
  opens with an empty **Group name**, never its member list.
- **The Members panel** (`GroupMemberList.tsx:168-175`). The panel's foot lists
  **Edit group settings**, **Add someone** and **Leave group**, in that order.
  The button opens the dialog in place. **Cancel** returns focus to the button.

```bash
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=dm&dm=ana&alerts=quiet')"
agent-browser eval '(()=>{const e=document.querySelector("[data-row-key=\"dm:g1\"]");const r=e.getBoundingClientRect();e.dispatchEvent(new MouseEvent("contextmenu",{bubbles:true,cancelable:true,clientX:r.left+20,clientY:r.top+10,button:2}));return 1})()'
#   menu: Mute (tile), Follow, Invite to Server, Edit group settings, Add to Desk, Close DM, Copy @OM chatters
agent-browser find role menuitem click --name "Edit group settings"
#   hash #/dm/OM%20chatters; one dialog "Edit group"; Group name "OM chatters"
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=dm&dm=OM%20chatters&alerts=quiet&panel=members')"
agent-browser find role button click --name "Edit group settings"   # same dialog; the panel stays mounted
```

The row keys are `dm:g1` (**Group message OM chatters, 7 members**) and `dm:g2`
(**Group message just me, 1 member**, the unnamed group: its row door lands on
`#/dm/just%20me` with **Group name** empty). The row menu of **Direct message
with ana** lists no **Edit group settings** on either host. Fixture limits:
**Save** with the name unchanged closes the dialog; **Save** with a new name
leaves the dialog open with no message, because `renameGroupDm` is unstubbed
and answers `INERT`. The failed-open and clicked-away branches of the row door
are unit-tested only (`packages/chat-ui/test/dm/row-menu.test.ts`). The
**Follow** and **Invite to Server** rows on a group are what this fixture
shows; no real group was checked. `/chat/` has no group seed, so none of the
three doors is reachable there.

**Members across the phone breakpoint (added 2026-11-07).** Since `442aec46`
the wide layout records its conversation too, so narrowing a window does not
count as opening a new one: Members open there stays open
(`Shell.tsx:2053-2071`). A member's menu or profile, and a confirm opened from
the panel, return focus into Members rather than the composer (`lib/ui-focus.ts`,
`GroupMemberList.tsx:130`). Open `?view=dm&dm=OM%20chatters&panel=members` at
1440×900, then `agent-browser set viewport 700 900`: driven 2026-11-07 on
`/rooms/`, **Add someone** and **Leave group** stayed mounted and the panel
went full width. Two parts are not reachable here. A member row opens no menu
on click or right-click in the fixture. **Leave group** confirms only for the
last member (`GroupMemberList.tsx:112-121`), and the seeded group has others,
so it calls the no-op `leaveGroupDm` directly. Load at 700 px instead and the
seeded panel never opens. That is the phone default above, not a fault.

### New DM, Create or join a server, Getting started (added 2026-10-28)

- **New DM:** on `shell-fixture.html?view=home&alerts=quiet`, button **New DM** (`HomeHub.tsx:747`) opens a dialog named **New Message**. It has textbox **Search connections** and the four seeded connections ana, dax, mira and rho (`NewMessageModal.tsx:250`). Shell mounts `NewMessageModal` (`Shell.tsx:4547`); the old `NewDmModal` was deleted in `228c35f9`. The sidebar DMS header `+` (**New message**, `Sidebar.tsx:4722`) opens the same **New Message** dialog, and Escape returns focus to the `+`. It lives in the DMS group, which the sidebar shows on `?view=dm` and `?view=home`, not on `?view=room`. Driven on both hosts 2026-10-29. Starting the DM needs the daemon-pair lane.
- **Create or join a server:** the rail button **Create or join a server** (`Shell.tsx:4217`) opens a dialog named **Create or Join a Server**, with **Create a server** and **Join with invite link** (`Modals.tsx:129-170`). **Create a server** moves to **Create your server**, with **Server name**, **Back** and **Create server**. Creating a server, and the channel, topic and doc modals, were not driven.
- **Getting started checklist:** the checklist shows only for an enrolled account or a first-run candidate with zero spaces and zero DMs (`HomeHub.tsx:621-625`, `:284`), and the fixture always has spaces. Seed it in the browser before loading Home:

  ```bash
  agent-browser eval 'localStorage.setItem("om.chat.gettingStarted", JSON.stringify({enrolled:true}))'
  agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=home&alerts=quiet')"
  # heading #getting-started-title "Getting started", "1 of 5 complete":
  # Join or create a server (done), Send your first message (Open a room),
  # Follow someone (Follow), Try the quick switcher (Open), Invite your agent (Learn how)
  agent-browser eval 'localStorage.removeItem("om.chat.gettingStarted")'
  ```

  The key is sticky, like `message=cozy`, so remove it afterwards. The dismiss control is **Dismiss getting started**. "Start here" is a different surface: the `<h2>Start here</h2>` in Browse channels (`BrowseChannels.tsx:432`) shows only on a first run with no subscribed channels (`:257`, `:269`), and `WelcomeToChat` needs zero spaces (`HomeHub.tsx:613`). Both are driven since 2026-12-26; see First run: Start here and the welcome card.

Verified 2026-10-28 at `2dd7aad1` on `/rooms/` and `/chat/` (nightly maintenance, fixture lane). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261028/r1/` (frames 10-12, 44).

### Create Category name prompt (added 2026-10-28)

On `shell-fixture.html?view=room&alerts=quiet`, open the sidebar server header button **Thanefield Capital**. Its menu lists Read, Mute, Invite, Server Settings, Create Channel, **Create Category**, Server Library, Open World, Clean up topics (`/rooms/` only), Notification Settings, the mute durations, Leave Server and Copy server ID. **Create Category** (`ServerMenu.tsx:38`) opens `NamePromptModal` (`Modals.tsx:173`) as a dialog named **Create Category**, with the hint "Shows as a separator in the sidebar…", focus in the **Category name** input and a **Create Category** button. Escape closes it. Submitting calls `createCategory` (`Sidebar.tsx:2757`, `:6540`). Since `12f1ea24`, a viewer who can arrange categories also sees an **Alert category** checkbox. With the category stubs from [channel-and-topic-navigation.md](channel-and-topic-navigation.md) (Categories: order, move and alert mark), submitting `Pager` with the box ticked adds an empty **category Pager, empty** header and holds `{"s1":["Pager"]}` in `om.chat.pendingAlertCategories` (both hosts, 2026-11-19). Without the stubs the box is absent, and the submit is still not driven. Find the header button by its text: there are two **Thanefield Capital** buttons, and the sidebar one is the last. `NameEditModal` opens only from `session.openNameEditPrompt` (**Change Name** on your own user menu). The fixture leaves that unstubbed, with `nameEditPrompt: null` (`shell-fixture.tsx:3764`), so seed it instead (next section). `DisplayNameAskModal` needs `profileReady()`, which the fixture stubs to false; mount it alone instead (Pick a display name).

Verified 2026-10-28 at `07f7d04c` on `/rooms/` and `/chat/` (scheduled maintenance, fixture lane). Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261028/r1/` (`*-create-category-name-prompt.png`).

The sidebar's own **Create channel** button (`Sidebar.tsx:4961`, shown because the fixture stubs `spaceActionVisible` true) opens the same dialog as the server menu's **Create Channel**: **Create channel**, with the textbox **Channel name**, a private-channel checkbox and a **Create channel** submit. Escape closes it. Driven 2026-11-08 on `/rooms/` and `/chat/`. The Library panel's **New doc** is not reachable: it calls `session.requestNewDoc` (`LibraryPanel.tsx:1440`), which neither shell fixture stubs (`newDocRequest: null`, `shell-fixture.tsx:4337`), so no dialog opens.

### DM row menu (added 2026-10-31)

On `shell-fixture.html?view=dm&alerts=quiet`, dispatch a `contextmenu` event
on the `.channel-row-identity` of **Direct message with ana, 2 unread**
(`Sidebar.tsx:6353-6515`). The handler sits on the row (`Sidebar.tsx:2947`),
so an event dispatched on the `treeitem` itself, with the row's own `clientX`
and `clientY`, opens the menu too (driven 2026-11-22; an earlier note here
said a parent row element opens nothing). On `/rooms/` the
three 1:1 rows share `data-row-key="dm-user:u-ana"`, because the fixture's
`dmPeerUserId` answers `u-ana` for everyone (`shell-fixture.tsx:3971`), so
select a 1:1 row by its accessible name there; `/chat/` keys them `u-ana`,
`u-dax` and `u-mira`. The menu opens with an
identity header (**ana**, a `menuitem` named **Open ana's profile**), a quick bar holding the **Mute** tile (since
`9d16dfed`; see below; also a `menuitem`, so `find role button` misses it) and seven items: **Follow**, **Invite to Server** (a submenu), **Add to Desk**,
**Close DM**, **Block**, **Copy @ana** and **Copy user ID**. A followed peer
would read **Unfollow** or **Cancel follow request**, a Desk DM **Remove from
Desk**, and a blocked peer **Unblock**; the fixture seeds none of those. The
follow verbs, `closeDm`, `confirmBlockUserById` and `unblockUserById` are
unstubbed, so the offer is proved and every effect is pending. Driven on
`/rooms/` (18135) and `/chat/` (18136) at `936f5b64`.

**Mute from the row menu (since `9d16dfed`, driven 2026-11-13 at `504b08d5`).**
The DM header no longer has a mute bell: no button named "Mute the conversation
with …" or "Notifications for …" remains on `view=dm` (both hosts). Instead:

1. Open the row menu as above. The quick bar `[data-testid=dm-quickbar]` holds
   one button, **Choose how long to mute the conversation with ana** (text
   **Mute**). Click it (hover does not open it). On `/chat/` the click can fail
   with "covered by `div.channel-row.dm-row`" while the menu is still sliding
   in; wait a beat and click again.
2. The flyout lists **15m**, **1h**, **8h**, **24h** and **Until unmuted**.
3. On `/rooms/`, pick **1h**, press Escape and reopen the menu. The tile now
   reads **Muted**, its name ends "(muted until HH:MM)", its title is "Muted
   until HH:MM", and the flyout adds **Unmute conversation**. The `/chat/`
   fixture's `setDmMuted` is a no-op, so there only the offer is provable.
4. On **OM chatters** (a group) the tile is **Choose how long to mute OM
   chatters**, and the flyout adds the checkbox **Only @mentions**
   (`aria-checked="false"`).

Evidence: `http://127.0.0.1:8098/vomc-nightly-20261113/r1/` (frames 17-20, 25).

A group row's menu differs (driven 2026-11-22 on `/rooms/`): **Edit group
settings** sits directly before **Add to Desk**, and **Block** and **Copy user
ID** are absent because a group has no peer. See "Three doors, one dialog"
above.

### Message request banner (added 2026-11-22)

A DM from someone you have not accepted shows a strip above the composer
(`DmRequestBanner`, `ChatPane.tsx:5469-5528`, mounted at `:1212-1216`):
"**<name>** wants to message you. Replying, reacting, or pinning accepts the
request." with **Accept**, **Ignore** and **Decline**, plus **Report** and
**Block** when the conversation knows the peer's user id. After an accept the
strip reads **Request accepted** (`[data-testid=dm-request-accepted]`).

No fixture seeds a pending request on an open DM, so seed one through the
session-capture shim:

```bash
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=dm&dm=ana&alerts=quiet')"
agent-browser eval '(()=>{const o=window.__om,d=o.dmFor("ana");o.dmRequestPendingForMe=()=>true;o.dmRequestAcceptedFor=()=>false;o.acceptDmRequest=async()=>{d.request=false;o.dmRequestAcceptedFor=()=>true;o.version=Number(o.version)+1;o.closeConfirm()};d.request=true;o.version=Number(o.version)+1;o.closeConfirm();return 1})()'
#   [data-dm-request-banner]: "ana wants to message you. …" with Accept, Ignore, Decline
agent-browser find role button click --name "Accept" --exact
#   the banner leaves; "Request accepted" shows
```

Driven 2026-11-22 on both hosts. The fixture's `ana` has no `peerUserId`, so
**Report** and **Block** do not render there. Without the recipe's
`dmRequestAcceptedFor = () => false`, every fixture DM shows **Request
accepted** above its composer: the fixtures leave that predicate out and the
inert stand-in answers truthy. It is a fixture artefact, not a state. The accept is the stub above, not
the relay's; **Ignore** (`closeDm`) and **Decline** were not pressed. The report
dialog ("Report @handle" with **Harassment**, **Spam or scam**, **Other** and
**Also block**, `lib/session.ts:11631-11671`) is not wired by either fixture:
`openDmReportDialog` falls to the inert stand-in. **Report** renders once
`peerUserId` is set, and by source a press then opens nothing. [profiles.md](profiles.md) ("Report a
person") points it at the product's own dialog code; driven that way
2026-11-29 on `/rooms/`, the banner's **Report** opened **Report @ana**.

**Ignore, Decline, Report and Block (2026-12-16, both hosts).** Add
`d.peerUserId` (24 hex) to the seeded DM and stub `displayNameFor` and
`requestResolvedIdentity`; the strip then shows all five buttons. **Ignore**
calls `closeDm`, **Decline** `declineDmRequest`, **Report**
`openDmReportDialog` and **Block** `confirmBlockUserById`, each once with the
peer (`n1216-dm-request-strip`). The verbs are recorded, not run.

### Message requests row (added 2026-11-01)

`?requests=N` (`shell-fixture.tsx:3432-3443`, 0–9) knocks N strangers onto
the pinned **Message requests** row above the DMs. On
`shell-fixture.html?view=dm&requests=3&alerts=quiet` the sidebar shows a
`treeitem` named **3 message requests** (`Sidebar.tsx:4654`); clicking it
changes nothing (`openMessageRequests`, `lib/session.ts:36201`, is unstubbed,
so the click resolves to `INERT`), and the hash stays `#/dm/ana`. The
Connections **Requests** tab's **Messages 0** tab (`FriendsPane.tsx:1171`) is
the other door and renders **No message requests waiting.** without the seed.
Driven 2026-11-01 on `/rooms/` at `936f5b64`. Opening the inbox, accepting or
declining a request need a stub or a daemon.

### The 99+ headline (added 2026-11-02)

Since `4cd3434f` the Home headline caps its count: `formatUnreadCount`
(`lib/animated-count-parts.ts:35-42`, `UNREAD_COUNT_CAP = 99`) prints the
grouped number up to 99 and the literal **99+** past it, and `HomeHub.tsx:694`
wraps only the number in `<b>`. The fixture lane reaches it through the rail
seed: `shell-fixture.html?view=home&alerts=quiet&rail=counts` seeds the **vex**
DM at 120 unread (`shell-fixture.tsx:2203`), and the `h1` reads
**99+ unread across 4 conversations.** (driven 2026-11-02 on `/rooms/`). The
same seed leaves the DM treeitem named **Direct message with vex, 120 unread**
while its `.rail-badge` reads **99+**: the row label does not go through the
formatter, only the pill and the headline do. No channel or topic seed exceeds
99 (`channels=many` tops out at 20), so the sidebar channel label's
**, 99+ unread** form (`Sidebar.tsx:3365`) is source-only here.

### Typing indicator in a DM (added 2026-11-09)

`?view=dm&dmTyping=peer` no longer shows anything: the fixture writes `typing`
onto `DmState`, but the strip reads `session.ephemeral.typistsFor(...)`
(`Composer.tsx:1667`), which neither fixture stubs. Driven without a stub, the
DM shows no typing line. Seed `ephemeral` instead:

```bash
cat > "$SCRATCH/fixture-ephemeral-stub.js" <<'JS'
Object.defineProperty(Object.prototype, "ephemeral", { configurable: true, writable: true, enumerable: false,
  value: { typistsFor: (t) => (t && t.kind === "dm" ? { names: ["ana"], count: 1 } : { names: [], count: 0 }),
           noteTyping() {}, clear() {}, applyPresenceDelta() {} } });
JS
agent-browser --init-script "$SCRATCH/fixture-people-stub.js" \
  --init-script "$SCRATCH/fixture-ephemeral-stub.js" open about:blank
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=dm&alerts=quiet')"
# -> "ana is typing" above the composer (TypingIndicator.tsx)
```

### Change Name (added 2026-11-16)

With the session-capture shim from [message-actions.md](message-actions.md),
assign the prompt directly. The shape is `{spaceId, userId, username,
initialScope}` (`lib/session.ts:5305`):

```bash
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=room&alerts=quiet')"
agent-browser eval '(()=>{const o=window.__om;o.nameEditPrompt={spaceId:"s1",userId:"u1",username:"kyle",initialScope:"server"};o.closeConfirm();return 1})()'
# dialog "Change Name": radios Everywhere / Only in Thanefield Capital (checked),
# the nickname box (placeholder kyle), Clear nickname, Save
agent-browser find role radio click --name "Everywhere"
# placeholder "loading current name...", Save disabled: the fixture's profileReady() is false
```

Driven 2026-11-16 on both hosts. Use `initialScope:"server"`, because the
**Everywhere** face waits on `profileReady()`, and both fixtures answer false.
`closeNameEditPrompt` is unstubbed, so by source Esc and Save leave the modal
open (not driven). Set `nameEditPrompt` back to `null` and call
`closeConfirm()` to close it. The
natural door, **Change Name** on your own user menu, needs `userMenu` seeded
and still calls the unstubbed `openNameEditPrompt`, so it was not driven.

### The DM peek's empty and failed states (added 2026-11-29)

Either host, with the session-capture shim, at 1440x900. Stub `peekDm` to
answer an empty conversation or throw, and `dmFor` to answer nothing, so the
peek has no live conversation to fall back on:

```bash
agent-browser set viewport 1440 900
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=dm&alerts=quiet')"
agent-browser eval '(()=>{const o=window.__om;window.__dmpeek={mode:"empty"};o.dmFor=()=>undefined;
  o.peekDm=async({username})=>{if(window.__dmpeek.mode==="fail")throw new Error("dm peek failed");return {label:username,messages:[],hasMore:false}};
  return document.querySelectorAll(".dm-row").length})()'
#   5 .dm-row on /rooms/, 3 on /chat/
agent-browser hover .dm-row
#   .dm-peek .dm-peek-empty "No messages yet. Say something."
agent-browser mouse move 900 700
agent-browser eval 'window.__dmpeek.mode="fail"'
agent-browser hover .dm-row
# wait about 2.5 s
#   .dm-peek .dm-peek-empty "Couldn't load this preview."
```

The recipe moves the pointer off the row between the two hovers, so the
first peek closes before the second opens. The step block is `n1129-dm-peek-states` in
`run-artifacts/vomc-tools/steps-n1129.txt`. Driven 2026-11-29 on `/rooms/`
(18186) and `/chat/` (18187) with the same copy, frame
`14-dm-peek-failed-rooms.png`. The fetch answers are stubs; a real empty or
failing DM history was not driven.

### Focus returns to the Members panel (added 2026-12-16)

`/rooms/` `?view=dm&dm=OM%20chatters&panel=members#/dm/OM%20chatters`: focus a
`[data-member-id]` row and press Enter. **Profile for dax** opens and takes
focus; Escape closes it, the panel stays, and focus is back on the same row
(`n1216-members-focus`). Confirms stacked over the panel were not driven.

### The DM row menu's other forms (added 2026-12-18)

DM rows exist only in the DM view: open `shell-fixture.html?view=dm&dm=ana`, then
right-click `[role=treeitem][aria-label^="Direct message with"]`. Both hosts
(`n1218b-dm-menu-unblock-close`, `n1218b-dm-menu-follow-desk`):

- With `__om.isBlockedUser = () => true` the menu offers **Unblock** and **Close
  DM**, and no **Block** or **Follow**. **Unblock** calls
  `unblockUserById("u-ana", "ana")`; **Close DM** calls `closeDm` with ana's row.
- With `__om.relationshipFor` answering `isFollowing: true` the menu offers
  **Unfollow**, which calls `unfollow("ana", "u-ana")`. With
  `isRequestedByMe: true` it offers **Cancel follow request** instead, with no
  **Follow** or **Unfollow**, and pressing it calls `cancelFollowRequestTo("ana")`
  (`n1226-follow-request-cancel`, both hosts, 2026-12-26). Load a fresh page for
  this: after **Add to Desk** the row leaves the list unless `dmClosed` is
  stubbed, and a right-click then finds nothing.
- **Add to Desk and Remove from Desk** are proved on both hosts (2026-12-19, see
  the next section).

### Add to Desk and Remove from Desk from the DM row menu (added 2026-12-19)

The Desk is not a session key. It is `Sidebar` state loaded from localStorage
`om.chat.desk` (`Sidebar.tsx:2639`, `lib/desk.ts`) and re-read on the window
event `om-chat-prefs-armed`. The menu reads it on every open: `isOnDesk` on the
row's `dm-user:<peerUserId>` key gives **Remove from Desk**, otherwise **Add to
Desk** (`Sidebar.tsx:2650`). Pressing it runs `toggleDesk`, which saves the new
list to `om.chat.desk`.

Two fixture stubs are needed on both hosts, through the shim, before the first
right-click:

- `__om.dmClosed = () => false`. Neither fixture defines `dmClosed`, so its
  truthy INERT answer makes the Desk section skip every desked DM
  (`Sidebar.tsx:4436`), and the DMS list subtracts it too. The row then
  vanishes and the next right-click lands on another DM. That was the 2026-12-18
  "menu did not flip" reading on `/chat/`: a fixture gap, not a product bug.
- `__om.dmPeerUserId = (u) => ({ana: "u-ana", dax: "u-dax", mira: "u-mira"})[u]`.
  The `/rooms/` fixture answers `u-ana` for every DM, so all three rows share
  one Desk key.

Then bump `__om.version` and call `__om.closeConfirm()`. Proved on both hosts
(`n1219-dm-menu-desk-add-flip`, `n1219-dm-menu-desk-seeded`, and on `/rooms/`
`n1219-dm-desk-distinct-peers-rooms`):

- ana off the Desk offers **Add to Desk**. Pressing it writes `om.chat.desk` once
  with `{kind: "dm", id: "ana", conversationId: "c1", peerUserId: "u-ana"}`.
- The next right-click on ana offers **Remove from Desk**. Pressing it writes an
  empty list.
- A Desk seeded in storage for dax, plus an `om-chat-prefs-armed` event, makes
  dax's menu offer **Remove from Desk** while mira's still offers **Add to
  Desk**.
- With distinct peer ids the three rows carry the keys `dm-user:u-ana`,
  `dm-user:u-dax` and `dm-user:u-mira`. After ana is added all three rows are
  still drawn, with ana's moved into the Desk section.

### A library note on the Desk (added 2026-12-20)

A Library note pinned to the Desk shows in the home sidebar's **DESK** section
as `[data-row-key="desk-doc:<docId>"]`, named **Note <file name>** with the
path as its title (`Sidebar.tsx`, the `desk-doc:` row). A right-click offers
**Open Note** and **Remove from Desk**. **Open Note** calls
`session.openLibrary({docId})`, and **Remove from Desk** saves the Desk without
it.

The row needs a view that draws the home sidebar, and also the home library's
docs. `view=library` has the docs but draws the Library tree in that column,
not the Desk. So use `?view=dm&dm=ana&alerts=quiet` on both hosts, and seed
through the shim:

- Override `homeSpace` with `Object.defineProperty(__om, "homeSpace", {value:
  {spaceId: "s1", state: "ready", error: null}, configurable: true, writable:
  true})`. The `/rooms/` fixture defines it as a getter that answers only on
  the library view, and the cloud fixture defines it as a plain field.
  `docsFor("s1")` already returns `d1` and `d2` on both.
- Write `om.chat.desk` as `{"seeded":true,"refs":[{"kind":"doc","id":"d2"}]}`,
  dispatch `om-chat-prefs-armed`, bump `__om.version` and call
  `__om.closeConfirm()`.

Proved on both hosts (`n1220-desk-doc-row`):

- The row reads **Note runbook.md**, with the title `runbook.md`.
- Its menu lists exactly **Open Note** and **Remove from Desk**.
- **Open Note** calls `openLibrary({"docId":"d2"})`.
- **Remove from Desk** removes the row and writes `om.chat.desk` once, with an
  empty list.

The real Library open and the note's other Desk door, **Add to Desk** on a
Library note, were not driven.

### Message requests: the row and the rail knock (added 2026-12-18)

`/rooms/` only, `?view=dm&dm=ana&requests=3` (`n1218b-message-requests-knock`).
The sidebar's **3 message requests** row only expands and collapses its list
(`aria-expanded` false → true) and calls nothing. The rail knock
(`.rail-knock`, "3 message requests waiting, open requests") is the door: it
calls `openMessageRequests`. The real method, run on a small context, opens
Connections on `{kind: "friends", tab: "requests", requestFilter: "messages"}`
with one back entry. The `/chat/` fixture has no `dmRequests`, so its row reads
"undefined message requests" (fixture only).

### Follower requests with counts (added 2026-12-18)

`?view=friends&tab=requests`, both hosts (`n1218a-follower-requests-seed`).
Assign `__om.pendingIncomingRequests` (two rows of `{id, requesterId,
requesterUsername, createdAt}`) and `__om.pendingOutgoingRequests = []`, then
bump the version. The chips read **Incoming 2** and **Sent 0**, both names
show, and no "NaN" is left in the text. The console still logs a NaN child from
another unstubbed count.

### Remove a follower, and follow back (added 2026-12-25)

On **Connections**, the caret beside **Following** lists **Unfollow**, **Remove
follower** and **Block** (`FriendsPane.tsx:340`, `:810`). Remove asks first.
Someone who follows you and whom you do not follow has **Follow back**.
Driven 2026-12-25 on both hosts (`n1225-remove-follower`):
`?view=friends&tab=connections`, seed `followerIds`, `followingIds` and
`mutualIds` as Sets and `followersVisibility = "full"`. The calls were
`removeFollower("u-ana")` and `follow` for `u-dax`.

### First run: Start here and the welcome card (added 2026-12-26)

Driven 2026-12-26 on both hosts (`steps-n1226e.txt`).

- **Start here** (`BrowseChannels.tsx:269`, `:432`, `n1226-start-here`): on
  `?view=channels`, press every **Unsubscribe from ...** button (four on the
  fixture). With none left, "Start here" appears with **#Bitcoin**, **#Fed path**,
  **#Hyperliquid** and **#Polymarket**, each with a reason. No seed is needed.
- **Welcome to OpenMarket Chat** (`HomeHub.tsx:613`, `n1226-welcome`): on
  `?view=home`, wrap `__om.sidebarView` to return `spaces: []`. The card offers
  **Create a server**, **Join with invite** and **Explore public rooms**.

### Pick a display name (added 2026-12-26)

`DisplayNameAskModal` (`Modals.tsx:1045`), mounted alone with a stand-in session,
both hosts (`n1226-display-name-ask`, `n1226-display-name-keep-skip`). A refused save
shows the reason and stays open; the next save closes it. **Skip for now** closes
and stores nothing, so it asks again. **Keep @name** closes without saving and
stores `om.chat.displayNameAsk.v1:…`, which stops the question. The stand-in needs
`destroyed: false`, or **Keep** stores nothing. When the shell shows the question
was not driven.

### Unfollow with Undo, Accept all, and the Connections filter (added 2026-12-26)

Driven 2026-12-26 on both hosts (`steps-n1226d.txt`, `-h`); every call was recorded.

- **Unfollow** someone who does not follow you (`FriendsPane.tsx:326-331`,
  `n1226-unfollow-undo`): no confirm. The toast "Unfollowed mira" carries **Undo**,
  which follows them again.
- **Accept all** (`FriendsPane.tsx:1041-1052`, `n1226-accept-all-filter`) sits beside
  Incoming and makes one `acceptAllFollowRequests` call. The Connections steps in
  that same block fail; use the next one.
- **All / Followers / Following** (`FriendsPane.tsx:737-745`,
  `n1226-connections-filter`): each narrows the list. The fixture's `openFriends`
  always goes to the retired `online` tab, where the filter is not drawn, and
  `active` is a getter. Define both through the shim, as the block does.

### A follow that fails, and a person you cannot message (added 2026-12-27)

Both hosts, `steps-n1227c.txt`.

- **Follow someone** (`FriendsPane.tsx:125`, `:1650-1665`, `n1227c-follow-refused`): an
  unknown name reads "Hm, didn't work. Double check that the username is correct."
  Any other refusal shows its own words.
- **No permission to message** (`Composer.tsx:1556-1573`, `:5239`,
  `n1227c-dm-cannot-message`): the composer is replaced by "You can't message @bob
  right now", with no text box. Seed `relationshipFor` to answer `canMessage: "no"`.

## Gotchas

- **`rail=counts` is a `/rooms/` seed only.** The `/chat/` fixture has no
  `counts` branch, so `shell-fixture.html?view=home&alerts=quiet&rail=counts`
  on `/chat/` (it lands on `/chat/home`) reads the
  default **2 unread across 1 conversation.**; prove the **99+** headline on
  `/rooms/` (2026-11-02).
- **Home renders one `<h1>` on desktop**, the unread summary
  (`"2 unread across 1 conversation."`). The `"Home"` heading is inside the
  mobile-only header block (`max-width: 768px`), so at 1440×900 it does not
  exist. Looking for a second heading there is looking for nothing.
- **"Search messages" and "Inbox" are mobile-only too**, in that same header
  block. Neither resolves on desktop Home. The desktop search entry point is
  the sidebar's "Search or jump to…" pill, and that is inert in the fixture —
  so message search has no driveable desktop route here at all.
- **Only `requests` and `blocked` reach the hash.** `?tab=requests` gives
  `#/connections/requests` and `?tab=blocked` gives `#/connections/blocked`.
  Everything else — `connections`, the retired `friends`, and any unknown value
  like `pending` — lands on `#/connections/online` no matter what you passed,
  and no chip renders as active. So the route tells you nothing on the default
  view, and neither does the active state. Assert on the chip list itself.
  The real tab ids are `connections`, `requests`, `blocked`; `friends` retired
  with `#697`, and `online`, `all` and `pending` were never translated.

  Do not try to derive this from `hashForView` — reading that function alone
  predicts `?tab=pending` lands on `#/connections/pending`, and it does not.
  The cause is a **fixture stub**: `openFriends` there is written
  `openFriends: () => navigate({ kind: "friends", tab: "online" })`
  (`tools/visual/shell-fixture.tsx:3993`) — no parameter, hardcoded tab, unlike
  the real `ChatSession.openFriends`, which honours its argument. Boot seeds the
  hash, routing parses it back, the parsed view differs in shape from the raw
  fixture view for every id except `requests` and `blocked`, so navigation
  fires and the argument-blind stub lands on `online` every time. Those two are
  immune only because they round-trip identically and the equality guard
  returns early before the stub is ever called.
- **`?view=friends&tab=blocked` crashes the pane today.** You get *"People
  could not load"* with a Try again / Reload pair. It is fixture seeding, not a
  product regression: the fixture stubs `session.blocks` as `[]` while
  `BlockedView` expects `{rows, …} | null`, so `state?.rows.length` throws on
  the missing `rows`. Do not caption this as a bug in the app, and do not
  "fix" it by editing the map — it needs a fixture-seed change in
  `tools/visual/shell-fixture.tsx`, which belongs to whoever next ships a
  Blocked-tab change.
- The DM rail rows are `treeitem`; the Home surface's own conversation cards are
  `button` (`"ana · Direct message 2"`). The same conversation is reachable two
  ways with two different roles — verify both if your change touches either.
  That card is specifically the "Waiting for you" row, and it is only there
  because the fixture seeds ana with 2 unread.
- **The DM peer id is hardcoded on `/rooms/`.** That fixture answers `"u-ana"`
  for `dmPeerUserId()` whatever `?dm=` says, so `?view=dm&dm=dax` renders dax's
  name over ana's avatar and presence. Only `dm=ana` is coherent there. The
  `/chat/` fixture answers one id per username.
- `OM chatters` seeds a group DM tape with a long link and a long-name PDF so
  the narrowed transcript and Members panel can be reviewed together. `just
  me` also resolves as a group route, but it is intentionally sparse. Group
  routing still uses `conversationId`, never the mutable display label; prove
  that wire identity separately with the focused session tests when changing
  routing behavior.
- The composer in a DM is subject to the same read-only draft lease as
  everywhere else — see [composer-and-sending.md](composer-and-sending.md).
- Presence in the fixture is seeded, not live. Anything about presence
  *changing* (reachability, going away, reconnect) needs the daemon-pair lane.

- **From a DM, the rail Home button does not leave the DM.** In DM mode the
  session is already in Home, so `Home: DMs and connections, N pending follow
  request` keeps `#/dm/ana`. Return to the hub with the sidebar `treeitem`
  named **Home**, which lands on `#/home`.
- **Chip clicks cannot switch tabs here.** Clicking **Requests** from the
  default view calls the argument-blind `openFriends` stub and stays on
  `#/connections/online`. Load `?view=friends&tab=requests` instead.
- **A DM header can show "Join call (undefined in call)".** That is the
  autofill proxy, not a live call: neither shell fixture stubs
  `session.dmVoiceRosterFor`, so `DmLiveCallPill` (`ChannelToolbar.tsx:149-165`)
  reads `.length` off `INERT` and renders the pill with `undefined`. Seen on
  `?view=dm&dm=ana` on both hosts, 2026-10-29. Never caption it as a call in
  progress, and never report it as a product bug.

### Verification record

**Last verified:** 2026-12-29 (nightly maintenance). **Product commit:** `d311d7da` (GitLab origin/main; rooms-client 0.131.0, built from its release commit; seven commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-28 apart from random values, dates, timing and the changes this guide now describes. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261229/r1/`.

**Previous record:** 2026-12-28 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-27 apart from random values, dates and timing. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261228/r1/`.

**Previous record:** 2026-12-27 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** New on both hosts: a refused follow and a person you cannot message (`n1227c-follow-refused`, `n1227c-dm-cannot-message`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-26 apart from random values, dates and timing. **Limitations:** the new steps ran on recorded stubs, not a store or daemon. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261227/r1/`.

**Previous record:** 2026-12-26 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** New: Start here and the welcome card, picking a display name, Unfollow with Undo, Accept all, the Connections filter and Cancel follow request (`n1226-start-here`, `n1226-welcome`, `n1226-display-name-*`, `n1226-unfollow-undo`, `n1226-accept-all-filter`, `n1226-connections-filter`, `n1226-follow-request-cancel`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-25 apart from random values, dates and timing. **Limitations:** the new steps ran on recorded stubs, not a store or daemon. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261226/r1/`.

**Previous record:** 2026-12-25 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; three commits past `3e0ac28e`). **Scope:** New on both hosts: removing a follower and following back (`n1225-remove-follower`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-24 apart from random values, timing and the differences named in the README pass note. **Limitations:** the new steps ran on recorded stubs, not a store or daemon. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261225/r1/`.

**Previous record:** 2026-12-24 (nightly maintenance). **Product commit:** `3e0ac28e` (GitLab origin/main; rooms-client 0.127.0; one Helm commit past `24f28b9b`). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195, run-owned lanes), because the Aside CLI could not connect to its local daemon: 835 block runs, every block of this guide included. Against 2026-12-23 no step failed; the nine readings that differed are random stand-in values, sampled panel-exit frames and other timings. Two blocks that first misread while three streams ran together matched when re-run alone. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261224/r1/`.

**Previous record:** 2026-12-23 (nightly maintenance). **Product commit:** `24f28b9b` (GitLab origin/main; rooms-client 0.127.0; 11 commits past `6abe757d`). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 to 18193, `/chat/` 18194 and 18195, openscape 18196, run-owned lanes), because the Aside CLI could not reach its local daemon: 786 block runs, every block of this guide included. Against 2026-12-21 and 2026-12-22 no step failed for a product reason; blocks whose readings differed under load, or that the Chat Wrapped banner covered, matched when re-run alone without the banner, or differed only in random ids, sampled exit frames and timings. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261223/r1/`.

**Previous record:** 2026-12-21 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-20 pass). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes), because `aside guide` reported a newer CLI, which only the operator updates: 732 block runs, every block of this guide included. Against 2026-12-20 no step failed for a product reason; blocks whose readings differed under load matched when re-run alone. The DM home block's edit steps failed twice with an empty message menu (the hover-to-**More** race); with a 500 ms settle after the hover they passed twice, and that form replaces it in next night's streams. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261221/r1/`.

**Previous record:** 2026-12-20 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-19 pass). **Scope:** New on both hosts (agent-browser `run.py`): the Desk note row (`n1220-desk-doc-row`) with its menu, **Open Note** and **Remove from Desk**. The DM home block's mute and edit steps, which had failed every night, now pass in repaired form (the mute tile is a `menuitem`, and the message's own toolbar **More** is clicked once the row menu is closed). **Limitations:** `homeSpace` is overridden through the shim, and the Library open is a recorded call. Also the full scripted re-drive on agent-browser (720 block runs, every block of this guide included); against 2026-12-19 no step failed for a product reason. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261220/r1/`.

**Previous record:** 2026-12-19 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-18 pass). **Scope:** New, both hosts: Add to Desk and Remove from Desk from the DM row menu. Driven on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18187, `/chat/` 18188, run-owned lanes) because Aside could not inspect its windows. **Limitations:** stub sessions and recorded writes, so the proof covers what the app shows and stores, not the wire. Also the full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes), because Aside could not inspect its windows all night: 706 block runs, every block of this guide included. Blocks whose page did not boot under load were re-run alone. Against 2026-12-18 and 2026-12-17 no step newly failed. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261219/r1/`.

**Previous record:** 2026-12-18 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-17 pass). **Scope:** New (both hosts unless the section says otherwise): the DM row menu's Unblock, Unfollow and Cancel follow request forms, the requests row against the rail knock, and follower requests with counts. The full scripted re-drive, driven in Aside for the first time (`aside repl` through the step translator `vomc-tools/aside/aside-run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes, storage cleared per block). Every block ran, including those of this guide; the 13 blocks that need a network route or a file upload ran on agent-browser. Against 2026-12-17 no step newly failed. **Limitations:** the new proofs use stub sessions, mounted components and recorded calls, so they cover what the app shows and calls, not the wire. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261218/r1/`.

**Previous record:** 2026-12-17 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; one commit past `3d43e5a7`, which adds `/compact`). **Scope:** The full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186, `/chat/` 18187, openscape 18188, run-owned lanes): all 546 block runs finished, including every block that belongs to this guide, with no new failing step against 2026-12-16. **Limitations:** The others are unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261217/r1/`.

**Previous record:** 2026-12-16 (nightly maintenance). **Product commit:** `3d43e5a7` (GitLab origin/main; rooms-client 0.127.0; one commit past `fc7e2301`, a Docker base-image digest with no source change). **Scope:** New: **Ignore**, **Decline**, **Report** and **Block** on the request strip (both hosts) and focus returning to the Members panel (`/rooms/`). Corrected: **Clear name** and the typing text. Also the full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186, `/chat/` 18187, openscape 18188, run-owned lanes): all 459 block runs finished, including every block of this guide, and matched the 2026-12-15 logs step by step apart from last night's load failures, random stand-in values and sampled panel states. **Limitations:** A real request and confirms stacked over Members. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261216/r1/`.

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

**Previous record:** 2026-12-02 (nightly maintenance). **Product commit:** `f72bacbc` (GitLab origin/main; 34 commits past `84f91cfb`: the channel topic in the header replacing alert Notes, custom emoji pictures, origin card, drawing in the box, compress and convert, Manage Emojis, DM message links, the stale lazy-surface copy). **Scope:** New tonight on `/rooms/`: emoji-only DM rows at 48 px with `dm-jumbo`, text rows at the 1.375 ratio, and DM emoji margins proportional to the channel's. The rest by the re-drive. **Limitations:** `/chat/` has no `tape=` emoji seeds. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261202/r1/`.

**Previous record:** 2026-12-01 (nightly maintenance). **Product commit:** `84f91cfb` (GitLab origin/main; 13 commits past `49bc8c00`: custom server emojis, alert header Notes in both header kinds, the topic list's Resolved view, the Board article card). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-30 logs: apart from timing samples, date drift and flaky steps that also flip on a `49bc8c00` baseline, no step that passed then fails now. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261201/r1/`.

**Previous record:** 2026-11-30 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; no commits past the 2026-11-29 pass). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-29 logs at the same tree: apart from timing samples and date drift, no step that passed then fails now. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261130/r1/`.

**Previous record:** 2026-11-29 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; no commits past the 2026-11-28 pass). **Scope:** new tonight: the DM peek's empty and failed states (both hosts). Then the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-28 logs at the same tree: apart from timing samples, date drift and last night's fixed steps, every step gave the same result. **Limitations:** the new sections rest on shim seeds and init-script stubs, never a store or daemon round trip; otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261129/r1/`.

**Previous record:** 2026-11-28 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; 12 commits past `5acbd605`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, with the `notesForRoom` init script on every session. Every step was compared mechanically with the 2026-11-27 logs at `5acbd605`; apart from timing, dates and the blocks that crashed then on the `notesForRoom` fixture bug, every step gave the same result, so no regression came from the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261128/r1/`.

**Previous record:** 2026-11-27 (nightly maintenance). **Product commit:** `5acbd605` (GitLab origin/main; rooms-client 0.125.0; 27 commits past `0f3fd22c`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, with a `notesForRoom` init script on every session (see alerts.md, Gotchas). Every block a judge flagged was re-run alone on this tree and on a baseline worktree at `0f3fd22c` (18189/18190); the results matched, so no regression came from the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261127/r1/`.

**Previous record:** 2026-11-26 (nightly maintenance). **Product commit:** `0f3fd22c` (GitLab origin/main; rooms-client 0.125.0; 7 commits past `557ee9ed`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time; two read-only judges compared every result with its expectation and each flagged block was re-run alone. This guide's source did not change in the delta. **Limitations:** the DM **Mute** and edit steps are step faults (the tile is a `menuitem`); **Report** and **Block** do not render on the request banner (the fixture `ana` has no `peerUserId`). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261126/r1/`.

**Previous record:** 2026-11-25 (nightly maintenance). **Product commit:** `557ee9ed` (GitLab origin/main; rooms-client 0.125.0; 11 commits past `9c697d6e`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time; every failing step was re-run alone and compared with this guide. This guide's source did not change in the delta. **Limitations:** the DM mute tile and DM edit steps faulted on the step file's role (the tile is a `menuitem`) and were not re-proved tonight; their 2026-11-24 record stands. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261125/r1/`.

**Previous record:** 2026-11-24 (nightly maintenance). **Product commit:** `9c697d6e` (GitLab origin/main; rooms-client 0.125.0; 22 commits past `4b6f42b4`). **Scope:** the scripted core-path re-drive of this guide's recipes (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world); every failed or disagreeing step was re-run alone. This guide's source did not change in the delta. The DM row's mute tile (a `menuitem`) → **1h** → **Muted**, and a DM **Edit Message** save, were re-run alone. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261124/r1/`.

**Previous record:** 2026-11-22 (nightly maintenance). **Product commit:** `4b6f42b4` (GitLab origin/main; rooms-client 0.124.0; one commit past `84e88e56`). **Scope:** `/rooms/` (18186): the three doors of **Edit group** after `4b6f42b4` (header title; the row menu's **Edit group settings** on `dm:g1` and on the unnamed `dm:g2`; the Members panel's **Edit group settings**), with the prefill, the route change of the row door, the three Members buttons and focus back on **Cancel**; an unchanged **Save** closing and a changed one staying open; the 1:1 row menu without the item. Both hosts: the 1:1 row menu's eight entries; the message request banner, seeded, with **Accept** → **Request accepted**; **Change Name** through the shim. `/rooms/`: the Home headline, **New DM**, **Add someone**, the five Connections chips, the empty public directory and the 99+ headline. **Limitations:** `/chat/` has no group, so the three doors are `/rooms/` only. The rename, accept and mute calls are fixture stubs or inert. The DM mute tile, DM edit and the typing line were not re-driven tonight (the tile is a `menuitem`; my recipe looked for a button). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261122/r1/`.

**Previous record:** 2026-11-21 (nightly maintenance). **Product commit:** `84e88e56` (GitLab origin/main; rooms-client 0.124.0; 33 commits past `7e3f0cde`). **Scope:** `/rooms/` (18193) and `/chat/` (18194), `?view=dm&dm=ana`, people stub and session-capture shim, with the peer given a 24-hex id: `hi @ana` and `ask @nova` (a person outside the DM) each painted a mention chip, went out as `om://user/<id>` and drew `.mention-pill`; `ask @zed` stayed typed (`/rooms/`). On `/rooms/`, `cc @an` listed **MEMBERS** with `ana`, and the pick sent the link; the DM edit box's length cap. **Limitations:** a pick and a typed name read the same on the wire; a group DM, the owner-not-agent rule (`47997903`) and delivery to the mentioned person need a store. No other DM or Home surface was driven tonight. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261121/r1/` (frames 05, 06, 24, 32).

**Previous record:** 2026-11-20 (nightly maintenance). **Product commit:** `7e3f0cde` (GitLab origin/main; rooms-client 0.122.0; 16 commits past `12f1ea24`). **Scope:** `/rooms/` (18193), `?view=dm&dm=ana`: the header's **Media and files** button (`aria-haspopup="dialog"`) opened the dialog with **Media 25 / Files 6** and the DM file rows; the group DM `OM chatters` shows the button. The Home, Connections and DM routes mounted in the route smoke on both hosts. **Limitations:** the DM door was not driven on `/chat/`; nothing else in this guide was re-driven tonight. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261120/r1/` (frame 04).

**Previous record:** 2026-11-19 (nightly maintenance). **Product commit:** `12f1ea24` (GitLab origin/main; rooms-client 0.120.0; 12 commits past `c19e2f70`). **Scope:** `/rooms/` (18191) and `/chat/` (18192). The **Create Category** dialog was driven with and without the category stubs: without them it has no checkbox; with them it shows **Alert category**, and a ticked submit adds **category Pager, empty** and the pending entry. A route smoke found that `/chat/` `view=dm&dm=OM%20chatters` reads **Loading messages in OM chatters**, because the cloud fixture has no group-DM seed. The table now says the route is `/rooms/`-only. **Limitations:** the category write is stubbed; DM surfaces outside Create Category were covered only by the route smoke. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261119/r1/` (frames 11, 12).

**Previous record:** 2026-11-16 (nightly maintenance). **Product commit:** `96644a29` (GitLab origin/main; rooms-client 0.118.0; unchanged since the 2026-11-15 pass). **Scope:** `/rooms/` (18177) and `/chat/` (18178), people stub and session-capture shim: a seeded `nameEditPrompt` mounts **Change Name** on the **Only in Thanefield Capital** face, with **Clear nickname** and **Save**. On `/chat/`, **Everywhere** shows "loading current name..." with **Save** disabled. **Limitations:** Save and Clear call stubs; the user-menu door was not driven; the other DM and Home recipes keep the 2026-11-13 record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261116/r1/` (frame 06).

**Previous record:** 2026-11-13 (nightly maintenance). **Product commit:** `504b08d5` (GitLab origin/main; rooms-client 0.117.0; 32 commits past `eae9681d`). **Scope:** `/rooms/` (18170) and `/chat/` (18171), people stub: `view=dm` has no header mute bell; the ana row menu with the **Mute** quick tile and seven items; the 15m / 1h / 8h / 24h / Until unmuted flyout on both hosts; on `/rooms/`, **1h** → **Muted** "until HH:MM" and **Unmute conversation**, and **OM chatters** with **Only @mentions**. **Limitations:** the `/chat/` mute is an offer only (`setDmMuted` no-op); the menu's other verbs stay pending. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261113/r1/` (frames 17-20, 25).

**Previous record:** 2026-11-09 (scheduled maintenance). **Product commit:** `16da8ecf` (GitLab origin/main; one CI-only commit past `82390825`). `/rooms/` (18141) and `/chat/` (18142): with the `ephemeral` stub, `view=dm` shows "ana is typing" on both hosts; without it, `view=dm&dmTyping=peer` shows no typing line (`/rooms/`). **Limitations:** a real typing frame and the group-DM roster were not driven. Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261109/r1/`.

**Previous record:** 2026-11-09 (nightly maintenance). **Product commit:** `82390825` (GitLab origin/main; rooms-client 0.114.0; 49 commits past `08fe407b`). **Scope:** `/rooms/` and `/chat/`, with the people stub: `view=dm&dm=ana` (composer **Message ana…**, 2 rows) and the sidebar **Create channel** dialog on both hosts. **Limitations:** the group DM create flow not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261109/r1/`.

**Previous record:** 2026-11-08 (nightly maintenance). **Product commit:** `08fe407b` (GitLab origin/main; rooms-client 0.112.0; unchanged since the 2026-11-07 pass). **Scope:** `/rooms/` (18183) and `/chat/` (18184): `view=dm&dm=ana` (`#/dm/ana`, `/chat/dm/ana`), `view=home` ("2 unread across 1 conversation."), and the sidebar **Create channel** dialog (new). **Limitations:** `view=friends&tab=blocked` still reads **could not load** (carried); **New doc** has no stub. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261108/r1/`.

**Previous record:** 2026-11-07 (nightly maintenance). **Product commit:** `08fe407b` (GitLab origin/main; rooms-client 0.112.0; 89 commits past `ea399e62`). **Scope:** `/rooms/` (18180) and `/chat/` (18181): `view=dm` mounts **ana** with 2 rows; `view=home` reads "2 unread across 1 conversation.". `/rooms/` (18180) `view=dm&dm=OM%20chatters&panel=members` opened at 1440 px keeps the group **Members** panel (**Add someone**, **Leave group**) open after `set viewport 700 900`, now full width. **Limitations:** the member menu, the profile return and the last-member **Leave this group?** confirm were not reached (a row click or right-click opens nothing, and the seeded group has other members); `/chat/` has no group DM seed. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261107/r1/`.

**Previous record:** 2026-11-06 (nightly maintenance). **Product commit:** `ea399e62` (GitLab origin/main; rooms-client 0.111.0; 74 commits past `873a57ce`). **Scope:** `/rooms/` (18180) and `/chat/` (18181): `view=dm` mounts **ana** with 2 rows; `view=home` reads "2 unread across 1 conversation.". **Limitations:** group DM and **Edit group** only by the route smoke. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261106/r1/`.

**Previous record:** 2026-11-05 (nightly maintenance). **Product commit:** `873a57ce` (GitLab origin/main; rooms-client 0.109.1; 17 commits past `ce14d4ba`). **Scope:** `/rooms/` (18170) `view=dm&dm=OM%20chatters`: **Edit group name and picture** opens the dialog **Edit group**. **Limitations:** the picture save and Home headline were not re-driven; their 2026-11-04 record stands. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261105/r1/` (`34`).

**Previous record:** 2026-11-04 (nightly maintenance). **Product commit:** `ce14d4ba` (GitLab origin/main; rooms-client 0.109.1; 16 commits past `ba4389e7`). **Scope:** `/rooms/` (18160): Home **2 unread across 1 conversation.**; `?view=dm&dm=ana` → `#/dm/ana`; the **Edit group** dialog, picture set, save, remove and the `groupPicture=1` seed (see Group DM name, picture and add). `/chat/` (18161): Home headline; no group DM seed. **Limitations:** rename and add are INERT; the relay picture upload is not provable here. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261104/r1/` (`home-01`, `gdm-01` to `gdm-05`).

**Previous record:** 2026-11-03 (nightly maintenance). **Product commit:** `ba4389e7` (GitLab origin/main; rooms-client 0.108.0; one CI-only commit past `3f8f24bc`). **Scope:** `/rooms/` (18143) and `/chat/` (18144): Home **New DM** → **New Message** (**Search connections**); **Create or Join a Server**; the DM with ana; Connections empty state; Requests **FOLLOWER REQUESTS — NAN**; Blocked **People could not load**; 9 subscribe rows and the empty directory; the server header menu → **Create Category** (16 items on `/rooms/`, 15 on `/chat/`). `/rooms/` only: **OM chatters** → **Add to group**; `rail=counts` **99+ unread across 4 conversations.** (the vex DM is still named **120 unread**); the 8-item DM row menu; `requests=3` → **3 message requests**. **Limitations:** unchanged. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261103/r1/` (`dm-*`).

**Previous record:** 2026-11-02 (scheduled maintenance). **Product commit:** `3f8f24bc` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18141): Home **2 unread across 1 conversation.** → **New DM** → **New Message** with **Search connections**; **Direct message with ana, 2 unread** → `#/dm/ana`, composer **Message ana · $ for markets · /chart to post one**; group DM `panel=members` **Add someone**; `rail=counts` → **99+ unread across 4 conversations.** with the row still named **Direct message with vex, 120 unread**. `/chat/` (18142): Home headline, **New DM** → **New Message**, the ana DM; `rail=counts` is not seeded there. **Limitations:** Requests, Browse channels, the DM row menu and the group rename were not re-driven; their nightly records stand. Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261102/r1/`.

**Previous record:** 2026-11-02 (nightly maintenance). **Product commit:** `3f8f24bc` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18137) and `/chat/` (18138): Home **2 unread across 1 conversation.** (`#/home`, `/chat/home`) → **New DM** → **New Message**; **Create or join a server** → **Create or Join a Server** (**Create a server**, **Join with invite link**); the Requests tab (**Request type**: All, Followers NaN, Messages); **Browse channels** (5 Subscribe buttons); the DM row menu (ana: Follow, Invite to Server, Add to Desk, Close DM, Block, Copy @ana, Copy user ID); on `/rooms/`: `requests=3` → treeitem **3 message requests** (click inert, hash stays `#/home`); the **Getting started** heading and **Dismiss getting started** with the `om.chat.gettingStarted` seed; **Rename group** → dialog **Rename group** with **Group name**; `rail=counts` → **99+ unread across 4 conversations.** while the vex treeitem keeps **120 unread**. **Limitations:** the `/chat/` DM header still does not open the profile drawer; the typing indicator and the directory states were load-smoked only. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261102/r1/`.

**Previous record:** 2026-11-01 (nightly maintenance). **Product commit:** `936f5b64` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18137): Home (**2 unread across 1 conversation.**) → **New DM** → **New Message** with **Search connections** and ana / dax / mira / rho; **Create or join a server** → **Create or Join a Server**; the Getting started checklist (5 items) with the `om.chat.gettingStarted` seed; **Requests** tab (**Followers NaN** still); the DM row menu (Follow, Invite to Server, Add to Desk, Close DM, Block, Copy @ana, Copy user ID); **Rename group** on OM chatters; Browse channels (9 public · 4 subscribed) and `directory=empty`; the **3 message requests** row from `?requests=3`. `/chat/` (18138): **New Message**, **Create or Join a Server**, the DM row menu and the DM hover peek. **Limitations:** **Add someone**, **See connections**, **Follow someone** and the blocked tab were not re-driven; every menu verb and the requests inbox stay pending. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261101/r1/` (`home-01` to `home-06`, `census-01`/`02`, `chat-04`, `chat-06`).

**Previous record:** 2026-10-31 (nightly maintenance). **Product commit:** `936f5b64` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18135): `?view=home` **New DM** → **New Message** (ana, dax, mira, rho); rail **Create or join a server** → **Create or Join a Server**; server menu **Create Category** → **Create Category** and **Create Channel** → **Create channel**; `?view=dm&dm=OM%20chatters` **Rename group** dialog; `?view=friends&tab=requests` → `#/connections/requests` with the **Request type** tablist (All / Followers NaN / Messages 0); `?view=channels&directory=empty` "This workspace has no public channels yet." and `&directory=loading&connection=offline` "The channel directory is out of reach."; the DM row menu. `/chat/` (18136): **New Message**, **Create or Join a Server**, **Create Category**, the DM row menu, and 390×844 Chats → `/chat/dm/ana` → **Back to Chats**. **Limitations:** Sending, creation, rename and add effects; Blocked tab crash; Start here and WelcomeToChat seeds. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261031/r1/`.

**Previous record:** 2026-10-30 (scheduled maintenance). **Product commit:** `47cb13bf` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/`: Home `#/home` with **New DM**, **Follow someone**, **Create or Join Server**, **See connections**; **New DM** → **New Message** with **Search connections**; **Create or Join a Server**; `#/dm/ana`; DMS **New message** → **New Message**; **Rename group** (found with `find title`); **Add someone** → **Add to group**; `tab=requests` chips, tablist and NaN counts; **Browse channels**. **Limitations:** Rename and add are no-ops; `/chat/` DMs were driven only through the hover peek and the mobile path. Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261030/r1/` (frames 17-19).

**Previous record:** 2026-10-29 (nightly maintenance). **Product commit:** `cdfb1b0f` (origin/main; rooms-client 0.108.0). **Scope:** Home h1 `2 unread across 1 conversation.` at `#/home` and `/chat/home`. On **OM chatters**, **Rename group** opened **Rename group** (value `OM chatters`), and with `panel=members` **Add someone** opened **Add to group** (**Search mutual connections**). On `?view=dm&dm=ana`, the sidebar DMS header **New message** opened **New Message** (**Search connections**), and Escape returned focus to the `+`, on both hosts. **Limitations:** Starting a DM, rename and add are fixture no-ops. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261029/r1/` (frames 06, 24, 50–51, 61).

**Previous record:** 2026-10-28 (nightly maintenance). **Product commit:** `2dd7aad1` (origin/main). **Scope:** Home h1 `2 unread across 1 conversation.` at `#/home`; `view=dm` landed on `#/dm/ana` with 2 rows; `dm=OM%20chatters` gave `#/dm/OM%20chatters`. **Rename group** opened **Rename group**, and **Add someone** opened **Add to group**. New DM, Create or join a server and the Getting started checklist rendered on both hosts (section above). **Limitations:** Connections, requests, `view=public`, the Blocked tab (fixture crash), presence, a real catalog and every create or send effect were not driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261028/r1/` (frames 10-12, 14, 44).

**Previous record:** 2026-10-27. **Product commit:** `6c15b0fb286e9dc1b6cb130c9c97cd7e0afa9254` (origin/main). **Scope:** Home h1 `2 unread across 1 conversation.` at `#/home`; `view=dm` landed on `#/dm/ana` with 2 rows. **Limitations:** Connections, requests, `view=public`, the Blocked tab (fixture crash), presence and a real catalog were not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261027/r01/` (frame 21). Previous record: 2026-10-26 at `5820fbea`.
