# Settings and appearance

User, server, and channel settings — and the appearance controls that repaint
every other surface in the app. The most genuinely interactive fixture surface
in the repo: these controls really work, so this is the best place to prove an
interaction end to end.

## Sub-features

- User settings, eighteen entries plus a conditional OM Settings: My Account, Profiles, Privacy, Sealed
  Messages, Appearance, Notifications, Audio, Keyboard Shortcuts,
  Accessibility, Doc Editing, **Recovered Drafts**, Agent Settings — then a Help
  group (How Agents Work, How the Library Works, How Apps Work, Slash Commands,
  Moderating Servers) and Log Out. Recovered Drafts arrived with `#741` and its
  page id is `draft-recovery`, not `recovered-drafts`. It is **ungated** — no
  permission, no flag, no "only when you have orphans" check — so eighteen is
  the count in every state, and a nav that comes back seventeen is a real
  regression rather than a seeding difference.

  **Eighteen is fixture truth, not app truth.** The Agents group gains an
  **OM Settings** row (id `om`) only when the caller supplies `omPage`.
  `Shell.tsx:4654` always does, so the **running app shows nineteen**;
  `settings-fixture.tsx` does not, so this lane shows eighteen. Both were
  counted on 2026-11-22: 18 buttons in `nav` **Settings navigation** on
  `settings-fixture.html?host=user&page=account`, and 19 in the dialog opened
  by `shell-fixture.html?view=settings&settingsPage=appearance`. Count
  eighteen here and you have confirmed the fixture, not the product. (This
  paragraph said nineteen and twenty until 2026-11-22: `83b02ee4` retired the
  **To-dos** page, and the counts were not carried. It was twenty-one until
  `#978` retired the matching **Persona** row, "now that Agents is its home" —
  persona is reached through Agents now, see
  [om-and-agents.md](om-and-agents.md).)
- Appearance: theme (dark / light / sync with OS), palette (Graphite, Slate,
  Moss, Warm, Brass), accent (Clay, Blue, Iris, Plum, White), and per-context
  message density. Density is three nested `radiogroup`s, not tabs: **Chat
  layout** (Bubbles / Streamlined / Custom), and under Custom, **Server channel
  layout** and **Direct message layout** (Bubbles / Streamlined each). A fourth
  radiogroup, **Message display** (Cozy / Compact), sits alongside them.
- Chat background (since `59f4b22c` and `873a57ce`): a personal picture behind
  the messages (**Chat only**) or behind the whole window (**Whole window**),
  with a **Dim** slider (0–100 %). Since `e60bfd73`, `2f4c247d` and `746aaabd`
  the set state is a live preview you drag to position the picture, with a
  **Zoom** group (Fit, Fill or a percentage). It is uploaded to the account and
  follows the user to other devices. The **Advanced** section's **LIVE PREVIEW** shows only
  placeholder people (Avery Lane, Helper Agent, You) on `example.com`, never
  the user's own contacts (`8d487dc1`).
- Avatar positioning (`2f4c247d`): picking a new avatar under **Profiles**
  opens **Position your avatar**, where you drag the part that shows before
  anything uploads.
- The settings nav has no build or version footer since `55a41da9`.
- High-contrast mode and its interaction with every palette. The system
  contrast preset follows `prefers-contrast: more` independently of the
  explicit high-contrast switch (`packages/chat-ui/src/components/settings/appearance.ts`, `prefers-contrast: more` at `:313`).
- Server settings: Overview, Roles, Members, Moderation, Invites, Emojis,
  Integrations, Work Ledger, Projects, Library, Recovery, Import Vault, Danger.
  **Emojis** (`4b6a4124`) shows with `manage-server`, or since `b34c9e8e` with
  `manage-emojis` on a store at permissions version 8 or higher
  (`mayManageEmojis`, `lib/space-actions.ts:163-171`); see
  [custom-emojis.md](custom-emojis.md). The Roles editor lists **Manage
  Emojis** right after **Manage Server** ("Add, rename and delete this
  server's emojis"), and hides it below version 8 (`RolesEditor.tsx:481`). There is **no Access
  page on the server host** — Access is a channel page.
- Channel settings: Overview, Access, Webhooks, Moderation, Danger — gated by
  the viewer's role (`ChannelSettings.tsx:807-821`). Overview has no to-do
  control: `83b02ee4` retired the channel's "To-do widgets" dial and the
  per-viewer override with the legacy board (driven 2026-11-15 on both hosts:
  `host=channel&page=overview&perms=owner` shows **Overview**, **Topics** and
  **Channel index**, and no to-do text). Overview's **Channel Topic** box holds
  1000 characters since `7f94e6af` (`ChannelSettings.tsx:905`; it was 256).
  It seeds from the channel's topic (`session.channelTopic`, `:171`) and a save
  sends `topic` only when it changed (`overviewPatch`, `9f5d15d9`; unit-tested).
  The topic shows under the channel's name in the header: see
  [channel-and-topic-navigation.md](channel-and-topic-navigation.md).
  Webhooks also offers **Convert webhooks to alerts**. Its review step lets the
  owner select legacy webhooks; URLs and senders stay while deliveries become
  alert cards in that channel's tape (`WebhooksPage.tsx:730`,
  `ConvertWebhooksStepper.tsx:316,419`). Since `a4fc84cb` each webhook row
  holds one truncated line each for the name, the route chip
  (`[data-webhook-binding]`, now under the name) and the meta line
  (`[data-webhook-meta]`, the whole text in its title). The meta reads
  "<room> chat · by <name> · <date> · never used", and drops "by" when the
  creator names no one: the raw id, the `om-<last 6>` placeholder or the
  unknown label (`settings/creator-name.ts`, `WebhooksPage.tsx:775-795`).
  Since `68b52c02` and `9547c3aa` a row bound to an alert feed carries a
  compact text action on the route chip's line
  (`[data-webhook-route-line]`, `:824-872`; `.webhook-class-switch`,
  `shared/alerts.css:513`). A Ring feed shows **Switch to Log**; a Log feed
  shows **Switch to Ring...** (`:866`, `:877`). The chip shrinks first, and
  the action group on the right holds only **Copy URL** and **Details**.
  The chip drops the feed's name when it equals the row's name
  (`routeChipText`, `:86`). The switch shows for the feed's owner or someone
  with manage-room, on a live feed in the room's loaded feed list. **Switch to
  Ring...** also needs the alarm gate (mass-mention or manage-room). **Switch
  to Log** acts at once (`switchToLog`, `:239`): it toasts "<feed> now logs:
  it posts cards and pages nobody". **Switch to Ring...** opens a dialog
  (`[data-webhook-ring-dialog]`, `:1223`). The dialog reads "Ring pages every
  member of <room> each time it fires. Log only posts cards. Switching clears
  the feed's noisy and ignored flags." and offers **Cancel** and **Switch to
  Ring**; the **Notes** box is gone since `6945438c`. A switch to Ring patches
  the constant action line "investigate" and toasts "<feed> now rings <room>
  when it fires" (`switchToRing`, `:243-252`); a failure shows inline in the dialog. Refusals
  read through `classSwitchRefusal` (`:105`): permission, archived feed, or a
  conflict ("The feed changed at the same time. Try again."). A switched row
  repaints at once, and a feed list GET still in flight is replaced, so it
  cannot undo the switch (`adoptFeedClass`, `:212`).
  A row whose feed was archived or deleted has **Repair...** instead. That, the
  create form and the row's **Details** are in
  [server-and-channel-administration.md](server-and-channel-administration.md).
  Integrations event-subscription rows follow the same rule
  (`IntegrationsPage.tsx`).
- Keyboard Shortcuts carries an **Editing** group with one switch, **Vim mode**
  (`UserSettings.tsx:1182`, `878049d8`/`b1ed7135`). It is off by default and
  stored as `localStorage["om.chat.vimMode"]` (`"true"`/`"false"`). It is synced and
  scoped per account (`lib/prefs.ts`) and turns on Vim keys in the message box
  ([composer-and-sending.md](composer-and-sending.md)) and the doc editor
  ([your-library.md](your-library.md)). It adds no nav entry. The page's search
  keywords gained `vim modal editing`, so searching `vim` narrows the nav to
  Keyboard Shortcuts.
- Settings search, the Esc-to-close rail behavior, and the open/close
  transition. Since `06ee56bd` the dialog also closes on **browser Back**:
  `SettingsShell.tsx:189` calls `useOverlayHistoryDismiss`
  (`packages/chat-ui/src/lib/overlay-history.ts`), so Esc is no longer the only dismissal path.
- The **Grammar & shortcuts** modal (`ShortcutsModal.tsx`; keymap `mod+/`, `lib/keymap.ts:145`), the **Log Out** confirmation, and the server **Invites** page's invite-link dialog (`InviteLinkDialog.tsx`).
- **Tone previews** on Notifications: one `[data-tone-row]` each for
  `mention`, `notify` and `ring`, with **Import...**, **Preview** and
  **Reset** (`settings/NotificationTones.tsx:212-250`). **Preview** plays the
  tone through `previewTone` (`lib/ping.ts:78-83`) at the notification
  volume. The gain is the percent squared (`lib/notification-volume.ts:54-57`),
  and at 0 % nothing plays (`ping.ts:40-42`). The call ring itself is in
  [voice-and-calls.md](voice-and-calls.md).
- **Work Ledger** toasts (`settings/WorkLedgerPage.tsx`): rotating the hook
  secret (`[data-worklog-rotate]`, `:418`) shows the new secret once and
  toasts "Hook secret minted. Copy it now; it is never shown again." (`:240`).
  Saving the digest schedule (`[data-worklog-save-schedule]`, `:545`) toasts
  "Digest set for <hour> <tz>" (`:232`).
- **Integrations, Rotate key**: an owned app's row `[data-app-keys=<appUserId>]`
  reads "N active key(s)" with **Rotate key** (`settings/IntegrationsPage.tsx:738-753`).
  Rotating shows the new key and toasts "Key rotated. The old key stops
  working immediately." (`:345`).
- **Drag to reorder roles**: each role rail row `[data-role-row=<roleId>]` is
  draggable unless it is `@everyone`, out of your reach, or the rail is
  filtered (`settings/RolesEditor.tsx:570-583`). Dragging over a row marks
  `drop-above` or `drop-below` by the row's midpoint (`:619-628`). The drop
  permutes the existing positions and calls `updateRole(spaceId, roleId,
  {position})` for each role that moved (`:330-357`, `:632-645`).
- **Who may create, move and delete roles** (`05bc9354`): **Create role**
  (`[data-create-role]`) is enabled for an owner or admin, and for a
  **Manage Roles** delegate who holds any real role, even one at position 0.
  A delegate with no role of their own sees it disabled, titled "You need a
  role of your own to create roles below it" (`RolesEditor.tsx:238-246`,
  `:530`). A holder of the **Administrator** grant edits and drags every role,
  including ones at or above their own (`:247-254`). **Delete Role** in a
  row's **More options for <role>** menu stays bounded: it is disabled on any
  role that is not below the viewer's highest, administrator or not
  (`:258-259`, `:1049`). A plain delegate still sees roles at or above their
  own read only, and a drag past one toasts "You can only reorder roles below
  your highest role." (`:350`, `:498`).

## How to get to it (user POV)

You click the gear beside your name, a settings dialog opens over the app with
a list of sections down the left. You pick **Appearance**, choose Light theme,
and the whole app repaints behind the dialog — no save button, no reload.
Under **Notifications** you press **Preview** to hear a tone. A server owner
mints a Work Ledger hook secret, rotates an app's key under **Integrations**,
or drags a role up the **Roles** rail to change its rank. A member given
**Manage Roles** can create a role once they hold any role of their own. One
who also holds **Administrator** can move roles above their own, but cannot
delete them.

## Driving it with control-om-chat

Settings has **its own fixture**, with a `?host=` / `?page=` / `?perms=`
vocabulary. `?view=` does nothing here.

```bash
export AGENT_BROWSER_SESSION=verify-settings
agent-browser set viewport 1440 900
agent-browser open "$(control-om-chat url \
  'tools/visual/settings-fixture.html?host=user&page=appearance')"
```

| Route | State |
|---|---|
| `settings-fixture.html?host=user&page=account` | My Account |
| `settings-fixture.html?host=user&page=appearance` | Appearance |
| `settings-fixture.html?host=user&page=appearance&theme=light` | Appearance, opened in light |
| `settings-fixture.html?host=user&page=appearance&contrast=high` | High contrast |
| `settings-fixture.html?host=user&page=notifications` | Notifications |
| `settings-fixture.html?host=user&page=accessibility` | Accessibility |
| `settings-fixture.html?host=user&page=draft-recovery` | Recovered Drafts — empty until you seed a draft; see A recovered draft |
| `settings-fixture.html?host=server&page=roles&perms=owner` | Server roles, as owner |
| `settings-fixture.html?host=server&page=moderation&perms=owner` | Server moderation |
| `settings-fixture.html?host=channel&page=access&perms=owner` | Channel access |
| `settings-fixture.html?host=channel&page=overview&perms=owner` | Channel overview |
| `settings-fixture.html?host=channel&page=webhooks&perms=owner` | Webhooks, including the conversion review step |

On the Webhooks route the two seeded rows read
`bitcoin chat · by justintg · 7/2/2026 · never used` and
`bitcoin chat · by ada · 6/18/2026 · never used` on `/rooms/`, with no raw
creator id and a 288 px text column (driven 2026-11-27). On `/chat/` they read
`by  ·` with a blank name. The cloud settings fixture's name lookup answers a
blank but truthy value, most likely its `INERT` stand-in; the cause was not
traced. Treat it as a fixture artefact until a real store shows it.
A creator with no name was not seeded (it needs a `window.fetch` wrap), and
Integrations seeds no subscription rows.

On the Webhooks route, choose **Convert webhooks to alerts** and check the
selection review and channel-tape explanation. Cancel to leave the fixture
unchanged. The source fixture proves the wizard's UI; an authenticated server
is still required to prove conversion effects.

The dialog is `dialog` named **"Settings"**; the section list is `navigation`
named **"Settings navigation"**. Scope to them when a label is ambiguous.

A complete worked proof — action, resulting state, and a side effect outside
the control:

```bash
agent-browser eval 'document.documentElement.dataset.theme'          # "dark"
agent-browser screenshot artifacts/<run>/<rev>/01-appearance-dark.png

agent-browser find role radio click --name "Light theme"

agent-browser eval 'document.documentElement.dataset.theme'          # "light"
agent-browser snapshot -i -c | grep -i theme
#   radio "Dark theme"  [checked=false]
#   radio "Light theme (selected)" [checked=true]
agent-browser screenshot artifacts/<run>/<rev>/02-appearance-light.png
```

Other handles that resolve today:

```bash
agent-browser find role button   click --name "Notifications"
agent-browser find role searchbox fill  "keyboard" --name "Search settings"
agent-browser find role searchbox fill  "vim" --name "Search settings"       # -> only Keyboard Shortcuts
agent-browser find role switch   click --name "Vim mode"   # on settings-fixture ?host=user&page=shortcuts,
                                                         # or shell ?view=settings&settingsPage=shortcuts
agent-browser find role radio    click --name "Moss palette"
agent-browser find role radio    click --name "Iris accent"
agent-browser find role tab      click --name "Direct message"   # preview toggle, NOT density
```

### Shortcuts modal, Log Out confirm, invite link (added 2026-10-27)

- **Shortcuts modal:** on any shell route, press `Meta+/` (mod is Meta on macOS). It opens dialog **Grammar & shortcuts**, which **Close shortcuts** dismisses. Both `/rooms/` and `/chat/` were driven. `Control+/` did not open it on `/chat/`, so use Meta.
- **Log Out:** `shell-fixture.html?view=settings&alerts=quiet` → button **Log Out** (`--exact`) opens alertdialog **Log Out**, reading "Are you sure you want to log out?", over the **Settings** dialog. Driven on both hosts. Confirming is a no-op (`onLogout={() => {}}`, `shell-fixture.tsx:5460`), so real logout stays pending.
- **Invite link:** `shell-fixture.html?view=server-settings&settingsPage=invites&alerts=quiet` → **Create invite link** opens dialog **Invite link settings**, with expiry and max-uses controls. Creating a link is INERT. The inbound `InviteLanding` has no harness (it is mounted only by `src/App.tsx:738`).

Verified 2026-10-27 at `6c15b0fb` (maintenance pass, fixture lane). Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261027/r1/` (frames 22-23, 31, 40-41).

### The rail account panel (added 2026-11-10)

`UserPill.tsx` is the rail tile at the bottom left, named **Account: <name>,
<status>** (`aria-haspopup="dialog"`). On a shell route with the people stub,
click it; the panel is portaled to `body` and its rows are `.account-row`
buttons with no `aria-label`:

```bash
agent-browser click 'button[aria-label^="Account:"]'   # "Account: kyle, Unknown"
#   panel: K / kyle / Unknown, rows Edit Profile, Online, Copy Username, Settings, Log Out
agent-browser eval '(()=>{[...document.querySelectorAll(".account-row")].find(r=>r.innerText.trim()==="Online").click()})()'
#   presence choices Online, Idle, Do Not Disturb
agent-browser eval '(()=>{[...document.querySelectorAll(".account-row")].find(r=>r.innerText.trim()==="Settings").click()})()'
#   dialog "Settings"
```

Driven on `/rooms/` and `/chat/` at `eae9681d` (2026-11-10); **Settings** was
pressed on `/rooms/` only. The status reads "Unknown" because the fixtures do
not seed presence. Picking a presence, **Edit Profile** and **Copy Username**
were not driven. Mousedown outside, Escape and a window resize close it.

The presence row also opens the custom status box, with a **Clear after** choice
(named **Clear custom status after**): **Don't clear**, **30 minutes**, **1 hour**,
**4 hours** and **Today** (`UserPill.tsx:416-433`, `lib/status-expiry-presets.ts`).
The list was driven 2026-12-17 on both hosts (`n1217-clear-after`); saving a
status was not.

### Why a control is off (added 2026-11-10)

`Button`, `Menu` rows and `MenuSelect` take a `disabledReason`
(`shared/ui/Button.tsx:14-19`, `shared/ui/Menu.tsx:22-25`,
`MenuSelect.tsx:82-86`). With a reason the control stays focusable, is not
`disabled`, carries `aria-disabled="true"` and is described by the reason.
The Projects ticket in mute is the dense case; see
[projects.md](projects.md): twelve controls on 2026-11-10 and fourteen on
2026-11-22 (`/rooms/`), all described by "You're muted in this server until
Jan 1, 8:00 AM.". Since `d3aebbb5` the mute is seeded through the
session-capture shim, not `ticketMuted=1`.

The notification settings show the other shape. `UnsavedBar` keeps **Save**
truly `disabled` and points `aria-describedby` at the reason:

```bash
agent-browser open "$(control-om-chat url 'tools/visual/settings-fixture.html?host=user&page=notifications')"
agent-browser click '[aria-label="Enable quiet hours"]'
agent-browser fill  '[aria-label="Quiet hours time zone"]' 'Mars/Olympus'
#   "Unknown time zone; keeping Asia/Kuala_Lumpur"; the unsaved bar's
#   **Save Changes** disabled (aria-describedby "unsaved-save-disabled",
#   "Enter a valid IANA time zone before saving"); **Reset** reads **Discard changes**
```

The bar mounts only once the draft is dirty: the **Enable quiet hours** click
alone shows **Reset** and **Save Changes**, both enabled (re-driven
2026-11-26 on `/rooms/`). Match the button by **Save Changes**; an exact
"Save" finds nothing.

Driven on `/rooms/` at `eae9681d` (2026-11-10). Evidence:
`http://127.0.0.1:8098/verify-om-chat-maint-20261110/r1/` (frames 14-15, 19-22).

A right-click menu row shows the reason under its label, stays focusable, is
`aria-disabled` and does nothing when pressed (`n1217-disabled-reason`,
2026-12-17, both hosts).

### Settings page bodies (added 2026-10-29)

Open `shell-fixture.html?view=settings&alerts=quiet` (user) or
`?view=server-settings&alerts=quiet` (server, space "Macro Lab"), then click the
page's nav button. `?settingsPage=<id>` lands on a page directly
(`shell-fixture.tsx:3136-3141`; the `/chat/` fixture reads the same param). Ids:
`privacy`, `secrets`, `notifications`, `audio`, `accessibility`, `docs`,
`draft-recovery`, `agent-guide`, `library-guide`, `apps-guide`,
`slash-commands`, `moderation-guide`; server `overview`, `roles`, `members`,
`moderation`, `invites`, `integrations`, `library`, `recovery`, `danger`.
Reload between pages that crash (see Gotchas).

The user nav lists 19 entries in the shell (driven 2026-11-15 on both hosts;
`USER_NAV`, `UserSettings.tsx:139-220`): My Account, Profiles, Privacy, Sealed
Messages, Appearance, Notifications, Audio, Keyboard Shortcuts,
Accessibility, Doc Editing, Recovered Drafts, Agent Settings, OM Settings, How
Agents Work, How the Library Works, How Apps Work, Slash Commands, Moderating
Servers, Log Out. The server nav lists 10: Overview, Roles, Members,
Moderation, Invites, Integrations, Library, Recovery, Import Vault, Danger.

What each body opens with, identical on `/rooms/` and `/chat/`:

| Page | First text |
|---|---|
| Privacy | **Privacy** — "Control who can follow you, who can message you…" |
| Sealed Messages | **Sealed Messages** — "Sealed messages are managed by the OM app on the device that holds your keys" unless a `/secrets/*` fetch stub answers on `/rooms/`; then a device status box ("This Mac is linked", since `0751f97f`), RECOVERY CODE, TRUSTED DEVICES, LOST A DEVICE and CHANGED IDENTITIES (see Sealed Messages sections below). `/chat/` always shows the managed-by-the-OM-app text. |
| Notifications | crashes in the shell fixture; renders in `settings-fixture.html?host=user&page=notifications` (**Notifications**, THIS DEVICE, a **Sound** group with the range **Notification volume**, IN THE CHANNEL **Ringing strip at the top**, NOTIFY ME FOR) |
| Audio | **Audio** — "Choose the microphone, speakers, and processing…" (DEVICES) |
| Accessibility | **Accessibility** — MOTION AND FEEDBACK, **Enable reduced motion** |
| Doc Editing | **Doc Editing** — AUTO-PUBLISH WHILE EDITING |
| Recovered Drafts | **Recovered Drafts** (an h2, no h1) — the empty state |
| Help guides | **How agents work**, **How the library works**, **How apps work**, **Slash commands**, **Moderating servers** |
| Server Overview | **Server Overview** — SERVER NAME, SERVER ICON |
| Roles | **Roles** — traders, Full Stack, @everyone |
| Members | **Members** — "5 members", kyle OWNER, ana ADMIN |
| Moderation | crashes in the shell dialog (see Gotchas); on `settings-fixture.html?host=server&page=moderation&perms=owner` it renders with the people stub, carrying **Member actions**, **Active timed mutes** and **Channel bans** |
| Invites | **Invites** — **Create invite link** |
| Integrations | **Integrations** — APPS |
| Library | **Library** — "This server's backend predates library governance…" |
| Recovery | **Library Recovery** — since `d3aebbb5` a `status` callout reads "Recovery isn't available yet: servers can't build recovery previews. Nothing here can run until they can." and **Preview recovery** is disabled (`LibraryRecoverySettings.tsx`, `RECOVERY_SERVICE_READY = false`; driven 2026-11-13 on both hosts with `page=recovery&perms=owner`) |
| Import Vault | **Import Vault** |
| Danger | **Danger** — TRANSFER OWNERSHIP |

In the role editor the colour row is a `role=group` named **Role Color**
(`settings/ColorSwatches.tsx`, used at `settings/RolesEditor.tsx:747`): 21
`.color-swatch` buttons, the first **Default (no color)**, the rest **Role
color #xxxxxx**, each with `aria-pressed`. Driven 2026-11-07 on both hosts at
`?host=server&page=roles&perms=owner`: **Role color #e67e22** starts pressed,
and a click on **Role color #1abc9c** moves `aria-pressed="true"` to it. The
class was `.role-swatch` at `ea399e62`.

A **Projects** server page (keywords "labels tickets"; ticket labels) joins
the server nav when the space runs to-dos in records mode and the viewer can
manage the server or ticket labels (`settings/ServerSettings.tsx:236-239`,
`:304-306`). Its gate is `session.todos?.recordsOn(spaceId) === true`, which
`INERT` never satisfies, so neither settings fixture shows it: live
verification pending.

There is no server **Access** page. Access is a channel page
(`ChannelSettings.tsx:813`), reached only through
`settings-fixture.html?host=channel&perms=owner`. Toggles and saves on these
pages call unstubbed session methods, so only the bodies are proved, not their
effects. Since `4b377801` the Access page's card (the Private switch, roles
and members, the picker, the empty block and the self-lockout warning) lives
in `settings/AccessListEditor.tsx`, which the category permissions dialog
shares; see [channel-and-topic-navigation.md](channel-and-topic-navigation.md),
"Edit Category Permissions and the channel sync line".

Verified 2026-10-29 at `cdfb1b0f` (scheduled maintenance, both hosts). Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261029/r1/` (`settings-*`, `server-settings-*`, `settings-fixture-notifications-*`).

### The channel's category sync line (added 2026-11-28)

Since `4b377801` (rooms-client 0.126.0) a channel's **Access** page says
whether the channel follows its category's access list
(`ChannelSettings.tsx:625`, `:1140-1175`). The line shows only when the
channel sits in a category, its access is `"space"`, and the store sends a
boolean `accessSynced`. A store that leaves `accessSynced` out shows no line.

- Synced: "Synced with category **X**", then "Changes to the category's
  permissions apply here. Changing this channel's own list stops the sync."
- Not synced: "Not synced with category X", then "This channel keeps its own
  list. Syncing replaces it with the category's.", and a **Sync with
  category** button (`[data-category-sync-button]`, `:1167`). It is disabled
  without manage-room, and while the page is busy, saving or has unsaved
  access edits.
- **Sync with category** asks first: **Sync with X?**, "This channel's own
  access list is replaced by the X category's list, and it follows later
  changes to that list. If the category has no list, the channel opens to
  every member of this server.", confirmed by **Sync with category**
  (`:653-658`). The sync calls `syncChannelToCategory`
  (`lib/category-access.ts:69`), re-reads the channel's access and toasts
  **Synced with X**.

Neither settings fixture shows the line as it boots: every room has
`category: null`, and `channelAccessMeta` sends no `access` or
`accessSynced`. The kept init script `run-artifacts/vomc-tools/init/access-space.js`
seeds it. Loaded after the session-capture shim, it wraps the capture, so the
captured session gets a `"space"` access meta (with `accessSynced` from a
`synced=1` query), `updateChannel`, `refreshChannelAccessMeta`, an
`openConfirm` that records the sheet, a `socialConfig`, a toast recorder and
a `fetch` answer for `/categories/` URLs. The meta must have the real
`RoomAccessMeta` shape (`allowedRoleIds: null`, `allowedUserIds: null`,
`postingRoles` with all four tiers); otherwise the page reads dirty at once
and the button stays disabled. Then:

```bash
agent-browser --init-script "$T/init/shim.js" --init-script "$T/init/access-space.js" open about:blank
agent-browser open "$(control-om-chat url 'tools/visual/settings-fixture.html?host=channel&page=overview&perms=owner')"
agent-browser fill '#om-channel-category' Research
agent-browser find role button click --name "Save Changes"
agent-browser find role button click --name Access --exact
```

The step block is `d1128-access-sync` in `steps-delta-1128.txt`. Driven
2026-11-28 on both hosts: the Access page reads "Not synced with category
Research This channel keeps its own list. Syncing replaces it with the
category's." with **Sync with category** enabled. The press records the sheet
**Sync with Research?** with the body above and **Sync with category**.
Confirming sends `POST /spaces/sp-market-desk/categories/sync`, toasts
**Synced with Research**, and the line becomes "Synced with category
Research Changes to the category's permissions apply here. Changing this
channel's own list stops the sync." with no button. A refused sync leaves the
line as it was and toasts "You don't have permission to change this." (403) or
"This server doesn't support category permissions yet." (404), driven 2026-12-17
on both hosts (`n1217-sync-refused`). Still pending: the disabled button for a
viewer without manage-room, and a real store's `accessSynced`.

### A channel's Topics setting (added 2026-12-17)

Channel settings → **Overview** has a **Topics** choice: **Chat only**, **Chat +
Topics** or **Topics only** (`ChannelSettings.tsx:69-85`, `:936-1017`). The first
two save at once. **Topics only** first asks "Make #bitcoin topics-only?": older
messages outside topics are hidden, not deleted, and come back if you switch
back; new messages must go in a topic; it changes the channel for everyone.
**Make Topics Only** confirms. The choice and the question were driven 2026-12-17
on both hosts (`n1217-topics-policy`, `settings-fixture.html?host=channel&page=overview&perms=owner`
with `init/access-space.js`). Saving was not driven.

### A recovered draft (added 2026-12-25)

A doc draft whose server is gone waits on Settings → **Recovered Drafts** with
**Export**, **Relocate** and **Discard** (`settings/DraftRecoverySettings.tsx`).
Seed one, then open the page again:

```js
localStorage.setItem("om.chat.docDrafts.u-self:lost-doc-1", JSON.stringify({
  baseRev: 3, content: "# Exit plan\nUnpublished notes", savedAt: Date.now() - 36e5, spaceId: "space-gone" }))
```

Through the shim give the session a `sidebarView` with one server, and record
`toast` and `requestDocImport`. **Export** toasts "Exported
om-draft-lost-doc-1.md". **Relocate** → **Move here** hands "Exit plan.md" to the
importer with the target server and `originDraftDocId`. **Discard** asks first;
**Discard for good** removes it and the page reads "Nothing to recover". Driven
2026-12-25 on both hosts (`n1225-settings-recovered-draft`); the import itself
was a recorded call.

### Access requests and om's page in Agent Settings (added 2026-12-25)

`/rooms/`, `settings-fixture.html?host=user&page=agent-access`. The fixture's own
request carries no `resolvedBy`, so the client drops it. Answer
`/rpc/v1/agent-grants/requests` and `/agent-credentials/list` from a wrapped
`fetch`, then leave the page and come back (`n1225-frontdesk-request-om`,
`steps-n1225f.txt`).

- **Pending Requests** shows who asks, for what and why, an **Expires** choice,
  **Deny** and **Approve**. Approve sends `{"approve":"all","ttlMs":null}` and
  the section goes.
- **om** in the list opens its own page: the "ask before acting" switch (off
  reads "off · om acts on its own"), its chat turns per hour, and **Disconnect
  om**. That asks "Disconnect om?" and then revokes om's credential.

### A webhook's Ring/Log switch (added 2026-11-28)

The behaviour is in the channel settings list above (`68b52c02`, `9547c3aa`).
The settings fixtures' seeded webhooks (`wh-1` Sentry, `wh-2` CPI print bot)
carry no `alertFeedId`, and the fixture session has no `alerts`, so the bare
page shows no ALERT FEED chip and no switch. The kept init script
`run-artifacts/vomc-tools/init/webhook-feeds.js` reaches it. Loaded after the
shim, it:

- wraps the fixture's own `window.fetch` assignment with a getter and setter;
- binds `wh-1` to a Ring feed and `wh-2` to a Log feed in the webhook list;
- answers `/alerts/rooms/<room>/feeds` with both feeds, owned by `u-self`;
- gives the captured session an `alerts` stub with a recording `patch`,
  `effectiveRoomActionsFor` with manage-room, and a toast recorder.

Open `settings-fixture.html?host=channel&page=webhooks&perms=owner` with
`--init-script shim.js --init-script webhook-feeds.js`. The step block is
`d1128-webhook-ring-log` in `steps-delta-1128.txt`.

Driven 2026-11-28 on both hosts:

- Each route line reads "Alert feed" and the switch: **Switch to Log** on the
  Ring feed, **Switch to Ring...** on the Log feed. Each switch is centred on
  its chip's line, and both action groups read **Copy URL** / **Details**
  only. The chip text is just "Alert feed" because each feed is named like
  its webhook.
- **Switch to Log** patches `{"class":"diagnostic"}` and toasts "Sentry now
  logs: it posts cards and pages nobody". Both rows then read **Switch to
  Ring...** with no reload.
- **Switch to Ring...** opens the dialog: "Ring pages every member of bitcoin
  each time it fires. Log only posts cards. Switching clears the feed's noisy
  and ignored flags.", **Cancel** and **Switch to Ring** (no **Notes** box
  since `6945438c`). Submitting patches
  `{"class":"alarm","actionLine":"investigate"}`, closes the dialog and toasts "Sentry now rings bitcoin when it
  fires".

Still pending: the switch hidden from a non-owner without manage-room, **Switch
to Ring...** hidden without the alarm gate, the inline dialog error, and the
in-flight GET guard. A refused **Switch to Log** leaves the switch as it was and
toasts "Couldn't switch Sentry to Log. You don't have permission to change this
feed here." (403) or "… The feed changed at the same time. Try again." (409),
driven 2026-12-17 on both hosts (`n1217-ring-refused`).

### Appearance switches, Profiles and Privacy handles (added 2026-10-31)

- **Appearance** (`settings-fixture.html?host=user&page=appearance`) carries
  three switches above the radiogroups: **Show link previews** (on by default;
  clicking it writes `localStorage["om.chat.linkPreviews"]="false"`, clicking
  again `"true"`; `UserSettings.tsx:1990`, `lib/prefs.ts`), **Underline links**
  and **High contrast mode**. Since `c808d7ec` there is a fourth, **Show
  wearables**, and from 1 to 26 December two more, **Holiday decorations** and
  **Let it snow** (see "Avatar wearables, holiday decorations and snow"). The radiogroups read **Theme** (Dark theme /
  Light theme / Sync with OS theme), **Palette** (five), **Chat layout**
  (Bubbles / Streamlined / Custom; the fixture starts on Custom), **Server
  channel layout** and **Direct message layout** (Bubbles / Streamlined) and
  **Message display** (Cozy / Compact). The layout radios carry no
  `aria-label`; read their `label` text. Remove the key afterwards.
- **Profiles** (`?page=profiles`): heading **Profiles**, the display-name field
  (`justintg`), a custom-status field (`long $BTC`) with **Clear custom status
  after**, **Tell people who you are**, **Change avatar**, and the presence
  choices **Online** / **Idle** / **Do not disturb** (`UserSettings.tsx:1134-1136`).
  The presence radios have no accessible name, and clicking **Idle** changed
  nothing in the fixture (no setter is stubbed). The hint under the avatar
  reads "Click the avatar to change it, then drag to choose which part shows.
  Max 2MB." Feed the hidden `input[type=file][accept="image/*"]` with
  `agent-browser upload` and a `dialog` **Position your avatar** opens
  (`settings/AvatarCropDialog.tsx`) with a `slider` **Avatar position**
  ("Whole picture shown" for a square picture), **Cancel** and **Save**.
  **Cancel** closes it and uploads nothing (driven 2026-11-06 on both hosts).
- **No To-dos page.** `83b02ee4` removed it with `om.chat.todoVisibility`. An
  unknown id falls back to My Account (`UserSettings.tsx:269-278` keeps only
  ids in `USER_NAV`), so `settings-fixture.html?host=user&page=todos` opens
  **My Account** with no radiogroup (driven 2026-11-15 on both hosts).
- **Privacy**: `settings-fixture.html?host=user&page=privacy` renders a blank
  page (no nav, no body) on this lane; use the shell route
  `shell-fixture.html?view=settings&settingsPage=privacy&alerts=quiet`, which
  shows heading **Privacy** and the switch **Private account**. The
  who-can-message choices Everyone / People you follow / No one
  (`UserSettings.tsx:884-898`) are a select, not radios.

Driven 2026-10-31 on `/rooms/` (18135) at `936f5b64`.

**What the layout choice does to a conversation (2026-12-17, both hosts,
`n1217-layout-tape`).** The open channel repaints at once: **Bubbles** turns its
message rows into bubbles and **Streamlined** turns them back. Under **Custom**
the server layout moves a channel and the direct-message layout does not.

### Avatar wearables, holiday decorations and snow (added 2026-12-23)

Settings → **Appearance** has two newer groups (`b1e23c73`, `0c371d86`, `c808d7ec`).

**Wearable** is there all year (`settings/UserSettings.tsx:1529`,
`lib/wearables.ts`). Its two button groups are **Wearable** (None, Cool shades,
Crown, Headphones, Beanie, Halo, Cat ears, Wizard hat, Top hat) and **Seasonal
wearable** (Santa hat, Reindeer antlers, Elf hat, Snow beanie, Party hat).

- A press marks the tile at once, disables all 14 while it saves, and calls
  `updateWearable(slug)`. A refused save puts the old pick back.
- The save is `POST /users/profile {"wearable":"crown"}` (`lib/session.ts:23751`).
  A refusal toasts "Wearable not saved: …" and changes no face.
- Every face carries its profile's pick as `[data-avatar-face][data-wearable]`,
  and CSS draws it. In an overlapping stack or a group collage only the first
  face is dressed (`lib/wearables.css:89-99`; read on `/rooms/`, 2026-12-24).
  **None** (`none`) is a pick of its own: from 1 to 26 December a
  face that never picked wears the Santa hat. Any pick replaces it, **None**
  included.
- **Show wearables** is the viewer's own switch (`om.chat.showWearables`). Off
  sets `data-wearables-off` on the root and clears every face except the
  picker's own tiles, which stay dressed on purpose.
- The pick is kept on disk with the name and avatar (`66ad22f7`,
  `lib/resolved-identity-cache.ts`), so a reload can paint it before the refetch.
  A value that is not a short slug is stored as no pick.

**Season** is there only from 1 to 26 December, by the viewer's local date
(`lib/festive-season.ts`): **Holiday decorations** and **Let it snow**.

- **Holiday decorations** puts a hat on the rail's om mark and the sign-in
  mascot (`components/Login.tsx`, mounted on `/rooms/`), and turns on the Christmas reaction scene
  ([polls-and-reactions.md](polls-and-reactions.md)). It does not control the
  hats on faces; those follow **Show wearables**.
- **Let it snow** draws 32 flakes over the app, 16 at 390 px. The layer takes no
  pointer events. Reduced motion hides it.
- Turning **Holiday decorations** off locks **Let it snow**, which then reads off
  but keeps its own choice for later.

**Outside 1 to 26 December, pin the date first, or every seasonal recipe here reads
as off.** This happened on 27 December 2026: the hats, snow, **Season** group and
Christmas scene all went, by design. Load the page with the `Date` shift in
[chat-wrapped.md](chat-wrapped.md) set to 24 December; the step runner does it with
`INIT in-season` (`run-artifacts/vomc-tools/init/in-season.js`).

**The fixtures paint none of this until you ask**, because they never call
`initChatAppearance()`. From a shell page with the mount helper:

```js
document.documentElement.classList.remove("reduced-motion");       // both fixtures force it
(await __imp("components/settings/appearance.ts")).initChatAppearance();
// root: data-festive, data-festive-snow, data-wearables-season
// .festive-snow: 32 <i>, display block, pointer-events none, z-index 69
// faces: getComputedStyle(face, "::after").backgroundImage starts with url(
```

Find the switches by name: `[role=switch][aria-label="Let it snow"]`. Find a tile
by its `.wearable-tile-name` text; the button's accessible name also carries the
face's initial, so an exact match on "Crown" misses. Stub the save with
`__om.updateWearable = async (id) => …`. To dress other people, assign
`__om.profileFor` to return `{…, wearable: "crown"}` and repaint: `crown` draws,
`none` is bare, and no pick wears Santa. For a date outside the season use the
`Date` shift in [chat-wrapped.md](chat-wrapped.md): on 27 December the **Season**
group is gone and **Wearable** stays.

Added 2026-12-24, both hosts:

- **First and last days** (`n1224-festive-edges`): 30 November and 27 December
  have no decorations and no **Season** group; 1 and 26 December have both. By
  source, a tab left open over midnight does not change by itself.
- **The snow pauses in a hidden tab** (`n1224-snow-hidden-pause`):
  `.festive-snow` gains `data-paused` and the flakes stop, then run again.
- **A pick from disk** (`n1224-wearable-from-disk`): a crown written by the real
  cache survives a page load, and the real restore paints it. The fixture never
  boots a session, so the restore was called by hand.

### Notification volume (added 2026-10-30)

`3306463a` adds a per-device **Notification volume** to Settings →
Notifications, in a **Sound** group between push enrollment and the tones
(`NotificationSettings.tsx:193`, `NotificationVolume.tsx`). It is a range
`#om-notification-volume`, 0-100 in steps of 1, default 100, with a `NN%`
readout. It is stored on this device only under
`om.chat.notificationVolume` (`lib/notification-volume.ts:22`). `7a1b8a10`
gives every `.slider` a visible track and a fill, set through
`--slider-pct`; the Audio page's **Call volume** carries it too.

Drive it on `settings-fixture.html?host=user&page=notifications`; the shell
fixture's Notifications page crashes (Gotchas). Focus `#om-notification-volume`
and press ArrowLeft five times. The value and readout go to 95 / `95%`,
`--slider-pct` to `95%`, and `localStorage["om.chat.notificationVolume"]` to
`"95"`. Reload and all three still read 95. Remove the key afterwards; it is
sticky. The audio preview is proved only through an `Audio` recorder; see
Tone previews below. Driven 2026-10-30 at `47cb13bf` on `/rooms/` (frames 20-21). The same
page on `/chat/` (`/chat/tools/visual/settings-fixture.html?host=user&page=notifications`)
renders without a crash; a click on the track set 50, ArrowLeft set 49, and
`om.chat.notificationVolume` kept `"49"` across a reload (scheduled
maintenance, 2026-10-30).

### Push enrollment (added 2026-11-02)

`settings-fixture.html?host=user&page=notifications` renders
`PushEnrollmentSection` (`settings/NotificationSettings.tsx`) under the volume
slider with a button named **Enable notifications** (it reads **Re-enroll push
on this device** once permission is granted). The button mounts on the lane
(driven 2026-11-02 on `/rooms/`), but the browser permission prompt and the
enrollment itself need a real daemon and a non-headless browser, so pressing it
proves nothing here.

### The push worker and the install manifest on `/chat/` (added 2026-12-21)

The hosted app's service worker (`apps/cloud/src/sw.ts`) only adds event
listeners at its top level. On a `/chat/` fixture page, `self` is `window`, so
`await __imp("app:sw.ts")` (`INIT shim,mount-helper`) registers the real
`push` and `notificationclick` handlers on the page. Stub `window.registration`
(`scope`, `showNotification`) and `window.clients` (`matchAll`, `openWindow`),
then dispatch `new Event("push")` with `data.json()` and `waitUntil`.
Driven on `/chat/` (`n1221-sw-push-dedupe`, `n1221-sw-tap`):

- With a visible tab open, `mention` and `dm` pushes show nothing, while
  `reply` and `alert` each show a notification tagged with the payload's
  `collapseKey` (`room:ops`).
- `renderPushNotification` sets `renotify` and carries `seq`.
  `parsePushPayload` refuses a `v:2` payload (`null`).
- A tap with an open tab focuses it once and posts `om-chat:navigate` with the
  hash `#/room/ops/msg/5`, whose path matches `deepLinkPath`. With no tab, it
  opens one window at `clickTargetUrl`.

The page half is not provable on the dev lane. `registerServiceWorker` returns
early unless `import.meta.env.PROD` (`apps/cloud/src/lib/pwa.ts`), so the page's
`om-chat:navigate` listener, a real registration and a real push service need a
served build.

The install manifest (`n1221-pwa-manifest`): `/chat/manifest.webmanifest`
reads `display: standalone`, `scope` and `start_url` `./`, and four icons, all
of which load. The source has no `beforeinstallprompt` handler, so there is no
in-app install control. The prompt belongs to the browser.

On the dev server, `apps/cloud/index.html`'s `%BASE_URL%` links come out
doubled (`/chat/chat/manifest.webmanifest`, the icons too), and that URL serves
the app's HTML. A built `index.html` from the same source reads
`/chat/manifest.webmanifest`, so this is a dev-server quirk, not a product
gap. Read the manifest by its own URL, not through the dev page's link.

### Motion and feedback sounds (added 2026-11-02)

`settings-fixture.html?host=user&page=accessibility` has a **Motion and
feedback** card (`settings/UserSettings.tsx:2077-2102`) with four switches:
**Enable reduced motion**, **Resolve sound**, **GOAT ceremony sound** and
**GOAT bleat**. On a fresh lane the three sound switches read
`aria-checked="true"` and reduced motion reads `false`. `find role switch click
--name "Resolve sound"` turns it off and writes `om.chat.resolveSound=false`
to `localStorage` (`lib/prefs.ts:563`); assert the key, not only the switch.
**GOAT ceremony sound** and **GOAT bleat** write `om.chat.goatSoundEnabled`
and `om.chat.goatBleatEnabled` the same way (`lib/goat-ceremony.ts:9-10`).
Switching them shows the save receipt **Saved · just now**
(`span.ui-save-receipt[role=status][data-save-flash]`, `shared/ui/SaveReceipt.tsx:16`),
and all three stay off after a reload (2026-11-08, both hosts). The chime
itself (`lib/resolve-chime.ts`) plays on a topic resolve and is not
observable in a headless lane.

### Audio processing (added 2026-11-02)

`settings-fixture.html?host=user&page=audio` renders three processing switches
(`settings/AudioSettings.tsx:333-347`): **Noise suppression**, **Echo
cancellation** and **Automatic input gain**, all `aria-checked="true"` on the
lane. The microphone and device pickers on the same page need a real input
device, so only the switch states are provable here.

Since `0423aaa8` the page no longer asks for the microphone when it opens: it
lists what the browser shows unasked (`AudioSettings.tsx:112-137`), under the
headings **Devices**, **Output** and **Microphone processing**. A **Test
microphone** button (`:264`) starts the only prompt; while a test runs it reads
**Stop test** and a `role="meter"` named **Microphone level** (`:271`) appears,
and a refused prompt reads "Microphone access wasn't granted. Allow it in your
browser, then test again." Driven 2026-11-13 on both hosts: **Test
microphone** present and no meter on open. Pressing it calls `getUserMedia`,
which a headless lane cannot answer, so the test itself stays source only.

### Settings search with no match (added 2026-11-02)

Type into **Search settings** (`input[aria-label="Search settings"]`) a string
nothing matches, such as `zzqqx`: the nav empties and reads **No setting
matches “zzqqx”.** with curly quotes (`settings/SettingsShell.tsx:283`).

The **Discard unsaved changes?** alertdialog (`SettingsShell.tsx:435`) is
reached on `page=profiles` (plural; `page=profile` has no editable input).
Type into the textbox **Display name** (`#om-display-name`,
`settings/UserSettings.tsx:1000`); a **Reset** button appears. Press Escape:
the alertdialog reads "Your unsaved changes will be lost." with **Keep
editing** and **Discard changes**. **Keep editing** closes it and keeps the
typed value (2026-11-08, both hosts). Choosing another page in the nav asks the
same question and stays put until you answer; **Discard changes** then goes to
that page and drops the edit (`n1217-nav-discard`, 2026-12-17, both hosts).

```bash
agent-browser open "$(control-om-chat url 'tools/visual/settings-fixture.html?host=user&page=profiles')"
agent-browser fill '#om-display-name' 'Nightly Probe'
agent-browser press Escape
agent-browser find role button click --name "Keep editing"
```

### Chat background and the live preview (added 2026-11-05)

User path: **Settings** → **Appearance** → **CHAT BACKGROUND** (a `region`
with `data-settings-group="chat-background"`, between Accent and Advanced;
`ChatBackgroundSettings.tsx`, mounted at `UserSettings.tsx:1518`). Click
**Upload picture**, pick a PNG, JPEG or WebP, then choose **Chat only** or
**Whole window** and set **Dim**. **Remove** clears it.

Handles, as driven on 2026-11-06 at `ea399e62` on `/rooms/`. The position
picker and **Zoom in** were also driven on `/chat/`:

- The group opens with the hint "Only you see it. It follows your account to
  your other devices."
- Empty: the drop zone reads **No picture yet** and "PNG, JPEG or WebP, up to
  5 MB. You can also drop a picture here.", with `button` **Upload picture**.
  The `radiogroup` **Cover** (`radio` **Chat only**, checked, and **Whole
  window**) is disabled (`aria-disabled="true"`), and so is the **Dim** range
  `#om-chat-background-dim`, which already shows 90 %. There is no **Remove**.
- Set: a live preview (`settings/ChatBackgroundPreview.tsx`) replaces the old
  preview `img`. It draws a stage card with a fake sidebar (**CHANNELS**,
  `# general`, `# design`, `# markets`), sample lines ("Avery Lane Notes are
  up", "Looks good, ship it") and a **Message #general** box over the picture.
  - A `slider` with `aria-roledescription="position picker"`, named
    **Background position in the chat**, or **Background position in the whole
    window** under **Whole window**. Its `aria-valuetext` starts at "50% from
    top". After two **Zoom in** clicks, ArrowUp twice and ArrowLeft once read
    "40% from top, 45% from left".
  - A `group` **Zoom** with **Zoom out**, **Zoom in**, a readout and **Reset**.
    The readout reads **Fit**, **Fill** or a percentage. A square picture
    starts on **Fill** with **Reset** disabled. One **Zoom in** gives 120 %,
    two give 140 %, and **Reset** returns to **Fill**.
  - The hint reads "Drag to move, pinch to zoom". Source also has "Zoom in to
    move the picture" for when there is nothing to move; that one was not seen
    live.
  - **Replace picture**, **Remove**, **Cover** and **Dim**. Dim runs 0–100 %
    in steps of 5. Below 50 % it adds the note "Text may be hard to read."
- The hidden file input is `input[aria-label="Choose a chat background
  picture"]`; feed it with `agent-browser upload '<that selector>' <file>`.
- The pref is `localStorage["om.chat.chatBackground"]`, shaped
  `{"default":{"url","key","dim"}}`, plus `"cover":"window"` only in window
  mode. Zooming adds `zoom` and `aspect`, and moving adds `position:{x,y}`
  (`lib/chat-background.ts`). **Reset** drops all three. A seed with only
  `url`, `key` and `dim` still parses. **Remove** deletes the key, shows the
  receipt **Chat background removed** and returns to **No picture yet**.
- Painting is CSS on `<html>`: `data-chat-background=""`, `--chat-bg-image`,
  `--chat-bg-dim`, and `data-chat-background-cover="window"` in window mode
  (`lib/chat-background.ts:350`). **Chat only** paints the conversation
  column: since `f8a1e04b`, `[data-chat-backdrop]` sits on
  `ChatBackdropColumn.tsx`, which holds both the `role=log` tape and the
  composer, so the picture runs behind the composer too (one wrapper on room,
  DM and topic, driven 2026-11-13). **Whole window** paints
  `.app-shell` once and turns the five `[data-chat-backdrop-plane]` panels
  translucent.

Upload refusals, driven on both fixtures: a `.gif` toasts "GIFs can't be a
chat background. Pick a PNG, JPEG or WebP picture."; a non-image renamed
`.png` toasts "That file couldn't be read as a picture. Pick a PNG, JPEG or
WebP image."; a real PNG reaches the upload and toasts "The picture could not
be uploaded." because the fixtures' session has no `chatBackgroundHost`. A
successful upload (`POST /users/chat-background`, `attachments-seam.ts:942`)
needs a live host and is **live verification pending**.

To drive the set states with no upload, seed the pref with a loopback URL
(only `https:` or `http:` on `localhost`/`127.0.0.1` paints):

```bash
agent-browser eval "localStorage.setItem('om.chat.chatBackground', JSON.stringify({default:{url:'$(control-om-chat url icons/icon-512.png)',key:null,dim:0.7}}))"
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=settings&settingsPage=appearance&alerts=quiet')"
agent-browser find role radio click --name "Whole window"   # applies; html gets data-chat-background-cover="window"
agent-browser press Escape                                 # .app-shell background-image is the url
```

The **LIVE PREVIEW** (`[aria-label="Message appearance preview"]`, tablist
**Preview conversation**) reads **# sample-channel** with Avery Lane, Helper
Agent (with the **AGENT** chip) and You on the **Server** tab, and **Avery
Lane** with "The new layout is ready on example.com" and an **Example Domain**
card on **Direct message**. It never reads "Jiin", "# design" or
`openmarket.xyz` (`UserSettings.tsx:1634`).

### Server mutes and the Mute Members grant (added 2026-11-09)

`591b1e11` added a mute that holds a member in every channel and in Projects.
Two surfaces come from it, and both are gated on the store's
`permissionsVersion` being at least 7 (`lib/room-actions.ts:77-81`):

- **Moderation** gains an `h2` **Server mutes** (`ModerationPage.tsx:399`) for
  whoever holds `mute-members`. Empty, it reads "No one is muted across this
  server." Each row carries `data-server-mute=<userId>` and "Whole server ·
  {time} remaining", with a **Remove** button for whoever may unmute. A holder
  of `mute-members` with no channel rights still gets the page, without
  **Member actions**, **Active timed mutes** and **Channel bans**.
- **Roles** gains a **Mute Members** row with the hint "Mute a member in every
  channel and in Projects until a set time" (`lib/space-actions.ts:102`), hidden
  below version 7 (`RolesEditor.tsx:480`).

No fixture stubs the version or the grant, so add to the init script from
[README.md](README.md) / Stub the people directory first:
`spacePermissionsVersion: () => 7` and `spaceActionAllowed: () => true`. On
`settings-fixture.html?host=server&page=moderation&perms=owner` the headings
read **Moderation**, **Member actions**, **Server mutes**, **Active timed mutes**
and **Channel bans**, with the empty line above (driven 2026-11-09 on `/rooms/`).
On `settings-fixture.html?host=server&page=roles&perms=owner` open **Permissions**
and find **Mute Members** with its hint (driven 2026-11-09 on both hosts). With
the version stub the tab lists 26 rows, Manage Server through Administrator
(27 on `/rooms/` since `b34c9e8e`, whose settings fixture defaults to
`permsVersion=8`: **Manage Emojis** sits second; `&permsVersion=7` drops it,
driven 2026-12-02; the `/chat/` settings fixture lists 24 and no **Manage
Emojis**),
and no **Nudge People**: `6aeb4bbc` dropped that row, because nothing in the app
sends the channel `!nudge` page any more. A role that already holds `nudge`
keeps it, since the editor saves the whole grant list (driven 2026-11-15 on
both hosts). The
member-row flyout is out of reach: `session.userMenu` is `null` and `openUserMenu`
is unstubbed on both shell fixtures, so **Mute in server**, **Remove server mute**
and the row **Remove** are still `live verification pending`.

On `/chat/`, `settings-fixture.html?host=server&page=moderation` renders blank
because the cloud settings fixture has no `spaceModerationState`. The root
fixture spells it out (`tools/visual/settings-fixture.tsx:641`); on `/chat/` it
answers `INERT`, and the page throws "session.spaceModerationState(...).then is
not a function". Add one more init script after the people stub:

```bash
cat > "$SCRATCH/chat-moderation-stub.js" <<'JS'
(() => {
  Object.defineProperty(Object.prototype, "spaceModerationState", {
    value: async () => ({ rooms: [], moreChannels: false }),
    configurable: true, writable: true, enumerable: false });
})();
JS
```

With it, the `/chat/` page shows **Moderation**, **Member actions**, **Active
timed mutes** and **Channel bans** with no console error (driven 2026-11-10).

### Sealed Messages sections (added 2026-11-14)

Since `f0c5d67a` the page is built from sections that follow
`fetchSecretsStatus()` (`settings/SecretsPage.tsx`; nav entry
`UserSettings.tsx:153`). The data comes from a module adapter, not the session:
`src/lib/secrets.ts` fetches `daemonUrl("/secrets/<path>")` and unwraps
`{ok:true,data}`, and any network failure becomes "unavailable"
(`src/lib/secrets.ts:108-151`). The cloud adapter `apps/cloud/src/lib/secrets.ts`
always throws, so `/chat/` only ever shows **Sealed messages are managed by the
OM app on the device that holds your keys. Open OM Chat there to view or save
your recovery code.** The fixtures have no daemon, so `/rooms/` shows the same
text until a fetch stub answers.

On a real daemon with a guest account (2026-12-28, `n1228r-sealed-real`, the lane in
README.md / "Drive the fixtures on a real, isolated daemon"), `/rooms/` reads "Sealed
messages aren't set up yet", "They're set up the first time you send or open one on this
Mac.", and under RECOVERY CODE "Can't check your recovery code right now (couldn't reach
the server). This isn't a sign it's missing; try again in a moment."

The `Object.prototype` seam cannot reach a module adapter, and the fixture
assigns `window.fetch` itself, so the stub wraps the assignment with a
getter/setter. It picks a status from `?secretsSeed=`:

```bash
cat > "$SCRATCH/fixture-secrets-stub.js" <<'JS'
(() => {
  const seed = new URLSearchParams(location.search).get("secretsSeed") || "ready";
  const devices = [
    { deviceId: "d1", label: "MacBook Air", linkedAt: "2026-11-01T09:00:00Z", linkedBy: null },
    { deviceId: "d2", label: "Mac mini", linkedAt: "2026-11-05T09:00:00Z", linkedBy: "d1" },
  ];
  const alarms = [
    { userId: "u-dax", previousIdentityPub: "aa", newIdentityPub: "bb", kind: "verified-reset", raisedAt: "2026-11-10T00:00:00Z" },
    { userId: "u-mira", previousIdentityPub: "cc", newIdentityPub: "dd", kind: "support-reset", raisedAt: "2026-11-11T00:00:00Z" },
  ];
  const presence = { platform: "darwin", enforced: true };   // leave out for "computer" instead of "Mac"
  const base = { userId: "u-self", readiness: "ready", hasRecoveryBlob: true, recoveryVerified: true, devices, alarms, thisDeviceId: "d1", presence };
  const status = {
    ready: base,
    unverified: { ...base, recoveryVerified: false, alarms: [] },
    nocode: { ...base, hasRecoveryBlob: false, alarms: [] },
    badlist: { ...base, devices: undefined, devicesUnverified: true, alarms: [] },
    restore: { userId: "u-self", readiness: "needs-restore", hasRecoveryBlob: true, alarms: [], presence },
    fresh: { userId: "u-self", readiness: "needs-restore", hasRecoveryBlob: false, alarms: [], presence },
  }[seed] || base;
  const code = "otter-maple-cinder-velvet-harbor-quill";
  const routes = {
    status: () => status,
    devices: () => ({ devices }),
    "link/start": () => ({ code: "amber-river-stone-lamp", pairingId: "p1", expiresAt: new Date(Date.now() + 300000).toISOString() }),
    "link/pending": () => ({ state: "request", label: "Pixel 9", deviceId: "d3" }),
    "link/approve": () => ({ approved: true }),
    "link/join": () => ({ joined: true }),
    "link/finish": () => ({ state: "pending" }),
    reset: () => ({ code, signedOutOthers: false }),
    "recovery/mint": () => ({ code, rotated: true }),
    "alarms/ack": () => ({ acknowledged: true }),
  };
  const calls = (window.__secretsCalls = []);
  const wrap = (f) => (i, o) => {
    const m = String(typeof i === "string" ? i : (i && (i.url || i.href)) || "").match(/\/secrets\/([^?]+)/);
    if (!m || !routes[m[1]]) return f(i, o);
    calls.push(m[1]);
    return Promise.resolve(new Response(JSON.stringify({ ok: true, data: routes[m[1]]() }),
      { status: 200, headers: { "content-type": "application/json" } }));
  };
  let inner = window.fetch.bind(window);
  Object.defineProperty(window, "fetch", { configurable: true, get: () => wrap(inner), set: (v) => { inner = v; } });
})();
JS
cat "$SCRATCH/fixture-people-stub.js" "$SCRATCH/fixture-secrets-stub.js" > "$SCRATCH/init-secrets.js"
agent-browser --init-script "$SCRATCH/init-secrets.js" open about:blank
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=settings&alerts=quiet&settingsPage=secrets&secretsSeed=ready')"
```

Driven 2026-11-14 on `/rooms/` (18173). `0751f97f` reworded the **Add a
device**, `restore` and `fresh` bullets; their current text is in the block
after this list:

- **`ready`.** h1 **Sealed Messages**, then h2 **Recovery Code** ("A recovery
  code is saved for this account.", a code textbox and **Create a new code**,
  disabled until it holds text), **Trusted Devices** (two `[data-sealed-device]`
  rows, "Linked Nov 1, 2026", and **Add a device**), **Lost a Device** and
  **Changed Identities** (`[data-identity-alarm="u-dax"]` "dax reset their
  sealed keys on Nov 10, 2026 · confirm to keep sending"; `u-mira`'s
  support-reset row is the loud yellow one, each with **Accept new key**).
- **Add a device.** Shows `[data-link-code]` **amber-river-stone-lamp** (until
  `0751f97f` with "Expires in"). The section polls `link/pending`
  (`SealedDevicesSection.tsx:71-94`); a few seconds later `[data-link-request]`
  shows the request (until `0751f97f` it read **Give "Pixel 9" your sealed
  keys?**) with **Approve** and **Cancel**. **Approve** posts `link/approve` and
  re-reads `status`. Its success toast does not render: the shell fixture's
  `toast` is a no-op.
- **Lost a Device.** **Reset sealed keys** stays disabled after the textbox
  **Recovery code for reset** is filled, and enables once the checkbox **Other
  devices lose access and every other login is signed out** is ticked. Pressing
  it replaces the page with one RECOVERY CODE card: "Write this down somewhere
  safe. It won't be shown again. Your previous code no longer works. Sign out
  your other sessions from your account page.", the code, **Copy** and **I saved
  it**. **I saved it** brings the four sections back.
- **`unverified`.** Recovery Code adds "Re-enter your recovery code once so a
  stolen login can't swap your keys" with **Verify**.
- **`nocode`.** "Recovery code not saved. …" with **Create my recovery code**;
  no Lost a Device section (it needs a saved code).
- **`badlist`.** Trusted Devices reads "This device list failed its check, so it
  isn't shown."
- **`restore`.** Until `0751f97f`: h2 **Link This Device** ("On a trusted
  device, open Sealed Messages and press Add a device.", **Link**) and
  **Restore This Device** (**Restore**).
- **`fresh`.** **Link This Device** (now **Link This Mac**) and **Start Fresh**: the explainer, the
  checkbox **I understand old sealed messages are lost for good** and **Start
  fresh**.

**Changed by `0751f97f` (driven 2026-11-21 at `84e88e56`, `/rooms/` 18193).**
The page now says what this device is, and the 2026-11-14 wording above has
moved in four places. The stub above carries the three additions the new page
reads (`thisDeviceId`, `presence` and the `link/join` and `link/finish`
routes).

- **A status box opens the page** (`[data-device-status]`, `role="status"`,
  `settings/SecretsPage.tsx:379-410`). The noun is **Mac** when
  `status.presence.platform` is `darwin`, and **computer** otherwise.
  - `ready`: `linked`, "This Mac is linked" and "It holds your sealed keys: it
    can open and send sealed messages, and approve your other devices."
  - `restore` and `fresh`: `unlinked`, "This Mac isn't linked yet" and "Sealed
    messages to you show as locked here until this Mac gets your keys from a
    device that already has them."
  - While a link waits: `waiting`, "Waiting for approval" and "Your request
    reached the other device. This page updates as soon as it's approved."
- **`restore`** now reads h2 **Link This Mac** (`LinkThisDevice.tsx:108`; "Link
  This computer" without `presence`) over a three-step list: "On a device that
  already opens sealed messages (your other computer or your phone), open
  Sealed Messages and press Add a device.", "Type the 4 words it shows below."
  and "Press Approve on that device." Then the label **4-word code**, the
  textbox **Pairing code**, **Link** and "Spaces or dashes between the words
  both work." The second section is h2 **No Other Device With Your Keys?**
  (`SecretsPage.tsx:271`), where **Restore This Device** used to be.
- **Link checks the words first.** An empty box reads "Type the 4 words your
  other device shows" and `one two` reads "Type all 4 words · 2 of 4 so far",
  each as an alert, with no request sent. `amber river-stone lamp` posts
  `link/join`; the status box turns to `waiting`, the form is replaced by
  **Cancel** and "Waiting for the other device to approve", and the page polls
  `link/finish`.
- **`fresh`** reads **Link This Mac** and **Start Fresh**, under the same
  status box.
- **`ready`, Trusted Devices.** The row for `thisDeviceId` carries a
  `[data-this-device]` chip, **This Mac** ("MacBook Air | This Mac | Linked
  Nov 1, 2026", `SealedDevicesSection.tsx:173`).
- **Add a device** now shows the code with **Copy**, "Waiting for the new
  device · expires in 4:59", and "On the new computer, open Settings → Sealed
  Messages and type these 4 words. On a phone, scan or type them in Link this
  phone. Or run `om secrets join amber-river-stone-lamp`", with **Cancel**.
  The request box reads **"Pixel 9" asked for your sealed keys. Approve only
  if that's your device.** with **Approve** and **Cancel**, and on a Mac adds
  "macOS will ask for your password or Touch ID. The prompt can open behind
  this window." (`SealedDevicesSection.tsx:219`, `:240`).
- **Copy and Approve (driven 2026-11-22 on `/rooms/`).** With a clipboard stub
  loaded before the secrets stub
  (`window.__clip=[];Object.defineProperty(navigator,"clipboard",{configurable:true,value:{writeText:async t=>{window.__clip.push(t)}}})`),
  **Copy** put `amber-river-stone-lamp` in `__clip`. The button gives no
  confirmation: it reads **Copy** until the request replaces it (sampled every 30 ms
  on 2026-12-24, `/rooms/`; `SealedDevicesSection.tsx:132-140`). About six seconds after
  **Add a device** the request box appeared; **Approve** added `link/approve`
  and then `status` to `window.__secretsCalls`, and both the request box and
  the code left the page. The clipboard-refused copy ("Couldn't copy · select
  the words above and copy them", `SealedDevicesSection.tsx:136-139`) and the
  request's **Cancel** were not driven.

Not driven on 2026-11-21: **Copy**, **Approve**, **Cancel** on a waiting link,
a `link/finish` that answers `linked`, and the code-expired and code-mismatch
notes.

On `/chat/` (18174) the same stub makes no `/secrets/*` call and the page shows
only the managed-by-the-OM-app text. Not driven: **Copy**, **Verify**, **Create a
new code**, **Accept new key**, **Link**/**Restore**/**Start fresh** submits, the
code-expired and code-mismatch notes, and a real daemon.

### Tone previews (added 2026-11-29)

`/rooms/` only. Load `run-artifacts/vomc-tools/init/tones-stub.js` before the
first navigation. It replaces `window.Audio` with a recorder
(`window.__audio.plays` holds `{id, len, volume}` per `play()`) and answers
`/api/rooms-tones` with no stored tones, so the rows render. Open
`settings-fixture.html?host=user&page=notifications`. All three rows have a
button named **Preview**, so click
`[data-tone-row="<slot>"] .tone-buttons button:nth-child(2)`. Set the volume
through `localStorage["om.chat.notificationVolume"]` and clear
`__audio.plays` before each step. The block is `n1129-tones-preview` in
`steps-n1129.txt`.

Driven 2026-11-29 on `/rooms/`:

- The rows read `mention`, `notify` and `ring`, each **Default tri-tone**.
- With no volume key, previewing mention and ring plays twice, volumes
  `[1,1]`, on two different elements.
- At `"50"`, previewing notify plays at `0.25`: the gain is the percent
  squared.
- At `"0"`, previewing mention plays nothing.

**Reset** on a tone you imported asks "Remove custom tone?" first
(`n1225-tone-reset`, 2026-12-25, both hosts, with the `deps` prop stubbed): the
row goes from "bell.wav (2 KB)" to **Default tri-tone** after one `clearTone`.

Remove the key afterwards. Not proved: real sound, **Import...**, and the
preview on the volume slider's pointer-up.

### Work Ledger secret and digest (added 2026-11-29)

`/rooms/` only. The settings fixture seeds the Work Ledger routes, so only the
shim is needed: `init/people.js` and `init/shim.js`, with `__om.toast`
replaced by a recorder. Open
`settings-fixture.html?host=server&page=work-ledger&perms=owner`. The block is
`n1129-admin-worklog`.

Driven 2026-11-29: `[data-worklog-secret-state]` reads "Set (stored as a
hash, never readable)" and `[data-worklog-rotate]` is present. Clicking it
shows the secret `glhook_3f9c1d77a4b2e05846bd1f0c9e73aa21` on the page and
toasts `success` "Hook secret minted. Copy it now; it is never shown again."
(frame `05-worklog-secret-rooms.png`). Clicking
`[data-worklog-save-schedule]` toasts `success` "Digest set for 18:00
Europe/Zurich". Not proved: `/chat/`, **Copy** of the secret, and a real
ledger backend.

### Integrations: Rotate key (added 2026-11-29)

`/rooms/` only. The fixture's `/api/apps` answer has no owned app, so add
`run-artifacts/vomc-tools/init/apps-owned.js` after the shim. It wraps the
fixture's `window.fetch` assignment and answers two routes: `GET /api/apps`
with an owned app `u-omagent` (`om-desk-agent`) holding one key `k_old`, and
`POST /api/apps/u-omagent/keys` with `{apiKey:{key:"omk_rotated_fixture",
keyId:"k_new"}}`, recording `rotate` in `window.__apps.calls`. Every other
request passes through, so the production-request Gotcha below still holds.
Open `settings-fixture.html?host=server&page=integrations&perms=owner` and
replace `__om.toast` with a recorder. The block is `n1129-admin-rotate-key`.

Driven 2026-11-29: `[data-app-keys="u-omagent"]` reads "1 active key" with
**Rotate key** and **Revoke k_old**. Pressing **Rotate key** (`--exact`)
records `["rotate"]`, shows `omk_rotated_fixture` on the page, and toasts
`success` "Key rotated. The old key stops working immediately." (frame
`06-key-rotated-rooms.png`). Not proved: `/chat/`, **Revoke**, and a real
key service.

### Drag to reorder roles (added 2026-11-29)

`/rooms/` only. Open `settings-fixture.html?host=server&page=roles&perms=owner`
with the shim. Stub `__om.updateRole = async (s, id, patch) => { calls.push([id, patch.position]); return true }`
and replace `__om.toast` with a recorder. Drive the drag with synthetic
`DragEvent`s that share one `DataTransfer`, and wait about 400 ms between
events: `dragstart` on `[data-role-row="r-observer"]`, `dragover` on
`[data-role-row="r-analyst"]` at its top edge plus 2 px, then `drop` there and
`dragend` on the source. The block is `n1129-roles-drag-reorder`.

Driven 2026-11-29: `r-lead`, `r-analyst` and `r-observer` carry
`draggable="true"` and the `@everyone` row `draggable="false"`. During the
dragover the target's class reads `roles-rail-row drop-above`. The drop calls
`updateRole` twice, `[["r-observer",2],["r-analyst",1]]`, with no toast. The
fixture's `getVersion` and `subscribe` do not repaint, so assert the calls,
not the rail order. Driven again 2026-11-30 on `/chat/` with the same draggable
flags, `drop-above` class and calls. The refusal toast is proved by
`n1211-roles-delegate-bound` in the next section. Not proved: a real pointer
drag and `drop-below`.

### Who may create, move and delete roles (added 2026-12-11)

Both hosts. The settings fixtures seed the viewer as an owner, so a delegate
has to be staged. `init/roles-delegate.js` in the kept step runner hooks the
session-capture shim's `window.__om` assignment and patches the fixture
session BEFORE the first render, keyed on a `rp=` query parameter. Patching
after load does not work: the settings fixture never repaints on a session
change.

| `rp=` | Viewer holds | `editorReachFor` | `assignableSpaceRoleIds` |
|---|---|---|---|
| `none` | no role (Manage Roles through `@everyone` alone) | `manage-server-roles` | none |
| `floor` | `r-observer`, moved to position 0 | `manage-server-roles` | none |
| `admin` | `r-analyst` (position 2) | `administrator`, `manage-server-roles` | `r-observer` |
| `delegate` | `r-analyst` (position 2) | `manage-server-roles` | `r-observer` |

Every case also sets `effectiveSpaceActionsFor` to `manage-server-roles`.
Open `settings-fixture.html?host=server&page=roles&perms=member&rp=<case>`
with `INIT shim,roles-delegate`. The blocks are `n1211-roles-create-gate`,
`n1211-roles-admin-holder` and `n1211-roles-delegate-bound` in
`steps-n1211.txt`.

Driven 2026-12-11 at `d1f4be88`, identical on both hosts:

| Case | Reading |
|---|---|
| `none` | `[data-create-role]` (**Create role**) is disabled, title "You need a role of your own to create roles below it". |
| `floor` | **Create role** is enabled, title "Create role". With `__om.createRole` stubbed, a click calls it once with `{name: "new role"}`. |
| `admin` | `r-lead`, `r-analyst` and `r-observer` are all `draggable="true"` and each has a **More options for …** button. `@everyone` has neither. Selecting `r-lead` shows no read-only line. Its menu reads **Move up** (disabled, top row), **Move down**, **Show separately**, **Delete Role** (disabled). `r-observer`'s **Delete Role** is enabled. Dragging `r-observer` onto `r-lead`'s top edge marks `drop-above` and calls `updateRole` three times, `[["r-observer",3],["r-lead",2],["r-analyst",1]]`, with no toast. |
| `delegate` | Only `r-observer` is draggable and has a **More** button. Selecting `r-lead` shows "This role is at or above your highest role, so you cannot edit it." The same drag calls nothing and toasts `["You can only reorder roles below your highest role.", "warn"]`. |

Frames: `roles-create-no-role`, `roles-create-floor`, `roles-admin-delete-bound`
and `roles-delegate-readonly`, per host, in the 2026-12-11 evidence revision.
Not proved: the store's own answer. Whether a real store accepts a create
from a position-0 delegate, or a move by an administrator holder, needs a
relay. The fixture proves what the editor offers and what it sends.

### Ticket labels on the Projects page (added 2026-12-16)

The **Projects** server page is listed when `session.todos.modeFor(spaceId)` is
not null (`settings/ServerSettings.tsx:232-239`). Define `todos` on
`Object.prototype` before load (the settings fixtures do not spell it), with
`readMode()` returning a promise and `labels()` returning `{labels,
canManage}`; the kept init is `projects-labels.js`. Route:
`settings-fixture.html?host=server&perms=owner&page=projects`.

- Both hosts (`n1216-projects-labels`): three label rows with ticket counts and
  **Rename**, **Merge**, **Delete**. **New label** with "Mobile-web" reads
  `"Mobile web" already has that name`, because case, spaces, dashes and
  underscores do not make a new name. Create, rename and **Label managers** call
  the store; **Merge** opens "Merge 'Billing'". With `canManage` false the rows
  have no buttons and there is no **New label**.
- `/rooms/` with `&emojis=1` (`n1216-projects-confirms`): **Delete** asks
  `Delete "Billing"?`, the switch asks before turning Projects off, and turning
  it on reads "Switch on Projects? … Tickets come back for everyone."

### A setting that fails to save (added 2026-12-16)

On `settings-fixture.html?host=user&page=notifications`, wrap `window.fetch` so
`PUT …/notification-settings` answers 500, flip **Direct messages** and press
**Save Changes**. Both hosts: the receipt turns into `role="alert"`
(`.ui-save-receipt.is-error`) reading "Notification settings were not saved".

### Upload a chat background (added 2026-12-16)

Mount `ChatBackgroundSettings` with a `chatBackgroundHost` (`attachments()`
giving `stage`, `upload`, `removeChatBackground`; `downscale`; `toast`). Both
hosts (`n1216-chat-bg-upload`): a picked PNG uploads as `chat-background`,
writes `om.chat.chatBackground`, sets `data-chat-background` on `<html>` and
toasts "Chat background updated". A second picture deletes the first object
after it is stored, but only a key shaped
`chat-backgrounds/<user>/<uuid>.png|jpeg|webp`. A failed upload keeps the old
picture and reads "The picture could not be uploaded." The real
`POST /users/chat-background` was not driven.

### Drag and save an avatar crop (added 2026-12-16)

Mount `settings/AvatarCropDialog.tsx` with a 400×200 half-red, half-blue PNG
(`n1216-avatar-crop-keys`, both hosts). **Avatar position** starts at "50% from
left"; Shift+ArrowRight twice reads 90%, **Home** returns to 50%, and dragging
the picture left ends at 100%. **Save** then hands over a 200×200 `avatar.png`
that is blue at its left edge; saved without moving, the left edge is red
(`/rooms/`). The
upload itself is the caller's and was not driven.

### The invite landing (added 2026-12-18)

`InviteLandingRoute` (`components/BootViews.tsx:165`) mounted with
`__mount` and a three-method session on both hosts
(`n1218a-invite-landing-accept`). A ready preview reads "You've been invited to
join Acme Desk", "42 members", **Accept Invite** and **No thanks**. A refused
join calls `joinWithCode("s1:abc123")` once, does not clear the route, and turns
the card into **Invite invalid**: "This invite may be expired, or you might not
have permission to join s1." with **Continue to OM Chat**. That line names the
code's space id, not the server name the card just showed
(`InviteLanding.tsx:42`, `:99`; reported as a product gap). With
`joinWithCode` answering `true`, a fresh card's **Accept Invite** calls it once,
then clears the route (`onClear`). That was re-proved 2026-12-20 on both hosts.
A refused card has no **Accept Invite** to press again, so mount a new card for
the accepted path. The real accept needs auth and a relay.

## Gotchas

- **The shell fixtures do not paint a seeded chat background at boot.** The
  apps call `initChatAppearance()` from `main.tsx`; neither shell fixture does,
  so a seeded `om.chat.chatBackground` leaves `<html>` bare and
  `[data-chat-backdrop]` at `background-image: none`. Change any control in
  **CHAT BACKGROUND** (Cover or Dim) and it applies to the live shell behind
  the dialog. The settings fixture shows the set controls from the seed but
  likewise paints only after a change.

- **Notifications crashes the shell fixture's whole User settings surface.**
  `ChannelStripRow` calls `alerts.stripEnabled()` (`NotificationSettings.tsx:607`),
  and neither fixture's plain-object `alertsStub` has it
  (`shell-fixture.tsx:1657`, `apps/cloud/tools/visual/shell-fixture.tsx:538`).
  `LazySurfaceGate` then swaps the entire dialog, nav included, for **User
  settings could not load** / **Try again**. Any further page click finds no
  button, and **Try again** returns to My Account. Reload before driving the
  next page. Server **Moderation** fails the same way, as **Server settings
  could not load**, because `session.spaceModerationState(...).then` hits
  `INERT`. Both crash on both hosts. The standalone `/chat/` settings fixture
  has the same `spaceModerationState` gap; see Server mute above for its init
  stub.
- **`settings-fixture.html` talks to production for some pages.** Its
  `socialConfig` points at `https://api.openmarket.xyz` with key `k-fixture`
  (`settings-fixture.tsx:572`). Notifications and Integrations there can send
  real requests. This pass opened Notifications there once per host and saw no
  such request in the network log. Prefer the shell fixture, and do not drive
  Integrations in `settings-fixture.html`.
- **On `/chat/`, `find role button --name "Members"` hits the dock's Members
  button**, which the open settings dialog covers. Click the nav entry inside
  the dialog instead:
  `[...document.querySelectorAll("[role=dialog] nav button")].find(b => b.textContent.trim() === "Members").click()`.

- **The accessible name carries the selected state**: the checked radio is
  `"Light theme (selected)"`, not `"Light theme"`. An `--exact` match on the
  bare label stops resolving the moment the control becomes selected — which is
  exactly when a naive assertion runs. Match the `[checked]` attribute from the
  snapshot instead, or allow the suffix. The suffix is not theme-only: it is
  the same shared swatch, so `"Graphite palette (selected)"` and
  `"Clay accent (selected)"` behave identically.
- **Bubbles / Streamlined appear three times** — once in Chat layout, once in
  Server channel layout, once in Direct message layout, with identical names.
  Scope to the enclosing `radiogroup` by its aria-label. Do **not** scope by
  tab: the only `tablist` on this page is "Preview conversation"
  (Server / Direct message), which just swaps the preview mock and changes no
  density setting. `find role tab --name "Direct message"` resolves, and drives
  the wrong control.
- **The three appearance axes land in three different places.** Theme is
  `document.documentElement.dataset.theme`. Palette is
  `document.documentElement.dataset.palette`, but only once you move off the
  Graphite default — it is absent, not `"graphite"`, at first paint. Accent is
  not an attribute at all: it is inline CSS custom properties, so read
  `getComputedStyle(document.documentElement).getPropertyValue("--m-accent")`.
  `dataset.accent` is always undefined and an assertion on it always fails.
- Changing the theme mid-run changes every later screenshot. Capture the frames
  that need dark **before** you flip, or reopen with `?theme=` and start clean.
- **Two Appearance extras exist only in the shell.** `Shell.tsx:4652` passes
  `appearanceExtras` only when `session.mode === "home"`, and today that is the
  **"Open World chat"** group with a **"Chat pane font size"** range, 12–24px
  (`WorldChatPreferences.tsx`, `#world-chat-font-size`). `settings-fixture.tsx`
  passes no extras, so the group is absent there. It is present at
  `shell-fixture.html?view=settings&settingsPage=appearance` (measured at
  `f7d7c987`). The heading is uppercased by CSS, so match it by id or
  `textContent`, not `innerText`.
- **`&mode=away` does not show away Agent Settings.** On
  `?host=user&page=agent-access&mode=away` the page renders only the daemon
  notice, *"Agent grants live on your OM daemon, so this page cannot show them
  from here."* (`front-desk-shared.tsx:94`). The **"Phone reach"** dial in
  source (`AgentAccessPage.tsx:412`) did not render in either mode of this
  fixture (measured at `f7d7c987`). Its away branch reads
  `session.remoteControl()`, which this fixture does not stub; that is the
  likely unmet prerequisite (inferred, not driven).
- `?perms=` gates what server and channel settings render. A missing control
  may be a correct permission outcome rather than a regression — check the
  route you opened before reporting one. Measured nav counts at `cd9f8c72`:
  channel `perms=owner` 5 (Overview, Access, Webhooks, Moderation, Danger),
  `perms=member` 1 (Overview); server `perms=member` 4 (Overview, Roles,
  Members, Invites). Server `perms=owner` is 13 on
  `/rooms/` (Overview, Roles, Members, Moderation, Invites, Emojis, Integrations,
  Work Ledger, Projects, Library, Recovery, Import Vault, Danger) and 12 on
  `/chat/`, which has no Work Ledger; `perms=admin` drops Danger (2026-12-27).
  On `/chat/` a member also sees Emojis, Integrations and Projects. The
  fixture gives its viewer the **Desk lead** role whatever `perms=` says
  (`apps/cloud/tools/visual/settings-fixture.tsx:68-102`), and that role's
  **manage-server** grant is added to the member's own actions
  (`ServerSettings.tsx:89-102`). It is not a permission fault. Work Ledger arrives through the server
  admin extra-tab seam, not the static list. The settings fixture also takes
  `state=empty`, `mode=away` and `palette=`.
- The conversion dialog's title names the channel label, not its id:
  **Convert webhooks to alerts · bitcoin** on the fixture's `#btc` channel.

### Verification record

**Last verified:** 2026-12-29 (nightly maintenance). **Product commit:** `d311d7da` (GitLab origin/main; rooms-client 0.131.0, built from its release commit; seven commits past the previous record). **Scope:** Repeated on `/rooms/` against a real, isolated om daemon (v0.514.0, `steps-daemon-lane.txt`): **Sealed Messages** on a guest account. The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-28 apart from random values, dates, timing and the changes this guide now describes. **Limitations:** the model behind the daemon was a local stand-in, and there was no account or relay. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261229/r1/`.

**Previous record:** 2026-12-28 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** New on `/rooms/`, against a real, isolated om daemon: **Sealed Messages** on a guest account (`n1228r-sealed-real`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-27 apart from random values, dates and timing. **Limitations:** the model behind the daemon was a local stand-in, and there was no account or relay. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261228/r1/`.

**Previous record:** 2026-12-27 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** New: the server page counts for each `perms=` value on both hosts (`n1227g-server-nav-owner-admin`). The seasonal recipes were re-run with the date pinned to 24 December, because the season ended on 27 December. The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-26 apart from random values, dates and timing. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261227/r1/`.

**Previous record:** 2026-12-26 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-25 apart from random values, dates and timing. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261226/r1/`.

**Previous record:** 2026-12-25 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; three commits past `3e0ac28e`). **Scope:** New: a recovered draft and resetting a tone on both hosts (`n1225-settings-recovered-draft`, `n1225-tone-reset`); access requests and om's page on `/rooms/` (`n1225-frontdesk-request-om`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-24 apart from random values, timing and the differences named in the README pass note. **Limitations:** the new steps ran on recorded stubs, not a store or daemon. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261225/r1/`.

**Previous record:** 2026-12-24 (nightly maintenance). **Product commit:** `3e0ac28e` (GitLab origin/main; rooms-client 0.127.0; one Helm commit past `24f28b9b`). **Scope:** New on both hosts: a wearable painted from disk after a reload, the snow's hidden-tab pause and the festive dates' edges (`n1224-wearable-from-disk`, `n1224-snow-hidden-pause`, `n1224-festive-edges`); on `/rooms/`, a stacked avatar dresses only its first face (`n1224-wearable-stack-first-face`); on `/chat/`, the sign-in mascot's hat (`n1223-signin-mascot-hat`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195, run-owned lanes), because the Aside CLI could not connect to its local daemon: 835 block runs, every block of this guide included. Against 2026-12-23 no step failed; the nine readings that differed are random stand-in values, sampled panel-exit frames and other timings. Two blocks that first misread while three streams ran together matched when re-run alone. **Limitations:** the profile save was recorded, not sent, and a second person's refresh was not driven. No stacked avatar was on screen on `/chat/`. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261224/r1/`.

**Previous record:** 2026-12-23 (nightly maintenance). **Product commit:** `24f28b9b` (GitLab origin/main; rooms-client 0.127.0; 11 commits past `6abe757d`). **Scope:** New on both hosts: the wearable picker, its save and refusal, picks on faces, **Show wearables**, the bulk read and the disk record, **Holiday decorations** and **Let it snow**, the snow at both widths, and the group's absence on a shifted 27 December (`n1223-wearable-*`, `n1223-season-*`, `n1223-snow-*`); the sign-in mascot's hat on `/rooms/` (`n1223-signin-mascot-hat`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 to 18193, `/chat/` 18194 and 18195, openscape 18196, run-owned lanes), because the Aside CLI could not reach its local daemon: 786 block runs, every block of this guide included. Against 2026-12-21 and 2026-12-22 no step failed for a product reason; blocks whose readings differed under load, or that the Chat Wrapped banner covered, matched when re-run alone without the banner, or differed only in random ids, sampled exit frames and timings. **Limitations:** the profile save was recorded, not sent. A real reload painting a pick from disk, a second person's refresh and the hidden-tab snow pause were not driven. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261223/r1/`.

**Previous record:** 2026-12-21 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-20 pass). **Scope:** New on `/chat/`: the push worker's real `push` and `notificationclick` handlers imported onto a fixture page (`n1221-sw-push-dedupe`, `n1221-sw-tap`) and the install manifest with its icons (`n1221-pwa-manifest`), driven on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18187, `/chat/` 18188, run-owned lanes), because `aside guide` reported a newer CLI, which only the operator updates. **Limitations:** stub sessions and recorded calls, so the proofs cover what the app shows and calls, not the wire. The page's `om-chat:navigate` listener, a real registration, a push service and the browser's install prompt need a served build. Also the full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes): 732 block runs, every block of this guide included; against 2026-12-20 no step failed for a product reason. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261221/r1/`.

**Previous record:** 2026-12-20 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-19 pass). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes), because `aside guide` reported a newer CLI, which only the operator updates: 720 block runs, every block of this guide included. Against 2026-12-19 no step failed for a product reason. New on both hosts: the invite landing's accepted join (`joinWithCode` then `onClear`, on a freshly mounted card), in the repaired `n1218a-invite-landing-accept`, whose second **Accept** on a refused card had failed every night. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261220/r1/`.

**Previous record:** 2026-12-19 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-18 pass). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes), because Aside could not inspect its windows all night: 706 block runs, every block of this guide included. Blocks whose page did not boot under load were re-run alone. Against 2026-12-18 and 2026-12-17 no step newly failed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261219/r1/`.

**Previous record:** 2026-12-18 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-17 pass). **Scope:** New (both hosts unless the section says otherwise): the invite landing and its refused state. The full scripted re-drive, driven in Aside for the first time (`aside repl` through the step translator `vomc-tools/aside/aside-run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes, storage cleared per block). Every block ran, including those of this guide; the 13 blocks that need a network route or a file upload ran on agent-browser. Against 2026-12-17 no step newly failed. **Limitations:** the new proofs use stub sessions, mounted components and recorded calls, so they cover what the app shows and calls, not the wire. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261218/r1/`.

**Previous record:** 2026-12-17 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; one commit past `3d43e5a7`, which adds `/compact`). **Scope:** New: a channel's **Topics** setting, **Clear after** for a custom status, leaving a page with unsaved edits, what the layout choice does, and refused category syncs and Ring/Log switches, both hosts. Also the full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186, `/chat/` 18187, openscape 18188, run-owned lanes): all 546 block runs finished, including every block that belongs to this guide, with no new failing step against 2026-12-16. **Limitations:** the new proofs use stub sessions, stores and fetch answers, so they cover what the app shows and sends, not the wire. The others are unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261217/r1/`.

**Previous record:** 2026-12-16 (nightly maintenance). **Product commit:** `3d43e5a7` (GitLab origin/main; rooms-client 0.127.0; one commit past `fc7e2301`, a Docker base-image digest with no source change). **Scope:** New: ticket labels on the Projects page, a failing save, a chat-background upload and the avatar crop, both hosts (the label confirms on `/rooms/`). Also the full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186, `/chat/` 18187, openscape 18188, run-owned lanes): all 459 block runs finished, including every block of this guide, and matched the 2026-12-15 logs step by step apart from last night's load failures, random stand-in values and sampled panel states. **Limitations:** The real upload doors and a real labels store. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261216/r1/`.

**Previous record:** 2026-12-15 (nightly maintenance). **Product commit:** `fc7e2301` (GitLab origin/main; rooms-client 0.127.0; three commits past `5549214b`: the server-emoji who-reacted card heading (`d89aa5a2`, `82f04a65`) and whole-role picks in Create Topic (`fc7e2301`)). **Scope:** The full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187, openscape 18188, run-owned lanes). The machine ran at load 15–53, so pages that stayed unbooted were re-run alone (four passes, the later ones waiting for boot) until all 446 block runs had finished on this tree, including every block of this guide. Compared step by step with the 2026-12-14 logs: the same 25 known steps failed; the remaining differences were random stand-in values, sampled sheet and panel states, load races that matched when re-run alone, and the delta changes recorded in the README pass note. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261215/r1/`.

**Previous record:** 2026-12-14 (nightly maintenance). **Product commit:** `5549214b` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-13 pass). **Scope:** The full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18189 in two streams, `/chat/` 18190, openscape 18191, run-owned lanes). All 446 block runs finished, so every block of this guide ran tonight, including the per-night sub-feature blocks that the 2026-12-13 pass did not reach. Each step was compared with the 2026-12-11 logs, and the `n1212` blocks with the 2026-12-13 logs: 3146 steps identical, 531 numbers only, and nine other differences. Those were random custom-emoji stand-in code points and a UUID, three sampled sheet and panel-exit states, and two load races (`sealed-copy-approve` step 09 and `nav-core` step 45) that matched when re-run alone. The same 25 known steps failed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261214/r1/`.

**Previous record:** 2026-12-13 (nightly maintenance). **Product commit:** `5549214b` (GitLab origin/main; rooms-client 0.127.0; one commit past `d1f4be88`: dompurify 3.4.17 → 3.5.0, no source change). **Scope:** A time-boxed scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18189 in two streams, `/chat/` 18190, run-owned lanes), compared step by step with the 2026-12-11 logs. This guide's own blocks all ran. Over the 274 blocks that finished (440 ran on 2026-12-11), 1997 steps were identical and 338 differed only in numbers. The 20 other differences, in six blocks, came from pages that had not booted under load or from sampled panel-exit animation states. Re-running those six blocks alone matched 2026-12-11 apart from the samples. Every other failing step is a known one. **Limitations:** unchanged from the previous record. The older per-night sub-feature blocks that did not finish tonight keep their 2026-12-11 proof. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261213/r1/`.

**Previous record:** 2026-12-11 (nightly maintenance). **Product commit:** `d1f4be88` (GitLab origin/main; rooms-client 0.127.0; three commits past `00128c25`: who may create, move and delete roles (`05bc9354`), the pair scripts signing in through `/auth-v2` (`d1f4be88`), and a CI switch). **Scope:** New tonight, live on `/rooms/` and `/chat/`, identical on both: the Roles editor's create, move and delete gates for four staged viewers (`n1211-roles-create-gate`, `-admin-holder`, `-delegate-bound`), including the drag refusal toast. The rest by the scripted re-drive, compared step by step with the 2026-12-10 logs: apart from ids, sampled animation states and the random stand-in characters of custom emojis, nothing changed (streams 3011 steps identical, 16 numbers only, the same 24 known failing steps). Citations into `RolesEditor.tsx` re-pointed and content-checked. **Limitations:** the viewer is staged by patching the fixture session; a real store's answer to the create or the move is not proved. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261211/r1/`.

**Previous record:** 2026-12-10 (nightly maintenance). **Product commit:** `00128c25` (GitLab origin/main; rooms-client 0.127.0; three commits past `57781089`: the composer's cross-tab draft lease and ZKP-only password sign-in). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), then the `n1207`, `n1208`, `n1209`, motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-09 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261210/r1/`.

**Previous record:** 2026-12-09 (nightly maintenance). **Product commit:** `57781089` (GitLab origin/main; rooms-client 0.127.0; six commits past `86a37374`). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-08 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261209/r1/`.

**Previous record:** 2026-12-08 (nightly maintenance). **Product commit:** `86a37374` (GitLab origin/main; rooms-client 0.127.0). Its tree equals `d7dab2cd`, because `86a37374` reverts the 2026-12-07 redesign and its follow-ups. **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-07 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261208/r1/`.

**Previous record:** 2026-12-07 (nightly maintenance). **Product commit:** `d7dab2cd` (GitLab origin/main; rooms-client 0.127.0; unchanged since the 2026-12-05 pass). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-06 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261207/r1/`.

**Previous record:** 2026-12-06 (nightly maintenance). **Product commit:** `d7dab2cd` (GitLab origin/main; rooms-client 0.127.0; unchanged since the 2026-12-05 pass). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-05 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261206/r1/`.

**Previous record:** 2026-12-05 (nightly maintenance). **Product commit:** `d7dab2cd` (GitLab origin/main; rooms-client 0.127.0; six commits past `5cf93422`: `/resolve`, resolve-prompt and Add People focus from the topic menu, and badge posting with the auto-send switch removed). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-04 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261205/r1/`.

**Previous record:** 2026-12-04 (nightly maintenance). **Product commit:** `5cf93422` (GitLab origin/main; rooms-client 0.127.0; two commits past `811bbe49`: the category Notification Settings flyout and Create Topic opening from every entrance). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-03 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261204/r1/`.

**Previous record:** 2026-12-03 (nightly maintenance). **Product commit:** `811bbe49` (GitLab origin/main; rooms-client 0.127.0; one commit past `f72bacbc`: the watch Send switch). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-02 logs: apart from timing samples, ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261203/r1/`.

**Previous record:** 2026-12-02 (nightly maintenance). **Product commit:** `f72bacbc` (GitLab origin/main; 34 commits past `84f91cfb`: the channel topic in the header replacing alert Notes, custom emoji pictures, origin card, drawing in the box, compress and convert, Manage Emojis, DM message links, the stale lazy-surface copy). **Scope:** New tonight: the Overview **Channel Topic** box at 1000 on both hosts; the Roles editor's **Manage Emojis** row (27 rows, 26 at version 7) on `/rooms/`; the Webhooks Ring dialog without Notes (re-drive, both hosts). The rest by the re-drive. **Limitations:** saving the topic was not driven; the `/chat/` settings fixture has no version-8 store. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261202/r1/`.

**Previous record:** 2026-12-01 (nightly maintenance). **Product commit:** `84f91cfb` (GitLab origin/main; 13 commits past `49bc8c00`: custom server emojis, alert header Notes in both header kinds, the topic list's Resolved view, the Board article card). **Scope:** the scripted re-drive; the server page list now names **Emojis** and **Projects** (the Emojis page itself is proved in custom-emojis.md). **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261201/r1/`.

**Previous record:** 2026-11-30 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; no commits past the 2026-11-29 pass). **Scope:** new tonight: role drag reorder on `/chat/`. Then the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-29 logs at the same tree: apart from timing samples and date drift, no step that passed then fails now. **Limitations:** the new sections rest on shim seeds and init-script stubs, never a store or daemon round trip; otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261130/r1/`.

**Previous record:** 2026-11-29 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; no commits past the 2026-11-28 pass). **Scope:** new tonight on `/rooms/`: the tone previews on Notifications through an `Audio` stub, the Work Ledger hook secret and digest toasts, **Rotate key** on Integrations, and dragging a role in the roles rail. Then the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-28 logs at the same tree: apart from timing samples, date drift and last night's fixed steps, every step gave the same result. **Limitations:** the new sections rest on shim seeds and init-script stubs, never a store or daemon round trip; otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261129/r1/`.

**Previous record:** 2026-11-28 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; 12 commits past `5acbd605`). **Scope:** new tonight on both hosts: the channel's category sync line and **Sync with category** (`init/access-space.js`), and a webhook's Ring/Log switch with its dialog (`init/webhook-feeds.js`). Then the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, with the `notesForRoom` init script on every session. Every step was compared mechanically with the 2026-11-27 logs at `5acbd605`; apart from timing, dates and the blocks that crashed then on the `notesForRoom` fixture bug, every step gave the same result, so no regression came from the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261128/r1/`.

**Previous record:** 2026-11-27 (nightly maintenance). **Product commit:** `5acbd605` (GitLab origin/main; rooms-client 0.125.0; 27 commits past `0f3fd22c`). **Scope:** new tonight: the Webhooks rows on `/rooms/` (`by justintg`, `by ada`, no raw id, one-line meta with its title); on `/chat/` they read `by  ·` (fixture artefact). Then the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, with a `notesForRoom` init script on every session (see alerts.md, Gotchas). Every block a judge flagged was re-run alone on this tree and on a baseline worktree at `0f3fd22c` (18189/18190); the results matched, so no regression came from the delta. **Limitations:** a creator who names no one and Integrations subscription rows were not seeded. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261127/r1/`.

**Previous record:** 2026-11-26 (nightly maintenance). **Product commit:** `0f3fd22c` (GitLab origin/main; rooms-client 0.125.0; 7 commits past `557ee9ed`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time; two read-only judges compared every result with its expectation and each flagged block was re-run alone. The quiet-hours bar was re-driven alone: **Save Changes** disabled for `Mars/Olympus`. This guide's source did not change in the delta. **Limitations:** the step file matched an exact "Save" until tonight. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261126/r1/`.

**Previous record:** 2026-11-25 (nightly maintenance). **Product commit:** `557ee9ed` (GitLab origin/main; rooms-client 0.125.0; 11 commits past `9c697d6e`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time; every failing step was re-run alone and compared with this guide. This guide's source did not change in the delta. **Limitations:** the quiet-hours **Save** state was not re-proved (step found no Save button). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261125/r1/`.

**Previous record:** 2026-11-24 (nightly maintenance). **Product commit:** `9c697d6e` (GitLab origin/main; rooms-client 0.125.0; 22 commits past `4b6f42b4`). **Scope:** the scripted core-path re-drive of this guide's recipes (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world); every failed or disagreeing step was re-run alone. This guide's source did not change in the delta. **Limitations:** the quiet-hours **Save** state with an unknown time zone was not re-proved: the step found no **Save** button, while "Unknown time zone" showed. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261124/r1/`.

**Previous record:** 2026-11-22 (nightly maintenance). **Product commit:** `4b6f42b4` (GitLab origin/main; rooms-client 0.124.0; one commit past `84e88e56`). **Scope:** `/rooms/` (18186): theme, palette and accent radios; **Show link previews** writing its key; the chat-background group's empty state; settings search (`vim`, and the no-match copy); the notification volume slider and the unknown time zone note; **Resolve sound**; a role colour swatch; the shortcuts modal; the nav counts (18 on the settings fixture, 19 in the shell) and the **Log Out** confirm. New: Sealed Messages **Copy** and **Approve**, and the muted ticket's reasons through the shim. `/chat/` (18187): the theme radio in the shell's Settings dialog. **Limitations:** Moderation, the avatar and background uploads, push enrollment and the microphone test were not driven tonight. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261122/r1/`.

**Previous record:** 2026-11-21 (nightly maintenance). **Product commit:** `84e88e56` (GitLab origin/main; rooms-client 0.124.0; 33 commits past `7e3f0cde`). **Scope:** `/rooms/` (18193), `shell-fixture.html?view=settings&settingsPage=secrets` with the people stub and the `/secrets/*` fetch stub: the status box on the `ready`, `restore` and `fresh` seeds, with **Mac** and **computer**; **Link This Mac** with its three steps, the two word-count alerts, the `link/join` post and the waiting state; **No Other Device With Your Keys?**; the **This Mac** chip; **Add a device** with its new copy and the request box. `shell-fixture.html?view=settings&settingsPage=om` is in [self-hosted-model-settings.md](self-hosted-model-settings.md). Every settings route in this guide answered the route smoke on both hosts, with the known blanks (`page=privacy` on both, `host=server&page=moderation` on `/chat/`, and `host=server&page=projects` without the Projects stub). **Limitations:** **Copy**, **Approve**, a finished link and a real daemon were not driven; no other settings page was driven tonight. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261121/r1/` (frames 15-18).

**Previous record:** 2026-11-20 (nightly maintenance). **Product commit:** `7e3f0cde` (GitLab origin/main; rooms-client 0.122.0; 16 commits past `12f1ea24`). **Scope:** `/rooms/` (18193), `?view=settings&settingsPage=appearance`: **Light theme** turns `data-theme` from `dark` to `light`. Every settings route in this guide mounted in the route smoke on both hosts. **Limitations:** a theme switch only; no other page was driven tonight. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261120/r1/`.

**Previous record:** 2026-11-15 (nightly maintenance). **Product commit:** `96644a29` (GitLab origin/main; rooms-client 0.118.0; 8 commits past `62fcc01a`). **Scope:** `/rooms/` (18175) and `/chat/` (18176): the shell `?view=settings` nav lists 19 entries with no To-dos; `settings-fixture.html?host=user&page=todos` falls back to **My Account** with no radiogroup; `host=channel&page=overview&perms=owner` shows **Overview**, **Topics**, **Channel index** and no to-do control; `host=server&page=roles&perms=owner` → **Permissions**, with the version stub, lists 26 rows with **Manage Labels** and **Mute Members** and no **Nudge People**. **Limitations:** the other page bodies were not re-driven (the 2026-11-14 record stands); no grant was saved. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261115/r1/` (frames 11, 12, 13, 17).

**Previous record:** 2026-11-14 (nightly maintenance). **Product commit:** `62fcc01a` (GitLab origin/main; 9 commits past `504b08d5`). **Scope:** `shell-fixture.html?view=settings&settingsPage=secrets` on `/rooms/` (18173) with the people stub and the `/secrets/*` fetch stub: the six seeds, **Add a device** through **Approve**, and the **Reset sealed keys** gate to the minted-code card; on `/chat/` (18174) the managed-by-the-OM-app text. **Limitations:** a real daemon, toasts (fixture no-op), and the submits listed in the recipe. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261114/r1/`.

**Previous record:** 2026-11-13 (nightly maintenance). **Product commit:** `504b08d5` (GitLab origin/main; rooms-client 0.117.0; 32 commits past `eae9681d`). **Scope:** `settings-fixture.html` on `/rooms/` (18170) and `/chat/` (18171): Audio (**Devices**, **Output**, **Microphone processing**, **Test microphone**, no meter), Server **Recovery** (status callout, **Preview recovery** disabled), Server **Projects** (with the Projects stub; see [projects.md](projects.md)); `/rooms/`: one `[data-chat-backdrop]` holding tape and composer on room, DM and topic. **Limitations:** the microphone test, the Projects confirmations and a painted background. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261113/r1/` (frames 32-33, 39, 43).

**Previous record:** 2026-11-10 (scheduled maintenance). **Product commit:** `eae9681d` (GitLab origin/main, rooms-client 0.115.0). **Scope:** the rail account panel on `/rooms/` (18141) and `/chat/` (18142) with the people stub (five rows; on `/rooms/` also the presence choices and **Settings** opening the Settings dialog); on `/rooms/`, the notification settings' invalid time zone disabling **Save** with its described reason. **Limitations:** no presence change, profile edit or username copy; the time-zone reason was not driven on `/chat/`. Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261110/r1/`.

**Previous record:** 2026-11-10 (nightly). **Product commit:** `eae9681d` (GitLab origin/main, rooms-client 0.115.0). **Scope:** `host=server&page=moderation` on `/rooms/` (18186: **Moderation**, **Member actions**, **Active timed mutes**, with the people stub) and on `/chat/` (18187: blank with "session.spaceModerationState(...).then is not a function", then the four headings with the moderation init stub); every `settings-fixture.html?page=` route in the guides mounted on both hosts except `page=privacy`. **Limitations:** `page=privacy` is still blank on both hosts; the `/chat/` stub seeds no channel rows; the Mute in server flyout and the row **Remove** are unreachable. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261110/r1/`.

**Previous record:** 2026-11-09 (nightly maintenance). **Product commit:** `82390825` (GitLab origin/main; rooms-client 0.114.0; 49 commits past `08fe407b`). **Scope:** `/rooms/` and `/chat/` with the people stub: `settings-fixture.html` Appearance, Server Overview and channel Overview headings; **Mute Members** in **Permissions** on both hosts; **Server mutes** with "No one is muted across this server." on `/rooms/`. **Limitations:** `page=privacy` is still blank on both hosts and `/chat/` `host=server&page=moderation` still crashes (`ModerationPage`); the Mute in server flyout and the row **Remove** are unreachable. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261109/r1/`.

**Previous record:** 2026-11-08 (nightly maintenance). **Product commit:** `08fe407b` (GitLab origin/main; rooms-client 0.112.0; unchanged since the 2026-11-07 pass). **Scope:** `/rooms/` (18183) and `/chat/` (18184): `page=appearance` with the Dim slider; **Role Color** on `host=server&page=roles`; the three sound switches with their keys, **Saved · just now** and reload persistence; "No setting matches “zzzq”."; the **Discard unsaved changes?** guard via `page=profiles`. **Limitations:** `page=privacy` blank on both hosts and `host=server&page=moderation` blank on `/chat/` (carried). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261108/r1/`.

**Previous record:** 2026-11-07 (nightly maintenance). **Product commit:** `08fe407b` (GitLab origin/main; rooms-client 0.112.0; 89 commits past `ea399e62`). **Scope:** `/rooms/` (18180) and `/chat/` (18181) `settings-fixture.html?page=appearance` mounts **Appearance** with the chat background and the Dim slider; `?host=server&page=roles&perms=owner`: the **Role Color** group (21 `.color-swatch` buttons, **Default (no color)** `aria-pressed="false"`), and a click moves `aria-pressed="true"` from **Role color #e67e22** to **Role color #1abc9c**. **Limitations:** the Projects settings page needs a records-mode server; `page=privacy` blank on both hosts and `host=server&page=moderation` blank on `/chat/` (route smoke). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261107/r1/`.

**Previous record:** 2026-11-06 (nightly maintenance). **Product commit:** `ea399e62` (GitLab origin/main; rooms-client 0.111.0; 74 commits past `873a57ce`). **Scope:** `/rooms/` (18180) shell fixture `view=settings&settingsPage=appearance`: **CHAT BACKGROUND** empty (**No picture yet**, Cover and Dim disabled, Dim 0–100 step 5); a seeded picture shows the position picker **Background position in the chat** and the **Zoom** group (**Fill** → 140 % after two **Zoom in**, ArrowUp ×2 + ArrowLeft → "40% from top, 45% from left", stored `zoom`, `aspect`, `position`); **Whole window** renames the slider and sets `data-chat-background-cover="window"`; **Reset** returns to **Fill**; Dim 30 % shows "Text may be hard to read."; **Remove** → **Chat background removed**; no build footer. `settings-fixture.html?host=user&page=profiles`: the new avatar hint and **Position your avatar** (**Avatar position**, **Cancel**, **Save**). `/chat/` (18181): the picker, **Zoom in** → 120 %, no footer, and the avatar dialog. **Limitations:** a successful upload, pinch and pointer drag of the picture, and the avatar **Save** upload were not proved. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261106/r1/`.

**Previous record:** 2026-11-05 (nightly maintenance). **Product commit:** `873a57ce` (GitLab origin/main; rooms-client 0.109.1; 17 commits past `ce14d4ba`). **Scope:** `/rooms/` (18170) `settings-fixture.html?host=user&page=appearance`: **CHAT BACKGROUND** empty state, the GIF, unreadable-file and inert-upload toasts, a seeded picture (**Replace picture**, **Remove**, **Dim** 90 % → 80 %), **Whole window** ↔ **Chat only** with `data-chat-background-cover` and the stored `cover`, **Remove** → **Chat background removed**; the **LIVE PREVIEW** Server and Direct message tabs (Avery Lane, Helper Agent **AGENT**, no Jiin or openmarket.xyz). `/rooms/` and `/chat/` (18171) shell fixture `view=settings&settingsPage=appearance`: **Whole window** paints `.app-shell` with the picture and five translucent `[data-chat-backdrop-plane]` panels; **Chat only** paints the `role=log` `[data-chat-backdrop]` on `/chat/`. **Limitations:** a successful upload needs a live host; the other settings pages were covered only by the route smoke. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261105/r1/` (`01`–`15`, `smoke/`).

**Previous record:** 2026-11-04 (nightly maintenance). **Product commit:** `ce14d4ba` (GitLab origin/main; rooms-client 0.109.1; 16 commits past `ba4389e7`). **Scope:** `/rooms/` (18160) and `/chat/` (18161): `?view=settings` opens the dialog **Settings**. **Limitations:** the settings fixture pages were covered only by the route smoke. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261104/r1/` (`smoke/`).

**Previous record:** 2026-11-03 (nightly maintenance). **Product commit:** `ba4389e7` (GitLab origin/main; rooms-client 0.108.0; one CI-only commit past `3f8f24bc`). **Scope:** `/rooms/` (18143) and `/chat/` (18144): 12 `settings-fixture` pages (privacy is blank on both hosts, and `host=server&page=moderation` is blank on `/chat/`); **Light theme**, **Moss palette** and **Iris accent**; searching `vim` narrows to **Keyboard Shortcuts**; `zzqqx` reads **No setting matches “zzqqx”.**; **Convert webhooks to alerts · bitcoin**; **Invite link settings**; `Meta+/` → **Grammar & shortcuts** → **Close shortcuts**. **Limitations:** unchanged. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261103/r1/` (`set-*`).

**Previous record:** 2026-11-02 (scheduled maintenance). **Product commit:** `3f8f24bc` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18141): `page=appearance` **Light theme** → `data-theme` dark → light; **Settings navigation**; **Search settings** `vim` → Keyboard Shortcuts, `zzqqx` → **No setting matches “zzqqx”.**; `page=accessibility` **Resolve sound** on → off with `om.chat.resolveSound=false`; `page=audio` three processing switches on; `host=channel&page=webhooks&perms=owner` **Convert webhooks to alerts**; `page=shortcuts` Vim switch present. `/chat/` (18142): **Light theme** dark → light, **Settings navigation**. **Limitations:** the discard guard was not reached (`page=profile` has no editable input); the other page bodies were not re-driven, so the nightly record below stands for them. Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261102/r1/`.

**Previous record:** 2026-11-02 (nightly maintenance). **Product commit:** `3f8f24bc` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18137) and `/chat/` (18138): `?view=settings` → dialog **Settings** over `#ops` (20 nav entries; about 5–6 s after load on `/chat/`); the Appearance radiogroups (Theme, Palette, Chat layout, Server channel layout, Direct message layout, Message display) and **Show link previews** true → false (`/rooms/`); Notifications volume 100 → 99 with `om.chat.notificationVolume=99` (both hosts) and the **Enable notifications** button; **Convert webhooks to alerts** → **Convert webhooks to alerts · bitcoin** (Cancel, **Convert 2**) on both hosts; Server Settings → Invites → **Create invite link** → **Invite link settings** (**Invite link expiry**, **Invite link max uses**, **Create link**, **Done**) on both hosts; ⌘/ → **Grammar & shortcuts**; **Log Out** → the **Log Out** confirm (Cancel / Log Out) on `/rooms/`; the Profiles, To-dos and Slash commands pages render; `page=privacy` is blank on both hosts; `host=server&page=moderation` renders on `/rooms/` and is blank on `/chat/`. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261102/r1/`.

**Previous record:** 2026-11-01 (nightly maintenance). **Product commit:** `936f5b64` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18137): `?view=settings&settingsPage=shortcuts` → the **Settings** dialog (20 nav items) over `#ops`, **Vim mode** on → `om.chat.vimMode="true"`, **Log Out** → the **Log Out** alertdialog; ⌘/ → the **Grammar & shortcuts** dialog; `settingsPage=privacy` → **Privacy** with **Private account**; `settings-fixture` Appearance (**Show link previews** off → `om.chat.linkPreviews="false"` and back, **Underline links**, **High contrast mode**, the six radiogroups; **Light theme** selects without recolouring the fixture's `<html>`), Notifications (100 → 99, `om.chat.notificationVolume`), Profiles (justintg, long $BTC, Online / Idle / Do not disturb), To-dos (two radiogroups); the settings takeover at 390 ([mobile-shell-navigation.md](mobile-shell-navigation.md)). `/chat/` (18138): the **Settings** dialog mounts about five seconds after load (a 2 s read saw none), **Vim mode**, **Log Out**, ⌘/, **Light theme**, notification volume 100 → 99. Load smoke: every `settings-fixture` page mounted on `/rooms/` except `page=privacy` (blank); on `/chat/` `page=privacy` and `host=server&page=moderation` are blank. **Limitations:** the webhooks **Convert** dialog and the invite-link dialog were not re-driven (2026-10-31 stands); toggles and saves remain unstubbed. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261101/r1/` (`settings-01` to `settings-05`, `mobile-02`, `mobile-03`, `chat-07`).

**Previous record:** 2026-10-31 (nightly maintenance). **Product commit:** `936f5b64` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18135): **Light theme** → `data-theme=light` (restored); Notifications `#om-notification-volume` ArrowLeft ×5 → 95 / `95%` / `om.chat.notificationVolume="95"` (removed); **Vim mode** switch → `om.chat.vimMode="true"` (reset); **Log Out** alertdialog; Meta+/ → **Grammar & shortcuts**; Invites → **Invite link settings**; channel Webhooks → **Convert webhooks to alerts · bitcoin**; Appearance switches and radiogroups, Profiles, To-dos and Privacy as above. `/chat/` (18136): **Light theme**, volume 95 kept in storage, **Log Out**, Meta+/, and the shell settings nav with 20 entries. **Limitations:** Effects of every toggle beyond local storage; Notifications and server Moderation still crash the shell fixture; Help and guide bodies not re-read; tones and audio preview. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261031/r1/`.

**Previous record:** 2026-10-30 (scheduled maintenance). **Product commit:** `47cb13bf` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/`: `?view=settings` dialog **Settings** and the **Log Out** alertdialog; settings fixture **Light theme** (`data-theme=light`); server **Roles** with `perms=owner`; the **Slash commands** guide page; **Notification volume** renders. `/chat/`: the settings dialog nav (20 entries) and the Notification volume set and persisted (49). **Limitations:** Most page bodies were not re-driven this pass (2026-10-29 stands); Notifications still crashes the shell fixture. Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261030/r1/` (frames 09, 21).

**Previous record:** 2026-10-30 (nightly maintenance). **Product commit:** `47cb13bf` (GitLab origin/main; rooms-client 0.108.0). **Scope (`/rooms/`, `settings-fixture.html`):** **Notification volume** moved 100 → 95 with ArrowLeft, wrote `om.chat.notificationVolume`, and survived a reload. **Sound** was the group heading. The Audio page's **Call volume** carried `.slider` with `--slider-pct: 100%`. **Limitations:** Only the delta was driven tonight; the rest of this guide keeps its 2026-10-29 proof. `/chat/` and the sound preview were not driven. Evidence is local only: `artifacts/vomc-nightly-20261030/r1/` (frames 20-21).

**Previous record:** 2026-10-29 (scheduled maintenance). **Product commit:** `cdfb1b0f` (origin/main; rooms-client 0.108.0). **Scope:** Every user and server settings page body was opened from the shell fixture on `/rooms/` and `/chat/`; see Settings page bodies. Notifications crashed there (`alerts.stripEnabled`), but rendered in `settings-fixture.html` on both hosts. Server Moderation crashed (`spaceModerationState`). **Limitations:** Toggles, saves and the channel Access page were not driven. Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261029/r1/`.

**Previous record:** 2026-10-29 (nightly maintenance). **Product commit:** `cdfb1b0f` (origin/main; rooms-client 0.108.0). **Scope:** `settings-fixture.html?host=user&page=shortcuts` showed 19 nav entries and **Vim mode** on `/rooms/` and `/chat/`; `page=appearance` rendered **Appearance**. In the shell, `Meta+/` opened **Grammar & shortcuts**, and `?view=settings` → **Log Out** opened alertdialog **Log Out** ("Are you sure you want to log out?"). **Limitations:** Page bodies beyond these, and the invite link, were not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261029/r1/` (frames 16, 32, 58, 68).

**Previous record:** 2026-10-28 (nightly maintenance). **Product commit:** `2dd7aad1` (origin/main). **Scope:** `settings-fixture.html?host=user&page=shortcuts` showed 19 nav entries and the **Vim mode** switch; `page=appearance` rendered **Appearance** / **Advanced**; `page=agent-access` rendered Agent Settings, Agents, Devices and Recent Logbook. In the shell, `Meta+/` opened **Grammar & shortcuts**; **Log Out** opened alertdialog **Log Out** ("Are you sure you want to log out?") over **Settings**; Invites → **Create invite link** opened **Invite link settings** once the page had loaded (about 2 s; a 1.2 s wait missed the button). **Limitations:** Page bodies without a recipe, palettes, Webhooks conversion, real logout and `/chat/` were not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261028/r1/` (frames 18, 33-34).

**Previous record:** 2026-10-27. **Product commit:** `6c15b0fb286e9dc1b6cb130c9c97cd7e0afa9254` (origin/main). **Scope:** `settings-fixture.html?host=user&page=shortcuts` showed 19 nav entries and the **Vim mode** switch; `page=agent-access` rendered without error. **Limitations:** The `vim` search, palettes, role-specific nav counts, Webhooks conversion, help pages and persisted preferences were not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261027/r01/` (frame 24, 41). Previous record: 2026-10-26 at `5820fbea`.
