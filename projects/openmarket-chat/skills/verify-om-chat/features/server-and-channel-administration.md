# Server and channel administration

What an owner or admin does from Server Settings and Channel Settings: manage
members and invites, govern the server library, add apps, set who can post,
lift bans, and transfer, archive or delete. The pages themselves are listed in
[settings-and-appearance.md](settings-and-appearance.md); roles are in the same
guide, emojis in [custom-emojis.md](custom-emojis.md) and tickets in
[projects.md](projects.md).

## Sub-features

- **Members** (`settings/ServerSettings.tsx:388`, `:560`, `:700`): a person's
  **More options** menu has **Make admin** or **Remove admin**. **Remove <name>
  from the server** asks "Remove riley?" first; the row then goes and a toast
  confirms it.
- **Invites** (`ServerSettings.tsx:786`, `:811`): **Revoke link** kills the
  invite link, **Invite by username** sends one invite, and **Pending Invites**
  lists the open ones.
- **Library** (`settings/LibraryPage.tsx`):
  - **Live sync links** lists the viewer's own synced folders. Only a live,
    paused or catching-up link offers **Disconnect...**; it stops the sync and
    leaves the files.
  - A server file has **Delete...**.
  - The uploads choice is everyone, or **Admins only**.
  - The creator census offers **Archive all...** and **Delete forever...** for
    one person's docs. Each counts the docs first and puts the count and size in
    the confirm title.
- **Integrations** (`settings/IntegrationsPage.tsx:214`, `:868`): **Add App**
  creates the app when the handle is new, shows its key once, then invites it.
  **New Subscription** posts server events to a URL and shows its signing secret
  once.
- **Danger, server** (`ServerSettings.tsx:962-1110`), owner only:
  - **Transfer...** needs a member picked, then a confirm.
  - **Archive server** needs its tick box and has **no** confirm after it.
  - **Delete server...** stays off until the server id is typed, then confirms.
- **Access → Who can post** (`settings/ChannelSettings.tsx:755`, `:1106`): four
  switches, Owner, Admins, Mods and Members, saved together. People outside the
  tiers get a read-only composer.
- **Moderation, channel** (`ChannelSettings.tsx:1167-1285`): **Banned users**
  with **Unban**. A viewer who may unban but not read the audit log gets **Lift
  a ban** instead, a box for an @handle or a user id.
- **Danger, channel** (`ChannelSettings.tsx:1298`): **Transfer...** with an
  optional audited reason.
- **Agent Settings → Devices** (`settings/AgentAccessPage.tsx:1300-1395`): each
  device badge has **Flush** and **Revoke device**; both ask first.

## How to get to it (user POV)

Open the server's menu and choose Server Settings, or a channel's menu and
choose its settings, then pick the page in the left list. Devices are in your
own Settings → Agent Settings.

## Driving it with control-om-chat

Everything runs on the settings fixture, with recording stubs assigned through
the session-capture shim ([README.md](README.md)). The blocks are in
`run-artifacts/vomc-tools/steps-n1224b.txt`, `-n1224d.txt` and `-n1224e.txt`.

```bash
# people stub + shim, then one of:
agent-browser open "$(control-om-chat url 'tools/visual/settings-fixture.html?host=server&page=members&perms=owner')"
#   host=server  page=members | invites | integrations | danger
#   host=channel page=access | moderation | danger
#   host=user    page=agent-access
```

The fixture's `openConfirm` is a no-op. Assign `__om.openConfirm = (d) => {
window.__dlg = d }`, read `__dlg.title` and `__dlg.confirmLabel`, then call
`__dlg.onConfirm()`.

```text
members       button[aria-label^="More options for jcho"] → menuitem "Make admin"
              changeMemberRole(…, "u-jcho", "admin")
              button[aria-label^="Remove riley"] → "Remove riley?" → removeMember; toast
              "Removed riley from Market Desk"; the row is gone
invites       "Revoke link" → revokeInviteCode; input "Invite username" = ana, "Send invite" → createInvite
integrations  "New Subscription", a URL, "Create" → POST …/event-subscriptions with 5 events; the secret shows
              "Add App", "App handle" = desk-bot, "Add app" → POST /apps {"name":"desk-bot"},
              then POST /spaces/<id>/invites {"targetUsername":"desk-bot","role":"member"}; "@desk-bot key (new app)"
danger        "Transfer..." off until a pick; "Transfer Market Desk to @ada" / "Transfer Ownership"
              [data-archive-ack] arms "Archive server"; the press archives at once
              "Type the server id to confirm deletion" = sp-market-desk arms "Delete server..." → "Delete Server"
access        [data-posting-tier="member"] off, Save Changes → setPostingRoles("btc", owner+admin+mod)
moderation    "Unban" → unbanFromChannel("btc","u-spam"); "Nobody is banned from this channel."
devices       [data-testid="device-row"] "claude-code … on this machine"; "Revoke claude-code?" →
              agent-credentials/revoke {"id":"agcr_claude"}
```

The **Library** page needs stubs before it opens: load `page=overview`, assign
`libraryGovernanceActive`, `spaceFileEntries`, `docCreators`, `creatorSweeps`,
`runDocBulkWave`, `startCreatorSweep`, `linksSnapshot` and `fetchLibraryLinks`,
then press **Library** in the nav (`n1224-server-library-page`,
`n1224-library-purge-links`). A link needs `walkerRoot` and `localPrefix`.

For **Lift a ban**, use `init/room-actions.js` with `&ra=unban`, loaded before
the shim. An unknown @handle reads "No member with that handle in this server.
Paste their user id instead."

## Gotchas

- **Who can post starts all off on the fixture.** Its access answer carries no
  `postingRoles`. Turn all four on first; that equals the saved default, so no
  Save bar shows, and the next change does.
- **After a server transfer the owner-only parts of Danger go away.** You are an
  admin at once. Drive **Archive server** on a fresh page.
- **`/chat/` refuses Add App without a platform sign-in**: "Sign in to your
  OpenMarket account to manage apps — guest sessions cannot own them." No
  request leaves the page.
- Devices were driven on `/rooms/` only: web chat's `revokeAgentCredential`
  always throws, because it has no daemon of its own (`apps/cloud/src/lib/om-daemon.ts:436`).
- Pending invites read "undefined" and "Unknown member" on the fixture; its seed
  carries no names.
- Every server call here is a recorded stub. These recipes prove what the page
  asks for, not what the store does.

### Verification record

**Last verified:** 2026-12-24 (nightly maintenance). **Product commit:** `3e0ac28e` (GitLab origin/main; rooms-client 0.127.0). **Scope:** New guide, from a source census. Driven on agent-browser on both hosts, except Devices and a successful **Add App**, which ran on `/rooms/` only. **Limitations:** recorded stubs, so no store, relay or daemon effect; **Remove admin**, **Flush**, **Upload file**, an app's role choice, rotating a subscription secret and deleting a subscription were not driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261224/r1/`.
