# Folder listings and what a watch pack may ship

A creator can gather several watches under one listing. A folder is a watch pack with a watch of its
own that listens to the others, and each other watch is either shipped inside or pointed at in its
own listing, so a reader installs one thing and each piece keeps its own page and its own updates.
While a folder points at a listing, that listing cannot be deleted or made private. The registry
also judges every member, follow, blank and proof a watch pack carries, and each refusal names the
file or field to fix.

Re-driven 2026-12-29 on openmarket-registry `38ba492d` (two commits since `0547318a`; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside reported a newer CLI and could not connect; lane
18124 with SSO and a relay stub on 18108): proved for the first time, every sub-feature below.
Limitations: the folder page was read from its served HTML, not in a browser; the om client that
builds these packs was not run, so the manifests came from the repo's test helpers.

## Sub-features

- `folder`: a watch pack publishes as a folder when one member listens to the journal (`sources[0]`
  with `kind: "listener"` and `stream_ref:
  {"adapter":"journal","extra":{"streams":"bitcoin,ethereum"}}`) and the others are pointers,
  `{"spec_version":3,"slug","label","kind":"from","package":"@nora/bitcoin"}`. A pointer ships no
  recipe. A listened name that is not a member answers 422 `journal_stream_not_member` ("The desk
  listens to 'dogecoin', which is not in @nora/desk1; add 'dogecoin' to the folder, or drop it from
  The desk.").
- `folder-page`: the folder's page Contents shows a "From other listings" group with "Bitcoin from
  @nora/bitcoin" and "Each installs from its own listing, latest, and its updates reach you from
  there."
- `pointer-rules`: a pointer names one of the publisher's own listings that ships one watch under
  the same slug. Each refusal is 422: `pointer_scope_mismatch` (another author's), `pointer_self`,
  `pointer_target_missing` (no such listing), `pointer_target_unavailable` (it is private),
  `pointer_target_not_single` (it ships two watches, has another slug, is itself a folder, or shares
  posts only) and `pointer_target_paid` (a paid listing in a free folder).
- `pointed-at-lock`: `DELETE` on a pointed-at listing, or making it private, answers 409
  `package_pointed_at` ("Coin Folder (@nora/folder) points at this listing; publish Coin Folder
  without Bitcoin, or with Bitcoin's blueprint inside, then delete it."). Unlisting it is allowed.
  Its `…/summary` carries `"pointed_at_by":[{"package","display_name","label"}]`.
- `folder-door`: a folder shared live names the member that posts in `share_member`; `GET …/follow`
  then answers `"member":"deskx"`. Two or more watches and no `share_member` answer 422
  `share_multi_member`, a name that ships no blueprint 422 `share_member_unknown`, and two watches
  with a room stream and no choice 422 `stream_multi_member`.
- `member-rules`: a pack holds at most 64 members (65 answers 422 `too_many_members`). A member may
  not set `notify`, `enabled`, `id` or an action's `mode` (422 `watch_field_forbidden`: the
  installer decides them). It may not depend on another creator's watch, by an event stream outside
  the pack or by a pinned dependency (422 `pack_foreign_dependency`). Two sources of one name answer
  422 `pack_duplicate_source_name`, and a dependency referenced twice 422
  `dependency_refs_mismatch`.
- `follow-members`: a member of `kind: "follow"` follows the creator's own live share,
  `@nora/streamer` or one watch of it, `@nora/streamer#streamer`. Another creator's answers 422
  `follow_scope_mismatch`, or `pack_stream_not_own` when `sources` ships it as a stream; the pack
  itself `pack_stream_self`; a name with no live share `follow_not_live`; a watch the share does not
  have `stream_member_missing`; a named watch of a posts-only share `stream_member_fires_only`.
- `blanks-summary`: a watch with blanks needs the matching `blanks` summary in `om-package.json`:
  none answers 422 `blanks_summary_missing`, one that disagrees with the watch 422
  `blanks_summary_mismatch` (it names the blank and the field), and an example set to an answer no
  list row or pattern covers 422 `blanks_example_refused`.
- `share-proof`: what a live share's `proof` form field must hold. Missing 422 `proof_required`; not
  JSON or another shape 422 `invalid_proof`; another version or tarball 422 `proof_mismatch`; signed
  more than ten minutes ago 422 `proof_stale`; signed for another origin 422
  `invalid_proof_signature`; sent with a pack that shares nothing 422 `proof_unexpected`; signed by
  a device since removed 403 `device_revoked` ("om init enrolls it again").
- `share-topic`: the relay's topic must be there (422 `topic_not_found`), agree with the manifest
  (422 `topic_mismatch`, naming the field) and still be pending (409 `topic_not_pending`). A share
  whose rate is not its contract's answers 422 `contract_tuple_mismatch`.
- `share-contents`: a posts-only share (`share_mode: "fires_only"`) must name its watch with
  `carries` (422 `carries_required`) and ship no recipe (422 `recipe_bytes_forbidden`).
  `share.which_fires` must name a step of the pack (422 `pack_which_fires_unknown_step`) that
  answers from a word list or a verdict, with an answer that step gives (422
  `pack_which_fires_invalid`).
- `lineage`: `forked_from` names a published version the account can see (422 `lineage_not_found`),
  of the same kind (422 `lineage_kind_mismatch`), and never the package itself (422
  `lineage_cycle`).
- `latest-stays`: yanking a watch pack's latest version answers 409 `watch_pack_latest_locked`; an
  older version yanks as usual ([Owner lifecycle](./owner-lifecycle.md) `yank`).

## How to get to it (user POV)

- A creator builds the folder in om and publishes it. When the registry refuses, the answer's
  `message` is the text quoted above; how om prints it was not driven.
- A reader opens the folder's page and sees which pieces come from other listings.
- The owner of a pointed-at listing meets the lock when they delete it or make it private.

## Driving it with control-om-registry

Preconditions:

- Start the lane with `WATCH_PACK_KINDS_ENABLED=on`, `OM_REGISTRY_NEW_NAME_BURST=200`, seed tokens
  for two accounts and, for the share checks, `ALERT_TOPICS_URL` at a relay stub,
  `ALERT_TOPICS_SERVICE_KEY` and `OM_REGISTRY_ALERT_SHARE_ORIGIN` ([Watch pack
  page](./watch-pack-and-trading-record.md) "Share a watch live"). Enrolling the signer needs an SSO
  session, so the seed account's id must be the one the SSO stub returns ([Devices](./devices.md)).
- `$CR doctor` passes. Build packs in a scratch script from the driven worktree with `makeManifest`
  and `makePackageTarGz` (`test/helpers.ts`), `recipeMember`, `CONDITION_WATCH`, `followableFields`,
  `pendingTopic` and `mintProof` (`test/alert-share-helpers.ts`), and `hazeRaw` and `hazeSummary`
  (`test/haze-fixture.ts`).

- **Folder.** Publish `@nora/bitcoin` and `@nora/ethereum`, one watch each with the slug of its
  name, then `@nora/folder` with the listener member and two pointers: 200. Read `$O/@nora/folder`
  with `accept: text/html` and look for "From other listings".
- **Lock.** `DELETE $O/v1/packages/nora/bitcoin` and `PATCH` it to `private`: 409 both. `PATCH` it
  to `unlisted`: 200. Second view: `$O/v1/packages/nora/bitcoin/summary` carries `pointed_at_by`.
- **Refusals.** Send each wrong pack to `POST /v1/publish/validate`, which judges it as a publish
  does and stores nothing, so one lane covers the whole list. For the paid, private and two-watch
  targets publish `@nora/copper` (with `pricing`), `@nora/hush` (private) and `@nora/pairset` first.
- **Proofs.** For each share, put its topic row in the stub, then validate with a proof whose
  version, `issuedAtMs` or origin is wrong. Publish the good one and set its topic to `active`
  before a pack follows it. Remove the device last (`DELETE /v1/devices/<id>`), then validate once
  more: 403 `device_revoked`.

## Gotchas

- The registry stops at the first refusal, so a pack with two faults shows one code. Change one
  thing at a time from a pack that passes.
- `share-topic` needs the stub to serve the topic with `registry_origin` set to the lane's share
  origin; otherwise the first refusal is about the topic, not the fault under test.
- A posts-only listing is a valid share but never a pointer's target, because it ships no blueprint.
