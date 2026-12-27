# Removed: `om code run` and `om code runs`

*Re-checked 2026-12-28 (nightly), tree `afc721de1` (origin/main, v0.513.0+internal): `code run` is still an unknown command, exit 1. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261228/r1/` (`cli/05-agents.txt`).*

*Re-checked 2026-12-22 (nightly), tree `84ba691c6` (origin/main, v0.512.0+internal): `code run` and `code runs` are still unknown commands, exit 1. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261222/r1/` (`cli/23-code.txt`, `cli/24-code-runs.txt`).*

*Verified removed: 2026-12-12 (nightly), tree `2586b9c4fb` (origin/main, v0.511.0+internal; the removal is `b7ba462c2`, #2990), guest lane on 18160 through `bootstrap.internal.ts`. Driven: `code run` and `code runs` exit 1 `om: unknown command 'code'; did you mean one of 'home', 'todo'?`; `om --help` lists no `code`; over MCP stdio `tools/list` still has 505 tools and no `code_run` or `code_runs`, and a `tools/call` of `code_run` answers `MCP error -32602: Tool code_run not found`; a `code_runs` table and its `code_runs_at` index planted in the lane's `om.sqlite` are gone after one `om watch list`. Source only: a package that declares the `code:run` scope is now refused as an unknown scope. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261212/r1/` (`cli/code-run.txt`, `cli/code-runs.txt`, `cli/help-top.txt`, `cli/code-runs-table-drop.txt`, `mcp/mcp-1.json`). The feature was live from 2026-12-05 (#2924) to 2026-12-11.*

The terminal's QuickJS sandbox is gone. A person who types `om code run` gets the unknown-command line. Nothing replaces it; `om computer repl` keeps its own sandbox and is unchanged.

## Sub-features

- `gone-verbs`: `om code run [file]` and `om code runs` exit 1 with `om: unknown command 'code'` and `Run 'om --help' to list commands (om v<version>).` (live).
- `gone-tools`: the `code_run` and `code_runs` actions and their `code_run_*` and `code_runs_failed` error codes are deleted. They were CLI only, so the MCP count does not move (live: 505).
- `table-drop`: every open of a home runs `DROP INDEX IF EXISTS code_runs_at; DROP TABLE IF EXISTS code_runs;` (`runner/db.ts`, `dropCodeRunsTable`), so an older home loses its run audit rows the first time any `om` verb or the daemon opens it (live).
- `scope-gone`: `code:run` leaves the package scope vocabulary; only `net` waits in `PENDING_ENFORCEMENT` (`packages/contracts/src/package-scopes.ts`). An install that lists `code:run` is `schema_unsupported` `… (plugin.json scopes unknown scope code:run).` (source; `PackageScopeIdSchema`).

## How to get to it (user POV)

1. Type `om code run` at a terminal.
2. Read the unknown-command line and `om --help`.

## Driving it with control-om

- `control-om om -- code run </dev/null` and `code runs`: exit 1 with the line above.
- `control-om om -- --help`: no `code` row.
- MCP: `tools/list` over `control-om om -- mcp serve --stdio --no-fire-bridge` has no `code_run`; a `tools/call` answers `Tool code_run not found`.
- Table drop: `sqlite3 <lane home>/accounts/guest/om.sqlite "CREATE TABLE code_runs(id TEXT PRIMARY KEY, at INTEGER); CREATE INDEX code_runs_at ON code_runs(at);"`, run `control-om om -- watch list`, and check `sqlite_master` has no `code_run%` row.

## Gotchas

- The did-you-mean names whatever command is nearest (`home`, `todo` on 2026-12-12); do not pin it.
- Earlier census blocks in the README still describe the verbs as they were on their date; this file is the current state.
