# Devices

A person's om asks to add a machine to their account. The registry gives back an approval link;
the person opens it signed in, sees which machine and key will publish as their scope, and
approves or denies. Their Devices page then lists every machine, where each one can be renamed or
removed. om reads the same list over the API, and anyone can read a device's public key record.

Re-driven 2026-12-27 on openmarket-registry `579e9af6` (the same tree as 2026-12-26; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside reported a newer CLI; lane 18126 with auto-approve,
on a Mongo store): proved for the first time, `device-refusals`. The devices, their keys and the
saved watches that name them behave on Mongo as in memory.
Re-driven 2026-12-26 on openmarket-registry `579e9af6` (one commit since `364d63cd`; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside could not connect and also reported a newer CLI; lane
18126 with auto-approve): proved for the first time, `own-device`.
Re-driven 2026-12-16 on openmarket-registry `25a32e59` (!361, the one `src/` commit since
`7ddf6303`; fresh detached worktree, Bun 1.3.14; HTTP only, because Aside still reported a newer
CLI, 2.26.1215.1717 over the installed 1.26.1126.1735; lane 18172 with the 2026-12-12 scope again;
lane 18126 with auto-approve): proved for the first time, `key-rotation` and `auto-approve`, and a
device's key used to publish a live share.
Re-driven 2026-12-12 on openmarket-registry `4da4467b` (one CI-only commit since `fc9fa4bf`; `src/`
unchanged; fresh detached worktree, Bun 1.3.14; HTTP only, with Bun `fetch` scripts, because Aside
still reported a newer CLI, 2.26.1210.2014 over the installed 1.26.1126.1735; lane 18160 with SSO):
enroll, approve and deny as the page's form, the list, the devices page, a device's page, rename
(302 to `?renamed=1`), and remove (302 to `/devices?removed=<id>`, `revoked_at` on the list, the
"removed." notice).
Re-driven 2026-12-11 on openmarket-registry `fc9fa4bf` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts, because Aside still reported a newer CLI; lane 18160 with SSO):
enroll (201, 503 with no bearer, the list still empty), the anonymous approval page's 302 to
`/login`, approve and deny posted as the page's form ("Device added", "Not added"), the list, the
devices page, a device's page and rename (302 to `?renamed=1`). Not re-driven: remove.
Re-driven 2026-12-09 on openmarket-registry `caeca839` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts and no browser, because Aside reported a newer CLI and the update is
the operator's call; lane 18160 with an SSO session): enroll (201, 503 with no bearer, 400 for a bad
id), the approval page's redirect to `/login` when anonymous, approve and deny posted as the page's
form (`decision=approve` or `deny`, answered by the result page), the reads, the devices page, a
device's page, rename (302 to `?renamed=1`) and remove (302 to `/devices?removed=<id>`). Drift
fixed: the header's "Devices" link shows only to an internal session. Not driven: the pages as
rendered.
Re-driven 2026-12-08 on openmarket-registry `3859a2f2` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lane 18160): enroll (201) with an empty list, approve in the browser ("Device
added"), the device page, rename ("Renamed."), remove to `/devices?removed=…` with `revoked_at` read
back, and deny ("Not added").
Re-driven 2026-12-07 on openmarket-registry `52176278` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lane 18130): two enrollments (201, the list still empty), "Approve" ("Device
added", `"state":"approved"`), rename ("Renamed."), "Remove device" (`/devices?removed=…`,
`revoked_at`) and "Deny" ("Not added", `"state":"denied"`).
Re-driven 2026-12-06 on openmarket-registry `5c7fcfd1` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lane 18130): two enrollments (201, the list still empty), "Approve" on the first
("Device added"), the devices page and the device's page, "Rename" ("Renamed.", the list carries the
new label), "Remove device" (`/devices?removed=…`, `revoked_at` on the list), and "Deny" on the
second ("Not added", the enrollment read `"state":"denied"`). Key rotation is still pending.
Last verified 2026-12-03 on openmarket-registry `83624184` (fresh detached worktree, Bun 1.3.14,
lane 18150, which carried the seed tokens `dev-token` and `other-token`, Indicators, the guide,
watch packs, live-series feeds against a relay stub, the key door, admin, reach, the service keys
and the connector fixtures at once). Scope: two enrollments through the API, the approval page and
"Approve", the list read, the Devices page, rename and remove on the device's page, the list's
`revoked_at`, and the second enrollment denied from its approval page with the enrollment read's
`"state":"denied"`. Limitations: the enrollment refusals were last driven 2026-12-02; key rotation
(`key_history`) and `OM_REGISTRY_DEVICES_AUTO_APPROVE` were not driven; an expired enrollment was
not waited for.

## Sub-features

- `enroll`: `POST /v1/devices/:id/enrollments` with `{"signer_address":"0x<40 hex>","label"}` under
  a bearer answers 201 `{"enrollment_id","approve_url","expires_at"}` (ten minutes). The device id
  is 12 lowercase hex characters, or 400 `invalid_device_id`. No bearer answers 503 on a seed-token
  lane.
- `approve-page`: `/devices/approve/<enrollment_id>`, signed in, shows h1 "Add device <label>?",
  "Its key 0x11…1111 will publish as @scope.", "Approve only if you just ran om init on that
  machine." and the buttons "Approve" and "Deny". "Approve" shows "Device added" and "<label>
  publishes as @scope. Back on that machine, om finishes on its own."
- `device-reads`: `GET /v1/devices/:id/enrollments/:eid` answers `{"state":"approved","device":…}`
  after approval; `GET /v1/devices` answers `{"devices":[…]}` with label, signer, `key_epoch`,
  `enrolled_at` and `revoked_at`; `GET /v1/accounts/:account/devices/:id` answers the public
  record with no auth.
- `devices-page`: `/devices` shows "account / devices", h1 "Devices", "Every machine running om
  under this account. …", and a link per device ("<label>", "key 1 · enrolled <date>").
- `device-page`: `/devices/:id` shows Key ("0x11…1111 · key 1"), "Saved to account", the textbox
  "Device name" with "Rename", and "Remove device…". Rename lands on `?renamed=1` with "Renamed.".
  "Remove device…" opens `#remove-device` with the button "Remove device"; removing lands on
  `/devices?removed=<id>` with "<label> removed.", and the API then shows `revoked_at` set.
- `deny`: "Deny" on the approval page shows "Not added" and "<label> was not added. Run om init on
  that machine to ask again."; the enrollment read answers `{"state":"denied","device":null}` and
  the device never joins `GET /v1/devices`.
- `key-rotation`: enrolling a known device id with another signer, once approved, keeps one device
  and raises its `key_epoch` to "2"; the old key moves to `key_history` with its `from` and `to`.
  The same signer again changes nothing.
- `auto-approve`: with `OM_REGISTRY_DEVICES_AUTO_APPROVE=1` (a local switch; from source the boot
  refuses it under `NODE_ENV=production`) the enrollment answers 201 with `"state":"approved"` and
  the `device` at once, so a lane needs no SSO to enrol one.
- `own-device`: `DELETE /v1/devices/:id` removes a device over the API. A client names itself with
  `x-om-device-id`; when that is the device being removed the answer is 409 `device_is_caller` ("a
  device may not revoke itself; run om devices revoke from another device"), and it stays.
- `device-refusals`: an enrollment body without a signer address answers 422 `invalid_enrollment`;
  renaming or removing a device the account does not have 404 `device_not_found`; a label of 0 or
  more than 64 characters 422 `invalid_label`; a service key 403 `owner_only`. From source, another
  account that opens an approval link reads a 404 "No such ask", and one older than ten minutes
  "This ask expired".

## How to get to it (user POV)

- om prints the approval link after `om init`; the person opens it in a signed-in browser.
- Signed in, open `/devices`. Only an internal session gets a "Devices" link in the header.

## Driving it with control-om-registry

Preconditions:

- A lane started with SSO, `OM_REGISTRY_ALERT_SHARE_ORIGIN=https://registry-lane.invalid` and the
  seed tokens, and a browser signed in through SSO as the identity whose `userId` is `acct-dev`
  ([Sign-in and the account page](./sign-in-and-account.md) `sso-sign-in`). `dev-token` owns
  `@acme` after its first publish.
- `$CR doctor` passes. Below, `H='authorization: Bearer dev-token'` and `DEV=0a1b2c3d4e5f`.

- **Enroll.** `curl -sS -X POST $O/v1/devices/$DEV/enrollments -H "$H" -H 'content-type: application/json' -d '{"signer_address":"0x1111111111111111111111111111111111111111","label":"Nightly mini"}'`
  answers 201 with `approve_url`. `GET /v1/devices` still answers `{"devices":[]}`.
- **Approve.** `$CR browser open <approve_url>`, save the pair, click "Approve" by its ref; the
  page reads "Device added". Second view: the enrollment read answers `"state":"approved"`, and
  `GET /v1/devices` lists the device.
- **Devices page.** `$CR browser open $O/devices`, then click the device's link; the URL is
  `/devices/$DEV`.
- **Rename.** Fill "Device name" by its ref, click "Rename"; "Renamed." shows. Second view:
  `GET /v1/devices` carries the new label.
- **Remove.** Click "Remove device…", then the button "Remove device". The URL is
  `/devices?removed=$DEV`. Second view: `GET /v1/devices` and the public read show `revoked_at`.
- **Rotate.** Enroll `$DEV` again with `0x2222222222222222222222222222222222222222` and approve it;
  `GET /v1/devices` shows one device at `"key_epoch":"2"` with the old signer in `key_history`.
- **Deny.** Enroll another device id (`0b1b2c3d4e5f`), open its `approve_url` and click "Deny" by
  its name. Second view: the enrollment read answers `"state":"denied"`.

## Gotchas

- From source, every device route answers 503 `registry_origin_unavailable` when the share origin
  is http. `$CR up` forces an http `OM_REGISTRY_PUBLIC_URL`, so set
  `OM_REGISTRY_ALERT_SHARE_ORIGIN` to any https origin with no path. Nothing connects to it; the
  boot only warns when it is wrong.
- `approve_url` is built from the http public URL, so the lane's browser can open it directly.
- A removed device stays in `GET /v1/devices` with `revoked_at`; it is not deleted.
