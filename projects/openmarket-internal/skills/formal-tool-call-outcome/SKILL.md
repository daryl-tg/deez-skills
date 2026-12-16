---
name: formal-tool-call-outcome
description: "TLA+ check that every cut-off om agent tool call gets one honest outcome. Use after changing runtime.ts dispatch/stop/persist, the tool-call journal, the conversation lease or runDriver timeouts."
---

# Formal check: tool-call outcome

om's chat agent dispatches tool calls inside a turn. A turn can be stopped, the process can be
killed (kill -9), the laptop can sleep with the process paused, a `computer_act` step can time out,
and a second process (a restart, or another daemon or TUI on the same home) can take the
conversation lease. Each call should still end with exactly one honest stored outcome: `settled`,
`never_ran`, `may_have_run`, or `still_running` followed later by `finished_late` (or
`may_have_run`). This skill checks that with TLA+ and the TLC model checker, over every interleaving
of those events, and of journal writes that fail, up to the bounds below. A pass covers the model at those bounds. It says nothing
about code outside the coverage record.

One spec, `model/ToolCallOutcome.tla`. Boolean constants pick the variant: `TODAY = TRUE` is main at
the sync commit; `TODAY = FALSE` is the design in
`~/Documents/dev-notes/om-harness-t1-interrupted-calls/design.md`, with one flag per piece of it.

## Run

```sh
S=~/.claude/skills/formal-tool-call-outcome
$S/bin/run-formal                                   # every configuration, about five minutes
$S/bin/run-formal today_dead_owner_gets_row         # one configuration
SHOW_TRACE=1 $S/bin/run-formal today_dead_owner_gets_row   # print the counterexample
```

The first run downloads a pinned portable JRE (Eclipse Temurin 21.0.13.1, macOS arm64 or Linux x64)
and `tla2tools.jar` v1.7.4 into `~/.cache/formal-om/` and checks their sha256. It needs no system
Java. TLC runs with 4 workers (`FORMAL_WORKERS`) and `-Xmx3g`. Exit status is 0 only when every
configuration gives the result in `model/expected.tsv`.

## Does my change touch the verified code?

```sh
set -- packages/cli/src/agent/runtime.ts packages/cli/src/agent/storage.ts \
  packages/cli/src/agent/tool-call-outcome.ts packages/cli/src/agent/background-jobs.ts \
  packages/cli/src/runner/conversation-rekey.ts packages/cli/src/runner/computer/driver.ts \
  packages/cli/src/cmd/device-name.ts
git -C ~/github/openmarket-internal diff --stat 936c6f5a2..origin/main -- "$@"   # against today's variant
git -C ~/github/openmarket-internal diff --stat 49dac84e8..origin/main -- "$@"   # against the design variant, once it is on main
```

Only the functions in the coverage record matter. A diff elsewhere in those files does not.

## Properties

| Property | In plain words | Harm if broken |
| --- | --- | --- |
| `NoInterruptedWhileLive` | No call is stored as `may_have_run` while its handler (or its parked card) can still settle. | The model is told a call was cut off while it is still running; its real result arrives with nowhere honest to go. |
| `NeverSettledAndInterrupted` | No call is stored both as having a result (`settled`, `finished_late`) and as `may_have_run`. | The model reads two contradicting stories about one call. |
| `AtMostOneTerminal` | A call has at most one terminal outcome (`settled`, `never_ran`, `may_have_run`, or one late line). | The same outcome is told twice, or two outcomes disagree. |
| `NeverRanSaysNeverRan` | A call that never reached its handler is stored only as `never_ran`. | The model is told a call may have run when it provably did not, and checks or hedges for nothing. |
| `NoDroppedCall` | A turn that saved its transcript saved a row for every call the model made. | A call the model asked for vanishes from history. |
| `TimedOutInputSaysMayHaveRun` | A `computer_act` input step that timed out after sending commands is never stored as an ordinary result. | The model is told "try once more" after a click or type may have landed, and repeats it. |
| `DeadOwnerGetsRow` (liveness) | Every call that reached its handler in a process that then died eventually gets a stored row and a terminal outcome, unless a journal write for it had failed when the owner died (`lost`). | After a kill -9 the model never learns a write may have run, and runs it again. |
| `LateResultRecorded` (liveness) | A result that lands after the turn stopped waiting for it is eventually recorded, as `finished_late` or as the call's own row, unless only the owner's memory held it when the owner died or lost its turn's lease. | A real result is dropped; the model believes the call's outcome is unknown or never happened. |
| `DeadOwnerGetsRowDurably`, `LateResultRecordedDurably` (liveness) | The two above with no exception for a failed journal write. Expected violated: they state what a failed write costs. | None beyond the two above: these are the limit, not a guard. |

The liveness properties assume weak fairness on the system's own progress: the stop grace timer, the
turn's save and release, the wall clock passing a dead or paused holder's lease, the next
process starting and running its turn (load, persist, clean up), a paused owner waking, and the
owner's own later turns (strong fairness on `Load1`, which competes with the second process for the
lease). Nothing is assumed about handlers settling, stops, kills or a journal healing.

## Findings at the sync commit (`TODAY = TRUE`)

1. **kill -9 loses the call** (`DeadOwnerGetsRow`, `today_dead_owner_gets_row`). `runTurn` keeps
   every call in `stepToolCalls`/`stepToolResults` in memory and stores them only in `mergeStep` and
   `persistMessages`, on the clean path or in the turn's `finally`. Trace: `Stage` (the stream stages
   call 1), `Dispatch` (`dispatchOrYield` to `dispatchToolOrAbort`, handler running), `Stop`
   (`onAbort` resolves `cancelledDispatchResult`), `Settle` (the handler returns; `settledLate` only
   logs `tool_result_after_cancel`), `Kill1` (kill -9 before the `finally` runs),
   `WallClockPassesLease` (the 90 s lease lapses), `Start2`, `Load2` (the next process takes the
   lease and `loadTurnBaseline` reads a transcript with no trace of the call), then every later turn
   the same. The call never gets a row. The shorter path `Stage`, `Dispatch`, `Kill1` fails the same
   way. A lost lease (`leaseLost`) followed by an exit drops the turn the same way: the `finally`
   skips the save and logs `conversation_lease_lost`.
2. **The stop stand-in is stored while the handler runs** (`NoInterruptedWhileLive`,
   `today_no_interrupted_while_live`). `Dispatch`, `Stop` (`onAbort` resolves
   `cancelledDispatchResult` at once: "Its outcome is unknown"), `TurnEnds` (the `finally` stores it).
   The handler is still running.
3. **A late result is dropped** (`LateResultRecorded`, `today_late_result_recorded`). After
   `cancelledDispatchResult`, the handler's result reaches only `settledLate`, which logs and
   discards it. Nothing ever records it.
4. **An already-aborted call reads as maybe-ran** (`NeverRanSaysNeverRan`, `today_never_ran`). `Stage`,
   `Stop`, `AbortedDispatch` (`dispatchToolOrAbort`'s `signal.aborted` branch returns
   `cancelledDispatchResult` though the handler never started), `TurnEnds`.
5. **A staged call is dropped** (`NoDroppedCall`, `today_no_dropped_call`). `Stage`, then `TurnEnds`
   (a stream error or a consumer `return()` after staging): `mergeStep` keeps only `completed` calls,
   so the call is never stored. `test/agent-transcript-persistence.test.ts` ("a dangling tool call (no
   result yet) is never persisted") pins this today.
6. **A timed-out click says "try once more"** (`TimedOutInputSaysMayHaveRun`, `today_timed_out_input`).
   `runDriver` throws `stepTimedOut` ("Try once more; ...") whether or not `commandsSent` moved.

`today_never_settled_and_interrupted` and `today_at_most_one_terminal` pass: today never stores two
outcomes for one call, because it drops the second one.

## Findings against design.md as written

Two gaps in design.md, each with its fix as a flag. The `design_*` pass configurations include both
fixes; the two `design_as_written_*` configurations leave one out.

1. **A late line is told twice** (`AtMostOneTerminal`, `design_as_written_late_line_twice`, flag
   `LateDeletedWithPersist`). design.md deletes `late` journal rows after the next turn persists.
   `Stop`, `GraceElapses` (`still_running`, journal `pending`), `Settle` (late listener: journal
   `late_result`), `TurnEnds`, `TurnReleases`, `Load2` (the late line rides the next turn's context),
   `Persist2` (stored), `Restart2` (the process dies before deleting the journal row), `Load2`,
   `Persist2`: `finished late` stored twice. Fix: delete the late rows in the same transaction as the
   turn's persist, or skip a late row whose line is already in the transcript.
2. **A pending call of a dead owner gets a line but no row** (`DeadOwnerGetsRow`,
   `design_as_written_pending_without_row`, flag `UnstoredLateBecomesRow`). design.md turns a dead
   owner's `pending` row into `late`/`no_result` and the recovery appends only `running`/`settled`
   calls. `Dispatch`, `Stop`, `GraceElapses` (journal `pending`), `Kill1` before `TurnEnds` stores the
   `still_running` row, `Load2`: the call gets a late `may_have_run` line and never a tool row. The
   same happens to a lease-lost turn whose late result is delivered before its owner exits. Fix: a
   `pending` or `late` journal row whose call is not in the transcript is appended as the call's row
   (`may_have_run`, or the result), never as a context line.

## Journal write failure

`JournalBreaks` makes every per-call journal write (`openToolCall`, `markToolCall`) fail until
`JournalHeals`, at most `MaxJournalBreaks` times (0 in every configuration not named
`design_journal_*`, so those are unchanged). `want` is what the journal would hold had every write
landed; `held` is a late result kept only in the owner's memory; `lost` records, at the owner's
death, each call whose journal was behind its memory. The owner keeps taking turns (`Load1`,
`Persist1`, `Abandon1`), which is the only place an in-memory late result can reach the model.

What a failed write can cost, checked:

- **Every safety property holds** (`design_journal_fails_safety`: all six invariants, about 1.2
  million states). A failed write never makes a live call read as cut off, never makes two outcomes,
  never drops a call from a saved turn.
- **The liveness properties hold while the owner lives** (`design_journal_fails_dead_owner_gets_row`,
  `design_journal_fails_late_result_recorded`): a late result whose journal mark failed is delivered
  by the owner's next turn, once.
- **Durability is lost when the owner dies or loses its lease before delivering.** Two expected
  violations state the limit.
  `design_journal_fails_dead_owner_row_durably`: `Stage`, `JournalBreaks`, `Dispatch` (the open
  fails), `JournalHeals`, `Kill1` before the turn saved, `Load2`: no journal row and no transcript
  row, so the call never gets one. `design_journal_fails_late_result_durably`: the open lands,
  `Stop`, `JournalBreaks`, `GraceElapses` (the `pending` mark fails), `TurnEnds`, `Settle` (the late
  mark fails, the result is `held`), `Kill1`: the result was only in memory.

Before the fix at `49dac84e8`, `TurnToolCallJournal.entry(...).stillRunning()` and
`unsettledOutcome` answered from the store write (`MemoryDecidesStillRunning = FALSE`), and a late
result whose mark failed was dropped. Two configurations reproduce that defect:

| Configuration | Trace | Property |
| --- | --- | --- |
| `design_journal_decides_still_running` | `JournalBreaks`, `Stage`, `Dispatch` (the open fails), `Stop`, `GraceElapses` (the call reads `may_have_run`), `TurnEnds` stores it while the handler runs | `NoInterruptedWhileLive` |
| `design_journal_decides_late_result` | `JournalBreaks`, `Stage`, `Dispatch`, `Stop`, `GraceElapses`, `Settle` (the result goes nowhere), `TurnEnds`, `TurnReleases`, then the owner's turns `Load1`, `Persist1` forever with nothing to deliver | `LateResultRecorded` |

## Mutation checks

Each guard of the design, removed one at a time, is caught by the property that guards it.

| Configuration | The broken guard | Property that catches it |
| --- | --- | --- |
| `design_gone_by_lease_only` | owner judged gone by its lease lapsing on the wall clock, no `processAlive(owner_pid)` check. Trace: `Dispatch`, `Sleep`, `WallClockPassesLease`, `Start2`, `Load2` sweeps the paused owner's live call | `NoInterruptedWhileLive` |
| `design_gone_by_lease_only_no_sleep` (passes) | the same, with no sleep: only a dead owner's lease lapses, so the bug needs a sleep or a stall | `NoInterruptedWhileLive` |
| `design_recovery_without_transcript_check` | recovery appends a call already in the transcript (crash between `persistMessages` and the journal delete) | `AtMostOneTerminal` |
| `design_without_late_listener` | no listener after `still_running`; the journal row stays `pending` | `LateResultRecorded` |
| `design_sweeps_background_calls` | yielded and parked calls journaled like inline ones, so recovery sweeps a parked card that can still be approved and run | `NoInterruptedWhileLive` |
| `design_without_stop_grace` | stop stores `may_have_run` at once (today's stand-in) while the late listener stays | `NeverSettledAndInterrupted` |
| `design_without_recovery` | no recovery pass on the next load | `DeadOwnerGetsRow` |
| `design_aborted_without_never_ran` | the already-aborted branch keeps `cancelledDispatchResult` | `NeverRanSaysNeverRan` |
| `design_merge_step_drops_staged` | `mergeStep` keeps its `completed` filter | `NoDroppedCall` |
| `design_without_input_branch` | `runDriver`'s catch keeps `stepTimedOut` for an input verb that sent commands | `TimedOutInputSaysMayHaveRun` |
| `design_journal_decides_still_running` | still running decided by the journal write, not memory | `NoInterruptedWhileLive` |
| `design_journal_decides_late_result` | a late result whose journal mark failed is not kept in memory | `LateResultRecorded` |

## Model to code (today, at the sync commit)

Paths under `packages/cli/src`.

| Model | Code |
| --- | --- |
| `Stage` | a tool call from the model stream pushed onto `stepToolCalls` in `runTurn` (`agent/runtime.ts`) |
| `Dispatch` | `dispatchOrYield` then `dispatchToolOrAbort` then `dispatchTool`. `PoolCalls`: `enqueuePooledDispatch` for parallel-safe calls; any other call waits for the pool. `YieldCalls`: the `BackgroundJobs.runWithYield` branch (`agent/background-jobs.ts`), an `agent_jobs` row. `CardCalls`: an approval card that parks (`settledCard.outcome === "parked"`, `cardParked`) |
| `AbortedDispatch` | `dispatchToolOrAbort`'s `signal.aborted` branch |
| `Settle` (awaited) | the `dispatchTool` promise resolves or rejects before abort and passes through |
| `Settle` (late) | after `onAbort`: `settledLate` logs `tool_result_after_cancel`; a rejection is swallowed |
| `Settle` `timeout_sent` | `runDriver` (`runner/computer/driver.ts`): the deadline wins after `commandsSent` moved; throws `stepTimedOut` |
| `Stop` | the turn's `AbortSignal` fires; `onAbort` resolves `cancelledDispatchResult` |
| `TurnEnds` | the clean path's `mergeStep` and `persistMessages`, or the `finally` (`drainPoolForPersist`, `mergeStep`, `persistMessages`). Lease lost: the `finally` skips the save |
| `TurnRow` | `mergeStep`'s `completed` filter and the tool rows it pushes |
| `TurnReleases` | `releaseLock` in `turn()`'s `finally` (`SqliteAgentConversationStore.releaseLock`, `agent/storage.ts`) |
| `Renew1` | the renew timer: `renewLock` every `CONVERSATION_LOCK_RENEW_MS` (30 s) |
| `WallClockPassesLease` | `acquireLock` treats a lease with `expires_at <= Date.now()` as free; `CONVERSATION_LOCK_LEASE_MS` 90 s |
| `Sleep`, `Wake` | laptop sleep or an event-loop stall: the process is alive but takes no steps |
| `Kill1` | kill -9 or a normal exit of the owner process |
| `Start2`, `Restart2` | a second daemon or TUI on the same home, or the owner restarted; a restart drops that process's in-memory turn |
| `Load2` | the next `turn()` on the conversation: `acquireLock`, then `runTurn`'s `loadTurnBaseline`. Today it reads only the transcript |
| `Persist2`, `Cleanup2` | that turn's `persistMessages` and `releaseLock` |
| `Load1`, `Persist1`, `Abandon1` | the owner's own later turns on the conversation: `acquireLock`, recovery, the persist, or a turn that lost its lease and skipped the save |
| `JournalBreaks`, `JournalHeals` | the store's journal writes start or stop throwing (disk full, a locked database) |
| `lateLanded` | an observer only: a result that arrived after the turn stopped waiting |

## Design coverage (landed on `daryl/interrupted-tool-call-outcome-finish`)

Paths under `packages/cli/src`. Every flag below is `TRUE` in the `design_*` pass configurations,
and the landed code has each piece, both amendments included.

| Model | Code |
| --- | --- |
| `journal`, `Journaled` | `agent_tool_call_journal`, keyed by surface, user, turn and call id, through `SqliteAgentConversationStore` / `MemoryAgentConversationStore` (`openToolCall`, `markToolCall`, `loadToolCallJournal`, `closeToolCallsWith`, `appendRecoveredToolCalls`, `agent/storage.ts`). `TurnToolCallJournal.entry(...).opened()` (`agent/tool-call-outcome.ts`) runs in `dispatchToolOrAbort` immediately before `dispatchTool` |
| `JournalSettled`, `JournalLate` | the entry's `settled(result)`: `settled` with the result, or `null` for no result; `late` when the row was `pending` |
| `StopGrace`, `GraceElapses` | `awaitDispatchOrStop`, `settledWithin(running, STOP_SETTLE_GRACE_MS)` (1 s) and `stoppedDispatchOutcome` (`agent/runtime.ts`): a result in the grace is `settled`; a rejection, or an error result after the abort that is not a schema rejection (`answerAfterStop`), is `may_have_run`; a live handler is `still_running` and its row `pending` |
| `LateListener` | the `running.then` handlers in `awaitDispatchOrStop` stay attached after the stop and mark the row `late` |
| `AbortedSaysNeverRan` | `dispatchToolOrAbort` returns `outcomeResult({ kind: "never_ran" })` on an already-aborted signal |
| `MergeStepKeepsStaged` | `mergeStep` pushes `outcomeResult(callJournal.unsettledOutcome(id))` for every staged call with no result: `never_ran` when the call was never journaled |
| `RecoverOnLoad`, `SweptRows`, `SweptJournal` | `recoverInterruptedToolCalls` / `recoverToolCallJournal`, the first read of `runTurn` under the lane lease. When the journal or the owner's memory holds a row, `recoverToolCallJournal` reads the transcript through `loadTurnBaseline` itself; `planToolCallRecovery` builds the crashed turns and the rows to close, appended and cleared in one transaction (`appendRecoveredToolCalls`; a moved baseline drops the transcript cache and falls back to a full rewrite). `runTurn`'s own `loadTurnBaseline` call then reads the appended rows |
| `OwnerGoneNeedsPid` | `ownerIsGone`: `owner.boot !== here.boot && !processAlive(owner.pid)` (`bootId` in `cmd/device-name.ts`, `processAlive` in `runner/computer/profile-holders.ts`) |
| `RecoveryChecksTranscript` | `storedToolRows(transcript)` by turn id and call id: a call already stored only closes its journal row |
| `SweepSkipsBackground` | `dispatchOrYield` hands the journal entry only to the inline `dispatchToolOrAbort` branch; the `runWithYield` job branch and a parked card are never journaled |
| `carried`, `Persist2` | `lateOutcomeLine` fences a late result as tool output on the newest user row's turn context, after `buildTurnContext`'s line |
| `LateDeletedWithPersist` | `TurnToolCallJournal.persist` closes a delivered late row inside the transcript write (`closeToolCallsWith`), and only when the turn's stored user row carries the line in `sent` |
| `UnstoredLateBecomesRow` | `planToolCallRecovery`: a gone owner's row whose call is not stored, `pending` or `late` included, becomes the crashed turn's row; a stored `pending` row of a gone owner becomes one `may_have_run` late line |
| `JournalBreaks`, `want`, `MemoryDecidesStillRunning` | `journalSafely` around `openToolCall` and `markToolCall`: a throw is logged `tool_call_journal_failed` and the call goes on. `stillRunning()` and `unsettledOutcome` answer from the turn's in-memory `TrackedCall` state, never from whether the store write landed |
| `held`, `Load1`, `Persist1` | `UnjournaledLateResults` (`agent/tool-call-outcome.ts`), one per `AgentRuntime`: the entry's `settled` keeps a late result whose `late` mark did not land; `recoverToolCallJournal` lays it `over` the journal rows of its lane, so it replaces a stale `running` or `pending` row; `TurnToolCallJournal.persist` closes its key with the transcript write and `forget`s it |
| `InputTimeoutMayHaveRun` | `runDriver`'s catch: an `INPUT_VERBS` step whose connection changed or whose `commandsSent` moved throws `inputMayHaveLanded` (`MAY_HAVE_RUN_TEXT`, same code, no "try once more") |
| outcome names | `ToolCallOutcome`, `outcomeResult`, `NEVER_RAN_TEXT`, `STILL_RUNNING_TEXT`, `MAY_HAVE_RUN_TEXT` in `agent/tool-call-outcome.ts` |

A failed journal write is modeled (see "Journal write failure"): it never changes the call's
result, the call reads `still_running` from memory, and only durability across the owner's death or
a lost lease is lost. The native package lane (`runNativePackageAction`, `runNativePackageBatch`) is a
composer command with no model turn and no stored tool row; it keeps the `never_ran` and
`may_have_run` texts with no journal.

## Bounds and assumptions

- Three calls in one turn of the owner: calls 1 and 2 share the parallel pool, call 2 is a
  `computer_act` input step, call 3 is a parked approval card (or, in
  `design_no_interrupted_while_live_yield`, a yielded background job). `today_dead_owner_gets_row`
  uses one plain call and no sleep, so its trace stays short. Widest run without a journal break:
  about 160 thousand states, ten seconds; with one: about 1.2 million states, under 90 seconds.
- One sleep of the owner, one second process with one restart, at most one journal break (it can
  heal). The owner takes any number of later turns, which deliver its own journal's late rows and
  its in-memory late results; only the second process recovers a dead owner's calls.
- Clocks are abstract. The wall clock passes a lease only when its holder is paused or dead, because
  a live holder renews every 30 s against a 90 s lease. The stop grace is a monotonic timer, so it
  fires only while the owner runs, never across a sleep.
- Journal open and the handler start are one step (design.md opens the row immediately before
  `dispatchTool`). A kill between them would be told `may_have_run` for a call that never ran, which
  is conservative.
- A rejected handler before a stop is stored as its error result (`settled`); the journal records it
  as `no_result`, so recovery tells it `may_have_run`.
- A yielded job dies with its process; a parked card can be approved and run by any daemon after the
  turn's process is gone. What `agent_jobs` (`sweepOrphans`) and the approvals ledger do with them is
  not covered here; `formal-mcp-consent` covers the approvals side.
- Not covered: `repairPairing` (`agent/history/pairing.ts`) on read, the prompt-cache ledger, the
  exact model-facing texts, a model stream stall (no step at all in the model), and two owners
  dispatching at once (the lease admits one turn at a time).
- Observation, not a property: an owner that lost the lease mid-turn and stays alive keeps its
  unsaved calls in the journal until it exits; only then does the next load recover them. No
  property asks for a row sooner.

## Reading a result

- A `pass` configuration that is violated is a bug in the change or a modeling error. Run it with
  `SHOW_TRACE=1` and map each step to the tables above. If the code can take the same steps, it is a
  bug: report the trace in the code's words. Never weaken a property or loosen the model to make it
  pass.
- A modeling error is a trace step with no code behind it, or one the code forbids. Fix the model,
  then rerun the mutation configurations, which must stay violated.
- A `today_*` configuration that now passes means main changed. Confirm the guard in the code, then
  move the sync commit and rework the `today_*` rows to describe the new main.
- A mutation configuration that passes means the property stopped detecting the guard. Treat it as a
  broken check, not a good result.
- Liveness counterexamples end with "Back to state N": the steps from there repeat forever without
  the promised row or late line.

## Update the verification

When the design lands, map every design flag to its code in the design coverage table. If the code
leaves a piece out (for example an amendment), set that flag to `FALSE` in the `design_*`
configurations and in `expected.tsv` expect the matching violation as a finding. When the landed code
is main, make it the `TODAY = TRUE` variant. When a protocol changes on purpose, change the model,
the configurations, `model/expected.tsv` and the tables above in the same change. Keep the model free
of comments; this file explains it. Move the sync commit forward only after rerunning `run-formal`
and confirming the model describes the code at the new commit.

## Coverage record

| Repository | Sync commit | Files and functions |
| --- | --- | --- |
| openmarket-internal | `936c6f5a2` (origin/main, 2026-12-14), today's code only | `agent/runtime.ts`: `dispatchToolOrAbort`, `cancelledDispatchResult`, `dispatchOrYield`, `runTurn` (`mergeStep`, `persistMessages`, `enqueuePooledDispatch`, `drainPoolForPersist`, `cardParked`, the clean-path save and the `finally`, `leaseLost`), `turn()` (`acquireLock`, renew timer, `releaseLock`), `CONVERSATION_LOCK_LEASE_MS`, `CONVERSATION_LOCK_RENEW_MS`. `agent/storage.ts`: `SqliteAgentConversationStore.acquireLock`, `renewLock`, `releaseLock`. `agent/background-jobs.ts`: `BackgroundJobs.runWithYield` (the yield boundary only). `runner/computer/driver.ts`: `runDriver`, `stepTimedOut`, `commandsSent`. `cmd/device-name.ts`: `bootId` |
| openmarket-internal | `49dac84e8` (branch `daryl/interrupted-tool-call-outcome-finish` on `13616c610`), the design variant | `agent/tool-call-outcome.ts`: `answerAfterStop`, `ownerIsGone`, `storedToolRows`, `planToolCallRecovery`, `lateOutcomeLine`, `journalSafely`, `UnjournaledLateResults` (`keep`, `over`, `forget`), `TurnToolCallJournal` (`mark`, `entry`, `unsettledOutcome`, `deliver`, `persist`). `agent/runtime.ts`: `dispatchToolOrAbort`, `awaitDispatchOrStop`, `stoppedDispatchOutcome`, `settledWithin`, `dispatchOrYield`, `recoverInterruptedToolCalls`, `recoverToolCallJournal`, `runTurn` (`journalEntry`, `mergeStep`, `persistMessages`, `saveTranscript`). `agent/storage.ts`: the journal methods above on both stores, `resetConversation`, `clearMessagesPreservingTrust`. `runner/conversation-rekey.ts`: `rekeyLaneInto`. `runner/computer/driver.ts`: `runDriver`, `inputMayHaveLanded`, `connectionOf`, `commandsSent` |
