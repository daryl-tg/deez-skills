# Import another agent's setup

*Re-driven in part 2026-12-29 (nightly), tree `ce58e6482` (origin/main, v0.515.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`). `migrate hermes` on a made-up folder: the dry run, the refusal without a yes, and `migrate_source_missing`. No drift. Nothing was imported. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261229/r1/` (`cli/05-*`).*

*Re-driven 2026-12-24 (nightly), tree `a7b07b678` (origin/main, v0.513.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`). Steps 1 to 5 with no channel: the plan, the refusal, `--yes` (`Hermes: imported (6 items)`), the second plan (`exists` on all six), the OpenClaw and Grok Bot plans. No drift. Imported notes list with origin `asked` in `om memory list`. Not re-driven: the channel branch, `--yes` for the other two. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261224/r1/` (not published to 8098) (`cli/mg-*`).*

*Re-driven 2026-12-14 (nightly), tree `2586b9c4fb` (origin/main, v0.511.0+internal), guest lane on 18172 through `bootstrap.internal.ts`, fixtures copied to scratch and `HOME` pointed at an empty scratch folder. **First live proof of the channel branch:** the lane had a default webhook channel from another recipe, so `migrate hermes --source … --dry-run --format text` planned `create watch Morning brief  new paused watch` (and FOMC reminder, Funding check, Weekly review) beside `create note Movers pulse`, `create role Hermes` and `skipped routine Disk sweep`; without `--yes` it exited 2 `Importing from Hermes needs confirmation.`; `--yes` ended `Next:` with one `om watch arm mig-hermes-<name>` per watch and `Hermes: imported (11 items)`, and the four `mig-hermes-*` watches list as `paused: start the steps · om watch arm …`; a second plan read `exists` on all 11 rows. `migrate openclaw` planned `Close recap`, `Breakout watch` and `conflict memory About the user`. `migrate grok-bot --source … --yes` ended `Grok Bot: imported (9 items)` with two paused watches, its `After import:` listing `Ingest: POST /ingest/v1/mig-grok-bot-scout-alert-intake` and `Rotate: om watch rotate-token …`; again, `already here; nothing new`. With no `--source` and an empty `~/Downloads`, `migrate grok-bot --dry-run` exited 0 with the export guide (`Source: no Grok Bot export in ~/Downloads`, `Step 1: …`). `migrate hermes` with no source exited 2 `No Hermes setup at <HOME>/.hermes.` Not re-driven: export and import, the bare detect. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261214/r1/` (not published to 8098) (`cli/mg-*`).*

*Re-checked 2026-11-22 (nightly), tree `01482928a5` (origin/main, v0.496.0+internal), guest lane on 18188 through `bootstrap.internal.ts`. `migrate hermes --source <the repo's hermes fixture> --dry-run --format text` printed `Plan: nothing written yet`, the source and target, and `create` rows, and wrote nothing. Not re-driven: `--yes`, openclaw, grok-bot, a second run's skips. (`cli/85-migrate.out`.) Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261122/r1/`*

*Re-checked 2026-11-21 (nightly), tree `3c4839c59d` (origin/main, v0.496.0+internal), guest lane on 18188 through `bootstrap.internal.ts`: `migrate hermes --dry-run` exits 2 `migrate_source_missing` `No Hermes setup at <home>/.hermes.` with the `--source <path>` hint. Nothing else re-driven. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261121/r1/` (`cli/82`).*

*Re-driven 2026-11-16 (nightly), tree `53885683de` (origin/main, v0.495.0+internal), guest lane on 18188 started through `bootstrap.internal.ts` (PR #24's wrapper), booted with no guest 429. The fixture copies: Hermes plan, the refusal without `--yes`, apply (memories, `instructions.md`, `migrate/hermes/event-routines.md`), the `exists` re-run; OpenClaw's plan (`conflict memory About the user`); Grok Bot with `--yes` (`imported (6 items)` after the Hermes import, then `already here; nothing new`); `migrate_source_missing` and an unknown source. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261116/r1/`.*

*Re-driven 2026-11-11 (nightly), tree `0ad4768f66` (origin/main, v0.494.0), guest lane on 18181, booted with no guest 429. Refusal only: `migrate hermes --dry-run` with no `~/.hermes` exits 2 `migrate_source_missing` and names `--source <path>`. Not re-driven: the three fixtures and `--yes`. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261111/r1/`.*

*Re-driven 2026-11-10 (nightly), tree `c9bc93a355` (origin/main, v0.493.1), guest lane on 18143, booted with no guest 429. `migrate hermes --source <scratch>/hermes --dry-run` on a one-line `memories/MEMORY.md`, exit 0. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261110/r1/` (`cli/migrate-hermes.txt`).*

*Re-driven 2026-11-09 (scheduled maintenance), tree `0d3d29cd27` (origin/main, v0.493.0), bare lane on 18145 (dummy `OM_API_KEY`, dead service URLs) with a scripted fake model on 18144. `migrate hermes --source <scratch copy of the fixture> --dry-run --format text` (the plan, `Keys and tokens: not imported`). Evidence: `http://127.0.0.1:8098/verify-om-maint-20261109/r1/`.*

*Re-driven 2026-11-09 (nightly), tree `5bfa0ccf6` (origin/main, v0.492.0), guest lane on 18143, booted with no guest 429. `migrate hermes --source <fixture copy> --dry-run --format text`: the plan's create and skipped rows. `--yes`, `openclaw` and `grok-bot` are not re-driven. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261109/r1/` (`cli/99`).*

*Re-driven 2026-11-07 (nightly), tree `05f450fc5` (origin/main, v0.492.0; #2377), guest lane on 18141. `migrate grok-bot --source <scratch>/grok-bot/grok-bot-export.json`: `--dry-run --format text` listed `skipped skills 2 built-in skills  bundled with Grok Bot` and ended `After import:` / `om setup, then om migrate grok-bot (2 routines wait for a channel)`; `--yes` ended `Next:` with the same line, then `Grok Bot: imported (7 items)`; a second `--yes` read `Grok Bot: already here; nothing new`; `memory list` held the `mig-grok-bot` memories. Not re-driven: Hermes, OpenClaw. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261107/r1/` (`cli/41-44`).*

*Verified: 2026-11-06 (nightly), tree `50fcc594b` (origin/main, v0.492.0; #2366), guest lane on 18163, booted at 19:18Z with no guest 429. Driven against copies of the repo's test fixtures in a scratch folder: `migrate hermes --source … --dry-run` (JSON and `--format text`), the same without `--yes` (exit 2, needs confirmation), with `--yes` (memories, a skill memory, the role in `instructions.md`, a notes file), a second dry run reading `exists`; `migrate openclaw` and `migrate grok-bot` dry runs. Not driven: routines landing as paused watches (they need a default channel), `--profile`, `--agent`, `--bot`, `om migrate export|import`. Bare `om migrate` blocked in this headless session (README, known product gaps). Evidence: `http://127.0.0.1:8098/vom-nightly-20261106/r1/` (`cli/migrate-*`).*

`om migrate <platform>` reads a Hermes folder, an OpenClaw folder or a Grok Bot
export and plans what it can bring into om: routines become paused watches,
memory and skills become om memories, a role is appended to your standing
instructions, and routines om cannot run as written are kept in a notes file.
Keys and tokens are never imported. A dry run writes nothing; the real run asks
for a yes. Running it again finds what already landed.

## Sub-features

- `plan`: `om migrate <hermes|openclaw|grok-bot> [--source <path>] --dry-run`
  prints `Plan: nothing written yet`, the source and target, then one row per
  item: `create`, `exists`, `conflict` or `skipped`, its kind, name and reason.
  Off a terminal the default output is JSON (`{home, platform, label, items,
  skipped, redactions}`); pass `--format text` for the rows.
- `apply`: without `--yes` off a terminal it exits 2 with `Importing from
  <Label> needs confirmation.`; with `--yes` it writes, then lists `Notes:`,
  `Next:` (when routines wait for a channel), a landed line such as
  `Grok Bot: imported (7 items)` and `Keys and tokens: not imported`.
- `idempotent`: a second plan reads `exists … memory already here` and `section
  already here`; a second applied run ends `<Label>: already here; nothing new`.
- `channel step` (#2377): when a routine is skipped for `no default channel
  yet`, the plan ends `After import:` and the applied run `Next:`, each with
  `om setup, then om migrate <platform> (N routines wait for a channel)`.
- `grok-bot built-ins` (#2377): the Bot's own skills are one `skipped skills
  N built-in skills  bundled with Grok Bot` row; a routine that names one adds a
  `skipped skill <bot>: <Skill>` row with the same reason.
- `routines`: each routine is a paused watch, or `skipped … no default channel
  yet · om setup` when the home has no default channel; a schedule om has no
  timer for goes to `migrate/<platform>/event-routines.md`.
- `detect`: bare `om migrate` lists the platforms it found, then
  `Back up: om migrate export` and `Restore: om migrate import --input
  <archive>`; on a terminal it asks per platform.

## How to get to it (user POV)

Run `om migrate` to see what om finds on this machine, or name the platform:
`om migrate hermes`. Read the plan, then answer the question or pass `--yes`.

## Driving it with control-om

Preconditions: a lane the run started. Never point it at a real `~/.hermes` or
`~/.openclaw`; copy the fixtures out of the repo first so nothing writes into
the checkout:

```bash
cp -R packages/cli/test/fixtures/migrate/{hermes,openclaw,grok-bot} <scratch>/
```

1. **Plan.** `control-om om -- migrate hermes --source <scratch>/hermes
   --dry-run --format text`. Expect `create note Movers pulse` (no om timer for
   every 7 minutes), four `create memory`/`skill` rows, `create role Hermes`
   (`appended to standing instructions`), and `skipped` rows for `Disk sweep`
   (`runs code on the host`), the model setting, the Discord token, sessions
   and logs, and every routine as `no default channel yet · om setup`.
2. **Refusal.** The same without `--dry-run` or `--yes` exits 2.
3. **Apply.** Add `--yes`. The lane home gains
   `memory/preference-mig-hermes-*.md`, `memory/source-mig-hermes-risk-checklist.md`,
   `memory/user.md`, an `## Imported from Hermes` section at the end of
   `instructions.md`, and `migrate/hermes/event-routines.md`.
   `control-om om -- memory list --format json` lists them.
4. **Again.** The dry run now reads `exists` for every written item.
5. **The other readers.** `migrate openclaw --source <scratch>/openclaw
   --dry-run --format text` shows `create note Close recap`, `create note
   Breakout watch` (`om has no condition script trigger`) and `conflict memory
   About the user` after the Hermes import. `migrate grok-bot --source
   <scratch>/grok-bot/grok-bot-export.json --dry-run --format text` shows two
   `Scout:` notes and memories, with a token in one redacted, the row
   `skipped skills 2 built-in skills  bundled with Grok Bot`, and an
   `After import:` block ending `om setup, then om migrate grok-bot (2 routines
   wait for a channel)`. With `--yes` the same line sits under `Next:`, then
   `Grok Bot: imported (7 items)`; run it again for `Grok Bot: already here;
   nothing new`.

## Gotchas

- **Bare `om migrate` reads `~/Downloads`.** In a headless launchd session that
  read waited on macOS folder consent and never returned. Name the platform and
  pass `--source` in an unattended run.
- Routines only become watches once the home has a default channel; a fresh
  guest lane has none, so `--yes` lands memories, the role and notes only. Add
  one first (`setup webhook … --allow-private-network`, the first channel is
  the default) to drive the watch rows: on 2026-12-14 Hermes then imported 11
  items and Grok Bot 9.
- `migrate grok-bot` with no `--source` and no export in `~/Downloads` is not a
  refusal: it prints the export guide and exits 0, and without `--dry-run`
  writes `migrate/grok-bot/export-prompt.txt` (source). Point `HOME` at an
  empty scratch folder so it never reads the operator's `~/Downloads`.
- `migrate` takes no `--format` on an unknown platform's path:
  `migrate bogus --format json` exits 1 `unknown option '--format'` before the
  `migrate_unknown_source` refusal can answer.
- **The import count depends on what is already in the home.** After a Hermes import, Grok Bot's `About the user` memory is a `conflict` (`a different memory holds this slug`), so `--yes` ends `Grok Bot: imported (6 items)`, not 7 (driven 2026-11-16). Both end with `Keys and tokens: not imported`.
- The fixture folders carry `plan.json` and `anchors.json` for the product's
  tests; the CLI ignores them.
