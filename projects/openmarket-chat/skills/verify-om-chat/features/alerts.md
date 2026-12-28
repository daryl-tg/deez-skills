# Alerts

The app-wide alert strip, the channel alerts board, and the alert card in the
tape. Alert feeds ring when a watched condition fires. Webhook conversion lives
in [settings-and-appearance.md](settings-and-appearance.md).

## Sub-features

- **Alert strip** (`packages/chat-ui/src/components/AlertStrip.tsx`): an app-wide
  bar above the content card. It renders the feed's name alone (no `·
  actionLine` since `6945438c`) with a timestamp and
  the buttons **I'm on it** and **Open**, and an icon button named **Dismiss
  this strip** (read 2026-11-22; not pressed).
- **No channel-header beacon since `dc6a9a47`** (2026-10-01). `ChatPane.tsx`
  stopped mounting `AlertsBeacon`; the file survives only for the board's
  `BOARD_WIDTH`. A channel with a live alert feed gets an **Alerts** door on
  the right-edge dock instead (`RightPanels.tsx:237-260`, gated by
  `rightSlotTabsFor`), and the sidebar carries the ringing count. The fixture's
  `#ops` has no live feed, so its dock shows Library, Bookmarks, Members and
  Pins only, until `alerts.hasLiveFeedFor` is seeded (see "Convert to alerts is
  hidden on an alert channel" below, which also shows the door).
- **Alerts board** (`AlertsBoard.tsx`): a dialog named **Alerts board** with Ring
  feeds and Log feeds, one button per feed, plus **New alert...** and **All
  alerts**.
- **Feed peek on the board** (`AlertsBoard.tsx:342-372`, `AlertFeedPeek.tsx:91`):
  pointing at a feed row opens a dialog named **<feed> at a glance**. It holds the
  feed name, its class as a shape (the word **Ring** or **Log** is for screen
  readers only) and one stat line. A Log feed with a series draws a trend line
  (**daily volume, 30 days**) and reads "3 today · +50% vs prior month"; with
  no series it reads "4 open" (2026-12-16, both hosts). A Ring
  feed with a 30-day series adds 30 bars (**daily trigger counts, 30 days**,
  each titled like "Oct 18 · 1") and reads "67% answered · 3 open · 4m to
  ack". With no series the chart is absent and the line reads **3 open**.
- **Alert card** in the tape (`AlertMessageRow.tsx`; an alert a person raised in a
  red-alerts channel draws another card, see
  [red-alerts-and-deploy-log.md](red-alerts-and-deploy-log.md)), in card design B since
  `158ea9dd`. The card shows a state pill, a meta line, the title, a summary
  under the title (`[data-alert-summary]`, `:805`), a description with **Show
  more**, the kv grid and the link labels. Its verbs depend on its state:
  - An open Ring card shows **I'm on it** (`[data-alert-ack]`, `:698`),
    **Silence** and a `⋯` button named **More actions**.
  - An acked card shows **Silence** and `⋯`.
  - A silenced card shows **Unsilence** (`[data-alert-unsilence]`, `:728`).
  - A resolved card, a Log card or a guest's view shows only `⋯`, in the
    meta-line corner.
  - The resolution line under a resolved card (`[data-alert-resline]`,
    `whoLine`, `AlertMessageRow.tsx:603`, `:809`) reads "Silenced by …" or
    "Marked fixed by … · time". Since `65a3d05a` a Log card that cleared on its
    own has no line at all; only a Ring card reads "Cleared by the sender". The
    gallery has no auto-cleared card, so 2026-12-01 proved only the negative
    (no "Cleared by the sender" anywhere; the human-fixed Logged card reads
    "Marked fixed by Russell · 8/28/2026 9:12 AM"); the auto-cleared case is
    unit-tested in `packages/chat-ui/test/ui/alert-message-row.test.tsx`.

  **Discuss**, **Release task** (acked only) and **Mark fixed (close now)** sit
  in the `⋯` menu, named **More actions on this alert**. **Flag noisy** and the
  **Flagged** mark are gone (`897060ec`).
- **Silence a card for everyone** (`158ea9dd`): **Silence** opens a menu named
  **Silence this alert for everyone**, with **Until it clears (I fixed it)**,
  **For 4 hours** and **Until tomorrow 9:00 AM** (`lib/alerts-card.ts:238`).
- **Source link** (`48a767fe`, `25e7ad57`): a kv `Source` that is a Prometheus
  `/graph` URL becomes a chip named **Graph in Prometheus**
  (`[data-alert-kv-link]`, `AlertMessageRow.tsx:859`; label at
  `lib/alerts-card.ts:169`). It is rebuilt by `prometheusGraphLink`
  (`lib/alerts-source-link.ts:156`): one Graph panel per rule condition, the
  fired pod first, each with its threshold line, centred on the fire time.
- **Feed chips in the channel header** (`5dcb1a7d`): an alert channel's header,
  except in a red-alerts channel, holds a group named **Alert feeds**, one chip per feed named like
  "store-5xx, 3 firing: open the Alerts tab" (`AlertStrip.tsx:194-207`, mounted
  at `ChatPane.tsx:1376`).
- **No Notes since `6945438c`.** The header Notes line, the create and convert
  forms' **Notes** box (`AlertNotesField`), `notesForSave`, and the store's
  `notesForRoom` and `loadRoomNotes` are all gone. A Ring feed saves the
  constant action line "investigate" (`RING_ACTION_LINE`,
  `lib/alerts-vocabulary.ts:60`; used at `AlertCreateDialog.tsx:253` and
  `settings/ConvertChannelHost.tsx:137`). The line under a channel's name is
  now the channel's own topic, for every channel: see
  [channel-and-topic-navigation.md](channel-and-topic-navigation.md), "Channel
  topic in the header".
- **Feed sub-row and alert categories** (since `335c4304`): a feed channel
  keeps its own category and shows a `store-5xx` sub-row (the `· check pods`
  action line is gone since `6945438c`). Since
  `4ed7d8e1` a category marked as an alert category leaves the list, and the
  **Alerts** row above the list stands for it.
- **A server's Alerts page** (`4ed7d8e1`, `AlertsPage.tsx:655-1199`): the
  **Alerts** row opens it. See its section below.
- **Ring/Log from channel settings** (`68b52c02`, `9547c3aa`): on a
  channel's **Webhooks** page, a row bound to a feed offers **Switch to Log**
  or **Switch to Ring...** beside its ALERT FEED chip. Live on both hosts with
  an init script; see [settings-and-appearance.md](settings-and-appearance.md),
  "A webhook's Ring/Log switch".
- Creating a feed (`AlertCreateDialog.tsx`) and the all-servers alerts home
  (`#/alerts`, `AlertsPage.tsx`) have no fixture route. Both are driven as mounts:
  Create and convert a feed, and The Alerts page, mounted alone.

## How to get to it (user POV)

A feed fires and a strip appears across the top of the app naming it (not for a
red-alerts channel, which has its own bar). You
click **I'm on it** to claim it, or **Open** to read it. In a channel with a
live feed, the **Alerts** door on the right-edge dock opens that channel's
alerts, and the board lists every feed so you can open one or start a new
alert.

## Driving it with control-om-chat

```bash
export OM_CHAT_LANE_PORT=<assigned-port>
control-om-chat doctor && control-om-chat up
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=room')"            # strip firing
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=room&alerts=board')" # board open
agent-browser open "$(control-om-chat url 'tools/visual/fixture.html?surface=alert-card')"         # tape card
```

| Route | State |
|---|---|
| `shell-fixture.html?view=room` | Strip firing: `.alert-strip-text` reads `store-5xx` (it read `store-5xx · check pods` until `6945438c`) |
| `shell-fixture.html?view=room&alerts=board` | The board dialog open and pinned (`shell-fixture.tsx:1662-1670`) |
| `shell-fixture.html?view=room&alerts=amber` | A second strip state (`tools/visual/shell-fixture.tsx:1674-1675`) |
| `shell-fixture.html?view=room&alerts=quiet` | No strip: use this for every non-alert proof |
| `fixture.html?surface=alert-card` | The alert card gallery: an open Firing card with **I'm on it**, **Silence**, **More actions** and **Graph in Prometheus**; Logged and grouped cards with only **More actions**. Since `5d5a936e` a card's fields sit on one line (see "Card fields on one line") |
| `shell-fixture.html?policy=off&alerts=board` | `ChatPane`'s own tape, with the header feed chips. Both hosts mount it with no init script since `6945438c` (checked 2026-12-02) |

On the board, the feed buttons are named with their state, for example
`Ring store-5xx 3 open, nobody on it #ops78d ago` and `Log relay-latency#ops`.
Read the strip through `.alert-strip-text`, not the snapshot tree: its row is a
plain `generic` there.

### A feed channel stays in its own category; alert categories (since `335c4304`)

The virtual **Alerts** group is gone. `om.chat.alertsGroupAuto` and
`[data-alerts-group]` no longer exist. A channel with a live feed now stays in
the category it is filed in. It carries its feed as a sub-row under the channel
(`alertsRowForRoom`, `lib/alerts-group.ts:83`, rendered at
`packages/chat-ui/src/components/Sidebar.tsx:5354-5362`).

To check the sub-row, open `shell-fixture.html?view=room&alerts=board`. On
**both** hosts, `#ops` under **category Desk, 5 channels** carries
`.channel-alert-row.ringing` with the text **store-5xx** (no `· check pods` since `6945438c`; re-driven 2026-12-02)
(`data-row-key="alert:ops"`). Collapse the category (`button.category-separator`):
the header reads **DESK** and **1 ringing**. Since `fbd77281` the count never wraps or shrinks: `.category-separator-count` computes `white-space: nowrap` and `flex-shrink: 0`, and is one 13 px line (measured 2026-11-20 on `/rooms/`; the fixture has no category name long enough to squeeze it). The old `/chat/` gap, where
`lastRefreshedAt` was missing, no longer applies, because the sidebar row needs
only `feeds.length > 0`. Under `alerts=quiet` there is no sub-row.

A category can also be marked as an **alert category** (`alert: true` in the
space's stored `categories`), from the category header menu (**Mark as alert
category**) or with the **Alert category** box in **Create Category**. Since
`4ed7d8e1` its header and channels then leave the list for the **Alerts** row. The
old mark and count on the header are drawn only where the server's Alerts page
cannot open (`Sidebar.tsx:5568`). The stubs are in
[channel-and-topic-navigation.md](channel-and-topic-navigation.md), "Categories:
order, move and alert mark".

### A server's Alerts page (added 2026-12-29)

`4ed7d8e1`, `AlertsPage.tsx:655-1199`, `lib/alerts-page-model.ts`,
`steps-n1229d.txt`, `/rooms/`. Route `#/alerts/<server id>`, on `/chat/`
`/chat/alerts/<server id>`. Open it from the **Alerts** row
(`[data-alerts-row]`) in `?view=room&alerts=quiet&channels=categories`. The
fixture's `openAlerts` drops the server id, so make it set
`{kind: "alerts", spaceId: id}` first.

- The head reads "2 channels · all quiet" or "2 channels · 1 ringing". Systems on
  the left are the alert categories (**All 2**, **Testing 2**).
- Sections: **Needs someone** and **Quiet**, among others. **I'm on it** that the
  server refuses comes back with the reason in the row.
- **Find an alert channel** unfolds the match; no match reads "No alerts found".
- A system's menu holds **New channel here** and **Show in the sidebar**, which
  brings the category back to the list.
- When the alerts cannot be read: "Alerts didn't load" with **Try again**, "Feed
  counts unavailable", and the channels still listed.
- On a phone it is a page under **Spaces**, with **Back to Spaces**.
- **Known gap: the row and its page can disagree.** The row counts only channels in
  alert categories. The page counts every alert channel of the server. With a feed
  ringing outside an alert category the row says "Alerts, quiet" and the page it
  opens says "1 ringing" (`Sidebar.tsx:4022-4028`, `lib/alerts-page-model.ts:96-99`,
  `n1229f-alerts-row-vs-page`).
- Snoozed, Tuning and Unanswered sections, and the stale and capped notices, were
  not driven.

### The board's feed peek (added 2026-11-16)

Both fixtures stub `seriesFor: () => null` (`tools/visual/shell-fixture.tsx:1697`,
`apps/cloud/tools/visual/shell-fixture.tsx:566`), so the bare board shows the
chart-less peek. `alertsStub` is a plain object, so the session-capture shim
from [message-actions.md](message-actions.md) can replace the method:

```bash
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=room&alerts=board')"
agent-browser eval '(()=>{const o=window.__om,pts=[];for(let i=0;i<30;i++){const d=new Date(2026,9,18+i);
  pts.push({day:d.getFullYear()+String(d.getMonth()+1).padStart(2,"0")+String(d.getDate()).padStart(2,"0"),
  triggers:(i*7)%5+1,responses:(i*7)%5})}const s={series:pts,medianAckMs:240000};
  o.alerts.seriesFor=()=>s;o.closeConfirm();return 1})()'
agent-browser find role button hover --name "Ring store-5xx"
agent-browser wait 1200
# dialog "store-5xx at a glance": 30 children in .alert-peek-bars,
# "store-5xx / Ring / 67% answered · 3 open · 4m to ack"
```

Driven 2026-11-16 on both hosts. Without the shim the same hover gives
**store-5xx**, **Ring**, **3 open** and no bars. A **Log** feed's trend line
was not driven.

### The alert card's verbs, Silence menu and Source link (added 2026-11-27)

The gallery is the real `AlertsStore` with a dead base URL, so a verb only
shows an action error. Prove the menus, not their effects:

```bash
agent-browser open "$(control-om-chat url 'tools/visual/fixture.html?surface=alert-card')"
agent-browser wait 3500
# Open the Firing card's own More (the first "More actions" is the Logged card's,
# whose menu holds only Discuss):
agent-browser eval '(()=>{const a=[...document.querySelectorAll("article.alert-tcard")].find(x=>x.querySelector("[data-alert-ack]"));[...a.querySelectorAll("button")].find(b=>b.getAttribute("aria-label")==="More actions").click();return 1})()'
#   menu "More actions on this alert": Discuss, Mark fixed (close now)
# Silence: the button whose text starts "Silence"
#   menu "Silence this alert for everyone": Until it clears (I fixed it), For 4 hours, Until tomorrow 9:00 AM
agent-browser eval '(()=>{const a=document.querySelector("[data-alert-kv-link]");const u=new URL(a.href);return [a.textContent,u.pathname,[...u.searchParams.keys()].filter(k=>/^g\d+\.expr$/.test(k)).length].join("|")})()'
#   "Graph in Prometheus|/graph|2" (the rule's value and its market_open guard)
```

Driven 2026-11-27 at `5acbd605` on `/rooms/`. The gallery has no silenced card,
so **Unsilence** and the silenced face are covered by the mounted card below. **Mark fixed**, **Release
task** and a silence choice change nothing here.

### Feed chips in the header (added 2026-11-27; Notes removed 2026-12-02)

```bash
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?policy=off&alerts=board')"
#   [data-alert-feed-chip]: "store-5xx, 3 firing: open the Alerts tab", "relay-latency: open the Alerts tab"
```

There is no `[data-channel-header-notes]` any more (checked 2026-12-02 on both
hosts and both header kinds). Pressing a chip opens the Alerts tab, which
blanks the shell (see Gotchas), so it is not pressed.

### Convert to alerts is hidden on an alert channel (added 2026-11-26)

Since `0f3fd22c`, **Convert to alerts...** is offered only on a channel that has
no live, non-archived alert feed. The gate is `convertToAlertsOffered`
(`packages/chat-ui/src/lib/convert-to-alerts.ts:34`), which reads
`session.alerts.hasLiveFeedFor(room)`. It applies to three menus: the channel
title menu, the header **More channel actions** `…`
(`ChannelHeaderMenus.tsx:216-219`) and the sidebar row menu
(`Sidebar.tsx:5950-5953`). A channel whose feeds are all archived is offered it
again. The hosted session has no alerts store, so the entry never shows there
in the product.

Neither fixture's `alertsStub` defines `hasLiveFeedFor`
(`tools/visual/shell-fixture.tsx:1657`; cloud
`apps/cloud/tools/visual/shell-fixture.tsx:538`), so by default the fixtures
offer **Convert to alerts...** everywhere, `#ops` included. Seed the live feed
through the session-capture shim ([README.md](README.md), "Seed spelled-out keys with the session-capture shim"):

```bash
# open shell-fixture.html?view=room&alerts=quiet with the shim init script, then:
agent-browser eval '(()=>{const o=window.__om;o.alerts.hasLiveFeedFor=r=>r==="ops";o.version=Number(o.version)+1;o.closeConfirm();return 1})()'
agent-browser find role button click --name "More channel actions"
#   #ops header menu: 13 items, no "Convert to alerts..." (14 with it before the seed)
# right-click [data-row-key="room:ops"] .channel-row-identity
#   #ops row menu: 11 items, no "Convert to alerts..."
# right-click [data-row-key="room:signals"] .channel-row-identity
#   #signals row menu: 12 items, "Convert to alerts..." still there
```

Driven 2026-11-26 at `0f3fd22c` on both hosts with exactly these counts.
The same seed adds the dock's **Alerts** door (`[data-slot-tab="alerts"]`,
after **Pins**) on both hosts, which the unseeded fixture never shows. Do not
expect the tab behind it to work on the fixture: the panel fails inside its own card
(see Gotchas).

The dialog (`settings/ConvertChannelHost.tsx`) changed in the same commit:
- The title `Convert to alerts · #<channel>` sits on one line with an ellipsis
  (`span.convert-channel-title`, `:102`).
- The create state is 480 px wide.
- The "Name the feed" line is gone while the name is empty.
- If the dialog opens on an alert channel it shows only a refusal
  (`p[data-convert-already-alerts]`, `:171`): "#ch is already an alert
  channel. Add alerts from its Alerts tab, or bind more webhooks on the
  channel's Webhooks page."

Since `01c87d33` the form stays whole until the live step replaces it: no
section disappears during the webhook binding call. Since `6945438c` it has no
**Notes** box; a Ring feed saves `RING_ACTION_LINE` ("investigate",
`ConvertChannelHost.tsx:137`).

Since `4bbad0f7` the result step opens on where posts show up:
`p[data-convert-created]` (`role=status`, `:209-212`) reads "Posts show up as
Ring cards in this channel and on the Alerts home." (Log for a Log feed).
The posting URL and its curl example follow, then **Done**. The "<name> is
live." headline and the "Repeats stack onto one card…" footnote are gone.

The Shell's door does not open the dialog on the fixtures: `openConvertToAlerts`
answers the inert stand-in, and `Shell.tsx` mounts the host from its own state.
Mount `ConvertChannelHost` instead (`INIT shim,mount-helper,n1216-mounts`,
`window.__fx.holdPatch = true`, `await __mountConvert()`), fill
`#convert-create-name`, press **Create webhook**, then `__fx.release()`.
Driven on both hosts (`n1221-convert-result`): `[data-convert-created]` reads
"Posts show up as Ring cards in this channel and on the Alerts home.", the
`.convert-channel-dialog pre` curl example carries the stub's posting URL
`http://stub.test/webhooks/wh_1/tok`, and **Done** is there. The webhook, feed
and binding calls are answered by the `__stubFetch()` stub, not a relay.

The menu door is wired: with `__om.openConvertToAlerts` recorded and
`alerts.hasLiveFeedFor` answering false, the ⋯ menu's **Convert to alerts...**
calls `openConvertToAlerts("ops")` (`n1221-convert-menu-door`, `/rooms/`).

### Card fields on one line (added 2026-11-28)

Since `5d5a936e` a card's key/value list is a wrapping flex row, not a
150 px column grid capped at 72ch (`shared/alerts.css:727-746`). `.alert-kv`
is `display: flex; flex-wrap: wrap`, each `.alert-kv-cell` is as wide as its
value, and a value breaks anywhere rather than overflowing. Fields sit side by
side and move to a new row only when the card runs out of width; a fourth
field such as Environment no longer drops to its own row.

Driven 2026-11-28 on `/rooms/` (`fixture.html?surface=alert-card`, step
blocks `d1128-alert-card-kv` and `-narrow`): every `[data-alert-kv]` computes
`display: flex` and `flex-wrap: wrap`. At 1440 the Firing card's **Severity**,
**Namespace** and **Environment** cells share one top (291 px) in a 748 px
list; at 390 they still share one top (486 px), at 43, 61 and 68 px wide. The
Logged cards carry one **Window** field. The gallery has no card with enough
fields to wrap, so the wrap itself is pending. `/chat/` has no card gallery.

### The channel's Alerts tab, mounted alone (added 2026-12-16)

`?panel=alerts` fails to load on the fixtures (see Gotchas), but `AlertsPanel` needs
no session: mount it with a stub store through the mount helper
([README.md](README.md), "Mount a component or module on a shell page").

```js
__mount("components/AlertsPanel.tsx","AlertsPanel",{alerts,roomId:"ops",roomLabel:"#ops",
  canManage:true,selfId:"u-self",nameFor,onJumpToSeq,openConfirm},
  "position:fixed;top:0;right:0;bottom:0;width:380px;z-index:50;overflow:auto;background:var(--bg-primary)")
```

`alerts` must answer `feeds`, `selectedFeedId`, `feedViewClaimed`,
`ensureFeedDetail`, `setActiveFeedView`, `setSelectedFeed`, `detailFor` (`{feed,
triggers, loading, hasMore, error}`), `viewerFor`, `tapeFeedFilter`,
`setTapeFeedFilter`, `setMuted`, `silenceAll`, `resolveAll`, `archive`, `patch`,
`sweepKeep` and `loadMoreTriggers`. Keep the mount's `z-index` under the menu
layer, or it covers the gear menu. The kept block is `n1216-alerts-panel`
(stub store in `init/n1216-mounts.js`).

Read on both hosts with five triggers (two open, one acked, one silenced, one
resolved) on a feed in tuning:

- Groups named "Needs someone, 2", "Being handled, 1", "Fixed, waiting to
  clear, 1" and "Cleared this week, 1" (folded until pressed). The chip reads
  "Tuning · 3d left", the acked card "Dax · quiet", the silenced one "until it
  clears". A card press calls `onJumpToSeq` with its anchor.
- **Demote now** on the noise banner patches the class to `diagnostic`.
- The gear menu: **Silence everything here until it clears**, **Mark all fixed
  (4)**, **Show only this feed in the chat**, **Mute for me**, **Owner and
  on-fire action**, **Archive feed**. "Mark all 4 cards fixed?", "Silence
  everything in store-5xx?" and "Archive store-5xx?" each ask first, then call
  `resolveAll`, `silenceAll(…, null)` and `archive`. The filter row turns into
  a checked `menuitemcheckbox`.

This proves the panel, not the store or the wire.

### Silence a card, then Unsilence it (added 2026-12-16)

Mount `AlertMessageRow` (`components/AlertMessageRow.tsx:500`) with `{entry,
room, alerts, canAct:true, nameFor, onDiscuss}`, where `alerts.feeds` lists the
feed and `silence` / `unsilence` re-render the row with the new `entry.alert`.
Both hosts (`n1216-alert-silence`): the pill reads **Firing**; the Silence
menu's **For 4 hours** calls `silence("ops", feed, trigger, <now + 4 h>)`; the
pill reads "Silenced until <time>" with "Silenced by Kyle" and **Unsilence**,
which brings back **Firing**. **Until it clears (I fixed it)** passes `null` and
reads "Silenced until it clears".

What a silence sends (2026-12-17, both hosts, the real `AlertsStore.silence` over a
scripted answer, `n1217-silence-api`): a `POST` to the trigger's `/silence` with
`{"until":null}` or the end time, then the card updates and the board reloads. A
404 changes nothing and reaches the card as a refusal. A real store was not driven.

### Hide the ringing strip (added 2026-12-17)

The strip at the top of a channel with a ringing alert has a × named **Dismiss this
strip**. It opens a menu with two choices (`AlertStrip.tsx:94-187`):

- **Dismiss until it fires again** hides the strip here; the alert stays open for
  everyone. It comes back when that feed fires again (`om.chat.alertStripDismissed`).
- **Never show at the top** turns the strip off on this device
  (`om.chat.alertStripOff`). Turn it back on in Settings → Notifications.

Open `shell-fixture.html?view=room` without `alerts=quiet`. The menu and its two
calls were driven 2026-12-17 on both hosts, and the store's own memory of each
choice run as a module (`n1217-strip-calls`). The fixture's store does not hide the
strip, so seeing it go needs the real store.

**Product gap (2026-12-17, both hosts):** the menu has no background, border or
shadow, so its text runs over the messages and the dock icons behind it. The only
style for `.alert-strip-menu` is a width and padding (`shared/alerts.css:470`), while
the alert card's own menu sets a surface (`.alert-menu`, `:832`). `Popover` draws none
by itself.

### Create and convert a feed (added 2026-12-16)

- `AlertCreateDialog` is pure props (`{roomLabel, canAlarm, onCreate,
  onClose}`). Both hosts (`n1216-alert-create-convert`): no textarea and no
  "Notes"; **Create Ring** sends `{name, class:"alarm",
  actionLine:"investigate"}`; **Log** then **Create Log** sends `{name,
  class:"diagnostic"}`; with `canAlarm:false` the Ring radio is disabled.
- `settings/ConvertChannelHost.tsx` needs `socialConfig()`, `roomLabel`,
  `alerts.hasLiveFeedFor` and `alerts.create`, plus a `window.fetch` stub for
  `/rooms/<id>/webhooks`. With no webhooks it shows the create form. **Create
  webhook** runs `POST` webhook, `alerts.create`, then the binding `PATCH`.
  While the `PATCH` was held the form stayed whole and the button read
  "Creating..."; on release it was replaced by the webhook URL in one step.

### The convert dialog: refusal and layout (added 2026-12-18)

`ConvertChannelHost` mounted on both hosts (`n1218c-convert-refusal-and-title`,
`INIT mount-helper,n1216-mounts`). With `alerts.hasLiveFeedFor` answering true
the dialog shows only "#ops is already an alert channel. Add alerts from its
Alerts tab, or bind more webhooks on the channel's Webhooks page." and no form.
With false (and `__stubFetch()`), the create form opens in a 480 px dialog, and
a very long channel name keeps the title on one clipped line with a "Convert to
alerts" tooltip. The Shell's door (`openConvertToAlerts`) is inert in the
fixture; its recorded call is in "Convert to alerts is hidden on an alert
channel" above.

### An acked or silenced card (added 2026-12-18)

`__mountAlertRow("open")` then `__vrender` with a changed `alert`, both hosts
(`n1218c-alert-acked-release`). Acked by `u-dax`: the pill reads **Dax is on
it**, **I'm on it** is gone, **Silence** and **More actions** stay; the `⋯`
menu lists **Discuss**, **Release task** ("Hand it back: it rings again") and
**Mark fixed (close now)**, and **Release task** calls
`release("ops", "alf_crit", "t2")`. Silenced by you: the pill reads "silenced
until it clears", the line "Silenced by Kyle", **Unsilence** shows, and the
`⋯` menu is gone.

### The kv line wraps; Show more (added 2026-12-18)

Both hosts (`n1218c-alert-kv-wrap-show-more`). A card with four kv fields and a
12-line description: the four cells sit on one line at full width and wrap
onto two or more at 200 px. The description is clamped with **Show more**
(`aria-expanded="false"`), which becomes **Show less** (`"true"`) when pressed.

### The Alerts page, mounted alone (added 2026-12-26)

`AlertsPage.tsx:119-293`, `:394-583`, `n1226-alerts-page`, both hosts, over a stand-in
alert store. It groups feeds as **Needs you**, **Quiet** and **Log feeds**; **By
channel** regroups them under each channel. **Filter feeds** with no match reads "No
feed matches that filter." **How alerts work** explains Ring and Log. When the read
fails with no feeds, "Alerts didn't load" shows the reason and **Try again**, which
refreshes. The route `#/alerts` still has no fixture view.

### When claiming an alert fails (added 2026-12-27)

`AlertStrip.tsx:84`, `Shell.tsx:991`, `n1227d-claim-refused`, `/rooms/`. The strip shows
the reason, or "Claiming failed. Try again." when there is none, and its button works
again. The Alt+O chord toasts "Claiming failed: …" instead.

### When an alert action fails (added 2026-12-27)

`AlertsPanel.tsx:144-250`, `n1227c-alerts-panel-failures`, both hosts, mounted alone
over a stand-in store. **Mute** that fails without a reason reads "The action failed.
Try again." **Mark all fixed** asks "Mark all 2 cards fixed?"; a partial result reads
"Marked 1 of 2 fixed; 1 failed. Try again for the rest." A channel with no feed reads
"No alert feed in this channel yet."

## Gotchas

- **The `notesForRoom` crash is gone on both hosts.** Since `6945438c` nothing
  calls `notesForRoom`, so the `/chat/` `alertsStub` lacking it no longer
  blanks `?policy=off` or `?view=room` (2026-12-02, no init script: 21 and 16
  rows). The step runner's `init/alerts-notes.js` is no longer needed.
- **`surface=alert-card` mounts late.** Wait about 3.5 s, then for **I'm on
  it**, before asserting the rest. **Discuss** is behind `⋯` since
  `158ea9dd`, so it is no longer a mount signal.
- Do not look for the old `Alerts: N feeds are ringing` beacon or caption a
  frame with its count. It has not rendered since `dc6a9a47`; the board's two
  seeded rows are the only feed list in the fixture.
- **I'm on it** on the strip changes nothing in the fixture, and **New alert...**
  opens no create dialog. Both are fixture no-ops. Prove the controls render;
  claiming and creating need a daemon lane. Live verification pending.
- `#/alerts` (all servers) has no fixture `?view=`. Mount the page instead (The
  Alerts page, mounted alone). One server's page opens from its **Alerts** row.
- Without `alerts=quiet` the strip shifts every surface below it. That is why
  the other guides add it.
- **The shell fixtures style alerts since `27156df5`.** They load
  `shared/alerts.css` through `src/app-styles.ts`, like the apps. Under
  `alerts=board` the strip reads `display: flex`, padding `7px 12px` and a
  tinted band on both hosts (2026-11-26). Frames from before `27156df5` showed
  the strip and board as unstyled text; do not compare against them.
- **`?panel=alerts` reads "Alerts could not load" on both hosts** (corrected
  2026-12-16). It is the
  channel's Alerts tab (`AlertsPanel.tsx`, mounted at `RightPanels.tsx:455-465`
  and opened in the product by `session.openAlertsTab`). The fixture's
  plain-object `alertsStub` (`shell-fixture.tsx:1657`) lacks members the
  panel reads, among them `feedViewClaimed`, `selectedFeedId`,
  `setSelectedFeed`, `tapeFeedFilter` and `setTapeFeedFilter`. Which one throws
  first was not isolated. Until `5dcb1a7d` made the tab a lazy surface this
  blanked the whole page; now the channel stays up (16 rows) and the panel
  shows "Your conversation is still connected. This surface can be loaded
  again." with **Try again** and **Reload OM Chat**. Prove the panel by mounting
  it alone, above. Since `158ea9dd` and
  `5dcb1a7d` the tab is lazy (`lazy-surfaces.tsx`) and grouped:
  - **Needs someone**, **Being handled** and **Fixed, waiting to clear**
    (`AlertsPanel.tsx:58-61`);
  - a collapsed **Cleared this week**;
  - a gear menu with **Silence everything here until it clears**, **Mark all
    fixed (N)** (with a confirm), **Show only this feed in the chat**, mute,
    **Owner and on-fire action** and **Archive feed**.

  All of that is source only.
- **The board popover starts `visibility: hidden` until it has measured its
  anchor.** A role query fired right after load finds nothing. Wait about a
  second, or poll for the **Alerts board** dialog's computed visibility.

### Verification record

**Last verified:** 2026-12-29 (nightly maintenance). **Product commit:** `d311d7da` (GitLab origin/main; rooms-client 0.131.0, built from its release commit; seven commits past the previous record). **Scope:** New on `/rooms/`: a server's own Alerts page, its sections, its phone form, an alert category leaving the list, and the row that disagrees with its page (`n1229-alerts-*`, `n1229-server-alerts-sections`, `n1229f-alerts-row-vs-page`). On `/chat/` only the route and its page. The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-28 apart from random values, dates, timing and the changes this guide now describes. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261229/r1/`.

**Previous record:** 2026-12-28 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-27 apart from random values, dates and timing. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261228/r1/`.

**Previous record:** 2026-12-27 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** New: failed alert actions on both hosts (`n1227c-alerts-panel-failures`) and a failed claim on `/rooms/` (`n1227d-claim-refused`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-26 apart from random values, dates and timing. **Limitations:** the new steps ran on recorded stubs, not a store or daemon. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261227/r1/`.

**Previous record:** 2026-12-26 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** New on both hosts: the Alerts page mounted alone (`n1226-alerts-page`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-25 apart from random values, dates and timing. **Limitations:** the new steps ran on recorded stubs, not a store or daemon. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261226/r1/`.

**Previous record:** 2026-12-25 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; three commits past `3e0ac28e`). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-24 apart from random values, timing and the differences named in the README pass note. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261225/r1/`.

**Previous record:** 2026-12-24 (nightly maintenance). **Product commit:** `3e0ac28e` (GitLab origin/main; rooms-client 0.127.0; one Helm commit past `24f28b9b`). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195, run-owned lanes), because the Aside CLI could not connect to its local daemon: 835 block runs, every block of this guide included. Against 2026-12-23 no step failed; the nine readings that differed are random stand-in values, sampled panel-exit frames and other timings. Two blocks that first misread while three streams ran together matched when re-run alone. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261224/r1/`.

**Previous record:** 2026-12-23 (nightly maintenance). **Product commit:** `24f28b9b` (GitLab origin/main; rooms-client 0.127.0; 11 commits past `6abe757d`). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 to 18193, `/chat/` 18194 and 18195, openscape 18196, run-owned lanes), because the Aside CLI could not reach its local daemon: 786 block runs, every block of this guide included. Against 2026-12-21 and 2026-12-22 no step failed for a product reason; blocks whose readings differed under load, or that the Chat Wrapped banner covered, matched when re-run alone without the banner, or differed only in random ids, sampled exit frames and timings. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261223/r1/`.

**Previous record:** 2026-12-21 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-20 pass). **Scope:** New on both hosts: the Convert to alerts result step on a mounted `ConvertChannelHost` (`n1221-convert-result`), and on `/rooms/` the ⋯ menu's **Convert to alerts...** calling `openConvertToAlerts("ops")` (`n1221-convert-menu-door`), driven on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18187, `/chat/` 18188, run-owned lanes), because `aside guide` reported a newer CLI, which only the operator updates. **Limitations:** stub sessions and recorded calls, so the proofs cover what the app shows and calls, not the wire. The webhook, feed and binding calls are answered by `__stubFetch()`. Also the full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes): 732 block runs, every block of this guide included; against 2026-12-20 no step failed for a product reason. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261221/r1/`.

**Previous record:** 2026-12-20 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-19 pass). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes), because `aside guide` reported a newer CLI, which only the operator updates: 720 block runs, every block of this guide included. Against 2026-12-19 no step failed for a product reason. Three `n1218c` blocks logged `unknown verb: VIEWPORT` because the line sat after `OPEN`. The default viewport is the same, so their readings stand, and the line is dropped from next night's streams. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261220/r1/`.

**Previous record:** 2026-12-19 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-18 pass). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes), because Aside could not inspect its windows all night: 706 block runs, every block of this guide included. Blocks whose page did not boot under load were re-run alone. Against 2026-12-18 and 2026-12-17 no step newly failed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261219/r1/`.

**Previous record:** 2026-12-18 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-17 pass). **Scope:** New (both hosts unless the section says otherwise): the convert dialog's refusal and layout, acked and silenced cards, the kv wrap and **Show more**. The full scripted re-drive, driven in Aside for the first time (`aside repl` through the step translator `vomc-tools/aside/aside-run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes, storage cleared per block). Every block ran, including those of this guide; the 13 blocks that need a network route or a file upload ran on agent-browser. Against 2026-12-17 no step newly failed. **Limitations:** the new proofs use stub sessions, mounted components and recorded calls, so they cover what the app shows and calls, not the wire. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261218/r1/`.

**Previous record:** 2026-12-17 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; one commit past `3d43e5a7`, which adds `/compact`). **Scope:** New: the menu that hides the ringing strip, with a product gap (it has no background), and what a silence sends, both hosts. Two old lines about the dock's **Alerts** door are corrected. Also the full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186, `/chat/` 18187, openscape 18188, run-owned lanes): all 546 block runs finished, including every block that belongs to this guide, with no new failing step against 2026-12-16. **Limitations:** the new proofs use stub sessions, stores and fetch answers, so they cover what the app shows and sends, not the wire. The others are unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261217/r1/`.

**Previous record:** 2026-12-16 (nightly maintenance). **Product commit:** `3d43e5a7` (GitLab origin/main; rooms-client 0.127.0; one commit past `fc7e2301`, a Docker base-image digest with no source change). **Scope:** The Alerts tab's panel, the Silence and **Unsilence** card, and the create and convert dialogs were mounted with stub stores on both hosts; the Log feed peek too; the `?panel=alerts` note is corrected. Also the full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186, `/chat/` 18187, openscape 18188, run-owned lanes): all 459 block runs finished, including every block of this guide, and matched the 2026-12-15 logs step by step apart from last night's load failures, random stand-in values and sampled panel states. **Limitations:** A real alerts store and the dialogs' own doors. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261216/r1/`.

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

**Previous record:** 2026-12-02 (nightly maintenance). **Product commit:** `f72bacbc` (GitLab origin/main; 34 commits past `84f91cfb`: the channel topic in the header replacing alert Notes, custom emoji pictures, origin card, drawing in the box, compress and convert, Manage Emojis, DM message links, the stale lazy-surface copy). **Scope:** New tonight: the header Notes line is gone on both hosts and both header kinds, and `?policy=off`/`?view=room` mount on `/chat/` with no init script; the strip and the sidebar sub-row read `store-5xx` without `· check pods`; the Webhooks Ring dialog has no Notes box and saves "investigate" (re-drive, both hosts). The rest by the re-drive. **Limitations:** create and convert dialogs unreachable on the fixtures. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261202/r1/`.

**Previous record:** 2026-12-01 (nightly maintenance). **Product commit:** `84f91cfb` (GitLab origin/main; 13 commits past `49bc8c00`: custom server emojis, alert header Notes in both header kinds, the topic list's Resolved view, the Board article card). **Scope:** the scripted re-drive, plus new tonight on both hosts: header Notes on a `ChatPane` channel and a `TopicListView` channel through a shim-seeded `notesForRoom`, and on `/rooms/` Ring before Log through the real `AlertsStore` and the Log card resolution line on the card gallery. `?policy=off` and `?view=room` mount on `/rooms/` with no init script; both blank on `/chat/` without it. **Limitations:** rooms past a truncated board, the read gate and edit survival are unit-tested only; an auto-cleared Log card has no gallery seed. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261201/r1/`.

**Previous record:** 2026-11-30 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; no commits past the 2026-11-29 pass). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-29 logs at the same tree: apart from timing samples and date drift, no step that passed then fails now. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261130/r1/`.

**Previous record:** 2026-11-29 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; no commits past the 2026-11-28 pass). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-28 logs at the same tree: apart from timing samples, date drift and last night's fixed steps, every step gave the same result. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261129/r1/`.

**Previous record:** 2026-11-28 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; 12 commits past `5acbd605`). **Scope:** new tonight on `/rooms/`: the card's one-line kv at 1440 and 390; the Ring/Log switch is proved in settings-and-appearance.md; the Convert result step is source only. Then the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, with the `notesForRoom` init script on every session. Every step was compared mechanically with the 2026-11-27 logs at `5acbd605`; apart from timing, dates and the blocks that crashed then on the `notesForRoom` fixture bug, every step gave the same result, so no regression came from the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261128/r1/`.

**Previous record:** 2026-11-27 (nightly maintenance). **Product commit:** `5acbd605` (GitLab origin/main; rooms-client 0.125.0; 27 commits past `0f3fd22c`). **Scope:** new tonight: on `/rooms/` the card gallery's Firing card with **I'm on it**, **Silence**, **More actions** and a summary, its `⋯` menu (**Discuss**, **Mark fixed (close now)**), the **Silence this alert for everyone** menu, and **Graph in Prometheus** with two panels; on both hosts `?policy=off&alerts=board` with the init script: the header **Alert feeds** chips and a seeded **Notes:** line. Found: every `ChatPane` channel route blanks without the init script. Then the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, with a `notesForRoom` init script on every session (see alerts.md, Gotchas). Every block a judge flagged was re-run alone on this tree and on a baseline worktree at `0f3fd22c` (18189/18190); the results matched, so no regression came from the delta. **Limitations:** **Unsilence**, the silenced and acked faces, the grouped Alerts tab, the Notes box and the convert form stay pending; verbs have no effect on the gallery. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261127/r1/`.

**Previous record:** 2026-11-26 (nightly maintenance). **Product commit:** `0f3fd22c` (GitLab origin/main; rooms-client 0.125.0; 7 commits past `557ee9ed`). **Scope:** new tonight on both hosts: **Convert to alerts...** left out of the `#ops` header and row menus with `alerts.hasLiveFeedFor` stubbed, kept on `#signals`; the dock **Alerts** door appearing under the same stub; the strip styled with no injection since `27156df5`. Then the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time; two read-only judges compared every result with its expectation and each flagged block was re-run alone. **Limitations:** the convert dialog is unreachable on the fixtures; the dock door's panel was not opened (it blanks the shell). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261126/r1/`.

**Previous record:** 2026-11-25 (nightly maintenance). **Product commit:** `557ee9ed` (GitLab origin/main; rooms-client 0.125.0; 11 commits past `9c697d6e`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time; every failing step was re-run alone and compared with this guide. This guide's source did not change in the delta. **Limitations:** the strip's third control is an icon-only **Dismiss this strip**. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261125/r1/`.

**Previous record:** 2026-11-24 (nightly maintenance). **Product commit:** `9c697d6e` (GitLab origin/main; rooms-client 0.125.0; 22 commits past `4b6f42b4`). **Scope:** the scripted core-path re-drive of this guide's recipes (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world); every failed or disagreeing step was re-run alone. This guide's source did not change in the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261124/r1/`.

**Previous record:** 2026-11-22 (nightly maintenance). **Product commit:** `4b6f42b4` (GitLab origin/main; rooms-client 0.124.0; one commit past `84e88e56`). **Scope:** `/rooms/` (18186): the strip **store-5xx · check pods** with **I'm on it**, **Open** and **Dismiss this strip**; `alerts=quiet` removing it; the board (Ring store-5xx, Log relay-latency, **New alert...**, **All alerts**); the ringing sidebar row and the category's **1 ringing** on one line; the alert card gallery. Both hosts: the board's feed peek with a seeded series (30 bars, "67% answered · 3 open · 4m to ack"). `/chat/` (18187): the board and the ringing row. **Limitations:** `panel=alerts`, the claim effect and the category alert mark were not driven. `alerts=amber` showed the same strip text. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261122/r1/`.

**Previous record:** 2026-11-20 (nightly maintenance). **Product commit:** `7e3f0cde` (GitLab origin/main; rooms-client 0.122.0; 16 commits past `12f1ea24`). **Scope:** `/rooms/` (18193), `?view=room&alerts=board`: with **Desk** collapsed the header reads **1 ringing**, and `.category-separator-count` computes `white-space: nowrap`, `flex-shrink: 0` and one 13.2 px line. The board and gallery routes mounted in the route smoke on both hosts. **Limitations:** no category name long enough to squeeze the count; the count was not measured on `/chat/`; the strip, board and card buttons were not pressed tonight. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261120/r1/` (frame 16).

**Previous record:** 2026-11-19 (nightly maintenance). **Product commit:** `12f1ea24` (GitLab origin/main; rooms-client 0.120.0; 12 commits past `c19e2f70`). **Scope:** `/rooms/` (18191) and `/chat/` (18192), with no init script, `view=room&alerts=board`. Both hosts show the `#ops` feed sub-row **store-5xx · check pods** inside **Desk**, with no `[data-alerts-group]`. Collapsed, Desk reads **1 ringing**. With the category stubs and the session-capture shim, **Mark as alert category** on Desk wrote `alert:true` and painted `.category-alerts-mark` on both hosts. **Limitations:** the mark comes from a stubbed `categoriesFor`/`setSpaceCategories`, not a store, and a store-side rename or delete by another viewer was not driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261119/r1/` (frames 06, 07, 09).

**Previous record:** 2026-11-16 (nightly maintenance). **Product commit:** `96644a29` (GitLab origin/main; rooms-client 0.118.0; unchanged since the 2026-11-15 pass). **Scope:** `/rooms/` (18177) and `/chat/` (18178), people stub and session-capture shim: `view=room&alerts=board` → hover **Ring store-5xx** → dialog **store-5xx at a glance**. Bare, it reads **store-5xx**, **Ring**, **3 open** with no chart (`/rooms/`). With a seeded 30-point series it shows 30 bars and "67% answered · 3 open · 4m to ack" on both hosts. The route smoke still finds `?panel=alerts` blank on both hosts. **Limitations:** the series is a seed, not daemon data; the Log trend line and the per-bar hover title were not driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261116/r1/` (frames 01, 02).

**Previous record:** 2026-11-09 (nightly maintenance). **Product commit:** `82390825` (GitLab origin/main; rooms-client 0.114.0; 49 commits past `08fe407b`). **Scope:** `/rooms/` and `/chat/` `view=room&alerts=board`, with the people stub: dialog **Alerts board** on both hosts; `[data-alerts-group]` count 1 on `/rooms/` and 0 on `/chat/` (the `/chat/` `alertsStub` has no `lastRefreshedAt`). **Limitations:** no daemon feeds. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261109/r1/`.

**Previous record:** 2026-11-08 (nightly maintenance). **Product commit:** `08fe407b` (GitLab origin/main; rooms-client 0.112.0; unchanged since the 2026-11-07 pass). **Scope:** `/rooms/` (18183) `view=room`: the strip (`store-5xx`); `alerts=board`: the automatic **Alerts** group (new). `/chat/` (18184): no group under `alerts=board`, because the cloud stub lacks `lastRefreshedAt`. **Limitations:** `panel=alerts` still renders blank on both hosts (carried). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261108/r1/`.

**Previous record:** 2026-11-07 (nightly maintenance). **Product commit:** `08fe407b` (GitLab origin/main; rooms-client 0.112.0; 89 commits past `ea399e62`). **Scope:** `/rooms/` (18180) and `/chat/` (18181) `alerts=board`: the strip **store-5xx · check pods**. **Limitations:** `panel=alerts` still blank on both hosts. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261107/r1/`.

**Previous record:** 2026-11-06 (nightly maintenance). **Product commit:** `ea399e62` (GitLab origin/main; rooms-client 0.111.0; 74 commits past `873a57ce`). **Scope:** `/rooms/` (18180) and `/chat/` (18181) `alerts=board`: the strip **store-5xx · check pods**. **Limitations:** `panel=alerts` still blank on both hosts. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261106/r1/`.

**Previous record:** 2026-11-04 (nightly maintenance). **Product commit:** `ce14d4ba` (GitLab origin/main; rooms-client 0.109.1; 16 commits past `ba4389e7`). **Scope:** `/rooms/` (18160) `?view=room&alerts=board` shows `store-5xx`; the route smoke mounted every alerts route except the carried blank `?panel=alerts` (both hosts). **Limitations:** the tape card was not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261104/r1/` (`smoke/`).

**Previous record:** 2026-11-03 (nightly maintenance). **Product commit:** `ba4389e7` (GitLab origin/main; rooms-client 0.108.0; one CI-only commit past `3f8f24bc`). **Scope:** `/rooms/` (18143) and `/chat/` (18144): the firing strip **store-5xx · check pods** with **I'm on it** and **Open**; `alerts=board` → **Alerts board**; `alerts=amber`; the `alert-card` gallery with **Discuss**, **I'm on it**, **Mark fixed** and **Flag noisy**. **Limitations:** `?panel=alerts` is still blank on both hosts. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261103/r1/` (`al-*`).

**Previous record:** 2026-11-02 (scheduled maintenance). **Product commit:** `3f8f24bc` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18141): `view=room` strip **store-5xx · check pods**; `alerts=board` → dialog **Alerts board** with **All alerts**; `surface=alert-card` **Discuss**, **I'm on it**, **Mark fixed**, **Flag noisy** after a 2.5 s mount. `/chat/` (18142): `alerts=board` → **Alerts board**. **Limitations:** `?panel=alerts` still blanks the shell (`#root` empty at 3 s). Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261102/r1/`.

**Previous record:** 2026-11-02 (nightly maintenance). **Product commit:** `3f8f24bc` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18137): `view=room` strip **store-5xx · check pods** (with `alerts.css` injected); `alerts=board` → **Alerts board** on both hosts; `fixture.html?surface=alert-card` → **Discuss**, **I'm on it**, **Mark fixed**, **Flag noisy**. **Limitations:** `?panel=alerts` still blanks the shell on both hosts (load smoke). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261102/r1/`.

**Previous record:** 2026-11-01 (nightly maintenance). **Product commit:** `936f5b64` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18137): `?view=room` strip **store-5xx · check pods** with **I'm on it** and **Open**; `alerts=board` → the **Alerts board** dialog; `fixture.html?surface=alert-card` → the card with **Discuss**, **I'm on it**, **Mark fixed** and **Flag noisy**. `/chat/` (18138): the strip and the board. `?panel=alerts` still blanks the shell on both (smoke). **Limitations:** claim, create, the alerts home and the dock door stay pending; the strip and board remain unstyled in the fixture. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261101/r1/` (`alerts-01` to `alerts-03`, `chat-12`).

**Previous record:** 2026-10-31 (nightly maintenance). **Product commit:** `936f5b64` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18135): `?view=room` strip **store-5xx · check pods** with **I'm on it** and **Open**; `?alerts=board` → dialog **Alerts board** (Ring store-5xx 3 #ops, Log relay-latency #ops, **New alert...**, **All alerts**); `fixture.html?surface=alert-card` → **Discuss**, **I'm on it**, **Mark fixed**, **Flag noisy**. `/chat/` (18136): the strip and the board. `?panel=alerts` still blanks the shell on both (smoke). **Limitations:** Claim and create effects, the dock **Alerts** door, `#/alerts` and the unstyled strip (no `alerts.css` in the fixtures). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261031/r1/`.

**Previous record:** 2026-10-30 (scheduled maintenance). **Product commit:** `47cb13bf` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/`: strip `store-5xx · check pods` with **I'm on it**; `alerts=board` **Alerts board** with **Ring store-5xx…**, **Log relay-latency#ops**, **New alert...** and **All alerts**; `fixture.html?surface=alert-card` **Discuss**, **I'm on it**, **Mark fixed**, **Flag noisy**. `/chat/`: strip and board. On neither host does any element carry an `Alerts:` name, so the beacon sub-feature was rewritten from `dc6a9a47`. **Limitations:** The dock **Alerts** door needs a channel with a live feed. Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261030/r1/` (frames 46-47).

**Previous record:** 2026-10-29 (nightly maintenance). **Product commit:** `cdfb1b0f` (origin/main; rooms-client 0.108.0). **Scope:** `?view=room&alerts=board` showed the strip `store-5xx · check pods` and the board with **Ring store-5xx**, **Log relay-latency**, **New alert...** and **All alerts**, on `/rooms/` and `/chat/`. On `/chat/` the board is an `aside` named **Alerts board**; that name is not in `innerText`, so a text search for it misses. Query the label. **Limitations:** Claim, create and the alerts home are fixture no-ops; the fixture stylesheet gap still applies. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261029/r1/` (frames 04, 33, 62).

**Previous record:** 2026-10-28 (nightly maintenance). **Product commit:** `2dd7aad1` (origin/main). **Scope:** `?view=room&alerts=board` showed the strip `store-5xx · check pods` and the **Alerts board** dialog with **Ring store-5xx**, **Log relay-latency**, **New alert...** and **All alerts**. **Limitations:** `surface=alert-card`, claiming, creation and the alerts home were not driven; the fixture still lacks `alerts.css`. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261028/r1/` (frame 17).

**Previous record:** 2026-10-27. **Product commit:** `6c15b0fb286e9dc1b6cb130c9c97cd7e0afa9254` (origin/main). **Scope:** `alerts=board` showed the strip `store-5xx · check pods` and, once measured, the **Alerts board** dialog with **Ring store-5xx 3 open, nobody on it #ops83d ago**, **Log relay-latency#ops**, **New alert...** and **All alerts**. `surface=alert-card` showed Discuss / I'm on it / Mark fixed / Flag noisy. **Limitations:** Claiming, feed creation, the alerts home page and real delivery remain fixture no-ops or pending. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261027/r01/` (frame 26). Previous record: 2026-10-26 at `5820fbea`.
