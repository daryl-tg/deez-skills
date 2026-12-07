---
name: formal-install-edges
description: "Model-check the install-edge protocol between the om daemon and the registry (openEdge/closeEdge, install receipt, retraction queue). Use after a change to install_edges, install-receipt routes or use-receipts."
---

# Formal check: install edges

The registry counts "kept after 7 days" from install edges. A daemon opens an edge when it posts an
install receipt and closes it when the package is uninstalled. This skill checks that protocol with
TLA+ and the TLC model checker: every interleaving of several devices, one or two accounts, lost and
duplicated requests, delayed retractions and reinstalls, up to the bounds below. A pass covers the
model at those bounds. It says nothing about code outside the coverage record.

## Run

```sh
S=~/.claude/skills/formal-install-edges
$S/bin/run-formal                                   # every configuration, about one minute
$S/bin/run-formal held_two_devices                  # one configuration
SHOW_TRACE=1 $S/bin/run-formal held_two_devices     # print the counterexample
```

The first run downloads a pinned portable JRE (Eclipse Temurin 21.0.13.1, macOS arm64 or Linux x64)
and `tla2tools.jar` v1.7.4 into `~/.cache/formal-om-registry/` and checks their sha256. It needs no
system Java, Homebrew or sudo. Exit status is 0 only when every configuration gives the result in
`model/expected.tsv`.

## Does my change touch the verified code?

List what moved in each product checkout since the sync commits at the bottom:

```sh
git -C ~/gitlab/openmarket-registry diff --stat ef29e1c1..HEAD -- src/server.ts src/server/engagement.ts src/store/engagement-mongo.ts src/store/engagement.ts
git -C ~/github/openmarket-internal diff --stat 2e7d5346..origin/main -- packages/cli/src/runner/packages/use-receipts.ts packages/cli/src/runner/packages/retractions.ts packages/cli/src/runner/packages/receipts.ts packages/cli/src/runner/stream/registry-client.ts packages/cli/src/actions/packages/uninstall.ts packages/cli/src/runner/wrun/install.ts
```

Only the functions in the coverage record matter. A diff elsewhere in those files does not. The
registry commit `ef29e1c1` is on the popularity branch until it merges.

## Properties

Promises the code keeps (must pass):

| Property | In plain words | Harm if broken |
| --- | --- | --- |
| `UniqueOpen` | An account has at most one open edge per package. | A person counts twice, and one close leaves another edge open. |
| `NoForeignClose` | A retraction closes an edge only for the account that opened it. | One account's retraction ends another account's install. |
| `OpenAnswered` | Two devices opening at once both get an edge back. | A device has no handle, so its uninstall tells the registry nothing. |

Properties the code does not keep (findings, expected to be violated today):

| Property | In plain words | Harm |
| --- | --- | --- |
| `RetractionNeverClosesHeld` | A retraction never closes the edge of an install an account still holds. | One device's uninstall, or a stale queued retraction, ends an edge that is still earned. |
| `HeldStaysCovered` | A device that keeps its install eventually has an open edge for its account. | "Kept after 7 days" is false for a person who kept it. |
| `NoLeak` | Once every device has uninstalled, eventually no edge is open. | "Kept after 7 days" is true for a person who removed it. |

Each finding has a `*_one_install` configuration (one device, one install) where the same property
passes, so the property can hold and a violation comes from the protocol, not from the property.

## Findings at the sync commits

1. Two devices of one account share one edge. `openEdge` returns the account's open edge, so both
   daemons store the same edge id. When one uninstalls, `retractRemoved` sends
   `DELETE .../install-receipt` with `x-om-retract-edge` set to that id and `closeEdge` closes it.
   The other device keeps its install and its stored, now closed, edge. The daily sweep does not
   repair it because `record.done` already holds the coordinate. Configurations `held_two_devices`
   and `kept_two_devices`.
2. A queued retraction outlives a reinstall. `retractReceipts` queues the edge, and a failed send
   (an "ambiguous" outcome or a refusal) leaves it for `postPendingRetractions`. A reinstall posts a
   new receipt, `openEdge` finds the edge still open and returns the same id, and the later send of
   the old entry closes it. Nothing removes a queued entry when the package is installed again.
   Configurations `held_reinstall` and `kept_reinstall`.
3. A receipt whose answer is lost leaves an edge nobody can close. The registry opens the edge, the
   daemon sees an ambiguous outcome and stores no edge, and an uninstall before the next sweep finds
   no edge on the install record, so `retractReceipts` sends nothing. Configuration
   `leak_lost_answer`.
4. A retraction sent under another login closes nothing. `registryRetractionSender` signs with the
   current login key. After a login switch the registry answers `retracted: true` for an edge of
   another account, the entry is settled, and the first account's edge stays open. Configuration
   `leak_other_account`. The account filter in `closeEdge` is what stops the switch closing the wrong
   account's edge, which `close_own_account_without_check` shows.

## Mutation checks

Each configuration breaks one guard of the code and must be violated:

| Configuration | The broken guard | Property that catches it |
| --- | --- | --- |
| `unique_open_without_index` | `ensureIndexes` without the partial unique index on `{account, package}` where `open` is true | `UniqueOpen` |
| `close_own_account_without_check` | `closeEdge` filter without `account` | `NoForeignClose` |
| `open_answered_without_retry` | `openEdge` without the retry on duplicate key | `OpenAnswered` |

## Model to code

| Model | Code |
| --- | --- |
| `Install`, `OpenReq` | `installReceiptRun.send` and `postInstallReceiptBeforeFollows` (internal `runner/wrun/install.ts`), `sendInstallReceipt` |
| `Match`, `Insert` | `installReceiptRoute`, `captureInstall`, `openEdge`, `upsertOpenEdge` (registry `src/server.ts`, `src/store/engagement-mongo.ts`) |
| `UniqueIndex` | `ensureIndexes`: `{account, package}` unique where `open: true` |
| `DuplicateKeyRetry` | `openEdge` catches code 11000 and calls `upsertOpenEdge` once more |
| `keyFailed` in `Insert` | `openEdge` throws, `engagementRecorderOf` returns `undefined`, the route answers with no `edge` |
| `Uninstall`, `queue` | `retractRemoved`, `retractReceipts`, `enqueueRetraction` (keyed by basis, origin, package, edge) |
| `SendRetract`, `CloseReq` | `postPendingRetractions`, `sendRetraction`, `RETRACT_EDGE_HEADER` |
| `CloseEdge`, `CloseChecksAccount` | `retractInstallRoute`, `retractEdgeOf`, `closeEdge`; the route always answers `retracted: true` |
| `RecvCloseResp` | a 2xx settles the queue entry (`settleRetraction`, `sent`) |
| `RecvOpenResp`, `handle` | `storeEdge`, `persistEdges`, `recordInstallReceiptEdge` (written only while the install record exists) |
| `CatchUp`, `swept` | `catchUpUseReceipts`: one post per coordinate, then `record.done` keeps it done |
| `Relogin` | the retraction sender uses the current login key, not the key that opened the edge |
| `LoseReq`, `LoseResp`, `DupReq` | `ambiguous` outcomes, timeouts, duplicate delivery |

## Bounds and assumptions

Devices 1 to 2, accounts 1 to 2, one package, installs 1 to 3 in total, at most one lost message,
one duplicated request and one login switch per run, edges up to 6. The widest run, `unique_open`,
covers about 3.8 million states in about 35 seconds. Assumptions: an uninstall waits for the same
device's receipts in flight (`UninstallWaitsForReceipt`), the registry's health always advertises
`receipt_retract`, the seven-day age bound is not reached, and one package stands for all packages.

Not covered: a concurrent uninstall inside the receipt window (the code logs "its retraction handle
could not be written"), the seven-day drop of a queued retraction, follow edges, other registries'
origin rules, MongoDB itself (the model assumes a unique partial index rejects a second open row and
nothing else), and the 5 s send budget. With three installs, an uninstall and a catch-up
interleaved, a second duplicate-key failure in `openEdge` can still leave one answer with no edge;
the next sweep repairs it, so it has no configuration.

## Reading a result

- A `pass` configuration that is violated is a bug in the change or a modeling error. Run it with
  `SHOW_TRACE=1` and map each step to the table above. If the same steps can happen in the code, it
  is a bug: report the trace in the code's words. Never weaken a property or loosen the model to
  make it pass.
- A modeling error is a trace step with no code behind it, or one the code forbids. Fix the model,
  then rerun the mutation configurations, which must stay violated.
- A finding configuration that now passes means the code was fixed. Confirm the guard in the code,
  change its `expected.tsv` row to `pass`, and move the finding out of this file.
- A mutation configuration that passes means the property stopped detecting the guard. Treat it as a
  broken check, not a good result.

## Update the verification

When the protocol changes on purpose, change `model/InstallEdges.tla`, the configurations,
`model/expected.tsv` and the tables above in the same change as the code. Keep the model free of
comments; this file explains it. Move the sync commits forward only after rerunning `run-formal` and
confirming the model describes the code at the new commits.

## Coverage record

| Repository | Sync commit | Files and functions |
| --- | --- | --- |
| openmarket-registry | `ef29e1c1` (popularity branch, confirmed 2026-12-07 after the rebase onto 5ae923ba: the covered functions are unchanged from d5225ff5) | `src/server.ts`: `installReceiptRoute`, `recordReceipt`, `captureInstall`, `retractInstallRoute`, health `receipt_retract`. `src/server/engagement.ts`: `retractEdgeOf`, `engagementRecorderOf`. `src/store/engagement-mongo.ts`: `openEdge`, `upsertOpenEdge`, `closeEdge`, `ensureIndexes` |
| openmarket-internal | `2e7d5346` (origin/main) | `runner/packages/use-receipts.ts`: `postPendingRetractions`, `retractReceipts`, `catchUpUseReceipts`, `storeEdge`. `runner/packages/retractions.ts`: `enqueueRetraction`, `settleRetraction`. `runner/stream/registry-client.ts`: `sendInstallReceipt`, `sendRetraction`, `RETRACT_EDGE_HEADER`. `actions/packages/uninstall.ts`: `retractRemoved`. `runner/wrun/install.ts`: `installReceiptRun` |
