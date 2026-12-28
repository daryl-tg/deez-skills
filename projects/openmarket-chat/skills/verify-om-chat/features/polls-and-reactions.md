# Polls and reactions

Voting in polls, reading closed-poll results, reacting to messages, and seeing
who reacted.

## Sub-features

- **Poll card** (`packages/chat-ui/src/components/PollCard.tsx`; the closed rule now lives in `lib/poll-closed.ts`): one button per
  option, named `<option>\n<votes> · <percent>`, under "Pick one" or "Pick one or more",
  the vote count and "closes <date>" when it has a deadline. **Show results**
  is always there. **Remove my vote** shows once you have voted, and **Close
  poll** for who may close it; both go when the poll closes ("Final results").
  Tapping your own pick clears it on a single-choice poll; on a multi-choice
  one it says "Multi-choice ballots clear whole: use Remove my vote".
- **A reply to a poll** (`ccaa2b89`) is quoted as italic "Poll: <question>" with the composer's poll glyph (`[data-reply-glyph="poll"]`), on the room quote and the **Replying to** strip; see [message-actions.md](message-actions.md). Driven 2026-12-16 with a seeded poll, both hosts (see "Poll controls and a reply to a poll" below).
- **Poll composer** (`PollComposer.tsx`): a `Create poll in #<channel>` form with
  **Add option**, **Allow choosing multiple answers**, **Closes** (**Poll
  duration**: No time limit, 1 hour, 8 hours, 24 hours, 7 days) and **Post
  poll**. (**Create another poll** is a gallery
  control in `tools/visual/fixture.tsx:1190`, not part of the composer.)
- **Closed-poll results** (`PollResultsDialog.tsx`): `Final results · N votes`
  with per-option percentages.
- **Roster cache** (`#752`): reopening results in the same session does not
  refetch the voter roster.
- **Reaction row** (`ReactionRow.tsx`): buttons named `<emoji> <count>, you
  reacted|not reacted` (a custom server emoji is named by its `:name:`, see
  [custom-emojis.md](custom-emojis.md); a server emoji draws at
  `--reaction-picture`, 20 px in a 24 px chip, and its hover is the reactors
  card alone, headed since `d89aa5a2` by the picture in a 128×64 box over a
  quiet 12 px `:name:` caption and the "N reactions" line; the card's "and N
  others" opens **Who reacted with :name:** with the same heading), plus **Add a reaction** and **See who reacted**. Since
  `01bf4481` the row renders those two tools itself, only when it has chips and
  its caller passes `tools`. **See who reacted** carries `aria-haspopup="dialog"`
  and `aria-expanded`, and both take an `is-open` class while open.
- **Reactors dialog** (`ReactorsDialog.tsx`): a dialog named **Reactions**
  listing the reactors under each emoji. It builds people from the message's
  cached reactor windows and fetches only when a window is incomplete. A row
  can read loading, truncated (fewer people than the count) or unavailable.
- **Lazy pickers:** the emoji picker, the Reactions dialog and Poll results are
  lazy surfaces. While one loads, a `role=status` anchor with
  `data-lazy-surface-anchor` reads **Loading Choose emoji** (and so on). A
  failed load shows `[role=alert][data-lazy-surface-error]` "`<name>` could not
  load." with **Try again** and **Reload OM Chat** (`LazySurface.tsx:515-593`);
  since `ed82906a` it says "OM Chat was updated. Reload to open it." once a
  newer build is known (see [update-and-recovery-notices.md](update-and-recovery-notices.md)).
- **Emoji picker**: **Add a reaction** opens a dialog named **Choose an emoji**,
  with a `Search emoji (:fire:)` field and, once the table loads, 1,896 Unicode
  emoji buttons (a server with custom emojis adds its own section after
  **Frequently used**, see [custom-emojis.md](custom-emojis.md)) since the 26 letter tiles (`2b6cbbb7`; 1,870 before, rooms-client
  `0.104.0`, `7e57ee84`). Since `de32f43d` the marks are
  searchable (`lib/emoji-search.ts:50-52`): `?` lists ❓ ❔ ⁉️ and the
  questioning faces (🤔 🤨 😕 🧐, the shrugs; 15 hits), and `!` lists ❗ ❕ ⁉️
  ‼️. Before it, `?` read `No emoji match "?"`. The composer's own picker
  (**Choose emoji or GIF (⌘E)**) shares the same search. (Marks:
  `lib/emoji-search.ts:52-57`.)
- **Letter tiles 🇦–🇿** (`2b6cbbb7`, `879a7e5c`, `afd1b543`). The 26 regional
  indicators sit at the end of Symbols (`LETTER_TILES`,
  `lib/emoji-search.ts:75-89`), keyworded `regional_indicator_x`, `x`,
  `letter x` and `letter_x`. Searching a letter puts its tile first
  (`searchEmoji`, `:104-124`): `l` leads with **:regional_indicator_l:**,
  `letter` lists all 26 (30 cells), `regional_indicator_q` leads with Q. Every
  surface draws the tile itself rather than trusting the system font: a
  `span.letter-tile[data-letter=L][role=img]` named **regional indicator L**,
  blue (`rgb(59, 136, 195)`, `--letter-tile-bg`), with the real 🇱 kept as its
  text so copy still yields the character (`lib/letter-tile.ts:39-51`,
  `styles.css:9739-9760`). It renders in the picker cell, the reaction chip
  (`.chip-glyph`), the reactors header, the `:` autocomplete row and message
  text (see [composer-and-sending.md](composer-and-sending.md)).
- **Reaction scenes** (`afabb11c`). When a visible chip's count rises, a scene
  plays over the viewport. Hand-built emoji (hearts, 🎉, 🔥, ⚡, 👀, the GOAT,
  the signature and shipped ones) keep their own scenes. Every other emoji now
  plays one of six family scenes: rise, burst, pulse, fall, shake or shimmer.
  From 1 to 26 December, while **Holiday decorations** is on, the Christmas names
  (🎄 🎅 🎁 ❄️ ⛄ 🔔 🦌 and kin) play their own **christmas** scene instead
  (`b1e23c73`, `lib/reaction-scene-themes.ts`; see "The Christmas scene" below).
  Since `de32f43d` a one-piece mark plays a one-piece scene: ❓ has its own
  hand-built **question** scene (1,500 ms, `lib/reaction-scenes.ts:81`), ❔ and
  🤨 alias to it (`:163-164`), and the two-piece ⁉️ keeps **double take**
  (`:77`). Its layer is `.reaction-scene--question`, with no `--family-` part.
  😠 😡 🤬 now play **fall**, not shake (`lib/reaction-scene-themes.ts:63`).
  The family is picked by keyword rules over the emoji table
  (`lib/reaction-scene-themes.ts`, overrides in `THEME_OVERRIDES`). Faces and
  hands without a clear theme pulse. The layer is
  `.reaction-scene-layer.reaction-scene--family-<family>` (`aria-hidden`, so
  there is no accessible name), appended to `document.body`. Hosts carry
  `[data-reaction-scene-host]`. Shell-fixture message rows carry it too (seen on
  the seeded Mermaid row).
  The themed code is a lazy chunk, so the first generic emoji after a cold load
  plays no scene. A scene lives for its family duration + 120 ms
  (`FAMILY` in `lib/reaction-scenes.ts`: fall 1000, shake 1080, pulse 880,
  rise 940, burst 1420, shimmer 1060). Under reduced motion it lives 320 ms
  (`REDUCED_SCENE_CLEANUP_MS`).
- Reactions under to-do update events (`d919f889`) exist in source and unit
  tests (`packages/chat-ui/test/todo/event-reaction*.test.tsx`), but no fixture
  seeds a to-do event. Live verification pending.
- A vote on a poll in a topic's older message reads and patches the row its lane holds, not only the channel window's (`57781089`; `lib/session.ts:31756`, `:31763`, `:32076`). Source and unit tests only; the shared helpers were driven on 2026-12-09 ([message-editing.md](message-editing.md), "Editing a topic's older message").

## How to get to it (user POV)

Someone posts a poll in a channel. You tap an option to vote and watch the
percentages move. When the poll closes you open its results. Under any message
you add a reaction, and you tap the count to see who else reacted.

## Driving it with control-om-chat

```bash
export OM_CHAT_LANE_PORT=<assigned-port>
control-om-chat doctor && control-om-chat up
agent-browser open "$(control-om-chat url 'tools/visual/poll-results-fixture.html')"
agent-browser open "$(control-om-chat url 'tools/visual/poll-cache-fixture.html')"
agent-browser open "$(control-om-chat url 'tools/visual/fixture.html?surface=poll-ux')"
agent-browser open "$(control-om-chat url 'tools/visual/fixture.html?surface=reaction-polish')"
```

| Route | What it proves |
|---|---|
| `poll-results-fixture.html` | `Final results · 14 votes`, 57% / 29% / 14% / 0% |
| `poll-cache-fixture.html` | Click **Show results**, Escape, then click it again: `roster loads: 1` both times |
| `fixture.html?surface=poll-ux` | Poll card (ye 8 · 80%, nay 2 · 20%) and the `Create poll in #chat` composer |
| `fixture.html?surface=reaction-polish` | Reaction row, **See who reacted** dialog, **Add a reaction** picker |
| `fixture.html?surface=reaction-overflow` | Overflowed reaction row (`🔥 9, not reacted`) |
| `fixture.html?surface=reaction-scene-integration` | A 14-chip row on a `[data-reaction-scene-host]`, driven by `globalThis.reactionSceneIntegrationFixture.rise(emoji)` (also `rebound`, `reset`, `unmount`) |

Read the roster counter with
`agent-browser eval '(()=>(document.body.innerText.match(/roster loads: \d+/)||[])[0])()'`.

Reaction scenes. Chip clicks are no-ops in this gallery, so raise counts with the
controller. **Remove the gallery's forced `reduced-motion` class first**, then
record each layer's lifetime:

```bash
agent-browser open "$(control-om-chat url 'tools/visual/fixture.html?surface=reaction-scene-integration')"
agent-browser eval '(()=>{document.documentElement.classList.remove("reduced-motion");window.__life=[];
  const born=new Map();new MutationObserver(ms=>{for(const m of ms){
  for(const n of m.addedNodes)if(n.nodeType===1&&n.classList.contains("reaction-scene-layer"))born.set(n,performance.now());
  for(const n of m.removedNodes)if(born.has(n))window.__life.push(n.className.split(" ")[1]+":"+Math.round(performance.now()-born.get(n)))}})
  .observe(document.body,{childList:true,subtree:true});return 1})()'
for e in 😭 😭 🤬 🤔 😱; do agent-browser eval "(()=>{reactionSceneIntegrationFixture.rise('$e');return 1})()"; sleep 2; done
agent-browser eval 'JSON.stringify(window.__life)'
#   ["reaction-scene--family-fall:1124","reaction-scene--family-fall:1213","reaction-scene--family-pulse:1108","reaction-scene--family-shake:1235"]
#   (2026-11-17: the first 😭 is the lazy-chunk miss; 🤬 is fall since de32f43d, so 😱 stands in for shake)
```

The integration row has no ❓. To prove the **question** scene, import the
scene fixture module into any `/rooms/` fixture page, the way
`tools/visual/reaction-scenes.visual.ts` does, and mount a row of your own:

```bash
agent-browser open "$(control-om-chat url 'tools/visual/fixture.html?surface=reaction-polish')"
# same reduced-motion removal and MutationObserver as above, then:
agent-browser eval '(async()=>{window.__fx=await import("/rooms/tools/visual/reaction-scene-fixture.tsx");
  window.__fx.mountReactionSceneIntegrationFixture(["❓","❔","🤨","⁉️"]);return 1})()'
for e in ❓ ❓ ❔ 🤨 ⁉️; do agent-browser eval "(()=>{window.__fx.riseNow('$e');return 1})()"; sleep 2.6; done
agent-browser eval 'JSON.stringify(window.__life)'
#   2026-11-17: question 1734, question 1664, question 1631, question 1627, double-take 2027
```

In this row 😭 and 😴 fall, 🤬 and 😱 shake, 🤔 and 😄 pulse, and 👏🏽
**bursts** (`family-burst`, 1594 ms measured 2026-11-01). The same
controller and timings hold on the `/chat/` cloud gallery
(`apps/cloud/tools/visual/fixture.tsx`). To try an emoji outside the row
(✨ shimmers, 🎈 rises), edit the fixture: `rise` only raises chips already
listed, so rise and shimmer stay unproved here.

**An empty `__life` usually means a hidden page, not a missing scene.** When
several `agent-browser` sessions share one headless browser, only the page
created last is visible; the others report `document.hidden === true` and
`requestAnimationFrame` never fires there, so the runner never mounts a layer
and the observer records nothing. Two sessions on 2026-11-01 read an empty
`__life` after eight rises for that reason, while a fresh session recorded
fall 1178 / shake 1229 / pulse 1062 with this exact recipe. Check
`document.visibilityState` (or count rAF ticks) before reading an empty
result as a product fault, and give motion proofs their own freshly opened
session.

### The Christmas scene (added 2026-12-23)

The scene keys on `data-festive` on the root, which the galleries do not set, and
which only the days from 1 to 26 December allow. On any other day the calls below
leave it off and 🎄 plays plain **shimmer**: pin the date first (see "Avatar
wearables, holiday decorations and snow" in
[settings-and-appearance.md](settings-and-appearance.md)). Turn it on, then mount a row of your own as above, on `/rooms/`:

```js
(await __imp("lib/festive-season.ts")).applyHolidayDecorations(true, undefined, false);
fx.mountReactionSceneIntegrationFixture(["🎄", "🔔", "🛎️"]);  // then fx.riseNow("🎄")
```

With the observer above: 🎄 and 🔔 play `reaction-scene--christmas` (about
1.9 s, 26 `.reaction-scene-xmas-flake`), while 🛎️, a desk bell, keeps
`family-burst`. After `applyHolidayDecorations(false)` the same row reads 🎄
shimmer and 🔔 burst. 🎄 and 🔔 play the same scene on `/chat/`, and 🛎️ keeps its
burst there (`n1224-christmas-second-chat`, 2026-12-24). Read on both hosts with `themedReactionScene(e).label`: 🎄 🎅
🎁 ❄️ ⛄ 🔔 🦌 are `christmas`; 🥶 falls and 🇨🇽 pulses, in season or out.

### Poll controls and a reply to a poll (added 2026-12-16)

Both hosts:

- `PollCard` mounted with a multi-choice poll you voted in
  (`n1216-poll-controls`): "Pick one or more · 3 votes · closes <date>", **Show
  results** and **Remove my vote**. Tapping your own pick gives the "ballots
  clear whole" notice and no vote; tapping another votes; on a single-choice
  poll tapping your pick removes it. Closed, it reads "Final results" and keeps
  **Show results** only.
- `PollComposerModal` mounted: **Allow choosing multiple answers** and the five
  **Poll duration** choices.
- A poll row seeded into `#ops` (`text: ""`, `poll: {question, options, multi,
  closed}`) plus a reply with `inReplyTo` quotes it as "Poll: Ramen & tacos?".
  A reply to a message with no text, poll or file reads "Click to see message"
  (`n1216-poll-reply-quote`).

Replying to a poll from the keyboard (focus the row, press `r`) puts "Replying to
kyle: Poll: Ramen or tacos?" above the composer (`n1217-reply-glyph-and-poll-strip`,
2026-12-17, both hosts).

### Loading and unavailable voters and reactors (added 2026-12-26)

Mounted alone, both hosts (`steps-n1226d.txt`, `-e`).

- **Poll results** (`PollResultsDialog.tsx:146-154`, `n1226-poll-voters-states`):
  "Loading who voted...", "Who voted is unavailable right now." and "No votes yet."
- **Reactions** (`ReactorsDialog.tsx:176-256`, `n1226-reactor-states`): "Loading who
  reacted..." while the read is open, and "Who reacted is unavailable right now." for
  an emoji the answer leaves out. A reactor whose name does not resolve is counted
  under "and N more" and not listed, so one nameless reactor of six read "and 6
  more". A list of named reactors that is cut short was not driven here.

## Gotchas

- **The reaction tools are hidden until the row is hovered.** On
  `fixture.html?surface=reaction-polish` the two `.reaction-tool` buttons,
  **Add a reaction** and **See who reacted**, are in the DOM with
  `display: none` until the pointer is over the message row, so
  `snapshot -i` omits them and `find role button --name "See who reacted"`
  reports no match however long you wait. Run `agent-browser hover
  '[data-message-row]'` first; the click then opens the **Reactions** dialog
  and the tool takes `is-open` (2026-11-04, `/rooms/`).
- **The `fixture.html` galleries mount slowly.** On a lane serving several
  sessions, `surface=poll-ux` had no **Create poll in #chat** text 1.8 s after
  `open` and had it at 3.5 s. Wait about 3.5 s, or wait for a named element,
  before asserting on any `fixture.html?surface=` route (2026-11-02, `/rooms/`).
- None of these routes travel the wire. Reaction chip clicks change no count.
  On `surface=poll-ux`, however, a vote **does** settle locally: after a 700 ms
  timeout `ye 8 · 80%` becomes `ye 9 · 82%` (`PollUxFixture`'s `settleVote`,
  `tools/visual/fixture.tsx:1144`). That proves the card's optimistic update,
  not delivery. Close the **Create poll in #chat** dialog (Escape) first: its
  backdrop covers the card and the click is refused. Vote and reaction
  persistence still need the daemon-pair lane. Live verification pending.
- **Add a reaction** and **See who reacted** are hover-revealed. They are in the
  DOM but missing from `snapshot -i`, and `find role button` reports them
  absent. Run `agent-browser hover '[aria-label="Message from Mira Chen"]'`
  once, wait about 0.6 s for the toolbar to settle, then click (re-measured
  2026-10-26; see [message-editing.md](message-editing.md)).
- **The emoji picker loads its table lazily, and a full snapshot of it can
  hang.** On a cold vite lane, **Choose an emoji** reads "Loading emoji" for
  4–10 s, then mounts 1,896 buttons. A `snapshot -c` taken while it is open ran
  past 75 s and had to be killed. Assert with a targeted eval instead, e.g.
  `document.querySelector('[aria-label="Choose an emoji"]').querySelectorAll('button').length`.
- **Every `fixture.html` gallery forces reduced motion.** `fixture.tsx:43` adds
  `reduced-motion` to `<html>` (only `surface=resizable-panel` removes it), and
  `reducedMotionActive` honours that class as well as the media query. So every
  scene there takes the reduced path and dies at 320 ms. A themed (non-shipped)
  scene that starts reduced keeps its `reaction-scene--family-*` class: the
  runner adds `reaction-scene--reduced-motion` at start only for shipped scenes
  (`reaction-scene-runner.ts:445`), or mid-scene via `reducedTint` when
  reduced motion switches on during it (`:531`). Assert lifetime, not that class.
- Option buttons carry a newline in their name (`ye\n8 · 80%`). Match by
  prefix, or through `innerText`, not with an `--exact` name.
- `reaction-scene-fixture.tsx` takes an arbitrary emoji list and is mounted only
  by its Playwright spec. `surface=reaction-scene-integration` with the
  `reactionSceneIntegrationFixture` controller is the live path.
- **Prove the reactors dialog on `fixture.html?surface=reaction-polish`, not the
  shell.** The gallery supplies `fetchReactors`; the shell fixture leaves it to
  the INERT proxy, so a Reactions dialog there would show every emoji as
  unavailable. The exceptions are `tape=custom-emoji` and `tape=emoji-reactions`
  (`shell-fixture.tsx:4579`), which supply their own `fetchReactors` (ana, dax,
  mira; see [custom-emojis.md](custom-emojis.md)).

### A letter tile as a reaction (added 2026-11-25)

Driven on `/rooms/` (18186) at `557ee9ed`. The DM view is the one place a
fixture reaction really toggles (`reactDm`), so a chip appears:

```bash
# shell-fixture.html?view=dm&dm=ana&alerts=quiet
agent-browser hover '#dm-msg-m2'
agent-browser click '#dm-msg-m2 button[title="Add reaction"]'
agent-browser fill 'input[aria-label="Search emoji"]' l
agent-browser click '[aria-label="Choose an emoji"] .emoji-cell'
#   html[data-fixture-dm-reaction] = "ana:m2:🇱"; .chip-glyph holds a .letter-tile "L" (15 px)
```

In a channel the `/rooms/` fixture's `toggleReaction` writes
`html[data-fixture-reaction]` and draws no chip, unless the route has
`serverEmojis=<n>`, which makes the chip really toggle. The composer picker
(**Choose emoji or GIF**) shows the same tiles on both hosts: `l` →
**:regional_indicator_l:** first, a 23 px tile; `letter` → 30 cells, 26 of
them tiles; `regional_indicator_q` → Q first.

### Verification record

**Last verified:** 2026-12-29 (nightly maintenance). **Product commit:** `d311d7da` (GitLab origin/main; rooms-client 0.131.0, built from its release commit; seven commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-28 apart from random values, dates, timing and the changes this guide now describes. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261229/r1/`.

**Previous record:** 2026-12-28 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-27 apart from random values, dates and timing. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261228/r1/`.

**Previous record:** 2026-12-27 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** The Christmas scene was re-run with the date pinned to 24 December. New on `/rooms/`: a channel reaction toggles with `serverEmojis=` (`n1227e-channel-react-toggle`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-26 apart from random values, dates and timing. **Limitations:** the new steps ran on recorded stubs, not a store or daemon. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261227/r1/`.

**Previous record:** 2026-12-26 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** New on both hosts: voters and reactors while loading or unavailable (`n1226-poll-voters-states`, `n1226-reactor-states`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-25 apart from random values, dates and timing. **Limitations:** the new steps ran on recorded stubs, not a store or daemon. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261226/r1/`.

**Previous record:** 2026-12-25 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; three commits past `3e0ac28e`). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-24 apart from random values, timing and the differences named in the README pass note. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261225/r1/`.

**Previous record:** 2026-12-24 (nightly maintenance). **Product commit:** `3e0ac28e` (GitLab origin/main; rooms-client 0.127.0; one Helm commit past `24f28b9b`). **Scope:** New: 🔔 played on `/chat/` (`n1224-christmas-second-chat`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195, run-owned lanes), because the Aside CLI could not connect to its local daemon: 835 block runs, every block of this guide included. Against 2026-12-23 no step failed; the nine readings that differed are random stand-in values, sampled panel-exit frames and other timings. Two blocks that first misread while three streams ran together matched when re-run alone. **Limitations:** unchanged from the previous record, except that 🔔 has now played on both hosts. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261224/r1/`.

**Previous record:** 2026-12-23 (nightly maintenance). **Product commit:** `24f28b9b` (GitLab origin/main; rooms-client 0.127.0; 11 commits past `6abe757d`). **Scope:** New: the Christmas scene, played on both hosts (`n1223-christmas-scene-plays`, `-plays-chat`), and its emoji choice read on both. The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 to 18193, `/chat/` 18194 and 18195, openscape 18196, run-owned lanes), because the Aside CLI could not reach its local daemon: 786 block runs, every block of this guide included. Against 2026-12-21 and 2026-12-22 no step failed for a product reason; blocks whose readings differed under load, or that the Chat Wrapped banner covered, matched when re-run alone without the banner, or differed only in random ids, sampled exit frames and timings. **Limitations:** 🔔 was played on `/rooms/` only. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261223/r1/`.

**Previous record:** 2026-12-21 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-20 pass). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes), because `aside guide` reported a newer CLI, which only the operator updates: 732 block runs, every block of this guide included. Against 2026-12-20 no step failed for a product reason; blocks whose readings differed under load matched when re-run alone. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261221/r1/`.

**Previous record:** 2026-12-20 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-19 pass). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes), because `aside guide` reported a newer CLI, which only the operator updates: 720 block runs, every block of this guide included. Against 2026-12-19 no step failed for a product reason. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261220/r1/`.

**Previous record:** 2026-12-19 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-18 pass). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes), because Aside could not inspect its windows all night: 706 block runs, every block of this guide included. Blocks whose page did not boot under load were re-run alone. Against 2026-12-18 and 2026-12-17 no step newly failed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261219/r1/`.

**Previous record:** 2026-12-18 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-17 pass). **Scope:** The full scripted re-drive, driven in Aside for the first time (`aside repl` through the step translator `vomc-tools/aside/aside-run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes, storage cleared per block). Every block ran, including those of this guide; the 13 blocks that need a network route or a file upload ran on agent-browser. Against 2026-12-17 no step newly failed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261218/r1/`.

**Previous record:** 2026-12-17 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; one commit past `3d43e5a7`, which adds `/compact`). **Scope:** New: the **Replying to** strip for a poll, both hosts. Also the full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186, `/chat/` 18187, openscape 18188, run-owned lanes): all 546 block runs finished, including every block that belongs to this guide, with no new failing step against 2026-12-16. **Limitations:** the new proofs use stub sessions, stores and fetch answers, so they cover what the app shows and sends, not the wire. The others are unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261217/r1/`.

**Previous record:** 2026-12-16 (nightly maintenance). **Product commit:** `3d43e5a7` (GitLab origin/main; rooms-client 0.127.0; one commit past `fc7e2301`, a Docker base-image digest with no source change). **Scope:** New: poll controls, the composer's choices and a reply to a poll, both hosts. Also the full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186, `/chat/` 18187, openscape 18188, run-owned lanes): all 459 block runs finished, including every block of this guide, and matched the 2026-12-15 logs step by step apart from last night's load failures, random stand-in values and sampled panel states. **Limitations:** Real votes. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261216/r1/`.

**Previous record:** 2026-12-15 (nightly maintenance). **Product commit:** `fc7e2301` (GitLab origin/main; rooms-client 0.127.0; three commits past `5549214b`: a server emoji drawn large in the who-reacted card (`d89aa5a2`), its name as a quiet caption (`82f04a65`), and whole-role picks in Create Topic (`fc7e2301`)). **Scope:** the reaction-row bullet now names the server-emoji card heading, proved on `/rooms/` by the `n1215-reactors-*` blocks (custom-emojis.md, "Driven 2026-12-15"). The rest of the guide is carried by the full re-drive recorded in the README pass note. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261215/r1/`.

**Previous record:** 2026-12-14 (nightly maintenance). **Product commit:** `5549214b` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-13 pass). **Scope:** The full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18189 in two streams, `/chat/` 18190, openscape 18191, run-owned lanes). All 446 block runs finished, so every block of this guide ran tonight, including the per-night sub-feature blocks that the 2026-12-13 pass did not reach. Each step was compared with the 2026-12-11 logs, and the `n1212` blocks with the 2026-12-13 logs: 3146 steps identical, 531 numbers only, and nine other differences. Those were random custom-emoji stand-in code points and a UUID, three sampled sheet and panel-exit states, and two load races (`sealed-copy-approve` step 09 and `nav-core` step 45) that matched when re-run alone. The same 25 known steps failed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261214/r1/`.

**Previous record:** 2026-12-13 (nightly maintenance). **Product commit:** `5549214b` (GitLab origin/main; rooms-client 0.127.0; one commit past `d1f4be88`: dompurify 3.4.17 → 3.5.0, no source change). **Scope:** A time-boxed scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18189 in two streams, `/chat/` 18190, run-owned lanes), compared step by step with the 2026-12-11 logs. This guide's own blocks all ran. Over the 274 blocks that finished (440 ran on 2026-12-11), 1997 steps were identical and 338 differed only in numbers. The 20 other differences, in six blocks, came from pages that had not booted under load or from sampled panel-exit animation states. Re-running those six blocks alone matched 2026-12-11 apart from the samples. Every other failing step is a known one. **Limitations:** unchanged from the previous record. The older per-night sub-feature blocks that did not finish tonight keep their 2026-12-11 proof. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261213/r1/`.

**Previous record:** 2026-12-11 (nightly maintenance). **Product commit:** `d1f4be88` (GitLab origin/main; rooms-client 0.127.0; three commits past `00128c25`: who may create, move and delete roles (`05bc9354`), the pair scripts signing in through `/auth-v2` (`d1f4be88`), and a CI switch). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), then the `n1207`, `n1208`, `n1209`, `n1210`, motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-10 logs: apart from ids, sampled animation states and the random stand-in characters of custom emojis, nothing changed (streams 3011 steps identical, 16 numbers only, the same 24 known failing steps). **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261211/r1/`.

**Previous record:** 2026-12-10 (nightly maintenance). **Product commit:** `00128c25` (GitLab origin/main; rooms-client 0.127.0; three commits past `57781089`: the composer's cross-tab draft lease and ZKP-only password sign-in). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), then the `n1207`, `n1208`, `n1209`, motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-09 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. Line citations into `Composer.tsx` and `lib/session.ts` re-pointed to `00128c25` by the kept remapper, each content-checked. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261210/r1/`.

**Previous record:** 2026-12-09 (nightly maintenance). **Product commit:** `57781089` (GitLab origin/main; rooms-client 0.127.0; six commits past `86a37374`). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-08 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. Added from source (`57781089`): a poll vote now reaches a topic's older rows; the lane helpers are proved at the method level in message-editing.md. **Limitations:** a vote on a real older topic row is not driven; otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261209/r1/`.

**Previous record:** 2026-12-08 (nightly maintenance). **Product commit:** `86a37374` (GitLab origin/main; rooms-client 0.127.0). Its tree equals `d7dab2cd`, because `86a37374` reverts the 2026-12-07 redesign and its follow-ups. **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-07 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261208/r1/`.

**Previous record:** 2026-12-07 (nightly maintenance). **Product commit:** `d7dab2cd` (GitLab origin/main; rooms-client 0.127.0; unchanged since the 2026-12-05 pass). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-06 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261207/r1/`.

**Previous record:** 2026-12-06 (nightly maintenance). **Product commit:** `d7dab2cd` (GitLab origin/main; rooms-client 0.127.0; unchanged since the 2026-12-05 pass). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-05 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261206/r1/`.

**Previous record:** 2026-12-05 (nightly maintenance). **Product commit:** `d7dab2cd` (GitLab origin/main; rooms-client 0.127.0; six commits past `5cf93422`: `/resolve`, resolve-prompt and Add People focus from the topic menu, and badge posting with the auto-send switch removed). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-04 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261205/r1/`.

**Previous record:** 2026-12-04 (nightly maintenance). **Product commit:** `5cf93422` (GitLab origin/main; rooms-client 0.127.0; two commits past `811bbe49`: the category Notification Settings flyout and Create Topic opening from every entrance). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-03 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261204/r1/`.

**Previous record:** 2026-12-03 (nightly maintenance). **Product commit:** `811bbe49` (GitLab origin/main; rooms-client 0.127.0; one commit past `f72bacbc`: the watch Send switch). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-02 logs: apart from timing samples, ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261203/r1/`.

**Previous record:** 2026-12-02 (nightly maintenance). **Product commit:** `f72bacbc` (GitLab origin/main; 34 commits past `84f91cfb`: the channel topic in the header replacing alert Notes, custom emoji pictures, origin card, drawing in the box, compress and convert, Manage Emojis, DM message links, the stale lazy-surface copy). **Scope:** New tonight on `/rooms/`: a server emoji chip's 20 px picture in a 24 px chip and its hover showing only the reactors popover; the lazy failure copy is proved in update-and-recovery-notices.md. The rest by the re-drive. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261202/r1/`.

**Previous record:** 2026-12-01 (nightly maintenance). **Product commit:** `84f91cfb` (GitLab origin/main; 13 commits past `49bc8c00`: custom server emojis, alert header Notes in both header kinds, the topic list's Resolved view, the Board article card). **Scope:** the scripted re-drive; chip names, the picker count and the shell reactors note now account for custom server emojis (proved in custom-emojis.md). **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261201/r1/`.

**Previous record:** 2026-11-30 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; no commits past the 2026-11-29 pass). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-29 logs at the same tree: apart from timing samples and date drift, no step that passed then fails now. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261130/r1/`.

**Previous record:** 2026-11-29 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; no commits past the 2026-11-28 pass). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-28 logs at the same tree: apart from timing samples, date drift and last night's fixed steps, every step gave the same result. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261129/r1/`.

**Previous record:** 2026-11-28 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; 12 commits past `5acbd605`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, with the `notesForRoom` init script on every session. Every step was compared mechanically with the 2026-11-27 logs at `5acbd605`; apart from timing, dates and the blocks that crashed then on the `notesForRoom` fixture bug, every step gave the same result, so no regression came from the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261128/r1/`.

**Previous record:** 2026-11-27 (nightly maintenance). **Product commit:** `5acbd605` (GitLab origin/main; rooms-client 0.125.0; 27 commits past `0f3fd22c`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, with a `notesForRoom` init script on every session (see alerts.md, Gotchas). Every block a judge flagged was re-run alone on this tree and on a baseline worktree at `0f3fd22c` (18189/18190); the results matched, so no regression came from the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261127/r1/`.

**Previous record:** 2026-11-26 (nightly maintenance). **Product commit:** `0f3fd22c` (GitLab origin/main; rooms-client 0.125.0; 7 commits past `557ee9ed`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time; two read-only judges compared every result with its expectation and each flagged block was re-run alone. The DM letter-tile reaction was re-driven through **Add reaction** (the bubble button's title): `ana:m1:🇱` and an L tile chip. This guide's source did not change in the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261126/r1/`.

**Previous record:** 2026-11-25 (nightly maintenance). **Product commit:** `557ee9ed` (GitLab origin/main; rooms-client 0.125.0; 11 commits past `9c697d6e`). **Scope:** new tonight: the letter tiles in the composer picker on `/rooms/` (18186) and `/chat/` (18187) (`l`, `letter`, `regional_indicator_q`), and a 🇱 reaction chip drawn as a tile in a `/rooms/` DM; the rest of the guide by the kept step runner. **Limitations:** a channel reaction chip is not drawn by the fixture; the tile's cap-height centring (`afd1b543`) was not measured; the reactors header tile was not opened. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261125/r1/`.

**Previous record:** 2026-11-24 (nightly maintenance). **Product commit:** `9c697d6e` (GitLab origin/main; rooms-client 0.125.0; 22 commits past `4b6f42b4`). **Scope:** the scripted core-path re-drive of this guide's recipes (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world); every failed or disagreeing step was re-run alone. This guide's source did not change in the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261124/r1/`.

**Previous record:** 2026-11-22 (nightly maintenance). **Product commit:** `4b6f42b4` (GitLab origin/main; rooms-client 0.124.0; one commit past `84e88e56`). **Scope:** `/rooms/` (18186): the closed-poll results (57%, 29%, 14%, 0%); the roster cache (**roster loads: 1** across two opens); the poll composer and a local vote (8 · 80% → 9 · 82%); the three reaction chips; **See who reacted** → **Reactions**; the emoji picker (1870 buttons); the overflow chip; two fall scenes timed at about 1.18 s in a fresh visible session. **Limitations:** **Close poll**, the ❓ scene and emoji search were not driven tonight. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261122/r1/`.

**Previous record:** 2026-11-20 (nightly maintenance). **Product commit:** `7e3f0cde` (GitLab origin/main; rooms-client 0.122.0; 16 commits past `12f1ea24`). **Scope:** `/rooms/` (18193): `poll-results-fixture.html` reads **Final results · 14 votes** with the four options; `fixture.html?surface=poll-ux` mounts **Show results**, **Close poll**, **Create another poll** and **Post poll**. **Limitations:** a mount check only; no vote, reaction or scene was driven tonight. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261120/r1/`.

**Previous record:** 2026-11-17 (nightly maintenance). **Product commit:** `c18cfa37` (GitLab origin/main; rooms-client 0.119.0; 14 commits past `96644a29`). **Scope:** `/rooms/` (18171): `surface=reaction-scene-integration` in a visible page read 😭 fall 1213 ms, 🤬 **fall** 1124 (it was shake), 🤔 pulse 1108 and 😱 shake 1235. With `reaction-scene-fixture.tsx` imported into `surface=reaction-polish`, ❓ ❔ 🤨 each played `reaction-scene--question` (about 1.6–1.7 s) and ⁉️ played `double-take` (2027 ms). The composer's **Choose emoji or GIF (⌘E)** picker on `shell-fixture.html?view=room&alerts=quiet` (people stub) listed 15 hits for `?` (`:question:`, `:grey_question:`, `:interrobang:`, `:thinking:`, `:raised_eyebrow:` …) and ❗ ❕ ⁉️ ‼️ for `!`; `/chat/` (18172) listed the same 15 for `?`. **Limitations:** the question scene was not driven on `/chat/`, and no scene came from a real in-shell reaction; polls were not re-driven (the 2026-11-09 record stands). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261117/r1/` (frames 05, 13, 14).

**Previous record:** 2026-11-09 (nightly maintenance). **Product commit:** `82390825` (GitLab origin/main; rooms-client 0.114.0; 49 commits past `08fe407b`). **Scope:** `/rooms/` and `/chat/` `fixture.html?surface=reaction-polish` (**See who reacted** opens **Reactions**) and `surface=poll-ux` (the poll card and **Create poll in #chat**). **Limitations:** reaction scenes and super reactions not re-driven tonight. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261109/r1/`.

**Previous record:** 2026-11-08 (nightly maintenance). **Product commit:** `08fe407b` (GitLab origin/main; rooms-client 0.112.0; unchanged since the 2026-11-07 pass). **Scope:** `/rooms/` (18183) and `/chat/` (18184) `fixture.html?surface=reaction-polish`: **See who reacted** opens **Reactions**. **Limitations:** polls only by the route smoke. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261108/r1/`.

**Previous record:** 2026-11-07 (nightly maintenance). **Product commit:** `08fe407b` (GitLab origin/main; rooms-client 0.112.0; 89 commits past `ea399e62`). **Scope:** `/rooms/` (18180) and `/chat/` (18181) `fixture.html?surface=reaction-polish`: **See who reacted** opens **Reactions**. **Limitations:** polls and scenes only by the route smoke. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261107/r1/`.

**Previous record:** 2026-11-06 (nightly maintenance). **Product commit:** `ea399e62` (GitLab origin/main; rooms-client 0.111.0; 74 commits past `873a57ce`). **Scope:** `/rooms/` (18180) and `/chat/` (18181) `fixture.html?surface=reaction-polish`: **See who reacted** opens **Reactions**. **Limitations:** polls and scenes only by the route smoke. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261106/r1/`.

**Previous record:** 2026-11-05 (nightly maintenance). **Product commit:** `873a57ce` (GitLab origin/main; rooms-client 0.109.1; 17 commits past `ce14d4ba`). **Scope:** `/rooms/` (18170) `fixture.html?surface=reaction-polish`: hover the row, **See who reacted** opens the dialog **Reactions**. **Limitations:** polls and reaction scenes only by route smoke. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261105/r1/` (`38`).

**Previous record:** 2026-11-04 (nightly maintenance). **Product commit:** `ce14d4ba` (GitLab origin/main; rooms-client 0.109.1; 16 commits past `ba4389e7`). **Scope:** `/rooms/` (18160): `poll-results-fixture` **Final results · 14 votes**; `fixture.html?surface=reaction-polish` → hover the row → **See who reacted** → the **Reactions** dialog (the tools are `display: none` until hover; see Gotchas). **Limitations:** the scene families and the vote settle were not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261104/r1/` (`react-02`).

**Previous record:** 2026-11-03 (nightly maintenance). **Product commit:** `ba4389e7` (GitLab origin/main; rooms-client 0.108.0; one CI-only commit past `3f8f24bc`). **Scope:** `/rooms/` (18143): **Final results · 14 votes**; `poll-cache-fixture` **Show results** twice → **roster loads: 1**; **Create poll in #chat**; `reaction-polish` hover **Message from Mira Chen** → **See who reacted** → **Reactions** dialog. **Limitations:** the reaction scene families were not re-driven; their 2026-11-01 records stand. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261103/r1/` (`poll-01`, `rx-01`).

**Previous record:** 2026-11-02 (scheduled maintenance). **Product commit:** `3f8f24bc` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18141): `poll-results-fixture` **Final results · 14 votes**; `poll-cache-fixture` two **Show results** → `roster loads: 1`; `surface=poll-ux` **Create poll in #chat** with **ye** 8 · 80% and **nay** 2 · 20% after a 3.5 s mount; `surface=reaction-polish` hover **Message from Mira Chen** → **Add a reaction** → dialog **Choose an emoji**, and **See who reacted** → dialog **Reactions**. **Limitations:** no vote settle or scene lifetimes this pass; `/chat/` galleries not driven. Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261102/r1/`.

**Previous record:** 2026-11-02 (nightly maintenance). **Product commit:** `3f8f24bc` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18137): `poll-results-fixture` **Final results · 14 votes** (57 / 29 / 14 / 0 %); `poll-cache-fixture` **roster loads: 1** after two **Show results**; `surface=poll-ux` **nay** → **ye 8 · 73%**, **nay 3 · 27%** (the `/chat/` gallery renders ye 8 · 80% / nay 2 · 20%); `surface=reaction-polish` → **See who reacted** → the **Reactions** dialog (🔥 6, 🐐 1, 🤍 4); `surface=reaction-scene-integration` in a visible page: fall 1125 ms, shake 1286, pulse 1051, **burst** 1592. **Limitations:** the gallery's **See who reacted** and **Add a reaction** buttons mount a beat after load (a read at about 1 s saw only the chips); rise and shimmer still need a seeded chip; the emoji picker was not re-opened. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261102/r1/`.

**Previous record:** 2026-11-01 (nightly maintenance). **Product commit:** `936f5b64` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18137): `poll-results-fixture` **Final results · 14 votes** (57% / 29% / 14% / 0%); `poll-cache-fixture` **roster loads: 0**; `surface=poll-ux` Escape closed **Create poll in #chat** and **ye 8 · 80%** settled to **ye 9 · 82%**; `surface=reaction-polish` **See who reacted** → **Reactions** (🔥 6 / 🐐 1 / 🤍 4) and **Add a reaction** → **Choose an emoji**; `surface=reaction-scene-integration` with `reduced-motion` removed: fall 1178–1195 ms, shake 1210–1237, pulse 1013–1062 and, new, 👏🏽 **burst** 1594 ms. `/chat/` (18138): the `poll-ux` vote settle and the scene families. **Limitations:** rise and shimmer need a chip outside the seeded row; vote persistence and a scene from a real in-shell reaction stay pending. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261101/r1/` (`polls-01` to `polls-03`, `gallery-01-rooms`, `gallery-01-chat`).

**Previous record:** 2026-10-31 (nightly maintenance). **Product commit:** `936f5b64` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18135): `poll-results-fixture` **Final results · 14 votes** (57% / 29% / 14% / 0%); `poll-cache-fixture` **Show results** twice → `roster loads: 1`; `fixture.html?surface=poll-ux` **ye 8 · 80%** → **ye 9 · 82%**; `surface=reaction-polish` **See who reacted** → **Reactions** (🔥 6 / 🐐 1 / 🤍 4) and **Add a reaction** → **Choose an emoji** (1,870 buttons, **Search emoji**). `/chat/` (18136): the `poll-ux` vote settle and the **Reactions** dialog. **Limitations:** Vote and reaction persistence; the themed scenes were not re-driven (2026-10-27 stands); to-do event reactions. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261031/r1/`.

**Previous record:** 2026-10-30 (scheduled maintenance). **Product commit:** `47cb13bf` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/`: `poll-results-fixture` **Final results · 14 votes**; `poll-cache-fixture` **Show results** twice with `roster loads: 1`; `fixture.html?surface=poll-ux` **Create poll in #chat**; on `reaction-polish`, after hovering **Message from Mira Chen**, **See who reacted** → **Reactions** and **Add a reaction** → **Choose an emoji** (1,870 buttons); `reaction-scene-integration` mounted its chips. **Limitations:** Vote and reaction persistence. Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261030/r1/` (frame 29).

**Previous record:** 2026-10-29 (nightly maintenance). **Product commit:** `cdfb1b0f` (origin/main; rooms-client 0.108.0). **Scope:** `poll-results-fixture` read `Final results · 14 votes`; `poll-cache-fixture` `roster loads: 0`. On `fixture.html?surface=poll-ux`, the **Create poll in #chat** dialog covers the card until Escape; then **ye 8 · 80%** settled to **ye Selected 9 · 82%** (nay **2 · 18%**). On `surface=reaction-polish`, **See who reacted** opened **Reactions** (🔥 6 / 🐐 1 / 🤍 4, six reactors) and **Add a reaction** opened **Choose an emoji** (DOM click by label). **Limitations:** Vote persistence and reaction toggles need the daemon-pair lane. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261029/r1/` (frames 12–13, 43–44, 66–67).

**Previous record:** 2026-10-28 (nightly maintenance). **Product commit:** `2dd7aad1` (origin/main). **Scope:** `poll-results-fixture` read `Final results · 14 votes` and `poll-cache-fixture` `roster loads: 0`. On `fixture.html?surface=poll-ux`, Escape closed **Create poll in #chat**, and the option `button` **ye 8 · 80%** (the accessible name has a space; older records write `ye8`) settled to **ye Selected 9 · 82%**. On `surface=reaction-polish`, **See who reacted** opened **Reactions** (🔥 6 / 🐐 1 / 🤍 4, six reactors) and **Add a reaction** opened **Choose an emoji**; both are hover-revealed, so `find role button` misses them and a DOM click by `aria-label` or `title` was used. **Limitations:** Reaction scenes, vote persistence, multi-user delivery and `/chat/` were not driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261028/r1/` (frames 31, 38).

**Previous record:** 2026-10-27 (maintenance re-drive). **Product commit:** `6c15b0fb286e9dc1b6cb130c9c97cd7e0afa9254` (origin/main). **Scope:** It adds the two paths the nightly record below left undriven. (1) On `fixture.html?surface=poll-ux`, Escape closed **Create poll in #chat**, and clicking the option `ye8 · 80%` settled the local vote to 82%. (2) On `?surface=reaction-scene-integration`, with `reduced-motion` removed, rising 😭 😭 🤬 🤔 produced `family-fall` 1122 ms, `family-shake` 1201 ms and `family-pulse` 1002 ms; the first 😭 was the lazy-chunk miss. `poll-results-fixture` ("Final results · 14 votes") and `poll-cache-fixture` (`roster loads: 0` before any **Show results**) were re-read. **Limitations:** Burst, rise and shimmer families, vote persistence, multi-user delivery and `/chat/` remain pending. Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261027/r1/` (frame 17).
