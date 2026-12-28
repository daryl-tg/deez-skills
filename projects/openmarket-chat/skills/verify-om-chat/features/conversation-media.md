# Media and files in a conversation

One dialog lists everything shared in a channel, a topic, a DM or a group DM:
photos and videos as a grid, documents as a list (`7e3f0cde`, #chat 3391).

## Sub-features

- **The door in a channel or topic** is a row in the header's **More channel
  actions** menu, just above **Channel settings**. In the chat pane it follows
  **Your agents...**; in the topics list header it follows **Summon your om**
  (both read live 2026-12-16, both hosts). It reads
  **Media and files**, or **Topic media and files** while a topic is open
  (`packages/chat-ui/src/components/ConversationMediaEntry.tsx:44-52`,
  `ChatPane.tsx:1390`). The topics list header carries the same row
  (`TopicListView.tsx:624`). The menu now has 14 items in `#ops`.
- **The door in a DM or group DM** is a header icon button named **Media and
  files** (`[data-conversation-media]`, `aria-haspopup="dialog"`), after
  **Nudge** and before the search buttons (`ConversationMediaEntry.tsx:65-75`,
  `ChatPane.tsx:1499`).
- **On a phone** the row sits in the header's ⋯ sheet, and the dialog takes over
  the screen (`mobilePresentation="takeover"`,
  `ConversationMediaDialog.tsx:125`) with a three-column grid.
- **The dialog** is titled **Media and files** (`ConversationMediaDialog.tsx:121`)
  and holds a tablist named **Shared in this conversation** (`:141`) with two
  tabs, **Media** and **Files**, each with a count. **Media** is selected first.
- **Media** is a grid (`[data-media-grid]` of `.media-grid-tile`,
  `MediaGallery.tsx:724-729`). A tile opens the lightbox on that item. The
  lightbox pages across every loaded item with **Previous image** and **Next
  image** (`MediaGallery.tsx:1873`, `:1882`), names the sender and time, and
  counts "1/25". **Escape** closes the lightbox and leaves the dialog open.
- **Files** is a list (`.conversation-media-file`): the file card with its
  **Download <name>** link, then "sender · time".
- **Paging.** A page is 25 messages with attachments, newest first
  (`lib/conversation-media.ts:43`). The footer reads "Newest 25 of 31 messages
  with attachments" with **Load older**, then "All 31 messages with
  attachments". Past 1000 it reads "Newest 1000 messages with attachments; older
  ones aren't listed here" (`ConversationMediaDialog.tsx:235-240`; the cap is
  source only).
- **Empty, loading and failure copy.** "Loading what was shared...", "No photos
  or videos shared here yet." / "No files shared here yet." (while older pages
  remain, "No photos or videos in the messages loaded so far.",
  `ConversationMediaDialog.tsx:167-168`) with the footer
  "Nothing shared yet", and "Couldn't load what was shared: <reason>" with
  **Retry** (`:167`, `:226`).
- **Reopening keeps what was loaded** (`bc2ffd55`, #chat 3413;
  `lib/conversation-media.ts:296-338`). The session keeps the loaded pages of
  the six most recent conversations. A reopen paints them on the first frame
  with no "Loading what was shared...", then re-reads only the newest page and
  merges it: new items go on top, deleted ones in that window drop, and older
  pages and the **Load older** position stay. **Load older** is disabled while
  that refresh runs (`ConversationMediaDialog.tsx:246`). After a failed load
  the conversation is forgotten, so **Retry** starts again from the newest
  page (`:228`).
- **A tile that cannot load** shows "Image unavailable" with **Retry**
  (`MediaRetryBox`, `MediaGallery.tsx:843-852`), but only once the sign has
  really failed. Since `6eb6fe1d`, while a re-ask is armed (a relay 429 with
  Retry-After, a pending scan, a ladder rung), `signingFailed` answers false
  (`lib/attachments-seam.ts:1197`). The tile reads as loading
  (`aria-label="Loading <name>"`, `data-loading`, `MediaGallery.tsx:1412-1414`).
- **Image signing follows the viewport** (`6eb6fe1d`, `5662bc34`). On a cold
  open the seam mints at most six signs at a time, newest waiting first
  (`lib/newest-first-queue.ts`), so on-screen tiles sign first. A tile signs
  only within 1200 px of the viewport, and stays near once near
  (`lib/use-near-viewport.ts`, `lib/sign-demand.ts`, `MediaGallery.tsx:1197`).
  The desktop's streamed tiles wait out a refused read on a 2/5/10 s ladder
  before **Retry** (`lib/attachments.ts:31`). All of this is source and unit
  tests only (`test/viewport-image-sign.test.tsx`,
  `packages/chat-ui/test/attachment/cold-open-sign-order.test.ts`,
  `test/desktop-image-retry-wait.test.tsx`). The fixtures never build the
  real seam: `signedUrlFor` is a plain data-URL stub. On 2026-11-27, nulling
  three tiles' URLs and stubbing `signingFailedFor` through the shim changed
  nothing on `?tape=mosaic5`. Live verification pending.
- The list comes from `session.search.attachmentsPage(target, cursor)`
  (`lib/search-seam.ts:318`, `:589`), which asks the store for messages with
  `has: attachment`. A topic narrows the request to that topic.

## How to get to it (user POV)

In a channel or a topic, open the **…** menu in the header and choose **Media
and files**. In a DM, press the picture button in the header. Switch between
**Media** and **Files**, press **Load older** for earlier ones, and press a
picture to see it large and step through the others with the arrows.

## Driving it with control-om-chat

The root shell fixture seeds 31 messages with one image each, and a document on
every fourth (`tools/visual/shell-fixture.tsx:5233`, `:5333`). The seed needs
no query parameter and answers the same for every conversation. Since
`bc2ffd55` it logs each page it serves on `window.__fixtureAttachmentPages`,
and `?mediaDelay=<ms>` makes each answer wait, so a proof can count the reads
and see the first frame of a reopen.

```bash
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=room&alerts=quiet')"
agent-browser find role button click --name "More channel actions"
agent-browser find role menuitem click --name "Media and files"
agent-browser eval '(()=>{const d=document.querySelector(".conversation-media-dialog");return JSON.stringify({tabs:[...d.querySelectorAll("[role=tab]")].map(t=>t.textContent.trim()),tiles:d.querySelectorAll("[data-media-grid] .media-grid-tile").length,foot:[...d.querySelectorAll("[aria-live]")].map(e=>e.textContent.trim())})})()'
#   tabs ["Media25","Files6"], tiles 25, foot "Newest 25 of 31 messages with attachments" + Load older
agent-browser find role button click --name "Open photo-31.svg"     # .ui-lightbox, "ren … photo-31.svg · 1/25"
agent-browser find role button click --name "Next image"            # photo-30.svg · 2/25
agent-browser press Escape                                          # lightbox closes, dialog stays
agent-browser find role button click --name "Load older"            # Media31, Files8, "All 31 messages with attachments"
agent-browser find role tab click --name "Files"                    # 8 rows, first "positions.xlsx 341 KB Download mika · …"
agent-browser press Escape                                          # dialog closes, focus returns to More channel actions
```

Other doors, same dialog and counts:

- **Topic:** `?view=topic&topic=cpi-print-aug&alerts=quiet`, then the menu row
  **Topic media and files**.
- **Topics list:** press **Topics** in the `#ops` header (`#/room/ops/topics`),
  then the menu row **Media and files**.
- **DM:** `?view=dm&dm=ana&alerts=quiet`, then
  `agent-browser click '[data-conversation-media]'`. The group DM
  `dm=OM%20chatters` has the button too.
- **Phone:** start the session with `open about:blank` and
  `set viewport 390 844`, open the room route, press **More channel actions**
  and pick **Media and files** from the sheet. The dialog carries
  `ui-dialog-mobile-takeover`, is 390 px wide and its grid has three 127 px
  columns.

Reopen (added 2026-11-21), on `?view=room&alerts=quiet&mediaDelay=800`. Give
the menu half a second to open before clicking its row:

```bash
agent-browser find role button click --name "More channel actions"
agent-browser find role menuitem click --name "Media and files"     # after ~1 s: Media 25, Files 6; log [0]
agent-browser find role button click --name "Load older"            # Media 31, Files 8; log [0,1]
agent-browser press Escape
agent-browser find role button click --name "More channel actions"
agent-browser find role menuitem click --name "Media and files"
# read at once (150 ms): 31 tiles, "All 31 messages with attachments", no "Loading what was shared..."
agent-browser eval 'JSON.stringify(window.__fixtureAttachmentPages)'   # [0,1,0]: one refresh of the newest page
```

The failure and empty states need the session-capture shim (README), because
the seed always answers:

```bash
agent-browser eval '(()=>{const o=window.__om;window.__orig=o.search.attachmentsPage;
  o.search.attachmentsPage=async()=>{throw new Error("relay timeout")};return 1})()'
#   open the dialog: "Couldn't load what was shared: relay timeout" and Retry
agent-browser eval '(()=>{window.__om.search.attachmentsPage=window.__orig;return 1})()'
agent-browser find role button click --name "Retry"                 # Media 25, Files 6
agent-browser eval '(()=>{window.__om.search.attachmentsPage=async()=>({media:[],files:[],messages:0,page:0,total:0,token:"t",hasMore:false});return 1})()'
#   reopen: "No photos or videos shared here yet." / Files: "No files shared here yet." / footer "Nothing shared yet"
```

### On `/chat/`

The cloud fixture's search seam has no `attachmentsPage`
(`apps/cloud/tools/visual/shell-fixture.tsx:1669`, `:2540-2561`). The menu row
is there, and choosing it opens nothing: the dialog throws
"session.search.attachmentsPage is not a function" and its lazy-surface gate
swallows the error. Only the lane log and the browser console show it. Assign
a page function through the session-capture shim **before the first open** (a
failed open stays failed until the page reloads):

```bash
agent-browser eval '(()=>{const o=window.__om;const page=(p)=>{const total=31,people=["ana","ren","mika"],docs=["Q4 macro notes.pdf","funding-rates.csv","deck-v3.key","positions.xlsx"];const start=p*25,count=Math.max(0,Math.min(25,total-start));const media=[],files=[];for(let i=0;i<count;i++){const n=total-(start+i);const base={senderName:people[n%3],isAgent:false,ts:Date.UTC(2026,10,19,12)-(start+i)*3600000};media.push({...base,id:`m${n}:img`,attachment:{key:`fixture/mosaic-${n}.svg`,name:`photo-${n}.svg`,size:48000+n*911,mime:"image/svg+xml"}});if(n%4===1)files.push({...base,id:`m${n}:doc`,attachment:{key:`fixture/doc-${n}`,name:docs[((n-1)/4)%4],size:120000+n*7919,mime:"application/octet-stream"}});}return {media,files,messages:count,page:p,total,token:"fixture",hasMore:start+count<total,newest:count?Date.UTC(2026,10,19,12)-start*3600000:null,oldest:count?Date.UTC(2026,10,19,12)-(start+count-1)*3600000:null};};
  o.search.attachmentsPage=async(_t,c)=>page((c&&c.page)||0);return 1})()'
```

With it the dialog shows the same tabs, counts, footer and **Load older**. The
cloud fixture cannot sign the image keys, so every tile reads "Image
unavailable" with **Retry**. The retry box is also driven without this
stub, by mounting the gallery (below).

The page function returns `newest` and `oldest` (added 2026-11-21): the reopen
merge reads them, as the root seed's pages now carry them
(`tools/visual/shell-fixture.tsx:5379-5380`). With them, a reopen on `/chat/`
kept 31 tiles on the first frame, and a counter in the page function read
`[0,1,0]`.

### Image and Video unavailable, loading and Retry (added 2026-12-16)

Mount the host's own `MediaGallery` (`app:lib/media-ui.tsx`, which carries the
media provider; the bare shared component throws "Media UI requires its
application host") over a real `Attachments` seam
(`lib/attachments-seam.ts:314`) whose `/attachment-url` mint a `window.fetch`
stub answers. Give the seam `{token, spaceIdForRoom, destroyed, emitTimeline,
scheduleWake, toast}` and let the stub session delegate `signedUrlFor`,
`signingFailedFor`, `signedUrlHardExpiresAtFor` and `refreshSignedUrl` to it.
The attachment's type field is `mime`. Both hosts (`n1216-media-retry-ui`):

| The mint answers | The tile |
|---|---|
| 429 with `Retry-After: 30` | `data-loading`, named "Loading held.png", no Retry box |
| 404 (image) | "Image unavailable" and **Retry** |
| **Retry**, then 200 | one new mint, the picture at its natural size, the box gone |
| 404 (`video/mp4`) | "Video unavailable" and **Retry** |

At the seam alone (`n1216-media-retry-seam`), a key refused with a plain 500
still answers "loading" after the first refusal and after the 2 s re-ask, and
has failed once the 5 s and 10 s re-asks are spent.

### On-screen images sign first (added 2026-12-16)

Module-level, both hosts (`n1216-sign-demand-queue`, `n1216-sign-demand-seam`):
a key with only far viewers waits (`attachmentSignWaits` true) and
`Attachments.peek` mints nothing; a near viewer declared for it makes the next
`peek` mint once. `createNewestFirstQueue(1)` runs the newest waiting task
first (C before B). The viewport observer itself and the desktop
`omShell.daemonOrigin` ladder were not driven.

### The near-viewport observer (added 2026-12-18)

The real `useNearViewport` (`lib/use-near-viewport.ts`) in a probe component
rendered with the page's own React, both hosts
(`n1218c-near-viewport-observer`): six 800 px tiles in a 300 px scroller.
`NEAR_VIEWPORT_MARGIN_PX` is 1200; at the top tiles 1–2 are near, scrolled to
1000 tiles 1–4 are near, and scrolling back keeps them near (a tile stays near
once it has been). The desktop retry ladder is still unit-only.

## Gotchas

- The seed ignores its target, so a channel, a topic and a DM all list the same
  31 messages. Topic narrowing and real senders need a store session.
- A failed open on `/chat/` is silent on the page. Read the console
  (`agent-browser console`) when a menu click seems to do nothing.
- The tiles' accessible names are **Open <file name>**. `.media-grid-tile` is a
  `div`; the button is inside it.
- With `?search=live` the fixture swaps in the real search seam, which has no
  store behind it. That route was not driven.
- What a reopen keeps lives in the page's session object. A reload, or a new
  `attachmentsPage` that returns different items, is not a reopen. The
  six-conversation limit was not driven.
- **A changed newest page merges, and a failed older page retries from the
  newest (driven 2026-11-22 on `/rooms/`).** Wrap the fixture's page function
  through the session-capture shim before the first open
  (`const orig = __om.search.attachmentsPage`), with `mediaDelay=300` on the
  route:
  - Make page 1 throw, open the dialog and press **Load older**: the dialog
    reads "Couldn't load what was shared: relay timeout" with **Retry**, and
    the 25 tiles stay. Stop throwing and press **Retry**: the page log
    (`window.__fixtureAttachmentPages`) ends `[0,1,0]`, the dialog is back at
    **Media 25 / Files 6** with **Load older**, and a second **Load older**
    reaches 31.
  - Close the dialog, make page 0 return one extra item first
    (`fresh-1.svg`, a new id and a later `ts`, `total` and `messages` one
    higher) and reopen: **Media 32 / Files 8**, **Open fresh-1.svg** is the
    first tile, **Open photo-1.svg** is still the last, and the footer reads
    "All 32 messages with attachments". The log ends `[0,1,0,1,0]`: the
    reopen re-read only the newest page and kept the older one.
- The Files rows in a room use a forced download link; in a DM they use the DM
  file card. Neither download was followed.

### Verification record

**Last verified:** 2026-12-29 (nightly maintenance). **Product commit:** `d311d7da` (GitLab origin/main; rooms-client 0.131.0, built from its release commit; seven commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-28 apart from random values, dates, timing and the changes this guide now describes. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261229/r1/`.

**Previous record:** 2026-12-28 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-27 apart from random values, dates and timing. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261228/r1/`.

**Previous record:** 2026-12-27 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-26 apart from random values, dates and timing. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261227/r1/`.

**Previous record:** 2026-12-26 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-25 apart from random values, dates and timing. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261226/r1/`.

**Previous record:** 2026-12-25 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; three commits past `3e0ac28e`). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-24 apart from random values, timing and the differences named in the README pass note. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261225/r1/`.

**Previous record:** 2026-12-24 (nightly maintenance). **Product commit:** `3e0ac28e` (GitLab origin/main; rooms-client 0.127.0; one Helm commit past `24f28b9b`). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195, run-owned lanes), because the Aside CLI could not connect to its local daemon: 835 block runs, every block of this guide included. Against 2026-12-23 no step failed; the nine readings that differed are random stand-in values, sampled panel-exit frames and other timings. Two blocks that first misread while three streams ran together matched when re-run alone. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261224/r1/`.

**Previous record:** 2026-12-23 (nightly maintenance). **Product commit:** `24f28b9b` (GitLab origin/main; rooms-client 0.127.0; 11 commits past `6abe757d`). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 to 18193, `/chat/` 18194 and 18195, openscape 18196, run-owned lanes), because the Aside CLI could not reach its local daemon: 786 block runs, every block of this guide included. Against 2026-12-21 and 2026-12-22 no step failed for a product reason; blocks whose readings differed under load, or that the Chat Wrapped banner covered, matched when re-run alone without the banner, or differed only in random ids, sampled exit frames and timings. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261223/r1/`.

**Previous record:** 2026-12-21 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-20 pass). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes), because `aside guide` reported a newer CLI, which only the operator updates: 732 block runs, every block of this guide included. Against 2026-12-20 no step failed for a product reason; blocks whose readings differed under load matched when re-run alone. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261221/r1/`.

**Previous record:** 2026-12-20 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-19 pass). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes), because `aside guide` reported a newer CLI, which only the operator updates: 720 block runs, every block of this guide included. Against 2026-12-19 no step failed for a product reason. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261220/r1/`.

**Previous record:** 2026-12-19 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-18 pass). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes), because Aside could not inspect its windows all night: 706 block runs, every block of this guide included. Blocks whose page did not boot under load were re-run alone. Against 2026-12-18 and 2026-12-17 no step newly failed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261219/r1/`.

**Previous record:** 2026-12-18 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-17 pass). **Scope:** New (both hosts unless the section says otherwise): the near-viewport observer. The full scripted re-drive, driven in Aside for the first time (`aside repl` through the step translator `vomc-tools/aside/aside-run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes, storage cleared per block). Every block ran, including those of this guide; the 13 blocks that need a network route or a file upload ran on agent-browser. Against 2026-12-17 no step newly failed. **Limitations:** the new proofs use stub sessions, mounted components and recorded calls, so they cover what the app shows and calls, not the wire. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261218/r1/`.

**Previous record:** 2026-12-17 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; one commit past `3d43e5a7`, which adds `/compact`). **Scope:** The full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186, `/chat/` 18187, openscape 18188, run-owned lanes): all 546 block runs finished, including every block that belongs to this guide, with no new failing step against 2026-12-16. **Limitations:** The others are unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261217/r1/`.

**Previous record:** 2026-12-16 (nightly maintenance). **Product commit:** `3d43e5a7` (GitLab origin/main; rooms-client 0.127.0; one commit past `fc7e2301`, a Docker base-image digest with no source change). **Scope:** New: loading, unavailable, **Retry** and the video form over the real attachments seam, and on-screen-first signing as modules, both hosts. Corrected: where the menu row sits, and the empty text while older pages remain. Also the full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186, `/chat/` 18187, openscape 18188, run-owned lanes): all 459 block runs finished, including every block of this guide, and matched the 2026-12-15 logs step by step apart from last night's load failures, random stand-in values and sampled panel states. **Limitations:** The viewport observer and the desktop image ladder. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261216/r1/`.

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

**Previous record:** 2026-11-30 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; no commits past the 2026-11-29 pass). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-29 logs at the same tree: apart from timing samples and date drift, no step that passed then fails now. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261130/r1/`.

**Previous record:** 2026-11-29 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; no commits past the 2026-11-28 pass). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-28 logs at the same tree: apart from timing samples, date drift and last night's fixed steps, every step gave the same result. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261129/r1/`.

**Previous record:** 2026-11-28 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; 12 commits past `5acbd605`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, with the `notesForRoom` init script on every session. Every step was compared mechanically with the 2026-11-27 logs at `5acbd605`; apart from timing, dates and the blocks that crashed then on the `notesForRoom` fixture bug, every step gave the same result, so no regression came from the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261128/r1/`.

**Previous record:** 2026-11-27 (nightly maintenance). **Product commit:** `5acbd605` (GitLab origin/main; rooms-client 0.125.0; 27 commits past `0f3fd22c`). **Scope:** source only for tonight's image-signing changes (a shim stub of `signedUrlFor` and `signingFailedFor` changed nothing on `?tape=mosaic5`). Then the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, with a `notesForRoom` init script on every session (see alerts.md, Gotchas). Every block a judge flagged was re-run alone on this tree and on a baseline worktree at `0f3fd22c` (18189/18190); the results matched, so no regression came from the delta. **Limitations:** the loading-while-armed tile, near-viewport signing and the desktop retry ladder are pending; the earlier limitations stand. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261127/r1/`.

**Previous record:** 2026-11-26 (nightly maintenance). **Product commit:** `0f3fd22c` (GitLab origin/main; rooms-client 0.125.0; 7 commits past `557ee9ed`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time; two read-only judges compared every result with its expectation and each flagged block was re-run alone. This guide's source did not change in the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261126/r1/`.

**Previous record:** 2026-11-25 (nightly maintenance). **Product commit:** `557ee9ed` (GitLab origin/main; rooms-client 0.125.0; 11 commits past `9c697d6e`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time; every failing step was re-run alone and compared with this guide. This guide's source did not change in the delta. **Limitations:** the **Files** tab is named **Files 8**; the step's exact match failed and the files tab was not re-proved tonight. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261125/r1/`.

**Previous record:** 2026-11-24 (nightly maintenance). **Product commit:** `9c697d6e` (GitLab origin/main; rooms-client 0.125.0; 22 commits past `4b6f42b4`). **Scope:** the scripted core-path re-drive of this guide's recipes (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world); every failed or disagreeing step was re-run alone. This guide's source did not change in the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261124/r1/`.

**Previous record:** 2026-11-22 (nightly maintenance). **Product commit:** `4b6f42b4` (GitLab origin/main; rooms-client 0.124.0; one commit past `84e88e56`). **Scope:** `/rooms/` (18186): the channel door (**Media 25 / Files 6**, page log `[0]`), the lightbox and **Next image**, **Load older** → 31 and 8, the reopen at 31 with log `[0,1,0]`, the DM door with its 6 file rows, the topic door, the failure text, and the 390 px takeover with three columns. New: **Retry** after a failed **Load older** (log `[0,1,0]`, then 31 on a second load) and the merge of a changed newest page (32 tiles, the new one first, the older page kept). `/chat/` (18187): 25 tiles through a shim-assigned page function. **Limitations:** the 1000 cap, the six-conversation limit, a real download and a video tile were not driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261122/r1/`.

**Previous record:** 2026-11-21 (nightly maintenance). **Product commit:** `84e88e56` (GitLab origin/main; rooms-client 0.124.0; 33 commits past `7e3f0cde`). **Scope:** `/rooms/` (18193), `?view=room&mediaDelay=800`: the channel door, 25 tiles and **Media 25 / Files 6** after one read, **Load older** → 31 and 8 after a second, then close and reopen: 31 tiles and "All 31 messages with attachments" on the first frame, no loading text, and `window.__fixtureAttachmentPages` `[0,1,0]`. `/chat/` (18194): the same with a shim-assigned page function that returns `newest` and `oldest`. **Limitations:** the merge of a changed newest page, the disabled **Load older** during a refresh, **Retry** after a failed **Load older**, the six-conversation limit, and the other doors were not driven tonight; the earlier limitations stand. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261121/r1/` (frames 08, 23).

**Previous record:** 2026-11-20 (nightly maintenance). **Product commit:** `7e3f0cde` (GitLab origin/main; rooms-client 0.122.0; 16 commits past `12f1ea24`). **Scope:** `/rooms/` (18193): the channel, topic, topics-list, DM and phone doors; 25 tiles and **Media 25 / Files 6**; the lightbox with **Next image** and **Previous image** and Escape; **Load older** → 31 and 8; the Files rows; Escape returning focus; the failure, **Retry** and empty states through the shim. `/chat/` (18194): the menu row, the silent failure, then the dialog with a shim-assigned page function (25 tiles reading "Image unavailable", **Files 8** after **Load older**). **Limitations:** the seed ignores its target, so topic narrowing is not shown; the 1000 cap, a real download, a video tile and `?search=live` were not driven; the DM door was not driven on `/chat/`. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261120/r1/` (frames 01-06, 18-21).
