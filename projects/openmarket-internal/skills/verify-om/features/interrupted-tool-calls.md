# A tool call that was cut off

*Re-driven 2026-12-27 (nightly), tree `5a3056f21` (origin/main, v0.513.0+internal), guest lane on 18123 with a seeded username and a relay stand-in 7 s slow. Driven over `POST /chat/turn` with `/chat/cancel`: the journal row went `running`, `pending`, `late`, gone; the model got `Still running when the turn stopped` and then the late result once. No drift. Not driven: `om chat`'s esc, a crash, `browser-input`. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261227/r1/` (`cli/33`).*

*Re-checked 2026-12-19 (nightly), tree `ae426e9ff` (origin/main, v0.511.0+internal): #3028 changed step 5. A client that hung up mid-reply over `POST /chat/turn` no longer stopped the turn (live, [agent-panel.md](agent-panel.md) `turn-resume`); `/chat/cancel` is the stop. Hanging up in the middle of a tool call was not driven again; by source it takes the same path (`agent/channels/web.ts`, `turnLogResponse`).*

*Verified: 2026-12-17 (nightly), tree `c6f2c084d` (origin/main, v0.511.0+internal; #3006 `3ea5b4aee`), lane on 18140 through `bootstrap.internal.ts`, a scripted model on 18143 and a feed relay stand-in on 18142 that can hold each answer. Driven in `om chat` in a terminal: every outcome below, a late result handed over once, and `kill -9` in the middle of a call. Driven over `POST /chat/turn`: the client leaving mid-call, and `kill -9` of the daemon. Not driven: a browser click or type that times out (`computer_act`), a late result after a restart. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261217/r1/` (`http/model-outcome-requests.txt`, `http/chat-daemon-kill.txt`, `tui/02` to `tui/12`, `tui/39`).*

When you stop om, or the process dies, while a tool is working, om keeps one honest line for that call. The model reads it with your next message, so it does not repeat an action that may have happened.

## Sub-features

- `still-running`: you stop the turn (esc or ctrl+c) and the call has not answered one second later. The stored result is `Still running when the turn stopped. Its result comes in a later turn.`
- `late-result`: that call then finishes. Your next message carries it once, marked as tool output: `[feed_show call call_22_0 finished late. The block below is its result: …]` and `<late_tool_result>finished late: {…}</late_tool_result>`. The message after that does not repeat it. A message sent before it finishes carries nothing.
- `may-have-run`: the call ended with an error after the stop, or its process died. The line is `Interrupted before its result came back. It may have run. Check before retrying.`
- `never-ran`: the stop came before the call started. The line is `Never ran. The turn stopped before this call started.`
- `crash-restore`: after a crash, the next message puts the whole lost turn back: your words, each finished call with its real result, and `may-have-run` for the open one.
- `browser-input` (source): a `computer_act` click, fill, type or press that times out after reaching the page says it may have run, where it used to say `Try once more`.

## How to get to it (user POV)

In `om chat`, press esc or ctrl+c while a tool runs, then send another message. The status line reads `Stopping · ctrl+c again to abandon`, then the transcript shows `(cancelled)`.

## Driving it with control-om

1. Use a lane home with a username ([feed-heartbeat-and-chart-reconnect.md](feed-heartbeat-and-chart-reconnect.md)) and `OM_LEDGER_ORIGIN` at a relay stand-in with a switchable delay. `feed_show` is the tool to use: it does not listen to the stop, so it stays running. Load it first: `tool_search {"names":["feed_show"]}`.
2. Delay 7 s, ask the scripted model to call `feed_show {"address":"@priya/latea"}`, press esc after 3 s. In the lane's `om.sqlite`, `select state, name from agent_tool_call_journal` reads `running`, then `pending`, then `late` once it answers, and the row is gone after the message that delivers it.
3. Assert on the request the model stand-in receives, not on the screen.
4. Crash: delay 20 s, `kill -9` the `owner_pid` in that table, launch `om chat` again and send a message.
5. Daemon: the same with `POST /chat/turn`, stopping with `POST /chat/cancel {turnId}`. Since #3028 a client that hangs up is no longer a stop: the turn runs on and the client reattaches ([agent-panel.md](agent-panel.md), `turn-resume`). The 2026-12-17 drive of a client leaving mid-call predates #3028. After `kill -9` of the daemon and a new `up`, the next turn streams `turn.status` `waiting_conversation` frames first.

## Gotchas

- **The screen does not say any of this.** A stopped call leaves only `(cancelled)`, with no row for the tool and no word on whether it ran. Only the model is told (README known gaps).
- **After a crash the next message waits for the dead process.** `Waiting for pid 75296` ran about 45 s in the terminal and 75 s over HTTP, although that process was gone.
- A call that fails late (for example `feed_not_found`) is reported as `may have run`; its error text is not passed on.
- When one model step asks for two calls and you stop during the first, the second leaves no row at all, not `Never ran`.
- `page_read` raises a card for a loopback address even with `OM_PAGE_READ_ALLOW_ORIGIN` set, so it is a poor slow tool.
- The design is model-checked by the `formal-tool-call-outcome` skill in the hub.
