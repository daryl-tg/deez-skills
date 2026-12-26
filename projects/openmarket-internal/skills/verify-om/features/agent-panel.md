# The dashboard agent panel

*Re-driven 2026-12-27 (nightly), tree `5a3056f21` (origin/main, v0.513.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`), a real `build:dashboard` bundle, a scripted model, agent-browser at 1400x900. In the panel: the starting state, the page-context preview, a message and its reply. **First drive of a reload while the panel's own reply was running:** the turn ran on, the reopened panel showed the older messages, and the question and its reply appeared by themselves within 6 seconds. Over curl: a hang-up, the reattach after `Last-Event-ID`, a joined `clientMessageId`, the non-numeric id's 400, and `/chat/compact` with a bad summary. The dropped approval card is still so. Not driven: paged reads, `history-damage`, the 10-minute keep. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261227/r1/` (`cli/36`, `ui/01` to `ui/04`).*

*Re-driven 2026-12-19 (nightly), tree `ae426e9ff` (origin/main, v0.511.0+internal; #3028, #3027), one bare lane on 18140 through `bootstrap.internal.ts` (PR #24's wrapper from a scratch copy, pinned Bun 1.4.3, dummy data key, dead service URLs, a real `build:dashboard` bundle) and the stand-in model on 18143. `turn-resume` (#3028), live over curl: a client that hung up after the first frame did not stop the turn, and its reply landed in `/chat/history`; `GET /chat/turn` reattached after `Last-Event-ID: 1` and streamed frames 2 to 14; a resend of the same `clientMessageId` joined with no second model request; `/chat/cancel` ended a dropped turn with `turn.error` `cancelled`; 10 minutes after the end the turn answered 404 `turn_not_found` and the same `clientMessageId` ran a new turn. In the panel an order card was raised and dropped at once (Gotchas). Not driven: a reload in `/rooms` (verify-om-chat owns it), reattach with an agent secret, a roster turn. Aside could not drive (its browser profile was not connected), so the panel ran on agent-browser. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261219/r1/` (`http/01-drop.txt` to `http/07-retention.txt`, `04-panel-order-card.png`).*

*Re-driven 2026-12-16 (nightly), tree `780b8a62f` (origin/main, v0.511.0+internal), one bare lane on 18140 through `bootstrap.internal.ts` (dummy data key, stand-in model on 18143). Daemon facts behind two sub-features, driven through `om chat` rather than the door: a successful compaction (`compact-door`'s pass), and what the turn after `history-damage` does to the store (Gotchas). The dashboard panel was not opened. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261216/r1/` (`tui/25-*`, `cli/31-rows-after-damage.txt`).*

*Re-driven 2026-12-15 (nightly), tree `97744ed86` (origin/main, v0.511.0+internal), one bare lane on 18140 through `bootstrap.internal.ts` (PR #24's wrapper from a scratch copy, pinned Bun 1.4.3, dummy data key, dead service URLs), the stand-in model on 18143 for the daemon. Only the daemon's chat door was driven, with curl, for two new sub-features. `compact-door` (#2997): `POST /chat/compact` with nothing stored answered 200 `nothing_to_compact`, a GET 405, a 600-character `keep` 400 and a numeric `keep` 400; after three turns it answered 502 `failed` (`Couldn't compact: the model's summary failed. Nothing changed. Run /compact again.`) and `messageCount` stayed 6, because the stand-in model cannot write a summary. `history-damage` (#2996): one stored row made unreadable, the lane restarted, and the next turn's `sent` context carried `[history: 1 earlier message could not be read]`. The panel was not reopened. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261215/r1/` (`http/40-*` to `http/51-*`).*

*Re-driven 2026-12-13 (nightly), tree `2586b9c4fb` (origin/main, v0.511.0+internal), guest lane on 18160 through `bootstrap.internal.ts` (PR #24's wrapper), a real `build:dashboard` bundle (701,140 bytes) built before boot, driven through Aside's REPL at 1400x900, no model on the lane. `Ask your agent` on `/alerts` opened `region "Ask your agent"`: `Ask OpenMarket`, `Open full conversation`, `Close agent panel`, `region "Messages"` (`Ask about this page, or tell me what you want to do.`), `Message your agent` (placeholder `Ask about this page…`), a disabled `Send message`, `Preview shared page context` (`Watches`), `Remove page context`, the status `Same agent and history as om chat`, and `Explain watches` / `Help me get started here`. A filled message and `Send message` drew `article "Your message"` and the alert `No LLM API key configured. Run \`om init\`, or export OPENMARKET_LLM_KEY for this shell.` with `button "Reload conversation"` and `link "Check connections"`; the suggestions left. Not re-driven: `/agent`, a real reply. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261213/r1/` (`ui/06-agent-panel-error.png`).*

*Re-driven 2026-11-22 (nightly), tree `01482928a5` (origin/main, v0.496.0+internal), guest lane on 18188 through `bootstrap.internal.ts`. With a fake model for the daemon: `Ask your agent` opened the panel (`Message your agent`, `Explain overview`, `Help me get started here`, the page-context buttons), one message drew the fake's reply in the panel, and `GET /chat/conversations` listed the thread with `messageCount` 2. The model received two requests (a title and the turn with 22 tools). Not re-driven: the guest refusal, view facts, paged market reads, `Open full conversation`. (Frame 04; `cli/53-*`.) Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261122/r1/`*

*Re-driven 2026-11-21 (nightly), tree `3c4839c59d` (origin/main, v0.496.0+internal), guest lane on 18188 through `bootstrap.internal.ts` with a fake model on 18191 for the daemon. `Ask your agent` opened the region with `Ask OpenMarket`, `Open full conversation`, `Close agent panel`, `Message your agent`, `Send message`, `Preview shared page context` and `Remove page context`; a sent message came back as `article "Agent response"` holding the fake model's line. The panel also listed the two turns typed in this lane's `om chat` minutes earlier: the dashboard panel and the terminal chat share one conversation. Not re-driven: the guest refusal (the lane had a model), tool calls, page context preview, paged market reads. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261121/r1/` (frame 03, `cli/62`, `cli/63`).*

*Re-driven 2026-11-11 (nightly), tree `0ad4768f66` (origin/main, v0.494.0), bare lane on 18183 (dummy `OM_API_KEY`, dead service URLs) with a scripted fake model on 18182. **Ask your agent**, a message, and the fake's reply in the panel; `POST /chat/turn` with no context streamed `assistant.text` then `turn.done` with `usage` and `stopReason`. The panel shares the om conversation, so it showed the TUI's earlier turns. The roster context on the same door is in [agent-chat-threads.md](agent-chat-threads.md). Not re-driven: the guest refusal, paged reads. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261111/r1/`.*

*Re-driven 2026-11-09 (nightly), tree `5bfa0ccf6` (origin/main, v0.492.0), guest lane on 18143, booted with no guest 429. on a guest lane plus a scripted fake: `Ask your agent`, a message, a reply; the panel shows the same conversation as `om chat`. Paging and view facts are not re-driven. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261109/r1/` (`panel.*`).*

*Re-driven 2026-11-07 (nightly), tree `05f450fc5` (origin/main, v0.492.0), guest lane on 18141 started with `--env OPENMARKET_LLM_PROVIDER=openai-compatible --env OPENMARKET_LLM_BASE_URL=http://127.0.0.1:18142/v1 --env OPENMARKET_LLM_MODEL=fake` and a scripted fake model on 18142. **First pass beyond the refusal:** the panel opened holding the three `POST /chat/turn` turns this run sent with curl (one global conversation), and a sent `hello from vomn-20261107 panel` came back as `article "Agent response"` reading `fake reply 5`. `POST /chat/turn` with the fake model calling `markets {pageSize:0, exchanges:["BINANCE_FUTURES"]}` streamed a `tool.result` whose `result` carried `modelViewChars: 23900`, `capped: false` and a `page` header (page 1 of 30, 806 rows, `next_cursor`); the same call with that `cursor` returned page 2; unfiltered `markets {pageSize:0}` returned `result_too_broad` (54.3M chars). Not re-driven: the no-LLM alert, `/connections`, `/agent`. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261107/r1/` (`04-agent-panel.png`, `05-agent-panel-reply.png`, `cli/95-98`).*

*Re-driven 2026-11-06 (nightly), tree `50fcc594b` (origin/main, v0.492.0), guest lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), booted at 19:18Z with no guest 429, host load average 10 falling to about 3.3. **Ask your agent** on `/alerts` opened `Ask OpenMarket`; a sent `hello from vom-nightly-20261106` got the alert ``No LLM API key configured. Run `om init`, or export OPENMARKET_LLM_KEY for this shell.`` with `Reload conversation` and `Check connections`. Evidence: `http://127.0.0.1:8098/vom-nightly-20261106/r1/` (`04-agent-panel.png`, `aria/agent-panel.txt`).*

*Re-driven 2026-11-04 (nightly), tree `9acb5fb56` (origin/main, v0.491.0), guest lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), booted in 2 s at 19:19Z with no guest 429, host load average about 3.5. **Ask your agent** on `/alerts` → `region "Ask your agent"`, `textbox "Message your agent"`, **Send message** disabled while empty → fill → send → the alert `No LLM API key configured. Run \`om init\`, or export OPENMARKET_LLM_KEY for this shell.` with `Reload conversation` and `Check connections`. Evidence: `http://127.0.0.1:8098/vom-nightly-20261104/r1/` (`dash/dash-40-agent-panel.png`).*

*Re-driven 2026-11-03 (nightly), tree `777ee7f21` (origin/main, v0.488.0), lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 2.8; the first `up` died on a guest sign-in 429 (35 minutes) and the lane booted in 3 s at 19:55Z. **Ask your agent** → `find role textbox fill … --name "Message your agent"` → **Send message** → the alert `No LLM API key configured. Run \`om init\`, or export OPENMARKET_LLM_KEY for this shell.` with **Reload conversation** and **Check connections**. `/agent` H1 `What can I help with?`. Evidence: `http://127.0.0.1:8098/vom-nightly-20261103/r1/` (`dash-40-agent-panel.png`).*

*Re-driven 2026-11-02 (scheduled maintenance), tree `587ce2d0b` (origin/main, v0.480.3), lane on 18168 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 5. **Ask your agent** → **Send message** disabled while empty → `find role textbox fill … --name "Message your agent"` → send → the alert `No LLM API key configured. Run \`om init\`, or export OPENMARKET_LLM_KEY for this shell.` with **Reload conversation** and **Check connections**. A CSS `[aria-label=…]` fill misses the textbox; fill by role.*

*Re-driven 2026-11-02 (nightly), tree `2567b7974` (origin/main, v0.480.3), lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 4. `Ask your agent` on `/alerts` opened the region (`Ask OpenMarket`, `Open full conversation`, `Message your agent`, a disabled `Send message`); a filled message and `Send message` produced `article "Your message"` and the `alert` whose `innerText` read `No LLM API key configured. Run om init, or export OPENMARKET_LLM_KEY for this shell.` beside `Reload conversation` and `Check connections`; the link landed on `/connections`. `/agent` rendered `Conversations` and `What can I help with?`. Evidence: `http://127.0.0.1:8098/vom-nightly-20261102/r1/` (`agent-panel-sent.png`, `agent-panel-alert.txt`, `agent.png`).*

*Re-driven 2026-11-01 (nightly), tree `7ce379c45` (origin/main, v0.480.3), lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 2.9. On `/alerts`, `Ask your agent` opened `region "Ask your agent"` with `heading "Ask OpenMarket"`, `textbox "Message your agent"` and `button "Send message"`; after `fill @<ref>` and `Send message`, `article "Your message"` appeared and the alert read `No LLM API key configured. Run om init, or export OPENMARKET_LLM_KEY for this shell.` with `button "Reload conversation"` and `link "Check connections"`. `/agent` rendered `Conversations` and `What can I help with?`. Evidence: `http://127.0.0.1:8098/vom-nightly-20261101/r1/` (`dash-agent-panel*`, `dash-agent*`, `cli/dash-agent-panel-alert.txt`).*

*Re-driven 2026-10-31 (nightly), tree `dfefe0a21` (origin/main, v0.480.2), lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 1.6. On `/alerts`, `Ask your agent` opened `region "Ask your agent"` with `heading "Ask OpenMarket"`, `textbox "Message your agent"` and `button "Send message"`; after filling the box and sending, `article "Your message"` appeared and the alert read `No LLM API key configured. Run om init, or export OPENMARKET_LLM_KEY for this shell.` with `button "Reload conversation"` and `link "Check connections"`. `/agent` rendered `Conversations` and `What can I help with?`. Evidence: `http://127.0.0.1:8098/vom-nightly-20261031/r1/` (`dash-agent-panel*`, `dash-agent*`).*

*Re-driven 2026-10-30 (scheduled maintenance), tree `3cb50a821` (origin/main, v0.478.0), fresh lane on 18165, host load average about 140. On `/alerts`, **Ask your agent**, a typed message and **Send message** produced the alert "No LLM API key configured. Run `om init`, or export OPENMARKET_LLM_KEY for this shell." with **Reload conversation** and **Check connections**. `/agent` read "What can I help with?" and "No conversations yet." Evidence: `http://127.0.0.1:8098/verify-om-maint-20261030/r1/` (frames 23, 31).*
*Re-driven 2026-10-30 (nightly, render only), tree `3cb50a821` (origin/main, v0.478.0), lane on 18163: `/agent` rendered the H1 `What can I help with?`. The `Ask your agent` button was present on `/alerts`, but the refusal was not re-driven. Evidence is local only (the `8098` renderer did not answer): `artifacts/vom-nightly-20261030/r1/`.*

*Re-driven 2026-10-29 (nightly, smoke depth), tree `32ca0d6c7` (origin/main, v0.467.0), lane on 18104: `Ask your agent` → fill → `Send message` gave the alert `No LLM API key configured.` (it goes on to name `om init` and `OPENMARKET_LLM_KEY`) with `Reload conversation` and `Check connections`. `/agent` showed `Conversations` and `No conversations yet.` Evidence: `http://127.0.0.1:8098/vom-nightly-20261029/r1/`.*

*Re-driven 2026-10-28 (scheduled maintenance, smoke depth), tree `186030b63` (origin/main): `/agent` rendered **Conversations** and **What can I help with?**. No conversation was sent. Steps not named here keep the record below. Evidence: `http://127.0.0.1:8098/verify-om-maint-20261028/r1/`.*

*Verified: 2026-10-28, tree `a8fa10974` (origin/main, v0.466.0), lane on 18104. `Ask your agent` on `/alerts` showed the region, `Ask OpenMarket`, `Open full conversation`, `Close agent panel`, the message box, a disabled `Send message`, the page-context buttons, and the `Explain watches` / `Help me get started here` suggestions. A send produced `article "Your message"` and the alert `No LLM API key configured. Run om init, or export OPENMARKET_LLM_KEY for this shell.` beside `Reload conversation` and `Check connections`. `/agent` showed `Agent conversations`, `Conversations`, `What can I help with?` and `Recent conversations`. A reply needs an LLM credential. Previous stamp `8fe6a8432` is an ancestor (10 commits).*

Since v0.400.0 every dashboard page carries an `Ask your agent` button that
opens a chat panel beside the page. The panel shares the page you are on as
context, offers starter questions, and can hand off to a full conversation. On a
home with no LLM credential it accepts the message and then refuses, pointing at
the new Connections page. With a model it answers, and a big market read comes
back a page at a time.

## Sub-features

- `open-panel` toggles the panel from any page.
- `page-context` shares the current page with the agent, previewable and
  removable.
- `suggested-questions` offers one-press starters.
- `send` posts a message and streams a reply.
- `full-conversation` hands off to the whole thread.
- `connections` is where a missing credential is fixed.
- `full-page` is the two-pane `/agent` workspace the panel hands off to.
- `turn-stream` (#2389): the panel speaks `POST /chat/turn`, an SSE stream of
  `turn.accepted`, `tool.call`, `tool.result`, `assistant.text` and
  `turn.done` frames. Since #3028 every frame has an `id:` line, and the first
  is `turn.accepted {turnId, clientMessageId}`. Each
  `tool.result` frame's `result` carries `modelViewChars` (the result's size
  as the model reads it) and `capped` (past the tool's cap); the stored
  transcript has neither.
- `turn-resume` (#3028, live 2026-12-19): a turn runs on its own. A client
  that hangs up, a reload or a failed write no longer stops it; only
  `POST /chat/cancel {turnId}` does, and then the log ends `turn.error`
  `cancelled`. `GET /chat/turn?turnId=<id>` with `Last-Event-ID: <n>` (or
  `?lastEventId=`) streams the frames after `n`, live, until the end.
  `GET /chat/turns` lists global, lane and roster turns
  (`{turnId, clientMessageId, thread, state: running|finished, startedAt,
  finishedAt, lastEventId}`). A `POST` with a `clientMessageId` the daemon
  still holds joins that turn instead of running a second one. A turn is kept
  for 10 minutes after it ends (at most 200): then the reattach answers 404
  `turn_not_found` (`This turn is no longer kept. Reload the thread.`) and the
  same `clientMessageId` runs a new turn. Refusals: a non-numeric
  `Last-Event-ID` is 400 `` `Last-Event-ID` must be a whole number.``; a
  `clientMessageId` that is not 1-64 word characters is 400; a turn begun with
  an agent secret reattaches only with that secret. Source:
  `agent/channels/web.ts`, `agent/channels/web-turn-log.ts`.
- `compact-door` (#2997): `POST /chat/compact` with `{kind, contextId?, keep?}`
  folds everything but the newest turn into one summary and answers 200
  `{ok: true, message: "Compacted <n> messages into 1 summary"}`. It answers
  200 `nothing_to_compact` (`Nothing to compact yet.`), 409
  `turn_in_progress`, 503 `no_model`, 400 for a `keep` that is not text or is
  500 characters or more, and 502 `failed` with `Nothing changed`. The TUI's
  `/compact [what to keep]` runs the same pass.
- `history-damage` (#2996): the first turn on a conversation whose stored
  history cannot all be read carries one `[history: <what is missing>]` line
  in its turn context, for example `1 earlier message could not be read`. It
  also names rows missing from the order, tool results whose call is gone, and
  a summary over rows no longer stored. Resumed `om chat` shows the same as a
  `History:` row (live 2026-12-16).
- `paged-reads` (#2330, #2389): on this lane a big `markets`, `points` or
  `option_chain` answer comes back one page of up to about 24k chars: a `page`
  header first (`page_number`, `pages`, `total_rows`, `shown`, `bounds`,
  `narrow_by`, `next_cursor`), and the same arguments plus `cursor` read the
  next page. A set too big to page is refused `result_too_broad`. The CLI and
  MCP keep the whole answer ([market data](./market-data-reads.md)).

## How to get to it (user POV)

- Press `Ask your agent` on any dashboard page, type, press send.
- Or press one of the suggested questions.

## Driving it with control-om

Preconditions:

- A lane the run started and a browser session of your own. Nothing else for the
  refusal path; a model for anything beyond it. A scripted fake
  OpenAI-compatible model on a second agent port is enough: start the lane
  with `control-om up --port <p> --env OPENMARKET_LLM_PROVIDER=openai-compatible
  --env OPENMARKET_LLM_BASE_URL=http://127.0.0.1:<fake-port>/v1 --env
  OPENMARKET_LLM_MODEL=fake`. Its first round, when the newest user message
  carries a cue and the last message is not a tool result, streams one
  `tool_calls` delta (`markets` is a core tool, so it is in `body.tools` on
  the first request; `points` and `option_chain` need a `tool_search` first);
  every other round streams one line of text and a final chunk with
  `choices: []` and `usage`.

- **Open it.** `agent-browser find role button click --name "Ask your agent"`
  yields `region "Ask your agent"` holding `heading "Ask OpenMarket"`,
  `button "Open full conversation"`, `button "Close agent panel"`,
  `region "Messages"`, `textbox "Message your agent"`,
  `button "Send message"` (disabled while the box is empty),
  `button "Preview shared page context"` (it opens `region "Page context details"`: the page name, `View shared labels (<n>)`, `Typed values, credentials, and live account data are not attached.` and the checkbox `Use this context with my next message`), `button "Remove page context"`, and a
  `region "Suggested questions"` with page-specific help (on Watches,
  `Explain watches` and `Help me get started here`; the first prompt follows
  the current page title).
- **Assert the disabled send.** It enables only once the textbox has text; a
  driver that clicks it first silently does nothing.
- **Send, and read the refusal.** Fill the textbox, press `Send message`. The
  message appears as `article "Your message"`, then an `alert` replaces the
  reply. Its text is the whole finding on a guest lane:
  `No LLM API key configured. Run \`om init\`, or export OPENMARKET_LLM_KEY for
  this shell.` beside `button "Reload conversation"` and
  `link "Check connections"`. The accessibility tree renders that paragraph
  empty, so read it with
  `agent-browser eval '(()=>{const a=document.querySelector("[role=alert]");return a?a.innerText:"no alert"})()'`.
- **Follow the route it offers.** `link "Check connections"` leads to
  `/connections`: `heading "Connections"` with sections `AI model` and
  `Coding agents`. The integration rows and disabled `Connect` buttons depend
  on which clients are detected and wired on this machine.
- **Proof.** Keep the panel snapshot, the alert text read through `eval`, and the
  `/connections` snapshot. Together they are the evidence that the unmet
  prerequisite is a credential and not a broken surface.

- **Send with a model.** On a fake-model lane the same send shows
  `article "Your message"` then `article "Agent response"` with the model's
  text; read it with `agent-browser eval
  'Array.from(document.querySelectorAll("article")).slice(-2).map(a=>a.innerText).join(" || ")'`.
  The panel opens on the global conversation, so turns sent to `/chat/turn`
  from a shell show above it.
- **Read the turn stream.** `curl -sN --max-time 150 -X POST
  "$(control-om url /chat/turn)" -H 'Content-Type: application/json' -d
  '{"message":"<cue>","turnId":"<id>"}'` needs no token on loopback. Parse the
  `data:` lines; on the `tool.result` frame assert `result.modelViewChars`,
  `result.capped` and, for a paged read, `JSON.parse(result.content).page`.
  `markets` with `{"pageSize":0,"exchanges":["BINANCE_FUTURES"]}` gave 30 pages
  of 806 rows on 2026-11-07; `{"pageSize":0}` alone is `result_too_broad`.
  Send the next page with the same arguments plus `"cursor":"<next_cursor>"`;
  by source, other arguments give `page_cursor_mismatch` (not driven).
- **Drop a turn and reattach (#3028).** Make the fake model stream slowly
  on a cue (one delta a second), then
  `curl -sN -m 3.5 -X POST "$(control-om url /chat/turn)" -H 'Content-Type: application/json' -d '{"message":"<cue>","clientMessageId":"<run>-1"}'`.
  Note the `turnId` in the `turn.accepted` frame and the last `id:` read.
  `curl -s "$(control-om url /chat/turns)"` shows it `running`. Then
  `curl -sN "$(control-om url /chat/turn)?turnId=<id>" -H 'Last-Event-ID: <n>'`
  streams the rest to `turn.done`, and `GET /chat/history?kind=global` holds the
  whole reply. Post the same body again with `Last-Event-ID` and count the
  model's requests: no new one. For cancel, drop a second turn and send
  `POST /chat/cancel {"turnId":"<id>"}`; a reattach from 0 ends `turn.error`
  `cancelled`. For the keep window, wait 10 minutes past `finishedAt`.
- **The panel is not the whole surface.** `/agent` is a real route holding a
  two-pane workspace (a conversation history list beside the chat), reached
  either by `Open full conversation` or by the sidebar brand link whose
  accessible name is `OpenMarket, chat with your agent`. It is NOT a nav item,
  so a driver walking the nav will never find it. Open `/agent` directly or use
  `Open full conversation` to inspect the history rail and chat workspace.
- **The full-page workspace.** `agent-browser open "$(control-om url /agent)"`
  (also the sidebar brand link `OpenMarket, chat with your agent`) renders
  an `Agent conversations` rail with `heading "Conversations"` and, on an
  empty conversation, the H1 `What can I help with?`. Driven at `42d044b02`.
  `Load earlier messages` and the `Stop reply` button need a longer
  conversation than a fake model gives and are not driven. A tool approval
  card is reachable with a fake model (Gotchas).

## Gotchas

- **Known, not verified-good: the panel drops a parked approval card (seen 2026-12-19 and 2026-12-27).** A fake model calling `order_place` from the panel raised the card: the stream carried `tool.approval_request` (with the `ACCOUNT` row), a `tool.result` `Waiting for your OK (apr_…). The result arrives in a follow-up.` and `turn.done` `stopReason: toolUse`. The panel cleared the card when the turn's stream ended (`apps/dashboard/src/components/agent/provider.tsx:266-267`), so it showed only `Activity 0s`. The approval stayed pending; `om approvals list` listed it and `om deny` answered it. Evidence `04-panel-order-card.png`, `cli/01-approvals-panel-card.txt`.
- The same tool and arguments while an approval is pending re-show that approval, with the card it was raised with. Deny the old one before raising a card that should read differently.
- **A real conversation is out of reach on a guest lane.** The concrete unmet
  prerequisite is an LLM credential (`om init`, or `OPENMARKET_LLM_KEY` in the
  daemon's environment). The chat turn returns `missing_llm_key` with the
  message below (`packages/cli/src/agent/runtime.ts`); `agent_not_configured`
  belongs to the separate model-selection RPC. Report the panel as
  `verified-unreachable` past the send, never as broken — the refusal is the
  feature working.
- The alert's text is invisible to `snapshot`: the paragraph node renders with no
  accessible name. Read it from the DOM or you will report an empty alert.
- `Send message` is disabled until the textbox has content, so a
  fill-then-click sequence is required; clicking first looks like a dead button.
- **Fill it with `agent-browser fill @<ref>`, not with an `eval` that sets
  `value`.** The composer is a controlled React input: a DOM-level value write
  leaves the button disabled and the send silently does nothing, which reads as
  a broken surface. Driven both ways — the ref form works, the eval form does
  not.
- A learning pass can add a request with no tools to the stand-in's log after a turn. Match your scripted rule on the message, not on the request count.
- The `/chat/turn` body field is `message`. A `text` field answers 400
  `` `message` is required.``
- **The turn after `history-damage` deletes the unreadable rows for good (seen 2026-12-16).** With two rows unreadable and a published summary, one new turn rewrote the chat's rows without those two, and the next request no longer carried the summary. Later launches say nothing is missing. Copy the rows first if you need them.
- A stored message must stay valid JSON (`CHECK json_valid(content)`). To make
  one unreadable for `history-damage`, write `{"x":1}` over its `content` in
  `agent_messages`, then restart the lane: the check runs once per
  conversation per process.
- The panel is global, not per page — it appears in snapshots of every route,
  including the watch-authoring dialogs, where it is noise.
- `Remove page context` changes what the agent is told about. If a run ever does
  reach a credentialed conversation, note whether context was attached; two runs
  that differ there are not comparable.
