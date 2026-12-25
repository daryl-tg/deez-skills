# Publish an agent you made (om agent publish, agent_publish)

*Re-driven 2026-12-26 (nightly), tree `f0a3a766d` (origin/main, v0.513.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper), a scripted model on 18121: `agent publish vomscout --dry-run` prints `Would publish @your-username/vomscout 0.1.0`. The engine question and the card's rows corrected from source. Not driven: a real publish, the card. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261226/r1/` (`cli/82-pub.txt`).*

*Re-driven 2026-12-16 (nightly), tree `780b8a62f` (origin/main, v0.511.0+internal), one bare lane on 18140 through `bootstrap.internal.ts` (dummy data key, stand-in model on 18143). #3003's `publish-binds-dry-run` through `package_publish` in `om chat`, against a stand-in registry on 18142 that hashed each upload. Not driven: an armed MCP publish (this session's harness is refused `capital_yolo_harness`), a real registry, `om agent publish`. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261216/r1/` (`tui/10-*` to `tui/14-*`, `cli/20-*` to `cli/24-*`).*

*Re-driven 2026-12-03 (nightly), tree `ea78ecf6a4` (origin/main, v0.505.0+internal), guest lane on 18152 through `bootstrap.internal.ts`. First live proof of #2879 (`watch-with-agent` below) on dry runs: `agent create --file draft.json --yes` made `vompricer` with no model (its sample answers `No LLM API key configured`); a watch whose `ai` step names it answers `share_choice_required` `vom-ag3 has an agent: pick what ships`; `--with-recipe` reads `Agent: vompricer publishes as @your-username/vompricer v0.1.0, public (new)`, `Agent listing: answers what a coin is trading at, from live market data · cover: registry's automatic one` and `Needs om with agents: public om can't run vompricer`; `--fires-only` reads `Agent: vompricer stays home`. Found by driving: an agent installed from a folder with `om install <dir>` blocks both (README known gaps). Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261203/r1/` (`cli/share-ag3-*`, `cli/share-agent*`).*

*Re-checked 2026-11-27 (nightly), tree `68d49523c` (origin/main, v0.498.1+internal), guest lane on 18184 through `bootstrap.internal.ts`. #2733's platform visibility rule, live on a fixture folder: `om publish <dir> --dry-run` on an `om-package.json` of kind `agent-plugin` named `@openmarket/held-agent` with no `visibility` exits 2 `visibility_required` before any network call; the same manifest with `"visibility":"private"` passes that check and stops at `plugin has no plugin.json`. Not driven: `om agent publish` itself (needs a registry stand-in), the engine-install trust ask (`--trust-publisher`). Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261127/r1/` (`cli/guest-refusals.txt`).*

*Verified: 2026-11-11, branch `daryl/agent-listing-publish` tree `c6944b91eb`, on main since #2458 (`f98a580314`, merged 2026-11-11; not re-driven on main), bare lane on 18131 from the feature worktree with one stand-in on 18132 answering `/auth/validate-api-key` and the fake model, `OM_REGISTRY_URL` at an in-memory registry preview on 18120 built from registry branch `daryl/agents-category`. Driven: `agent create --file draft.json --yes` with a `listing`, the staged files, `agent list --format json`, two `agent publish --dry-run` runs, the TTY publish card (declined), `agent publish --yes` twice, then the registry's `/agents` and the agent's page. Not driven: MCP `agent_publish` (needs `om mcp arm`), `--cover`, `--artwork`, a coding agent, a real registry. Evidence: `http://127.0.0.1:8098/registry-agents-category/r2/`.*

`om agent publish <name>` puts an agent you created on the registry as `@<username>/<name>` in one step. It stages a copy of the agent's folder, writes `om-package.json` with the listing (display name, tagline, tags), and publishes behind one tier-3 card. The agent's own folder is never changed. The listing is set when the agent is created, through `listing` on the draft, and can be overridden at publish.

## Sub-features

- `agent_create` draft takes an optional `listing`: `displayName` (1 to 40, one line), `tagline` (1 to 200, one line), `tags` (1 to 8, each 1 to 32), `avatar` (one emoji, no letters or digits), `jobs` (1 to 5, each 1 to 120). Hidden characters are refused. The create card gains a `Name` row.
- The listing lands in the agent's folder: `plugin.json` `description` (tagline), `keywords` (tags), `catalog.jobs`, `catalog.displayName`, and `AGENT.md` `avatar`. With no listing the files are as before.
- `agent_publish` (tier 3): input `agent`, optional `listing`, `dry_run`, `yes`, `cover_words`, the artwork fields, `registry`. CLI flags `--dry-run`, `--yes`, `--cover`, `--artwork`, `--artwork-alt`, `--registry`, `--name`, `--tagline`, `--tag` (repeatable).
- Version: the plugin's own version on a first publish, a patch bump of the registry's latest after that.
- Card rows `Package`, `Version`, `Name`, `Tagline`, `Tags`; question `Publish agent <name> to the registry?`. A dry run raises no card.
- Refusals: `not_local` (the agent did not come from this home), `not_found` (no staged folder), `package_deleted` (the coordinate was deleted on the registry).

- `publish-binds-dry-run` (#3003, live 2026-12-16): `package_publish` ships only the bytes its dry run showed.
  - The dry run returns `plan.sha256`; the real call passes it as `sha256`. The registry stand-in received exactly that digest.
  - With no `sha256` the call is refused before any card: `dry_run_required: publishing needs the dry run's sha256; no card was raised`, hint `Preview with dry_run=true, then publish with its plan.sha256 as sha256.`
  - A file edited while the card is open, then `y`: the job ends `failed`, code `package_changed`, and nothing is uploaded.
  - The card's rows are Package, Version, Door, Name, Tagline, Tags and Cover; a row with no value is left out (source `private/agents/actions/publish.ts`).
  - The card never shows the digest. `om publish <dir> --yes` at a terminal needs no `sha256`.
- `platform-visibility` (added 2026-11-27, #2733): an `agent-plugin` package under `@openmarket` or `@om-core` must name `visibility` to publish. `om publish`, `om watch publish` and `package_publish` (with `--dry-run` and `--validate` too) refuse it first:
  - `{"error":"visibility_required","message":"@openmarket/held-agent names no visibility, so it would publish public.","hint":"Add \"visibility\" to om-package.json: \"private\", \"unlisted\" or \"public\"."}`, exit 2.
  - Every other scope and kind keeps the public default.
- `engine-any-publisher` (added 2026-11-27, #2733, source only): `om install` of an engine from a publisher that is not `@openmarket` or `@om-core` on a known registry asks `Not from OpenMarket. Install <name>@<version> at your own discretion?`. Only a TTY yes answers it; `--yes` alone answers `terminal_required`, and `--trust-publisher` lets a script through. Since #2746 an engine ships only as one JavaScript bundle: `engine.bundle` `{sha256, bytes}` in `om-package.json`, the file at `artifacts/bundle.js`, run by om's own Bun. A manifest that still carries a per-platform `artifacts` block is refused at install (`request_failed` `om-package.json: engine: Unrecognized key: "artifacts"`, live 2026-11-28), and `tool_engine_platform_unsupported` is gone.
- `watch-with-agent` (#2879, dry runs live 2026-12-03): `om watch share <watch>` publishes a watch with the agents its `ai` steps name, as one. The first share must pick what ships (`share_choice_required`, presets `--fires-only` `each post; agent <a> stays home`, `--with-recipe` `each post, the recipe (N steps); agent <a> on the registry`, `--recipe-only`; see [watch-trading-record.md](watch-trading-record.md) `share-choice`). The card names each agent: `Agent: <a> publishes as @<you>/<a> v0.1.0, public (new)` with an `Agent listing:` row, `Agent: <a> stays home`, `Agent: <a> uses @scope/<pkg> vX` (with `(linked, can't confirm unchanged)`), and `Needs om with agents: public om can't run <a>`; a paid watch with a private agent adds `Buyers get <a> access` or `Public watch, private agent: …` (source). The dry run's JSON carries `agents[{agent, step, choice, state, package, version, door, published, page}]`. Only an agent made with `agent create` on this home can ship: one installed from a folder answers `<a> has no package folder at <home>/roster/local/<a>.`, even with `--fires-only` (gap). The commit publishes the agent, then the watch, and the receipt prints `Agent <a>: <page>`; an agent that lands at another version than the card showed is `share_intent_drift`. On install the follower reads `Agent: X vN kept; not tested with this watch (it pins vM)`, `Switch: …` and `Agent: X vM is private; ask @scope for access` (source; needs a registry).

## How to get to it (user POV)

Create an agent with a listing (`om agent create --file draft.json`, or ask om chat to make one), then run `om agent publish <name>`. Add `--dry-run` to see the coordinate, version and listing first.

## Driving it with control-om

Use the bare-lane recipe from [agent-create.md](agent-create.md), with two changes. Point `OM_AUTH_BASE_URL` at a stand-in that answers `POST /auth/validate-api-key` with `{"userId":"<account>","username":"<name>","email":null}`, so the CLI can name the scope. Point `OM_REGISTRY_URL` at a registry you own for the run. Pass both on `control-om up --env` and export them for every `control-om om --` call. Set `OM_API_KEY` to a value that registry accepts as that account.

```sh
control-om om -- agent create --file draft.json --yes        # draft carries "listing"
control-om om -- agent list --format json                    # the row's avatar is the listing's emoji
cat .control-om/home-$OM_LANE_PORT/accounts/guest/roster/local/<name>/plugin.json
control-om om -- agent publish <name> --dry-run              # Would publish @<username>/<name> <version>, then Name, Tagline, Tags, Avatar, Does
control-om om -- agent publish <name> --dry-run --name "Other" --tag a --tag b
control-om om -- agent publish <name> --yes                  # Published @<username>/<name> <version>, Listing: <registry>/@<username>/<name>
control-om om -- agent publish <name> --yes                  # the next patch
```

The card needs a TTY. Drive it with `expect`, wait for `Publish agent`, and answer `n` to leave nothing published.

Prove the dry run posted nothing by reading `GET <registry>/v1/search?kind=agent-plugin&q=<name>` before and after. Prove the stage was removed by listing the temp directory for `om-agent-publish-*`.

The platform rule needs no lane account. Write a fixture folder outside the repo:

```sh
mkdir -p "$SCRATCH/held-agent"
echo '{"spec_version":"1.3","kind":"agent-plugin","name":"@openmarket/held-agent","version":"0.1.0"}' \
  > "$SCRATCH/held-agent/om-package.json"
control-om om -- publish "$SCRATCH/held-agent" --dry-run     # exit 2 visibility_required
# add "visibility":"private" and run it again: the next refusal (plugin has no plugin.json) proves the rule passed
```

To drive `publish-binds-dry-run`, point `OM_REGISTRY_URL` at a stand-in that answers `GET /v1/health`, 404 for lookups, and `POST /v1/publish` (multipart field `tarball`; log its sha256). Have the stand-in model call `package_publish` with the arguments you want. Turn auto-approve off with shift+tab first, or the publish runs with no card.

## Gotchas

- The staged folder is under the account home, `.control-om/home-<port>/accounts/guest/roster/local/<name>`, not directly under the lane root.
- With every auth URL dead the publish stops at the username lookup. The stand-in is what lets a bare lane publish.
- An agent made by `agent_create` ships no `README.md`, so its registry page reads "No README in this version."
- `agent_configure` edits live in the instance overlay and are not published. The published agent is the package folder.
- `control-om down` takes the port from `OM_LANE_PORT`, not from a `--port` flag.
- Six pinned test files fail on main for reasons unrelated to this feature (`approval-carrier`, `surface-goldens`, `mcp-stdio-catalog`, `capital-parity`, `answer-vocabulary-ratchet`, `agent-tool-metadata`), measured on `0ad4768f66`.
