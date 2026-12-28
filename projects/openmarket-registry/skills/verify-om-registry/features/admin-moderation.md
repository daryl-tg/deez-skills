# Admin moderation

A registry admin works two queues. The package queue holds one row per reported package, with
the reports and the publisher; a case page shows the facts and what the package
ships, and the admin dismisses, suspends, or suspends and bans, with a note for the record. The
community queue does the same for reported reviews and comments. Every decision lands in a
record that is never edited. Clients read the package reports as JSON with an admin bearer.
An account's page shows what the registry knows about it, lets the admin freeze or ban its
publishing, and, given the username the person holds now, says whether their publishing name can
follow it and what the next publish would do. No admin page shows an install count. An admin also
writes the week's rank board, which orders the store's Popular and Trending lists.

On a registry with a feeds relay, the package queue also lists the feeds the relay's checks hold and
the new sold feeds waiting for a look before sale. Staff can then freeze a feed, stop a listing's
sales, hold a seller's payouts and mark a verified provider.

Re-driven 2026-12-29 on openmarket-registry `38ba492d` (two commits since `0547318a`; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside reported a newer CLI and could not connect; lanes
18098 and 18124): the 2026-12-28 scope again, and proved for the first time, the refusals of the
action form and the official listings audit.
Re-driven 2026-12-28 on openmarket-registry `0547318a` (three commits since `579e9af6`; fresh
detached worktree, Bun 1.3.14; HTTP only, because Aside reported a newer CLI; the 2026-12-27 lanes):
the same scope again, and proved for the first time, a rank board too old to count.
Re-driven 2026-12-27 on openmarket-registry `579e9af6` (the same tree as 2026-12-26; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside reported a newer CLI; lane 18170 with the
`pim-moderation` key, lane 18166 with the community, lane 18172 on a Mongo store): proved for the
first time, `operator-scripts`, a lift by the moderation key, the actor a service names in the
record, the limits on a note and a sentence, and a freeze refused for a banned account. Not driven:
the keyboard path, and the purge, import, merge, mirror, claim and artwork scripts.
Re-driven 2026-12-24 on openmarket-registry `3c5d19fc` (the same tree as 2026-12-23; fresh detached
worktree, Bun 1.3.14; because Aside could not connect to its browser, the browser steps ran on
`agent-browser`): proved for the first time, `report-close` over HTTP (lane 18172), "Approve" on a
held feed clicked in a browser (lane 18120), and a refund replay with orders left over. Limitations:
only stubs for the relay and orange; the keyboard path.
Re-driven 2026-12-23 on openmarket-registry `3c5d19fc` (fresh detached worktree, Bun 1.3.14; lane
18120; because Aside's daemon listened but answered nothing, the browser steps ran on
`agent-browser`): the 2026-12-22 HTTP scope again, and the queue with its feed tables, a feed case
and an account page opened in a browser at 1280 and 390 px. The queue scrolls sideways by 403 px on
a phone when a feed listing waits (README product gaps); the case and account pages do not. No verb
was clicked in a browser.
Re-driven 2026-12-22 on openmarket-registry `afd2964e` (fresh detached worktree, Bun 1.3.14; HTTP
only, because Aside still reported a newer CLI, 2.26.1220.1820 over the installed 2.26.1215.1717;
lane 18120 with SSO, `OM_COMMERCE=1` and `acct-dev` as admin, against one stub on 18122 for the
relay, orange and the staff webhook): every feed staff verb below with the exact relay and orange
calls it sent, its refusals, orange and the relay down, a sold feed's suspend and lift, and "Suspend
+ ban publisher" and unban on a feed. On lane 18172, with no relay, none of the tables, buttons or
the feed case exist. The rest of the 2026-12-21 scope passed again. Not driven: the real relay and
orange, a suspension with orders remaining, more than one failed notice.
Re-driven 2026-12-21 on openmarket-registry `fcfc763e` (the report category; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside still reported a newer CLI; lane 18190 with SSO
against the orange stub and `acct-dev` as admin): a categorized report's label in the queue's
Latest report and on the case page, the `category` in `/v1/admin/reports`, both gone after a
repeat with no category, and the non-admin 403.
Re-driven 2026-12-18 on openmarket-registry `106a0dfb` (fresh detached worktree, Bun 1.3.14; the
2026-12-17 lanes again with `OM_REGISTRY_RANK_KEY`, HTTP, and Aside's REPL for the browser steps):
for the first time, `rank-board` on lane 18172 (the 200 and its effect on `rank=popular`,
`rank=trending`, the store front's trending tab and the summary's `standing`; another seed account
403; no bearer 503; a service key without `X-OM-Account-Id` 400; four `invalid_rank_board` bodies);
`/admin/reports` heads Package, Reports, Publisher, Latest report; `/admin/accounts/acct-dev`
package heads name, reports, sale, state and no installs fact. The 2026-12-17 scripts passed again
(case pages, dismiss, suspend, ban, the username verdicts). Not driven: the case page's Facts
without installs (from source), a service key with an account id on the board door.

Re-driven 2026-12-17 on openmarket-registry `25a32e59` (the same product tree as 2026-12-16; fresh
detached worktree, Bun 1.3.14; HTTP only, because Aside still reported a newer CLI,
2.26.1215.1717 over the installed 1.26.1126.1735; lanes 18172, 18176, 18186 and 18130 with the
2026-12-16 scope again): proved for the first time, `case-diff`,
`listing-case`, `service-suspend`, and the five username verdicts and the banned prefix that were
from source (lane 18186 restarted with Indicators and the `orange` key; lane 18180 with commerce).
Re-driven 2026-12-16 on openmarket-registry `25a32e59` (!361, the one `src/` commit since
`7ddf6303`; fresh detached worktree, Bun 1.3.14; HTTP only, because Aside still reported a newer
CLI, 2.26.1215.1717 over the installed 1.26.1126.1735; lanes 18176 and 18186 with the 2026-12-15
scope again; lane 18130 with a live share against a relay stub): proved for the first time,
`relay-hold`, and a reported review in the community queue (removed, restored).
Re-driven 2026-12-15 on openmarket-registry `7ddf6303` (`7ddf6303` adds the username check to the
account page; fresh detached worktree, Bun 1.3.14; HTTP only, because Aside still reported a newer
CLI, 2.26.1213.1715 over the installed 1.26.1126.1735; lane 18176 with the 2026-12-14 scope again;
lane 18186 with the community, SSO against the orange stub on 18174, `acct-dev` as admin, and the
direct tharamine topology against a stub on 18184 that answered `user-by-username`; lane 18172
with no tharamine URL): the new `account-page` and `account-username-check` below, every verdict
the stub could reach (rename, another account's username, no such user, the lookup down (503),
already owned, claimed by another account), the frozen prefix, a frozen publish's 403
`publishing_frozen`, unfreeze, and the lookup-absent verdict.
Re-driven 2026-12-14 on openmarket-registry `4da4467b` (`src/` unchanged since the 2026-12-12 pass;
fresh detached worktree, Bun 1.3.14; HTTP only, because Aside still reported a newer CLI,
2.26.1210.2014 over the installed 1.26.1126.1735; lane 18176 with the community, scope review, SSO
against a stub on 18178 and the 24-hex `aaaa…` account as admin): the 2026-12-12 scope, plus for the
first time the community queue's remove and restore (a comment reported by form post, "open 1",
remove without a reason 400 "Reason required", remove with one `done=remove`, "Removed by
moderators." on the anonymous page, "closed 1", the audit with the reason, restore `done=restore`
and the comment back, the anonymous 404) and the ban (the case's "Suspend + ban publisher" naming
the publisher, `?done=ban`, the package's anonymous 403 `suspended` with the sentence, the banned
account's publish 403 `publishing_banned`, the account page's "Unban publisher" and "Run ban again",
the unban's `?done=unban`, the package read 200 again, and both rows in `/admin/audit`).
Re-driven 2026-12-12 on openmarket-registry `4da4467b` (one CI-only commit since `fc9fa4bf`; `src/`
unchanged; fresh detached worktree, Bun 1.3.14; HTTP only, with Bun `fetch` scripts, because Aside
still reported a newer CLI, 2.26.1210.2014 over the installed 1.26.1126.1735; lane 18160 with SSO
and `acct-dev` as admin): the queue page, the anonymous 404, the JSON door and `other-token`'s 403;
a case page whose h1 names the package; "Dismiss" posted as the case's own form (`?done=dismiss`,
"Recorded: dismiss.", the report gone from `?status=new` and listed by `?status=closed`); a suspend
with no sentence (400 "Sentence required"); a suspend with one (`?done=suspend`, an anonymous read
403 `suspended` carrying the sentence, the owner's bearer 200); `/admin/audit` with both notes. On
lane 18164, a held agent's approve and deny. Not re-driven: the community queue and ban.
Re-driven 2026-12-11 on openmarket-registry `fc9fa4bf` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts, because Aside still reported a newer CLI; lane 18160 with SSO): the
queue listing a report for the admin session, the anonymous 404, the JSON read and its 403 for
`other-token`. Not re-driven: the case, dismiss, suspend and the community queue.
Re-driven 2026-12-10 on openmarket-registry `f87db906` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts; no browser, since Aside still reported a newer CLI). Lanes 18160 and
18164 with an SSO admin session: the queue page listing a fresh report, a non-admin session's 404,
and the held section listing a `money:trade` hold. No case was acted on.
Re-driven 2026-12-09 on openmarket-registry `caeca839` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts and no browser, because Aside reported a newer CLI and the update is
the operator's call; lane 18160 with an SSO admin session, lane 18164 for the community queue): both
queues closed to anonymous and to another session (404), the queue page's text, the JSON door (200,
403, 400), a case page, a dismiss and a suspend posted as the page's own form (`action`, `note`,
`reason_shown`), the 400 "Sentence required", the suspended package's 403 with its sentence, the
audit, and the community queue's row and dismiss (`POST /admin/community/moderate`). Not driven: the
pages as rendered, a ban, and the keyboard path.
Re-driven 2026-12-08 on openmarket-registry `3859a2f2` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lanes 18160 and 18164): the queue page with both reported packages, a case's
dismiss, a suspend read back as 403 `suspended` with its sentence, the audit with both, the JSON
door and its 403, the anonymous 404, and the community queue's dismiss (open 0, closed 1).
Re-driven 2026-12-07 on openmarket-registry `52176278` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lanes 18130 and 18134): the queue page with the report's details, the case's
dismiss with its note, `/admin/audit`, the JSON door (`?status=new` empty and `?status=closed`
listing the report after the dismiss; `other-token` 403), the anonymous 404, and on the community
lane the community queue's dismiss ("open 0", "closed 1") and its record.
Re-driven 2026-12-06 on openmarket-registry `5c7fcfd1` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lanes 18130 and 18134): `/admin/reports` signed in naming the reported package,
its case page and "Dismiss" with a note ("Recorded: dismiss.", `/admin/audit` lists it),
`/v1/admin/reports?status=new` (empty after) and `?status=closed` for the admin, another account's
403, `/admin/accounts/<id>` (200), the held-for-review section ([Scope review](./scope-review.md)),
and the community queue's "Dismiss" on a reported comment ("open 0", "closed 1",
`/admin/community/audit`, the comment still shown). The rest of the scope below was last driven on
the date it names.
Last verified 2026-12-03 on openmarket-registry `83624184` (fresh detached worktree, Bun 1.3.14,
lane 18150, which carried the seed tokens `dev-token` and `other-token`, Indicators, the guide,
watch packs, live-series feeds against a relay stub, the key door, admin, reach, the service keys
and the connector fixtures at once for the package queue, and lane 18152 with
`OM_REGISTRY_COMMUNITY=1 OM_REGISTRY_KEY_LOGIN=1 OM_REGISTRY_ADMIN_ACCOUNTS=acct-dev
REGISTRY_WRUN_KINDS=on OM_REGISTRY_ENGINE_BUNDLE=on OM_REGISTRY_SCOPE_REVIEW=on` and both seed
tokens for the community queue). Scope: a package report reaching the queue, the JSON door for an
admin and a non-admin, an anonymous `/admin/reports` (404), the case page with "HISTORY ON THIS
PACKAGE" and "Dismiss" with a note, `?status=new` and `?status=closed`, the audit record, "Suspend
package" on a second reported package with what installers then meet, a comment report reaching the
community queue, its "Dismiss" (open 0, closed 1) and the community record. Limitations: "Suspend +
ban publisher" and the community "Remove" were not pressed; account pages (`/admin/accounts/:id`)
and listing cases were not opened. The "Held for review" section is in [Scope
review](./scope-review.md).

## Sub-features

- `package-queue`: `/admin/reports` shows "registry / admin / reports", h1 "Moderation queue",
  links "open cases N", "suspended N", "closed N" and "the record", comboboxes "reason" and
  "kind" with "Filter", and a table Package, Reports, Publisher, Latest report (no Reach) with an
  "open" link per row. Latest report reads "just now, anonymous" (or "signed in"), then
  " · <category label>" when the report carried a category, such as "· It copies exchange or
  vendor data" ([Report a package](./report-a-package.md) `report-category`), then the details.
- `package-case`: `/admin/reports/@scope/name` shows h1 "@scope/name <kind> open · N report",
  FACTS, REPORTS, "WHAT IT SHIPS (<version>, IMMUTABLE)", DECIDE and "HISTORY ON THIS PACKAGE"
  (the section labels are uppercase on screen). Each REPORTS entry reads "just now · <reason> ·
  <category label> · anonymous" with its details; the category part is absent when none was
  picked, and a repeat without one removes it. DECIDE holds the textboxes "Note
  (required, for the record)" and "Sentence shown to installers (required for suspend and ban;
  the author reads it too)", and the buttons "Dismiss", "Suspend package" and "Suspend + ban
  publisher". Dismiss lands on `?done=dismiss` with "Recorded: dismiss." and "no open reports".
  From source, Facts no longer carries an installs row.
- `case-diff`: for a package with more than one version, "What it ships" also shows the README, the
  artifact's sha256 and size for the newest two versions, both manifests, and a line diff of each:
  "README.md, 1.0.0 to 1.1.0 · +2 −1" and "manifest, 1.0.0 to 1.1.0 · +2 −2", with added and removed
  lines marked and unchanged stretches cut to "…". Only the newest version and the one before it are
  compared (`lineDiff` in `src/server/line-diff.ts`). The case page opens for any
  package, reported or not.
- `listing-case`: a report filed on a marketplace listing ([Marketplace
  storefront](./commerce-storefront.md) `listing-report`) gets its own queue row and the case page
  `/admin/reports/listing/<scriptId>`: "Marketplace listing scr_1 · open the listing. Listing
  takedowns stay with the platform; this case takes dismiss only.", the reports, "Dismiss" and
  "History on this listing". With `FEEDS_RELAY_ORIGIN` set the line ends "A feed's takedown is its
  package's suspend; here sales stop or reopen." and the buttons "Stop new sales" and "Allow sales"
  join Dismiss (`sales-and-payouts`). It needs `OM_COMMERCE=1`; a non-admin reads 404 (`listingCase` in
  `src/server/routes/admin-pages.ts`).
- `service-suspend`: a moderation service key (`pim-moderation` on the default roster) suspends with
  `PATCH /v1/packages/:scope/:name` `{"moderation_suspended":true,"reason":"…"}`. The owner's
  `…/summary` then carries `suspended`, `suspension_reason` and `abuse_contact`, and the owner's
  page shows "Suspended by moderation on Dec 16, 2026. Reason: … Nobody can install or view it. To
  appeal, write to <address> with the package name." as a mail link. The address is
  `OM_REGISTRY_ABUSE_CONTACT`, else `abuse@openmarket.xyz` (the default from source).
  `{"moderation_suspended":false}` with the same key lifts it. The call may name who decided in
  `x-om-actor-id`, and `/admin/audit` shows that name.
- `decision-limits`: a note over 2,000 characters or a sentence for installers over 300 answers a
  400 page "Action refused" and changes nothing. The JSON list takes only `status=new` or `closed`;
  `GET /v1/admin/reports?status=x` answers 400. On an account's page, freezing one that is already
  banned answers 409 ("this account is banned; unban it instead"). The moderation key's `PATCH` says
  the same as 400s: `note_too_long`, `reason_too_long`, and `bad_request` for another body. The
  page's form (`POST /admin/moderate`) answers a page for each mistake: 400 "Unknown action" (a
  review verb too, with scope review off), 400 "Missing target", 400 "Note required", 400 "Sentence
  required", and 403 "Form not verified" for a wrong `csrf`.
- `queue-order`: rows sort rights owner cases first, by answer date (the chip "rights owner · answer
  by <date>"), then by reporters in the last 7 days ("1 · 1 reporter in 7 d"), then by the oldest
  open report (`compareQueueRows` in `src/server/routes/admin-pages.ts`). A report never suspends
  anything.
- `held-checks`: with `FEEDS_RELAY_ORIGIN` set, "Held by the checks N" sits above the tabs: each
  feed the relay reported held ([Service doors](./service-doors.md) `feed-events`), why, any
  "Appeal: “…”", and a form with "note for the record", "Approve" and "Refuse…". Approve
  (`action=check_approve`) tells the relay `check.state` `passed` and the row leaves; Refuse
  (`check_refuse`) needs the sentence the creator reads, else 400, sends `refused` with it and mails
  the creator. Empty, it reads "No feed is held by the checks." The model's note and the appeal
  print escaped. Pressed with no note, Approve leaves the queue for a "Note required" page at
  `/admin/moderate`; with one it lands on `?done=check_approve`.
- `look-before-sale`: "A look before sale N" lists the listings orange holds for staff, feed bundles
  included. "Allow sale" (`sale_allow`) reads the feed's check first, or each component's for a
  bundle: not passed is 409. "Refuse" (`sale_refuse`) needs a sentence and mails the seller. With
  orange down the table reads "The marketplace did not answer; the listings could not be read."
- `feed-case`: `/admin/reports/feed/@scope/name` is the case of a feed with no package: Checks,
  Reports (a rights owner's email as a `mailto:` link and the answer date), Decide with "Dismiss",
  "Freeze feed", "Unfreeze feed", "Approve checks" and "Refuse", and "History on this feed". It
  answers 404 to a non-admin and for a feed with no report, check or history. Freeze needs the
  sentence and sends the relay `"state":"frozen"`; a feed that has a package answers 409 (suspend
  the package instead); a relay that fails answers 502, keeps the record row and adds "feed:
  unavailable (HTTP 500)".
- `sales-and-payouts`: on a listing's case, "Stop new sales" (with a sentence) and "Allow sales" set
  orange's sales hold. On an account's page the section "Payouts and provider mark" has "Hold
  payouts" (with a sentence) and "Release payouts". Each stop or hold mails the seller; orange down
  answers 502.
- `provider-mark`: the same section's "Mark verified provider", with an optional desk line, marks
  every scope the account owns, and the scope page shows the seal ([Public scope
  page](./public-scope.md) `scope-provider`). It then offers "Update provider mark" and "Remove
  provider mark". An account with no scope answers 404.
- `operator-scripts`: an operator reads or repairs a registry's database from a checkout with `bun
  scripts/admin/<script>.ts` (`scripts/admin/README.md`). Every script prints `target database:
  <name>` first. `recent.ts <N>` lists the last versions with their publisher, `demand.ts` the
  searches that found nothing, and `census-kinds.ts` the rows by kind. A backfill
  (`backfill-first-published.ts`, `backfill-managed-subscriptions.ts`, `backfill-agent-sheets.ts`)
  is a dry run unless it gets `--apply`: `backfill-first-published.ts` says "would set
  @acme/vol-bands first_published_at=…", then with `--apply` "SET …" and "applied: stamped=1", and a
  third run finds none missing. A read with no `OM_REGISTRY_MONGO_DB` uses `om-registry` and says
  so; `--apply` without it exits 2. While `REGISTRY_KSCRIPT_WRITE_FENCE=on`, `--apply` is refused
  with exit 1. `scripts/rename-stale-scopes.ts` stops unless `OM_REGISTRY_MONGO_URL`,
  `OM_REGISTRY_PEOPLE_URL` and `OM_VIEWER_KEY` are set.
- `official-audit`: `bun scripts/import-native-listings.ts --audit [--registry <origin>] [--apply]`
  reads the public official Indicators over HTTP, never the database. The dry run prints a `cover`
  line for each with no cover of its own, a `words` line for each description to fix, with the new
  text where the script holds one, and "5 official Indicators: 2 with a description to fix, 5
  without their own cover, 0 fixed, 0 failed (dry run: nothing written)". `--apply` needs the
  owner's bearer in `OM_REGISTRY_TOKEN` (exit 2 without it) and sets each description it has words
  for through `PATCH …/listing`. It exits 1 while anything is left to fix, a missing cover included.
  `--audit` with `--input` prints the usage and exits 2.
- `feed-takedown`: suspending a feed's package also tells the relay `"state":"suspended"`, asks
  orange to stop and refund a sold one (`listings/<listing>/suspension`, `"refundUnused":true`) and
  mails the creator, each its own history row: "orange: suspended, 1 subscription canceled, 2
  refunds ($7.00), 2 failed", "orange: refund failed for order ord_9 (…)", "feed: suspended",
  "notice: sent suspended". Unsuspend sends `active` and `lifted` with no refund and no mail. When
  orange answers with orders remaining, the registry asks again with the same `at` and adds the
  counts ("2 refunds ($6.00)"); it stops after 20 calls and the row says "1 order not reached;
  re-run the action".
- `the-record`: `/admin/audit` shows h1 "The record" and a WHEN (UTC), WHO, ACTION, TARGET, NOTE
  table.
- `admin-json`: `GET /v1/admin/reports?status=new|closed` with an admin bearer answers
  `{"reports":[…]}`, each report with its stored `category` when it has one; another account
  answers 403 `forbidden` ("report triage is registry-admin or
  moderation only").
- `report-close`: `POST /v1/admin/reports/:report/close` with an admin bearer closes one report and
  answers `{"id","status":"closed","closed":1}`; a repeat answers `"closed":0`, an unknown id 404,
  another account 403, and no bearer on a seed-token lane 503. The report then reads
  `"outcome":"dismiss"`, `"closed_note":"closed via API"`, `closed_by` and `closed_at` under
  `?status=closed`.
- `community-queue`: `/admin/community` shows h1 "Community queue", "open N", "closed N",
  "package queue" and "the record", and a CONTENT, ACCOUNT, REPORTS, REPORTED, STATE table with
  "Reason to remove", "Remove" and "Dismiss" per row. Dismiss lands on `?status=open&done=dismiss`
  with "Recorded: dismiss.". `/admin/community/audit` shows h1 "The community record".
- `suspend`: "Suspend package" with a note and the installers' sentence lands on `?done=suspend`
  with "Recorded: suspend." and the h1 state "suspended"; the queue's "suspended N" counts it.
  Anonymous `/v1` reads, the tarball and the page then answer 403 `suspended` ("@scope/name is
  suspended by moderation: <sentence>", with `reason` and `suspended_at`), search drops the
  package, and its owner's bearer still reads it (200).
- `relay-hold`: suspending a watch shared live also tells the relay. Each of its topics gets `PUT
  <ALERT_TOPICS_URL>/<topic>/moderation` with `{"state":"suspended","reason":"<the installers'
  sentence>","via":"suspend","at"}`, and lifting it sends `"state":"active","via":"unsuspend"` with
  a null reason. The record gains a second row, action `relay`, "relay: 1 topic suspended", beside
  the `suspend` row. While it is held `GET …/follow` answers 401 to an anonymous reader. From source
  (`relayTakedown` in `src/server/routes/moderation.ts`), a ban does the same for every shared watch
  of the account, and a relay that does not answer is recorded and never blocks the action.
- `held-for-review`: with `OM_REGISTRY_SCOPE_REVIEW=on`, the queue opens with "Held for review N":
  see [Scope review](./scope-review.md).
- `community-remove`: the queue row's "Remove" posts `POST /admin/community/moderate` (form:
  `csrf`, `action` of `remove`, `restore` or `dismiss`, `subject=comment` or `review`, `id`,
  `reason`, `back`). Remove without a reason answers 400 "Reason required"; with one it lands on
  `<back>&done=remove`, the package page shows "Removed by moderators." in place of the comment
  and "Comments 0", the report moves to `?status=closed`, and `/admin/community/audit` lists the
  remove with its reason. `restore` (no reason needed) lands on `&done=restore` and brings the
  comment back. A review goes through the same steps with `subject=review`: removed, it leaves the
  Reviews view and its rating. The handler is `moderateForm` in `src/community/moderation/index.ts`.
- `ban`: a case page whose package has a publisher offers "Suspend + ban publisher"
  (`action=ban`, with the hidden `account_id`). It needs the note and the installers' sentence,
  posted as `reason_shown`, and lands on `<back>?done=ban`. The reported package is then suspended
  `via: "ban"` (an anonymous read answers 403 `suspended` with the sentence; from source, so is
  every other open package of that account), the
  account's publish answers 403 `publishing_banned` ("publishing is banned for this account:
  <note>"), and `/admin/accounts/<account>` offers "Unban publisher" and "Run ban again". "Unban
  publisher" (`action=unban`, a note, no sentence) lands on `?done=unban` and lifts exactly the
  ban's suspensions; `/admin/audit` lists both (`ban` in `src/server/routes/moderation.ts`). On a
  feed's package the button records two actions, suspend then ban, so after an unban that package
  stays suspended (403) until its own "Unsuspend" (2026-12-22).
- `account-page`: `/admin/accounts/<account>` (admins only; 404 to others and for an account the
  registry holds nothing about) has the sections Facts (`#acct-facts`), Decide (`#acct-decide`:
  "Freeze publishing" or "Unfreeze publishing", "Ban publisher" or "Unban publisher" and "Run ban
  again"), Publishing name (`#acct-name`), "Packages (N)" (`#acct-packages`: columns name, reports,
  sale, state; "no sale" or the listing's status with "blocks a rename" or "does not block
  a rename"; state "open", and from source "suspended since …" or "held for review"), "Deleted names
  (N)" (`#acct-deleted`, "No deleted names." when empty) and "History on this account"
  (`#acct-history`). Freeze and unfreeze post `POST /admin/moderate` (`action=freeze|unfreeze`, a
  note, no sentence) and land on `?done=<action>` ("Recorded: unfreeze."); while frozen the
  account's publish answers 403 `publishing_frozen` ("publishing is frozen for this account:
  <note>"). Facts has no installs row (no `<dt>installs</dt>`).
- `account-username-check`: Publishing name holds a GET form to the same page with `username` ("the
  username they hold now", button "Check"); a leading `@` is dropped. With `?username=` set,
  `p.adm-verdict` says what the next publish would do, from the same decision the publish runs
  (`decidePublishingRename` in `src/scope-rename.ts`), read without writing: "The next publish under
  @<name> renames @<old> to @<name>, its packages and tarballs with it."; "“<name>” belongs to
  another account, <link to its page>, so this account's publishing name cannot follow it."; "No
  OpenMarket user is called “<name>”."; "This account already owns @<name>, so a publish under it
  needs no rename."; "@<name> is already claimed by another account, <link>, so this account's scope
  cannot move to it, and a publish under it answers 403 scope_forbidden."; "“<name>” has no
  publishing-name form …"; "@om is reserved and unclaimed, … a publish under it answers 403
  scope_reserved …"; "This account owns 2 scopes (@a, @b), and a rename moves only an account's one
  scope …"; "This account owns no scope, so there is nothing to rename: its first publish under
  @<name> claims it."; and "A publish under @<name> answers 409 sale_backed_scope: … Blocking:
  @sellerco/hosted (live, listing lst_9). The rename runs once none of these sales is live or
  paused." A frozen or
  banned account's verdict starts "Publishing is frozen for this account, so a publish answers 403
  publishing_frozen before any rename. Once publishing reopens: …" (`publishing_banned` for a ban).
  When tharamine's lookup fails the page answers 503 with "The username lookup did not answer, so
  the verdict is unknown: …"; on a registry without the direct tharamine topology it reads "The
  username lookup is not available on this registry (it needs the direct tharamine topology)".
- `rank-board`: `PUT /v1/admin/rank-board` with an admin bearer and exactly
  `{"week":<W>,"popular":[…],"trending":[…],"paid":[…]}` (each a list of `@scope/name`) answers 200
  `{"stored":true,"week":<W>}`. The live week is `W = floor((now - 2024-01-01T06:00Z) / 7 days)`
  (`rankWeek`). The same process reads it at once: `/v1/search?rank=popular` puts the board's
  Popular name first with `"ranked_in":["popular"]` and `"popular_rank":1`, `rank=trending` puts
  its Trending name first, `/v1/store/front` `community.tabs.trending.total` goes from 0 to 1, and
  the package summary's `standing.popular.state` reads `listed`
  ([Owner lifecycle](./owner-lifecycle.md) `standing`). Refusals: an account outside
  `OM_REGISTRY_ADMIN_ACCOUNTS` 403 `forbidden` ("the rank board is registry-admin only"), no
  bearer on a seed-token lane 503 `verifier_not_configured`, a service key without
  `X-OM-Account-Id` 400 ("'X-OM-Account-Id' is required with a service key"), and an extra key, a
  missing list, a repeated name or a name that is not `@scope/name` 400 `invalid_rank_board`
  (`parseBoard` in `src/server/rank-order.ts`, `storeRankBoard` in
  `src/server/routes/rank-door.ts`). From source, a service key or a chart web token with an
  account id is 403 too, and a registry with no board store answers 503 `rank_board_unavailable`.
  `/metrics` labels the door `path="/v1/admin/rank-board"`.

## How to get to it (user POV)

- An admin opens `/admin/reports`, or `/admin/community` for reviews and comments.
- From a case or a queue, the publisher's link opens `/admin/accounts/<account>`; type the username
  the person holds now into Publishing name and select "Check".
- From a queue row, "open" leads to the case.

## Driving it with control-om-registry

Preconditions:

- A lane with SSO, `OM_REGISTRY_ADMIN_ACCOUNTS=acct-dev` and the seed tokens; add
  `OM_REGISTRY_COMMUNITY=1` for the community queue. A browser signed in through SSO as the
  identity whose `userId` is `acct-dev`
  ([Sign-in and the account page](./sign-in-and-account.md) `sso-sign-in`).
- A package published and reported: the JSON door in [Report a package](./report-a-package.md)
  with a distinct `cf-connecting-ip`. For the community queue, a comment reported from the package
  page ([Community](./community.md)).
- `$CR doctor` passes.

- **Queue.** `$CR browser open $O/admin/reports`; the row names the package and the report's
  details. Save the pair. `curl -s -o /dev/null -w '%{http_code}' $O/admin/reports` reads 404 for
  an anonymous caller.
- **JSON.** `curl -sS "$O/v1/admin/reports?status=new" -H 'authorization: Bearer dev-token'` lists
  the report; with `other-token` it answers 403.
- **Case and dismiss.** Click the row's "open" link, fill "Note (required, for the record)", click
  "Dismiss". Second view: `?status=new` answers `{"reports":[]}`, `?status=closed` lists the
  report, and `/admin/audit` shows the dismiss with the note. The package page still answers 200.
- **Suspend.** Report a package nothing else uses, open its case, fill the note and the sentence,
  click "Suspend package". Second view: an anonymous `GET /v1/packages/<scope>/<name>` answers 403
  `suspended` with the sentence.
- **Community.** `$CR browser open $O/admin/community`, click "Dismiss" on the comment's row.
  Second view: "open 0", "closed 1", and `/admin/community/audit` lists the dismiss. The comment
  still shows on the package page.
- **Remove and restore.** On a freshly reported comment, fill "Reason to remove" and click
  "Remove". Second view: the anonymous package page shows "Removed by moderators." and not the
  comment's text, and `/admin/community/audit` lists the reason. Then post `action=restore` for
  the same `id`; the comment is back.
- **Ban.** Report a package of `other-token`'s account (never `acct-dev`'s), open its case, fill
  the note and the sentence, click "Suspend + ban publisher". Second view: an anonymous read of
  that package answers 403 `suspended`, and a publish with `other-token` answers 403
  `publishing_banned`. Unban from `/admin/accounts/<account>` before any later drive needs that
  account; the package reads 200 again.
- **Username check.** Boot a lane with `THARAMINE_INTERNAL_URL` at a Bun stub and any
  `THARAMINE_INTERNAL_SERVICE_KEY` (the direct topology; it also needs the SSO identity envs, and
  SSO needs `OM_REGISTRY_CHART_APP_URL`). The stub answers
  `GET /api/v2/internal/packages/read/user-by-username/<name>` with `{"user_id","username"}`, a
  miss with 404 `{"tag":"user_not_found"}`, and an outage with 500; give
  `GET …/read/member-tokens/<id>` `{"tokens":[]}`. Publish `@oldscope/thing` with a third seed
  token (`acct-x`) and `@acme/claim` with `dev-token`. Signed in as the admin, read
  `/admin/accounts/acct-x?username=<name>` for a name the stub gives to `acct-x` (rename), to
  another account, to no one, to `oldscope` (already owned), to `acme` (claimed by `acct-dev`),
  and one it answers 500 for (503). Second view of the freeze: post `action=freeze` with the
  Decide form's `csrf`, re-read the check (the frozen prefix), publish with the third token (403
  `publishing_frozen`), then post `action=unfreeze` ("Recorded: unfreeze.") and publish again
  (200). On a lane without the tharamine envs the check reads "not available".
- **Username verdicts.** Let the `user-by-username` stub answer the account's own id for `has space`,
  `om`, a name it already owns and an unclaimed name. Publish under a second scope for the
  several-scopes verdict. For the sale one, publish an Indicator with `"execution":"hosted"` under an
  account with one scope and `PUT $O/v1/commerce/package-sale` with the `orange` key and
  `{"package","seller_account_id","provider":"stripe","listing_id":"lst_9","status":"live","pricing":{"model":"one-time","one_time_usd":5}}`;
  an Indicator that is not hosted answers 409 `not_hosted`. For the no-scope verdict, freeze and
  unfreeze an account that owns nothing, which gives it a page.
- **Rank board.** Compute the week, e.g.
  `W=$(( ($(date +%s) - $(date -u -j -f %Y-%m-%dT%H:%M 2024-01-01T06:00 +%s)) / 604800 ))`, then
  `curl -sS -X PUT $O/v1/admin/rank-board -H 'authorization: Bearer dev-token' -H 'content-type: application/json' -d "{\"week\":$W,\"popular\":[\"@acme/vol-bands\"],\"trending\":[\"@acme/vol-bands\"],\"paid\":[]}"`
  reads `{"stored":true,"week":…}`. Second view: `GET $O/v1/search?kind=wrun-indicator&rank=popular`
  lists `@acme/vol-bands` first with `"ranked_in"`, and its summary's `standing.popular.state` is
  `listed`. Then the refusals with `other-token`, no bearer and a body with an extra key.
- **Feed staff.** Boot with SSO, `OM_COMMERCE=1`, `FEEDS_RELAY_ORIGIN`, `ALERT_TOPICS_SERVICE_KEY`,
  `OM_REGISTRY_STAFF_NOTICE_WEBHOOK` and `OM_REGISTRY_ORANGE_URL` at one stub; the log reads `feed
  staff ON (store memory, orange legs on, staff notice on, events roster tharamine)`. The stub
  answers `PUT /api/v2/feed-moderation/<scope>/<name>` with the state it was sent
  (`{"state","at","check_state"}`), and under `/api/v1/internal/marketplace/` `creator-notices` with
  `{"sent":true}`, `listings/<id>/suspension` with counts and `failures`, `listings/<id>/review`,
  `listings/<id>/sales-hold` and `sellers/<id>/payout-hold` with `{}`, and
  `listings?pendingReason=staff_review`. Send a `check_held` event, then post each verb to
  `/admin/moderate` with the page's `csrf`, `note`, `back`, the target (`feed`, `listing`,
  `account_id` or `package`) and `reason_shown`. Second view: the stub's log and the history rows.
- **Operator scripts.** Only against a lane's own throwaway database (README "A Mongo lane"), never
  a shared one. With packages published on the lane, run `OM_REGISTRY_MONGO_URL=<lane url>
  OM_REGISTRY_MONGO_DB=<lane db> bun scripts/admin/recent.ts 5` from the driven worktree, then
  `demand.ts` and `census-kinds.ts`. For the backfill, unset `first_published_at` on one package
  row, run `backfill-first-published.ts`, the same with `--apply`, and once more. Second view: the
  package's summary carries `first_published`.
- **Official audit.** On a lane whose `@om-core` holds a few Indicators published through the mirror
  door, one with "kScript" in its description under a name in the script's `LISTING_WORDS`, run the
  script with `--audit --registry $O`, then with `--apply` and `OM_REGISTRY_TOKEN=dev-token`. Second
  view: the package's summary serves the new description. Never point it at a shared registry with
  `--apply`.

## Gotchas

- The feed staff surface follows `FEEDS_RELAY_ORIGIN` alone: without it the queue has no feed tables
  and each staff verb answers 400 "Unknown action".
- The relay's echo must name the state it was sent. An echo with another state counts as not landed
  and answers 502 (from source).
- A freeze or refusal mails nobody when the registry knows no owner: the history reads "notice:
  skipped (owner unknown)". The owner is the scope's, else the one an event named.
- Admin pages answer 404, not 403, to anyone outside `OM_REGISTRY_ADMIN_ACCOUNTS`, signed in or
  not.
- A dismissed report leaves the package live; only suspend changes what installers see. Never
  suspend a fixture other guides still use.
- The queue reads the lane's memory, so it empties when the lane stops.
- The board door needs no community or commerce env, only the admin roster; the lane itself needs
  `OM_REGISTRY_RANK_KEY` to boot. From source: without `OM_REGISTRY_MONGO_URL` the board lives in
  the process (`MemoryRankBoardStore`), so a restart starts with no board. A board stored more
  than 21 days ago is ignored (live 2026-12-28 on a Mongo lane; `BOARD_MAX_AGE_MS` in
  `src/server/rank-order.ts`).
- A banned or frozen publisher reads the moderator's note, not the installers' sentence: "publishing
  is banned for this account: <note>". The product's docs say so, so write the note for the
  publisher to read.
