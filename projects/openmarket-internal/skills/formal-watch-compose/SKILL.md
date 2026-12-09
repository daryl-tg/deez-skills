---
name: formal-watch-compose
description: "Property checks and a real-ask usefulness eval for om's watch_compose. Use after a change to the parse, the compose plan, search-leg pace, the all-good hold or the compose card."
---

# Formal check: watch compose

`watch_compose` turns one sentence into watches. The operator's complaint (2026-12-08) is that the
watches it builds are often of no use: names dropped or respelled, chart asks answered with news,
paid searches every 30 minutes, watches that never send. This skill checks the composer two ways.

1. **Properties (layer 1, free).** Seeded generated inputs run through the real code, 50 cases per
   property from a fixed seed by default, 500 for a full sweep. TypeScript has no verifier that
   reaches this code, so the check is generated inputs on the real functions, never a hand model. A
   pass covers the generator's input space at the cases it ran.
2. **Usefulness eval (layer 2, paid).** A private corpus of the operator's real asks through the real
   parse (tier A) or a whole dry-run compose with research (tier B), scored by checks written from
   the usefulness audit.

Plan: `~/Documents/dev-notes/om-watch-compose-usefulness/2026-12-08-harness-plan.md`. Audit:
`~/Documents/dev-notes/om-watch-compose-usefulness/2026-12-08-usefulness-audit.md`.

## Run

The harness lives in openmarket-internal. Before branch `daryl/compose-usefulness` merges, set
`REPO` to its worktree (`~/github/openmarket-internal-compose-usefulness`).

```sh
REPO=${REPO:-~/github/openmarket-internal}
cd "$REPO/packages/cli"

# Layer 1, every attempt: 50 cases per property from a fixed seed, silent when it passes.
# P1 and P2 take about 1 s. P3 and P4 stop at their first counterexample while they are findings
# (about 1 s); once green they take about 110 s and 160 s at 500 cases, a tenth of that at 50.
bun test test/compose-properties.test.ts
COMPOSE_PROPERTY_CASES=500 bun test test/compose-properties.test.ts                # full sweep
COMPOSE_PROPERTY_RANDOM=1 bun test test/compose-properties.test.ts                 # new seeds
COMPOSE_PROPERTY_SEED=1461281381 bun test test/compose-properties.test.ts -t P3   # replay one case

# Layer 2 offline: the scorer pins, the plan stage, and the corpus file's shape. Free.
OM_COMPOSE_USEFULNESS_CORPUS=~/Documents/dev-notes/om-watch-compose-usefulness/corpus/real-asks.json \
  bun test test/evals/compose/usefulness.test.ts
```

Paid tiers need a seed home: a copy holding only the LLM sign-in, never the wallet, venue or channel
secrets. Since 2026-11-30 the sign-in lives in the machine's store `~/.openmarket/llm/` (its own
`om.sqlite` and `vault.key`), not in the account vault, whose `llm:auth-profiles` is a stale copy with
a rotated refresh token. Make the seed with this skill's script. Through the product's own vault code
(`readVaultSecretReadOnly`, `withLlmVault`, `VaultStore`) it reads the active home's account vault
rows `llm:auth-profiles` and `llm:lane-salt:v2` and the machine store's `llm:auth-profiles` and fold
marker read-only, holding the live keys in memory only, and writes them into the seed sealed under
fresh keys: `<seed>/vault.key` and `<seed>/llm/vault.key` are new, never a copy of a live master key,
which also opens the live wallet and venue secrets. No `credentials.json`. `OM_SEED_FROM` and
`OM_SEED_SIGNINS` override the two live stores. `copySeedHome` puts `<seed>/llm/` where the copied
home reads it (`llmVaultHome`):

```sh
S=~/.claude/skills/formal-watch-compose
SEED=$(mktemp -d)/seed && $S/bin/make-seed "$SEED"
```

A Claude or Codex OAuth sign-in refreshes only inside its last 60 s, and the harness refreshes an
expired one on the copy (`resolveFreshOnCopy`, `_harness/lane.ts`). A refresh that succeeds there
rotates the refresh token and signs the live daemon out. So make the seed just before the run, start
only with more than 75 minutes left on `om llm status` `expires`, and compare `expires` after (it must
not move). Delete the seed after the run (`rm -rf "$(dirname "$SEED")"`).

```sh
OUT=~/Documents/dev-notes/om-watch-compose-usefulness/run-artifacts/usefulness
mkdir -p "$OUT"
CORPUS=~/Documents/dev-notes/om-watch-compose-usefulness/corpus/real-asks.json

# Tier A, every attempt: 33 parses x 2 runs, about $0.09 a parse.
OM_RUN_LIVE_EVALS=1 OM_EVAL_SEED_HOME="$SEED" OM_COMPOSE_USEFULNESS_CORPUS="$CORPUS" \
  OM_USEFULNESS_OUT="$OUT" bun test test/evals/compose/usefulness.test.ts -t "tier A"

# Tier B, baseline and final only: the 20 tier-B cases as dry-run composes with research.
OM_RUN_LIVE_EVALS=1 OM_USEFULNESS_TIER=B OM_EVAL_SEED_HOME="$SEED" \
  OM_COMPOSE_USEFULNESS_CORPUS="$CORPUS" OM_USEFULNESS_OUT="$OUT" \
  bun test test/evals/compose/usefulness.test.ts -t "tier B"
```

`OM_EVAL_LANE=anthropic/claude-sonnet-5-5` pins the provider and model (fails closed on any other).
`OM_USEFULNESS_RUNS` sets the repeats (tier A default 2, tier B default 1). `OM_EVAL_KEEP_HOME=1`
keeps the temp copy for its `agent.log`; it holds the seed's credentials, so delete it by hand.
Tier B's OpenFeed previews need an OM key: export `OM_API_KEY` from a key-lane login, never copy a
session `credentials.json` (the harness refuses one). Each run prints `metric A` or `metric B`, the
error count and the spend, and writes `compose-usefulness-tier-<a|b>-<stamp>.md` and `.json` (the
raw answers and plans) into `OM_USEFULNESS_OUT`, which defaults to the system temp directory. Never
let that output or the corpus land in a repository: the corpus is the operator's own sentences.

## Does my change touch the verified code?

```sh
git -C ~/github/openmarket-internal diff --stat b05fdc7785..origin/main -- \
  packages/cli/src/actions/watch/_subject-resolve.ts \
  packages/cli/src/actions/watch/_compose-plan.ts \
  packages/cli/src/actions/watch/_compose-plan-exec.ts \
  packages/cli/src/actions/watch/_compose-approval.ts \
  packages/cli/src/actions/watch/_compose-card.ts \
  packages/cli/src/actions/watch/_source-economy.ts \
  packages/cli/src/actions/watch/_search-leg.ts \
  packages/cli/src/actions/watch/watch-compose.ts \
  packages/cli/src/actions/watch/create.ts \
  packages/cli/src/runner/watch-engine/hold.ts \
  packages/cli/src/agent/runtime.ts \
  packages/cli/test/compose-properties.test.ts \
  packages/cli/test/evals/compose/usefulness.test.ts \
  packages/cli/test/evals/_harness/compose-corpus-harness.ts
```

Only the functions in the coverage record matter; a diff elsewhere in those files does not. Any
change to the parse prompt (`PARSE_SYSTEM_PROMPT`) moves layer 2, so run tier A.

## Properties

| Property | In plain words | Harm if broken |
| --- | --- | --- |
| P1 names kept | Every name given to the parse lands in exactly one watch, spelled as given, and the parse adds no name. | A person's watch misses a name they gave, or watches a name nobody gave. |
| P2 clauses kept | Every clause of the parse's answer (output, step, reading, re-alert spacing, read cadence, lookback, unplaced row, change) is placed or comes back under `unplaced` with a why. | A clause the person said vanishes with no word about it. |
| P3 paid pace (finding) | A paid search leg runs no faster than daily unless the person put a pace on the search itself (the search block's `cadence_sec`). | Paid searches every 30 or 60 minutes: $927 of the $1,418 search spend in the audit, 0 notifications. |
| P4 send consent (finding) | After an approved card whose SENDS row names a channel and a picked send choice, the written watches send at that choice; a silent card writes none that sends. | The person said yes to sending and nothing ever reaches them (17 of the last 40 composes had fires and 0 deliveries). |

P3 and P4 are `test.failing` at the sync commit: the test passes while the property fails, and
turns red with "marked as failing but it passed" once a fix lands. Then change `test.failing` to
`test` in the same change as the fix.

## Coverage record

| Check | Code it drives (openmarket-internal, `packages/cli/src`) |
| --- | --- |
| P1 | `createSubjectResolver().parse` with `subjects` given (`givenByKey`, `subjectKey`, the split-by-default loop for a given name the answer left out, `planWatchLabel`), `planOfParse` (`_compose-plan-exec.ts`); the fake runner answers generated wires. |
| P2 | `parse` without names: `readDelivery`, `readCadence`, `readLookback`, `readReadingRule`, `readReading`, `readStep` and the step demotion (`demoteStep`, the producer walk), the output demotion (`planReference`, `readOutputWhen`, `rhythmRefusal`), `readUnplaced`, `readBuild`, `readChange` with the roster filter; `planOfParse`. |
| P3 | The card plane through `runCorpusCase` (decline): `parse`, then `_compose-approval.ts` leg planning (`catchAllCadences` over `watchReadEverySec`, `cadenceByWatchSubjectFrom`, `planSearchLegsForCard`), `_source-economy.ts` `catchAllCadenceSec`, `_search-leg.ts` `planSearchLegs` and `legCadenceOf`. The handler builds the same table in `watch-compose.ts` (`legCadences`) and `verifySearchAuthorization` holds it to the card's legs. |
| P4 | The whole approved flow through `runCorpusCase` with `sendChoicePick`: `argsWithApprovedConsent` and `withApprovedSendChoice` (`agent/runtime.ts`), the `watch_compose` handler's creates with `holdOnChannel: true` and `recordHold` (`watch-compose.ts`, and the output create in `_compose-plan-exec.ts`), `create.ts` `heldOn`, `runner/watch-engine/hold.ts` `holdWatch`; the oracle reads the card's SENDS row from `formatWatchCompose` (`_compose-card.ts`) and the markers with `heldWatches`. |
| Tier A | `parse` on a real model with the production prompt and the copied home's capabilities, then the P3 card plane on the answer's plan with research stubbed. |
| Tier B | The `watch_compose` handler with `dry_run: true`: research, the words step, feed and X probes (`probeFeedUrl`, `probeXHandle`, wrapped only to record their items), on a real model. |

Generators, by property: P1 one to six placeholder names (`person7`, `org3 Holdings`,
`@person12`, `org4.example.com`) respelled in case and spacing, grouped at random, with names
nobody gave, repeats, a number, empty watches and missing intents. P2 one to three watches, up to
three outputs (good rhythms, every 5 hours, the 30th, every 6 weeks, an unknown kind, over an
unknown watch), up to three steps (unknown watch, unknown producer, repeated id), up to two
readings (bad and crossing re-alert spacings), up to three unplaced rows (no why, a good market
handoff, a malformed build, an unknown verb), up to two changes (on and off the roster), a 20 s
delivery interval, a 0-day lookback. P3 one to three watches, read cadences from 60 s to two days on
the plan and per watch, and in a quarter of the cases a search block pace. P4 one to three watches,
one to three home channels, a plan delivery naming a channel, a cadence or silence, and a pick of
`each` or `daily`.

Typed subject references (`subject_refs`, PR on `daryl/compose-usefulness`) are covered outside the
properties: `test/subject-refs.test.ts` (each kind, each refusal, picks are the read's own names),
`test/data-owner.test.ts` (the reads that return the person's own data), `test/agent-request-binding.test.ts`
(binding on the chat lane, read only inside the turn's reach, never named on a refusal) and the live journey "own positions" in `test/evals/compose/journeys.test.ts`.
The usefulness corpus carries the referential asks and a subject-quality check (a clause is not a name).

Not covered: the parse prompt's judgement (layer 2 measures it, it is not a property), the run
after the first read (judging, delivery from the daemon, a hub's sends), readings' scouting, the
Watchlist line of P1 (the sync commit has no `readWatchlist` seam), and a `changes` row against a
real roster.

## Mutation checks at the sync commit

Each scratch change was applied to the product code, run, and dropped (`git diff` empty after).

| Property | Scratch change | Result |
| --- | --- | --- |
| P1 | The split-by-default loop skips every given name (`|| subject.length > 0`). | Fails, seed 758276814: `given name "@person33" is in 0 watches of the plan`. |
| P1 | A given name keeps the answer's spelling (`givenByKey.has(...) ? answered : null`). | Fails, seed 3986774968: `given name "Person2 Labs" respelled as "PERSON2 LABS"`. |
| P2 | An output with an unreadable rhythm is skipped without its unplaced row. | Fails, seed 1788896878: `output clause "write a c1 summary summary" is neither placed nor under unplaced`. |
| P2 | A read cadence under a minute is dropped without its unplaced row. | Fails, seed 3269014117: `read_every clause {"sec":30} is neither placed nor under unplaced`. |
| P3 | `catchAllCadenceSec` returns `Math.max(stated, COMPOSE_CATCH_ALL_CADENCE_SEC)` (a scratch fix). | All 500 pass (108 s): the property can hold. |
| P4 | `create.ts` never computes `heldOn` (a scratch fix: no hold). | All 500 pass (159 s): the property can hold, daily picks included. |

The logs and diffs are in
`~/Documents/dev-notes/om-watch-compose-usefulness/run-artifacts/harness/`.

## Findings at the sync commit

1. **P3, paid pace.** Seed 1461281381: one watch `person1`, the plan's delivery says
   `read_every_sec: 900` ("check every 15 minutes"), no search block. The card's web leg for
   `person1` runs every 900 s, 96 paid runs a day. `catchAllCadences` hands each watch's read
   cadence to `catchAllCadenceSec`, which keeps it (`Math.max(stated, SEARCH_CADENCE_MIN_SEC)`), and
   `cadenceByWatchSubjectFrom` makes it the leg's `cadence_sec`. The read cadence was for the
   watch's free sources; nothing in the plan wire can say a pace for the search. Live evidence:
   top-titles-on-steam at 1800 s ($365), cs2 ($359), selangor-kl-river-gauges at 3600 s ($203).
2. **P4, send consent.** Seed 3449939740: watches `org1`, `org2`, `org3`, no delivery said, home
   channels Telegram, Discord ops and Slack desk, the person picks `daily`. The card's SENDS row
   reads "one summary a day at 08:00 → the om chat and Telegram (your default) · quiet until you
   say all good". Every written watch has `notify.enabled=false`, and the head `org1 + org2 + org3`
   carries an `all_good` hold with `muted_by_hold` on Telegram. The handler's creates pass
   `holdOnChannel: true`, `create.ts` writes the block switched off on its landing, and
   `recordHold` stores the marker. The card does say "quiet until you say all good"; the operator
   decided (2026-12-08) that the send choice on the card is the consent, so this hold is the bug.
3. **Watchlist, fixed.** The watchlist ask built a watch on the list's title. PR #2963
   (`66af4c2c0e`) gives the parse a `readWatchlist` seam; the corpus case `watchlist-brr` hands it a
   stub list. P1 does not yet generate Watchlist lines.
4. Unrelated to this harness: `test/watch-compose-readings.test.ts` (3 tests) and
   `test/compose-site-key.test.ts` (2) already fail at the sync commit.

## Layer 2: the corpus and its scoring

Corpus: `~/Documents/dev-notes/om-watch-compose-usefulness/corpus/real-asks.json`, 33 real asks
from the watch files' `request` field, 20 marked `tier_b`. Each case names the watch it came from
(`evidence_watch`), its audit failure modes, and checks, each with the audit evidence in its own
words:

- `subjects.read`: groups of spellings; each group must match a subject or a reading of the plan
  (case, accents, hyphens and spaces folded; a contained phrase counts).
- `subjects.forbidden`: phrases no subject or reading may contain (a list's own name, a phrase that
  matched the wrong thing).
- `grouping.watches`: the number of subject watches the plan makes (readings are not counted).
- `placements`: words and the kinds that may place them (`reading`, `chart`, `watch`, `output`,
  `step`, `handoff`, `delivery`); the detail says `dropped` when only an unplaced row with no verb
  names them.
- `pace.max_runs_per_day`: every leg on the card runs no more often (1 for every case).
- `watchlist`: a stub list the resolver is handed as `readWatchlist`, so no case reads the live
  account.

Metric A is the share of cases passing every check, the median over the runs. Metric B is the
share of judged planned sources whose sample a blind judge marks mostly on topic (it sees the ask
and up to 10 item titles, never the source); the dead share is planned sources whose probe was not
live or returned no items. Sources with no recorded probe (hosted search, JSON endpoints, markets)
are reported as unsampled and left out of both. Spend is read from `llm_rounds` on the copied home
for rounds since the run started, by the lane each round was attributed to (the sealed parse,
research and words calls ride `compose` or `naming`, the blind judge `judge`), beside the sum of the
runner's own usage events. An OAuth lane's rounds are unpriced: the report
says how many.

Mode 9 of the audit (the same address in sibling watches) has no case: it appeared only across
separate asks, which one compose cannot see.

## A real bug, or a model or eval error?

- A property counterexample is deterministic. Replay it with `COMPOSE_PROPERTY_SEED`, read the
  input in the assertion's diff, and check it is a wire the parse contract allows. P1 and P2 count every refusal
  as a failure; if a change adds a deliberate typed refusal (`watch_compose_bad_wire`) for a shape
  the generator makes, teach the generator that shape with the reason in the commit, never loosen
  the assertion.
- In layer 2, a `BLOCKED` row (no lane, a timeout, a provider refusal) is an eval error: fix the
  seed or the lane and rerun. A check that fails in one run of two is model variance; one that
  fails in every run is the composer's.
- When a check fails, open the `.json` trace: `raw` is the model's answer, `plan` what the code made
  of it. If `raw` places the clause and `plan` lost it, it is a code bug: write a property or a
  tier-1 case for it. If `raw` already misreads the ask, it is the parse prompt.
- If a check is wrong for its ask, change the corpus only with the lead's review and a row in the
  decision log (`run-artifacts/decision-log.md`). Every earlier metric is then void. Never edit a
  check to make a run pass.

## Keeping it in step

Sync commit: openmarket-internal `b05fdc7785` (the merge base of `daryl/compose-usefulness` at its
review). The coverage record was confirmed at `b05fdc7785`: from `66af4c2c0e` to it only
`agent/runtime.ts` moved among the covered files, in its compaction code, none of P4's functions.
Layer 1 ran as recorded at the branch head `654a2c2b36`. The mutation checks above ran at
`8de512d2ad`, and the covered functions did not change between it and `66af4c2c0e` except the
parse's new Watchlist line.

When a change touches the coverage record, run layer 1, and tier A when the parse or the plan stage
moved. If a property's covered code changed shape (a function renamed, a seam moved), update the
test and the coverage record together. Move the sync commit forward only after confirming the
checks still describe the code at the new commit. The upkeep pass is
`maintain-formal-verification-skill`.
