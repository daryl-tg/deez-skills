---
name: formal-om-fast-paths
description: "Exhaustive property checks that om's fast paths answer what the plain rule answers. Use after a change to the pending-notification read, the watches page's step-runs read, or the om chat page frame."
---

# Formal check: om's fast paths

Three reads in om were made fast in December 2026: an index for the rows owed a notification, an
index for the watches page's step runs, and one draw a frame for an `om chat` page. A fast path is
only valid when it answers what the plain path answered. Each check here holds one fast path to its
rule, written plainly beside it, over every case inside a stated bound.

No verifier runs on TypeScript and SQL, so each check is the real code run on generated inputs,
never a hand model. Where the rule reads few enough values the generator is exhaustive: every
combination, not a sample. A pass covers the bound below, not the system.

Design and the builders' reports: `~/Documents/dev-notes/om-perf-switch-and-memory/formal/`.

## Run

Each check is one test file in openmarket-internal. It lands on `main` with its pull request; until
that merges the file is on the PR's branch.

| Check | File (`packages/cli/test/`) | Pull request, branch | Time |
| --- | --- | --- | --- |
| A, rows owed a notification | `pending-notifications-properties.test.ts` | #3072, `daryl/notify-pending-index` | about 3 s |
| B, step runs | `step-runs-read-properties.test.ts` | #3077 (on #3075), `daryl/watches-page-unread-rows` | about 3 s |
| D, page frame | `tui-page-frame-settled.test.ts` | #3082, `daryl/draw-page-once` | about 3 s |

Run them in a checkout that has the file, with a decoy home so branch code cannot open the live one
(nothing binds the port; it keeps a stray daemon start off the live one):

```sh
REPO=${REPO:-$(git rev-parse --show-toplevel)}
DECOY=$(mktemp -d) && mkdir -p "$DECOY/home" "$DECOY/om"
cd "$REPO/packages/cli"
for check in pending-notifications-properties step-runs-read-properties tui-page-frame-settled; do
  [ -f "test/$check.test.ts" ] || { echo "not in this checkout: $check"; continue; }
  HOME="$DECOY/home" OM_HOME="$DECOY/om" OM_BIND=127.0.0.1:18170 bun test "test/$check.test.ts"
done
rm -rf "$DECOY"
```

Each takes longer on a loaded machine (A's store build has been seen at 8 s). `OM_PROPERTY_SEED=<n>`
replays check A's writer sequence from another seed. B and D have no seed: they are exhaustive and
fixed.

## Does my change touch the verified code?

```sh
git -C "$REPO" diff --stat "$(git -C "$REPO" merge-base origin/main HEAD)" -- \
  packages/cli/src/runner/watch-engine/notify-pending-row-sql.ts \
  packages/cli/src/runner/watch-engine/store.ts \
  packages/cli/src/runner/watch-engine/store-constants.ts \
  packages/cli/src/runner/watch-engine/notify.ts \
  packages/cli/src/runner/db.ts \
  packages/cli/src/runner/sql-quoted.ts \
  packages/cli/src/runner/watching/run-row.ts \
  packages/cli/src/runner/watching/contracts.ts \
  packages/cli/src/agent/channels/cli-tui-core.ts \
  packages/cli/src/agent/channels/tui-page-frame.ts \
  packages/contracts/src/research-study.ts \
  packages/cli/test/_frame-screen.ts \
  packages/cli/test/pending-notifications-properties.test.ts \
  packages/cli/test/step-runs-read-properties.test.ts \
  packages/cli/test/tui-page-frame-settled.test.ts \
  'patches/@earendil-works%2Fpi-tui@*.patch'
```

This compares the branch point with the working tree, so an edit not yet committed shows too.
Only the functions in the coverage record matter; `store.ts`, `db.ts` and `cli-tui-core.ts` are
large and most diffs in them are elsewhere. To narrow a hit in `store.ts`, print the changed line
ranges and where the covered methods start; a range inside one of them touches covered code:

```sh
git -C "$REPO" diff -U0 "$(git -C "$REPO" merge-base origin/main HEAD)" -- \
  packages/cli/src/runner/watch-engine/store.ts | rg '^@@'
rg -n '^  (listPendingNotifications|listEvents|insertEvent|markNotified|markNotifySuppressed|reopenNotify|setNotifyRetryAt|markJournalCommitted)\(' \
  "$REPO/packages/cli/src/runner/watch-engine/store.ts"
```

## Properties

| Property | In plain words | Harm if broken |
| --- | --- | --- |
| A1 drain | Paging through `listPendingNotifications` the way the notifier does returns every row the pending rule owes, once, newest first. | A notification a person asked for is never sent, or is sent twice. |
| A2 scan | The same SQL as a full table scan owes the same rows. | The index and the rule have come apart; A1's miss is then in the rule, not the paging. |
| A3 writers | A1 still holds after the store's own writers move rows in and out of the pending set. | The read and the rule come apart once rows change: a page kept from before a write, or an index that missed one. |
| B1 rule | `newestStepRuns` returns the watch's accepted step-run rows, newest record first, cut at the limit, and a run recorded after a read is in the next read. | The watches page says `· <step> ran` on an item whose step did not run, or leaves it off. |
| B2 old read | It returns what the read it replaced (`listEvents` by source time) returned, wherever the two orders cannot pick different runs. | The change of order silently changed which runs the page sees. |
| D1 first draw | After any change to a page's rows, the first draw names the new rows' facts, and a second draw changes no screen row. | A pane head, a count, a top line or a folded tab shows the frame before's facts. |

## Bounds and assumptions

**A.** One row per combination of the nine columns the rule reads, 18,432 rows: `outcome` (every
member of `WATCH_OUTCOMES`, so a new outcome joins by itself), `journal_committed`, `notify`,
`notified`, `notify_suppressed` (0, 1), `context` (NULL, `{}`, `{"source":{}}`, tier `digest` and
`alert` under `source`, `source` as a string, the tier at the top level, a null tier), `notified_at`
(NULL, a time, including the cell with `notified = 0` that no writer makes), `notify_next_attempt_ms`
(NULL, one before, at, one after the ready time), `created_at` (one before, at, one after the age
fence, so nearly every row ties on the sort key). 306 rows are owed without the age fence, 204 with
it. Page sizes 1, 2, 3, 7, 100. A3 makes 2,000 seeded writer calls (`markNotified`,
`markNotifySuppressed`, `reopenNotify`, `setNotifyRetryAt`, `markJournalCommitted`), then pages at
1 and 100. Assumed: one ready time for a whole drain (the notifier recomputes it per page), and no
writer running between pages. A3 reads each row back after a writer touches it, so it holds the
read to the rule over whatever the writers leave; whether a writer writes the right columns is that
writer's own test.

**B.** B1 stores 576 rows: two watches, `source_kind` (`om_run`, `om_schedule`, `rss`, NULL), every
`commit_role` the column can hold (a test proves NULL and unknown words are refused), every outcome,
two record times crossed with two source times. 12 rows qualify per watch; limits 1 to 13. B2 writes
every journal of 1 to 5 runs in every order of source time against record time (153 journals) and
compares the two reads when the limit covers every run (same set) and when the two orders agree
(same list). It asserts nothing where more runs than the limit were recorded out of date order: the
two reads differ there by design, and a test in the file proves that case exists. One more test
records a run after reading at limits 1 to 4 and reads again.

**D.** One real page per layout on a real alt screen, 36 rows tall: side open at 140 columns, side
folded to its tab at 100, a detail pane that opens on what the main rows found. Twelve row states
(main 0, 1, 5, 40 by side 0, 3, 40), every ordered pair of them once, plus a cursor step and a jump
to the last row on the first visit to each state with more than one main row, plus the folded
side's view switch: 459 changes. Two assertions per change: the first draw names the new state's
facts (`N found`, `top says N`, `N on the side`, `N details`), which catches two draws that are both
stale, and a second draw changes no screen row, which catches a reader the words do not name. At
100 columns the words name no side fact; the folded tab is held by the second assertion and by one
sighting in the walk. Nothing is masked. Assumed: a page that does not throw, no restored snapshot
(`pendingReveal`, `pendingScroll`), no resize between draws.

## Coverage record

| Check | Code it drives (openmarket-internal, `packages/cli/src`) |
| --- | --- |
| A1, A3 | `runner/watch-engine/store.ts` `listPendingNotifications` (the two fences, the cursor, the order), `NOTIFY_PENDING_ROW_SQL` (`notify-pending-row-sql.ts`), `insertEvent`; A3 adds the five writers. The read runs over `idx_watch_history_notify_pending` (`runner/db.ts` `reconcileWatchIndexes`) at the sync commit, but A does not show the index is used: the plan test in `watch-engine-store.test.ts` does. The caller whose paging the drain copies is `drainPendingEventWatchNotifications` (`notify.ts`). |
| A2 | `NOTIFY_PENDING_ROW_SQL` as a `NOT INDEXED` scan. |
| B1, B2 | `runner/watching/run-row.ts` `newestStepRuns`; `store.ts` `listEvents` with `watch_id`, `source_kind`, `commit_role`, `outcome`, `limit` and, for the old read, `order_by_source_time`; `store-constants.ts` `watchSourceSortMs`; the `commit_role` CHECK (`db.ts` `addEventWatchCommitRole`). The only caller is the watches page (`agent/channels/cli-tui-core.ts`, limit `WATCH_RECENT_RUNS_LIMIT`). |
| D1 | `agent/channels/tui-page-frame.ts` `mountFramePage`, `rowsBuild`, `PaneBody.buildFor`, `load` and `draw`, the side's `follows`, the detail's `isOpen`, the folded tab; pi-tui's `layout.js` as patched. |

Not covered:
- How fast any of it is. The rig in `~/Documents/dev-notes/om-perf-switch-and-memory/` measures that.
- Which runs the watches page shows when more than 25 were recorded out of date order.
- A page frame after a page throws. `draw` then loads the rows itself; removing that line changes
  nothing a settled-frame check can see (both draws paint the same rows).
- #3068 (load a module once), held by the memory test that fails when it is reverted, and #3070
  (caller names on slow statements), which is not a fast path.
- The stdio servant's load-on-first-call (#3085). Its 12 dynamic imports are each the first
  statement of their function, and its tests hold the lazy server's handshake and tool list byte
  for byte against the eager one. No test compares each lazily loaded action's `policy` with the
  registry's entry: that is the next target.

## Mutation checks at the sync commits

Each edit was made in the product source, the check run, the file restored and compared byte for
byte.

| Check | Edit | Result |
| --- | --- | --- |
| A | The rule without `AND notified_at IS NULL`. | A1, A2, A3 fail: `returnedButNotOwed` lists rows with a `notified_at`. |
| A | The rule without `AND journal_committed = 1`. | A1, A2, A3 fail. |
| A | The rule without the digest arm. | A1, A2, A3 fail: digest rows are `owedButNotReturned`. |
| A | The cursor without its tie arm (`created_at < ?` alone). | A1, A3 fail: rows tied on the record time are skipped. |
| A | The cursor with `id <= ?`. | A1, A3 fail: `returnedTwice` names the cursor row. |
| A | The retry fence, then the age fence, with `<`. | A1, A3 fail each time: the rows at the boundary are missing. |
| A | `ORDER BY created_at DESC, id ASC`. | A1, A3 fail. |
| A | The age fence placed after the cursor in the SQL, its parameter left where it was. | A1, A3 fail from the second page on. |
| A | A page cached by its arguments. | A3 fails: the pages are from before the writers ran. |
| A | `reopenNotify` no longer clears `notify_suppressed`. | All pass, correctly for this check: the read still equals the rule. That writer's own test is what must fail. |
| A | The index built narrower than the query (`AND notify = 1`). | All pass, correctly: SQLite stops using the index and the answers stay right. The plan test in `watch-engine-store.test.ts` is what fails. |
| B | `newestStepRuns` without `commit_role`, without `outcome`, without `source_kind`, without `watch_id`. | B1 fails each time, naming the first wrong row. |
| B | With `order_by_source_time: true`. | B1 fails; B2's proof that the orders differ fails. |
| B | The accepted set without `corroboration`; `limit + 1`. | B1 fails; the second fails B2 too. |
| B | An answer cached by watch and limit. | "a run recorded after a read is in the next read" fails. Before that test existed this edit passed: the independent run of this skill found it. |
| B | `listEvents` ties ordered by `id ASC`. | B1 fails: two rows with the same record time swap. |
| D | The left column's build entry removed. | All three layouts fail, 108 to 120 changes each: `screen row 4 read "Main 0 found …" after the first draw and "Main 1 found …" after the second`. |
| D | The side column's build entry removed. | Side open and detail fail; folded passes, since the left entry builds the folded side. |
| D | A pane keeps the rows it built while its width is unchanged. | All three fail: `main 0, side 0 -> main 1, side 0: the screen does not say "1 found"`. |
| D | The detail pane built before the main rows it reads. | The detail layout fails on 65 changes: `screen row 25 read "Selected 0 details" after the first draw and "Selected 1 details" after the second`. |
| D | pi-tui's `layout.js` without the patch (two draws a frame). | All pass, correctly: slower, not wrong. `tui-page-frame-draws.test.ts` is what fails. |

## Findings at the sync commits

None against the code: every property holds on its branch.

Seen while building, not part of these checks: `test/tui-page-frame.test.ts` "draws "folded-view" at
170 columns as it did before the frame changes" fails on `main` (`0c875fd9c`) and on #3082 alike.

## A real bug, or a check error?

- Every failure is deterministic and names rows or a screen line in the product's own words. Start
  at the first entry, then scan the rest for a second, different row or reader.
- **A.** `returnedButNotOwed`: the read returned a row the plain rule refuses. Compare that row's
  column values with `owed` in the test, term by term. If the product gained a term on purpose (a
  new column in `NOTIFY_PENDING_ROW_SQL`, a change to the accepted outcomes, which `owed` spells
  out), the check is behind: see the next section. If not, it is a bug in the SQL.
  `owedButNotReturned` or `returnedTwice` with A2 passing is the paging (cursor, order, fences),
  never the rule. The case without the age fence runs first, so a failure that shows `createdUntil`
  set is the age fence; `firstDifferenceAt` equal to `pageSize` is the second page, so the cursor.
  A failure in `beforeAll` is not a property: the store no longer keeps a combination as given
  (`insertEvent`'s defaults moved, or a constraint now refuses a cell).
- **B.** B1 says `<watch> at limit <n>, position <i>: the read returned <row>, the rule says <row>`
  with each row's columns in words. Two rows with the same record time mean the tie-break
  (`id DESC`) moved; a later source time first means the read went to source order; a row of another
  role, outcome, kind or watch means that filter is gone. "a run recorded after a read" failing
  alone is an answer kept from an earlier read. B2 failing alone with `differingCuts` at 0 means
  the read went back to source order.
- **D.** `the screen does not say "<words>"` is a reader that drew before its rows were built, or
  rows kept from an earlier frame. `screen row N read … after the first draw and … after the second`
  is a reader the build entry does not cover, or one it builds before the rows it reads: the detail
  pane reads the main rows, so it builds after them. `the detail pane is still open` is `isOpen` read
  before the main rows. A `checkedChanges` count that is off is not a stale read: a key stopped
  moving the cursor or switching the view, so the walk took fewer steps. A new reader of a pane's
  rows (a new head, count or tab) is covered only once the test page puts its words on screen.
- Never loosen `owed`, the reference filter or the expected words to make a run pass. When the
  code breaks a property, report the counterexample; change product code only when asked.

## Update the verification

- A new term in the pending rule: add the column and its boundary values to `everyCombination`,
  the term to `owed`, and the column to `RULE_COLUMNS`, in the change that adds it. Store it through
  `insertEvent` when that takes the column, else through the raw `UPDATE`
  (`setColumnsInsertEventLeavesOut`); the read-back in `beforeAll` fails until one of them sets it.
  The row count multiplies, and the store build runs inside a hook whose budget is
  `max(CLI_TEST_TIMEOUT_MS, 60 s)`: drop context shapes from the end of `CONTEXT_SHAPES` before any
  other dimension if the file passes ten seconds on a quiet machine.
- A change to the accepted outcomes or to which outcome always notifies: `owed` names them by hand,
  so change it in the same commit, with the reason.
- A new writer of a rule column: add it to `WRITERS`.
- A new filter in `newestStepRuns`: add its values to `everyRowState` and the term to `ruleRows`.
- A cache in front of either read: the write-then-read tests (A3, B's "a run recorded after a
  read") must keep passing as they are. A cache that needs a tick or an event to drop gets that
  step added to those tests, never the write removed.
- A new pane, or a new reader of a pane's rows, in the page frame: put its words in `readingPage`
  and `wordsOfState`, and its layout in `LAYOUTS` with the count the walk reports.
- A deliberate change of answer (a different order, a new limit rule): change the reference and say
  why in the commit. Then rerun the mutation table's rows for that check.

## Keeping it in step

Sync commits, openmarket-internal: A `09ee3fffb` (`daryl/notify-pending-index`), B `ffd3bc89b`
(`daryl/watches-page-unread-rows`), D `138d935dc` (`daryl/draw-page-once`). Each check ran, and its
mutation rows were confirmed, at that commit on 2026-12-24. An independent agent then followed this
skill with breaks of its own; its report is `verifier-report.md` in the dev-notes folder above.

When the three pull requests merge, confirm each file passes on `main` and that the coverage record
still names the code there, then move all three sync commits to that `main` commit and drop the
branch column from the Run table. Move a sync commit forward only after confirming the check still
describes the code at the new commit. The upkeep pass is `maintain-formal-verification-skill`.
