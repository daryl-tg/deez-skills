# Community

With the community on, the registry's home becomes a Discover feed with an Agents directory, a
Saved shelf and a "Surprise me" door. Every listed package, agents included, is public. A signed-in
person can comment on a package and vote on comments, write a review once they have installed it,
save packages for later, and report a comment or a review for moderation.

Last verified 2026-12-03 on openmarket-registry `83624184` (fresh detached worktree, Bun 1.3.14,
lane 18152 with `OM_REGISTRY_COMMUNITY=1 OM_REGISTRY_KEY_LOGIN=1 OM_REGISTRY_ADMIN_ACCOUNTS=acct-dev
REGISTRY_WRUN_KINDS=on OM_REGISTRY_ENGINE_BUNDLE=on OM_REGISTRY_SCOPE_REVIEW=on` and both seed
tokens; a second community lane with watch packs for the agent chip). Scope: the anonymous Discover
home, `/agents`, `/surprise`, an agent public in search, the Filters drawer with the Agent filter
applied and its open and closed state, a comment from a second account, a 4-star review after an
install receipt, save and unsave from a package page's Related card with the Saved shelf, sign-out
from "Account details" on `/me`, an upvote and a comment report from the owner, the community
queue's dismiss, a bundle-engine agent's Engine facts, and the "Needs om with agents" chip on a
watch pack's card. Limitations: Following and people follow (`OM_REGISTRY_PEOPLE_URL` unset), the
Free filter and `price=paid` (last driven 2026-12-02), comment images, replies, edits and deletes,
"Helpful" votes, hide, review reports, a paid row, the drawer's narrow-screen layout and the
discover feed's preferences were not driven; search v2 and the search judge were off.

## Sub-features

- `discover-home`: `/` shows the navigation "Registry" (Discover, Agents, Saved, Following), the
  searchbox "Search OpenMarket", h1 "Discover", "Surprise me", the "Sort packages" navigation
  (Latest, Popular) and a card per package with "Install @scope/name, N installs". Empty, it reads
  "NO PACKAGES FOUND".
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
  and it joins your roster, ready to mention in any room.", filters (All, Chat, Popular, Newest,
  Community) and a card per agent with its avatar, name, tagline and scope.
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
  Discover cards do not); it turns to "Unsave @scope/name". `/saved` shows "YOUR
  SAVED FINDS" with the saved card, or "Your next good find belongs here." when empty; anonymous,
  it answers 303 to `/login?next=%2Fsaved`.
- `community-report`: "Report comment by @…" opens the dialog "Report this comment" with radios
  "Spam or manipulation", "Harassment or abuse" and "Private information" and "Send report". Sending
  shows "Thanks. A moderator will take a look." and the comment joins the community queue
  ([Admin moderation](./admin-moderation.md)).
- Following, people follow, images and review reports: live verification pending.

## How to get to it (user POV)

- Open the registry's home; pick Discover, Agents or Saved in the header.
- On a package page, write in "Write a comment", or open Reviews and select "Write a review".

## Driving it with control-om-registry

Preconditions:

- A lane started with
  `OM_REGISTRY_COMMUNITY=1 OM_REGISTRY_KEY_LOGIN=1 OM_REGISTRY_ADMIN_ACCOUNTS=acct-dev REGISTRY_WRUN_KINDS=on`,
  `OM_REGISTRY_COMMENT_IMAGE_DIR` pointed at a scratch directory, and both seed tokens. The boot log
  prints `discovery and community ENABLED` and `community stores = memory`.
- `@acme/vol-bands` and the agent-plugin `@acme/desk-tutor` published with `dev-token`
  ([Publish a package](./publish-a-package.md)).
- `$CR doctor` passes. Use a browser session of its own (`AGENT_BROWSER_SESSION`).

- **Anonymous.** `$CR browser open $O/`; the cards name both packages. Save the pair. Click "Agents";
  the URL is `/agents`. `curl -s -o /dev/null -w '%{http_code} %{redirect_url}' $O/surprise` reads
  303 and a package URL. `GET /v1/search?q=tutor` names the agent.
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
