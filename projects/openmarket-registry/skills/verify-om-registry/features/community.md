# Community

With the community on, the registry's home becomes a Discover feed with an Agents directory, a
Watches stream, a Saved shelf and a "Surprise me" door. Every listed package, agents included, is
public. A signed-in person can comment on a package and vote on comments, write a review once they
have installed it, save packages for later, pin up to 20 packages to the top of each page, reorder
or hide a page's sections, follow an author, and report a comment or a review for moderation. The
Watches page shows every listed watch pack as one creator row, newest activity first, with its
paper book's numbers when it has a trading record. A creator's OM Chat profile picture shows
wherever the registry names a person.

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
OM_REGISTRY_REACH=on`, the watch-pack env, `OM_REGISTRY_PEOPLE_URL` at the repo's stand-in relay on
18126 with `OM_REGISTRY_PEOPLE_KEY` and `OM_REGISTRY_AVATAR_IMAGE_ORIGINS=http://127.0.0.1:18126`,
and three seed tokens whose accounts are 24-hex ids; 14 listed packages, 12 of them watch packs, one
with a paper record). Scope: `/watches` anonymous and signed in as creator rows (the install pill,
the "Alerts when" and book heroes, the "$" badge, "Runs an agent"), the left rail's Browse and
Topics, `?sort=new`, `?topic=macro`, "Authors to follow", `?after=` paging, the signed-in Following
tab with no follows, `/watches/live` and its 400, `/?shelf=watches` (303), the bookmark Save and the
rail's Saved count, the ⋯ menu's Pin to top filling the left rail's Pinned shelf, the Customize
dialog hiding "Authors to follow", Reset and switching it back; following an author from a package's
Author box, a follow request to a manual-policy author and its cancel, an unfollow, `/following` and
`/following/authors`; creator pictures in the header, the Author box, the `/watches` rows, a
comment, the `/agents` cards and the agent listing editor, and the letter for a picture from an
origin off the list; `/`, `/agents` and `/saved` signed in; posting a comment. Driven 2026-12-04 on
`9dddc92b` and not again: the pin JSON and its refusals, the page-sections JSON and its 409, Not
interested, the Filters drawer with the Agent filter, `/surprise`, a 4-star review after an install
receipt, an upvote and a comment report. Driven 2026-12-03 on `83624184` and not again: save and
unsave from a package page's Related card, sign-out from "Account details" on `/me`, the community
queue's dismiss and the "Needs om with agents" chip. Limitations: "Popular today" did not show on
that run (see Gotchas), and the series and post heroes, "+ N more", the hover profile card, the back
restore, Follow on a row, the Following tab with follows and the live numbers' flash were not
driven; the Free filter and `price=paid` (last driven 2026-12-02), comment images, replies, edits
and deletes, "Helpful" votes, review reports, a paid row, the drawer's narrow-screen layout, the
21st pin, drag reordering, the arrow buttons and the narrow-screen rails were not driven; search v2
and the search judge were off.

## Sub-features

- `discover-home`: `/` shows the navigation "Registry" (Discover, Agents, Watches when watch packs
  are on, Saved, Following), the searchbox "Search OpenMarket", h1 "Discover", "Surprise me", the
  "Shelf" navigation (All, Watches, Indicators), the "Sort packages" navigation (Latest, Popular)
  and a card per package with "Install @scope/name, N installs" and a ⋯ menu. Empty, it reads "NO
  PACKAGES FOUND".
- `card-menu`: every card, catalog row, agents card, Watches post, Saved card, package-page trail
  card and author-page card carries a ⋯ menu (`cardActionsMenu` in `src/community/card-menu.ts`), a
  `<details>` whose summary is labelled "More actions for <title>". Open, it holds the buttons "Pin
  to top" (or "Unpin"), "Save" (or "Unsave"), the link "Copy link" and the button "Not
  interested". Signed out, Pin to top and Save are links to `/login?next=…` and Not interested is
  left out.
- `pins`: Pin to top posts `action=pin-package`, `id=@scope/name` and `csrf` to
  `/discover/catalog/preferences` with no revision. The JSON answer is
  `{"ok":true,"state":{"preferences":{…,"pinnedPackages":[…]},"pinned":true,"toast":"Pinned to the
  top.","shelf_card":{"kind":"watch-pack","html":…}}}`, newest pin first; `unpin-package` answers
  `"pinned":false` and "Unpinned.". A form post answers 303 to `<next>?notice=pinned`. An unknown
  package answers 404 `not_found` ("That package is not here."), and no session 401
  `sign_in_required`. From source, a 21st pin answers 400 "You can pin up to 20 packages. Unpin one
  first.".
- `pinned-shelf`: signed in, `/`, `/agents`, `/watches` and `/saved` show the region "Pinned": a
  disclosure whose summary reads "Pinned" and the count, over the pins of that page's kinds (every
  kind on `/` and `/saved`, watch packs on `/watches`, agents on `/agents`), each a link with its
  scope, kind and one fact ("@rival/w9 @rival Watch 0 installs"). On `/watches` it sits in the left
  rail. With no pins nothing shows (`pinnedShelf` in `src/community/pinned-shelf.ts` writes only a
  template); the first pin made from the menu stamps the shelf in without a reload. Signed out
  there is no shelf.
- `customize`: signed in, the same four pages show the link "Customize this page"
  (`#cm-customize-<page>`; on `/watches` an icon link in the header), which opens the dialog
  "Customize this page": "Drag a section, or use the arrows. Switch a section off to hide it.", one
  row per section with a switch named by the section and the arrow buttons "Move <Section> up" and
  "Move <Section> down" (disabled at the ends), then "Reset" and "Done". The main list's switch is
  disabled. The sections are, on `/watches`, Pinned, Watches, Popular today and Authors to follow
  (a stored `movers` reads as `popular`); on `/agents` Pinned, From OpenMarket and Community; on
  `/saved` Pinned and Saved packages; on `/` Pinned and Packages. Switching "Authors to follow" off
  and pressing Done drops that box, and it stays gone after a reload. The form is
  `action=page-sections` with `page`, the `revision`, `section` repeated in order and `shown` for
  each visible section; the JSON answer carries
  `"pages":{"watches":{"order":[…],"hidden":[…]}}`, and the same revision again answers 409
  `unavailable`.
- `watches-page`: `/watches` (anyone; 404 while watch packs are off) has three columns. The left
  complementary "Browse watches" holds the navigation "Browse" ("For you", "Following", "Saved N")
  and the navigation "Topics": up to eight keywords that two or more watches carry, each a link with
  its count ("sol 6", "macro 3"); `?topic=<word>` keeps only those watches and names the current
  link "Clear topic <word>". Signed in, the Pinned shelf sits there too. The middle holds h1
  "Watches", the navigation "Which watches" (For you, Following), the navigation "Sort watches"
  with the icon links "Active", "Newest" and "Popular" (`?sort=new` or `popular`; the current one
  has `aria-current="page"`; an unknown value reads as Active), and the region "Watches" with up to
  8 rows. The right complementary "Around the watches" holds "Popular today" (only when a watch had
  a post or an install request today: one row per such watch, "@scope/name" and "1 install
  today") and "Authors to follow": up to six rows, each the author's
  picture or letter, the link "@scope", "N watches", a Follow control ("Sign in to follow @scope"
  when signed out) and a whole-row link "Open @scope". There is no keys legend.
- `watch-row`: a row is `article.ws-post`: a whole-card link "Open <title>", the creator's picture
  (`img.ws-ava`, or a letter), the handle link "@scope", the listed time ("just now", "5m ago", then
  a date), a bookmark "Save <title>" (a `/login?next=` link when signed out), "Copy link to <title>"
  and the ⋯ menu, then the watch art, h2 "<title>" and the install pill: a button "Install, N
  installs" showing the count. One hero follows. With a paper record it is the book: the image "$"
  named "Money step · paper book", "Return since start", the figure ("-0.20%"), a curve image named
  "<title> book, N points." and P&L, Win, Trades and Drawdown. Without one it is "Alerts when
  <first source>" ("Alerts when 📈 BINANCE_FUTURES:BTCUSDT"). The foot reads the price chip for a
  priced watch, the "$" badge for a money step, "Runs an agent" for a pack that pins an agent, and
  "no alert yet" or "last alert …". From source (`watchPostHtml` in
  `src/community/discover/watches-page.ts`): a watch with posts shows its newest alert lines with
  "+ N more" after three, a series watch a chart card with the chip "Open in charts" to
  `<chart app>/new?symbol=OM:feed:<scope>/<name>` (only with `OM_REGISTRY_CHART_APP_URL`), and a
  book with a series the tabs "Return" and "Live chart". Hovering a handle for about 0.4 s shows
  the profile card `div.ws-pcard.is-shown`: the picture, the follow control, the name ("bobby"),
  "@scope", "Publishes watches on <keywords>." and "N watches", "N installs"; Escape hides it.
  Signed out the control is the link "Sign in to follow @scope"; signed in it is the button
  "Follow @scope" (the row's own control stays hidden, `data-ws-follow-for`). From source, coming
  back to `/watches` restores the loaded rows and the scroll position (`om-ws-kept` in
  `sessionStorage`).
- `watches-paging`: without the script the last row is followed by the link "Keep exploring" to
  `/watches?after=<sort key>:<@scope/name>` (the sort key is the activity time for Active); that
  page holds the next rows and ends in "You’re all caught up" (U+2019). With the script the link is
  gone and the next rows load as the reader nears the end. `&fragment=1` answers the same rows as a
  bare `div[data-ws-fragment]`. `/?shelf=watches` answers 303 to `/watches`.
- `watches-following`: `?tab=following` signed out shows h2 "Watches from people you follow",
  "Sign in to see the watches of the authors you follow." and a sign-in link with
  `next=%2Fwatches%3Ftab%3Dfollowing`. Signed in with no follows it reads "Nothing from your authors
  yet" and "Follow an author and their watches land here". After a follow it lists that author's
  watch packs, minus the ones marked Not interested, and the Browse rail reads "Following1".
- `watches-live`: `GET /watches/live?names=@a/b,…` (at most 12 names) answers, with
  `cache-control: private, max-age=30`, an object per listed watch pack with something to say:
  `book`, and from source `series` and `last_post_at`. Without a relay a watch with no record is
  left out (`{"@acme/desk":{"book":"-0.20%"}}`). No names, an empty list or a bad name answers 400
  `bad_request` ("names: a comma-separated list of @scope/name").
- `watch-post-save`: the row's bookmark "Save <title>" posts to `/@scope/name/save`; the menu then
  offers "Unsave", and the left rail's "Saved N" moves without a reload. The JSON answer is
  `{"saved":true,"saved_count":<the viewer's saves>,"saved_by":<the package's saves>,"toast":"Saved
  to your finds."}`.
- `not-interested`: the menu's "Not interested" posts to `/@scope/name/hide`
  (`{"hidden":true,"toast":"You will see less like this."}`); the row leaves the stream and stays
  out after a reload.
- `follow`: with `OM_REGISTRY_PEOPLE_URL` set, a package page's Author box ("Author", the picture,
  "@rival", "bobby · 42 followers") and the author page carry a Follow form
  (`form.cm-follow`) posting to `/people/follow`, `/people/unfollow` or `/people/cancel-request`.
  The button is named "Follow @<username>" (the person's username, not the scope); after a follow
  it is "Unfollow @bobby". Following an author whose policy is manual sends a request: the button
  is "Cancel your follow request to @mandy" and reads "Cancel request"; cancelling puts "Follow
  @mandy" back. With script the control swaps in place; a form post answers 303 to `next` with
  `?notice=followed|requested|unfollowed|request-cancelled` (and an Undo after an unfollow). From
  source, `Accept: application/json` answers `{"ok":true,"state":{"account","username","state"}}`,
  and a relay 5xx answers 503 "The people graph did not answer.".
- `following-pages`: `/following` has the navigation "Following sections" with "New releases" and
  "Authors you follow N". `/following/authors` reads "YOUR PEOPLE", the searchbox "Search followed
  authors", sort "Recently followed" and "Name", one row per followed author ("bobby", "@rival",
  "Latest: @rival/w9 ↗", "Following") and "Someone worth discovering" with other authors and their
  Follow controls.
- `creator-pictures`: a person's OM Chat picture shows in the header's account menu
  (`img.cm-avatar`), the Author box, the author page, the `/watches` rows and "Authors to follow"
  (`ws-ava`), comments (`th-avatar`), reviews (`rv-avatar`), agent cards and an agent's publisher
  line (`ag-who`) and the agent listing editor. The pictures come from the relay's
  `POST /chat/rooms/profiles/bulk` with the viewer's key, or `OM_REGISTRY_PEOPLE_KEY` for a
  signed-out page, and only from an origin on `OM_REGISTRY_AVATAR_IMAGE_ORIGINS` (every page's
  `img-src` names them); a picture from any other origin, or none, draws the first letter instead
  ("M"). An account id that is not 24 hex characters always draws the letter.
- `catalog-filters`: under the sort links sits the disclosure "Filters" and "Showing N of N
  packages". Opening it turns its panel into a modal dialog (`role="dialog"`, `aria-modal`,
  label "Filters") with h2 "Filters", two "Close filters" buttons, a checkbox per kind with its
  count ("Agent 2", "Indicator 1"), radios "All", "Free" and "Paid", and the button "Show N
  packages", whose count follows the checked boxes. While it is open the page's root has
  `overflow: hidden`. "Show N packages" closes it, puts back the root's overflow and lands on
  `/?catalog=1&kind=<kind>` with "Showing N of N packages" and only that kind's cards; with "Free"
  picked too the URL adds `&price=free`. `/?catalog=1&price=paid` on a lane with no priced rows
  reads "NO PACKAGES FOUND".
- `agents-public`: an agent-plugin is listed, searchable and readable at its URL by anyone; the
  internal-only gate in [Package details](./package-details.md) applies only while the community is
  off.
- `agents-directory`: `/agents` shows h1 "Agents", "Agents and skills for OpenMarket. Install one
  and it joins your roster, ready to mention in any room.", the navigations "Type" ("All 2", "Chat
  2") and "Sort" (Popular, Newest), the searchbox "Search agents", then the sections "From
  OpenMarket" (platform scopes; absent on a lane) and "Community" with its count, a card per agent
  with its type, name, tagline, scope, installs and ⋯ menu.
- `surprise`: `/surprise` answers 303 to a package page with `?found=fresh` (to `/` when nothing
  is listed).
- `discussion`: a package page shows h2 "The conversation N", the textbox "Write a comment" with
  formatting buttons and "Comment". A posted comment shows on the anonymous page. Its author sees
  Reply, Quote, Share, Edit and Delete; others see "Upvote comment by @…", "Downvote comment by
  @…", Reply, Quote, Share and "Report comment by @…".
- `comment-images`: with `OM_REGISTRY_COMMENT_IMAGE_DIR` set (default `./data/comment-images`;
  from source, S3 when `S3_BUCKET` is set), the comment form is `multipart/form-data` with a file
  input `name="image"` (`image/png`, `image/jpeg`, `image/webp`; from source, not driven: at most
  4 a comment, 5 MB each and 30 an account a day). A posted image is re-encoded to webp and shown in the comment as
  `/@scope/name/discussion/images/<22-character id>`, which answers 200 `image/webp` with an
  `ETag` and `content-security-policy: default-src 'none'; sandbox`, to anyone who may read the
  package; an unknown id answers 404. The file lands as `<id>.webp` in the directory
  (`src/community/threads/attachments.ts`, `serveImage`).
- `reviews`: `?tab=reviews` shows "What users say" and "Be the first to share what worked.". The
  "Write a review" form (combobox "Version", radios "1 star" to "5 stars", "Your experience in one
  line", "What worked? What could be better?", "Post review") appears only for an account with
  proof of use (see Gotchas). A posted review shows "Installed", the stars, the title, the body,
  "Helpful (0)" and "Delete your review"; the page header reads "4.0 (1 review)".
- `saved`: a package page's Related card carries "Save @scope/name" for the other packages (the
  Discover cards save through their ⋯ menu); it turns to "Unsave @scope/name". `/saved` shows "YOUR
  SAVED FINDS", h1 "Keep a good thing close.", the Pinned shelf, then the saved cards (each with
  the pressed button "Unsave @scope/name"), or "Your next good find belongs here." when empty;
  anonymous, it answers 303 to `/login?next=%2Fsaved`.
- `community-report`: "Report comment by @…" opens the dialog "Report this comment" with radios
  "Spam or manipulation", "Harassment or abuse" and "Private information" and "Send report". Sending
  shows "Thanks. A moderator will take a look." and the comment joins the community queue
  ([Admin moderation](./admin-moderation.md)).
- Images, review reports, the 21st pin, drag reordering, and the Watches page's series and post
  heroes, "+ N more", "Open in charts", the back restore and the live numbers' flash: live
  verification pending.

## How to get to it (user POV)

- Open the registry's home; pick Discover, Agents, Watches or Saved in the header.
- Open a card's ⋯ menu to pin, save, copy or hide it; "Customize this page" orders and hides the
  page's sections.
- On a package page, write in "Write a comment", or open Reviews and select "Write a review".
- On a package page's Author box, select "Follow @<username>"; open Following in the header to see
  the people you follow.

## Driving it with control-om-registry

Preconditions:

- A lane started with
  `OM_REGISTRY_COMMUNITY=1 OM_REGISTRY_KEY_LOGIN=1 OM_REGISTRY_ADMIN_ACCOUNTS=acct-dev REGISTRY_WRUN_KINDS=on`,
  `OM_REGISTRY_COMMENT_IMAGE_DIR` pointed at a scratch directory, and both seed tokens. The boot log
  prints `discovery and community ENABLED` and `community stores = memory`.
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
  account ids (`"dev-token":{"account_id":"aaaaaaaaaaaaaaaaaaaaaaaa","tier":"pro"}`, `bbbb…` for
  `other-token`, `cccc…` for a third token that owns `@mandy`); point
  `OM_REGISTRY_ADMIN_ACCOUNTS` at the admin's hex id. The boot log reads `community stores =
  memory (people graph at http://127.0.0.1:<relay port>)`.
- `$CR doctor` passes. Use a browser session of its own (`AGENT_BROWSER_SESSION`).

- **Anonymous.** `$CR browser open $O/`; the cards name both packages. Save the pair. Click "Agents";
  the URL is `/agents`. `curl -s -o /dev/null -w '%{http_code} %{redirect_url}' $O/surprise` reads
  303 and a package URL. `GET /v1/search?q=tutor` names the agent.
- **Watches.** `$CR browser open $O/watches` anonymously; save the pair. A snapshot shows the
  complementaries "Browse watches" and "Around the watches", the navigations "Sort watches" and
  "Topics", and one article per row with "Open <title>", "@scope" and "Install, N installs". Read
  the pictures with
  `$CR browser eval 'JSON.stringify([...document.querySelectorAll("article.ws-post")].map(a=>[a.querySelector("[data-author-handle]")?.textContent,a.querySelector(".ws-ava")?.tagName]))'`:
  `IMG` for an author with an allowed picture, `SPAN` (the letter) otherwise. `curl -s $O/watches`
  (no script) holds 8 rows and ends in "Keep exploring"; fetch its href and the same href with
  `&fragment=1`: the page ends in "You’re all caught up". Open `?sort=new` (the current sort link is
  "Newest") and `?topic=macro`. `curl "$O/watches/live?names=@acme/desk,@rival/w1"` answers the
  desk's `book` only; `names=bad` answers 400; `curl -sI "$O/?shelf=watches"` answers 303 to
  `/watches`. `curl "$O/watches?tab=following"` reads "Sign in to see the watches of the authors
  you follow.".
- **Popular today.** `curl -s $O/v1/packages/rival/w3` once (the versionless resolve), then reload
  `/watches`: the right rail's `section[data-cm-section="popular"]` reads "Popular today
  @rival/w3 1 install today", and that row's pill reads "Install, 1 install". A tarball download
  (`/tarballs/rival/w2/1.0.0.tgz`) or an install receipt on another pack adds no row.
- **Hover card.** Hover the first row's `a.ws-handle[data-author-handle]` and wait about 0.7 s;
  read `document.querySelector(".ws-pcard.is-shown").innerText`. Press Escape: the card is gone.
- **Follow from a row.** Signed in as `dev-token`, hover a `@rival` handle; the card's
  `form.cm-follow button` is "Follow @rival". Click it: the page reloads on `/watches` and the
  Browse rail reads "Following1". `/watches?tab=following` then lists the `@rival` packs (minus a
  hidden one), and the relay logs `POST /chat/follows/bobby`.
- **Pin.** Sign in as `dev-token` with `next=/watches`. There is no region "Pinned" yet. Open a
  row's menu with `$CR browser click "article.ws-post summary"`, then `find text "Pin to top" click
  --exact`: the left rail shows "Pinned 1" with that watch, and it is still there after a reload
  and on `/` and `/saved`. Second view: `POST /discover/catalog/preferences` with the session
  cookies, `Accept: application/json`, the page's `csrf`, `action=pin-package` and another `id`
  answers `pinnedPackages` with both names. Unpin it the same way.
- **Customize.** Click the link "Customize this page", then the switch "Authors to follow", then
  "Done": that box is gone, also after a reload. Reset alone does not bring it back; switch it on
  and press Done. Second view: the page-sections JSON post (fields in `customize`) answers
  `"hidden":[]`, and the same revision again answers 409.
- **Save and hide a row.** Click a row's bookmark "Save <title>": the left rail reads "Saved 1" and
  the row's menu offers "Unsave". Open another row's menu and click "Not interested": the row
  leaves the stream and stays out after a reload.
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
  dialog's controls. Check "Agent N" by its ref, wait about a second for the count, then click the
  "Show N packages" button by its ref: the URL is `/?catalog=1&kind=agent-plugin` and the cards
  are the agents. Read the drawer's state with
  `$CR browser eval 'JSON.stringify({open:document.querySelector("[data-catalog-drawer]")?.open,role:document.querySelector("[data-catalog-drawer-panel]")?.getAttribute("role"),overflow:document.documentElement.style.overflow})'`
  while it is open and after it closes.
- **Comment.** Sign in as `other-token` (on 2026-12-05 `dev-token` commented on its own agent the
  same way). On `/@acme/desk-tutor`, fill "Write a comment" by its ref,
  click "Comment". The URL gains `?sort=new#comment-<id>` and "The conversation 1". Second view: an
  anonymous `curl` of the page contains the comment's text.
- **Review.** `POST /v1/packages/@acme/desk-tutor/1.0.0/install-receipt` with `other-token`. Open
  `?tab=reviews`, click "Write a review", check "4 stars" by its ref, fill the two textboxes, click
  "Post review". Second view: the anonymous reviews tab contains the title, "1 review" and "4.0".
- **Save.** On `/@acme/vol-bands`, whose Related card shows "Save @acme/desk-tutor", click it; it
  reads "Unsave @acme/desk-tutor", and `/saved` shows the card. Unsave it again.
- **Comment image.** In the same comment, attach a PNG to `input[type=file][name=image]` before
  clicking "Comment". Aside's REPL takes a path, not a buffer: write the bytes with
  `fs.writeFile('./artifacts/probe.png', …)` and pass that path to `setInputFiles`. The comment
  shows an `img` whose `src` is `/@acme/desk-tutor/discussion/images/<id>` and whose
  `naturalWidth` is the PNG's. Second view: an anonymous `curl -D -` of that URL answers 200
  `image/webp` with the sandbox CSP, the file sits in `OM_REGISTRY_COMMENT_IMAGE_DIR`, and a made-up
  id answers 404.
- **Report.** Sign in as `dev-token` (sign out first). Click "Upvote comment by @acct-other"
  ("@bobby" on a lane with the people relay): the button's `aria-pressed` is `true`. Open
  `/@acme/desk-tutor?report=<comment id>#report`, keep "Spam or manipulation", click "Send report".
  The page shows "Thanks. A moderator will take a look."

## Gotchas

- `/watches` reads a corpus snapshot cached for 60 seconds (`CORPUS_TTL_MS` in
  `src/community/discover/index.ts`). A resolve made within a minute of the last load shows on
  the row's install pill and in "Popular today" only after the cache turns over: reload until
  `section[data-cm-section="popular"]` appears (on 2026-12-07 it took about a minute).
- Through Aside's REPL the row's "⋯" menu (`article.ws-post summary`) answered once and then
  timed out as "not ready" after a pin reloaded the page. Opening the row's `details` and clicking
  the menu item from an `evaluate` (by its text, "Unpin" or "Not interested") works every time.
- A review needs proof of use. Driven: an install receipt. From source
  (`src/community/reviews/participation.ts`): a follow receipt, a purchase grant or a subscription
  grant also count, and the scope owner never qualifies. Without one, the tab shows only the empty
  state.
- From source (`receiptKindRefusal`), the receipt routes accept Indicators and agents only with
  the community on; without it they answer 422 `receipts_unsupported_kind` for anything but a
  watch pack.
- `find role link click --name "Report comment by @…"` changes only the hash; the dialog appears
  when the page is opened at `?report=<comment id>#report`.
- "Sign out" is inside the header's closed account menu ("Open account menu"; it holds "@acme
  OpenMarket account", "My watches" and "Sign out"; see
  [Sign-in and the account page](./sign-in-and-account.md)), and inside the closed "Account
  details" on `/me`: `find text "Account details" click`, then `find role button click --name
  "Sign out" --exact`. A snapshot of `/me` with both closed has no "Sign out" button.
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
- A watch's place in the stream is its newest activity: its last fill (a priced watch: its last
  closed trade), else its latest publish. A paper record two hours old therefore sorts below packs
  published a minute ago, and the desk lands on the second page.
- The ⋯ menu is a closed `<details>` that a snapshot shows as an unnamed group; open it through
  its summary (`summary[aria-label^="More actions"]`), then click the item by its text.
- Customize's Reset puts back the default order and leaves hidden sections hidden; switch them on
  again before Done.
- The header's Saved link carries its count with no space ("Saved1"), so match it with
  `--name "Saved"` without `--exact`, or by its `/saved` href.
- From source (`src/community/discover/watches-page.ts`), the series and post heroes need a share
  with a public door and search v2 (`search.postsOf`); a lane with a dummy topics service shows only
  book and "Alerts when" heroes.
- The `/watches` install pill and "Popular today" count install requests: `pkg.downloads`, which
  the summary reports as `{"value","basis":"install_requests"}`, which the versionless resolve
  `GET /v1/packages/:scope/:name` bumps (`incrementDownloads` in
  `src/server/routes/packages.ts`). A tarball download and an install receipt leave both at 0,
  while the receipt raises the package page's Installs row (see the README's product gaps). To
  show "Popular today", `curl $O/v1/packages/<scope>/<name>` once.
- On 2026-12-06, with 13 watch packs, the scripted `/watches` already held all 13 rows and "You’re
  all caught up" when first read, with no "Keep exploring" link, so the back restore could not be
  told from a fresh load (the navigation also reported `navigate`, not `back_forward`). Driving
  the restore needs more watch packs than the first load pulls in.
- The people graph caches every profile, picture or none, for ten minutes with no flush: set the
  relay's `avatars` before the first page view, and keep the relay running, since a relay that
  forgets a key makes the next request show "Your sign-in key no longer works.".
- Pictures wait at most two seconds for the relay (`PICTURES_DEADLINE_MS`); past that the page
  draws letters.
