# Public scope page

A publisher's page at `/@scope` names the scope and lists its public, listed packages, with a count.
The scope's owner and claim state read at `/v1/scopes/:scope`, and the page has its own share card.
With the community on, the page is the publisher's profile, its packages grouped by kind
([Community](./community.md) `profile-by-kind`). A scope that lists a feed also shows a provider block:
how often its feeds are on time, each feed's reading, and a seal once staff verify the publisher.

Re-driven 2026-12-28 on openmarket-registry `0547318a` (three commits since `579e9af6`; fresh
detached worktree, Bun 1.3.14; HTTP only, because Aside reported a newer CLI; the 2026-12-27 lanes
and lane 18112): the same scope again. It corrected the 404 of an unclaimed scope and of a platform
scope, now an HTML page to a browser.
Re-driven 2026-12-27 on openmarket-registry `579e9af6` (the same tree as 2026-12-26; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside reported a newer CLI; lane 18170): a package page
under a platform scope, for the first time.
Re-driven 2026-12-25 on openmarket-registry `364d63cd` (14 commits since `3c5d19fc`; fresh detached
worktree, Bun 1.3.14; HTTP and `agent-browser`, because Aside could not connect to its browser;
lanes 18194 and 18120): package titles on the rows and the 308 from `/@Acme`, both for the first
time. The provider block's black lines are still there. Not driven: the publisher card's seal.
Re-driven 2026-12-23 on openmarket-registry `3c5d19fc` (fresh detached worktree, Bun 1.3.14; because
Aside's daemon listened but answered nothing, the browser steps ran on `agent-browser`):
`scope-provider` on lane 18120 at 1280 and 390 px, for the first time in a browser: the rows and
readings lay out with no sideways scroll, but each feed's line draws as a solid black shape (see the
README's product gaps). Lane 18168, the same feeds with the community on: `/@acme` is the profile
with no provider block, while `/v1/scopes/acme` still carries `provider`. Not driven: the publisher
card's seal, a contact that is an https link or plain words.
Re-driven 2026-12-22 on openmarket-registry `afd2964e` (fresh detached worktree, Bun 1.3.14; HTTP
only, because Aside still reported a newer CLI, 2.26.1220.1820 over the installed 2.26.1215.1717;
lane 18120 against one stub on 18122 for the relay, orange and the staff webhook): `scope-provider`
on a scope with seven listed feeds, two of them for sale, before, during and after a provider mark,
and `/v1/scopes/acme` with its `provider`. Community off. Not driven: the block with the community
on, the publisher card's seal, a contact that is an https link or plain words.
Re-driven 2026-12-18 on openmarket-registry `106a0dfb` (fresh detached worktree, Bun 1.3.14; the
2026-12-17 lanes again with `OM_REGISTRY_RANK_KEY`, HTTP, and Aside's REPL for the browser steps;
lanes 18172 and 18176): over HTTP, after `805cf4a2`, the community lane's `/@acme` profile reads
"13 packages" with no install count. Not driven: this page in a browser.
Re-driven 2026-12-17 on openmarket-registry `25a32e59` (the same product tree as 2026-12-16; fresh
detached worktree, Bun 1.3.14; HTTP only, because Aside still reported a newer CLI,
2.26.1215.1717 over the installed 1.26.1126.1735; lanes 18172 and 18176): proved for the first
time, `scope-unclaimed` and `scope-platform`.
Re-driven 2026-12-15 on openmarket-registry `7ddf6303` (two commits since `4da4467b`, among them
!359; fresh detached worktree, Bun 1.3.14; HTTP only, because Aside still reported a newer CLI,
2.26.1213.1715 over the installed 1.26.1126.1735; lane 18172 with the community off, lane 18176
with it on): with the community off the page is unchanged ("registry / @acme", h1 `@acme`, "4
public packages", the rows); with it on `/@acme` is the profile (`h1.pf-name`, the handle, the
"Kinds" chips, `section.cm-made` "Published by @acme"), and the breadcrumb and the "N public
packages" line are gone. `scope-page` below was corrected.
Re-driven 2026-12-12 on openmarket-registry `4da4467b` (one CI-only commit since `fc9fa4bf`; `src/`
unchanged; fresh detached worktree, Bun 1.3.14; HTTP only, with Bun `fetch` scripts, because Aside
still reported a newer CLI, 2.26.1210.2014 over the installed 1.26.1126.1735; lane 18160): the scope
page, which leaves the unlisted ontology-pack out, and `/v1/scopes/acme`.
Re-driven 2026-12-11 on openmarket-registry `fc9fa4bf` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts, because Aside still reported a newer CLI; lane 18160): `/@acme`
lists the Indicator and leaves out the ontology-pack, and `/v1/scopes/acme`.
Re-driven 2026-12-10 on openmarket-registry `f87db906` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts; no browser, since Aside still reported a newer CLI). Lane 18160:
`/@acme` lists the Indicator and the watch packs and leaves the ontology-pack out;
`/v1/scopes/acme`.
Re-driven 2026-12-09 on openmarket-registry `caeca839` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts and no browser, because Aside reported a newer CLI and the update is
the operator's call; lane 18160): the scope page, `/v1/scopes/acme` and the scope card, read from
the served page.
Re-driven 2026-12-08 on openmarket-registry `3859a2f2` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lane 18160): `/@acme` from the package page ("15 public packages"),
`/v1/scopes/acme` and the scope card after an anonymous render.
Re-driven 2026-12-07 on openmarket-registry `52176278` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lane 18130): `/@acme` from the package page ("15 public packages"),
`/v1/scopes/acme` and the scope card.
Re-driven 2026-12-06 on openmarket-registry `5c7fcfd1` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lane 18130): `/@acme` with "7 public packages" and its rows and badges,
`/v1/scopes/acme` (`"claimed":true`) and the scope card (200). The rest of the scope below was last
driven on the date it names.
Last verified 2026-12-03 on openmarket-registry `83624184` (fresh detached worktree, Bun 1.3.14,
lane 18150, which carried the seed tokens `dev-token` and `other-token`, Indicators, the guide,
watch packs, live-series feeds against a relay stub, the key door, admin, reach, the service keys
and the connector fixtures at once). Scope: a scope with twelve public packages reached from the
package page's author link, the API read and both share cards. Limitations: following a row to its
package was last driven 2026-12-02; a scope with only an unlisted kind was driven 2026-11-30 on
`3fa2581` and not again; publisher marks were not driven.

## Sub-features

- `scope-page`: with the community off, breadcrumb "registry / @scope", h1 `@scope`, "N public
  package(s)", and "No public packages yet." when none is listed. With the community on, the
  profile shell instead: `h1.pf-name`, `p.pf-handle` "@scope", `p.pf-facts` ("13 packages", with
  no install count since `805cf4a2`; `factsHtml` in `src/community/people/profile-shell.ts`), the
  "Profile" tabs,
  the "Kinds" chips, and `section.cm-made` (`aria-label="Published by @scope"`) holding one
  `section.pf-kind` per kind; no breadcrumb, no "Made by @scope", no "← Discover". The empty
  state still reads "No public packages yet." (from source).
- `scope-rows`: each listed package is a row (its title, or `@scope/name` when it has none, kind
  label, version, description) that opens its package page ([Package details](./package-details.md)
  `package-title`). `/@Acme` answers 308 to `/@acme`.
- `scope-api`: `GET /v1/scopes/:scope` returns `scope`, `claimed`, `owner_account_id` and
  `publisher`, and `provider` when the scope lists a feed (`scope-provider`).
- `scope-provider`: since `1fa0eae3` a scope with at least one listed feed shows `section.pv` above
  its rows: "74.0 % on time, last 90 days", Feeds, Publishing, "For sale 2 of 7", "Fastest feed
  every minute", then each feed's title, price, cadence, on-time share, "a day late" when sold, line
  and reading, and "Follow" to the chart app's `/?feedScope=%40acme&follow=1`. A held feed is not in
  it; a feed the relay did not answer keeps its row with no reading. Once staff mark the publisher
  ([Admin moderation](./admin-moderation.md) `provider-mark`) it adds "Verified provider since 22
  Dec 2026", "Private feeds for your desk" with the contact, and "We confirmed who runs this
  account. We did not check the data." The API's `provider` carries `verified_at` (null until
  marked), `feeds`, `publishing_since`, `for_sale`, `fastest_cadence_s` and `on_time_90d`
  (`src/feeds/provider-page.ts`, `provider-facts.ts`). With the community on the page has no
  `section.pv`: the community's profile answers `/@scope` first. The API's `provider` stays.
- `scope-unclaimed`: the API answers 200 `{"scope":"nobody","claimed":false}` for a name nobody
  holds, while its page answers 404: "Nothing published here" with the link "Look for @nobody" to
  the chart app's profile page, or the plain "Page not found" without `OM_REGISTRY_CHART_APP_URL`.
- `scope-platform`: a platform scope (`@om-core`, claimed through the mirror door) carries
  `"publisher":{"scope":"@om-core","mark":"platform"}` in the API, where an ordinary scope has
  `"mark":null`. Its `/@om-core` page answers 404: platform scopes have no public page, and with a
  chart app set that page says "There are no public packages under @om-core", which is not so (a
  known gap: see the [README](./README.md)). So does a package page under it: `/@om-core/vwap-line`
  is 404 while `/v1/packages/om-core/vwap-line` answers 200.
- `scope-card`: `GET /v1/scopes/:scope/card.jpg` returns a JPEG, named by the page's `og:image`.

## How to get to it (user POV)

- Follow the author link on a package page.
- Open `/@scope` directly.

## Driving it with control-om-registry

Preconditions:

- A package was published on this lane ([Publish a package](./publish-a-package.md)); for rows, the
  Indicator on a `REGISTRY_WRUN_KINDS=on` lane.
- `$CR doctor` passes.

- **Open it from the package.** On the package page, `$CR browser find role link click --name "@acme" --exact`,
  then `$CR browser get url` reads `/@acme`. Save the pair; `get text main` reads "@acme",
  "0 public packages" and "No public packages yet." for an ontology-pack-only scope.
- **Rows.** With `@acme/vol-bands` published, the page reads "1 public package" and the row
  "@acme/vol-bands Indicator 1.0.0". `$CR browser find role link click --name "@acme/vol-bands" --exact`
  lands on `/@acme/vol-bands`.
- **Read the scope.** `$CR cli -- curl -fsS http://127.0.0.1:<port>/v1/scopes/acme` returns
  `"claimed":true,"owner_account_id":"acct-dev"`.
- **Share card.** `curl -sS -o /dev/null -w '%{http_code} %{content_type}' …/v1/scopes/acme/card.jpg`
  reads `200 image/jpeg` once the scope page has been opened anonymously; before that it answers
  404, like the package card.
- **Provider block.** On the feeds lane of [Feeds](./feeds.md) "The stranger's surfaces",
  `curl -sS $O/@acme` holds `<section class="pv"`, and `$O/v1/scopes/acme` holds `"provider"`. Its numbers are
  held for 60 seconds.

## Gotchas

- With the community off, the scope page counts listed kinds only, so an ontology-pack-only scope
  reads "0 public packages" while the package page's author card reads "1 package". Publish a listed
  kind to prove rows.
- A scope nobody claimed answers a browser with an HTML 404 page and plain `curl` with JSON.
