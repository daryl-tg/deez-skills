# Chat Wrapped

A year-in-review story of your own 2026 in chat (`1d373e4a`, `f9e3f232`). It is
seasonal: every door shows only on the viewer's local dates 22 December 2026 to
15 January 2027, and nothing opens it by itself.

## Sub-features

- **Three doors**, all gated by `wrappedSeasonOpen`
  (`packages/chat-ui/src/lib/wrapped/wrapped-season.ts`):
  - a banner, **Your 2026 Chat Wrapped is here**, with **Watch it** and a close
    named **Dismiss Chat Wrapped** (`components/wrapped/ChatWrappedBanner.tsx`)
  - a **Your 2026 Chat Wrapped** card on Settings → **My Account**, which closes
    Settings first (`settings/UserSettings.tsx:696`)
  - `/wrapped` (`lib/session.ts:41406`), which out of season only toasts "Chat
    Wrapped is only around over the new year."
- **The banner shows once per account, on every device** (`e1fca44e`). Dismissing
  it, or watching from any door, writes two keys: `om.chat.wrapped2026` = `seen`
  in the account's synced preferences, and this browser's own copy,
  `om.chat.wrapped2026.banner.<userId>` = `1`.
- **The banner waits for the account's synced preferences** (`prefsArmed()`,
  `wrapped/ChatWrappedDoors.tsx`), so it never flashes for someone who closed it
  on another device. A dismissal made before this change, or before the
  preferences arrive, is sent up once they do.
- **The story**: up to nine cards in this order: `intro`, `messages`, `rooms`,
  `people`, `reactions`, `rhythm`, `streak`, `topics`, `summary`. A card with no
  numbers behind it is skipped, and a year with no messages plays `intro` alone.
- **Moving through it**: the card's edges (**Previous card** / **Next card**),
  the arrow keys, Space and Enter. Each card moves on by itself after 7 s.
  Stepping past the last card closes the story, and so does Escape. The first
  and last cards hold: back from `intro` stays, and `summary` never times out.
- **Pausing**: holding the card shows **Paused** and stops the clock. The
  `messages` card also stops it until you press **Reveal**. Under reduced motion
  there is no clock, and the edges and keys still step.
- **Every card answers a touch**: guess your message count, press a podium step,
  poke a DM bubble, throw emoji back, scrub the clock, peek a day, deal the topic
  fan. `summary` has **Download PNG**.
- **One read per page.** `GET /users/wrapped/2026?tz=<zone>` is held after it
  succeeds. A failed or unusable answer is not held, so the next open asks again.

## How to get to it (user POV)

During the season, press **Watch it** on the banner, or open Settings → **My
Account** and press **Watch it**, or type `/wrapped`.

## Driving it with control-om-chat

`tools/visual/chat-wrapped-fixture.html` opens the story at once over fake
numbers (`/rooms/` only; `?year=empty` is the quiet year). It sets
`window.__openWrapped()` to reopen and `window.__wrappedReads` to count reads.

```bash
agent-browser open "$(control-om-chat url 'tools/visual/chat-wrapped-fixture.html')"
agent-browser eval '(()=>document.querySelector("[data-card]").dataset.card)()'     # intro
agent-browser press ArrowRight                                                      # messages
agent-browser focus '[data-chat-wrapped-guess]' && agent-browser press ArrowRight   # 2,500 -> 2,525, same card
agent-browser click '[data-chat-wrapped-reveal]'
#   [data-chat-wrapped-stat] .cw-count aria-label "1,801"; "1,234 in channels · 567 in DMs"
```

**Do several steps inside one `eval`.** The 7 s clock outruns separate commands
on a busy machine, and a recipe that assumes the card it left then fails. Step
with `window.dispatchEvent(new KeyboardEvent("keydown",{key:"ArrowRight"}))`
until `[data-card]` names the card you want, then read it in the same call.

Handles and readings on that fixture (2026-12-23):

| Card | Do | Reads |
|---|---|---|
| `messages` | wait 9 s before **Reveal** | same card, `.cw-fill-bar` at `scaleX(0)` |
| `messages` | pointer over `[data-day='2026-01-05']` | `[data-chat-wrapped-peek]` "Jan 5 · 9 messages" |
| `rooms` | click `[data-chat-wrapped-step="1"]` | "612 msgs" flies up |
| `people` | click `[data-chat-wrapped-person="1"]` | "tap" becomes "210 msgs" |
| `reactions` | `pointerdown` on `[data-chat-wrapped-popzone]` | "+10 popped by you just now" |
| `rhythm` | pointer at the right edge of `[data-chat-wrapped-clock]` | **9 PM** becomes **6 AM**, "20 msgs" |
| `streak` | read | Jan 7 – Jan 14, eight `.is-lit` cells |
| `topics` | click `[data-chat-wrapped-fan]` | the first card's `--r` goes `-24deg` → `-40deg` |
| `summary` | click `[data-chat-wrapped-download]` | an `image/png` blob saved as `openmarket-chat-wrapped-2026.png` |

A `pointerdown` on `[data-card]` held for 500 ms turns the brand line to
**Paused** and freezes the bar; the next card came 7.1 s after the release.

**The doors, on either host.** Stub the read before the fixture loads, and give
the session a `socialConfig`, which the shell fixtures leave out:

```js
// init script: answer /users/wrapped/2026, pass everything else through
// (kept at run-artifacts/vomc-tools/init/wrapped-stub.js; ?wr=fail|absent|empty)
__om.socialConfig = () => ({ apiUrl: location.origin + "/fake-api", apiKey: "x" });
```

**The fixtures never load synced preferences, so the banner never shows on its
own.** Add `init/prefs-arm.js` (`run-artifacts/vomc-tools/init/`). It calls
`armPrefsSync({}, push)` from `lib/prefs.ts` once the page is up and keeps every
push in `window.__pushes`. `?arm=hold` waits for your own `await __arm({})`, and
`?seen=1` answers as an account that already closed the banner.

With it, `shell-fixture.html?view=room&alerts=quiet` shows the banner. **Watch it**
opens `intro`, makes one request with the browser's zone
(`?tz=Asia%2FKuala_Lumpur`), and writes both keys. After Escape and after a fresh
open the banner stays gone. `ChatSession.prototype.handleSlash.call(__om,
"/wrapped")` reopens the story with no second read.
`?view=settings&settingsPage=account` has the card
(`[data-settings-chat-wrapped-open]`). `/chat/` has no Wrapped fixture, so walk the
cards from this door there; every reading in the table is the same.

**The synced flag**, driven 2026-12-25 on both hosts (`steps-n1225b.txt`):

| Case | Reads |
|---|---|
| preferences not in yet (`arm=hold`) | no banner; it appears after `__arm({})` |
| **Dismiss Chat Wrapped** | gone, both keys written, one push with `om:chat:wrapped2026` = `seen` about 3 s later |
| the account closed it elsewhere (`seen=1`) | no banner, and no per-browser key |
| only the old per-browser key is there | no banner, and the flag is pushed to the account |
| sign-out clears the synced key, then the account's preferences land again | still no banner |
| the story was watched before the preferences landed | no banner afterwards, and the flag is pushed |

**Out of season**, shift `Date` in an init script (`init/fake-now.js`,
`?now=2027-01-20T12:00:00`): no banner, no card, and `/wrapped` toasts. The
window itself, read from the module at local noon: 21 Dec closed, 22 Dec open,
15 Jan open, 16 Jan closed, and closed again in December 2027.

**From 16 January these recipes need a pinned date.** Shift `Date` to 24 December
2026: the step runner does it with `INIT in-season`
(`run-artifacts/vomc-tools/init/in-season.js`), and every recipe here was re-run that
way on both hosts on 2026-12-27.

**The PNG** is 1080 × 1350, `openmarket-chat-wrapped-2026.png`. Its painted
contents match the summary card: messages, top channel, reactions received,
longest streak, busiest hour and topics started. Wrap `URL.createObjectURL`
before pressing **Download PNG** to keep the blob, and draw it in an `<img>`
(`n1224-wrapped-png`, both hosts).

**On `/chat/`** both fixtures' `reduced-motion` class freezes the story clock.
Remove it from `<html>` before you open the story, or a "the card stayed" reading
cannot fail (`n1224-wrapped-hold-reduced-chat`, `-quiet-chat`).

**The first and last days**, read on the page on both hosts
(`n1224-wrapped-edges`): 21 December has no banner; 22 December and 15 January
have the banner and the Settings card; 16 January has no banner.

## Gotchas

- The day count on the streak card counts up from 1 when motion is on. Read it at once
  and it says 2 to 5; it settles on 8 in under a second (2026-12-28, `/rooms/`). Wait
  1.5 seconds before you read it.
- **In the real app the banner sits over every in-season route.** It does not
  time out, and it can take a click meant for what is under it. Since `e1fca44e`
  the fixtures show it only after you arm the preferences, so other recipes no
  longer need `init/wrapped-banner-off.js`. It does no harm if you keep it.
- **"No banner" proves nothing on a bare fixture.** Read `prefsArmed()` first.
- **Product gap (reported 2026-12-23): the banner covers the composer until it
  is dismissed.** At 390 px a hit test on the message box, **Add attachment or
  action** and **Send message** all lands on the banner; at 1440 px it covers
  **Add attachment or action**, **Choose emoji or GIF**, **Toggle sealed mode**
  and **Toggle om approval mode**. Same on both hosts; every control is
  reachable again after **Dismiss Chat Wrapped**. On a direct-message request at
  1440 px it also takes the press meant for **Accept** and **Report** (`/rooms/`).
- **`/wrapped` stays in the `/` list all year.** Only the handler is seasonal.
- **Failure copy**: "Your Chat Wrapped could not load: …" for a refused read, and
  "Your Chat Wrapped is not available." for an answer that is not a 2026 one. On
  either, any stepping key closes the story.
- The numbers here come from a stub. They prove what the story draws and asks
  for, not the store's counts.

### Verification record

**Last verified:** 2026-12-29 (nightly maintenance). **Product commit:** `d311d7da` (GitLab origin/main; rooms-client 0.131.0, built from its release commit; seven commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-28 apart from random values, dates, timing and the changes this guide now describes. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261229/r1/`.

**Previous record:** 2026-12-28 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** The streak card counts up to its number, so read it after 1.5 seconds. The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-27 apart from random values, dates and timing. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261228/r1/`.

**Previous record:** 2026-12-27 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** Every recipe was also re-run on both hosts with the date pinned to 24 December. The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-26 apart from random values, dates and timing. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261227/r1/`.

**Previous record:** 2026-12-26 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-25 apart from random values, dates and timing. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261226/r1/`.

**Previous record:** 2026-12-25 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; three commits past `3e0ac28e`). **Scope:** New on both hosts: the banner waits for synced preferences and its dismissal follows the account (`n1225-wrapped-*`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-24 apart from random values, timing and the differences named in the README pass note. **Limitations:** the new steps ran on recorded stubs, not a store or daemon. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261225/r1/`.

**Previous record:** 2026-12-24 (nightly maintenance). **Product commit:** `3e0ac28e` (GitLab origin/main; rooms-client 0.127.0; one Helm commit past `24f28b9b`). **Scope:** New: the hold, reduced motion and the quiet year on `/chat/` (`n1224-wrapped-hold-reduced-chat`, `n1224-wrapped-quiet-chat`); the PNG's painted contents and the first and last days of the season on both hosts (`n1224-wrapped-png`, `n1224-wrapped-edges`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195, run-owned lanes), because the Aside CLI could not connect to its local daemon: 835 block runs, every block of this guide included. Against 2026-12-23 no step failed; the nine readings that differed are random stand-in values, sampled panel-exit frames and other timings. Two blocks that first misread while three streams ran together matched when re-run alone. **Limitations:** a stubbed answer, not the store's counts. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261224/r1/`.

**Previous record:** 2026-12-23 (nightly maintenance). **Product commit:** `24f28b9b` (GitLab origin/main; rooms-client 0.127.0). **Scope:** New guide. The nine cards and their touches, the clock, the hold, the guess gate, reduced motion, the quiet year, the PNG download and the held read on `/rooms/` (`n1223-wrapped-story`, `-clock-and-hold`, `-reduced-motion`, `-quiet-year`). The nine cards, their touches, the guess gate, the PNG and the held read again on `/chat/` (`n1223-wrapped-story-chat`). The banner, the Settings card, `/wrapped`, the failed and unusable answers, the retired key and the out-of-season state on both hosts (`n1223-wrapped-doors`, `-banner-dismiss`, `-failed`, `-absent`, `-settings-door`, `n1223-season-over`, `n1223-season-edges`, `n1223-wrapped-banner-hit-*`). Driven on agent-browser (`run-artifacts/vomc-tools/run.py`, run-owned lanes) because the Aside CLI could not reach its local daemon. **Limitations:** a stubbed answer, not the store's counts. The hold, reduced motion and the quiet year ran on `/rooms/` only. The painted PNG's contents were not inspected. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261223/r1/`.
