# Red alerts, deploy log and channel type

A manager can give a channel a type. **Red alerts** is a chat with a button that
pages people. **Deploy log** shows posts as a list of what went live.
**Off-days** reads posts as away notes; see [away-notes.md](away-notes.md).

## Sub-features

- **Channel type** in Channel Settings, Overview (`ChannelSettings.tsx:245-282`):
  Normal, Red alerts, Deploy log, Off-days. A server has one red-alerts channel.
- **Page people** (`PagePeoplePanel.tsx`): one sentence, taken from the message
  box, and the people to page. It goes to their phones even if they muted the
  channel.
- **The red card** in the tape (`RedAlertCard.tsx`): who paged whom, **I'm on it**,
  **Not on it any more**, **Mark fixed**.
- **The red bar** over other views (`RedAlertBar.tsx`), for the paged people and
  the person who raised it: **I'm on it**, **Open**, and hide on this device.
- **The deploy log** (`DeployLogView.tsx`): days, service, where it went, changes,
  short links, notes, replies, **Find a service**, and a two-field box to log one.
- **Rows that keep their place** above the sidebar list (`Sidebar.tsx:1692-1829`):
  red alerts reads "no outage" or the alert's title and age. The deploy row reads
  "last deploy price-relay, 2m".

## How to get to it (user POV)

Open Channel Settings, **Overview**, and pick a **Channel type**.

In the red-alerts channel, type what is wrong, press **Page people**, pick them
and send. The people you paged see a bar at the top of the app and press **I'm on
it**. When it is over, press **Mark fixed** on the card.

In the deploy channel, fill in **Service** and **What changed** and press Enter.
**Write a message** switches to a normal message box.

## Driving it with control-om-chat

`/rooms/` has red-alert scenes (`red=open|acked|none`, with `people=few` and
`page=refused|limited`):

```bash
control-om-chat doctor
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=room&red=open')"
agent-browser click '[data-red-alert-card] [data-red-alert-claim]'   # "On it", "kyle is on it", Not on it any more
agent-browser click '[data-red-alert-fix]'                            # "Fixed by kyle", no buttons
```

- **Page people** with nobody picked reads "Pick at least one person". With two
  it reads "Page dana and lee". After sending, the panel closes, the message box
  is empty and the card stands in the tape.
- **Refusals** read "Nobody was paged: dana and lee cannot see this channel." and
  "Nobody was paged: too many pages in a short time. Try again at <time>." With
  the panel closed the same words come as a toast.
- **The people list** has its own states: "Loading people...", "Could not load the
  people here." with **Try again**, and "Nobody here has that name."
- **A claim the server refuses** is put back, with a toast: "Could not claim the
  alert: ...".
- **The deploy log** has no scene. Seed `__om.channelKind = (r) => r === "ops" ?
  "deploy-log" : null` and the room's entries. Also set `__om.roomLastMessage =
  () => null`: the sidebar row reads that preview, and the fixture's stand-in for
  it crashes the whole page to black.
- **Channel type** runs on `settings-fixture.html?host=channel&page=overview&perms=owner`
  with `channelKindSupported`, `channelKind`, `roomOfKind` and `setChannelKind`
  stubbed. To make it repaint, press **Access** and answer **Keep editing**. A
  second red-alerts channel is refused with "#macro is the red-alerts channel of
  this server. Set it to Normal first."

Recipes: `run-artifacts/vomc-tools/steps-n1229c.txt`.

## Gotchas

- **Known gap: an empty deploy log points at a box that may not be there.** It
  says "No deployments yet. Post the first one in the box below." to people who
  cannot post and see no box (`DeployLogView.tsx:1084`, driven 2026-12-29).
- **Known gap: a red card can show two dead buttons.** When the card's alert is
  not in the live list, **I'm on it** and **Mark fixed** are disabled and nothing
  says why (`RedAlertCard.tsx`, `n1229f-red-card-unlisted`).
- A red-alerts channel has no ringing strip and no **Alert feeds** chips. That is
  by design (`AlertStrip.tsx:24-31`, `ChatPane.tsx:1375`).
- `/chat/` has no `red=` scenes. There, only the store's refusals, the deploy log
  and **Channel type** were driven.
- No page reached a phone and no store kept a type in these runs.

### Verification record

**Last verified:** 2026-12-29 (nightly maintenance, first pass). **Product commit:** `d311d7da` (GitLab origin/main; rooms-client 0.131.0, built from its release commit). **Scope:** `/rooms/`: the card, paging and its refusals, the people list's states, the bar, the channel type and the fixed rows. Both hosts: the deploy log's rows, states and box, the store's refused verbs and the deploy row. **Limitations:** scripted scenes and stubs; the deploy log's loading skeleton was not driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261229/r1/`.
