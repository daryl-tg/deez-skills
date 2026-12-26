# Saved watches and the watch salt

om keeps a person's watches in their registry account so another of their machines can pick them
up. Each saved watch is a versioned record: a create, then updates that name the revision they
change, then a delete that leaves a tombstone. Each account also has one stable salt that its om
clients share. Both are the account's own: no other account can read them.

Re-driven 2026-12-27 on openmarket-registry `579e9af6` (the same tree as 2026-12-26; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside reported a newer CLI; lane 18170, lane 18126 on a
Mongo store, with a public https share origin): proved for the first time, `forget-all`, the
refusals of a bad id, `If-Match`, label and action, and the salt refused to a service key. It
corrected which answers carry `generation`.
Re-driven 2026-12-24 on openmarket-registry `3c5d19fc` (the same tree as 2026-12-23; fresh detached
worktree, Bun 1.3.14; HTTP; lane 18172): proved for the first time `next_since`, with 501 saved
watches.
Re-driven 2026-12-20 on openmarket-registry `f02f15fd` (the same tree as 2026-12-19; fresh detached
worktree, Bun 1.3.14; the 2026-12-19 lanes and scripts again, HTTP only, because Aside still
reported a newer CLI, 2.26.1218.1125 over the installed 2.26.1215.1717; lane 18148 for the new
checks): the 2026-12-19 scope with the same results, and proved for the first time the 16 MiB
envelope limit and that the caller check comes before it. Not driven: `next_since` (it needs 501
saved watches).
Re-driven 2026-12-16 on openmarket-registry `25a32e59` (!361, the one `src/` commit since
`7ddf6303`; fresh detached worktree, Bun 1.3.14; HTTP only, because Aside still reported a newer
CLI, 2.26.1215.1717 over the installed 1.26.1126.1735; lane 18172 with the 2026-12-12 scope again;
lane 18126): proved for the first time, `credential-scan`, `size-limit`, `since-paging` and
`runs-on`.
Re-driven 2026-12-12 on openmarket-registry `4da4467b` (one CI-only commit since `fc9fa4bf`; `src/`
unchanged; fresh detached worktree, Bun 1.3.14; HTTP only, with Bun `fetch` scripts, because Aside
still reported a newer CLI, 2.26.1210.2014 over the installed 1.26.1126.1735; lane 18160): the salt
(stable, per account), a create, another account's 404 and the repeat's 409 `saved_watch_changed`.
Re-driven 2026-12-11 on openmarket-registry `fc9fa4bf` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts, because Aside still reported a newer CLI; lane 18160): the salt
(stable per account, different for `other-token`), the create, the other account's 404 and the
repeat's 409 `saved_watch_changed`. Not re-driven: the update and the delete.
Re-driven 2026-12-10 on openmarket-registry `f87db906` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts; no browser, since Aside still reported a newer CLI). Lane 18160: the
salt, its 503 with no bearer, a body that is not a spec-3 watch (422 `saved_watch_invalid`) and
another account's empty list. Create, update and delete were not re-driven.
Re-driven 2026-12-09 on openmarket-registry `caeca839` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts and no browser, because Aside reported a newer CLI and the update is
the operator's call; lane 18160): the salt, create, read and list, another account's 404 and empty
list, the conflict, an `If-Match` update, the stale 409, both 422s and the delete's tombstone.
Re-driven 2026-12-08 on openmarket-registry `3859a2f2` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lane 18160): the salt (stable per account), create, another account's 404, the
409, the `If-Match` update and its stale 409, and delete with `deleted_at` in the list.
Re-driven 2026-12-07 on openmarket-registry `52176278` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lane 18130): the salt (stable per account), create, another account's 404, the 409
on a repeat `PUT`, an `If-Match: 1` update and its stale 409, the delete (204) and `deleted_at` in
the list.
Re-driven 2026-12-06 on openmarket-registry `5c7fcfd1` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lane 18130): the salt twice and from another account, a create (revision 1), the
second create's 409 `saved_watch_changed`, an update with `If-Match: 1` (200) and the same again
(409), another account's empty list, and a delete with `If-Match: 2` (204) leaving the tombstone.
The rest of the scope below was last driven on the date it names.
Last verified 2026-12-03 on openmarket-registry `83624184` (fresh detached worktree, Bun 1.3.14,
lane 18150, which carried the seed tokens `dev-token` and `other-token`, Indicators, the guide,
watch packs, live-series feeds against a relay stub, the key door, admin, reach, the service keys
and the connector fixtures at once). Scope: the salt read twice and from a second account, a create,
a second create's conflict, the owner's record and list reads, the second account's reads, an update
with the right and the wrong revision, and the delete with its tombstone. Limitations: an envelope
without `editor_label`, a body whose id is not the path's and a stale delete were last driven
2026-12-02; the credential scan (`saved_watch_holds_a_secret`) was not triggered, and `…/runs-on`,
the 413 size limits and the list's `since` paging were not driven.

## Sub-features

- `watch-salt`: `GET /v1/account/watch-salt` answers `{"salt":"<64 hex>"}`, the same value on every
  read for one account and a different one for another. No bearer answers 503 on a seed-token lane.
  A service key answers 403 `owner_only`.
- `saved-create`: `PUT /v1/saved-watches/:id` with `{"body":"<watch JSON as a
  string>","editor_label"}` and no `If-Match` answers
  `{"record":{…,"revision":1,…},"generation":0}`. The body must be a spec-version-3 watch whose `id`
  is the path's, with no `enabled` or `updated_at` at its top. Another create over the same id
  answers 409 `saved_watch_changed` with the stored record. An id that is not a watch id answers 400
  `invalid_watch_id`. An `editor_label` over 64 characters answers 422 `saved_watch_invalid`, and so
  does an action with `"enabled":true` ("… and no local consent"): a saved watch never carries a
  machine's own arming.
- `saved-read`: `GET /v1/saved-watches/:id` answers the record with its `body`;
  `GET /v1/saved-watches?since=0` answers `{"records":[…],"revision","generation"}` without bodies.
  Another account gets 404 `not_found` and an empty list.
- `saved-update`: the same `PUT` with `If-Match: <revision>` updates and raises the revision; a
  stale `If-Match` answers 409 `saved_watch_changed`. A body whose `id` is not the path's answers
  422 `saved_watch_invalid`. An `If-Match` that is not a revision answers 400 `invalid_if_match`.
- `saved-delete`: `DELETE /v1/saved-watches/:id` with the current `If-Match` answers 204; the record
  stays with `deleted_at` set and a new revision. A stale `If-Match` answers 409. A `DELETE` with no
  `If-Match` answers 400 `invalid_if_match`.
- `forget-all`: `DELETE /v1/saved-watches`, with no id, removes every saved watch of the account for
  good. It answers 204 with the new number in a `generation` header; the list is then empty and
  reads the raised `generation` (0, then 1), and a record read answers 404. Another account's
  watches stay. A service key answers 403 `owner_only`.
- `credential-scan`: a watch whose text holds a key answers 422 `saved_watch_holds_a_secret` ("the
  saved watch looks like it holds a key") with `"matches":[{"entry":"morning-watch",
  "kind":"aws_access_key_id"}]`. The answer never repeats the key, and nothing is stored.
- `size-limit`: a `body` over 8 MiB answers 413 `saved_watch_too_large` ("a saved watch can hold at
  most 8 MiB"). The whole request has its own limit, 16 MiB plus 4 KiB
  (`SAVED_WATCH_ENVELOPE_MAX_BYTES` in `src/server/routes/saved-watches.ts`): a 17,000,000-byte
  request answers the same 413 (live 2026-12-20 with curl). The caller is checked first: a service
  key gets 403 `owner_only` for the same request, and no bearer on a seed-token lane 503
  `verifier_not_configured`.
- `since-paging`: `GET /v1/saved-watches?since=1` lists only the records changed after revision 1; a
  `since` that is not a whole number (`abc`, `-1`) answers 400 `invalid_since`. A page holds 500
  records: with 501, the first answers `next_since` 500, and `?since=500` answers the last one with
  no `next_since`.
- `runs-on`: `PUT /v1/saved-watches/:id/runs-on` with `{"device_id":"<12 hex>","running":true}`
  answers `{"runs_on":["<device>"],"generation":0}`, and `false` takes it off. A device the account
  has not enrolled answers 404 `device_not_found`, a malformed id 422 `saved_watch_runs_on_invalid`.
  A watch the account has not saved answers 404 `not_found` ("no live saved watch with this id"). On
  a lane with no https share origin the door answers 503 `registry_origin_unavailable`, as the
  device doors do ([Devices](./devices.md)).

## How to get to it (user POV)

- om saves and syncs watches by itself once the person is signed in; there is no page for them.

## Driving it with control-om-registry

Preconditions:

- Any lane with both seed tokens. `$CR doctor` passes.
- A scratch script that writes the PUT envelope `{"body","editor_label"}`. `editor_label` is
  required (any short name, such as `"Desk"`). `body` is the JSON text of
  `{"spec_version":3,"id":"morning-watch","slug":"morning-watch","label":"Morning watch","created_at":"2026-09-15T00:00:00.000Z","sources":[{"source_id":"src_0123456789ab","name":"Clock","role":"trigger","enabled":true,"kind":"timer","cron":"0 9 * * *","tz":"Asia/Kuala_Lumpur"}]}`
  (`watchBody` in `test/saved-watches.test.ts` is the model; `WATCH_SPEC_VERSION` comes from
  `@openmarket/contracts`).

- **Salt.** `GET /v1/account/watch-salt` twice with `dev-token` (same value), once with
  `other-token` (another value).
- **Create and read.** `PUT /v1/saved-watches/morning-watch` with the envelope; then the record and
  list reads with `dev-token`, and with `other-token` (404 and `[]`). The same `PUT` again answers
  409 `saved_watch_changed` with the stored record.
- **Update.** Change the label, `PUT` with `If-Match: 1` (revision 2), and again with `If-Match: 1`
  (409).
- **Scan, size, paging, runs-on.** Create a watch labelled `x AKIAIOSFODNN7EXAMPLE` (AWS's published
  example key; 422, then the record read is 404) and one with a `body` of 8 MiB plus one byte (413).
  Create `morning-watch` and `evening-watch` and read `?since=1`. For `runs-on` enrol
  `0a1b2c3d4e5f` first ([Devices](./devices.md) `auto-approve`).
- **Envelope limit.** Write 17,000,000 bytes to a scratch file and `curl -X PUT
  $O/v1/saved-watches/morning-watch -H 'authorization: Bearer dev-token' --data-binary @<file>`:
  413 `saved_watch_too_large`. The same with `-H 'x-om-service-key: <key>'` and
  `-H 'x-om-account-id: acct-dev'` instead: 403 `owner_only`.
- **Delete.** `DELETE` with `If-Match: <current revision>` (204). Second view: the list shows the
  record with `deleted_at`.
- **Forget all.** Create two watches with `dev-token` and one with `other-token`, then `curl -sS -i
  -X DELETE $O/v1/saved-watches -H 'authorization: Bearer dev-token'` (204, header `generation: 1`).
  Second view: `GET /v1/saved-watches?since=0` with each token. Do it last: nothing brings the
  watches back.

## Gotchas

- `If-Match` decides the verb: absent creates only, present updates only.
- Send an oversized body with curl (`--data-binary @file`), not Bun's `fetch`. On 2026-12-20 Bun's
  client reported 431 with no body for the 17,000,000-byte request and the next request on that
  connection was reset, while curl got the 413 and the lane stayed healthy.
- An envelope without `editor_label`, or with any key besides `body` and `editor_label`, answers
  422 `saved_watch_invalid` "invalid saved watch" (`SavedWatchPutBodySchema`, strict). A body that
  is not a watch of the path's id answers the same code with a longer message that names the spec
  version.
- A delete is a tombstone, so the record read still answers it; check `deleted_at`.
- `generation` is not on every answer. The list, a create, an update, a 409 and the 404 of `runs-on`
  carry it in the body, and a 204 carries it only as a header; the 400, 401, 403, 413 and 422
  refusals carry none (corrected 2026-12-27).
