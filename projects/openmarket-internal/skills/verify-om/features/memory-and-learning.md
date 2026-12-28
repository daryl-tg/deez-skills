# Memory notes and what om learns about you

*Re-driven in part 2026-12-29 (nightly), tree `ce58e6482` (origin/main, v0.515.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`). `memory list --learned` with learning on and off, and the switch. No drift. Not re-driven: a learning pass. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261229/r1/` (`cli/02-*`).*

*Verified: 2026-12-24 (nightly), tree `a7b07b678` (origin/main, v0.513.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`), a scripted model on 18121. First drive of #3061 and #3065 on main. Driven: a learning pass from typed chat lines (one note kept, a leverage note and a made-up quote refused), `om memory list` in every form, the setting, an earlier version kept by `memory_save`, `memory_forget`, the secret and bad-date refusals, the dated lines in the model request. Not driven: a real model's judgement, the daemon's pass over owner DMs, `replace`, `narrow` and `retire`, `memory_not_your_words` in chat, the approval card for `memory_forget` in chat. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261224/r1/` (not published to 8098) (`cli/20-*`, `cli/50-*`, `cli/h*`, `cli/ml-*`, `cli/t*`).*

om keeps notes about you and reads them on every turn. Some you asked for (`asked`). Others om writes by itself between chats from what you typed (`learned`), each resting on your own words. One setting turns the learning off.

## Sub-features

- `list` (live): `om memory list [--learned] [--format text|json]` is the only CLI verb. Columns `SLUG TYPE ORIGIN UPDATED DESCRIPTION`; origin is `asked` or `learned`. Imported notes ([migrate-from-other-agents.md](migrate-from-other-agents.md)) read `asked`. JSON adds `said` for a learned note; the text form does not show it.
- `learning-line` (live): the text list ends with one line. `Learning: on, no pass yet`; `Learning: on, last pass 2026-12-23 19:21 UTC, learned something`; `Learning: off (om config set memory.learning on)`. Source only: `nothing new`, `failed (<reason>)`, and the damaged-state line.
- `learn` (live): om reads what the owner typed and asks the model for changes. A kept note prints nothing in chat. `agent.log` gets `memory_learning {"outcome":"learned","landed":{"add":1},"refused":{"reserved_topic":1,"quote_not_found":1},"rows":10,…}`.
  - Approvals, order size, leverage, stops and risk limits are refused as `reserved_topic`. A quote the owner never typed is `quote_not_found`.
  - Source only: pasted or forwarded text is never read, notes you asked for are never touched (`asked_note`), and a note you deleted is not learned again (`forgotten_by_owner`).
- `when` (live for the first gate, source for the rest): at least 8 typed messages and 400 characters, 30 minutes between passes, 6 passes a day. A pass starts after the first reply of a new `om chat` when older messages are unread, or after 10 idle minutes. `om chat --once` never learns. Chats from before the feature are not read.
- `setting` (live): `om config set memory.learning off|on` (default on). Another value exits 2, `memory.learning must be on or off.` Learned notes stay listed while it is off.
- `versions` (live): `memory_save` on an existing slug keeps the old text. `memory_get` answers it under `previous: [{saved_at, content}]` (5 kept, source). There is no restore verb: ask om to save the old text again. `memory_forget` removes the note and its versions.
- `dated-lines` (live): each note reaches the model as ``- `preference-celsius` [preference, 2026-12-23 · learned] <description> | <body>``. The newer of two notes that disagree wins, and what you say in the chat wins over any note.
- `refusals` (live): a key in the description is `memory_contains_secret`, `Memory description appears to contain a API key.`; `expires: "next tuesday"` is `memory_invalid_expires`.

## How to get to it (user POV)

Chat as usual. `om memory list --learned` shows what om picked up, or ask "what have you learned about me". `om config set memory.learning off` stops it.

## Driving it with control-om

1. Start a stand-in model as in [self-hosted-models.md](self-hosted-models.md). Make it spot the learning request: the system text starts `You keep the long-term notes om`, the request has no tools, and the messages are JSON lines `{"row":"m1","chat":1,"text":"…"}`.
2. Answer that request with plain JSON content, no tool call: `{"operations":[{"op":"add","slug":"preference-celsius","type":"preference","description":"Give temperatures in celsius","body":"Give every temperature in celsius.","said":[{"row":"<the row>","words":"Always give me temperatures in celsius"}]}]}`. `words` must be copied from that row. Add an op about leverage and one with words nobody typed to see both refusals.
3. In tmux, type 9 one-line messages into `om chat`, over 400 characters in all. Send `/quit`.
4. Start `om chat` again and send one message. Seen: the learning request came 25 ms after the reply.
5. `control-om om -- memory list --learned --format text`, then `--format json` for `said`. Read `memory_learning` in `<lane home>/accounts/guest/agent.log`.
6. Over MCP stdio ([mcp-stdio.md](mcp-stdio.md)): `memory_save` twice on one slug, `memory_get`, `memory_forget`, `memory_get`.
7. `config set memory.learning off`, then `memory list --format text`.

## Gotchas

- `said` on `memory_save` is one string, not a list.
- A second pass waits 30 minutes, and no switch shortens it. The state is `<lane home>/accounts/guest/memory/.learning.json`.
- `om chat` on a pipe drops the pass when stdin closes. Keep it open, or use tmux.
- `memory_forget` ran with no card over MCP stdio.
- The `Learning:` line has no newline after it, so a shell prompt lands on the same line (known gap).
