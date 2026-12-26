# Persona auto-learning and loading into the card

*Re-driven 2026-12-27 (nightly), tree `5a3056f21` (origin/main, v0.513.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`), no sign-in. The whole CLI recipe, no drift. `persona set` with no `--source` prints `om: persona set, yours with no managing tool.` Not driven: folding, learning and undo, which need an account. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261227/r1/` (`cli/15`).*

*Re-driven 2026-12-18 (nightly), tree `9ab251b4a` (origin/main, v0.511.0+internal), sandboxed lane on 18140 through `bootstrap.internal.ts`, no sign-in. The whole CLI recipe, no drift: `persona show` (the default, `MCP clients: off (om config set mcp.operator_voice on)`, `Learning: on, updates apply as you post (om config set agent.persona_learning off)`), `persona set … --source acme` (`om: persona set, managed by acme.`), `show` heading `Your persona (managed by acme)`, `show --json` (`persona`, `stored`, `source`, `mcpOperatorVoice`, `learning {on}`), the 4001-character refusal (exit 2), `Learning: off`, and the three `persona clear` outcomes. Not driven: learning and the fold into a card (they need a model, a sign-in and a library mirror). Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261218/r1/` (`cli/07-persona.txt`).*

*Re-checked 2026-11-22 (nightly), tree `01482928a5` (origin/main, v0.496.0+internal), guest lane on 18188 through `bootstrap.internal.ts`. `persona show` printed the default persona (`none stored`), its voice and length lines and `MCP clients: off`. Not re-driven: `set`, `clear`, learning, the card. (`cli/40-persona-show.out`.) Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261122/r1/`*

*Re-driven 2026-11-16 (nightly), tree `53885683de` (origin/main, v0.495.0+internal), guest lane on 18188 started through `bootstrap.internal.ts` (PR #24's wrapper), booted with no guest 429. `persona show` (the default, `MCP clients: off`, `Learning: on, ...`), `persona set ... --source acme` (`om: persona set, managed by acme.`), `persona show --json`, the 4001-character refusal (exit 2), `Learning: off` after the setting, and all three `persona clear` outcomes. Not driven: learning and the fold into a card (they need a model and a sign-in). Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261116/r1/`.*

*Re-read on main 2026-11-04 (nightly), tree `9acb5fb56` (origin/main, v0.491.0; #2275 merged as `ffce9accc` in v0.489.0, #2288 and #2289 in v0.491.0). CLI only, on the guest lane 18163: `persona show` on a fresh home read the default plus `MCP clients: off (…)` and `Learning: on, updates apply as you post (om config set agent.persona_learning off)`; `persona set` of ten short lines printed no `Room drafts` row (all carried, #2279); `persona set` of 40 lines (3,870 characters) printed `Room drafts: first 23 of 40 lines` in `set` and in `show` (#2288); 7,610 characters exit 2 `keep it at most 4000 characters`; `config set agent.persona_learning off` → `Learning: off`; `persona clear`. The hold and per-card learning routes are gone (#2289); nothing in this guide used them. Not re-driven: learning on a signed-in home, the fold into a card. Evidence: `http://127.0.0.1:8098/vom-nightly-20261104/r1/` (`cli/90-99`).*

*Verified: 2026-11-03. Branch `daryl/persona-auto-learn` (PR #2275, merged as `ffce9accc`, in v0.489.0). Last driven tree `2d240ff0e` before rebase; the PR head was `cfd976391`. The live rows below predate the digest budget (#2279, `abc1e6bc9`), so the `first 8` rows they quote are the old output.*

*Setup:*
- *a test account, never the operator's: `@dboon_ref`, signed in with `om login --headless-json` on a scratch `OM_HOME`;*
- *the daemon from source on 127.0.0.1:18174 with `OM_LIBRARY_DIR` set (without it a non-default home runs no library mirror, and the fold cannot load the card);*
- *no model provider.*

*What happened:*
- *`om persona set` with 10 lines printed `Room drafts: first 8 of 10 lines`.*
- *About 5 minutes after boot, once the mirror finished its first pass, the daemon folded the text into a new `Persona/dboon-ref.md` at r1 holding all 10 voice rules. It loaded the card, set `rooms.persona_source` to `library:<doc>`, and advanced the trusted head (`agent.persona_learning.auto_head.<sha>` at r1). Retries answered `unchanged`.*
- *`om persona set --source acme-voice` with 2 lines folded as a union: 10 own lines then 2 acme lines. `show` printed `From: acme-voice` and `Room drafts: first 8 of 12 lines`.*
- *A second acme write replaced only `acme rule one` with `acme rule one v2`.*
- *`om persona clear --if-source acme-voice` printed `om: persona cleared, lines from acme-voice removed from your card.` and left the 10 own lines.*

*Not driven:*
- *a learn pass, since the test account has no model;*
- *undo and decline memory;*
- *the first card created from posts;*
- *the length refusal;*
- *the moved-head rebase.*

*The last four are unit- and integration-tested. The guest home showed the `show` rows; the account home showed everything else.*

*Evidence: `~/dev-notes-artifacts/om-persona-auto-learn/run-artifacts/live-*.txt` (text captures; nothing was published to 8098).*

Learning updates your persona as you post, with no approval step. Any persona you load joins the learned card instead of switching learning off. `agent.persona_learning off` is the one switch for the persona; `memory.learning` is a separate one for learned notes.

## Sub-features

- **Learning applies itself.** Every learned change publishes to the loaded HOME card through the automatic proposal CAS: all scopes, forced runs (`om persona learn --now`) and hand-edited cards. Pending learner proposals left by an older daemon close as superseded. Code: `runner/rooms/persona-learn.ts` (`applyAutomaticPersonaCandidate`, `supersedeLearnedProposals`).
- **First card.** It is created at 30 own posts and loaded with `runPersonaUse`, unless the default voice was chosen or a hand-set or tool persona is stored.
- **Undo.** A history restore or hand edit that drops learned lines records them as 90-day declines (`recordUndoneLearning`). Learning keeps running.
- **Length.** A card whose digest passes 4000 characters is refused when learned, with outcome `refused_too_long`.
- **Fold.** `persona_set`, `om persona set`, `om persona infer --yes` and `om config set rooms.persona` apply at once. At the next library-persona sync the text becomes the card's newest revision (`runner/rooms/persona-fold.ts`). Hand-set text replaces the card. Notes read `Persona set by hand` or `Persona from <tool>`.
- **Tool merge.** Labelled text merges voice rules by rule text (`mergeToolRules` in `runner/rooms/persona-merge.ts`):
  - the first write adds;
  - a later write swaps only the tool's changed lines;
  - `clear --if-source` removes exactly them, noted `Persona from <tool> removed`;
  - the label's last text is stored at `agent.persona_source_base.<sha>`.
- **Moved head.** A learned update whose card moved mid-pass rebases onto it; the head wins a conflict.
- **Show.**
  - `om persona show` names the card (`Your persona (card: Persona/<slug>.md)`) and has rows `Learning: on, updates apply as you post (om config set agent.persona_learning off)`, `Updated: <age> ago, from N of your messages`, `From: <tool>` and `Room drafts: first N of M lines` only when the digest leaves lines out.
  - `persona_show` and `--json` keep `card: boolean` and add `learning`.

## How to get to it (user POV)

1. Sign in and post in your rooms; after 30 of your own posts a persona card is made and loaded.
2. `om persona show` names the card and its `Learning:` row.
3. `om config set agent.persona_learning off` stops learning; `om persona set` or `persona clear` replace or drop the text.

## Driving it with control-om

1. **Sign in a scratch home on a test account.** Run `OM_HOME=<scratch> OM_BIND=127.0.0.1:<agent port> bun packages/cli/src/bootstrap.ts login --headless-json` in the background, then hand the operator the `verificationUri`. Never use the operator's own home: a fold writes their real `Persona/<handle>.md`.
2. **Set the persona before the daemon boots:** `persona set "<lines>"`, or `--source <tool>`.
3. **Boot the daemon:** `OM_LIBRARY_DIR=<scratch lib> … run`. Wait for the `[library-mirror]` first pass, then `[library-persona] persona text added …`, or read the card under `<scratch lib>/home/Persona/`.
4. **Check the settings and show.** Read `rooms.persona_source` and `agent.library_persona_doc` in `accounts/<handle>/om.sqlite`, then run `persona show`.
5. **Refold.** For a second write, set it while the daemon runs; the next 5-minute sync folds it. `POST /api/library/persona/sync` syncs but never folds.
6. **Tear down.** Kill the daemon by pid and delete the scratch home and library.

## Gotchas

- **A guest lane proves the CLI rows, not learning.** With no card and no sign-in (driven 2026-11-16): `persona set "<text>" --source acme` prints `om: persona set, managed by acme.` (no `Room drafts` row); `persona show` heads `Your persona (managed by acme)`; after `config set agent.persona_learning off` the row is `Learning: off` with no hint. `persona clear` has three answers: `--if-source other` prints `om: persona left in place, managed by acme, not other.`, a plain clear prints `om: persona cleared, the default applies.`, and a clear with nothing stored prints `om: no persona stored; the default already applies.` All exit 0.
- **"HOME library mirror directory is not available" for the first minutes.** The fold needs the mirror health row, written after the mirror's first full pass. On a non-default home with no `OM_LIBRARY_DIR` the mirror never runs.
- **Room drafts and the MCP voice carry voice rules past 8 only while the digest has free room** (#2279, after v0.489.0). Rules 9 and on join whole, in card order, until the 3000-unit budget; identity is never shortened for them, and a digest that needed trimming gets none. Pinned by `persona-digest-parity.test.ts` against selfmd `af0ac00`. *Driven 2026-11-04 on main `9acb5fb56`: a 10-line `persona set` showed no `Room drafts` row, and a 40-line one (3,870 characters) read `Room drafts: first 23 of 40 lines`.*
- **MCP clients get the voice only with `om config set mcp.operator_voice on`** (off by default). `/rooms` drafts use the persona with no switch. `session_grants` reports `operatorVoice: on|off`.
- **A folded card carries the template's six `Never do` rules.**
