# Scope review

A package that declares a permission scope of the `money` or `arming` tier (it trades money, spends
the wallet, runs scripts, installs or publishes packages, or reads a stored credential) is held for
the registry's review when it is published. While it is held, only its owner and the registry admins
can see or install it: everyone else gets a refusal that names the scope, or the page a missing
package gets. An admin approves it, which lists it, or denies it with a sentence for installers,
which takes it down. Approved scopes stay approved; a later version that adds a new one is held
again.

Re-driven 2026-12-28 on openmarket-registry `0547318a` (three commits since `579e9af6`; fresh
detached worktree, Bun 1.3.14; HTTP only, because Aside reported a newer CLI; the 2026-12-27 lanes):
the same scope again. It corrected what a stranger's browser reads at a held package: the same HTML
404 page as a missing one.
Re-driven 2026-12-27 on openmarket-registry `579e9af6` (the same tree as 2026-12-26; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside reported a newer CLI; lanes 18144 and 18146 on one
Mongo database, the second restarted with the switch off): proved for the first time, a hold kept in
Mongo, read by a second process and still in force with the switch off, and what an admin can do
then.
Re-driven 2026-12-26 on openmarket-registry `579e9af6` (one commit since `364d63cd`; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside could not connect and also reported a newer CLI; lane
18176): proved for the first time, `denial-lifted`.
Re-driven 2026-12-24 on openmarket-registry `3c5d19fc` (the same tree as 2026-12-23; fresh detached
worktree, Bun 1.3.14; HTTP; lane 18100): proved for the first time, a scope declared in the agent's
manifest with no engine, and the entitlement's verdict on a held package. From source, corrected
what the admin form answers with review off. Not driven: the Mongo store and a stored hold with the
switch off.
Re-driven 2026-12-17 on openmarket-registry `25a32e59` (the same product tree as 2026-12-16; fresh
detached worktree, Bun 1.3.14; HTTP only, because Aside still reported a newer CLI,
2.26.1215.1717 over the installed 1.26.1126.1735; lane 18176): `net:*` is held, which the last
passes had missed, `net:*.example.com`, `net:api.example.com` and `watches:*` are not, and an approve
with no note is refused.
Re-driven 2026-12-12 on openmarket-registry `4da4467b` (one CI-only commit since `fc9fa4bf`; `src/`
unchanged; fresh detached worktree, Bun 1.3.14; HTTP only, with Bun `fetch` scripts, because Aside
still reported a newer CLI, 2.26.1210.2014 over the installed 1.26.1126.1735; lane 18164): a
`money:trade` hold (403 `under_review` anonymous and for another account, the owner's 200, left out
of search), the owner's banner, approve and deny from the queue, and the audit.
Re-driven 2026-12-11 on openmarket-registry `fc9fa4bf` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts, because Aside still reported a newer CLI; lane 18164 with scope
review, bundle engines, the community and SSO): the held read (403 `under_review` anonymous and for
`other-token`, 200 for the owner), its absence from search, the owner's "Under review" banner,
approve and deny posted as the admin page's `/admin/moderate` form, the approved read and
`review_approve` on `/admin/audit`.
Re-driven 2026-12-10 on openmarket-registry `f87db906` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts; no browser, since Aside still reported a newer CLI). Lane 18164: a
bundle-engine agent whose tool may add `money:trade` held on publish, 403 `under_review` for another
account, the owner's page, and the held section of `/admin/reports` naming `money:trade`. Approve,
deny and the re-hold were not re-driven.
Re-driven 2026-12-09 on openmarket-registry `caeca839` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts and no browser, because Aside reported a newer CLI and the update is
the operator's call; lane 18164 restarted with scope review on, an SSO admin session): holds for
`money:trade` and `secret:binance`, a tier-3 tool unheld, the held reads (403 `under_review`, owner
200), search leaving it out, the anonymous page equal to a missing name, the owner's banner, another
session's 404, the queue ("Held for review 3"), approve and deny posted as the row's form
(`action=review_approve` or `review_deny`, `note`, `reason_shown`), the audit, the re-hold on
`wallet:execute` and the 409 for a package that is not held.
Re-driven 2026-12-08 on openmarket-registry `3859a2f2` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lane 18164): holds for `money:trade` and `secret:binance`, the held reads, tarball
and search, the held page matching a missing name, a tier-3 tool unheld, the owner's banner, the
queue ("Held for review 3"), approve and deny with their reads and audit rows, the re-hold on
`wallet:execute`, and the not-held 409.
Re-driven 2026-12-07 on openmarket-registry `52176278` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lane 18134): holds for `money:trade` and `secret:binance`, a tier-3 tool not held,
the held reads and tarball, search, the banner, the queue ("Held for review 3"), approve, deny
(`suspended` with the sentence), `/admin/audit`, the re-hold on `wallet:execute` and the not-held
409.
Re-driven 2026-12-06 on openmarket-registry `5c7fcfd1` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lane 18134 with the community, the key door, bundle engines and scope review on):
three held engine agents (two for `money:trade`, one for `secret:binance`) and an unheld
`research:run` one; anonymous and other-account reads 403 `under_review`, the owner's 200, the
version and tarball 403, search leaving them out, the held page byte for byte the missing page's
JSON 404, the owner's banner, the queue's "HELD FOR REVIEW 3", "Approve" (then 200 and in search)
and "Deny and take down" (then 403 `suspended` with the sentence), `/admin/audit` with both, and the
re-hold: 1.0.1 with the same tool stays readable, 1.0.2 adding `wallet:execute` answers 403
`under_review` naming it. The rest of the scope below was last driven on the date it names.
Last verified 2026-12-03 on openmarket-registry `83624184` (fresh detached worktree, Bun 1.3.14,
lane 18152 with `OM_REGISTRY_COMMUNITY=1 OM_REGISTRY_KEY_LOGIN=1 OM_REGISTRY_ADMIN_ACCOUNTS=acct-dev
REGISTRY_WRUN_KINDS=on OM_REGISTRY_ENGINE_BUNDLE=on OM_REGISTRY_SCOPE_REVIEW=on` and both seed
tokens). Scope: two bundle-engine agents whose tool may add `money:trade`, held on publish (the
contracts 5.81.0 tier fix), and a `research:run` one that is not; the anonymous, other-account and
owner reads of the package, its version and its tarball; search; the anonymous page; the owner's
"Under review" banner; the admin queue's "Held for review 2"; "Approve" with its record and the
package then public and searchable; "Deny and take down" with the package then suspended and listed
under `/admin/reports?status=suspended`; a 1.0.1 with the approved scope (not held) and a 1.0.2 that
adds `wallet:execute` (held again); an approve for a package that is not held (409). Limitations: a
held package's entitlement verdict, another account's signed-in page, a plain agent-plugin whose
`plugin.json` declares the scope without an engine, `secrets:read` (a `secret:<name>` scope was
driven 2026-12-05), the Mongo store and the switch turned off over a stored hold were not driven.

## Sub-features

- `review-switch`: `OM_REGISTRY_SCOPE_REVIEW` is a strict word (`on`, `off` or unset; any other
  value stops the boot). On, the boot log prints `registry: scope review ENABLED
  (OM_REGISTRY_SCOPE_REVIEW=on)`. Off, a stored hold still withholds its package (403 `under_review`
  to a reader, the banner for its owner), but `/admin/reports` has no "Held for review" section and
  "Approve" posted by hand answers an HTML 400 "Unknown action", so nobody can lift the hold until
  the switch is on again (see the README product gaps). From source, no new hold is set while it is
  off, and the chart's `scopeReview` value sets it on the internal face only.
- `review-scopes`: the reviewed scopes are the ids whose tier floor is `money` or above in
  `@openmarket/contracts/package-scopes`, compared with contracts' `atLeast` (`REVIEW_TIER_FLOOR`):
  `packages:install`, `packages:publish`, `scripts:run`, `secrets:read`, `net:*` (`money`),
  `watches:arm`, `money:arm`, `money:trade`, `wallet:execute` (`arming`), and every stored key
  `secret:<name>` whatever its contracts tier (`needsReview`, since `0d97aa36`). Contracts 5.81.0
  names the tiers where it gave numbers; the registry before `27ab72ec` compared a name with 4 and
  held nothing. They count from the manifest's declared scopes (required or optional) and from every
  engine tool's `scopes.base` and `scopes.mayAdd` (`reviewScopesOf` in `src/agents/review-hold.ts`).
  `net:*` is a scope of its own ("it talks to any website (net:*)") and is held; a narrower
  `net:*.<domain>` or `net:<host>` is not. A wildcard such as `watches:*` never counts. A manifest
  alone is enough: an agent with no engine whose `extensions["com.openmarket.chat"].scopes.required`
  is `["money:trade"]` is held, and one that asks for `market:read` is not. While held,
  `…/entitlement` answers 403 `under_review` for another account and `"allow":true` for the owner.
- `held-reads`: a held package leaves search, for its owner's bearer too. Anonymous and
  other-account reads of `/v1/packages/:scope/:name`, `…/:version` and the tarball answer 403
  `under_review`: "@scope/name is held for registry review: it places, changes and cancels orders
  on your accounts (money:trade)" and "the registry team reviews this reach before anyone but the
  publisher can install it", with `scopes` and `held_at`. A stored key reads "it uses your binance
  key (secret:binance)". The owner's bearer reads all three (200).
- `held-page`: the package page answers an anonymous visitor and another signed-in account the
  same 404 an unknown package gets, byte for byte. The owner sees the page under a status banner
  (from source, an admin who does not own it sees it too): "Under review: this package places, changes and cancels orders on your accounts
  (money:trade). It is not listed or installable by others until the registry approves it." For a
  stored key: "Under review: this package uses your binance key (secret:binance). …"
- `held-queue`: `/admin/reports` opens with h2 "Held for review N" ("Packages that declare a tier-4
  or higher permission scope no admin approved. …") and a PACKAGE, SCOPES, HELD table. Each row
  has a scope pill, the textbox "note for the record", "Approve", and a "Deny…" disclosure with the
  textbox "sentence installers read" and "Deny and take down". The note belongs to both buttons.
- `review-approve`: "Approve" lands on `/admin/reports?done=review_approve` with "Recorded:
  review_approve.". The package is then public: anonymous reads and the page answer 200 and search
  names it. `/admin/audit` records "review_approve @scope/name <note>; scopes: money:trade". With
  an empty note it answers 400 "Note required" and the package stays held.
- `review-deny`: "Deny and take down" lands on `?done=review_deny` with "Recorded: review_deny."
  and "suspended N" counts it. Anonymous reads and the page then answer 403 `suspended` ("… is
  suspended by moderation: <sentence>"), the owner still reads it, and the record reads
  "review_deny @scope/name <note>; scopes: money:trade Installers told: “<sentence>”".
- `re-hold`: after an approval, a new version with the same scopes publishes unheld. A version
  that adds a scope no admin approved is held again, and the refusal and the queue name only the
  new scope ("it spends from your om wallet (wallet:execute)").
- `denial-lifted`: lifting a denial does not approve the package. `action=unsuspend` on
  `/admin/moderate` with a note lands on `?done=unsuspend`; the package then answers 403
  `under_review` again and is back under "Held for review". With no note it answers 400 and nothing
  changes.
- `not-held`: an approve or deny for a package that is not held answers 409 with the HTML page
  "Action refused" (from source, the JSON code is `not_held`).

## How to get to it (user POV)

- A publisher runs `om publish` for a package whose tools or manifest reach for a high-tier scope;
  the publish succeeds, and the package page shows them the "Under review" banner.
- An admin opens `/admin/reports` and works the "Held for review" section.

## Driving it with control-om-registry

Preconditions:

- A lane with `OM_REGISTRY_SCOPE_REVIEW=on OM_REGISTRY_ENGINE_BUNDLE=on
  OM_REGISTRY_ADMIN_ACCOUNTS=acct-dev`, SSO ([Sign-in](./sign-in-and-account.md) `sso-sign-in`,
  with an identity whose `userId` is the admin account) and both seed tokens; add
  `OM_REGISTRY_COMMUNITY=1` so the agents are public once approved. `$CR doctor` passes.
- A held fixture: `withEngineTools(engineAgentFolder("@acme/sweep-trader"), [{name:"sweep_params",
  scopes:{base:["market:read"], mayAdd:["money:trade"]}}])` from `test/agent-fixtures.ts`,
  published with `agentFolderTarball(folder)` and `dev-token` (200). A second one under another
  name for the deny. `TRADER` in `test/scope-review.test.ts` is the model; `mayAdd:["research:run"]`
  is a tier-3 tool that publishes unheld. A stored key: the same folder named `@acme/sweep-secret`
  with `scopes:{base:["market:read","secret:binance"]}` is held for `secret:binance`.

- **Reads.** `curl -sS $O/v1/packages/acme/sweep-trader` (403 `under_review`), the same with
  `-H 'authorization: Bearer other-token'` (403) and `dev-token` (200); repeat for `…/1.0.0` and
  `/tarballs/acme/sweep-trader/1.0.0.tgz`. `GET /v1/search?kind=agent-plugin` leaves it out.
  `diff <(curl -s $O/@acme/sweep-trader) <(curl -s $O/@acme/no-such)` is empty.
- **Banner.** Sign in as `dev-token` with `next=/@acme/sweep-trader`; `snapshot -c` shows the status
  text "Under review: …". Save the pair. Signed in as `other-token`, the page is 404 "Page not
  found".
- **Queue and approve.** `$CR browser open $O/admin/reports`, save the pair, fill the first row's
  "note for the record" by its ref and click its "Approve". Second view: the anonymous read
  answers 200, search names it, and `/admin/audit` lists `review_approve`.
- **Deny.** On the other row click the "Deny…" text, fill that row's "note for the record" and
  "sentence installers read" by their refs, click "Deny and take down". Second view: the anonymous
  read answers 403 `suspended` with the sentence, and `/admin/reports?status=suspended` lists it.
- **Re-hold.** Publish 1.0.1 of the approved package with the same tool (anonymous read 200), then
  1.0.2 whose `mayAdd` adds `wallet:execute` (403 `under_review` naming `wallet:execute`, and the
  queue shows "Held for review 1").
- **Not held.** From the signed-in admin page, an `eval` that posts the form fields (`csrf` from
  the page, `package` of an unheld package, `note`, `action=review_approve`) to `/admin/moderate`
  reads 409.
- **Switch off with a hold stored.** On a Mongo lane (README "A Mongo lane") publish a held package,
  `$CR down`, and start the lane on the same database with `OM_REGISTRY_SCOPE_REVIEW=off`. Read the
  package as `other-token` (403 `under_review`), open its page as the owner, and post
  `action=review_approve` to `/admin/moderate` as the admin (400).

## Gotchas

- The JSON door takes only `status=new` or `closed`: `GET /v1/admin/reports?status=suspended`
  answers 400 `bad_request` ("'status' must be new or closed"). Read suspended packages on the
  admin page.

- "Deny and take down" sits in the same form as "Approve", and the form's "note for the record"
  is required. A deny with only the sentence filled is stopped by the browser and nothing is
  recorded; fill both.
- The held package's page 404 is the one an unknown package gets: "Page not found" to a browser, the
  same JSON body to a caller that does not ask for HTML. Neither says that the package exists.
- From source (`reviewHoldAfter` in `src/server.ts`), a hold is per package, not per version: a
  standing hold keeps its scopes and adds each new version's unapproved ones.
- Engine fixtures need `OM_REGISTRY_ENGINE_BUNDLE=on` ([Publish a package](./publish-a-package.md)
  `agent-engine`); without it the publish is refused before any hold.
- Every `/admin` page answers 404 to anyone outside `OM_REGISTRY_ADMIN_ACCOUNTS`
  ([Admin moderation](./admin-moderation.md)).
