# Mermaid rendering

## Sub-features

- A fenced `mermaid` block in a persisted channel message renders as an inline SVG diagram.
- The same fence in a direct message uses the identical renderer and safety fallback.
- Invalid or refused Mermaid stays visible as authored code.
- The inline diagram is a keyboard-focusable button named `Open Mermaid diagram as PNG`.
- Enter or click opens the PNG preview region named `Mermaid diagram PNG preview. Right-click or press Shift+F10 for actions.`
- The SVG view box contains the live rendered content, including long labels.

- Library reading mode and editor preview render attribute-free Mermaid label breaks (`<br>`, `<br/>`, `<br />`) without changing source.
- A linked-message card (a message link on its own line) renders the target's markdown, code and Mermaid through `MessageText` (`908855a1`). A message link inside a card stays an inline citation, so cards never nest.
- Rendered diagrams are cached per viewer and purged at logout or account switch (`2e1100a5`, `lib/mermaid-svg-cache.ts`). This is not visible in the fixture. Diagrams must simply still render, and unit tests cover the cache.

## How to get to it (user POV)

Post a fenced Mermaid block in a channel or DM. The message should show the diagram in place of the code fence. Focus the diagram and press Enter, or click it, to open the PNG preview.

## Driving it with control-om-chat

Use the whole-shell fixture with `mermaid=1`:

```bash
export OM_CHAT_LANE_PORT=<assigned-port>
control-om-chat up
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=room&alerts=quiet&mermaid=1')"
agent-browser wait --fn 'document.querySelector(".doc-mermaid svg") !== null'
agent-browser snapshot -i -c
```

The DM route is `tools/visual/shell-fixture.html?view=dm&dm=ana&alerts=quiet&mermaid=1`. On both routes, drive the button named `Open Mermaid diagram as PNG`, then check for the named preview region.

Linked-message card: on the room route, send a standalone share link to the seeded Mermaid post. At `afabb11c` it is still seq 116, but re-measure, because the fixture's `post()` counter (`shell-fixture.tsx:1037`) shifts when seeds change:

```bash
agent-browser find role textbox fill --name 'Message #ops · $ for markets · /chart to post one' 'https://openmarket.xyz/chat/room/ops/msg/116'
agent-browser press Enter
agent-browser eval '(()=>{const r=[...document.querySelectorAll("[data-message-row]")].pop();return JSON.stringify({author:r.querySelector(".forwarded-author")?.innerText,svg:r.querySelectorAll(".forwarded-content .doc-mermaid svg").length})})()'
```

Expect author `kyle` and one svg. Then send a link to that new post (seq 117). Expect one `.forwarded-content`, zero nested `.forwarded-content`, and an inline citation `↩ #·116`. The origin must be `OM_CHAT_SHARE_ORIGIN` (`https://openmarket.xyz/chat`, `share-links.ts:4`). The fixture's `?links=1` plain URLs are not share links and never make a card.

For clipping checks, compare `svg.getBBox()` with `svg.viewBox.baseVal`. The view box must contain the content on all four sides. The Playwright recipe is `tools/visual/mermaid-message.visual.ts`.

For library documents, use `tools/visual/shell-fixture.html?view=room&doc=server&mermaid=labels&alerts=quiet`. This seats all three diagrams from OpenScape 2D vs 3D in the real DocPane. Open **Edit**, open a diagram preview, choose **Edit Mermaid Source**, and move the cursor to **End of diagrams.** The selected fence reveals its original source; moving away restores its diagram. **Publish** stays disabled until bytes change. The maintained recipe is `tools/visual/mermaid-library.visual.ts`.

## Gotchas

- `packages/chat-ui/test/message/full-render.test.ts` mounts a room `MessageRow`. It does not prove the real `DmTape` path.
- DOM presence alone misses clipped charts. Inspect a screenshot and assert content containment against the live SVG view box.
- Mermaid rendering and the PNG preview are lazy, and the diagram renders only
  once its row is on screen: before scrolling, `.doc-mermaid` is absent and
  **Open Mermaid diagram as PNG** cannot be found. Scroll `#msg-ops-116` into
  view first (re-measured 2026-10-30). Then wait for `.doc-mermaid svg` before taking refs or screenshots.
- The shell fixture currently emits an existing React textarea `value` warning. Treat only that exact warning as baseline; new console errors still fail the visual recipe.
- Mermaid accessibility directives belong inside the diagram declaration, after `flowchart LR` for this fixture.
- **The `/chat/` fixture has no `?mermaid=1` seed** (`apps/cloud/tools/visual/shell-fixture.tsx` has no mermaid branch). On that host a linked-message card renders, but it resolves seq 116 to a plain message, so the diagram-in-card proof is `/rooms/`-only until the cloud fixture gains the seed.

- Assert visible label text, multiple line positions, and positive SVG bounds. The DOM-only Mermaid harness can return an empty SVG successfully. An SVG count alone does not prove rendering.
- The shell fixture must set `dockedDocCollapsed: false`; its truthy fallback otherwise hides every docked document.

### Verification record

**Last verified:** 2026-12-11 (nightly maintenance). **Product commit:** `d1f4be88` (GitLab origin/main; rooms-client 0.127.0; three commits past `00128c25`: who may create, move and delete roles (`05bc9354`), the pair scripts signing in through `/auth-v2` (`d1f4be88`), and a CI switch). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), then the `n1207`, `n1208`, `n1209`, `n1210`, motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-10 logs: apart from ids, sampled animation states and the random stand-in characters of custom emojis, nothing changed (streams 3011 steps identical, 16 numbers only, the same 24 known failing steps). **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261211/r1/`.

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

**Previous record:** 2026-11-27 (nightly maintenance). **Product commit:** `5acbd605` (GitLab origin/main; rooms-client 0.125.0; 27 commits past `0f3fd22c`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, with a `notesForRoom` init script on every session (see alerts.md, Gotchas). Every block a judge flagged was re-run alone on this tree and on a baseline worktree at `0f3fd22c` (18189/18190); the results matched, so no regression came from the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261127/r1/`.

**Previous record:** 2026-11-26 (nightly maintenance). **Product commit:** `0f3fd22c` (GitLab origin/main; rooms-client 0.125.0; 7 commits past `557ee9ed`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time; two read-only judges compared every result with its expectation and each flagged block was re-run alone. This guide's source did not change in the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261126/r1/`.

**Previous record:** 2026-11-25 (nightly maintenance). **Product commit:** `557ee9ed` (GitLab origin/main; rooms-client 0.125.0; 11 commits past `9c697d6e`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time; every failing step was re-run alone and compared with this guide. This guide's source did not change in the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261125/r1/`.

**Previous record:** 2026-11-24 (nightly maintenance). **Product commit:** `9c697d6e` (GitLab origin/main; rooms-client 0.125.0; 22 commits past `4b6f42b4`). **Scope:** the scripted core-path re-drive of this guide's recipes (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world); every failed or disagreeing step was re-run alone. This guide's source did not change in the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261124/r1/`.

**Previous record:** 2026-11-22 (nightly maintenance). **Product commit:** `4b6f42b4` (GitLab origin/main; rooms-client 0.124.0; one commit past `84e88e56`). **Scope:** `/rooms/` (18186), each in its own session: the inline diagram on `msg-ops-116` inside its viewBox; **Open Mermaid diagram as PNG**, Escape, and Enter on the focused host; a message link drawing the linked card with the diagram, and a link to that card not nesting; the DM diagram and its preview; three diagrams in the `mermaid=labels` doc. `/chat/` (18187): the linked card with the author and no diagram (no seed). **Limitations:** an invalid fence was sent and the row kept its code, but the row also held other icons, so the "no diagram" half was not isolated. Edit Mermaid Source and export were not driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261122/r1/`.

**Previous record:** 2026-11-20 (nightly maintenance). **Product commit:** `7e3f0cde` (GitLab origin/main; rooms-client 0.122.0; 16 commits past `12f1ea24`). **Scope:** `/rooms/` (18193), `?view=room&alerts=quiet&mermaid=1`: one `.doc-mermaid` with one `svg` after scrolling it into view. **Limitations:** a mount check only; the forward card and the DM route were not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261120/r1/`.

**Previous record:** 2026-11-09 (nightly maintenance). **Product commit:** `82390825` (GitLab origin/main; rooms-client 0.114.0; 49 commits past `08fe407b`). **Scope:** `/rooms/` (18183) `mermaid=1`, with the people stub: one `.doc-mermaid svg`. **Limitations:** the cloud host has no mermaid seed. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261109/r1/`.

**Previous record:** 2026-11-08 (nightly maintenance). **Product commit:** `08fe407b` (GitLab origin/main; rooms-client 0.112.0; unchanged since the 2026-11-07 pass). **Scope:** `/rooms/` (18183) `mermaid=1`: one `.doc-mermaid svg`; `/chat/` (18184) renders none (no seed). **Limitations:** the cloud host has no mermaid seed. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261108/r1/`.

**Previous record:** 2026-11-07 (nightly maintenance). **Product commit:** `08fe407b` (GitLab origin/main; rooms-client 0.112.0; 89 commits past `ea399e62`). **Scope:** `/rooms/` (18180) `view=room&mermaid=1`: one `.doc-mermaid svg`. **Limitations:** the `/chat/` fixture has no `mermaid` seed; the DM PNG button not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261107/r1/`.

**Previous record:** 2026-11-06 (nightly maintenance). **Product commit:** `ea399e62` (GitLab origin/main; rooms-client 0.111.0; 74 commits past `873a57ce`). **Scope:** `/rooms/` (18180) `view=room&mermaid=1`: one `.doc-mermaid svg`. **Limitations:** the DM PNG button and preview region not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261106/r1/`.

**Previous record:** 2026-11-04 (nightly maintenance). **Product commit:** `ce14d4ba` (GitLab origin/main; rooms-client 0.109.1; 16 commits past `ba4389e7`). **Scope:** `/rooms/` (18160) `?view=dm&dm=ana&mermaid=1`: the **Open Mermaid diagram as PNG** button mounts after scrolling into view. **Limitations:** the preview region and the doc diagrams were not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261104/r1/`.

**Previous record:** 2026-11-03 (nightly maintenance). **Product commit:** `ba4389e7` (GitLab origin/main; rooms-client 0.108.0; one CI-only commit past `3f8f24bc`). **Scope:** `/rooms/` (18143) `mermaid=1`: **Open Mermaid diagram as PNG** → **Mermaid diagram.png** and the region **Mermaid diagram PNG preview. Right-click or press Shift+F10 for actions.**; `doc=server&mermaid=labels` mounts after a 5 s wait. `/chat/` has no `mermaid=1` seed (as documented). **Limitations:** unchanged. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261103/r1/` (`mm-*`).

**Previous record:** 2026-11-02 (nightly maintenance). **Product commit:** `3f8f24bc` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18137) `mermaid=1`: **Open Mermaid diagram as PNG** → dialog **Mermaid diagram.png** with an `img`; `/chat/` (18138): `mermaid=1` seeds nothing (0 diagrams, 0 linked cards), as documented. **Limitations:** the DM diagram was not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261102/r1/`.

**Previous record:** 2026-11-01 (nightly maintenance). **Product commit:** `936f5b64` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18137): `?view=room&mermaid=1` renders one `.doc-mermaid svg` once scrolled into view, and **Open Mermaid diagram as PNG** opens the **Mermaid diagram.png** dialog with the **Mermaid diagram PNG preview** region and one image; `?view=dm&dm=ana&mermaid=1` renders the DM diagram. `/chat/` (18138): sending `https://openmarket.xyz/chat/room/ops/msg/116` renders the linked-message card (**kyle**) with no diagram. **Limitations:** the labels document (`doc=server&mermaid=labels`) was load-smoked only; the diagram cache stays unit-test only. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261101/r1/` (`mermaid-01`, `chat-14`).

**Previous record:** 2026-10-31 (nightly maintenance). **Product commit:** `936f5b64` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18135) `?view=room&alerts=quiet&mermaid=1`: `#msg-ops-116` rendered one `.doc-mermaid svg`; **Open Mermaid diagram as PNG** mounted the region **Mermaid diagram PNG preview. Right-click or press Shift+F10 for actions.** `/chat/` (18136): sending `https://openmarket.xyz/chat/room/ops/msg/104` rendered a linked card with `.forwarded-author` **kyle** and `.forwarded-content`. **Limitations:** The DM diagram, library doc diagrams, the PNG export, cache purge and refused diagrams were not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261031/r1/`.

**Previous record:** 2026-10-30 (scheduled maintenance). **Product commit:** `47cb13bf` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` `?mermaid=1`: after scrolling `#msg-ops-116` into view, `.doc-mermaid` named **Open Mermaid diagram as PNG** opened the region **Mermaid diagram PNG preview. Right-click or press Shift+F10 for actions.** **Limitations:** The DM route, `mermaid=labels` and `/chat/` were not re-driven. Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261030/r1/` (frames 20, 23).

**Previous record:** 2026-10-29 (nightly maintenance). **Product commit:** `cdfb1b0f` (origin/main; rooms-client 0.108.0). **Scope:** `?view=room&alerts=quiet&mermaid=1` rendered `.doc-mermaid` with an `svg` and the control **Open Mermaid diagram as PNG**. **Limitations:** `/chat/` and the diagram cache not driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261029/r1/` (frames 08, 37).

**Previous record:** 2026-10-28 (nightly maintenance). **Product commit:** `2dd7aad1` (origin/main). **Scope:** `?view=room&alerts=quiet&mermaid=1`: `msg-ops-116` rendered `.doc-mermaid` with an `svg` and the control **Open Mermaid diagram as PNG**. **Limitations:** The preview region, the linked-message cards, the DM route, `/chat/`, unsafe or invalid diagrams and the PNG export were not driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261028/r1/` (frame 15).

**Previous record:** 2026-10-27. **Product commit:** `6c15b0fb286e9dc1b6cb130c9c97cd7e0afa9254` (origin/main). **Scope:** `?mermaid=1`: `msg-ops-116` rendered `.doc-mermaid` with the `role=button` control **Open Mermaid diagram as PNG**. **Limitations:** The preview region, the linked-message cards (seq 116/117), the DM route, `/chat/`, unsafe or invalid diagrams and the cache were not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261027/r01/` (frame 28). Previous record: 2026-10-26 at `5820fbea`.
