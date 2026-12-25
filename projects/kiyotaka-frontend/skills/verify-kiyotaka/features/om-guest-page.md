# Public om page

A reader with no account who opens a shared om (a Board post) gets a public
page of its own: the post, its author, a picture or quote if it has one, the
first replies, and Sign in / Create account in the head. A post that is not
public, or an address that is not a post, shows `This post is not available`
with a way to sign in and a link to the chart; a read that fails shows a
retry. A signed-in person with `om-social-network` on gets Home's own page
instead. Created 2026-12-06 and driven that day on `f3e42e8cc2`
(`origin/main`), lane `18124`, a no-session lane through Aside's REPL, with
the backend proxy unreachable: the not-available state and the failed state
were driven; a real public post was not, because the lane's API answered
`502`.
Source re-read 2026-12-26 on `origin/main` `66d0505d53` (124 commits past
`27d9246f9e`), not driven (Aside reported a newer CLI again): an article or a
Collection address has a guest page of its own (`omg-article`), and a return
from paying for a clan seat says so (`omg-clan-paid`).
Source re-read 2026-12-25 on `origin/main` `27d9246f9e` (67 commits past
`f8c62fa04d`), not driven (Aside reported a newer CLI again): the beta line
names the account and offers another one (`omg-clan-beta`); the invitation
recipe's key was too short to be read as a key.
Re-driven 2026-12-23 on `be62323078`, lane `18150`, a no-session lane
driven with agent-browser (Aside would not connect), backend
unreachable: `/home/post/nope` read as not available, and `/clan/nope`
read `The clan did not load` with `Try again`.
Re-driven 2026-12-18 on `e807755591` (`origin/main`, 72 commits
past `a3d2fa60f4`), lane `18140`, a no-session lane through Aside's REPL
with the backend unreachable: `/home/post/not-a-real-id` at the host root
read `This post is not available`, `Sign in to see it if it was shared
with you.`, `Sign in` and `Open the chart` (`om-guest-page`,
`om-guest-private`, `om-guest-private-sign-in-btn`,
`om-guest-chart-link`, with `om-guest-sign-in-btn` and
`om-guest-create-account-btn` in the head). A real public post is still
not driven.

## Sub-features

- `omg-private` an address whose id is not a 24-character hex post id shows
  the not-available state with no request: `This post is not available`,
  `Sign in to see it if it was shared with you.`, a Sign in button and
  `Open the chart`.
- `omg-failed` a well-formed id whose read fails shows `The post did not
  load` with `Try again`. Since `f4bb7f889b` both states are the shared
  state page (`StatePage`): the title has no closing period, the failed
  state adds the detail `Check your connection, then try again.`, and each
  state carries `<id>-title`, `<id>-detail` and `<id>-mark` beside its own
  id. A signed-in reader on the not-available state gets `Open the chart`
  (`om-guest-chart-link`) as the action and no sign-in button. Source
  only (2026-12-10, `bf129a8550`; `src/pages/OmGuestPage.vue`,
  `src/components/common/StatePage.vue`).
- `omg-om` a public post shows its author with Follow, the text, a quote or
  picture, Copy link, the first replies with More replies, and a reply door
  that asks the reader to sign in (source: `src/components/om-guest/OmGuestOm.vue`).
- `omg-head` the page writes its description and, only when the post may be
  indexed, a canonical link; otherwise it writes `noindex`
  (`f3e42e8cc2`, `src/composables/om-guest/om-guest-head.ts`).
- `omg-root` the page lives at the host root (`/home/post/<id>`), not under
  `/chart/`: `root-addresses` is on unless minted off (`701035cfc7`).
- `omg-clan` a clan's address, `/clan/<slug>` (with an invitation's
  `?via=@handle&i=<key>`), opens the clan's own guest page, `ClanGuest`,
  for anyone not signed in with `om-social-network` on, by the same twin
  rule (`db95a641a1`, `src/router/clan-guest-routes.ts`,
  `src/pages/ClanGuestPage.vue`). It reads
  `GET {API}/share/clan/<slug>/clan.json` and shows `Loading the clan`
  (`clan-guest-loading`), then the clan from outside (`clan-guest-page`)
  under a head with `clan-guest-brand-link`, `Sign in`
  (`clan-guest-sign-in-btn`) and `Create account`
  (`clan-guest-create-account-btn`). Since `aaadba5fda` and `f50530df4d`
  an invitation key replaces the whole page with an invitation of its own
  (`social-clan-invitation`, with its own bar: `social-clan-invitation-brand`
  and `social-clan-invitation-bar-sign-in`; `clan-guest-page` is absent).
  Its card (`social-clan-invitation-card`) opens on a kick line (`An
  invitation` or `A personal invitation`,
  `social-clan-invitation-kick`), the sender (`-from`), `How you get in`
  (`-how`), the seats (`-seats`), `Inside` (`-inside`), one seat button
  (`social-clan-invitation-go`) and `Not now`
  (`social-clan-invitation-not-now`). The seat button reads `Take the seat`
  (a priced clan names the price) on an Open clan or a by-name invitation,
  or the waitlist or ask-to-join words otherwise
  (`src/components/academy/social/clans/invite/clan-invitation.ts`). A
  press that would join moves the card to its account step (`data-step`
  `account`: `One step`, `An account`, `You come back to this invitation
  from <handle>.`) with `-create` and `-sign-in`. The old pass handles
  `clan-guest-take-seat-btn` and `clan-guest-not-now-btn` are gone. With
  no invitation, or after `Not now`, the page shows the clan's poster
  (`social-clans-page-poster`) and, under it, the clan's About block. A
  failed read shows the state page `The clan did not load` (no period)
  with `Check your connection, then try again.` and `Try again`
  (`clan-guest-failed`, `clan-guest-retry-btn`); with an invitation key
  the failure is the invitation's own (`social-clan-invitation-retry`) and
  `clan-guest-failed` is absent. `Loading the clan` shows only after a
  short delay. Since `74a36594e2` an invite-only clan shows its poster
  with `Invite only` (`social-clans-page-invite-only`, source); only an
  unknown clan, or one with the switch off, sends the visitor to `/`,
  except on a return from paying (`omg-clan-paid`). The invite key `i` is redacted from
  analytics. Since `8db1e6c56e` drops are gone: an old link's
  `?drop=<word>` is removed from the address before the read, and `Have a
  code?` (`clan-guest-code-field`), `Take a seat` and `<name> has no
  invites left` no longer exist. Since `291ca4544d` a clan's settings
  address, `/clan/<slug>/settings` (`AcademyCommunitySettings`), sends the
  same visitor to `/clan/<slug>` with the section, query and hash dropped.
  Source only (2026-12-09, `e86b5bebe9`; the invitation and state page
  2026-12-10, `bf129a8550`); a bogus slug on a lane with no backend should
  show `clan-guest-failed`, and the same slug with
  `?via=@x&i=abcdefghijkl` should show `social-clan-invitation-loading`,
  then `social-clan-invitation-retry`. A key is exactly 12 letters or
  digits (`CLAN_INVITE_KEY_PATTERN`); a shorter one such as `abc` is a cut
  link, not an invitation (corrected 2026-12-25).

- `omg-clan-beta` (`a99bd5d126`) a signed-in person whose account has no
  clan access sees the clan's guest page with `Clans are in beta and not
  open to your account yet. Keep this link for when they are.` in place of
  a button, only once the flag read has answered. Since `a22a7a5778` the
  line starts `Signed in as <username> · ` and a button beside it switches
  the account (`clan-guest-switch-account-btn`; on an invitation
  `social-clan-invitation-bar-switch-account`), which signs out. Source
  only (2026-12-25, `src/pages/ClanGuestPage.vue`).
- `omg-clan-case` (`36e2e3222d`) a clan address typed in capitals goes to
  the lower-case one (`/clan/NOPE` to `/clan/nope`). Source only
  (2026-12-24, `src/router/clan-guest-routes.ts`). Signed-out recipe: open
  `/clan/NOPE` and read `location.pathname`.

- `omg-clan-picked` (`510d68c7c3`) a clan's page shows a paid Indicator the
  clan picked with its cover, price and Add
  (`social-clans-picked-indicator-<id>-add`); a signed-out press goes to
  sign-in. Source only (2026-12-25, `27d9246f9e`),
  `src/components/academy/social/clans/about/SocialClanPickedAdd.vue`. Needs
  a reachable backend and a clan that picked one.
- `omg-article` (`e2bd17140c`) an article's or a Collection's address opened
  without Home (`/home/article/<id>`, `/home/collection/<id>`, and the
  `/@<handle>/article/<id>` and `/@<handle>/collection/<id>` forms) shows
  `This link opens an article` or `This link opens a Collection`, a line
  such as `Sign in to read it if it was shared with you.`, `Sign in` and
  `Open the chart`; it names no title or writer (`article-guest-page`,
  `article-guest-private-sign-in-btn`, `article-guest-chart-link`, and the
  head's `om-guest-sign-in-btn` and `om-guest-create-account-btn`). When the
  server answers an article to a guest, the browser leaves for its public
  page instead; a Collection never leaves. A signed-in account whose flag
  answered off gets the line that articles are in beta and no sign-in
  buttons. Source only (2026-12-26, `66d0505d53`),
  `src/pages/ArticleGuestPage.vue`. Signed-out recipe, no backend needed:
  open `/chart/home/article/0123456789abcdef01234567`, then the
  `collection` form.
- `omg-clan-paid` (`52cefc2f05`) someone who paid for a clan seat and comes
  back signed out (`/clan/<slug>?seat=<order>`) reads `Payment received.`
  with `Sign in` and no way to pay again (`clan-guest-paid`,
  `clan-guest-paid-sign-in-btn`), also when the clan is unknown or its read
  fails. A clan with a price shows it to a visitor
  (`social-clans-page-num-price`). Source only (2026-12-26, `66d0505d53`),
  `src/pages/ClanGuestPage.vue`. Signed-out recipe, no backend needed: open
  `/clan/nope?seat=test123`.

## How to get to it (user POV)

- Open a shared post link, `/home/post/<id>`, or a card link,
  `/@<handle>/post/<id>` or `/@<handle>/c/<cardId>`, while signed out.
- Press Sign in or Create account in the head, or `Open the chart`.
- Open a clan link, `/clan/<slug>`, or a clan's settings link,
  `/clan/<slug>/settings`, while signed out (see `omg-clan`).

## Driving it with control-kiyotaka

Preconditions: a lane; no candles are needed. A real `om` state needs the
lane's API to serve `GET {API}/share/om/<id>/om.json` with the server's
`social.publicOms` on; a `404 OM_PUBLIC_OFF` sends the page to `/`.

- **`omg-private` (driven 2026-12-06).** `openTab('http://127.0.0.1:<port>/chart/home/post/not-a-real-id')`,
  wait about 4 s. The address became `/home/post/not-a-real-id` (the host
  root). The page carried `om-guest-page`, `om-guest-brand-link`,
  `om-guest-sign-in-btn`, `om-guest-create-account-btn`,
  `om-guest-private`, `om-guest-private-sign-in-btn` and
  `om-guest-chart-link`; the `h1` read `This post is not available`;
  `meta[name=robots]` was `noindex`, with no canonical link, and the
  description read `Stocks, crypto, futures, options, forex and prediction
  markets on one live canvas, …`.
- **`omg-failed` (driven 2026-12-06, the backend unreachable).**
  `/chart/home/post/0123456789abcdef01234567` showed `om-guest-failed`
  (`The post did not load.`) and `om-guest-retry-btn` (`Try again`) under
  the same head. Since `f4bb7f889b` (source) the title reads without the
  period and `om-guest-failed-detail` reads `Check your connection, then
  try again.`; assert `om-guest-failed-title` rather than the old text.
- **`omg-om` (source).** Handles: `om-guest-om`, `om-guest-author`,
  `om-guest-follow-btn`, `om-guest-text`, `om-guest-quote`,
  `om-guest-copy-link-btn`, `om-guest-picture`, `om-guest-replies` (an `h2`),
  `om-guest-more-replies` and `om-guest-reply-sign-in-btn`; `om-guest-loading`
  shows while the read is out.

## Gotchas

- **The lane's `/chart/` prefix is dropped.** The router writes `/home`
  addresses at the host root, so read `location.pathname` as `/home/post/…`,
  and do not report the missing `/chart/` as a broken link.
- **A malformed id never asks the server.** It proves the private state on a
  lane with no backend, but proves nothing about the read; use a 24-hex id
  for the failed and loaded states.
- **No client flag gates this page.** Whether a post is public is the
  server's `social.publicOms`. The client flag `public-om-pages` is deleted
  since `69ad0343d3` (source, 2026-12-07 on `a9e024b20f`): Copy link on an
  Everyone om always hands out the public share address, and the composer's
  Everyone hint (`social-composer-audience-everyone-hint`) always shows.
- **Signed in with `om-social-network` on, the same address opens Home's
  own post page,** so drive this page signed out.
