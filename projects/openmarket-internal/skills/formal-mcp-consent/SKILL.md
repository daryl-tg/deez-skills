---
name: formal-mcp-consent
description: "Model-check om's MCP consent protocols with TLA+: the carded assistant path (change, owner card, executor) and the MCP capital arm window. Use after a change to assistant-carded-call, the approvals ledger or executor, assistant links, the capital gate or capital arms."
---

# Formal check: MCP consent

Two protocols decide what an MCP caller can make om do. A hosted or daemon assistant's `change`
opens an owner card, and the approval executor runs the call after a yes. A local MCP session's
capital call spends a window that `om mcp arm` minted for that session. This skill checks both with
TLA+ and the TLC model checker over every interleaving of calls, answers, blocks, watch drift,
daemon restarts and main-thread stalls, up to the bounds below. A pass covers the model at those
bounds. It says nothing about code outside the coverage record.

## Run

```sh
S=~/.claude/skills/formal-mcp-consent
$S/bin/run-formal                         # every configuration, under a minute
$S/bin/run-formal handback_restart        # one configuration
SHOW_TRACE=1 $S/bin/run-formal handback_restart   # print the counterexample
```

The first run downloads a pinned portable JRE (Eclipse Temurin 21.0.13.1, macOS arm64 or Linux x64)
and `tla2tools.jar` v1.7.4 into `~/.cache/formal-om/` and checks their sha256. It needs no system
Java. Exit status is 0 only when every configuration gives the result in `model/expected.tsv`.

## Does my change touch the verified code?

```sh
git -C ~/github/openmarket-internal diff --stat bc125f3331..origin/main -- packages/cli/src/runner/http/assistant-carded-call.ts packages/cli/src/runner/approvals/model.ts packages/cli/src/runner/approvals/ledger.ts packages/cli/src/runner/approvals/schema.ts packages/cli/src/runner/approvals/executor.ts packages/cli/src/agent/approval-host.ts packages/cli/src/runner/http/assistant-consent.ts packages/cli/src/cmd/assistants.ts packages/cli/src/runner/capital-arm.ts packages/cli/src/mcp/capital-gate.ts packages/cli/src/mcp/server-core.ts
```

Only the functions in the coverage record matter. A diff elsewhere in those files does not.

## Carded assistant path (`model/CardedCall.tla`)

Promises the code keeps (must pass):

| Property | In plain words | Harm if broken |
| --- | --- | --- |
| `NoRunWithoutYes` | A card's call runs only after the owner said yes to it. | An assistant changes the home with no consent. |
| `AtMostOnceRun` | One card runs its call at most once, across restarts and lapsed leases. | One yes runs a change twice. |
| `AskerIsolation` | An assistant is handed back only results of its own cards. | One assistant reads another's result. |
| `CapHolds` | An assistant holds at most `Cap` open cards (pending, approved, executing). | An assistant floods the owner with cards. |
| `OnePendingPerShape` | One pending card per assistant and call shape. | The owner answers the same ask twice. |
| `NoDriftedRun` | A call whose watches changed after the card does not run. | A yes given to one watch runs against another. |

Properties the code does not keep (findings, expected to be violated today):

| Property | In plain words | Harm |
| --- | --- | --- |
| `HandBackOnce` | A result is handed back once. | After a daemon restart inside the 15-minute window, the same result is handed back again. Low: the assistant reads it twice. |
| `BlockStopsApproved` | Once an assistant is blocked, none of its cards runs. | A card approved before `om assistants block` still runs after it. |
| `RanIsReported` | A call that ran ends `done`, so the assistant gets its result. | The call ran but the row reads `interrupted`; the next identical call opens a new card, and a second yes runs it again. |

Each finding has a configuration where the same property passes: `handback_no_restart`,
`block_link_checked` (dispatch refuses a blocked assistant, a fix the code does not have) and
`reported_no_lapse`.

### Findings at the sync commit

1. Hand-back marks live in memory. `askOwner` hands a `done` row's result back when it settled less
   than `RESULT_REPLAY_MS` ago and `handedResults` (a module-level `ExpiringKeys`) lacks
   `linkId + approvalId`. A restart empties it, so the next identical call is handed the result again.
   Configuration `handback_restart`.
2. A block does not reach open cards. `blockAssistant` answers only the connection ask
   (`pendingApprovalOf` on `link.approvalId`) and sets the link `declined`.
   `assistantCallRefusalAtDispatch` never reads the link, so an approved card of a blocked assistant
   is claimed and runs, and its pending cards stay answerable. Configuration `block_keeps_approved`.
3. A lapsed lease loses a result. `expireDue` moves an `executing` row past `claim_until` to
   `interrupted` (`lapse`), and `settle` accepts only `executing` (or an interrupted `chain_arm`), so
   `settleExecution` of a handler that finished is refused and only logged. Two ways in:
   - A main-thread stall longer than the lease remainder (`APPROVAL_EXECUTION_LEASE_MS` 10 minutes,
     renewed every 3 minutes 20 seconds) while the handler runs. Configuration `reported_stall`.
   - A crash after the handler's effect and before the settle. This one is inherent to at-least-once
     work; the model shows it so a fix for the stall is not mistaken for a fix for this.
     Configuration `reported_restart`.

### Mutation checks

| Configuration | The broken guard | Property that catches it |
| --- | --- | --- |
| `yes_before_run_claim_any_state` | `claim` without `approval.state === "approved"` | `NoRunWithoutYes` |
| `once_run_lapse_to_approved` | `lapse` returning the row to `approved` instead of `interrupted` | `AtMostOnceRun` |
| `asker_isolation_without_asker_key` | `askOwner`'s lookup without `askerShapeKey`'s asker and the `asker` filter | `AskerIsolation` |
| `cap_count_split` | an `await` between `openCardsOf` and `approvals.open` in `askOwner` | `CapHolds` |
| `one_pending_split_without_index` | the same `await` and no `approvals_pending_shape_idx` | `OnePendingPerShape` |
| `no_drifted_run_without_recheck` | no `assistantCallRefusalAtDispatch` (or no door re-check) | `NoDriftedRun` |

`one_pending_split_with_index` passes: the partial unique index alone holds one pending card per
shape even with the `await`.

### Model to code

| Model | Code |
| --- | --- |
| `Call` | `askOwner` (`runner/http/assistant-carded-call.ts`): `ownerCalls` for the newest row, `askStateAt`, the replay branches, `openCardsOf`, `approvals.open` |
| `Lookup`, `LookupByAsker` | `askerShapeKey(call.shapeKey, link.id)` and the `asker` filter of `ownerCalls` |
| `CapAtomic`, `Commit` | `askOwner` is synchronous from `ownerCalls` to `open`; `Commit` exists only in the split mutation |
| `PendingIndex` | `approvals_pending_shape_idx`, unique on `(kind, conversation, shape_key)` where `state = 'pending'`; `open` returns the existing row |
| `HandBack`, `handed` | `handedResults.has/add`, keyed `linkId\napprovalId`, process memory |
| `fresh`, `Age` | `settledWithin(row, at, RESULT_REPLAY_MS)` for `done`, `APPROVAL_TTL_MS.tool_call` for `declined` |
| `Answer`, `Expire` | `transition` `answer` and `expire` (`runner/approvals/model.ts`) through `ApprovalLedger.answer` and `expireDue` |
| `Block`, `link` | `blockAssistant` (`cmd/assistants.ts`); `assistantConsent` refuses a `declined` link at call time |
| `Drift`, `RecheckAtDispatch` | a watch named by the args changes; `genericRefusalAtDispatch` (`sameWatches`, `sameRows`) or the narrow door's handler refuses with `failed` |
| `DispatchChecksLink` | not in the code; the fix configuration only |
| `Claim`, `ClaimNeedsApproved` | `claimExecution` from `runPass` (`runner/approvals/executor.ts`); `transition` `claim` requires `approved` |
| `Dispatch`, `Settle` | `runClaimed`: `execute` (`agent/approval-host.ts`) then `settleExecution`, which requires `executing` and the claim owner |
| `Lapse`, `LapseToInterrupted` | `expireDue` `lapse` when `claim_until <= at`; a renew past the lease is refused and aborts the dispatch |
| `Restart`, `epoch` | a new daemon process: memory marks reset, the dead process's claim can only lapse |

## Capital arm window (`model/CapitalArm.tla`)

Promises the code keeps (must pass):

| Property | In plain words | Harm if broken |
| --- | --- | --- |
| `WithinBudget` | An arm is never spent past its `--calls`. | A one-call consent places two orders. |
| `NoForeignSpend` | A call spends only an arm bound to its own session. | An arm for one agent's server lets another agent trade. |
| `YoloNeverSpends` | A session under an auto-approve harness never spends an arm, even one a human minted for it. | An unattended agent trades on a window. |
| `RemoteNeverSpends` | An HTTP or off-box session never spends an arm. | A remote caller trades. |

Finding: `EverySpendRuns` (a spent call reaches its handler) is violated by `arm_spend_lost`. The
spend in `session.gate` comes before `enforceMcpApproval` and `bindUpstreamCredential`, so a refusal
there uses up the arm and runs nothing. In core no capital verb carries an MCP approval card
(`CORE_APPROVAL_CARDED` is paper verbs only), so today this is a credential bind failure or a
plug-in card on a capital verb. `arm_spend_runs_without_approval_gate` passes.

| Configuration | The broken guard | Property that catches it |
| --- | --- | --- |
| `arm_budget_gate_split` | an `await` between `liveArmForSession` and the `UPDATE` (the SQL has no `used_calls < max_calls` guard) | `WithinBudget` |
| `arm_own_session_without_filter` | `liveArmForSession` without `session_pid` and `session_started` | `NoForeignSpend` |
| `arm_yolo_without_door` | `demandCapitalArmed` without the `safety.yolo.flagged` door | `YoloNeverSpends` |

| Model | Code |
| --- | --- |
| `Arm` | `armCapital` from `om mcp arm` (`cmd/mcp.ts`, `runner/capital-arm.ts`); a human terminal may target a yolo session's pid |
| `Disarm`, `Expire` | `revokeCapitalArms`; `expires_at > now` in `LIVE_ARM` |
| `Gate`, `SyncGate` | `session.gate` (`mcp/server-core.ts`) to `demandCapitalArmed` to `consumeCapitalArm`, synchronous with no `await` |
| `DoorsPass` | Door 1 `safety.loopback`, Door 2 `safety.yolo.flagged`, Door 3 `safety.armSession` (HTTP has none) |
| `Spendable`, `Newest` | `liveArmForSession`: `LIVE_ARM` and the session pair, `ORDER BY created_at DESC` |
| `Run`, `ApprovalAfterGate` | `enforceMcpApproval`, `bindUpstreamCredential`, then the handler |

## Bounds and assumptions

Carded: one or two assistants, one or two call shapes, up to 3 cards, `Cap` 3 (1 in the cap
configurations), one restart, one stall, one watch drift, one block, two concurrent decisions in the
split mutation. The widest run, `no_drifted_run`, covers about 640 thousand states. Time is
abstract: `Expire`, `Age` and `Lapse` may happen whenever the code allows them. One daemon process
at a time serves the home; two live daemons on one database are not modeled, and the cap and the
hand-back mark are single-process guarantees. A `failed` row's one-time report is not modeled (it
falls through to a new card, as after its report).

Capital: one to two stdio sessions, one yolo session, one HTTP session, budgets 1 and 2, two arms,
up to three calls per session, one disarm. A lost SQLite race is not modeled: arms are bound to one
process, the gate is synchronous inside it, and a cross-process conflict with a disarm fails closed
(`capital_arm_unavailable`).

Not covered: connection consent (`assistant_allow` asks, `auto_allow`), the narrow doors' own
re-checks beyond "they refuse a drifted call", `toolCallShapeKey`'s canonical form, chain arming over
MCP (`enforceChainApproval`), the badge gate, and the hosted per-tenant slots (`underDataSlot`
counts and increments with no `await` and releases in a `finally`, so it has no interleaving to
model).

## Reading a result

- A `pass` configuration that is violated is a bug in the change or a modeling error. Run it with
  `SHOW_TRACE=1` and map each step to the tables above. If the code can take the same steps, it is a
  bug: report the trace in the code's words. Never weaken a property or loosen the model to make it
  pass.
- A modeling error is a trace step with no code behind it, or one the code forbids. Fix the model,
  then rerun the mutation configurations, which must stay violated.
- A finding configuration that now passes means the code was fixed. Confirm the guard in the code,
  change its `expected.tsv` row to `pass`, and move the finding out of this file.
- A mutation configuration that passes means the property stopped detecting the guard. Treat it as a
  broken check, not a good result.

## Update the verification

When a protocol changes on purpose, change the model, the configurations, `model/expected.tsv` and
the tables above in the same change. Keep the models free of comments; this file explains them.
Move the sync commit forward only after rerunning `run-formal` and confirming the models describe
the code at the new commit.

## Coverage record

| Repository | Sync commit | Files and functions |
| --- | --- | --- |
| openmarket-internal | `bc125f3331` (origin/main, 2026-12-08) | `runner/http/assistant-carded-call.ts`: `askOwner`, `openCardsOf`, `settledWithin`, `handedResults`, `genericRefusalAtDispatch`, `assistantCallRefusalAtDispatch`. `runner/approvals/model.ts`: `transition` (`answer`, `expire`, `claim`, `settle`, `lapse`, `renew`). `runner/approvals/ledger.ts`: `open`, `answer`, `claimExecution`, `settleExecution`, `expireDue`, `ownerCalls`. `runner/approvals/schema.ts`: `approvals_pending_shape_idx`. `runner/approvals/executor.ts`: `runClaimed`, `runPass`, `APPROVAL_EXECUTION_LEASE_MS`. `agent/approval-host.ts`: `execute`. `cmd/assistants.ts`: `blockAssistant`. `runner/capital-arm.ts`: `armCapital`, `consumeCapitalArm`, `liveArmForSession`, `revokeCapitalArms`. `mcp/capital-gate.ts`: `demandCapitalArmed`, `defaultCapitalGateDeps`. `mcp/server-core.ts`: the tools/call order from `session.gate` to `bindUpstreamCredential` |
