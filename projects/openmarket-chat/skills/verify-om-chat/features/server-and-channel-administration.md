# Server and channel administration

What an owner or admin does from Server Settings and Channel Settings: manage
members and invites, import a vault, govern the server library, add apps and
webhooks, set who can post, lift bans, and transfer, archive or delete. The pages themselves are listed in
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
- **Import Vault** (`settings/ImportStepper.tsx`): a folder on this computer
  becomes the server's library in four steps, Source, Review, Confirm and Done.
  Review sets who sees each folder and can make channels from the top folders.
- **Webhooks, channel** (`settings/WebhooksPage.tsx`), for someone with
  manage-room. Without it the page is not in the list.
  - **New Webhook** asks for a name and how posts arrive: **Chat messages**, or
    **Alert cards**, which also makes the alert feed and binds it.
  - A row has **Copy URL** and **Details**. Details shows the full URL, a `curl`
    example, rename, **Regenerate token**, **Unbind** and **Delete**, which asks
    "Delete forever?" in place.
  - **Repair...** shows when the webhook's alert feed was archived or is gone.
    It rebinds the same URL to a live feed or to a new one (`cc3b52b9`).
  - **Reroute...**, **Convert webhooks to alerts** and the Ring/Log switch are in
    [settings-and-appearance.md](settings-and-appearance.md).
- **Danger, server** (`ServerSettings.tsx:962-1110`), owner only:
  - **Transfer...** needs a member picked, then a confirm.
  - **Archive server** needs its tick box and has **no** confirm after it.
  - **Delete server...** stays off until the server id is typed, then confirms.
- **Access → Who can post** (`settings/ChannelSettings.tsx:832`, `:1237`): four
  switches, Owner, Admins, Mods and Members, saved together. People outside the
  tiers get a read-only composer.
- **Moderation, channel** (`ChannelSettings.tsx:1298-1416`): **Banned users**
  with **Unban**. A viewer who may unban but not read the audit log gets **Lift
  a ban** instead, a box for an @handle or a user id.
- **Danger, channel** (`ChannelSettings.tsx:1429`): **Transfer...** with an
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

### Channel webhooks (added 2026-12-25)

Load `init/webhook-desk.js` after the shim. It is a small in-page webhook server:
**Sentry** is bound to an archived feed, **CPI print bot** to a feed that no
longer exists, and **deploys** posts chat. `__desk.calls` and `__desk.toasts`
record what the page did. Open
`settings-fixture.html?host=channel&page=webhooks&perms=owner`. The blocks are in
`steps-n1225a.txt`, driven on both hosts.

```text
rows      "Destination archived · Old pager" and "Destination missing", each with [data-webhook-repair]
Repair... [data-webhook-repair-picker] "Choose a live destination": Build log · Log, Pager · Ring,
          Create a new feed; Rebind is off until you pick
existing  pick Build log, archive it under the page, Rebind → no PATCH;
          "Build log is no longer active. Pick another destination"; only Pager is left
          pick Pager, Rebind → PATCH …/webhooks/wh-2 {"alertFeedId":"f-ring"};
          ""CPI print bot" now delivers to Pager. Same URL, same token"
new feed  Create a new feed → "New feed name" starts as the webhook's name and takes typing;
          Rebind → the feed is created, then bound; the chip reads "Alert feed · Sentryv2"
refused   ?whRefuse=bind: "Repair failed: …"; the picker stays, name and class lock,
          and a second Rebind reuses the feed it already made
create    an empty name toasts "Give the webhook a name — it posts under it"; Enter in the box creates;
          with Alert cards: POST webhook, create feed (Ring, "investigate"), PATCH the binding
          ?whRefuse=feed: "Webhook created, but the alert lane failed: …"; the row offers Reroute...
Details   Save name → PATCH {"name"}; Regenerate token → POST …/regenerate, the URL changes;
          Unbind → PATCH {"alertFeedId":null}; Delete → Delete / Keep → DELETE
```

Type into **New feed name** with real key presses. On `24f28b9b` the first key
replaced the page: the box read its event after React had cleared it. `cf5cf18f`
fixed that. The same recipe left the fixture blank on the old build and works on
the new one.

### Import a vault (added 2026-12-25)

`settings-fixture.html?host=server&page=import&perms=owner`, `/rooms/` only,
because it reads a folder through the local daemon. Wrap `window.fetch` to
answer `/api/import/scan`, `/apply` and `/job` (`n1225-settings-import-vault` in
`steps-n1225c.txt`).

```text
[data-vi="source-input"] = /vaults/acme, [data-vi="scan-btn"] → [data-vi="step-scope"], the folder tree
[data-vi="scope-continue"] → [data-vi="summary"] "acme 1 doc → 1 channel · 1 note …"
[data-vi="apply-btn"] → calls scan, apply, job; "You're live." and "1 imported"
```

### Archived channels and docs (added 2026-12-25)

The sidebar's **Archive** row, in the bottom rail beside **Quiet topics** (`Sidebar.tsx:5764-5781`), opens a dialog
(`Modals.tsx:1819`) that lists archived channels and docs, each with
**Unarchive** and **Delete...**, plus **Delete all**. Delete warns "There is no
undo".

Driven 2026-12-25 on `/rooms/` (`n1225-archive-modal`) with `&archive=1` and
stubs for `archivedChannels`, `archivedDocs`, `unarchiveChannel` and
`purgeChannel`: **Unarchive** sent `old-one` and its row left; **Delete...** on
`#old-two` opened the confirm, which was not accepted. The `/chat/` fixture seeds
no archived count, so the row never shows there.

### Work Ledger people and a digest now (added 2026-12-26)

`settings/WorkLedgerPage.tsx:243-268`, `n1226-worklog-map-run`,
`n1226-worklog-unlink`, `/rooms/`, on
`settings-fixture.html?host=server&page=work-ledger&perms=owner`. Fill **GitLab
identity** and **Chat handle** and press **Link**: `POST map`. **Unlink ada** sends
`DELETE map`. **Run digest now** sends `POST digest/run` and reads "Posted 3 cards to
the ledger". The fixture answers every read with the same people, so the list does
not change. Press **Unlink** only after the add has settled: the buttons are disabled
while a write runs, and a click then does nothing.

### Search and clear a role's permissions, and add members (added 2026-12-26)

`settings/RolesEditor.tsx:828-935`, `RoleMemberPicker.tsx:70-110`,
`n1226-role-perms-search`, both hosts, on
`settings-fixture.html?host=server&page=roles&perms=owner`. In a role's
**Permissions**, the search narrows the switches and the clear button turns them all
off (5 to 0). **Manage Emojis** is offered on `/rooms/` (27 switches) and not on
`/chat/` (24): the row waits for a permissions version the `/chat/` fixture does not
report. In **Manage Members**, **Add Members** opens "Search members to add to Desk
lead" with current holders already checked. Saving a new member was not driven.

### Import: the channel's intro note, and a refused adoption (added 2026-12-26)

`settings/ImportStepper.tsx`, `/rooms/`, `/api/import/*` stubbed (`steps-n1226i.txt`).

- **Intro note** (`:3322-3390`, `n1226-import-intro-note`): only an import into one
  channel shows these, so the stepper was mounted with `intoChannel`. After a scan
  the chip reads "channel intro: home.md". A note over 64 KB offers **Generate a
  short front door instead**. **Set intro...** lists the folder's notes, and the chip
  can be removed. Each choice saves the plan.
- **Refused adoption** (`:1074-1079`, `:4683`, `n1226-import-adoption-refused`): the
  notes import, but the page reads "Imported, not yet live." with the reason and
  **Retry adoption**. A second refusal adds "Still stuck? On the daemon's machine, om
  library adopt names the exact refusal."

### When a server or channel setting is refused (added 2026-12-27)

Driven 2026-12-27 on both hosts from `steps-n1227b.txt` and `-l`, on
`settings-fixture.html` with scripted answers.

- **Event subscriptions** (`settings/IntegrationsPage.tsx:401-545`,
  `n1227b-event-subscription-failures`): **Create** first checks the form ("The
  endpoint URL must start with http:// or https://", "Pick at least one event kind")
  and sends nothing. Refused calls toast "Create failed: …", "Update failed: …",
  "Rotate failed: …" and "Delete failed: …", and the row stays.
- **Scanning a folder to import** (`settings/import-plan.ts:520-545`,
  `n1227l-import-scan-refusals`): a missing folder shows the daemon's sentence
  ("/vaults/acme does not exist"). A file reads "That path is a file, not a folder.",
  a relative path "Enter an absolute path, starting with /." No key and no daemon
  have their own lines.
- **Importing after the folder changed** (`settings/ImportStepper.tsx:1859`, `:4006`,
  `n1227b-import-apply-refused`): "The plan no longer matches this source; rescan."
  with **Rescan now**, which scans again and clears the notice.
- **Who can post** (`settings/ChannelSettings.tsx:465`, `:586`,
  `n1227b-posting-tier-save-failed`): a failed save reads "Saving posting tiers
  failed, check the message." With every tier off, "At least one tier must be able to
  post." and **Save Changes** is disabled.

### When restoring or deleting from the archive is refused (added 2026-12-27)

`/rooms/`, recorded stubs, from `steps-n1227d.txt`.

- **One item** (`lib/session.ts:27155-27199`, `n1227d-archive-refused`): "Unarchive
  failed: …" for a channel and "Delete failed: …" for a doc. A refused doc **Restore**
  toasts the bare reason with no prefix. The row stays each time.
- **Several docs** (`n1227d-archive-bulk-delete-all`): a refused bulk restore or delete
  keeps the selection. **Delete all (2)...** asks "Delete 2 archived docs forever?" and
  sends nothing until you confirm.
- **Flush tokens** in Devices (`settings/AgentAccessPage.tsx:1209`,
  `n1227d-device-flush`): the dialog says every current service token for the device
  stops working and the next allowed action mints a new one. Confirming sends one
  flush for that credential.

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

**Last verified:** 2026-12-29 (nightly maintenance). **Product commit:** `d311d7da` (GitLab origin/main; rooms-client 0.131.0, built from its release commit; seven commits past the previous record). **Scope:** New: the channel type choices, with red-alerts already taken (`n1229-channel-type`), and moving a category (`n1229f-category-move`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-28 apart from random values, dates, timing and the changes this guide now describes. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261229/r1/`.

**Previous record:** 2026-12-28 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-27 apart from random values, dates and timing. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261228/r1/`.

**Previous record:** 2026-12-27 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** New: refused server and channel settings on both hosts; the archive's refusals, **Delete all** and **Flush tokens** on `/rooms/` (`n1227b-*`, `n1227l-import-scan-refusals`, `n1227d-archive-*`, `n1227d-device-flush`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-26 apart from random values, dates and timing. **Limitations:** the new steps ran on recorded stubs, not a store or daemon. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261227/r1/`.

**Previous record:** 2026-12-26 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** New: Work Ledger people and a digest, the import intro note and a refused adoption on `/rooms/`; searching and clearing a role's permissions on both hosts (`n1226-worklog-*`, `n1226-import-*`, `n1226-role-perms-search*`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-25 apart from random values, dates and timing. **Limitations:** the new steps ran on recorded stubs, not a store or daemon. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261226/r1/`.

**Previous record:** 2026-12-25 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; three commits past `3e0ac28e`). **Scope:** New on both hosts: a channel's webhooks, with **Repair** (`n1225-webhook-*`, `n1225-webhooks-page-gate`); on `/rooms/`, importing a vault and the Archive dialog (`n1225-settings-import-vault`, `n1225-archive-modal`). On `24f28b9b` the Repair recipe blanked the page, as `cf5cf18f` says. The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-24 apart from random values, timing and the differences named in the README pass note. **Limitations:** the new steps ran on recorded stubs, not a store or daemon. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261225/r1/`.

**Previous record:** 2026-12-24 (nightly maintenance). **Product commit:** `3e0ac28e` (GitLab origin/main; rooms-client 0.127.0). **Scope:** New guide, from a source census. Driven on agent-browser on both hosts, except Devices and a successful **Add App**, which ran on `/rooms/` only. **Limitations:** recorded stubs, so no store, relay or daemon effect; **Remove admin**, **Flush**, **Upload file**, an app's role choice, rotating a subscription secret and deleting a subscription were not driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261224/r1/`.
