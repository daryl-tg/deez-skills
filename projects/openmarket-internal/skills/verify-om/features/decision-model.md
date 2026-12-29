# Decision model: who answers an ai step

*Re-driven in part 2026-12-30 (nightly), tree `6d2c4fe4d` (origin/main, v0.519.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`), a scripted model on 18121. First drive of `--no-probe` (#3141); no value, a pick, a bad value and `--clear`. Not driven: the `/setup` row, the arm card, an ai step, Jev. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261230/r1/` (`cli/01-decision-no-probe.txt`).*

*Re-driven 2026-12-27 (nightly), tree `5a3056f21` (origin/main, v0.513.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`), a stand-in model stored through `model/connect`. Driven: every value of the verb; an ai step answered by the pick (`Errand · decided by openai-compatible/fake`, `last run decided by openai-compatible/fake`); the `/setup` row, its picker and its probe. Not driven: a paid Jev answer. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261227/r1/` (`cli/14`, `cli/25`, `cli/26`, `tui/22` to `tui/25`).*

*Re-driven 2026-12-20 (nightly), origin/main `ae426e9ff` (v0.511.0+internal), on the series rig's follower lane 18125 through `bootstrap.internal.ts`, with no model and no TypeSafe key. Driven, the CLI verb only: no value, `--format json`, `jev` with no key, the `typesafe/jev-1.13.0` and `bogus` refusals (exit 2, `Not a decision model` and ``Give `auto`, `jev` or `<provider>/<model>` …``), `--clear`, the `settings` row `agent.decision_model|jev`, and `config get` exit 2. No drift. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261220/r1/decision-model.txt`.*

*Re-driven 2026-12-02 (nightly), tree `3d72c81c6f` (origin/main, v0.501.0+internal), guest lane on 18152 through `bootstrap.internal.ts`, no model, no TypeSafe key. The CLI verb only: no value, `--format json` (`{decision, words, changed}`), `jev` with no key, `typesafe/jev-1.13.0` and `bogus` refused, `--clear`. `config get agent.decision_model` is `unsupported config key`. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261202/r1/` (`cli/90-*` to `cli/95-*`, `cli/100-*`).*

*Verified: 2026-12-01, branch `daryl/decision-model-setting` at tree `bbc69dfdc9` plus the change (merged as #2836, `85e6abd08a`), source lane on 18130 through `control-om` (public entry), every OpenMarket origin dead, a fake openai-compatible model on 18131 stored through `model/connect`, a loopback webhook sink on 18132, the owner's TypeSafe key passed as `TYPESAFE_API_KEY` only. Driven: the CLI verb for every value, the `/setup` decision row, picker and pick, the arm card's `Decides` row, the seal on the errand file, and `decided_by` in `watch history` and `watch show` for `jev`, a pick and `auto`. Not driven: a verdict Jev settles (TypeSafe answered 402 Payment Required on every question), the ai-step backtest (a bare lane has no bars). Evidence: `http://127.0.0.1:8098/decision-model-202612011830/r1/`.*

`agent.decision_model` names who answers an ai step that names no model: `auto` (default, the chat model, today's behaviour), `jev` (Jev answers a no-tools word or verdict step first when sure, the sealed model answers the rest), or one `provider/model` (that model, and Jev is never asked). The choice is sealed with the chain at arm, so a change reaches new arms only.

## Sub-features

- **`om setup decision-model [value]`.** No value prints `Decision: auto (the chat model decides)`. `jev` prints `Decision: jev (Jev decides first, else the chat model)` with a TypeSafe key, and ``Decision: jev (no TypeSafe key: chat decides until `om setup typesafe`)`` on a home with none (live 2026-12-02). A pick prints `Decision: openai-compatible/fake`. The pick is asked one question first: a refusal is `decision_model_refused`, and a model that does not answer is saved with `could not check …; saved anyway` (source). `typesafe/jev-1.13.0` exits 2 with `Not a decision model` and the three spellings. `--clear` goes back to `auto`. The setting is read and written only through this verb and `/setup`: `config get agent.decision_model` is exit 2 `unsupported config key`. The value lands in the `settings` row `agent.decision_model` of `accounts/guest/om.sqlite`.
  - **`--no-probe` (#3141, live 2026-12-30)** saves the pick without asking the model: `Decision: openai-compatible/fake`, then `Probe: skipped` (`probeSkipped: true` in JSON). A value that is no model still exits 2, `Not a decision model: 'bogus'.`
- **`/setup` row.** MODELS reads chat, review, writing, `decision`, image. Under `jev` the row reads `decision   jev   Jev decides first, else the chat model`. Enter opens `Decision model (answers an ai step that names no model):` with `auto (the chat model decides)`, `jev` (`(no TypeSafe key: chat decides)` with no key), each connected model and `custom`. Esc prints `Cancelled.` A pick is probed (`openai-compatible/fake answers.`), then `Press Enter to return to the panel.`; back on the panel the row reads the pick, the provider's SIGN-INS roles column ends `decision`, and the status reads `Decision: <pick>.`
- **Arm card.** `om watch arm <watch> <step>` under `jev` prints `Decides   Jev, else <model>` between `Sends to` and `Cost`. After yes, `schedules/<watch>--<step>.json` holds `payload.model` and `payload.decider: "jev"`. A pick seals `decider: "model"`; `auto` seals no decider.
- **Who decided.** `om watch history <watch>` titles the step row `Errand · decided by <provider/model>`; the JSON row carries `decided_by`. `om watch show <watch>` prints `last run decided by <provider/model>` under the step. `auto` prints neither.
- **Fallback.** Under `jev`, a Jev fault, an unsure answer, no key, tools or text output go to the sealed model. A 402 from TypeSafe is a fault: `agent.log` gets one `jev_call` line with `status: 402` and the row names the sealed model.

## How to get to it (user POV)

1. `om setup decision-model jev` (or a `provider/model`), or `/setup` in `om chat`, MODELS, the `decision` row.
2. Arm an ai step that names no model; its card's `Decides` row names who answers.
3. `om watch history <watch>` shows `decided by <provider/model>` on each run.

## Driving it with control-om

1. Boot a bare lane with a fake model and `--env TYPESAFE_API_KEY=…` (read the key from the owner's vault into a 0600 scratch file; copy nothing else). Set the same env on every CLI call.
2. `curl -X POST /rpc/v1/model/connect {"baseUrl":"http://127.0.0.1:<fake>/v1","model":"fake"}`, then `model/set {connection}`: `/setup` shows MODELS only for a stored connection.
3. A step needs a destination: `om setup webhook --webhook-url http://127.0.0.1:<sink>/hook --allow-private-network --name sink --default` against a loopback sink that answers 200 (setup probes the URL).
4. `om watch create <w> --inbound`, `om watch edit <w> --classifier-mode accept_all`, `om watch action add <w> --action '{"kind":"ai","id":"decide","payload":{"prompt":"…","output":{"type":"verdict"},"tools":[],"definitions":{…}}}'`. The CLI arms a non-money step on add with no card; to see the card, `om watch pause <w>` then `om watch arm <w> decide` in tmux.
5. `om event push <w> --text "… [<run-id>]"`, then read `om watch history <w>` and count `jev_call` lines in `agent.log` before and after.

## Gotchas

- `om watch arm <w>` with no step after `pause` says `no chain … waits for your OK`; name the step.
- `/setup`'s picker leaves `Press Enter to return to the panel.` below the old frame; the row looks stale until that Enter.
- `/setup` shows Jev as `not checked` for an env key and `reads_ok` for a stored key whose free read passes, even while every paid question returns 402. Read `agent.log` `jev_call` lines, not the panel.
