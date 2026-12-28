# Chat shell mode (`!` in `om chat`)

*Re-driven in part 2026-12-29 (nightly), tree `ce58e6482` (origin/main, v0.515.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`). `!echo VOM_BANG_X` shows the output and `exit 0 · 0.0s`. No drift. Not re-driven: the model reading the output, the frame colour. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261229/r1/` (`tui/02-shell.txt`).*

*Re-driven 2026-12-24 (nightly), tree `a7b07b678` (origin/main, v0.513.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`). `!echo` (`exit 0 · 0.0s`), a failing `!ls` with its stderr and `exit 1`, and the output in the next message to the model. No drift. Not re-driven: the colour, recall, esc. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261224/r1/` (not published to 8098) (`cli/t1-*` to `cli/t4-*`).*

*Re-driven 2026-12-16 (nightly), tree `780b8a62f` (origin/main, v0.511.0+internal), one bare lane on 18140 through `bootstrap.internal.ts` (dummy data key, stand-in model on 18143). Every sub-feature, tmux at 170x45: magenta on the empty composer, `!echo` `exit 0 · 0.0s`, a failing `!ls` with its stderr and `exit 1`, both outputs in the next message and neither in the one after, ↑ recall in shell mode, esc on `!sleep 40` `stopped after 3.2s`, and `prompt-rule` in the system text. No drift. Not driven: the 120 s timeout, a queue behind a running turn. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261216/r1/` (`tui/20-*` to `tui/23-*`).*

*Re-driven 2026-11-21 (nightly), tree `3c4839c59d` (origin/main, v0.496.0+internal), guest lane on 18188 through `bootstrap.internal.ts`, `om chat` on a fake model on 18189 in a private tmux at 170x45. `!` on an empty composer showed `!`; `echo VOM_BANG_20261121` printed the marker and `exit 0 · 0.0s` inline; the ANSI capture held the magenta `38;2;209;111;196` three times; the next message carried the marker to the fake once. Not re-driven: a long command, `esc to stop`, the timeout, a second message carrying nothing. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261121/r1/` (`cli/56`).*

*Re-driven 2026-11-11 (nightly), tree `0ad4768f66` (origin/main, v0.494.0), bare lane on 18183 (dummy `OM_API_KEY`, dead service URLs) with a scripted fake model on 18182, tmux 140x40. `!` then `echo NIGHTLY-SHELL-20261111` ran inline (`exit 0 · 0.1s`), and the next message's reply named the marker, so the output rode that message. Not re-driven: the one-time rule (a second message), a failing command. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261111/r1/`.*

*Re-driven 2026-11-09 (scheduled maintenance), tree `0d3d29cd27` (origin/main, v0.493.0), bare lane on 18145 (dummy `OM_API_KEY`, dead service URLs) with a scripted fake model on 18144. `run`: `!echo VOM_BANG_1109` printed the line and `exit 0 · 0.0s`; `agent-reads`: the next message's request carried the output and `exit 0`; `prompt-rule` (#2401) present in the system prompt. Evidence: `http://127.0.0.1:8098/verify-om-maint-20261109/r1/`.*

*Re-driven 2026-11-09 (nightly), tree `5bfa0ccf6` (origin/main, v0.492.0), guest lane on 18143, booted with no guest 429. `!echo VOM_BANG_ONE`: `exit 0 · 0.0s`, SGR `38;2;209;111;196` present, the marker reached the next message and not the one after. ↑ recall and esc are not re-driven. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261109/r1/` (`tui/06-07`).*

*Re-driven 2026-11-06 (nightly) on main, tree `50fcc594b` (origin/main, v0.492.0; #2362 squashed as `a4e42d7bd`), bare lane 18165 (dummy `OM_API_KEY`, dead service URLs), scratch fake model 18164, tmux 140x40, default workspace. Driven: `enter` (the empty shell composer carries SGR `38;2;209;111;196`), `run` (`!echo vom1106-shell` printed the line, then `exit 0 · 0.0s`), and `agent-reads` (the fake model saw no request for the `!` line; the next message's request carried the command's output and `exit 0`, and the reply said so). Not re-driven on main: `consumed-once`, `recall`, `stop`. Evidence: `http://127.0.0.1:8098/vom-nightly-20261106/r1/` (`tui/16-bang.txt`, `tui/17-bang-run.txt`, `tui/18-after-msg.txt`).*

*Re-verified 2026-11-05 (r2) after the operator asked for magenta: the shell tone is the new `shell` token `#d16fc4` (SGR `38;2;209;111;196`), 2 sequences on the empty shell composer, 3 on a shell row's bar, 0 teal anywhere. Evidence: `http://127.0.0.1:8098/vom-bang-shell/r2/`.*

*Verified: 2026-11-05, branch `daryl/bang-shell-composer` (uncommitted tree on `a0a8c7b8b`), bare lane 18121 (dummy `OM_API_KEY`, dead service URLs), fake openai-compatible model 18122, tmux 140x40, default workspace. Driven: `enter`, `run`, `agent-reads`, `consumed-once`, `recall`, `stop`. Not driven live: the queue while a turn runs (unit-tested), rooms and DMs sending `!` as text, the plain `--no-workspace` layout, a 1 MiB output. Evidence: `http://127.0.0.1:8098/vom-bang-shell/r1/` (`tui/*.txt`, `tui/fake-model-requests.log`).*

A line starting with `!` in the agent composer runs in the user's shell, prints inline, and rides the user's next message to the model. Source: `packages/cli/src/agent/channels/tui-shell-run.ts` and the `composerMode` machine in `cli-tui-core.ts`.

## Sub-features

- `enter` — `!` on an empty composer moves into the prompt (`!` instead of `❯`); rules and text turn the `shell` magenta `#d16fc4` (SGR `38;2;209;111;196`; r1 was `verify` teal). Backspace on an empty composer leaves. Any wholesale text replacement (↑, ctrl+r, draft restore) sets the mode from the new text.
- `run` — the echoed row has a magenta `┃` (a message's is clay `217;119;87`) and keeps its `!`; output in the code tone, last 40 lines, then a faint `exit N · 1.2s`. `$SHELL -c`, stdin empty, 120 s timeout. stdout prints before stderr, not interleaved.
- `agent-reads` — no model call on the run. The next message's user row carries `The user ran these commands…` with each command, its exit and up to 8,000 chars of output tail (16,000 across runs).
- `consumed-once` — the message after that carries none.
- `recall` — ↑ brings `!` entries back in shell mode, chat entries back under `❯`.
- `stop` — status row `Running <cmd> · Ns · esc to stop`; esc kills the process group and prints `stopped after Ns`.

- `prompt-rule` (#2401): in `om chat` (surface `cli` only) the agent's system prompt says `Commands for the user: write each as \`!<command>\` and tell them they can run it directly in the input. One that waits for a prompt or a typed yes refuses there: give it bare, for their own terminal, and say why.` Live 2026-11-09: the fake model's request carried it. Whether a real model follows it is not proved.

## How to get to it (user POV)

`om chat`, type `!`, then a command, Enter. Ask the agent about it in the next message.

## Driving it with control-om

1. Bare lane: `control-om up --port 18121` with `--env OM_API_KEY=om_dummy_proto`, every service URL at `http://127.0.0.1:9`, and `OPENMARKET_LLM_PROVIDER=openai-compatible`, `OPENMARKET_LLM_BASE_URL=http://127.0.0.1:18122/v1`, `OPENMARKET_LLM_MODEL=fake`. Export `OM_LANE_PORT=18121`.
2. Fake model: a `Bun.serve` that logs the last user message and replies naming any `VOM_BANG_*` markers it saw, else `No shell output reached me this turn.`
3. `tmux -L vombang new-session -d -s p -x 140 -y 40`, then `send-keys` a script that exports the same LLM env plus `COLORTERM=truecolor` and runs `control-om om -- chat`.
4. Runs with unique markers: `!echo VOM_BANG_X`, then a plain message; assert the reply names the marker and the next one does not.
5. Capture `capture-pane -p -e` and `-p`; count `38;2;209;111;196` in idle vs shell frames.

## Gotchas

- After several ↑ the cursor can sit at the start of the recalled line, where ctrl+u and backspace clear nothing. Text typed next lands in front of it and runs in the shell (`zsh: no such file or directory: /compact`, 2026-12-16). Read the composer before sending a slash command.
- `control-om om --` runs from the repo root, so a `!` command's cwd is the checkout, not the folder tmux started in.
- A worktree-isolated Claude session refuses `tmux` launching a script; leave isolation (keep the tree) to drive it.
- `bun test` runs with colour off, so unit tests assert the `!` glyph; the teal is only provable in a live capture.
- Kill with `tmux -L vombang kill-server`; never a bare `tmux kill-server`.
