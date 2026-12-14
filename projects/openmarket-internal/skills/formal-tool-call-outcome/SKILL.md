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
of those events up to the bounds below. A pass covers the model at those bounds. It says nothing
about code outside the coverage record.

One spec, `model/ToolCallOutcome.tla`. Boolean constants pick the variant: `TODAY = TRUE` is main at
the sync commit; `TODAY = FALSE` is the design in
`~/Documents/dev-notes/om-harness-t1-interrupted-calls/design.md`, with one flag per piece of it.

## Run

```sh
S=~/.claude/skills/formal-tool-call-outcome
$S/bin/run-formal                                   # every configuration, about two minutes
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
git -C ~/github/openmarket-internal diff --stat 5f246e1fe..origin/main -- "$@"   # against the design variant, once it is on main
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
| `DeadOwnerGetsRow` (liveness) | Every call that reached its handler in a process that then died eventually gets a stored row and a terminal outcome. | After a kill -9 the model never learns a write may have run, and runs it again. |
| `LateResultRecorded` (liveness) | A result that lands after the turn stopped waiting for it is eventually recorded, as `finished_late` or as the call's own row. | A real result is dropped; the model believes the call's outcome is unknown or never happened. |

The liveness properties assume weak fairness on the system's own progress: the stop grace timer, the
turn's save and release, the wall clock passing a dead or paused holder's lease, and the next
process starting and running its turn (load, persist, clean up). Nothing is assumed about handlers
settling, stops, sleeps or kills.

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
| `lateLanded` | an observer only: a result that arrived after the turn stopped waiting |

## Design coverage (landed on `daryl/interrupted-tool-call-outcome`)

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
| `RecoverOnLoad`, `SweptRows`, `SweptJournal` | `recoverInterruptedToolCalls` / `recoverToolCallJournal` in `runTurn`, under the lane lease, before `loadTurnBaseline`; `planToolCallRecovery` builds the crashed turns and the rows to close, appended and cleared in one transaction (`appendRecoveredToolCalls`; a moved baseline falls back to a full rewrite) |
| `OwnerGoneNeedsPid` | `ownerIsGone`: `owner.boot !== here.boot && !processAlive(owner.pid)` (`bootId` in `cmd/device-name.ts`, `processAlive` in `runner/computer/profile-holders.ts`) |
| `RecoveryChecksTranscript` | `storedToolRows(transcript)` by turn id and call id: a call already stored only closes its journal row |
| `SweepSkipsBackground` | `dispatchOrYield` hands the journal entry only to the inline `dispatchToolOrAbort` branch; the `runWithYield` job branch and a parked card are never journaled |
| `carried`, `Persist2` | `lateOutcomeLine` fences a late result as tool output on the newest user row's turn context, after `buildTurnContext`'s line |
| `LateDeletedWithPersist` | `TurnToolCallJournal.persist` closes a delivered late row inside the transcript write (`closeToolCallsWith`), and only when the turn's stored user row carries the line in `sent` |
| `UnstoredLateBecomesRow` | `planToolCallRecovery`: a gone owner's row whose call is not stored, `pending` or `late` included, becomes the crashed turn's row; a stored `pending` row of a gone owner becomes one `may_have_run` late line |
| `InputTimeoutMayHaveRun` | `runDriver`'s catch: an `INPUT_VERBS` step whose connection changed or whose `commandsSent` moved throws `inputMayHaveLanded` (`MAY_HAVE_RUN_TEXT`, same code, no "try once more") |
| outcome names | `ToolCallOutcome`, `outcomeResult`, `NEVER_RAN_TEXT`, `STILL_RUNNING_TEXT`, `MAY_HAVE_RUN_TEXT` in `agent/tool-call-outcome.ts` |

Two things the landed code adds beyond the model, neither able to weaken a property: a journal
write that fails is logged `tool_call_journal_failed` and never changes the call's result, and a
call whose journal row could not be written is told `may_have_run` rather than `still_running`
after the grace. The native package lane (`runNativePackageAction`, `runNativePackageBatch`) is a
composer command with no model turn and no stored tool row; it keeps the `never_ran` and
`may_have_run` texts with no journal.

## Bounds and assumptions

- Three calls in one turn of the owner: calls 1 and 2 share the parallel pool, call 2 is a
  `computer_act` input step, call 3 is a parked approval card (or, in
  `design_no_interrupted_while_live_yield`, a yielded background job). `today_dead_owner_gets_row`
  uses one plain call and no sleep, so its trace stays short. Widest run: about 87 thousand states;
  each configuration takes under ten seconds.
- One sleep of the owner, one second process with one restart. The second process stands for every
  later turn on the conversation; the owner runs only its one turn, so a late line delivered by the
  owner's own next turn is not modeled (design.md delivers it the same way, any owner).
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
| openmarket-internal | `5f246e1fe` (branch `daryl/interrupted-tool-call-outcome` on `97744ed86`), the design variant | `agent/tool-call-outcome.ts`: `answerAfterStop`, `ownerIsGone`, `storedToolRows`, `planToolCallRecovery`, `lateOutcomeLine`, `TurnToolCallJournal` (`entry`, `unsettledOutcome`, `deliver`, `persist`). `agent/runtime.ts`: `dispatchToolOrAbort`, `awaitDispatchOrStop`, `stoppedDispatchOutcome`, `settledWithin`, `dispatchOrYield`, `recoverInterruptedToolCalls`, `recoverToolCallJournal`, `runTurn` (`journalEntry`, `mergeStep`, `persistMessages`, `saveTranscript`). `agent/storage.ts`: the journal methods above on both stores, `resetConversation`, `clearMessagesPreservingTrust`. `runner/conversation-rekey.ts`: `rekeyLaneInto`. `runner/computer/driver.ts`: `runDriver`, `inputMayHaveLanded`, `connectionOf`, `commandsSent` |
