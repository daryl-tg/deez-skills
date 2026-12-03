# Community

With the community on, the registry's home becomes a Discover feed with an Agents directory, a
Watches stream, a Saved shelf and a "Surprise me" door. Every listed package, agents included, is
public. A signed-in person can comment on a package and vote on comments, write a review once they
have installed it, save packages for later, pin up to 20 packages to the top of each page, reorder
or hide a page's sections, and report a comment or a review for moderation. The Watches page shows
every listed watch pack as one post, newest activity first, with its paper book's numbers when it
has a trading record.

Last verified 2026-12-04 on openmarket-registry `9dddc92b` (fresh detached worktree, Bun 1.3.14,
headless Playwright because Aside could not inspect its windows; lane 18124 with
`OM_REGISTRY_COMMUNITY=1 OM_REGISTRY_KEY_LOGIN=1 OM_REGISTRY_ADMIN_ACCOUNTS=acct-dev
REGISTRY_WRUN_KINDS=on OM_REGISTRY_ENGINE_BUNDLE=on OM_REGISTRY_SCOPE_REVIEW=on`, the watch-pack
env from [Watch pack page](./watch-pack-and-trading-record.md) and both seed tokens; 16 listed
packages, 12 of them watch packs, two with a paper record). Scope: the header's Watches link,
`/watches` anonymous and signed in (two pages of posts, the paper-book hero, the price chip, the
"Biggest movers" and "Authors to follow" rail, `?after=` and `&fragment=1`, "You’re all caught
up", the signed-out Following tab), `/watches/live` and its 400, the ⋯ menu's Pin to top with the
Pinned shelf filling without a reload, the pin and unpin JSON with their refusals, the Customize
dialog hiding "Biggest movers" and Reset, a stale revision's 409, Save on a post ("Saved · 1"),
Not interested, the Pinned shelf and Customize link on `/`, `/agents` and `/saved`, the Filters
drawer with the Agent filter, `/surprise`, a comment from a second account, a 4-star review after
an install receipt, an upvote and a comment report from the owner, and a held agent's banner.
Driven 2026-12-03 on `83624184` and not again: an agent public in search, save and unsave from a
package page's Related card, sign-out from "Account details" on `/me`, the community queue's
dismiss, a bundle-engine agent's Engine facts and the "Needs om with agents" chip. Limitations: Following and people follow (`OM_REGISTRY_PEOPLE_URL` unset), the
Free filter and `price=paid` (last driven 2026-12-02), comment images, replies, edits and deletes,
"Helpful" votes, review reports, a paid row, the drawer's narrow-screen layout, the 21st pin,
drag reordering, Move up and Move down, the shelf's fold, the Watches page's series and post
heroes (they need a public door and search v2), Follow on a post, the live numbers' flash and the
narrow-screen rail were not driven; search v2 and the search judge were off.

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
  disclosure reading "Pinned N · hide" over the pins of that page's kinds (every kind on `/` and
  `/saved`, watch packs on `/watches`, agents on `/agents`), each a link with its scope, kind and
  one fact ("@rival Watch 0 installs"). Empty, it reads "Pin a watch from its ⋯ menu and it stays
  here, at the top." on `/watches` and "Pin a package from its ⋯ menu …" elsewhere. A pin made
  from the menu joins the shelf without a reload. Signed out there is no shelf.
- `customize`: signed in, the same four pages show the link "Customize this page"
  (`#cm-customize-<page>`), which opens the dialog "Customize this page": "Drag a section, or use
  Move up and Move down. Switch a section off to hide it.", one row per section with a switch named
  by the section, "Move up <Section>" and "Move down <Section>" (disabled at the ends), then
  "Reset" and "Done". The main list's switch is disabled. The sections are, on `/watches`, Pinned,
  Watches, Biggest movers and Authors to follow; on `/agents` Pinned, From OpenMarket and
  Community; on `/saved` Pinned and Saved packages; on `/` Pinned and Packages. Switching "Biggest
  movers" off and pressing Done reloads the page without that box. The form is
  `action=page-sections` with `page`, the `revision`, `section` repeated in order and `shown` for
  each visible section; the JSON answer carries
  `"pages":{"watches":{"order":[…],"hidden":[…]}}`, and the same revision again answers 409
  `unavailable`.
- `watches-page`: `/watches` (anyone; 404 while watch packs are off) shows h1 "Watches", the
  navigation "Which watches" (For you, Following), the region "Watches" with up to 8 posts (one
  `article` per watch pack, newest activity first) and the complementary "Around the watches" with
  "Biggest movers" (the best book returns, "@acme/desk -0.10%") and "Authors to follow" ("@rival 9
  watches"). A post reads the package link, its scope and age ("· today"), the ⋯ menu, a "Money
  step · Paper book" chip for a watch with a money step, "Watch pack @scope/name", one hero, a meta
  line ("1 market rule · 0 installs") and the actions "Save · N" and "Open". With a paper record the
  hero is the book: "Paper book · return since start", "-0.10%", then P&L, Win, Trades and Drawdown.
  Without one it is "Fires when · no post yet" over the first source ("📈 BINANCE_FUTURES:BTCUSDT").
  A composite watch adds its step chain ("dip-thesis agent paper book"). A priced watch shows its
  chip, its book and its price ("5 USDC once"), and no source line.
- `watches-paging`: without the script the last post is followed by the link "Keep exploring" to
  `/watches?after=<activity ms>:<@scope/name>`; that page holds the next posts and ends in "You’re
  all caught up" (U+2019). With the script the link is gone and the next posts load as the reader
  nears the end. `&fragment=1` answers the same posts as a bare `div[data-ws-fragment]`.
- `watches-following`: `?tab=following` signed out shows h2 "Watches from people you follow",
  "Sign in to see the watches of the authors you follow." and a sign-in link with
  `next=%2Fwatches%3Ftab%3Dfollowing`.
- `watches-live`: `GET /watches/live?names=@a/b,…` answers, with `cache-control: private,
  max-age=30`, an object per listed watch pack with something to say: without a relay only
  `{"book":"-0.10%"}`, so a watch with no record is left out. No names, an empty list or a bad
  name answers 400 `bad_request` ("names: a comma-separated list of @scope/name").
- `watch-post-save`: "Save · 0" on a post posts to `/@scope/name/save` and turns to "Saved · 1";
  the JSON answer is `{"saved":true,"saved_count":<the viewer's saves>,"saved_by":<the package's
  saves>,"toast":"Saved to your finds."}`. The header's link reads "Saved1".
- `not-interested`: the menu's "Not interested" posts to `/@scope/name/hide`
  (`{"hidden":true,"toast":"You will see less like this."}`); the post leaves the stream and stays
  out after a reload.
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
- Following, people follow, images, review reports, the 21st pin, drag reordering and the Watches
  page's series, post and Follow: live verification pending.

## How to get to it (user POV)

- Open the registry's home; pick Discover, Agents, Watches or Saved in the header.
- Open a card's ⋯ menu to pin, save, copy or hide it; "Customize this page" orders and hides the
  page's sections.
- On a package page, write in "Write a comment", or open Reviews and select "Write a review".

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
- `$CR doctor` passes. Use a browser session of its own (`AGENT_BROWSER_SESSION`).

- **Anonymous.** `$CR browser open $O/`; the cards name both packages. Save the pair. Click "Agents";
  the URL is `/agents`. `curl -s -o /dev/null -w '%{http_code} %{redirect_url}' $O/surprise` reads
  303 and a package URL. `GET /v1/search?q=tutor` names the agent.
- **Watches.** `$CR browser open $O/watches` anonymously; save the pair. Read the posts with
  `$CR browser eval 'JSON.stringify([...document.querySelectorAll("article.ws-post")].map(a=>a.dataset.wsPost))'`
  and the rail with a snapshot of "Around the watches". `curl -s $O/watches` (no script) ends in
  "Keep exploring"; fetch its href and the same href with `&fragment=1`: the desk's post shows
  "Paper book · return since start" and the page ends in "You’re all caught up". `curl
  "$O/watches/live?names=@acme/desk,@rival/w1"` answers the desk's `book` only; `names=bad` answers
  400. `curl "$O/watches?tab=following"` reads "Sign in to see the watches of the authors you
  follow.".
- **Pin.** Sign in as `dev-token` with `next=/watches`. The region "Pinned" reads "Pinned 0 ·
  hide". Open the first post's menu with `$CR browser click "article.ws-post summary"`, then
  `find text "Pin to top" click --exact`: the shelf reads "Pinned 1" with that watch, and it is
  still there after a reload and on `/` and `/saved`. Second view: `POST
  /discover/catalog/preferences` with the session cookies, `Accept: application/json`, the
  page's `csrf`, `action=pin-package` and another `id` answers `pinnedPackages` with both names.
  Unpin it the same way.
- **Customize.** Click "Customize this page", then the switch "Biggest movers", then "Done". The
  page reloads without "Biggest movers". Switch it back on and press Done; Reset alone does not.
  Second view: the page-sections JSON post (fields in `customize`) answers
  `"hidden":[]`, and the same revision again answers 409.
- **Save and hide a post.** Click the second post's "Save · 0": it reads "Saved · 1". Open the third
  post's menu and click "Not interested": the post leaves the stream and stays out after a reload.
- **Filters.** On `/`, `$CR browser find text "Filters" click`; `snapshot -i -c` lists the
  dialog's controls. Check "Agent N" by its ref, wait about a second for the count, then click the
  "Show N packages" button by its ref: the URL is `/?catalog=1&kind=agent-plugin` and the cards
  are the agents. Read the drawer's state with
  `$CR browser eval 'JSON.stringify({open:document.querySelector("[data-catalog-drawer]")?.open,role:document.querySelector("[data-catalog-drawer-panel]")?.getAttribute("role"),overflow:document.documentElement.style.overflow})'`
  while it is open and after it closes.
- **Comment.** Sign in as `other-token`. On `/@acme/desk-tutor`, fill "Write a comment" by its ref,
  click "Comment". The URL gains `?sort=new#comment-<id>` and "The conversation 1". Second view: an
  anonymous `curl` of the page contains the comment's text.
- **Review.** `POST /v1/packages/@acme/desk-tutor/1.0.0/install-receipt` with `other-token`. Open
  `?tab=reviews`, click "Write a review", check "4 stars" by its ref, fill the two textboxes, click
  "Post review". Second view: the anonymous reviews tab contains the title, "1 review" and "4.0".
- **Save.** On `/@acme/vol-bands`, whose Related card shows "Save @acme/desk-tutor", click it; it
  reads "Unsave @acme/desk-tutor", and `/saved` shows the card. Unsave it again.
- **Report.** Sign in as `dev-token` (sign out first). Click "Upvote comment by @acct-other": the
  button's `aria-pressed` is `true`. Open `/@acme/desk-tutor?report=<comment id>#report`, keep
  "Spam or manipulation", click "Send report". The page shows "Thanks. A moderator will take a
  look."

## Gotchas

- A review needs proof of use. Driven: an install receipt. From source
  (`src/community/reviews/participation.ts`): a follow receipt, a purchase grant or a subscription
  grant also count, and the scope owner never qualifies. Without one, the tab shows only the empty
  state.
- From source (`receiptKindRefusal`), the receipt routes accept Indicators and agents only with
  the community on; without it they answer 422 `receipts_unsupported_kind` for anything but a
  watch pack.
- `find role link click --name "Report comment by @…"` changes only the hash; the dialog appears
  when the page is opened at `?report=<comment id>#report`.
- "Sign out" is inside the header's closed account menu (see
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
  with a public door and search v2 (`search.postsOf`), and Follow a followable free watch; a lane
  with a dummy topics service shows only book and "Fires when" heroes.
