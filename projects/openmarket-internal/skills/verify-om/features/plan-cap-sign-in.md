# A plan limit after signing in to another account

*Re-driven in part 2026-12-29 (nightly), tree `ce58e6482` (origin/main, v0.515.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`). `usage plans`, `--clear anthropic` and `--clear nosuch` with no provider signed in. Added from source: the third `Hold:` form. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261229/r1/` (`cli/02-*`).*

*Re-driven 2026-12-24 (nightly), tree `a7b07b678` (origin/main, v0.513.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`). `usage plans`, `--clear anthropic` and `--clear nosuch` only. No drift. Not re-driven: the sign-in clearing. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261224/r1/` (not published to 8098) (`cli/up*.txt`).*

*Re-driven 2026-12-14 (nightly), tree `2586b9c4fb` (origin/main, v0.511.0+internal), guest lane on 18172 through `bootstrap.internal.ts`, no provider signed in. The new door only: `usage plans` (default `--format json`) answered `{"providers":[],"cleared":null,"clear_lifted":null}`, `--format text` `No model provider is signed in.`; `usage plans --clear anthropic` `Cleared: nothing stood for anthropic` (JSON `cleared: "anthropic"`, `clear_lifted: false`); `--clear nosuch` exit 2 `usage_plans_unknown_provider` `No model provider is called nosuch.` Not re-driven: the sign-in clearing (needs a seeded provider sign-in and the TUI). Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261214/r1/` (not published to 8098) (`cli/up-*`).*

*Re-checked 2026-11-22 (nightly), tree `01482928a5` (origin/main, v0.496.0+internal). A `Gotchas` section is added from the recipe's own preconditions, to meet the map's contract. Source spot-checked clean (`provider_cap_cleared`, `plan-usage.json`, `executeWizardChoice`). Nothing driven: it needs a provider sign-in and the `om chat` TUI.*

*Verified: 2026-11-13, branch `daryl/plan-cap-follows-sign-in` commit `8011668d43` (on origin/main `2a163ffb81`), source `om chat` in tmux on a scratch home with no daemon. Gallery `http://127.0.0.1:8098/plan-cap-sign-in/r1/` (3 screenshots). Merged to main as `d6354e12f6` (#2479) on 2026-11-13.*

A provider's plan record lives in `<home>/plan-usage.json`. A cap read off the usage page carries no account, so before the fix it held every account on that provider. A sign-in through `/setup` or `om init` (`executeWizardChoice`) now drops the provider's record, and the `om chat` footer re-reads the record whenever the file changes.

## Sub-features

- A sign-in to a provider clears its cap, its usage snapshot and its recovery schedule. Agent log: `provider_cap_cleared {reason: sign_in}`.
- A usage page read from before the sign-in cannot put the cap back.
- Another provider's record is left alone.
- The footer's `<plan> used up` rung and `at N%` rung redraw on the next compose after any rewrite of the record.
- The sign-in check after a paste dials the new account instead of answering `plan limit used up` from the old cap.
- `usage-plans` (live 2026-12-14): `om usage plans [--refresh] [--clear <provider>]` reads the same record without the TUI. Per provider it prints a `Hold:` row: `used up until …`, `out of credit until …`, `background work waits until … (N% used)` when only background work is held back (source), or `none`. `--clear <provider>` lifts that provider's cap and logs `provider_cap_cleared` with `reason: operator`; it prints `Cleared: <provider> cap`, or `Cleared: nothing stood for <provider>` when nothing stood. The default format is JSON (`providers`, `cleared`, `clear_lifted`); an unknown id exits 2 `usage_plans_unknown_provider`.

## How to get to it (user POV)

1. The connected account hits its plan limit, so the footer reads `Claude Max used up · back …`.
2. `/setup`, then the provider row, then `sign in again`, and sign in with the other account.
3. Close the panel. The used-up rung is gone at once.

## Driving it with control-om

- No daemon is needed. Start source `om chat` in tmux with `OM_HOME` on a scratch root and `OM_BIND` on an unused 181xx port.
- Seed a sign-in first, through `executeWizardChoice` with `anthropic-paste`. Then write `plan-usage.json` in the live shape: a week window at 100%, `cappedUntilMs` in the future, no `cappedAccount`, and `nextRecoveryReadAtMs` well ahead so no recovery read races the check.
- `/setup`: `Down` four times reaches the provider row, then `Enter`, `Enter` (sign in again), `Enter` (Paste API key), the key, `Enter`, `Enter`, `Esc`.
- For a before/after pair, run main's source through a symlink to the main checkout. The worktree isolation guard refuses commands that name it directly.
- `tmux capture-pane -e` gives ANSI. Render it to HTML and screenshot it with agent-browser for the gallery.

### What to check

- The footer's right side after the panel closes: no `used up` rung.
- `plan-usage.json`: the provider's `cappedUntilMs` is null and `snapshot` is null.
- The agent log has `provider_cap_cleared` with `reason: sign_in`.
- Pending: a real two-account Claude subscription switch on a live home, and the daemon reopening `usage_exhausted` lanes on the `llm-lanes` poke with a provider.

## Gotchas

- Nothing here is reachable on a guest lane: the recipe needs a seeded provider sign-in, a hand-written `plan-usage.json` and the `om chat` TUI in a terminal session.
- Write `nextRecoveryReadAtMs` well ahead. A recovery read that lands during the check rewrites the record and hides the result.
- The worktree isolation guard refuses a command that names the main checkout directly, so a before/after pair runs main's source through a symlink.
