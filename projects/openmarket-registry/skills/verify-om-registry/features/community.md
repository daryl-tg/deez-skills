# Community

With the community on, the registry's home becomes a Discover feed with an Agents directory, a
Watches stream, a Saved shelf and a "Surprise me" door. Every listed package, agents included, is
public. A signed-in person can comment on a package and vote on comments, write a review once they
have installed it, save packages for later, pin up to 20 packages to the top of each page, reorder
or hide a page's sections, follow an author, and report a comment or a review for moderation. The
Watches page shows every listed watch pack as one creator row, by default in the week's keyed
shuffle, with its paper book's numbers when it has a trading record; For you, Following and Saved
are views of the same page that switch in place. Since `805cf4a2` no list orders by use and no page
shows an install count. The registry still records what signed-in people do with watches (views,
clicks, outside links, saves, installs), for the engagement report only. A creator's OM Chat
profile picture shows wherever the registry names a person. Since `cd9229c0` (!359) the bare home
is a Discover page of shelves, the header links Discover, Watches, Agents and Indicators,
`/indicators` lists the Indicators, and a publisher's page is a profile grouped by kind that
`/saved`, `/following` and `/me` share.

Re-driven 2026-12-28 on openmarket-registry `0547318a` (three commits since `579e9af6`; fresh
detached worktree, Bun 1.3.14; HTTP only, because Aside reported a newer CLI; lanes 18118 and
18142): the 2026-12-27 scope again, and proved for the first time, the "Return" and "Live chart"
tabs of a row and the Topics rail without publisher names.
Re-driven 2026-12-27 on openmarket-registry `579e9af6` (the same tree as 2026-12-26; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside reported a newer CLI; lane 18166 with an orange
answer that carries no follows token, lane 18142, and lane 18172 on a Mongo store): proved for the
first time, `post-limits`, `report-refusals`, a frozen account's refusal, a follow with no follows
grant, the 21st saved view, and the engagement rows and rank order on Mongo. Not driven: anything
only a browser shows.
Re-driven 2026-12-26 on openmarket-registry `579e9af6` (one commit since `364d63cd`; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside could not connect and also reported a newer CLI;
lanes 18104 and 18194): proved for the first time, `feed-view` and `start-page`, and a feed's
install receipt with the community off. It corrected `surprise` and the gotcha on receipts.
Re-driven 2026-12-25 on openmarket-registry `364d63cd` (14 commits since `3c5d19fc`; fresh detached
worktree, Bun 1.3.14; because Aside could not connect to its browser, the browser steps ran on
`agent-browser`; every community lane again, and lane 18192): proved for the first time, package
titles on the community's lists and the boot's refusal of a bad picture origin.
Re-driven 2026-12-24 on openmarket-registry `3c5d19fc` (the same tree as 2026-12-23; fresh detached
worktree, Bun 1.3.14; because Aside could not connect to its browser, the browser steps ran on
`agent-browser`; new lane 18104 with the people stand-in, a follows grant, commerce, the guide and
search v2): proved for the first time, the 21st pin, moving a pin, the Pinned shelf's fold,
Customize by arrow and by drag, `/discover/reset`, the `pinned` and `profile` beacon sources, the
home's `followed` shelf, the 620 px boundary of the drawer and the pager, the comment preview, Quote
and Share, the 16-megapixel limit, the relay's follow refusals and the notice with Undo, "Purchases
and selling" in the account menu, and an ontology-pack and an empty profile. It corrected one claim:
bare `/` carries neither the Pinned shelf nor Customize; the catalog at `/?catalog=1` does. Not
driven: the `books` shelf, the header pill's slide and the blur, a judge verdict, a prerender's
beacon.
Re-driven 2026-12-23 on openmarket-registry `3c5d19fc` (no community change since `f02f15fd`; fresh
detached worktree, Bun 1.3.14; because Aside's daemon listened but answered nothing, the browser
steps ran on `agent-browser`): the 2026-12-22 HTTP lanes again, and for the first time in a browser
the home's shelf pager on lanes 18130 and 18176 (shown, disabled at each end, scrolled, hidden at
390 px) and the figure card's value above its change. Not driven: the scrollbar's look, since that
browser hides scrollbars, and the 620px boundary itself.
Re-driven 2026-12-20 on openmarket-registry `f02f15fd` (the same tree as 2026-12-19; fresh detached
worktree, Bun 1.3.14; the 2026-12-19 lanes and scripts again, HTTP only, because Aside still
reported a newer CLI, 2.26.1218.1125 over the installed 2.26.1215.1717): the 2026-12-19 HTTP scope
with the same results. The shuffle's key was proved on `/v1/search`, whose lists use the same
`shuffled` as `/watches` and Discover ([Catalog and search](./catalog-search.md) `store-order`);
the `/watches` page itself was not re-read under a second key. A source check corrected one claim:
`/watches` and the Discover shelves shuffle with no test-upload rule. Still not driven in a
browser: the shelf pager, the figure card's layout, the scrollbar and the 620px rule.
Re-driven 2026-12-19 on openmarket-registry `f02f15fd` (two commits since `106a0dfb`, both on the
Discover home; fresh detached worktree, Bun 1.3.14; the 2026-12-18 lanes and scripts again, HTTP
only, because Aside reported a newer CLI, 2.26.1218.1125 over the installed 2.26.1215.1717): the
2026-12-18 HTTP scope with the same results, and the new shelf pager and figure card as served
markup on lanes 18130 (`watches`, `indicators`, `series`, `agents` with a pager; `posts` without),
18176 and 18186, with their rules in the served stylesheet and script. Not driven: the pager's
show, disable and scroll in a browser, the figure card's layout, the scrollbar's look and the
620px rule.
Re-driven 2026-12-18 on openmarket-registry `106a0dfb` (fresh detached worktree, Bun 1.3.14; the
2026-12-17 lanes again with `OM_REGISTRY_RANK_KEY`, HTTP, and Aside's REPL for the browser steps;
the community on lane 18176): by HTTP, the `/watches` row order the same on two reads, no
`[data-cm-section="popular"]` and no install count anywhere (rows, the profile card's data,
`/agents`, `/@acme` reading "13 packages", the Pinned shelf fact), the row button "Install", the
catalog's sort links "Latest" and "Popular", and the engagement counters after the beacon recipe
(view 3, click 1, link 1, save 1, install 1). In Aside, for the first time since 2026-12-08: views
switching in place with a `window` probe and `history.back()`, the hover card and Escape, the header
search dialog to `/?q=desk`, the theme button, `aria-current` moving from Watches to Agents, the
page's own view beacon (view 3 to 4, click 1 to 2), the account menu, the card menu's four items,
Pin to top with the shelf after a reload, Save ("Saved 1"), "Not interested" (the row stays until a
reload, a product gap), Customize with the leftover "Popular this week" switch, and the Filters
drawer with its current controls. Not driven: the pill's slide motion, the key sensitivity of the
shuffle (a second key, test uploads last, publishers new this week last), drag reordering, the 21st
pin, the back restore and the Mongo engagement store.
Re-driven 2026-12-17 on openmarket-registry `25a32e59` (the same product tree as 2026-12-16; fresh
detached worktree, Bun 1.3.14; HTTP only, because Aside still reported a newer CLI,
2.26.1215.1717 over the installed 1.26.1126.1735; lanes 18176 and 18130 with the 2026-12-16 scope
again): proved for the first time, the four refusals of `comment-images`.
Re-driven 2026-12-16 on openmarket-registry `25a32e59` (!361, the one `src/` commit since
`7ddf6303`; fresh detached worktree, Bun 1.3.14; HTTP only, because Aside still reported a newer
CLI, 2.26.1215.1717 over the installed 1.26.1126.1735; lane 18176 with the 2026-12-15 scope again;
lane 18130 with the community, the v2 watch page, search v2 and live shares against a relay stub on
18138): the section a package page marks in the header, the flat switcher's stylesheet, the series
and post heroes on `/watches` with "+ 3 more" and "Open in charts", `last_post_at` and `series` in
`/watches/live`, the home's `series` and `posts` shelves, the v2 watch page's Reviews rail, and for
the first time `comment-actions` (reply, vote, edit, delete and their refusals) and the review's
Helpful, report and delete. The pill's slide, the search dialog and the hover card were not driven.
Re-driven 2026-12-15 on openmarket-registry `7ddf6303` (two commits since `4da4467b`, among them
!359; fresh detached worktree, Bun 1.3.14; HTTP only, because Aside still reported a newer CLI,
2.26.1213.1715 over the installed 1.26.1126.1735; lane 18176 with the community, Indicators, watch
packs, scope review and SSO against a stub on 18178, no people URL; lane 18186 with the community
on and Indicators off): the 2026-12-14 scope again, plus the new home, header, account menu,
`/indicators`, the profile by kind, the profile shell on `/saved`, `/following` and `/me`, and the
row lists on `/agents`. With Indicators off `/indicators` answers 404 while the header still links
it. `discover-home`, `saved`, `following-pages` and `agents-directory` below were corrected.
Re-driven 2026-12-14 on openmarket-registry `4da4467b` (`src/` unchanged since the 2026-12-12 pass;
fresh detached worktree, Bun 1.3.14; HTTP only, because Aside still reported a newer CLI,
2.26.1210.2014 over the installed 1.26.1126.1735; lane 18176 with the community, scope review and
SSO against a stub on 18178, no people URL): the 2026-12-12 scope again, plus Customize read from
the box: hiding `authors` stores `state.preferences.pages.watches.hidden` `["authors"]`, the reload
drops `section[data-cm-section="authors"]` while the form's switch label stays, the stale revision
answers 409 and the restore brings the box back. The save, unsave and hide JSON answers carry no
`notice`; the text below was corrected.
Re-driven 2026-12-12 on openmarket-registry `4da4467b` (one CI-only commit since `fc9fa4bf`; `src/`
unchanged; fresh detached worktree, Bun 1.3.14; HTTP only, with Bun `fetch` scripts, because Aside
still reported a newer CLI, 2.26.1210.2014 over the installed 1.26.1126.1735; lane 18164 with the
community, scope review and SSO, no people URL): `/`, `/agents`, `/surprise`, `/watches` with
`?sort=new`, the live book and its 400, `/?shelf=watches`, the signed-out Following tab, three view
beacons (view 3), the follow link-out, a comment and a 4-star review by form post, a pin. Newly
driven tonight: Customize's page-sections post hiding and restoring `authors` and the same
revision's 409; save and unsave of `/@rival/w1` with `/saved` and its anonymous 303; "Not
interested" dropping a row from `/watches` for that reader; a comment image (stored as webp, served
200 `image/webp` with an `ETag` and the sandbox CSP, a made-up id 404, a file that is not an image
refused). The save and hide JSON answers below were corrected: they sit in a `state` envelope and
carry no `saved_by`.
Re-driven 2026-12-11 on openmarket-registry `fc9fa4bf` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts, because Aside still reported a newer CLI; lane 18164 with the
community, SSO, scope review and four 24-hex seed tokens, no people URL): the home cards, `/agents`,
`/surprise` (303), search, `/watches` with its rows, `?sort=new`, `/watches/live` and its 400,
`?shelf=watches` (303), the signed-out Following line, the view marker (with `ext` for a cross-site
read, none for the owner), three beacons (204) and the bad `csrf` (403) with view 3 on the metrics
port, a comment posted as the page's multipart form (303 to
`?sort=new&notice=comment-posted#comment-<id>`, read back anonymously), "Sign in to comment", the
follow link-out on `/@rival/w1` and `/@rival` after the author's comment, a review read back
anonymously with "4.0", and a pin and unpin through `/discover/catalog/preferences`.
Re-driven 2026-12-10 on openmarket-registry `f87db906` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts; lane 18164 with the community, watch packs, scope review, SSO and
four seed tokens, and lane 18168 with 24-hex account ids for the follow control; no people relay).
Aside still reported a newer CLI, so no browser ran. Proved: the Comments section after !355 (h2
"Comments N", the sort select "Sort comments", no "The conversation" and no footnote; signed out a
read-only "Add a comment…" line ending in "Sign in to comment"; signed in the one-line composer
`textarea#th-draft-root` "Write a comment" with the placeholder "Add a comment…"); a comment posted
by form (303 to `?sort=new&notice=comment-posted#comment-<id>`) and read anonymously; a 4-star
review by form after an install receipt, read anonymously; an upvote with `aria-pressed="true"`; a
comment report with "A moderator will take a look"; new, the follow control's link-out (an icon link
named "Follow @rival on OpenMarket"); the view beacon's marker rules, four 204s and the 403, view 3,
click 1, link 1; "Popular this week @acme/desk 3 people this week" with `?via=popular`, `@acme/desk`
first on `/watches` and on the catalog's Popular sort; `?sort=new`, `?topic=macro`, the live book
and its 400, the signed-out Following tab, `/?shelf=watches`; `/`, `/agents`, `/surprise`; a pin and
an unpin by JSON with the Pinned shelf after a reload; the agent public with the community on. Not
re-driven: follows through the relay and the follows grant, creator pictures, comment images,
Customize, Save, Not interested and paging.
Re-driven 2026-12-09 on openmarket-registry `caeca839` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts that send cookies by hand; lane 18164 with SSO and the follows
grant against an orange and auth stub on 18170, the stand-in people relay on 18166 and four seed
tokens with 24-hex ids; restarted once with no people key). No browser was driven: Aside reported
a newer CLI and the update is the operator's call. Proved for the first time: follows that ride
the session's follows grant (the relay's log shows the grant's token on every follow call and the
registry's own key only on the bulk picture read), a renewal after the relay refused the token,
the 503 page while the auth service is down, the dead grant's "Your sign-in ended. Sign in
again." with the session cookie cleared, the Popular catalog order (`/?catalog=1&sort=installs`
led by the watch three people engaged with), the pin JSON's 404 for a missing package and the
composer's refusal of a file that is not an image. Re-driven from the served pages and by form
post: the view beacon's marker rules, its 204s and 403 and the five counters (view 3, click 1,
link 1, save 1, install 2), "Popular this week" with "@acme/desk 3 people this week", the four
landmarks, the three sorts and an unknown sort, paging to "all caught up", `?topic=macro`, the
live book and its 400, `/?shelf=watches`, the signed-out Following and Saved views and the Saved
view for two accounts, "Authors to follow" without the viewer, the row pictures and the letter
"M", `/`, `/agents`, `/surprise`, follow, unfollow and a manual-policy request and its cancel with
the relay's log, `/following` and `/following/authors`, the pin and unpin JSON with the Pinned
shelf after a reload, Save and Not interested, a comment with an image, a 4-star review, an
upvote, a comment report, the community queue's dismiss, and signed-out pictures from the public
profile. Not driven, because each needs a browser: the beacon fired by the page, views switching
in place, the hover card, the Filters drawer, Customize, the card menu's own clicks and every
screenshot.
Re-driven 2026-12-08 on openmarket-registry `3859a2f2` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lane 18164 with the stand-in people relay on 18166 and four seed tokens with
24-hex ids, and lane 18168 restarted with the community on against a tharamine stub on 18170). New
in the nine commits since `52176278` and proved for the first time: the view beacon
(`view-beacon`: the marker on a non-owner's watch page only, `ext` on a cross-site arrival, 204 for
the beacon, its repeat and the owner, 403 for a bad `csrf`, and `om_registry_engagement_total` at
view 3, click 1, link 1, save 1 and install 2), the beacon fired by the page itself (a row click
raised view and click by one and took `?via=` out of the address bar), "Popular this week" with
"@acme/desk 3 people this week" linking `?via=popular` on the first load, Popular as the default
sort leading with that watch, an unknown sort reading as Popular, the three tabs with Saved
(`?tab=saved` signed out, empty and with a saved watch; the rail's Saved link), views switching in
place (sort, tab and Back without a new document), the mascot loading template and its PNG,
"Authors to follow" leaving out the viewer, and signed-out pictures read from the public profile
(`creator-pictures`). Re-driven on the same run: the four landmarks, the pictures and the letter
"M", the hover card and Escape, paging to "all caught up", `?topic=macro`, the live book and its
400, `/?shelf=watches`, the signed-out Following tab, the Filters drawer with the Agent filter,
`/surprise`, follow from a row's card, the Following tab, pin and unpin with the shelf after a
reload, Customize ("Pinned", "Watches", "Popular this week", "Authors to follow"), Save and Not
interested, the Author box's follow, unfollow and manual-policy request and cancel with the relay's
log, `/following` and `/following/authors`, a comment with an image, a 4-star review, an upvote, a
comment report and the community queue's dismiss. Not re-driven: Save from a Related card (not
offered to `other-token` on `/@acme/vol-bands`) and the `/agents` card pictures.
Re-driven 2026-12-07 on openmarket-registry `52176278` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lane 18134 with the stand-in people relay on 18136): the anonymous home and
`/agents`, `/watches` with its four landmarks, the pictures (`IMG`, and `SPAN` for `@mandy`), the
row pill "Install, 1 install" and "Popular today" after one versionless resolve (once the 60-second
corpus cache turned over), the hover card and Escape, paging to "You’re all caught up",
`?topic=macro`, the live book and its 400, `/?shelf=watches`, the signed-out Following tab, the
Filters drawer with the Agent filter and `/surprise`. Signed in: Follow from a row's card
("Following 1", the relay's `POST /chat/follows/bobby`), the Following tab, pin and unpin, Customize
hiding and restoring "Authors to follow", Save ("Saved 1"), Not interested, Follow and Unfollow in
the Author box, the manual-policy request and its cancel, the header picture, a comment with an
attached image (`comment-images`, proved for the first time), a 4-star review, an upvote and a
comment report. Save from a Related card was not offered on `/@acme/vol-bands` this run.
Re-driven 2026-12-06 on openmarket-registry `5c7fcfd1` (fresh detached worktree, Bun 1.3.14, Aside's
REPL; lane 18134 with the same env as below and the stand-in relay on 18136; 17 listed packages, 13
of them watch packs). Scope: `/` and `/watches` anonymous; "Popular today" appearing after one
versionless resolve and not after a tarball download or an install receipt, with that row's pill
reading "Install, 1 install"; the hover profile card signed out ("Sign in to follow @acme") and
signed in ("Follow @rival"), and following from it; the Following tab listing the followed author's
watches; Pin to top, the Pinned shelf after a reload, Unpin; Customize hiding and restoring "Authors
to follow"; Save ("Saved 1") and Not interested; the Author box's follow, a manual-policy request
and its cancel, an unfollow, `/following/authors`, and the relay's own log of each call; pictures in
the header, the Author box, `/agents` and a comment, and the letter "M"; the Filters drawer (a
`dialog`, page scroll locked) with the Agent filter to `/?catalog=1&kind=agent-plugin` and the lock
released; a comment, a 4-star review read back anonymously, an upvote (`aria-pressed` true), a
comment report and the community queue's dismiss; `/surprise`, `/watches/live` and its 400, and
`/?shelf=watches`. Not re-driven: `?sort=new`, `?topic=`, the pin and page-sections JSON doors,
`/saved` from a Related card. The back restore was attempted and stays pending (see Gotchas).

Last verified 2026-12-05 on openmarket-registry `5c7fcfd1` (fresh detached worktree, Bun 1.3.14,
Aside's REPL; lane 18124 with `OM_REGISTRY_COMMUNITY=1 OM_REGISTRY_KEY_LOGIN=1
REGISTRY_WRUN_KINDS=on OM_REGISTRY_ENGINE_BUNDLE=on OM_REGISTRY_SCOPE_REVIEW=on
OM_REGISTRY_REACH=on` (retired since `805cf4a2`: logged and ignored), the watch-pack env,
`OM_REGISTRY_PEOPLE_URL` at the repo's stand-in relay on 18126 with `OM_REGISTRY_PEOPLE_KEY` and
`OM_REGISTRY_AVATAR_IMAGE_ORIGINS=http://127.0.0.1:18126`, and three seed tokens whose accounts are
24-hex ids; 14 listed packages, 12 of them watch packs, one with a paper record). Scope: `/watches`
anonymous and signed in as creator rows (the install pill, the "Alerts when" and book heroes, the
"$" badge, "Runs an agent"), the left rail's Browse and Topics, `?sort=new`, `?topic=macro`,
"Authors to follow", `?after=` paging, the signed-in Following tab with no follows, `/watches/live`
and its 400, `/?shelf=watches` (303), the bookmark Save and the rail's Saved count, the ⋯ menu's Pin
to top filling the left rail's Pinned shelf, the Customize dialog hiding "Authors to follow", Reset
and switching it back; following an author from a package's Author box, a follow request to a
manual-policy author and its cancel, an unfollow, `/following` and `/following/authors`; creator
pictures in the header, the Author box, the `/watches` rows, a comment, the `/agents` cards and the
agent listing editor, and the letter for a picture from an origin off the list; `/`, `/agents` and
`/saved` signed in; posting a comment. Driven 2026-12-04 on `9dddc92b` and not again: the pin JSON
and its refusals, the page-sections JSON and its 409, Not interested, the Filters drawer with the
Agent filter, `/surprise`, a 4-star review after an install receipt, an upvote and a comment report.
Driven 2026-12-03 on `83624184` and not again: save and unsave from a package page's Related card,
sign-out from "Account details" on `/me`, the community queue's dismiss and the "Needs om with
agents" chip. Limitations: "Popular today" did not show on that run (see Gotchas), and the series
and post heroes, "+ N more", the hover profile card, the back restore, Follow on a row, the
Following tab with follows and the live numbers' flash were not driven; the Free filter and
`price=paid` (last driven 2026-12-02), comment images, replies, edits and deletes, "Helpful" votes,
review reports, a paid row, the drawer's narrow-screen layout, the 21st pin, drag reordering, the
arrow buttons and the narrow-screen rails were not driven; search v2 and the search judge were off.

## Sub-features

- `site-header`: every community page's header holds `nav.site-links` "Registry" with Discover
  (`/`), Watches (`/watches`, only while watch packs are on), Agents (`/agents`), Indicators
  (`/indicators`, shown even while Indicators are off) and, with the guide on, Guide last (from
  source). The current page's link is `class="active" aria-current="page"` with a `span.site-pill`.
  Since `25a32e59` a package page marks its kind's section (`packageNavSection` in
  `src/server.ts`): a watch pack Watches (while that link shows), an Indicator Indicators, an agent
  Agents. Any other kind, `/@scope`, `/me`, `/saved` and `/following` mark none. The switcher has no
  track: muted labels, and a flat tint behind the active one (served stylesheet; the look needs a
  browser). Going from Watches to Agents moves `aria-current` to Agents (driven in Aside; the
  pill's slide was not measured). Saved and Following are no longer header links. There is no
  header searchbox: the button "Search OpenMarket" (`aria-controls="header-search-dialog"`) opens
  `dialog#header-search-dialog` with focus in its `input[type=search]` "Search OpenMarket…";
  typing "desk" and Enter lands on `/?q=desk`. The theme button reads "Theme: auto. Switch to
  light"; a click sets `data-theme="light"` on the root and renames it "Theme: light. Switch to
  dark". Signed out the header ends with "Sign in" (`a.btn.btn-small` to `/login`).
- `account-menu`: signed in, the `details` "Open account menu" holds the name with "@scope · View
  profile" (to `/@scope`, or `/me` for an account with no scope, which reads the name alone: "victor
  View profile"), Saved (`/saved`) and Following (`/following`) with their counts as `<em>` above
  zero, "Your watches" (`/me#my-watches`), "Your agents" (`/me#my-agents`), the Theme choice
  (`data-theme-choice` auto, light, dark), "Purchases and selling" (`/me#selling`, only with
  `OM_COMMERCE=1`), "Account" (`/me#account`) and "Sign out". "Purchases and selling" was opened
  live 2026-12-24 and lands on that section. "Guide" is a header link, never a menu item.
- `discover-home`: bare `/` (no query but `home`, and no `om_shelf=indicators` cookie) is the
  Discover home: `main.dh`, h1 "Discover" (signed in, "Welcome back, <username>"), the lede
  "Watches, agents and indicators people are opening this week", then shelves
  `section[data-home-section]` in the order `watches`, `indicators`, `followed` (signed in, only
  when a followed author has work), `books`, `series`, `agents`, `posts`, each card
  `[data-home-item="@scope/name"]` and each shelf linking out (Indicators to `/indicators`). An
  empty shelf is left out. Since `f02f15fd` (!365) every shelf but `posts` carries a pager after its
  "See all" link in `.dh-head`: `span.dh-pager[data-home-pager]`, served `hidden`, holding two
  `button.dh-page` named "Scroll <shelf title> back" and "Scroll <shelf title> forward" ("Scroll
  Trending watches back", "Scroll Live series forward", "Scroll Agents back"). From source
  (`HOME_SHELF_SCRIPT` in `src/community/discover/home-shelf-script.ts`), the page script shows the
  pager only while the row overflows, disables back at the start and forward at the end, and one
  click scrolls the row by 90% of its width (`scrollBy`, smooth unless `prefers-reduced-motion:
  reduce`); at 620px and under the stylesheet hides the pager (shown at 621) and the row is swiped.
  Since `9caf4abd` (!364) a figure card (the `books` and `series` tiles, and the watches shelf's
  figure) puts the change under the value: `span.hm-tile-fig` is a grid holding `b.hm-tile-v` ("59
  %") and then `span.hm-chg[data-tone]` ("+1 %"), and the sparkline sits at the card's foot. The
  shelf rows (`.hm-scroll`) get a 10px pill scrollbar whose thumb darkens on hover or focus, and
  Firefox's `scrollbar-width: thin`. The home has no "Surprise me". Any other query (`/?catalog=1`,
  `/?q=vol`, a filter or a page) and the cookie `om_shelf=indicators` keep the catalog
  (`data-catalog-root`): h1 "Discover", "Surprise me", the "Shelf" navigation (All, Watches,
  Indicators), the "Sort packages" navigation (Latest, Popular) and a card per package (title,
  description, kind chip, `@author`, date, a price only when priced) with a ⋯ menu. Empty, the
  catalog reads "NO PACKAGES FOUND". "Popular" (`/?catalog=1&sort=installs`; the sort links read
  "Latest" and "Popular") is each row's place in the week's keyed shuffle (`discover:catalog`,
  `shufflePlaces` in `src/community/discover/index.ts` over `shuffled` in
  `src/server/rank-order.ts`), and the home's watch and Indicator shelves use the same shuffle; no
  install or engagement count orders them. The home's copy still speaks of use: the lede and the
  shelf "Trending watches — Most opened, saved and installed this week" (product gap, live). The
  `followed` shelf is titled "New from people you follow", links "Following →" to `/following` and
  sits after `watches` and `indicators`. "See all" goes to `/watches` for the watches and series
  shelves, `/indicators` and `/agents`. In the catalog's Shelf navigation, All is
  `/?catalog=1&shelf=all`, Watches `/watches` and Indicators `/?catalog=1&shelf=indicators`.
- `indicators-directory`: `/indicators` (needs `REGISTRY_WRUN_KINDS=on` as well as the community;
  otherwise 404) shows h1 "Indicators", "Studies you add to an OpenMarket chart. Each row shows
  what it draws.", the "Pane" chips (All, "Price overlays", "Lower pane", each with its count; the
  current one `aria-current="page"`), a Sort (`?sort=popular|newest`; Popular is the week's keyed
  shuffle, `discover:indicators`, from source), and one `li.lr-row` per
  Indicator (`data-lr-name="@scope/name"`) with its legend "What it draws" (`data-glyph`, the
  output's colour). `?pane=lower` keeps only the Indicators that draw in a lower pane. Agents are
  never listed. Empty, it reads "No indicators yet.".
- `profile-by-kind`: with the community on, `/@scope` is a profile: `h1.pf-name`, the handle and
  facts, the tabs `nav.pf-tabs` "Profile" (Published with its count; the owner also gets Saved,
  Following and Manage), the chips `nav.pf-kinds` "Kinds" (All, then each kind with a count,
  `href="/@scope?kind=<kind>"`), and one `section.pf-kind[data-kind]` per kind in the order
  watch-pack, agent-plugin, wrun-indicator, then the rest; each shows six and "Show all N"
  (`a.pf-kind-all`) when it has more, and agents and Indicators are `ol.lr-list` rows.
  `?kind=<kind>` shows that kind in full with its chip current; an unknown kind reads as All.
  `/saved`, `/following` and `/me` carry the same shell with their own tab current. An ontology-pack
  shows as `section[data-kind="ontology-pack"]`, but only to an internal session: with nothing else
  in the scope, anyone else reads "No public packages yet.".
- `card-menu`: every card, catalog row, agents card, Watches post, Saved card, package-page trail
  card and author-page card carries a ⋯ menu (`cardActionsMenu` in `src/community/card-menu.ts`), a
  `<details>` whose summary is labelled "More actions for <title>". Open, it holds the buttons "Pin
  to top" (or "Unpin"), "Save" (or "Unsave"), the link "Copy link" and the button "Not
  interested" (signed in on `/watches`, driven in Aside: "Pin to top", "Save", "Copy link", "Not
  interested"). Signed out, Pin to top and Save are links to `/login?next=…` and Not interested is
  left out.
- `pins`: Pin to top posts `action=pin-package`, `id=@scope/name` and `csrf` to
  `/discover/catalog/preferences` with no revision. The JSON answer is
  `{"ok":true,"state":{"preferences":{…,"pinnedPackages":[…]},"pinned":true,"toast":"Pinned to the
  top.","shelf_card":{"kind":"watch-pack","html":…}}}`, newest pin first; `unpin-package` answers
  `"pinned":false` and "Unpinned.". A form post answers 303 to `<next>?notice=pinned`. An unknown
  package answers 404 `not_found` ("That package is not here."), and no session 401
  `sign_in_required`. The 21st pin answers 400 "You can pin up to 20 packages. Unpin one first.".
  Pinning a package that is already pinned stays 200 at the limit. `action=pin-package-up` and
  `pin-package-down` move a pin and, unlike a pin, need the `revision`; a stale one answers 409
  "Your catalog settings changed in another tab. Reload and retry your change.". No page draws a
  control for that move.
- `pinned-shelf`: signed in, the catalog (`/?catalog=1`), `/agents`, `/watches` and `/saved` show
  the region "Pinned": a disclosure whose summary reads "Pinned" and the count, over the pins of
  that page's kinds (every kind on the catalog and `/saved`, watch packs on `/watches`, agents on
  `/agents`), each a link with its scope, kind and at most one fact: a book's return or "last post
  …", else none ("Pinned 1 @rival/w1 @rival Watch"; `shelfFactOf` in `src/community/pinned-shelf.ts`
  writes no install count). On `/watches` it sits in the left rail. With no pins nothing shows
  (`pinnedShelf` writes only a template); the first pin made from the menu stamps the shelf in
  without a reload, and it stays after a reload. Signed out there is no shelf. Bare `/`, the
  Discover home, has no shelf, no Customize link and no card menus, and `/@scope` has card menus but
  no shelf (live 2026-12-24). A click on the summary folds the shelf, and it stays folded after a
  reload (`localStorage` `om-cm-pinned-closed:<page>` is `1`).
- `customize`: signed in, the same four pages show the link "Customize this page"
  (`#cm-customize-<page>`; on `/watches` an icon link in the header), which opens the dialog
  "Customize this page": "Drag a section, or use the arrows. Switch a section off to hide it.", one
  row per section with a switch named by the section and the arrow buttons "Move <Section> up" and
  "Move <Section> down" (disabled at the ends), then "Reset" and "Done". The main list's switch is
  disabled. The sections are, on `/watches`, Pinned, Watches, Popular this week and Authors to
  follow (a stored `movers` reads as `popular`; `src/community/page-sections.ts`); the "Popular this
  week" switch is still offered although nothing draws that box any more (product gap, live). On
  `/agents` they are Pinned, From OpenMarket and Community; on `/saved` Pinned and Saved packages;
  on the catalog (`/?catalog=1`) Pinned and Packages. Switching "Authors to follow" off and pressing
  Done drops that box, and it stays gone after a reload; switching it on brings it back. The form is
  `action=page-sections` with `page`, the `revision`, `section` repeated in order and `shown` for
  each visible section; the JSON answer carries `"pages":{"watches":{"order":[…],"hidden":[…]}}`
  inside `state.preferences`, and the same revision again answers 409 `unavailable`. The Customize
  form keeps the switch "Authors to follow" either way, so the box itself is
  `section[data-cm-section="authors"]`. "Move Authors to follow up" and dragging a row both reorder
  the list.
- `watches-page`: `/watches` (anyone; 404 while watch packs are off) has three columns. The left
  complementary "Browse watches" holds the navigation "Browse" ("For you", "Following", "Saved N")
  and the navigation "Topics": up to eight keywords that two or more watches carry, each a link with
  its count ("sol 6", "macro 3"); `?topic=<word>` keeps only those watches and names the current
  link "Clear topic <word>". Signed in, the Pinned shelf sits there too. The rail's "Saved N" links
  to `/watches?tab=saved` (the header's Saved still goes to `/saved`). The middle holds h1
  "Watches", the navigation "Which watches" (For you, Following, Saved; on 2026-12-08 it showed at
  1000 px wide and not at 1440), the navigation "Sort watches" with the icon links "Popular" (the
  default, a bare `/watches`), "Active" (`?sort=active`) and "Newest" (`?sort=new`); the current one
  has `aria-current="page"`, and an unknown value reads as Popular. Then the region "Watches" with
  up to 8 rows (`main` carries `data-ws-stream`, not `data-cm-discover`). Popular is each watch's
  place in the week's keyed shuffle (`discover:watches`, `watchSortKey` in
  `src/community/discover/index.ts`): one row of each publisher per round, publishers in an order
  keyed by `OM_REGISTRY_RANK_KEY` and the rank week, and publishers whose first public row is from
  this week after everyone (`shuffled` in `src/server/rank-order.ts`, from source; the same
  function's key and rounds are live on `/v1/search`, [Catalog and search](./catalog-search.md)
  `store-order`). Unlike the Indicator store, `/watches` passes no test-upload rule (`shufflePlaces`
  in `src/community/discover/index.ts` calls `shuffled` without one). No engagement or install count
  moves it; two reads give the same order (live). The right complementary "Around the watches" holds
  only "Authors to follow"; the "Popular this week" box is gone. Authors to follow lists up to six
  authors, the most watches first, then by handle (`authorsOf` in
  `src/community/discover/watches-rail.ts`), never the signed-in viewer's own scope, each the
  author's picture or letter, the link "@scope", "N watches", a Follow control ("Sign in to follow
  @scope" when signed out) and a whole-row link "Open @scope". There is no keys legend. Topics leave
  out a keyword that is a publisher's own handle (`acme`, `@rival`) and one that a single watch
  carries (live 2026-12-28: "macro 2" and "solana 2" alone).
- `watches-views`: every tab, sort link, Browse and Topics row and "See every watch" button carries
  `data-ws-view`. With the script, a click fetches the view and swaps the stream, the navigation
  and the empty state in the same document (the section is `aria-busy` meanwhile, and the mascot
  shows after 300 ms), and pushes the URL; Back and Forward swap through `popstate`. Paging shows
  the same mascot (`div.ws-loading`, cloned from `template[data-ws-loading]`, an image from
  `/static/png-<hash>.png` or `gif-<hash>.gif`). Without the script each link is a plain page load.
- `view-beacon`: with the community on, a watch page that a signed-in person who is not its owner
  opens carries a hidden `span[data-cm-view="/@scope/name/view"][data-cm-view-csrf]`, plus
  `data-cm-view-ext="1"` when the request's `Sec-Fetch-Site` was `cross-site` or `none` and it was
  not a prerender. The page's script posts `csrf` and the URL's `via`, or `ext=1` with no `via`, to
  `POST /@scope/name/view` with `Accept: application/json` once the page is shown (after
  `prerenderingchange` for a prerender), then takes `via` out of the address bar. The route answers
  204 for a first view, a repeat, the owner, a package that is not a watch pack and a signed-out
  JSON post; a bad `csrf` answers 403 `form_not_verified`. It writes a `view` row, a `click` row too
  when `via` is `watches`, `popular`, `pinned` or `profile`, or a `link` row when `ext=1`, one row
  per person, watch and kind a UTC day, never for the owner. Every `/watches` row link carries
  `?via=watches` (and "+ N more"), a Pinned shelf card `?via=pinned` and an author's works in
  `/@scope?view=pane` `?via=profile` (the profile's own cards carry no `via`); `popular` stays a
  valid source for old links from the retired box. In Aside, signed in, a click on the row link
  `/@rival/w1?via=watches` landed on `/@rival/w1` with no `via` and moved the metrics from view 3,
  click 1 to view 4, click 2. An unknown `via` writes only the view. The counters rise a moment
  after the 204.
- `engagement`: no list and no page reads the rows; they feed only the engagement report
  (`scripts/engagement-report.ts`). A Save writes a `save` row and an install receipt an
  `install` row (the receipt's `edge`, [Watch pack page](./watch-pack-and-trading-record.md)
  `install-receipt`). Each new row counts in `om_registry_engagement_total{kind}` (`view`,
  `click`, `link`, `save`, `install`, each listed at 0 from boot); failed writes count in
  `om_registry_engagement_write_failures_total{kind}`. `om_registry_engagement_read_capped_total`
  is still registered in `src/metrics.ts` and nothing increments it (from source). Without
  `OM_REGISTRY_MONGO_URL` the store is memory and empties on restart.
- `watch-row`: a row is `article.ws-post`: a whole-card link "Open <title>", the creator's picture
  (`img.ws-ava`, or a letter), the handle link "@scope", the listed time ("just now", "5m ago", then
  a date), a bookmark "Save <title>" (a `/login?next=` link when signed out), "Copy link to <title>"
  and the ⋯ menu, then the watch art, h2 "<title>" and the button "Install" (`button.ws-install`, no
  count; `data-ws-installed-n` is gone). One hero follows. With a paper record it is the book: the
  image "$" named "Money step · paper book", "Return since start", the figure ("-0.20%"), a curve
  image named "<title> book, N points." and P&L, Win, Trades and Drawdown. Without one it is "Alerts
  when <first source>" ("Alerts when 📈 BINANCE_FUTURES:BTCUSDT"). The foot reads the price chip for
  a priced watch, the "$" badge for a money step, "Runs an agent" for a pack that pins an agent, and
  "no alert yet" or "last alert …". A live share on a public door, with search v2 on, shows its
  newest alert lines ("2h ago Upbit notice number 7") with "+ 3 more" after three (`watchPostHtml`
  in `src/community/discover/watches-page.ts`); one that names a feed shows a chart card with the
  chip "Open in charts" to `<chart app>/new?symbol=OM:feed:<scope>/<name>` (only with
  `OM_REGISTRY_CHART_APP_URL`); a row with a paper book that has a closed trade and a feed shows the
  tabs "Return" ("+0.10%", P&L, Win, Trades) and "Live chart", in the served page up to a minute
  after the record lands (live 2026-12-28; the switch between them was not pressed). Hovering a
  handle for about 0.4 s shows the profile card `div.ws-pcard.is-shown`: the picture, the follow
  control, the name ("bobby"), "@scope", "Publishes watches on <keywords>." and "N watches", with no
  install count (`data-author-installs` is gone; live: "rival @rival Publishes watches on alerts,
  btc. 2 watches" with Follow); Escape hides it. Signed out the control is the link "Sign in to
  follow @scope"; signed in it is the button "Follow @scope" (the row's own control stays hidden,
  `data-ws-follow-for`). From source, coming back to `/watches` restores the loaded rows and the
  scroll position (`om-ws-kept` in `sessionStorage`).
- `watches-paging`: without the script the last row is followed by the link "Keep exploring" to
  `/watches?after=<sort key>:<@scope/name>` (for Popular minus the watch's place in the shuffle, a
  whole number at or below 0, `after=-7%3A%40<scope>%2F<name>` after the eighth row; for Active the
  activity time; for Newest the first publish time); that page holds the next rows and ends in
  "You’re all caught up" (U+2019). With the script the link is gone and the next rows load as the
  reader nears the end. `&fragment=1` answers the same rows as a bare `div[data-ws-fragment]`.
  `/?shelf=watches` answers 303 to `/watches`.
- `watches-following`: `?tab=following` signed out shows h2 "Watches from people you follow",
  "Sign in to see the watches of the authors you follow." and a sign-in link with
  `next=%2Fwatches%3Ftab%3Dfollowing`. Signed in with no follows it reads "Nothing from your authors
  yet" and "Follow an author and their watches land here". After a follow it lists that author's
  watch packs, minus the ones marked Not interested, and the Browse rail reads "Following1".
- `watches-saved`: `?tab=saved` lists the watch packs the viewer saved, in the current sort.
  Signed out it shows h2 "Your saved watches", "Sign in to see the watches you saved." and a sign-in
  link with `next=%2Fwatches%3Ftab%3Dsaved`; signed in with none it reads "Nothing saved yet",
  "Save a watch with its bookmark and it lands here." and a "See every watch" button. The empty
  states' "See every watch" buttons switch in place (`watches-views`).
- `watches-live`: `GET /watches/live?names=@a/b,…` (at most 12 names) answers, with `cache-control:
  private, max-age=30`, an object per listed watch pack with something to say: `book`, `series`
  (`html`, the drawn chart, for a share that names a feed) and `last_post_at` (a share on a public
  door that has posted). Without a relay a watch with no record is left out
  (`{"@acme/desk":{"book":"-0.20%"}}`). No names, an empty list or a bad name answers 400
  `bad_request` ("names: a comma-separated list of @scope/name").
- `watch-post-save`: the row's bookmark "Save <title>" posts to `/@scope/name/save`; the menu then
  offers "Unsave", and the left rail's "Saved N" moves without a reload. With `Accept:
  application/json` the answer is `{"ok":true,"state":{"saved":true,"saved_count":<the viewer's
  saves>,"toast":"Saved to your finds."}}`, with no count of the package's savers and no `notice`
  (the code rides only the no-JS 303 as `?notice=saved`; `respond` in `src/community/guard.ts`);
  `/@scope/name/unsave` answers `"saved":false` and the toast "Removed from saved finds.". Saving
  another account's watch pack also writes a `save` engagement row (`engagement`).
- `not-interested`: the menu's "Not interested" posts to `/@scope/name/hide`
  (`{"ok":true,"state":{"hidden":true,"toast":"You will see less like this."}}` as JSON; the no-JS
  post lands on `?notice=hidden`). In the browser the toast "You will see less like this." shows,
  but the row stays in the stream until a reload; after the reload it is gone for that reader
  (product gap, live 2026-12-18; on 2026-12-07 the row left at once).
- `follow`: with `OM_REGISTRY_PEOPLE_URL` set, a package page's Author box ("Author", the picture,
  "@rival", "bobby · 42 followers") and the author page carry a Follow form (`form.cm-follow`)
  posting to `/people/follow`, `/people/unfollow` or `/people/cancel-request`. The button is named
  "Follow @<username>" (the person's username, not the scope); after a follow it is "Unfollow
  @bobby". Following an author whose policy is manual sends a request: the button is "Cancel your
  follow request to @mandy" and reads "Cancel request"; cancelling puts "Follow @mandy" back. With
  script the control swaps in place; a form post answers 303 to `next` with
  `?notice=followed|requested|unfollowed|request-cancelled` (and an Undo form after an unfollow,
  from `&undo=<id>`). `Accept: application/json` answers
  `{"ok":true,"state":{"account","username","state"}}`, and, from source, a relay 5xx answers 503
  "The people graph did not answer.". Since `34ba4c34` the person's own graph calls carry the
  session's follows grant, not a key the browser holds ([Sign-in](./sign-in-and-account.md)
  `follows-grant`): the relay sees `Authorization: Bearer <the grant's access token>` on `POST
  /chat/follows/<username>`, the deletes, the relationship and following reads and the viewer's own
  profile read. When the relay answers 401 the registry renews the token once and repeats the call.
  A renewal the auth service refuses ends the session (303 to `<next>?notice=session-ended`, "Your
  sign-in ended. Sign in again."); one that gets no answer shows the 503 page "The sign-in service
  did not answer. Try again in a moment.". From source, a session with no grant reads "Follows are
  not available for this sign-in. Sign out and sign in again to follow people here.". The relay's
  refusals come back as code `unavailable` with its own word: 403 `FOLLOW_BLOCKED`, 429
  `FOLLOW_RATE_LIMITED` with `retry_after`, 400 `FOLLOW_CEILING`.
- `follow-link-out`: with no `OM_REGISTRY_PEOPLE_URL` (the boot log reads "no people URL: Follow
  links out") and `OM_REGISTRY_CHART_APP_URL` set, a signed-in viewer sees the Author box's and
  the author page's Follow as an icon link with no visible text:
  `a.cm-follow-out` with `aria-label="Follow @rival on OpenMarket"`, `title="Follow on
  OpenMarket"` and an add-friend mark, to `<chart app>/chart/user/<username>` (since `1e43a6fc`;
  it read "Follow on OpenMarket" before). It shows only when the author's account id is a 24-hex
  id and the registry has cached the author's username, which a comment or review by that author
  does; otherwise there is no control. Signed out, the link is "Sign in to follow @rival".
- `following-pages`: signed in, `/following` and `/following/authors` carry the profile shell with
  the Following tab current (signed out, no shell), then the navigation "Following sections" with
  "New releases" and "Authors you follow N". With the people relay, `/following/authors` holds the
  searchbox "Search followed authors", sort "Recently followed" and "Name", one row per followed
  author ("bobby", "@rival", "Latest: @rival/w9 ↗", "Following") and "Someone worth discovering"
  with other authors and their Follow controls; the old "YOUR PEOPLE" and "A few good people change
  the feed." intro is gone. With no people URL it shows h1 "Your people, in one place." and "This
  sign-in cannot reach your follows.".
- `creator-pictures`: a person's OM Chat picture shows in the header's account menu
  (`img.cm-avatar`), the Author box, the author page, the `/watches` rows and "Authors to follow"
  (`ws-ava`), comments (`th-avatar`), reviews (`rv-avatar`), agent cards and an agent's publisher
  line (`ag-who`) and the agent listing editor. The pictures come from the relay's `POST
  /chat/rooms/profiles/bulk` with `OM_REGISTRY_PEOPLE_KEY`, which since `34ba4c34` does nothing
  else; a signed-in viewer's own picture is also read with their follows grant (`GET
  /chat/rooms/profiles/<id>`). From source, a bulk read the relay refuses with 401 answers 502 "The
  people graph refused the registry's own key.". With no people key, on the direct tharamine
  topology (`THARAMINE_INTERNAL_URL` and `THARAMINE_INTERNAL_SERVICE_KEY` with the service
  identity), a signed-out page reads each owner's public profile, `GET
  <tharamine>/api/v2/users/profile/<id>` with no authorization, and takes `data.profileUrl`
  (`readPublicProfile` in `src/community/people/graph.ts`). Pictures show only from an origin on
  `OM_REGISTRY_AVATAR_IMAGE_ORIGINS` (every page's `img-src` names them); a picture from any other
  origin, or none, draws the first letter instead ("M"). An account id that is not 24 hex characters
  always draws the letter. An entry in `OM_REGISTRY_AVATAR_IMAGE_ORIGINS` that is not a bare https
  origin stops the boot (live 2026-12-25): "must use https (http is allowed for a loopback host
  only)", "is not an absolute origin" or "must be a bare origin with no path, query, fragment or
  credentials".
- `catalog-filters`: under the sort links sits the disclosure "Filters" and "Showing N of N
  packages". Opening it turns its panel into a modal dialog (`role="dialog"`, `aria-modal="true"`,
  label "Filters") with h2 "Filters", "Clear all", "Close filters" (the close button and the
  backdrop, `src/community/discover/catalog-page.ts`), Sort, the Type checkboxes with their counts
  ("Indicator 7", "Agent 5", "Watch 3"), Publisher, Keywords, the Price radios "All", "Free" and
  "Paid", Saved views, Start page, Display options, "Save current view", "Reset" and the button
  "Show N packages", whose count follows the checked boxes ("Show 15 packages", with Agent checked
  "Show 5 packages"). While it is open the page's root has `overflow: hidden`. "Show N packages"
  closes it, puts back the root's overflow and lands on `/?catalog=1&kind=<kind>` with "Showing N of
  N packages" and only that kind's cards; with "Free" picked too the URL adds `&price=free`.
  `/?catalog=1&price=paid` on a lane with no priced rows reads "NO PACKAGES FOUND". The panel is 374
  px wide in a 390 px window, 380 at 620 and 420 from 621; Escape closes it; the results are one
  column up to 620 px and two from 621.
- `discover-reset`: `POST /discover/reset` with `csrf` clears what the person hid or tuned: JSON 200
  `{"ok":true,"state":{"cleared":N,"toast":"The mix is back to the defaults."}}`, a form post 303 to
  `/?notice=reset`. A bad `csrf` answers 403 `form_not_verified`, no session 401 `sign_in_required`,
  and a `GET` 404.
- `search-judge`: a staging-only check of search results (`src/search/judge.ts`).
  `OM_REGISTRY_SEARCH_JUDGE=1` needs `TYPESAFE_API_KEY` and `OM_REGISTRY_SEARCH_JUDGE_ACCOUNTS`,
  refuses `NODE_ENV=production`, and logs "search check lane ENABLED (OM_REGISTRY_SEARCH_JUDGE=1,
  staging only) for 1 account(s)". `/discover/judge` answers 403 "This check is not available to
  this account." to anyone not on the list, and 400 to a listed account whose search has one word. A
  real verdict calls a fixed external URL: live verification pending. `/discover/miss` answers 204
  with or without a search; no route reads that log.
- `agents-public`: an agent-plugin is listed, searchable and readable at its URL by anyone; the
  internal-only gate in [Package details](./package-details.md) applies only while the community is
  off.
- `agents-directory`: `/agents` shows h1 "Agents", "Agents and skills for OpenMarket. Install one
  and it joins your roster, ready to mention in any room.", the navigations "Type" ("All 2", "Chat
  2") and "Sort" (Popular, the week's keyed shuffle `discover:agents`; Newest), the searchbox
  "Search agents", then the sections "From OpenMarket" (platform scopes; absent on a lane) and
  "Community" with its count, each an `ol.lr-list` of rows (`li.lr-row[data-lr-name]`: title, by
  line, the type chip "Chat" with no install count, `agentRowHtml` in
  `src/community/discover/agents-page.ts`) where cards stood before `cd9229c0`.
- `surprise`: `/surprise` answers 303 to a package page with `?found=<why>` (to `/` when nothing is
  listed). A lane whose packages are all new always reads `fresh`; from source (`FOUND_REASONS` in
  `src/community/discover/rank.ts`) the others are `new`, `unreviewed`, `small-creator`, `discussed`
  and `anything`.
- `feed-view`: `/?feed=for-you`, `fresh`, `loved` or `streams` answers another Discover page, a
  stream of cards with "Surprise me" at the top; an unknown word reads as `for-you`, and `streams`
  holds watches only. `&fragment=1` answers the next cards alone, not a page. From source it also
  takes `mix`, `like`, `q` and `page` (`discover` in `src/community/discover/index.ts`).
- `start-page`: a signed-in person chooses what bare `/` opens, from the saved-views controls of
  `/?catalog=1`. The form posts `csrf`, `revision`, `next`, `action=set-start` and `kind` to
  `/discover/catalog/preferences` and answers 303. `kind=browse` is the usual Discover home
  ("Welcome back, <name>"); `kind=home` shows "Good things to open next" under "Your registry", with
  New arrivals, From creators you follow and Recommended, each with Move up, Move down and Hide;
  `kind=view` with a saved view's `id` answers 303 from `/` to that view
  (`/?catalog=1&kind=wrun-indicator`). `action=create-view` with a `name` saves the view. A wrong
  `kind` or `id` answers 400 "The catalog settings were invalid."
- `saved-view-limit`: a person keeps 20 saved views; the 21st answers 400 "The catalog settings were
  invalid. Review the form and try again.".
- `discussion`: a package page shows h2 "Comments N" (`h2#the-conversation`) and the sort select
  "Sort comments" (Best, New, Top), with no intro line or footnote under them. Signed in, the avatar
  sits beside a one-line textbox "Write a comment" ("Add a comment…") that opens into the box with
  formatting buttons and "Comment" on click; signed out, the same line is read-only and ends in the
  link "Sign in to comment". The form posts `multipart/form-data` to `/@scope/name/discussion` with
  `csrf`, `next`, `parent`, `client_id`, `body` and `action=post`, and answers 303 to
  `?sort=new&notice=comment-posted#comment-<id>`. A posted comment shows on the anonymous page. Its
  author sees Reply, Quote, Share, Edit and Delete; others see "Upvote comment by @…", "Downvote
  comment by @…", Reply, Quote, Share and "Report comment by @…". The composer's "Preview comment"
  shows a PREVIEW box: `action=preview` with `Accept: application/json` answers `state.preview` as
  escaped HTML and posts nothing, and an empty one 400 "Write something before posting.".
- `comment-actions`: a reply posts the same form with `parent=<comment id>`. `POST
  /@scope/name/discussion/<id>/vote` with `dir=1` or `-1` answers 303, or with `Accept:
  application/json` `{"ok":true,"state":{"score":3,"mine":1}}`; a comment starts at 1, its author's
  own. `…/<id>/edit` with `body` lands on `?notice=comment-edited#comment-<id>` and marks the
  comment "edited"; `…/<id>/delete` lands on `?notice=comment-deleted#discussion`, and a comment
  with replies reads "Deleted by the author." above them. A vote on your own comment (403 "You
  cannot vote on your own comment.") and an edit of someone else's (403 "Only the person who wrote
  it can do that.") are refused. Quote opens "Reply to @…" with the comment as `> …` lines; without
  script, `?reply=<id>&quote=1` prefills the same. Share copies `…?comment=<id>#comment-<id>`
  ("Direct comment link copied."), and that link opens on the comment.
- `comment-images`: with `OM_REGISTRY_COMMENT_IMAGE_DIR` set (default `./data/comment-images`; from
  source, S3 when `S3_BUCKET` is set), the comment form is `multipart/form-data` with a file input
  `name="image"` (`image/png`, `image/jpeg`, `image/webp`). A fifth image in one comment is refused
  with "Up to 4 images per comment." (400), a file over 5 MB with "Choose an image up to 5 MB."
  (413), another type, a picture over 16 megapixels (4097 by 4096) or one with an edge over 8192 px
  with "Choose a PNG, JPEG or WebP image up to 5 MB." (415), and a post that would pass 30 images in
  24 hours with "You can upload 30 images a day. Try again later." (429). Those statuses and the
  code `bad_request` come with `accept: application/json`; the plain form answers 200 with the
  sentence in the composer. A posted image is re-encoded to webp and shown in the comment as
  `/@scope/name/discussion/images/<22-character id>`, which answers 200 `image/webp` with an `ETag`
  and `content-security-policy: default-src 'none'; sandbox`, to anyone who may read the package; an
  unknown id answers 404. The file lands as `<id>.webp` in the directory
  (`src/community/threads/attachments.ts`, `serveImage`). A 4096 by 4096 PNG is accepted and served
  as a webp of 1600 by 1600.
- `reviews`: `?tab=reviews` shows "What users say" and "Be the first to share what worked.". The
  "Write a review" form (combobox "Version", radios "1 star" to "5 stars", "Your experience in one
  line", "What worked? What could be better?", "Post review") appears only for an account with
  proof of use (see Gotchas). A posted review shows "Installed", the stars, the title, the body,
  "Helpful (0)" and "Delete your review"; the page header reads "4.0 (1 review)". Another reader's
  `POST /@scope/name/reviews/<id>/helpful` turns it to "Helpful (1)" and a second one back; on your
  own review it answers 403 "You cannot mark your own review helpful.". "Delete your review" posts
  `/@scope/name/reviews/delete`.
- `saved`: a package page's Related card carries "Save @scope/name" for the other packages (the
  Discover cards save through their ⋯ menu); it turns to "Unsave @scope/name". `/saved` is the
  profile shell with the Saved tab current: h1 the viewer's name (`h1.pf-name`), "Surprise me", the
  Pinned shelf, h2 "Saved", then one row per saved package (`li.cm-saved-row`, with "Unsave"), or
  "Your next good find belongs here." when empty; "YOUR SAVED FINDS" and "Keep a good thing close."
  are gone since `cd9229c0`. Anonymous, it answers 303 to `/login?next=%2Fsaved`.
- `community-report`: a review is reported the same way (`subject=review`). "Report comment by @…"
  opens the dialog "Report this comment" with radios "Spam or manipulation", "Harassment or abuse"
  and "Private information" and "Send report". Sending shows "Thanks. A moderator will take a look."
  and the comment joins the community queue ([Admin moderation](./admin-moderation.md)).
- `report-refusals`: a report that names neither a review nor a comment answers 400 "Choose a review
  or a comment to report."; one with no known reason 400 "Choose why this needs a look."; an unknown
  comment 404 "That comment is not here."; and one already taken down 400 "That comment is no longer
  up.".
- `post-limits`: a comment holds 10,000 characters and a review 5,000 with a title of 120; one more
  answers 400 and names the `field`. A post from another site answers 403 `form_not_verified` ("The
  request did not come from this site."). An account staff froze cannot post or pin: 403
  `not_allowed`, "Your account cannot post right now: <the moderator's note>".
- `follow-no-grant`: with the follows grant off, or a session that holds none, "Follow" answers 403
  "Follows are not available for this sign-in. Sign out and sign in again to follow people here.".
- The 21st pin, drag reordering, and the Watches page's back restore and the live numbers' flash:
  live verification pending. So are the `pinned` and `profile` click sources, a prerendered page's
  beacon, the header pill's slide, and the shuffle under a second `OM_REGISTRY_RANK_KEY`. The
  engagement rows and counters behave on a Mongo store as in memory (2026-12-27).

## How to get to it (user POV)

- Open the registry's home; pick Discover, Watches, Agents or Indicators in the header, and Saved,
  Following or "View profile" in the account menu. The header's round buttons open the search
  dialog ("Search OpenMarket") and switch the theme.
- Open a card's ⋯ menu to pin, save, copy or hide it; "Customize this page" orders and hides the
  page's sections.
- On a package page, write in "Write a comment", or open Reviews and select "Write a review". On a
  follow-only watch page (watch page v2) there are no tabs: its rail's Reviews section shows the
  average, or "No ratings yet", and five links "Rate 1 star" to "Rate 5 stars"
  (`a.rv-rate-star`) that open the review form at `?tab=reviews&rating=N#write-review`, through
  `/login` when signed out. With the v2 page on this holds for every watch pack.
- On a package page's Author box, select "Follow @<username>"; open Following in the header to see
  the people you follow.

## Driving it with control-om-registry

Preconditions:

- A lane started with
  `OM_REGISTRY_COMMUNITY=1 OM_REGISTRY_ADMIN_ACCOUNTS=acct-dev REGISTRY_WRUN_KINDS=on`, the SSO
  env against an orange stub ([Sign-in](./sign-in-and-account.md) `sso-sign-in`; the stub maps a
  ticket letter to each seed token's account id, so each web session is that account),
  `OM_REGISTRY_COMMENT_IMAGE_DIR` pointed at a scratch directory, both seed tokens and
  `OM_REGISTRY_RANK_KEY` (`openssl rand -base64 32`, 44 characters; without it the lane refuses to
  boot, see Gotchas). The boot log prints `discovery and community ENABLED` and `community stores
  = memory`.
- `@acme/vol-bands` and the agent-plugin `@acme/desk-tutor` published with `dev-token`
  ([Publish a package](./publish-a-package.md)).
- For Watches, add the watch-pack env from [Watch pack page](./watch-pack-and-trading-record.md)
  (`WATCH_PACK_KINDS_ENABLED=on`, the dummy topics service and an https share origin) and
  `OM_REGISTRY_NEW_NAME_BURST=30`. Publish the paper desk `@acme/desk` and push its paper record
  before the first load of `/watches`, then more than eight other watch packs (nine one-watch packs
  `@rival/w1` to `w9` from `other-token`, each with its own watch slug) so the stream has two
  pages.
- For people and pictures, serve the repo's stand-in relay on a free agent port from a scratch
  script: `createStubRelay()` from `src/community/people/stub-relay.ts` (import it by absolute path
  from the driven worktree), with `keys` mapping each seed token to `{userId, username}`,
  `directory` mapping each user id to a username, `followerCounts`, `manual` for an author whose
  follows become requests, and `avatars` mapping user ids to picture URLs. The relay answers 401 to
  any request without a bearer, so serve the pictures from a wrapper in the same script
  (`/pic/b.svg` before `relay.handle`). Start the lane with
  `OM_REGISTRY_PEOPLE_URL=http://127.0.0.1:<relay port>`,
  `OM_REGISTRY_PEOPLE_KEY=<a key in relay.keys>` and
  `OM_REGISTRY_AVATAR_IMAGE_ORIGINS=http://127.0.0.1:<relay port>`, and give the seed tokens 24-hex
  account ids. For follows add the four grant names of [Sign-in](./sign-in-and-account.md)
  `follows-grant`; the stub mints `follows` tokens per exchange, adds each access token to the
  relay's `keys` (as that person) and `followsKeys`, and answers `…/follows/renew` and
  `…/follows/revoke`. The ids are
  (`"dev-token":{"account_id":"aaaaaaaaaaaaaaaaaaaaaaaa","tier":"pro"}`, `bbbb…` for
  `other-token`, `cccc…` for a third token that owns `@mandy`); point
  `OM_REGISTRY_ADMIN_ACCOUNTS` at the admin's hex id. The boot log reads `community stores =
  memory (people graph at http://127.0.0.1:<relay port>)`.
- `$CR doctor` passes. Use a browser session of its own (`AGENT_BROWSER_SESSION`).

- **Anonymous.** `$CR browser open $O/`; the cards name both packages. Save the pair. Click "Agents";
  the URL is `/agents`. `curl -s -o /dev/null -w '%{http_code} %{redirect_url}' $O/surprise` reads
  303 and a package URL. `GET /v1/search?q=tutor` names the agent.
- **Shelf pager.** On a lane whose home has a shelf of four or more watch cards (lane 18130's
  `watches` served seven on 2026-12-19), open `/` at 1280x900. In
  `section[data-home-section="watches"]`, the button "Scroll Trending watches back" is visible and
  disabled and "… forward" is enabled; the `.hm-scroll` row's `scrollLeft` reads 0. Click forward
  and wait about 1 s: `scrollLeft` moved by about 90% of the row's `clientWidth`, settled on a card
  (588 of 732 px at 760 wide on 2026-12-23), and back is enabled. Click forward until it is
  disabled, then back once. A shelf that fits (lane 18130's one-card `indicators` and `agents`)
  keeps `[data-home-pager]` hidden, and `posts` has none. At 390 px wide both buttons are hidden.
  Over HTTP, `curl -s $O/` shows only the served markup, with every pager `hidden`.
- **Watches.** `$CR browser open $O/watches` anonymously; save the pair. A snapshot shows the
  complementaries "Browse watches" and "Around the watches", the navigations "Sort watches" and
  "Topics", and one article per row with "Open <title>", "@scope" and "Install" (no count). Read
  the pictures with
  `$CR browser eval 'JSON.stringify([...document.querySelectorAll("article.ws-post")].map(a=>[a.querySelector("[data-author-handle]")?.textContent,a.querySelector(".ws-ava")?.tagName]))'`:
  `IMG` for an author with an allowed picture, `SPAN` (the letter) otherwise. `curl -s $O/watches`
  (no script) holds 8 rows and ends in "Keep exploring"; fetch its href and the same href with
  `&fragment=1`: the page ends in "You’re all caught up". Open `?sort=new` (the current sort link is
  "Newest") and `?topic=macro`. `curl "$O/watches/live?names=@acme/desk,@rival/w1"` answers the
  desk's `book` only; `names=bad` answers 400; `curl -sI "$O/?shelf=watches"` answers 303 to
  `/watches`. `curl "$O/watches?tab=following"` reads "Sign in to see the watches of the authors
  you follow.".
- **The view beacon.** Give the lane a fourth seed token (`v1-token`, `dddd…`) so three accounts
  besides the owner can engage with `@acme/desk`, and add it to the relay's `keys`. Sign each
  account in
  through SSO with `curl` (GET `/login`, keep the transaction cookie, GET `/sso?ticket=<that
  account's letter plus 42 characters>`, keep the `Set-Cookie` session value). As `other-token`, `GET /@acme/desk` and read
  `data-cm-view-csrf`; as `mandy-token` send `-H 'sec-fetch-site: cross-site'` (the marker gains
  `data-cm-view-ext="1"`); as `v1-token` send `same-origin` (no `ext`). The owner's page, an
  anonymous page and an agent's page carry no marker. Then
  `curl -s -o /dev/null -w '%{http_code}' -X POST $O/@acme/desk/view -H "cookie: <session>" --data-urlencode csrf=<token>`
  with `via=watches` for `other-token`, `ext=1` for `mandy-token` and nothing more for `v1-token`:
  each 204, and so are a repeat and the owner's post; `csrf=nope` with `Accept: application/json`
  answers 403. Wait 300 ms for the queue. Second view:
  `curl -s $O+1/metrics | grep ^om_registry_engagement_total` reads view 3, click 1, link 1. A Save
  (`POST /@rival/w2/save` with `csrf`) raises `save`, an install receipt `install`. Read
  `/watches` before and after the beacons: the Sort navigation's current link is "Popular"
  (`href="/watches"`), there is no `section[data-cm-section="popular"]`, and the row order is the
  same, since engagement orders nothing.
- **The beacon from the page.** In the browser, sign in as `v1-token` with `next=/watches` and
  click a row's `a.ws-stretch` (`href="/@rival/w1?via=watches"`): the tab lands on `/@rival/w1`
  with no `via`, and the metrics' `view` and `click` each rise by one (2026-12-18: view 3 to 4,
  click 1 to 2).
- **Header.** Click the button "Search OpenMarket": the dialog opens with focus in
  `input[type=search]`; type "desk" and press Enter: the URL is `/?q=desk`. Click the theme button
  "Theme: auto. Switch to light": the root's `data-theme` is `light` and the button reads "Theme:
  light. Switch to dark". From `/watches` click Agents: `aria-current="page"` moves to Agents.
- **Views in place.** On `/watches` set `window.__probe` with an `evaluate`, click the Sort link
  "Newest": the URL is `?sort=new`, the current link is "Newest" and `window.__probe` is still set.
  `evaluate(() => history.back())` puts Popular back in the same document. At a 1000 px wide
  viewport the navigation "Which watches" shows; its Saved link switches to `?tab=saved` in place.
  Signed out that view reads "Your saved watches"; signed in as `v1-token` (who saved `@rival/w2`)
  it lists that one watch, and as `mandy-token` it reads "Nothing saved yet".
- **Authors to follow.** Read `[data-cm-section="authors"]` as `other-token` (owner of `@rival`):
  it lists `@acme` and `@mandy` but not `@rival`; as `dev-token` it lists `@rival`.
- **Hover card.** Hover the first row's `a.ws-handle[data-author-handle]` and wait about 0.7 s;
  read `document.querySelector(".ws-pcard.is-shown").innerText` ("rival @rival Publishes watches
  on alerts, btc. 2 watches" and Follow on 2026-12-18). Press Escape: the card is gone.
- **Account menu.** Signed in as a person with no scope, open "Open account menu": it lists the
  name with "View profile", Saved, Following, "Your watches", "Your agents", the Theme group (Auto,
  Light, Dark), Account and "Sign out".
- **Follow from a row.** Signed in as `dev-token`, hover a `@rival` handle; the card's
  `form.cm-follow button` is "Follow @rival". Click it: the page reloads on `/watches` and the
  Browse rail reads "Following1". `/watches?tab=following` then lists the `@rival` packs (minus a
  hidden one), and the relay logs `POST /chat/follows/bobby`.
- **Pin.** Sign in as `dev-token` with `next=/watches`. There is no region "Pinned" yet. Open a
  row's menu with `$CR browser click "article.ws-post summary"`, then `find text "Pin to top" click
  --exact`: the left rail shows "Pinned 1" with that watch ("@rival/w1 @rival Watch" on 2026-12-18,
  no install count) without a reload, and it is still there after a reload and on `/` and
  `/saved`. Second view: `POST /discover/catalog/preferences` with the session cookies, `Accept:
  application/json`, the page's `csrf`, `action=pin-package` and another `id` answers
  `pinnedPackages` with both names. Unpin it the same way.
- **Customize.** Click the link "Customize this page": the dialog lists Pinned, Watches (its switch
  disabled), "Popular this week" (a leftover, see `customize`) and "Authors to follow", with Move
  up and Move down disabled at the ends, Reset and Done. Click the switch "Authors to follow", then
  "Done": that box is gone, also after a reload. Reset alone does not bring it back; switch it on
  and press Done. Second view: the page-sections JSON post (fields in `customize`) answers
  `"hidden":[]`, and the same revision again answers 409.
- **Save and hide a row.** Click a row's bookmark "Save <title>": the left rail reads "Saved 1" and
  the row's menu offers "Unsave". Open another row's menu and click "Not interested": the toast
  reads "You will see less like this." and the row stays in the stream; reload, and it is gone
  (product gap, see `not-interested`).
- **Follow.** Signed in as `dev-token`, open a package of another account's scope (`/@rival/w1`):
  the Author box shows the picture, "bobby · 42 followers" and "Follow". Click the button "Follow
  @bobby": it turns to "Unfollow @bobby". `/following/authors` lists bobby; `/following`'s
  "Authors you follow" reads 1. On a package of the manual-policy author (`/@mandy/m1`), "Follow
  @mandy" turns to "Cancel your follow request to @mandy"; click it and "Follow @mandy" is back.
  Click "Unfollow @bobby" on `/@rival/w1`. Second view: the relay's own log shows `POST
  /chat/follows/bobby`, `DELETE /chat/follows/requests/mandy` and `DELETE /chat/follows/bobby`.
- **Pictures.** Signed in, read `src` of the header's `img.cm-avatar`, the Author box's image, a
  comment's `.th-avatar` and the `.ag-who` on `/agents` and `/me/agents/@acme/<agent>/edit`: each
  names the relay's picture URL. `@mandy`, whose picture sits on an origin off the list, shows "M".
- **Filters.** On `/`, `$CR browser find text "Filters" click`; `snapshot -i -c` lists the
  dialog's controls (listed in `catalog-filters`). Check "Agent N" by its ref, wait about a second
  for the count, then click the "Show N packages" button by its ref: the URL is
  `/?catalog=1&kind=agent-plugin`, the page reads "Showing 5 of 5 packages" on a lane with five
  agents, and the cards are the agents. Read the drawer's state with
  `$CR browser eval 'JSON.stringify({open:document.querySelector("[data-catalog-drawer]")?.open,role:document.querySelector("[data-catalog-drawer-panel]")?.getAttribute("role"),overflow:document.documentElement.style.overflow})'`
  while it is open and after it closes.
- **Comment.** Sign in as `other-token` (on 2026-12-05 `dev-token` commented on its own agent the
  same way). On `/@acme/desk-tutor`, fill "Write a comment" by its ref,
  click "Comment". The URL gains `?sort=new&notice=comment-posted#comment-<id>` and "Comments 1".
  Second view: an anonymous `curl` of the page contains the comment's text.
- **Review.** `POST /v1/packages/@acme/desk-tutor/1.0.0/install-receipt` with `other-token`. Open
  `?tab=reviews`, click "Write a review", check "4 stars" by its ref, fill the two textboxes, click
  "Post review". Second view: the anonymous reviews tab contains the title, "1 review" and "4.0".
- **Follow link-out.** On a community lane with no people URL, `OM_REGISTRY_CHART_APP_URL` set and
  seed tokens whose account ids are 24-hex, let the orange stub give the same ids to two SSO
  identities. Publish `@rival/w1` with the second token, sign in as that author and post one
  comment on it (this caches the username), then sign in as the first and read `/@rival/w1` and
  `/@rival`: each holds `a.cm-follow-out` named "Follow @rival on OpenMarket". Before the
  comment, neither page has a Follow control.
- **Save.** On `/@acme/vol-bands`, whose Related card shows "Save @acme/desk-tutor", click it; it
  reads "Unsave @acme/desk-tutor", and `/saved` shows the card. Unsave it again.
- **Comment image.** In the same comment, attach a PNG to `input[type=file][name=image]` before
  clicking "Comment". Aside's REPL takes a path, not a buffer: write the bytes with
  `fs.writeFile('./artifacts/probe.png', …)` and pass that path to `setInputFiles`. The comment
  shows an `img` whose `src` is `/@acme/desk-tutor/discussion/images/<id>` and whose
  `naturalWidth` is the PNG's. Second view: an anonymous `curl -D -` of that URL answers 200
  `image/webp` with the sandbox CSP, the file sits in `OM_REGISTRY_COMMENT_IMAGE_DIR`, and a made-up
  id answers 404.
- **Signed-out pictures from the public profile.** A lane with no `OM_REGISTRY_PEOPLE_KEY`:
  `OM_REGISTRY_COMMUNITY=1`, the watch-pack env, `OM_REGISTRY_PEOPLE_URL`,
  `OM_REGISTRY_AVATAR_IMAGE_ORIGINS` and `THARAMINE_INTERNAL_URL` all at one Bun stub, with
  `THARAMINE_INTERNAL_SERVICE_KEY`, `OM_REGISTRY_ORANGE_SERVICE_PRIVATE_KEY` (a throwaway ES256
  key), `OM_REGISTRY_ORANGE_SERVICE_KID` and `OM_REGISTRY_SSO_ALLOW_SELF_SIGNED=1` (the boot log
  reads `tharamine topology = direct`). The stub answers
  `GET /api/v2/users/profile/<24 hex>` with `{"data":{"profileUrl":"http://127.0.0.1:<stub>/pic/b.svg","displayName":"…"}}`
  and serves the picture. Publish a watch pack from a seed token whose account is that id, then
  open `/watches` anonymously: the row's `img.ws-ava` names the stub's picture, the package page's
  Author box shows it too, and the stub's log shows the profile read with no `Authorization`.
- **Report.** Sign in as `dev-token` (sign out first). Click "Upvote comment by @acct-other"
  ("@bobby" on a lane with the people relay): the button's `aria-pressed` is `true`. Open
  `/@acme/desk-tutor?report=<comment id>#report`, keep "Spam or manipulation", click "Send report".
  The page shows "Thanks. A moderator will take a look."

## Gotchas

- A lane with no `OM_REGISTRY_RANK_KEY` stops at boot ("OM_REGISTRY_RANK_KEY is required while the
  public face is on; refusing to boot"), and `$CR up` then prints "registry exited before it
  answered /v1/health" (`parseRankKeyEnv` in `src/server/rank-order.ts`). `OM_REGISTRY_REACH=on`
  left in an old env only logs "OM_REGISTRY_REACH is retired and ignored".
- The Popular order is fixed for a rank week and a key: a beacon, a save or an install never moves
  a row, so a test that expects a watch to rise after engagement is stale. To see a different
  order, boot with another key (not driven).
- `/watches` reads a corpus snapshot cached for 60 seconds (`CORPUS_TTL_MS` in
  `src/community/discover/index.ts`), so a change made within a minute of the last load shows only
  after the cache turns over.
- A signed-out post to `/@scope/name/view` answers 204 only with `Accept: application/json`, as the
  page's script sends it; a plain form post answers the guard's 303 to `/login`.
- The beacon's rows are one per person, watch and kind a UTC day, and the process remembers the
  ones it queued: a second view the same day changes no counter.
- After an in-place view switch Playwright's `goBack()` waits for a navigation that never comes;
  call `history.back()` in an `evaluate` and wait for the URL instead.
- Through Aside's REPL the row's "⋯" menu (`article.ws-post summary`) answered once and then
  timed out as "not ready" after a pin reloaded the page. Opening the row's `details` and clicking
  the menu item from an `evaluate` (by its text, "Unpin" or "Not interested") works every time.
- A review needs proof of use. Driven: an install receipt. From source
  (`src/community/reviews/participation.ts`): a follow receipt, a purchase grant or a subscription
  grant also count, and the scope owner never qualifies. Without one, the tab shows only the empty
  state.
- From source (`receiptKindRefusal`), the receipt routes accept Indicators and agents only with the
  community on; without it they answer 422 `receipts_unsupported_kind` for anything but a watch
  pack. The one exception, driven 2026-12-26: a feed's install receipt is always accepted (200 with
  an `edge`), while its follow receipt is 422.
- `find role link click --name "Report comment by @…"` changes only the hash; the dialog appears
  when the page is opened at `?report=<comment id>#report`.
- "Sign out" is inside the header's closed account menu ("Open account menu"; see `account-menu`
  and [Sign-in and the account page](./sign-in-and-account.md)), and in the open Account section
  of `/me` (`h2#account`), which needs no disclosure since `cd9229c0`.
- A watch pack whose `parts` pin an agent carries the chip "Needs om with agents"
  (`span.cm-needs`) on its Discover card ([Watch pack page](./watch-pack-and-trading-record.md)
  `watch-parts`).
- The comment's controls depend on who reads it: its author sees Edit and Delete, everyone else
  sees votes and Report.
- The "Show N packages" count follows a checkbox after a short delay; a snapshot taken straight
  after the check still shows the old count.
- The bundle-engine agent publishes only with `OM_REGISTRY_ENGINE_BUNDLE=on`, and a held package
  ([Scope review](./scope-review.md)) is missing from search until an admin approves it (driven),
  and from source from every listing (`isListingEligible` in `src/server/listing-predicate.ts`).
- The Watches page keeps every watch's trading-record headlines for 60 seconds, and a record PUT
  does not clear that cache: push the record before the first `/watches` load, or wait a minute.
- Under `?sort=active` a watch's place is its newest activity: its last fill (a priced watch: its
  last closed trade), else its latest publish, so a paper record two hours old sorts below packs
  published a minute ago.
- The ⋯ menu is a closed `<details>` that a snapshot shows as an unnamed group; open it through
  its summary (`summary[aria-label^="More actions"]`), then click the item by its text.
- Customize's Reset puts back the default order and leaves hidden sections hidden; switch them on
  again before Done.
- Saved is no longer a header link: it sits in the account menu with its count in an `<em>`
  ("Saved1" read as one name), so match it by its `/saved` href.
- The series and post heroes need a live share with a public door, and the post hero also
  `OM_REGISTRY_SEARCH_V2=1`; the recipe is in [Watch pack page](./watch-pack-and-trading-record.md)
  ("Share a watch live"). The page's list is kept for a minute, so a first post takes that long to
  show. A lane with a dummy topics service shows only book and "Alerts when" heroes.
- In Aside's snapshot the review form's star radios are named with the star glyph ("4 stars★"); a
  regex `^4` finds them.
- On 2026-12-06, with 13 watch packs, the scripted `/watches` already held all 13 rows and "You’re
  all caught up" when first read, with no "Keep exploring" link, so the back restore could not be
  told from a fresh load (the navigation also reported `navigate`, not `back_forward`). Driving
  the restore needs more watch packs than the first load pulls in.
- The people graph caches every profile, picture or none, for ten minutes with no flush: set the
  relay's `avatars` before the first page view, and keep the relay running: a relay that forgets
  a session's follows token answers 401, the registry asks the auth service to renew it, and a
  stub that refuses ends the session with "Your sign-in ended. Sign in again.".
- Pictures wait at most two seconds for the relay (`PICTURES_DEADLINE_MS`); past that the page
  draws letters.
- A signed-out picture on registry-staging proves nothing alone: the profile cache keeps any
  picture a signed-in visitor read for 10 minutes (`PROFILES_CACHE_TTL_MS`). Prove the keyless read
  with control authors whose picture exists at `https://assets.openmarket.xyz/avatar/<id>_v<n>`
  but whose signed-out `/@scope` shows the letter before the deploy (2026-12-08: `jensenkau`,
  `justintg`, `prysm`, `ryanng0611`). After the deploy each shows `img.cm-avatar-xl` with its own
  id.
- The site reports no build. Confirm the rollout in Loki,
  `https://logs.productionv2.int.tharamine.com` over plain HTTP: `/loki/api/v1/series` with
  `match[]={namespace="user-service", pod=~"openmarket-registry.*"}` lists a new ReplicaSet within
  about 25 minutes of the main pipeline's `task manifest Production`. A 3-day `query_range` times
  out; ask for one hour at a time.
- Saving a view needs the current settings revision: read it from the previous answer's
  `state.preferences.revision`, or the save is refused before the limit is.
