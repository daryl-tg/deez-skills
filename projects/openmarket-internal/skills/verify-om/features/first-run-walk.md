# The first run: `om init`, the model step and chat with no AI

*Re-driven 2026-12-27 (nightly), tree `5a3056f21` (origin/main, v0.513.0+internal), the whole walk for the first time on main: `om init` in a private tmux at 120x45, a scratch `OM_HOME`, a decoy `HOME`, a failing `security` stub, dead service URLs and a stand-in model on loopback. Driven: `Another box` with its address, key and model questions and `Checked: llama.cpp answered`; the channel, browser (no), wallet (create), account and news questions; the closing card, exit 0; then `om chat` on a fresh home (the walk, `Not now`, the signed-out line, a typed message) and a second `om chat` with no prompt. Not driven: a pasted cloud key, any sign-in, a browser yes. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261227/r1/` (`cli/16`, `tui/01` to `tui/15`).*

*Re-checked 2026-12-18 (nightly), tree `9ab251b4a` (origin/main, v0.511.0+internal), sandboxed lane on 18140 through `bootstrap.internal.ts`. Live, the refusals only: `om init </dev/null` prints `om: 'om init' requires an interactive terminal.` and `Run interactively, or set OM_API_KEY and use om setup <channel> --flag … for headless setup.`, exit 2; `om init --launch maybe` is `argument 'maybe' is invalid. Allowed choices are welcome, agent, dashboard, nothing.`, exit 1. Source, no drift in the walk's words since 2026-11-25; added below: `--launch`, `computer.engine`, `Not checked:`. Not re-driven: the walk in tmux. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261218/r1/` (`cli/08-first-run.txt`).*

*Re-driven 2026-11-25 (nightly), tree `d5ff40419` (origin/main, v0.497.0+internal), `om init --accept-risk --no-launch` in a private tmux at 120x45 on a scratch root, a fake `HOME`, a failing `security` stub, `OM_NO_AGENT_WIRING=1`, a dummy `OM_API_KEY` and dead service URLs. First live proof of #2687: the first question's twelve provider rows and every hint, `OpenAI`'s method list (default `Paste API key`), Esc back, `Not now`, the channel question. No Grok Bot import prompt under the fake `HOME`. Not re-driven: a pasted key, `om chat` with no AI, the browser question, the closing card. (`cli/init/`.) Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261125/r1/`*

*Re-driven 2026-11-21 (nightly), tree `3c4839c59d` (origin/main, v0.496.0+internal), `om init` in a private tmux on a scratch `OM_HOME` and a fake `HOME`, a failing `security` stub, a dummy `OM_API_KEY` and dead service URLs so no guest key is minted. Driven: the welcome and `Before you start` screens, the first question's eight rows and four of their hints, `Not now`, the channel question, the wallet question, then Ctrl-C. Drift fixed: the row list (the server rows replace `My own endpoint`). Not re-driven: a pasted key and its check, `om chat` with no AI, the browser question, the closing card, the guest-key watch fault. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261121/r1/` (`cli/e0-init-*`).*

*On main since 2026-11-12: PR #2451 merged as `780b76f482`. Not yet re-driven on main.*

*Verified: 2026-11-11, branch `daryl/first-run-fixes` tree `8d3d0a84f2` (PR #2451, on origin/main `0ad4768f66`), from source in tmux with a scratch `OM_HOME`, a fake `HOME` and a stub `security` command, lane on 18181 and a stub model endpoint on 18182. Gallery `http://127.0.0.1:8098/first-run-fixes/r2/` (9 screenshots). Not on main until the PR merges.*

The model step of `om init` lists every AI provider on its first screen and then asks how to sign in to the one picked, a pasted key is checked on the spot, and `om chat` opens signed out when no AI is set up.

## Sub-features

- The first question, `How will the built-in assistant reach an AI?`, lists one row per provider since #2687 (live 2026-11-25): `Anthropic Claude (Pro/Max subscription, Claude Code, or API key)`, `OpenAI (ChatGPT subscription or API key)`, `Google Gemini (AI Studio API key (free tier) or Gemini CLI login)`, `xAI Grok (SuperGrok / X Premium subscription or API key)`, `Other provider (Groq, Cerebras, Mistral, Fireworks, Together, Z.AI, DeepSeek)`, `OpenRouter (no account yet? one key for every model)`, then the local servers (`Ollama (not running · start: ollama serve · beta)`, `LM Studio (not running · start: lms server start)`, `llama.cpp (not running · start: llama-server -m model.gguf)`, `vLLM (not running · start: vllm serve <model>)`; a running one reads `running · N models` and sorts first, source), `Another box (LAN or rented GPU) (any OpenAI-compatible address)` and `Not now (market data and watches work without one)`. The highlighted default is the provider of a usable local login (source), else `Anthropic Claude` (live with the failing `security` stub). `A login I already have`, `An API key` and `Another server` are gone.
- `Not now` goes on to `Where should alerts reach you?` (Telegram, Discord, Slack, Webhook, WebSocket, Email, `Not now`), then to `Your OpenMarket wallet` (`Create a new wallet`, `Restore from a backup file`, `Import a key you already hold`; no skip row) (live 2026-11-21).
- A provider with several ways in asks `How should we sign in to <provider>?` next: `OpenAI` lists `Sign in with ChatGPT (browser)`, `Sign in with ChatGPT (device code)` and `Paste API key (Console-issued sk-... key from platform.openai.com.)`, with the key row highlighted (live 2026-11-25). A way that cannot be used shows disabled with its reason, and a provider with one way goes straight to it (source). No default row opens a browser or starts a device sign-in. Esc returns to the first question (live).
- `Another box` asks `Server address`, `API key (Enter to skip)`, prints `Found 1 model.`, asks `Model:`, then prints `Checked: llama.cpp answered` (live 2026-12-27).
- After the wallet: `How do you want to start with OpenMarket?` (log in, or continue anonymously; with no service it prints `Could not start a guest session …` and goes on), the import question when another app is found, `What matters to you?` (Esc skips), and the closing card `You're all set` with `Wire up the rest` (live 2026-12-27).
- A pasted key or endpoint is checked once, within 6 seconds: `Checked: <provider> answered`, or `<provider> rejected that key` with try again, keep and skip.
- The default walk does not ask for the Jev or Firecrawl keys. `om init --full` does.
- Since #2501 and #2521 (on main 2026-11-16, source only, not driven): the walk asks `Turn on om's browser?` once, after the vendor keys, only in a real terminal (clack presentation, not headless). It shows four rows first (what it reads, that agents use it when asked, what it never does, the download: `up to 314 MB once, free (the driver, Chrome and a headless browser)` on darwin-arm64). A yes installs and turns the computer on; a no writes `computer.enabled=0` and prints ``Run `om computer on` later to turn on om's browser.``; a computer already on prints ``✓ om's browser is on. `om computer off` turns it off.``; an answered setting asks nothing. A pipe or a headless box skips the step silently. Answer no on a lane: a yes downloads into the scratch home. See [daemon-computer.md](daemon-computer.md).
- `om init --launch <welcome|agent|dashboard|nothing>` answers the closing question ahead of time; any other word is refused, exit 1 (live 2026-12-18). `--accept-risk`, `--full` and `--no-launch` are unchanged.
- With `OPENMARKET_LLM_KEY` set in the shell the pasted-key check prints `Not checked: OPENMARKET_LLM_KEY is set in this shell` (source, `cmd/init.ts:1160`).
- Since #2954 a yes to `Turn on om's browser?` turns the computer on with the engine in `computer.engine` (`om`, `chromium:<path>` or `cdp:<addr>`), which replaced `computer.chrome_path`; the question's words did not change (source, `cmd/init.ts:3492`).
- `om chat` with no AI opens the workspace with `No AI connected · market reads and watches work now · /setup connects one`. A typed message gets the same line.
- A home that finished setup once (`init.completed=1`) opens chat with no prompt. A cancelled walk does not open chat. A pipe exits 2.
- The closing card names the clock time a rate-limited guest sign-in can be retried.
- A new price watch on a guest key records no "broken" fault when its live stream drops. `om watch show` still says the stream is degraded.
- `om watch create --once` on a rule that already holds replies `true now: fires once, now`.

## How to get to it (user POV)

1. `om init` on a new home.
2. Answer the AI question, then pick a row and paste a key.
3. `om chat`.

## Driving it with control-om

- Interactive verbs run in tmux on your own named socket, with a scratch `OM_HOME`, a fake `HOME`, `OM_NO_AGENT_WIRING=1` and a stub `security` command first on PATH. Without the stub the vault step stalls for a minute or more on a fake home.
- Before every Enter on a picker screen, capture the pane and confirm the highlighted row. A blind key sequence opened a real sign-in page twice during the first measurement.
- Never choose a row that opens a browser or starts a device sign-in. Drive the key and endpoint paths against a local stub that answers `/v1/models` and can be switched to answer 401.
- Claude Code login detection reads the macOS keychain, which a scratch `HOME` does not isolate. A failing `security` stub keeps the default on `Anthropic Claude` with no detected login.
- A `Import your setup from Grok Bot?` prompt appears on this machine because the app is installed. Scripts must answer it. A fake `HOME` does not hide it (live 2026-12-27; it was absent on 2026-11-25). The default is No.
- The guest key mint is rate limited per address, and every lane on the machine shares it. Plan for one mint per run, and use `om event push` and local reads for what needs no key.
- The "broken" notice case needs a guest key on a lane: create one price watch, then read the lane log for the 1006 close and "parked" lines, the `watch_runtime` row, and the notice history.

### What to check

- The prompt count from pane transcripts, before and after.
- No model request reaches the stub when a message is typed with no AI.
- A second `om chat` on a finished home shows no prompt.
- The quick start's first watch has exactly one fire in history after three minutes.

## Gotchas

- A real provider's key check has not been driven. The stub proves the flow.
- The hint that names a detected local login is unit-tested only.
- `init-transcript.test.ts` times out on this machine at the Grok Bot import prompt, on main as well.
- The README's install address returned 404 on 2026-11-10 and 2026-11-11, so the compiled install script was read and not run.
- A watch whose author chose the fast lane and that places no order gets no fault on a dropped stream.
