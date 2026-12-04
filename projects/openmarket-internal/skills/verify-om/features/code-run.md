# Run sandboxed JavaScript: `om code run`

*Verified: 2026-12-05 (nightly), tree `33df98e9cb` (origin/main, v0.508.1+internal), guest lane on 18156 through `bootstrap.internal.ts`. First live proof of #2924. Driven: a stdin script printing `hi from code_run`; `--input '{"a":1}' --format json` reading `readStdin()` (`ended: "ok"`, `stdout` `{"got":{"a":1}}`, `wall_ms` 14); `Date.now()` with no import printing the fixed `1767225600000` (2026-01-01T00:00Z) and with `--import om:clock` the real time; `--import om:nope` exit 2 `Unknown import: om:nope.`; `--import om:store` exit 2 `Not available yet: om:store.`, both with `Imports available: om:log, om:scratch, om:crypto, om:clock.`; `while(true){}` under `--wall-ms 300` exit 1 `Stopped: still running at its 300 ms limit.` (hint `Raise limits.wall_ms (cap 600000) or do less work.`); a growing array under `--memory-mb 8` exit 1 `ended: "error"`, `stderr_tail` `InternalError: out of memory`; a thrown `Error("boom")` exit 1 `ended: "error"`; `om code runs` in text and JSON. Over MCP stdio `code_run` answers `Tool code_run not found`. Not driven: the `om:log`, `om:scratch` and `om:crypto` imports, the `code:run` grant path for packages, stdout truncation. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261205/r1/` (`g-code-run-*.txt`, `g-code-runs*.txt`, `g-mcp-full.json`).*

A person at a terminal runs a JavaScript file, or code piped on stdin, in a QuickJS sandbox inside om. The code reaches nothing outside the sandbox but the imports it names (source), and its clock is fixed unless it imports `om:clock` (live). It reads `--input` through `readStdin()` and prints with `console.log`. Every run is recorded by the hash of its code, never the code itself, and `om code runs` lists them. Only the terminal can run it: the verbs are CLI only, and no agent, MCP client or hosted assistant reaches them.

## Sub-features

- `run`: `om code run [file]` with `--input <json>`, `--import <names>` (comma separated or repeated), `--memory-mb <n>`, `--wall-ms <n>` and `--format text|json`. A file of `-`, or no file, reads the code from stdin; with no file on a TTY it refuses with `give a file, or pipe the code on stdin`. Text output is the script's stdout. JSON is `{id, ended, stdout, stdout_truncated, stderr_tail, wall_ms}`.
- `ended`: `ok` (exit 0), `error` for a throw or an engine error such as out of memory (exit 1, `stderr_tail` holds the message), `over_time` for the wall limit (exit 1, `code_run_over_time`).
- `imports`: `om:log`, `om:scratch`, `om:crypto` and `om:clock` are served. `om:store` is in the contract but not served yet (`code_run_import_not_available`). Any other name is `code_run_import_unknown`. Both refusals exit 2 and list the served imports.
- `clock`: with no `om:clock` import, `Date.now()` reads `1767225600000` on every run.
- `limits`: the default is 256 MB and 60,000 ms (`memory_mb`, `wall_ms_limit` in `code runs --format json`); the wall cap is 600,000 ms.
- `audit`: `om code runs [--limit n]` prints `<time> · <ended> · <n> ms · terminal · <sha12> · <imports|no imports>`, newest first; an empty list prints `No code runs yet.` JSON carries `id`, `at`, `caller`, `code_sha256`, `imports`, `memory_mb`, `wall_ms_limit`, `ended`, `wall_ms`.
- `reach`: `code_run` and `code_runs` have the `cli` catalogue only and are not on MCP stdio (live). A caller other than the terminal is refused `code_run_not_granted` unless it holds a `code:run` grant, which only a package or engine path can carry (source).

## How to get to it (user POV)

1. Write a script, for example `console.log("hi")`.
2. `om code run script.js`, or pipe it: `echo 'console.log(1)' | om code run -`.
3. Pass data with `--input '{"a":1}'` and read it with `JSON.parse(readStdin())`.
4. `om code runs` to see what ran.

## Driving it with control-om

- Any lane works, guest or bare. No model, network or account is needed.
- Pipe a file into the wrapper: `control-om om -- code run - < /abs/path/script.js`. A harness that feeds `/dev/null` on stdin runs empty code.
- Success: `--input '{"a":1}' --format json` with `console.log(JSON.stringify({got: JSON.parse(readStdin())}))`; assert `ended: "ok"` and the echoed object.
- Clock: run `console.log(Date.now())` with and without `--import om:clock`.
- Refusals: `--import om:nope`, `--import om:store`, `while(true){}` with `--wall-ms 300`, `throw new Error("boom")`.
- Audit: `code runs --format json --limit 2` and check each row has `code_sha256` and no code text.
- MCP: `tools/list` over `control-om om -- mcp serve --stdio --no-fire-bridge` has no `code_run`; a `tools/call` answers `MCP error -32602: Tool code_run not found`.

## Gotchas

- A memory overrun does not end as `over_memory` in this drive. With `--memory-mb 8` the engine raised `InternalError: out of memory` inside the script, so the run ended `error`, not the `code_run_over_memory` code the action also declares.
- The text list prints the run time in UTC, the same instant as `at` in the JSON.
- The default clock is fixed, so code that measures elapsed time with `Date.now()` reads zero unless it imports `om:clock`.
