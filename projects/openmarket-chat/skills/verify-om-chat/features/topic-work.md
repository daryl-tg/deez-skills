# Topic column and topic work

On a wide window the topic list is a column beside the conversation. A channel
can also track who is on each topic: people take a topic, mark it solved, and
someone else checks it and closes it.

## Sub-features

**The column** (`TopicColumn.tsx`)

- It depends on the width of the centre, not of the window. Under 680 px you get
  the older page with cards and filter chips. From 680 px it is a narrow column,
  from 860 px a wide one (`TopicColumn.tsx:33-45`).
- **Find a topic** filters the rows. Escape clears it.
- Tabs **For you**, **All N** and **Resolved** (**Closed** when topic work is on).
  Sort is **Recent**, **Unread first** or **A to Z**.
- Rows are grouped: Needs you, Today, This week, Earlier this month, No message
  for 30 days. The last two start folded. **Clean up** sits on the last one
  (desktop only).
- With no topic open, the right side reads "Pick a topic".

**Topic work** (`TopicWorkBar.tsx`, `TopicBoard.tsx`, `TopicWorkMenu.tsx`)

- The **Needs someone** switch in Channel Settings turns it on.
- **Needs someone N** at the top of the column opens a board: **Check these**,
  then **Nobody on it yet**, longest wait first, then a folded "Older topics
  without a name".
- A bar above the message box moves the topic along: **I'm on it**, **Join**,
  **Mark solved**, **Undo**, **Verify and close**, **Not fixed**, **Reopen**.
- The topic's menu adds **Ask someone else...** and **Close without a fix**.
- The tape gets quiet lines such as "kyle is on it".
- A solved topic closes by itself after 7 days.

## How to get to it (user POV)

Open a channel's topics (**Topics** in the header, or **Find a topic** under the
channel in the sidebar). Press a row to read it; the column stays.

In a channel with topic work, press **Needs someone** to see what is waiting and
**I'm on it** to take one. When it is done, press **Mark solved** above the
message box. Someone else presses **Verify and close**, or **Not fixed** and
says what is still wrong.

## Driving it with control-om-chat

```bash
control-om-chat doctor
# plain column
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=topics&alerts=quiet')"
#   [data-topic-column] = wide|narrow; [data-topic-tab]; [data-topic-sort]; [data-topic-filter]; [data-topic-rest]
# with topic work: 15 open, 3 closed, 2 to check, 4 needing someone, 3 older
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=topics&topicwork=1&alerts=quiet')"
agent-browser click '[data-topic-needs]'
#   [data-topic-board-row] rows; "Show 1 new" is [data-topic-board-arrived]
```

What was read on both hosts:

- **Widths**: a 1440 px window gives the wide column, 1100 px (centre 788) the
  narrow one, 900 px (centre 588) the page with cards.
- **Board**: a row you take keeps its place and reads "You're on it · now" with
  **Undo**, and the count drops from 4 to 3. A topic that arrives while you look
  waits behind **Show 1 new**.
- **Bar**: a double press on **I'm on it** takes the topic once and does not also
  mark it solved. After **Mark solved** it reads "You marked it solved. Closes by
  itself on 5 Jan." with **Undo**.
- **Not fixed** opens the topic with the message box focused and asking "What is
  still wrong?".
- **A refusal** shows in the row or the bar, "Somebody changed this topic first".
  In Channel Settings it shows under the switch and the switch stays on.
- **Drafts** read "Draft" and offer no **I'm on it**.
- **Phone** (390 px): the page form, with **Needs someone** and a board page that
  has a way back.
- **Clean up** opens the **Clean up topics** sheet on `/rooms/`. `/chat/` has no
  such button.

Recipes: `run-artifacts/vomc-tools/steps-n1229b.txt`, `n1229f-board-arrival`,
`n1229f-switch-refused`.

## Gotchas

- `[data-topic-view-filter]`, `[data-topic-shelf-row]` and "6 open · 13 resolved"
  belong to the page form. At 1440x900 they do not exist. To read them, use a
  900 px window or a phone.
- An arrival on the board needs a topic added to the live inbox plus a version
  bump. Changing the scene's array alone shows nothing.
- `/chat/` does not record the message that **Ask someone else...** sends. On
  `/rooms/` it is `om://user/<id> can you take this?`.
- The scene answers every write itself. No store took, solved or closed a topic
  in these runs. The 7 day close is the server's work and is not proved.
- A board row for a deleted or merged topic ("This topic is not available any
  more", `TopicBoard.tsx:298-317`) was not driven.
- A column row's actions button only takes a click after the pointer is over the
  row, and only when the row's group is unfolded. Hover the row first.
- `[aria-label^='Resolve ']` also matches a button on each column row. Scope the
  resolve dialog's selectors to `[role=dialog]`.

### Verification record

**Last verified:** 2026-12-29 (nightly maintenance, first pass). **Product commit:** `d311d7da` (GitLab origin/main; rooms-client 0.131.0, built from its release commit). **Scope:** `/rooms/` and `/chat/`, `steps-n1229b` and `n1229f`: everything listed under "What was read". `/rooms/` only: the resolved topics in the column (13 rows, six **Reopen**, 12 after one) and the cleanup sheet. **Limitations:** scripted scene, no store. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261229/r1/`.
