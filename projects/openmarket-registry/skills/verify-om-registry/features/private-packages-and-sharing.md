# Private packages and sharing

An Indicator's owner can make it private and choose who gets it: grant an account by hand from the
package page or the API, hand out an invite link that either asks for approval or lets people
straight in, or mint an access key for a bot that manages the list. An Indicator that runs hosted
can also go to a whole clan, whose members read it while they belong. People with access read and
install the package; everyone else gets nothing. Someone the owner removes stays out: an old invite
link does not let them back in. The owner also edits the listing's name and description. No reader,
the owner included, learns how many people saw the Indicator: the seen mark is kept for shipped apps
and counts nothing, and the reach reads are gone.

Re-driven 2026-12-29 on openmarket-registry `38ba492d` (two commits since `0547318a`; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside reported a newer CLI and could not connect; lane
18124): the 2026-12-27 scope again, and proved for the first time, the words `listing-edit` refuses
and `already_has_access`.
Re-driven 2026-12-27 on openmarket-registry `579e9af6` (the same tree as 2026-12-26; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside reported a newer CLI; lane 18164, booted with one
grant long expired): proved for the first time, `access-sweep` removing a row and `member-renew`.
Not driven: a grants batch row other than `not_found`, since no route writes an alias.
Re-driven 2026-12-26 on openmarket-registry `579e9af6` (one commit since `364d63cd`; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside could not connect and also reported a newer CLI; lane
18160): proved for the first time, `ask-ignored`.
Re-driven 2026-12-25 on openmarket-registry `364d63cd` (14 commits since `3c5d19fc`; fresh detached
worktree, Bun 1.3.14; HTTP; lane 18160 again and the 18172 lane): proved for the first time,
removing a member from a group.
Re-driven 2026-12-24 on openmarket-registry `3c5d19fc` (the same tree as 2026-12-23; fresh detached
worktree, Bun 1.3.14; HTTP; lane 18160): proved for the first time, a clan on a priced Indicator,
five clans on one, `sale-access`, and an executor's tarball read while tharamine does not answer.
Re-driven 2026-12-23 on openmarket-registry `3c5d19fc` (the removal record and clan shares; fresh
detached worktree, Bun 1.3.14; lane 18160 with SSO, share notices and one Bun stub on 18162 for
tharamine's `member-tokens`, `clan-share` and `user-by-username` reads and its notify doors; because
Aside's daemon listened but answered nothing, the browser steps ran on `agent-browser`): proved for
the first time, `removed-stays-out`, `sweep`, `clan-share`, `clan-reads`, `access-unavailable` and a
bought row's `commerce_grant`; the owner's Access panel in a browser, with a grant and a revoke
clicked and read back by the grantee's bearer. The 2026-12-20 lanes ran again too; the old join
recipe failed there, because a removed person can no longer join, and is corrected below. Not
driven: the real tharamine, two replicas racing, the Mongo store, and a removal older than the
removal records.
Re-driven 2026-12-20 on openmarket-registry `f02f15fd` (the same tree as 2026-12-19; fresh detached
worktree, Bun 1.3.14; the 2026-12-19 lanes and scripts again, HTTP only, because Aside still
reported a newer CLI, 2.26.1218.1125 over the installed 2.26.1215.1717; lane 18148 for the new
checks): the 2026-12-19 scope with the same results, and proved for the first time a grant with
`until` and its expiry, the access batch's 500-item cap, and the grants batch's 50-alias cap. Not
driven: a grants batch row other than `not_found`, and the access sweep's removal of rows expired
more than 7 days ago.
Re-driven 2026-12-18 on openmarket-registry `106a0dfb` (fresh detached worktree, Bun 1.3.14; the
2026-12-17 lanes again with `OM_REGISTRY_RANK_KEY`, HTTP, and Aside's REPL for the browser steps):
on lane C2 (18180), `POST …/seen` answering 200 `{"recorded":true}` with `cache-control: no-store`
for another account twice and for the owner, a watch pack 422 `seen_unsupported_kind`, a service
key 403 `owner_only`, no bearer 503 `verifier_not_configured`; `GET …/reach` and
`GET /v1/me/reach` answering 404 `not_found` for owner, other and a service key; a lane left with
`OM_REGISTRY_REACH=on` logging that the name is retired. The 2026-12-17 scripts passed again
(personal links with claim, expiry and delete, grants, the Access API). Not driven: the owner's
Access panel in a browser.

Re-driven 2026-12-17 on openmarket-registry `25a32e59` (the same product tree as 2026-12-16; fresh
detached worktree, Bun 1.3.14; HTTP only, because Aside still reported a newer CLI,
2.26.1215.1717 over the installed 1.26.1126.1735; lane 18172): proved for the first time,
a personal link's claim, second claim, expiry and delete, and the Access API's refusal of a watch
pack; the owner table's column names corrected.
Re-driven 2026-12-15 on openmarket-registry `7ddf6303` (two commits since `4da4467b`; neither
touches these doors; fresh detached worktree, Bun 1.3.14; HTTP only, because Aside still reported a
newer CLI, 2.26.1213.1715 over the installed 1.26.1126.1735; lane 18172 with the 2026-12-14 lane A
env): the 2026-12-14 scope again, plus for the first time a group's reads (members, packages, the
cross-group member search), rename with its 409, 404 and 400, delete and its second 404, the
events for both; the owner's access keys at `/v1/me/access-keys` (mint, list, the package's own
key list, patch, delete, every refusal); and `…/access/batch` (add, remove, the public package's
`not_invite_only`, a bad shape, another account's 403).
Re-driven 2026-12-14 on openmarket-registry `4da4467b` (`src/` unchanged since the 2026-12-12 pass;
fresh detached worktree, Bun 1.3.14; HTTP only, because Aside still reported a newer CLI,
2.26.1210.2014 over the installed 1.26.1126.1735; lane 18172 with the 2026-12-12 lane A env; lane
18180 restarted with `OM_REGISTRY_REACH=on`): the 2026-12-12 scope, plus for the first time the
owner's groups (create, 409, reserved 400, member add, unknown 404, the list's count, the events), a
group grant on a watch pack and its missing-group 404, the personal links' salt (stable, 422 public,
422 watch pack, 403 other), batch and CSV, the grant events and their 403, and the grants batch
(bearer 403, service key `not_found`). Reach: the seen marks, the owner's read and another account's
403, and `/v1/me/reach` answering another account 200 with no packages and a service key 403; the
`seen-and-reach` text below was corrected.
Re-driven 2026-12-12 on openmarket-registry `4da4467b` (one CI-only commit since `fc9fa4bf`; `src/`
unchanged; fresh detached worktree, Bun 1.3.14; HTTP only, with Bun `fetch` scripts, because Aside
still reported a newer CLI, 2.26.1210.2014 over the installed 1.26.1126.1735; lane 18160): private
(anonymous 404), a grant and the grantee's read; run access (owner 204, another account 403
`not_entitled`, a missing package 404 `not_found`, a public row 204 with no bearer); on a fresh
private Indicator, ask mode (mint, the card, a wrong code 404, the request, the owner's lists, the
approve with its grant), the revoke through `DELETE …/access/id:<account>`, join mode joining
through the card, and rotation.
Re-driven 2026-12-11 on openmarket-registry `fc9fa4bf` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts, because Aside still reported a newer CLI; lane 18160): private
(anonymous 404), a grant and the grantee's read, and public again. Not re-driven: the panel, access
keys, invites, listing edits, reach and run access.
Re-driven 2026-12-10 on openmarket-registry `f87db906` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts; no browser, since Aside still reported a newer CLI). Lane 18160: run
access on a private Indicator (403 `not_entitled`, the owner's 204, an unknown name's 404), a grant
through the API, then 204 and the private tarball (200) for the grantee. The panel, invites and the
hub were not re-driven.
Re-driven 2026-12-09 on openmarket-registry `caeca839` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts and no browser, because Aside reported a newer CLI and the update is
the operator's call; lanes 18160 and 18168): private reads, run access (204, 403, 204, 404, 503),
entitlement, grants, the owner page's Access panel with its grant and revoke posted as the panel's
forms, the 404 for another signed-in account, the Access API, access keys, an invite in ask and join
mode with rotation, the sharing hub, `skipped_disabled`, a listing edit and its refusals, seen marks
and reach, and one share notice sent with share notifications on.
Re-driven 2026-12-08 on openmarket-registry `3859a2f2` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lanes 18160 and 18168): private (anonymous 404, another account 403), the grants
door with the summary and tarball, the owner's panel (Revoke, then "Grant access"), the Access API,
an access key (200, 403 `insufficient_scope`, 401 after delete), ask mode with its request and
approval, join mode, rotation, run access (204, 403, 404, 204), a listing edit read back, seen marks
and reach, and share notifications on (`share_notice_sent` 1, the stub's `notify/package-share`).
Re-driven 2026-12-07 on openmarket-registry `52176278` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lanes 18130 and 18138): private (404 anonymous, 403 for another account), a grant
through the API and through the panel in the browser (grant and revoke), run access (204, 403, 204
with a grant), the Access API, an access key (200, 403, 401), an ask-mode invite (card, a wrong
code's 404, the request, the approval), join mode, rotation and the old code's 404, the sharing
reads, a listing edit, seen marks and reach, and share notifications off (`skipped_disabled`) and on
against a stub door (`share-notify`, proved for the first time).
Re-driven 2026-12-06 on openmarket-registry `5c7fcfd1` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lanes 18130 and 18134): private (the anonymous page 404, another account's summary
403), run access for the owner (204), another account with no grant (403 `not_entitled`), a public
package with no bearer (204) and `acme/no-such` (404), the grants door with the summary and tarball
200, the owner's panel: "Grant access" for `acct-other` (summary 200) and "Revoke" ("No grants yet;
only you can see it.", summary 403), the Access API's PUT and DELETE, a package access key (200 on
its access read, 403 `insufficient_scope` on the summary), an invite link in ask mode, public again,
a listing edit read back from the summary, and seen marks with the reach read. The rest of the scope
below was last driven on the date it names.
Last verified 2026-12-03 on openmarket-registry `83624184` (fresh detached worktree, Bun 1.3.14,
lane 18150, which carried the seed tokens `dev-token` and `other-token`, Indicators, the guide,
watch packs, live-series feeds against a relay stub, the key door, admin, reach, the service keys
and the connector fixtures at once). Scope: private visibility for anonymous and a non-entitled
bearer; the grants door and the tarball under a grant; the page's Access panel, its Revoke and its
"Grant access" form; the Access API; a package access key; an invite link in ask mode with a request
and its approval, in join mode, and rotated, with the old code's 404 once access is gone;
`/v1/me/sharing`, `/v1/me/sharing/people` and `/v1/me/sharing/activity`; listing edits through the
API with their two refusals; seen marks and the reach reads; the run-access verdict for the owner,
another account, no bearer and a missing row. Limitations: groups, personal links
(`access/links/*`), `/v1/me/access-keys`, `/access/batch`, "ignore" on a request and plans (`PUT
…/plan` needs a priced manifest) were not driven.

## Sub-features

- `private`: `PATCH /v1/packages/:scope/:name` with `{"visibility":"private"}`. Then an anonymous
  page answers 404, another account's bearer answers 403 on `…/summary`, search drops it, and the
  owner still reads it. Its tarball is served `cache-control: private, no-store`.
- `private-page-owner`: signed in as the owner, the page header gains "private", and an "ACCESS"
  section reads "Accounts with a grant can discover and install this private package." with a
  table of grants (Account, Rights, Expires) and a "Revoke" button each, then the textbox "Account
  id" and "Grant access". With no grants it reads "No grants yet; only you can see it.". "Grant
  access" with an account id adds its row ("acct-other discover, install never") and the account
  then reads the package.
- `grants-door`: `POST …/grants` with `{"account_id":"…"}` answers `{"grant":{…,"rights":["discover","install"],"source":"invite"}}`;
  the grantee then reads the summary and the tarball (200) and sees it in
  `GET /v1/me/shared-packages`. `GET …/grants` and `GET /v1/me/package-grants` list it.
- `access-api`: `PUT …/access/id:<account>` with `{}` answers
  `{"account_id","until","since","via":"invite"}`; `GET …/access` answers
  `{"people":[…],"total",…,"by_source":{…}}`; `DELETE …/access/id:<account>` answers 204 and the
  grantee is back to 403, and stays out (`removed-stays-out`). On a watch pack it answers 422
  `not_an_indicator` ("the Access API exists for Indicators only").
- `removed-stays-out`: on an Indicator, an owner's removal is remembered. It counts from `DELETE
  …/access/:subject` (204), a batch `remove`, `DELETE …/grants/:id` (`{"deleted":true,"id"}`) and
  the panel's "Revoke". The removed account's invite card then answers 200 with `"has_access":false`
  and no `joined`, in join mode too, and a personal link's claim answers 403 `removed` ("The owner
  removed your access. Ask them to let you back in."). A personal link they had joined with is gone
  (404). They may still ask (`{"state":"pending"}`). What lets them back in: approving that request,
  `PUT …/access/:subject`, a batch `add`, `POST …/grants`, the panel's "Grant access", or minting
  their removed link's `ref` again (`removeOwnerGrant` in `src/server/routes/access-api.ts`; the
  batch `add`, `POST …/grants` and the panel's form are from source).
- `sweep`: `POST …/access/batch` with `{"remove":["id:<account>"],"sweep":true}` takes the access
  away and remembers nothing, so the person may join again. A `sweep` that is not a boolean answers
  400 ("'sweep' must be a boolean").
- `access-sweep`: about a minute after boot, then once a day, the registry removes Indicator grant
  rows that expired more than seven days ago and logs `registry: access sweep removed 1 expired
  grant row(s) (expired before <time>)`. A live grant and one that expired a day ago stay
  (`src/server/access-sweep.ts`).
- `member-renew`: `PATCH /v1/groups/<label>/members/<account>` with `{"expires_at":"<date>"}` renews
  that person (200 `"renewed":true`), and `null` lets them stay for good. An empty body answers 400,
  a person who is not in the group 404 `member_not_found`, and `GET /v1/groups/events` lists
  `member-renew`.
- `clan-share`: `POST …/grants` with `{"subject":{"type":"clan","id":"<24 hex>"}}` answers
  `{"grant":{…,"subject":{"type":"group","id":"clan:<id>"},"subject_label":"Night
  Desk","rights":["discover","install"]}}`. It needs an Indicator published with
  `"execution":"hosted"` that is private or priced, and a lane on the direct tharamine topology.
  Refusals: 409 `clan_needs_protected` for one that runs in the browser ("… people who leave the
  clan would keep it; publish it as Protected …"), 422 `not_invite_only` while public, 400
  `bad_request` for a bad id, for rights other than both and for `expires_at` ("a clan's access has
  no end date"), 404 `clan_not_found`, 403 `clan_share_refused`, 503 `clan_lookup_unavailable` with
  the door down; a kind other than an Indicator is 422 `not_an_indicator` (from source). `PATCH` on
  the row answers 409 `clan_grant_fixed`; `DELETE` works, and the clan can be shared with again.
- `clan-reads`: a member reads the package, and `GET /v1/me/shared-packages` lists it with
  `"via":"tier","tier_label":"Night Desk","clan":{"id","name"}`. Anyone else's bearer gets the 403
  `not_entitled` with a top-level `"clans":[{"id","name"}]` (at most three, the newest first) and
  `no-store`. The owner's page reads "Members of Night Desk" in the Access table, and `GET
  /v1/me/sharing` counts `"clans":1` on the row. Someone who has just joined the clan was let in
  after 3 seconds; someone who left was refused by `run-access` at once. On a priced public
  Indicator a member reads 204 too, but a stranger's answer is the 402 `payment_required`, which
  names no clan.
- `access-unavailable`: when only a clan or group row could let the caller in and tharamine's
  `member-tokens` does not answer, or answers `"clans"` other than `"ok"` with no matching token,
  `…/run-access`, `…/entitlement` and an executor's version and tarball reads answer 503
  `access_unavailable` ("access cannot be checked right now; retry in a moment"), `no-store`, never
  a refusal. The owner still reads 204, and
  `om_registry_executor_reads_total{outcome="unavailable"}` counts the executor's reads.
- `bought-row`: a grant from a purchase is not the owner's to end. `PATCH` and `DELETE …/grants/:id`
  answer 403 `commerce_grant` ("this access was bought: it ends with the order, …") and the panel's
  "Revoke", still offered on that row, answers a 403 page "This access is not yours to remove".
  `DELETE …/access/id:<buyer>` answers 204 and changes nothing: the buyer still reads.
- `access-until`: `PUT …/access/id:<account>` with `{"until":"<ISO date or date-time with a
  zone>"}` grants until then. Live 2026-12-20 with an `until` 20 seconds ahead: the answer and the
  read carry it in `toISOString()` form (`…T21:59:15.000Z`), the read says `"state":"active"`, the
  list counts it in `total` and `ending_soon` and shows it under `?view=ending`, and the grantee
  reads the package. Once it passes, with no write in between: the read answers 404, `total` is 0
  and the grantee's `/v1` read answers 403. An `until` in the past answers 400 `bad_request`
  ("'until' must be in the future"; from source, the present instant too), and a date-time with no
  zone 400. In a batch a past `until`
  is refused per row as `{"subject","code":"bad_request"}`.
- `access-keys`: `POST …/access/keys` with `{"label"}` answers the key once (`"key":"omk_…"`);
  `GET …/access/keys` lists it without the secret. The key reads `…/access` of its own package,
  and any other route answers 403 `insufficient_scope`. After `DELETE …/access/keys/:id` (204) the
  key answers 401 `unauthorized`.
- `invite-ask`: `GET …/invite-link` mints
  `{"code","mode":"ask","max":null,"until":null,"joined":0}`. `GET …/invite-card?code=` as another
  account answers the card with `"has_access":false,"request_state":"none"`; a wrong code answers
  404. `POST …/access-requests` with `{"code"}` answers `{"state":"pending"}`; the owner sees it in
  `GET …/access-requests` and `GET /v1/me/access-requests`, and `POST …/access-requests/:id/approve`
  answers `{"grant":…}`. Someone who already has access, the owner included, is told so: 409
  `already_has_access` on `POST …/access-requests`.
- `ask-ignored`: `POST …/access-requests/:id/ignore` by the owner answers `{"state":"ignored"}` and
  the ask leaves their list. The asker is not told: asking again answers `{"state":"pending"}` and
  does not bring it back. A second decision answers 409 `request_not_pending` ("this ask was already
  decided"), and anyone but the owner reads 403. From source, one person may ask 20 times a day.
- `invite-join`: `PATCH …/invite-link` with `{"mode":"join","max":5}`; the invite card then joins
  the reader (`"has_access":true,"joined":true`) and `joined` counts 1. `POST …/invite-link` with
  `{"rotate":true}` mints a new code. The old code answers 404 only to a reader without access: a
  reader who still has access gets the card whatever the code (`inviteCard` checks access first).
- `sharing-reads`: `GET /v1/me/sharing` (people, a 7-day delta, a spark, connectors and
  Indicators), `/v1/me/sharing/people` (`{"people","total","ending_soon","not_joined"}`) and
  `/v1/me/sharing/activity` (an event per change, newest first: `add` for a join, `revoke` for a
  removal).
- `listing-edit`: `PATCH …/listing` with `{"display_name","description"}` answers
  `{"package","listing":{…},"resolved":{…}}`; the summary, the page and search then carry the new
  text. Another account answers 403 `forbidden`; `keywords` on an Indicator answers 422
  `invalid_listing` ("only valid on kind 'agent-plugin'"). A blank description answers 422
  `invalid_listing` ("description: must not be blank"), and so do "kScript", "script id" or a
  24-character hex id on a platform scope's Indicator ([Publish a package](./publish-a-package.md)
  `official-indicator`).
- `share-notify`: `OM_REGISTRY_SHARE_NOTIFY` (`on`, `off` or unset; default off) sends the owner's
  inbox notices for a share and an access request through tharamine's notify doors
  (`src/server/sharing-kit.ts`). Off, every share or request counts
  `om_registry_package_sharing_total{event="skipped_disabled"}` (5 after the grants, invites and
  requests above). On, with `THARAMINE_INTERNAL_URL` and `THARAMINE_INTERNAL_SERVICE_KEY` at a stub
  (the boot log reads `indicator sharing notifications ENABLED`), a grant posts once to
  `/api/v2/internal/packages/notify/package-share` and `event="share_notice_sent"` reads 1. At
  most 100 share notices go to one owner a UTC day (`share_notice_capped` after that).
- `seen-and-reach`: `POST …/seen` answers 200 `{"recorded":true}` with `cache-control: no-store`
  every time, for the owner and anyone else, and writes nothing. It still runs the sign-in and the
  install gate first, so from source a reader without access to a private row gets that refusal
  instead. A watch pack answers 422 `seen_unsupported_kind` ("seen marks apply to Indicators
  only …"), a service key 403 `owner_only` ("only a person's own bearer token can mark seen"), and
  no bearer on a seed-token lane 503 `verifier_not_configured` (`createPackageReachRoutes` in
  `src/server/routes/package-reach.ts`). `GET …/reach` and `GET /v1/me/reach` answer 404
  `not_found` to every caller. `OM_REGISTRY_REACH` is retired: set, it only logs
  `registry: OM_REGISTRY_REACH is retired and ignored`.
- `run-access`: `GET …/:version/run-access` answers 204 to a caller who may run the version (the
  owner's bearer on a private row, anyone on a public one) and 403
  `{"error":{"code":"not_entitled",…},"verdict":"not_entitled"}` to another account; an unknown
  package answers 404 with `"verdict":"not_found"`. With only seed tokens, no bearer on a private
  row answers 503 `verifier_not_configured` (source: 401).
- `sale-access`: with a live sale on a hosted Indicator, an account that has not bought it answers
  402 `payment_required` on `…/run-access`, `…/entitlement` and an executor's tarball read, and 403
  `hosted_only` on the plain tarball; the owner and a buyer with an activated grant read 204.
  Deleting it answers 409 `sale_backed`. A `paused` sale still answers 402 and leaves search while
  the page stays up with its price; a `retired` one lets anyone run it.
- `groups`: an owner's groups under the owner's bearer. `POST /v1/groups` with `{"label":"vip"}`
  answers `{"group":{…}}`; the same label again 409 `group_exists`, and `all` 400 `bad_request`
  ("'all' is a reserved label"; from source `u`, `retail`, `members`, `events` and a label with `:`
  or `/` are refused too). `POST /v1/groups/vip/members` with `{"account_id"}` answers
  `{"member":{…,"status":"active"}}`, an unknown group 404 `group_not_found`. `DELETE
  /v1/groups/vip/members/<account>` ends what the group let that account read at once (200, then
  403), answers 404 `member_not_found` the second time, and lists as `member-remove` in the events.
  `GET /v1/groups` lists `member_count`, `expiring_count` and `expired_count`; `GET
  /v1/groups/events` lists the writes (`"action":"member-add"`). A grant on a watch pack may name a
  group (`{"subject":{"type":"group","label":"vip"},"rights":[…]}`, stored as `u:<owner>:vip`); a
  missing group answers 404 `group_not_found`. With `OM_REGISTRY_MANAGE_BACKEND=tharamine` these
  doors answer retired instead (from source).
- `group-reads-and-edits`: `GET /v1/groups/vip/members` answers `{"members":[{"account_id",
  "granted_at","status":"active"}]}`, `GET /v1/groups/vip/packages`
  `{"packages":[{"package","grant_id","rights","source"}],"next_cursor":null}` (a titled package's
  row adds `display_name`), and `GET /v1/groups/members?q=acct-oth`
  `{"members":[{"account_id","memberships":[{"label",…}]}]}`; an unknown group's members 404
  `group_not_found`. `PATCH /v1/groups/vip` with `{"new_label":"vip2"}` answers
  `{"renamed":true,"label":"vip2","members":1,"grants":1}` and the members follow; onto an existing
  label 409 `group_exists`, an unknown group 404 `group_not_found`, a label with `:` 400
  `bad_request`. `DELETE /v1/groups/gold` answers `{"deleted":true,"dangling_grants":0}`, again 404
  `group_not_found`. `/v1/groups/events` lists `group-rename` and `group-delete` (with
  `dangling_grants` and the member ids). Another account's `GET /v1/groups` does not see them.
- `owner-access-keys`: `POST /v1/me/access-keys` with `{"label","packages":["@acme/vol-bands"]}`
  (1 to 50 Indicators the caller owns) answers the key once (`{"id","label","packages",
  "created_at","last_used_at":null,"key":"omk_…"}`, `cache-control: no-store`); the same key shows
  on the package's `…/access/keys`. `GET /v1/me/access-keys` lists it without the secret, and
  `PATCH /v1/me/access-keys/<id>` renames it. Refusals: a watch pack or another account's Indicator
  400 `key_packages_invalid` ("@acme/desk is not an Indicator you own"), an extra field 400 ("the
  body takes 'label' and 'packages' only"), an empty label 400, the access key itself as the bearer
  403 `insufficient_scope`, another account's PATCH 404. `DELETE` answers 204 every time, also for
  another account (whose call leaves the key live); after the owner's delete the key answers 401
  `unauthorized` and a PATCH 404.
- `access-batch`: `POST …/access/batch` with `{"add":[{"subject":"id:<account>"}],"remove":[…]}`
  answers `{"added","updated","removed","not_found":[],"refused":[]}`, and the second view
  `GET …/access` lists (then, after a remove, drops) the account. On a public package each add is
  refused as `{"subject","code":"not_invite_only"}`; `{"add":"x"}` answers 400 `bad_request`;
  another account 403 `forbidden` ("only @acme's owner can manage access"). At most 500 items, adds
  and removes together: 400 adds and 101 removes answer 400 `bad_request` ("a batch carries at most
  500 items in total") and nothing is applied (live 2026-12-20). From source the whole batch counts
  against the write budget of 600 a minute (429 `rate_limited` with `retry-after`).
- `personal-links`: on a private Indicator, `GET …/access/links/salt` answers `{"salt"}`, the same
  each call; a public one 422 `not_invite_only`, a watch pack 422 `not_an_indicator` ("invite
  links exist for Indicators only"), another account 403 `forbidden`. `POST …/access/links/batch`
  with `{"links":[{"ref","until"?}]}` answers one chart-app `?indicator=…&join=…` URL per ref in
  state `waiting`, and `GET …/access/links.csv` downloads `ref,url,state,until` rows (CRLF) as
  `attachment; filename="<scope>-<name>-links.csv"` (`src/server/routes/package-sharing.ts`). The
  same `ref` always answers the same URL.
- `personal-link-claim`: the member's side is `POST …/access/links/<code>/claim`, where `<code>` is
  the URL's `join` value. It answers `{"joined":true,"package"}`, the member's `…/summary` goes from
  403 to 200, `…/access` lists them, and the link reads `"state":"joined"` with their username. The
  same account may claim again (200); another account gets 409 `link_used`, a link past its `until`
  410 `link_expired`, an unknown code 404. `DELETE …/access/links/<code>` by the owner answers
  `{"deleted":true,"code"}` and the link then answers 404.
- `grant-events`: `GET …/grants/events` answers the owner `{"events":[…]}` and another account
  403 `forbidden` ("only @acme's owner can manage grants").
- `grants-batch`: `POST /v1/grants/batch` with `{"aliases":[…]}` is a service door: a bearer gets
  403 `forbidden` ("the grants batch read is a service surface"); a roster key with
  `x-om-account-id` answers `{"results":[{"alias","status"}]}`. Only a migration writes aliases,
  so a lane only sees `"status":"not_found"`. Its cap is 50 aliases, not the access batch's 500:
  51 answer 400 `bad_request` ("'aliases' is capped at 50 ids per request") and 50 answer 200 (live
  2026-12-20 with the `orange` key; from source any service key passes). With the tharamine grants backend it answers 410
  `grants_batch_retired` before any key check (from source).
- Plans: see [Owner lifecycle](./owner-lifecycle.md) `plans`.

## How to get to it (user POV)

- An owner's om (or any client with their key) calls these routes; the signed-in package page
  shows the Access panel for a private package.
- A reader opens an invite link, or asks for access with it.

## Driving it with control-om-registry

Preconditions:

- A lane with SSO, `REGISTRY_WRUN_KINDS=on`, `OM_REGISTRY_RANK_KEY` (`openssl rand -base64 32`;
  the lane refuses to boot without it) and both seed tokens,
  `@acme/vol-bands` published with `dev-token`, and a browser signed in through SSO as the
  identity whose `userId` is `acct-dev`
  ([Sign-in and the account page](./sign-in-and-account.md) `sso-sign-in`).
- `$CR doctor` passes. Below, `P=$O/v1/packages/acme/vol-bands`, `H` is the `dev-token` bearer
  header and `X` the `other-token` one.

- **Private.** `PATCH $P` with `{"visibility":"private"}`. Anonymous `/@acme/vol-bands` reads 404;
  `GET $P/summary -H "$X"` reads 403.
- **Grant.** `POST $P/grants -H "$H"` with `{"account_id":"acct-other"}`. Second view: the summary
  and `/tarballs/acme/vol-bands/1.0.0.tgz` with `$X` read 200.
- **Panel.** `$CR browser open $O/@acme/vol-bands`; the snapshot shows "ACCESS", the cell
  "acct-other" and "Revoke". Save the pair. Click "Revoke"; the panel reads "No grants yet; only
  you can see it." Second view: the summary with `$X` reads 403. Fill "Account id" with
  `acct-other` by its ref and click "Grant access": the row is back and the summary with `$X`
  reads 200. Revoke it again.
- **Access API and keys.** `PUT $P/access/id:acct-other` with `{}`, read the summary with `$X`
  (200), `DELETE` it (204), read again (403). `POST $P/access/keys` with `{"label":"bot"}`, use the
  key on `$P/access` (200) and `$P/summary` (403), delete it, use it again (401).
- **Invite.** `GET $P/invite-link -H "$H"`, then the invite card, the request, the approval and the
  summary in the order above. Take the grant away with `POST $P/access/batch`
  `{"remove":["id:acct-other"],"sweep":true}`, `PATCH` join mode, and read the invite card as `$X`:
  `"joined":true`. After a plain `DELETE` the card reads `"has_access":false` instead. Rotate with
  `POST $P/invite-link` `{"rotate":true}`, remove the joined grant (`DELETE
  $P/access/id:acct-other`), then read the old code as `$X` (404). Read before the grant goes, it
  answers 200.
- **Removal.** With `$X` joined, `DELETE $P/access/id:acct-other`, read the card as `$X`
  (`"has_access":false`), mint a personal link and `POST $P/access/links/<join>/claim` as `$X` (403
  `removed`), then `PUT $P/access/id:acct-other` with `{}`. Second view: `$P/summary` as `$X` goes
  200, 403, 200.
- **Clan.** Start a lane with `THARAMINE_INTERNAL_URL=<stub>`, `THARAMINE_INTERNAL_SERVICE_KEY` and
  the SSO env. Under `/api/v2/internal/packages/read/` the stub answers `member-tokens/<account>`
  `{"tokens":["clan:<id>"],"clans":"ok"}` and `clan-share/<id>/<account>`
  `{"allowed":true,"clan":{"id","name","slug","members"}}` (`{"allowed":false,"clan":null}` for an
  unknown clan). Publish `@acme/held` with `"execution":"hosted"`, make it private, and `POST
  $O/v1/packages/acme/held/grants` with the clan subject. With no token, `…/summary` as `$X` is 403
  naming the clan; add the token and poll for up to 4 seconds (200). Then make `member-tokens`
  answer 500: `…/1.0.0/run-access` reads 503 as `$X` and 204 as the owner.
- **Bought row.** Activate a purchase with the `orange` key ([Service doors](./service-doors.md)
  `pinned-agent-grant`), then `DELETE $P/grants/<id>` with `$H` (403 `commerce_grant`); the buyer's
  summary still reads 200.
- **Listing.** `PATCH $P` back to `public`, then `PATCH $P/listing` with a new description. Second
  view: `GET $P/summary`, `GET /v1/search?q=vol`, and the page's text.
- **Seen.** `curl -sSi -X POST $P/seen -H "$X"` twice and once with `$H`: each reads 200
  `{"recorded":true}` and `cache-control: no-store`. Then a watch pack (422), a service key (403)
  and no bearer (503). Second view: `GET $P/reach` and `GET $O/v1/me/reach` read 404 with `$H`,
  `$X` and a service key.
- **Groups.** `POST $O/v1/groups -H "$H"` with `{"label":"vip"}` twice (200, 409), then
  `POST $O/v1/groups/vip/members` with `{"account_id":"acct-other"}`. Second view:
  `GET $O/v1/groups` reads `"member_count":1`, and `GET $O/v1/groups/events` lists the member-add.
  Then `GET $O/v1/groups/vip/members`, `…/vip/packages` and `$O/v1/groups/members?q=acct-oth`;
  `POST` a second group `gold`, `PATCH $O/v1/groups/vip` with `{"new_label":"vip2"}` (200), then
  `vip2` onto `gold` (409), `DELETE $O/v1/groups/gold` twice (200, 404); the events list both.
- **Owner access keys.** `POST $O/v1/me/access-keys -H "$H"` with
  `{"label":"bot","packages":["@acme/vol-bands"]}`; second view `GET $O/v1/me/access-keys` and
  `GET $P/access/keys`. Then the refusals above, `PATCH` the label, `DELETE` twice (204, 204), and
  `GET $P/access -H "authorization: Bearer <key>"` (401).
- **Access batch.** With the Indicator private, `POST $P/access/batch -H "$H"` with
  `{"add":[{"subject":"id:acct-third"}]}`; second view `GET $P/access`. Remove it the same way,
  then make the package public and add again (`not_invite_only`).
- **Personal links.** On a private Indicator: the salt twice, `POST $P/access/links/batch` with
  `{"links":[{"ref":"a"}]}`, then `curl -sSi $P/access/links.csv -H "$H"`; the CSV holds row `a`.
- **Run access.** With the package private and no grant:
  `curl -sS -w ' %{http_code}' $O/v1/packages/acme/vol-bands/1.0.0/run-access -H "$H"` reads 204,
  with `$X` 403 `not_entitled`; a public package reads 204 with no bearer, and `acme/no-such` 404.
- **Access sweep.** On a lane with the `orange` key, activate a grant ([Service
  doors](./service-doors.md) `pinned-agent-grant`) with `expires_at` in 2020, one that expired
  yesterday and one with no end, all within a minute of `up`. Two minutes later read the lane log
  for the sweep's line, and `GET …/grants` as the owner for the two rows that stay.

## Gotchas

- Every removal in a recipe is sticky for that account on that Indicator. Before a later join or
  claim as `$X`, `PUT` them back or remove them with `"sweep":true`, or use a fresh package.
- A batch `add` takes objects (`{"subject":"id:x"}`) and a batch `remove` plain strings (`"id:x"`);
  an object in `remove` answers 400 "'remove' must be an array of subjects".
- `member-tokens` answers are cached for 60 seconds for ordinary reads (from source), but
  `run-access` and `entitlement` read them fresh.
- A private package answers a non-entitled bearer 403, not 404; only anonymous and page readers
  get 404.
- The package page reads only the browser session, never a bearer, so the owner's Access panel
  needs a sign-in door on the lane.
- From source, not driven: the Access API's `PUT` and join mode need the package private
  (`422 not_invite_only` otherwise), while the grants door and the invite-link mint work either way.
  Make it private first, as above.
- Every invite ticket and request is one person's: approving needs the request id from
  `GET …/access-requests`.
- From source, a username subject on the Access API needs the platform user lookup (503
  `user_lookup_unavailable` on a lane); use the `id:<account>` form.
- `{"recorded":true}` proves only that the seen door answers: nothing is stored, so no metric,
  read or page moves after a seen mark. `/metrics` has no `om_registry_package_seen_total`.
