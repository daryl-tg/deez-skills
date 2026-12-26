# Report a package

Anyone, signed in or not, can report a package from its page: pick a reason, optionally say what is
wrong (a category), add details and submit. The page confirms the report and the package is queued
for review. Clients send the same report as JSON, and each reporter gets a small budget of reports
per minute. On a registry with a feeds relay, a creator feed that has no package can be reported too,
and a rights owner can leave an email and is owed an answer in two working days.

Re-driven 2026-12-27 on openmarket-registry `579e9af6` (the same tree as 2026-12-26; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside reported a newer CLI; lane 18170 with SSO): proved
for the first time, the page form's repeat and limit, and a bad bearer on the JSON door.
Re-driven 2026-12-26 on openmarket-registry `579e9af6` (one commit since `364d63cd`; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside could not connect and also reported a newer CLI; lane
18126): proved for the first time, `report-honeypot` and the JSON door's 400 for a broken body and
its 413. It corrected `report-refused`, and `feed-report` from source (`feedReportJson`): 415
depends on the `content-type` alone.
Re-driven 2026-12-24 on openmarket-registry `3c5d19fc` (the same tree as 2026-12-23; fresh detached
worktree, Bun 1.3.14; HTTP; lane 18180 as C3): proved for the first time, a web token as a feed's
reporter.
Re-driven 2026-12-22 on openmarket-registry `afd2964e` (fresh detached worktree, Bun 1.3.14; HTTP
only, because Aside still reported a newer CLI, 2.26.1220.1820 over the installed 2.26.1215.1717;
lane 18120 against one stub on 18122 for the relay, orange and the staff webhook): `POST
/v1/feed-reports` with its 201, 200, 400s, 404s, 415, 429 and 503; the rights owner claim; a feed
with a package filed as that package; the three staff notices; the new reason `personal_data` on the
package door. Without a relay (lane 18172) the feed door is 404. The staff side is in [Admin
moderation](./admin-moderation.md) `feed-case`. Not driven: a web token or browser session as the
reporter.
Re-driven 2026-12-21 on openmarket-registry `fcfc763e` (the report category; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside still reported a newer CLI, 2.26.1218.1125 over the
installed 2.26.1215.1717; lane 18190 with feeds, SSO and `acct-dev` as admin): the form's "What is
wrong (optional)" group, a JSON report with `"category":"licensed_data"` (201), the 400 for an
unknown category and for `null`, the form's category (200) and its 400 page, an empty form value
(200), and a repeat with no category clearing it. The category in the admin views is in [Admin
moderation](./admin-moderation.md).
Re-driven 2026-12-16 on openmarket-registry `25a32e59` (!361, the one `src/` commit since
`7ddf6303`; fresh detached worktree, Bun 1.3.14; HTTP only, because Aside still reported a newer
CLI, 2.26.1215.1717 over the installed 1.26.1126.1735; lane 18172 with the scope below again; lane
18126 with `OM_REGISTRY_CLIENT_IP_HEADER=x-real-ip`): six reports from six `x-real-ip` addresses all
201, and six from six `cf-connecting-ip` addresses counted as one reporter, the sixth 429.
Re-driven 2026-12-12 on openmarket-registry `4da4467b` (one CI-only commit since `fc9fa4bf`; `src/`
unchanged; fresh detached worktree, Bun 1.3.14; HTTP only, with Bun `fetch` scripts, because Aside
still reported a newer CLI, 2.26.1210.2014 over the installed 1.26.1126.1735; lane 18160): the JSON
door's 201 and a repeat's 200 `"updated":true` from one `cf-connecting-ip` (stored through
`upsertOpenReport`; `putReport` stayed 0), the 415, and the form page.
Re-driven 2026-12-11 on openmarket-registry `fc9fa4bf` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts, because Aside still reported a newer CLI; lane 18160): the form page
with its reasons, the JSON door from one `cf-connecting-ip` (201, four 200 `"updated":true` with one
id, 429 with `retry-after: 60`), the 415 and `putReport` on the metrics port.
Re-driven 2026-12-10 on openmarket-registry `f87db906` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts; no browser, since Aside still reported a newer CLI). Lane 18160: the
JSON door's 201, a repeat's 200 `"updated":true`, the 415, and `putReport` on the metrics port.
Re-driven 2026-12-09 on openmarket-registry `caeca839` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts and no browser, because Aside reported a newer CLI and the update is
the operator's call; lane 18160): the form posted as the page's own fields, the JSON door (201, four
200 updates, 429 `report_rate_limited` with `retry-after: 60`, 415, 400, 404) and the metrics.
Re-driven 2026-12-08 on openmarket-registry `3859a2f2` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lane 18160): the form in the browser ("Report received", `putReport` at 1), the
JSON door's 201, four 200s and the 429 (`upsertOpenReport` at 6 with the form's), and the 415.
Re-driven 2026-12-07 on openmarket-registry `52176278` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lane 18130): the form in the browser ("Report received"), `op="putReport"` at 1,
and the JSON door's 201, four 200s and 429, and its 415.
Re-driven 2026-12-06 on openmarket-registry `5c7fcfd1` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lane 18130): the form at `/@acme/btc-dip-alerts/report`, "Spam or name-squatting",
Details, "Submit report" and "Report received"; the JSON door's 201, four 200s with `"updated":true`
and the same id, the 429 `report_rate_limited` on the sixth, 415 for a non-JSON body, and
`op="upsertOpenReport"` at 5 in the metrics. The rest of the scope below was last driven on the date
it names.
Last verified 2026-12-03 on openmarket-registry `83624184` (fresh detached worktree, Bun 1.3.14,
lane 18150, which carried the seed tokens `dev-token` and `other-token`, Indicators, the guide,
watch packs, live-series feeds against a relay stub, the key door, admin, reach, the service keys
and the connector fixtures at once). Scope: an anonymous report through the form, the confirmation
page, its `putReport` count, the JSON door with its update and rate limit (201, four 200s, 429) and
the `upsertOpenReport` count. Limitations: the JSON door's 415, 400 and 404 refusals were last
driven 2026-12-02; a signed-in reporter was not driven. The report reaching the admin queue is
proved in [Admin moderation](./admin-moderation.md).

## Sub-features

- `report-form`: h1 "Report @scope/name", reasons "Malware or harmful behavior", "Steals keys or
  credentials", "Spam or name-squatting", "Impersonates another project", "Something else", the
  "What is wrong (optional)" group, the "Details" textbox, "Submit report" and "Cancel". A reason
  is required.
- `report-category`: since `fcfc763e` a package report may carry one category: `licensed_data`
  "It copies exchange or vendor data", `misleading` "It is false or misleading", `impersonation`
  "It is a scam, or it pretends to be someone", `personal_data` "It holds personal data", `other`
  "Something else" (`REPORT_CATEGORIES` in `src/store/metadata.ts`, `REPORT_CATEGORY_LABELS` in
  `src/pages.ts`). The radios sit between Reason and Details and none is picked. The JSON body
  takes `"category"`; an unknown value, or `null`, answers 400 `bad_request` "'category' must be one
  of: licensed_data, misleading, impersonation, personal_data, other when present". The form treats
  a missing or empty `category` as none and answers an unknown one with a 400 "Invalid report" page,
  "Pick one of the listed problems, or none." A repeat from the same reporter replaces the
  category, and a repeat without one clears it. A marketplace listing's report form has no
  category group (served markup, 2026-12-21).
- `report-sent`: "Report received" and "Thanks. @scope/name is flagged for review; …", with "Back to
  the registry".
- `report-json`: `POST /v1/packages/:scope/:name/report` with `{"reason","category"?,"details"?}`
  answers 201 `{"ok":true,"id","updated":false}`; the same reporter again answers 200
  `"updated":true` with the same id. Reasons are `malware`, `credential-theft`, `spam`,
  `impersonation`, `copied_licensed_data`, `false_or_misleading`, `personal_data` and `other`
  (`REPORT_REASONS`); the form still offers the older five. From source, `details` past 2,000
  characters are cut without a word, while a feed report's `text` over 4,000 is refused with 400.
- `feed-report`: `POST /v1/feed-reports` with exactly
  `{"address":"@scope/name","reason","text","rights_owner"?,"contact_email"?}` answers 201
  `{"ok":true,"id","updated":false}` and a repeat 200. Reasons are `copied_licensed_data`,
  `false_or_misleading`, `impersonation`, `personal_data`, `spam` and `other`. The relay's head
  confirms the feed: a feed it does not hold is 404 and a relay that does not answer 503
  `read_unavailable`. An unknown key or reason is 400, a `content-type` other than
  `application/json` 415, a body that does not parse 400, the sixth report from one reporter 429. A
  feed that has a package is filed as that package's report. Every report on a feed also asks the
  relay to check its numbers (`PUT /api/v2/feed-moderation/…` with
  `{"via":"report","at","reported":true}`). Without `FEEDS_RELAY_ORIGIN` the door is 404
  (`feedReportJson` in `src/server/routes/reports.ts`). A web token files one like any bearer (201,
  a repeat 200, a feed that does not exist 404).
- `rights-owner`: `"rights_owner":true` needs `contact_email`; a missing address, or one with `?`,
  `&` or `%`, is 400. The stored row gets `answer_by`, two working days on. The package's
  JSON door takes the same two fields.
- `staff-notice`: with `OM_REGISTRY_STAFF_NOTICE_WEBHOOK` set, the registry posts `{"text"}` there:
  "New report case: @lab/gale · copied_licensed_data · 1 reporter · <case link>" for a first report,
  "Case reached 3 reporters: …" at the third reporter (each account once, all signed-out ones as
  one), and "Rights owner report (answer within 2 working days): …" for a new claim, on a repeat
  too. It never names a reporter. A value that is not an http(s) URL stops the boot.
- `report-limit`: the sixth report from one reporter within a minute answers 429
  `report_rate_limited` with `retry-after: 60`. The page form shares the budget: a repeat reads
  "Report updated", and the sixth shows a 429 page "Too many reports" with `retry-after: 60`.
- `report-refused`: a `content-type` other than `application/json` answers 415
  `unsupported_media_type`, a body that does not parse 400 `bad_request` ("the report body is not
  valid JSON"), one over 16 KB 413 `payload_too_large`, an unknown reason or category 400
  `bad_request`, and an unknown package 404. A bearer the registry does not know is refused, not
  treated as signed out: 503 `verifier_not_configured` on a seed-token lane.
- `report-honeypot`: the page form has a field people do not see, `website`. A post that fills it
  answers 303 to the package page like nothing happened, and stores no report (the
  `upsertOpenReport` count does not move).
- The admin queue and its decisions: [Admin moderation](./admin-moderation.md).

## How to get to it (user POV)

- On a package page, open "Report" under Links.
- Open `/@scope/name/report` directly.

## Driving it with control-om-registry

Preconditions:

- A package was published on this lane ([Publish a package](./publish-a-package.md)).
- `$CR doctor` passes.

- **Open the form.** On the package page, `$CR browser find role link click --name "Report" --exact`;
  the URL is `/@acme/btc-dip-alerts/report`. Save the pair.
- **Fill it.** Take the ref of radio "Spam or name-squatting" from a fresh snapshot and
  `$CR browser check @eN`; confirm with
  `$CR browser eval 'document.querySelector("input[value=spam]").checked'`. Fill the "Details"
  textbox by its ref with a probe sentence. Save a screenshot.
- **Submit.** Click "Submit report" by its ref. `get text main` reads "Report received". Save the pair.
- **Second view.** `curl -fsS http://127.0.0.1:<port+1>/metrics | grep putReport` shows
  `om_registry_kscript_write_attempts_total{app="openmarket-registry",op="putReport",family="benign"} 1`.
- **JSON door.** Six times:
  `curl -sS -i -X POST $O/v1/packages/acme/btc-dip-alerts/report -H 'content-type: application/json' -H 'cf-connecting-ip: 203.0.113.7' -d '{"reason":"spam","details":"probe"}'`.
  Expect 201, then 200 `"updated":true` four times, then 429. Metrics then show
  `op="upsertOpenReport"` at 5.
- **Category.** From a fresh `cf-connecting-ip`, post
  `{"reason":"other","category":"licensed_data","details":"probe"}` (201), then
  `{"reason":"other","category":"bogus"}` from another address (400). Post the form as
  `reason=other&category=misleading&website=` (200 "Report received") and `category=zzz` (400
  "Pick one of the listed problems, or none."). `GET /v1/admin/reports?status=new` with an admin
  bearer shows each stored `category`; a repeat of `{"reason":"spam"}` from the first address
  answers 200 `"updated":true` and the category is gone.
- **Feed report.** On a lane with `FEEDS_RELAY_ORIGIN` at a stub,
  `curl -sS -X POST $O/v1/feed-reports -H 'content-type: application/json' -H 'cf-connecting-ip: 203.0.113.1' -d '{"address":"@lab/gale","reason":"spam","text":"probe"}'`
  for a feed the stub holds and nobody
  published. Second view: `GET /v1/admin/reports?status=new` shows the row with
  `"feed":"@lab/gale"`.

## Gotchas

- `find text "Spam or name-squatting" click` finds nothing, with or without `--exact`: the label's
  text is a bare text node beside the input. Check the radio by its ref.
- `OM_REGISTRY_CLIENT_IP_HEADER` names the header that carries the reporter's address (default
  `cf-connecting-ip`). With it set to another name, `cf-connecting-ip` is ignored.
- Without a `cf-connecting-ip` header every lane caller is the one "anon" reporter, stored through
  `putReport`, and all of them share one budget of five. A distinct `cf-connecting-ip` gives a
  reporter of its own, stored through `upsertOpenReport`.
- The footer's "Report abuse" link is not this door; on the package page it points to `#`.
- Leave `category` out of a JSON body to send none: `"category":null` is refused with 400.
- A report is stored in the lane's memory and disappears with it; no cleanup is needed.
