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

## Sub-features

- `omg-private` an address whose id is not a 24-character hex post id shows
  the not-available state with no request: `This post is not available`,
  `Sign in to see it if it was shared with you.`, a Sign in button and
  `Open the chart`.
- `omg-failed` a well-formed id whose read fails shows `The post did not
  load.` with `Try again`.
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
  (`clan-guest-create-account-btn`). An invitation shows a pass (`<handle>
  saved you a seat` or `<handle> invited you`) with one seat button
  (`clan-guest-take-seat-btn`) and `Not now` (`clan-guest-not-now-btn`).
  The seat button reads `Take the seat` (`Take the seat · <price> a month`
  on a paid clan), `Join the waitlist` on a full Open clan, or `Ask to
  join` on a By approval or Invite only clan. With no invitation, or after
  `Not now`, the page shows the clan's poster (`social-clans-page-poster`).
  Every press that would join goes to sign-in and comes back to the same
  address. A failed read shows `The clan did not load.` with `Try again`
  (`clan-guest-failed`, `clan-guest-retry-btn`); a clan the server calls
  not public sends the visitor to `/`. The invite key `i` is redacted from
  analytics. Since `8db1e6c56e` drops are gone: an old link's
  `?drop=<word>` is removed from the address before the read, and `Have a
  code?` (`clan-guest-code-field`), `Take a seat` and `<name> has no
  invites left` no longer exist. Since `291ca4544d` a clan's settings
  address, `/clan/<slug>/settings` (`AcademyCommunitySettings`), sends the
  same visitor to `/clan/<slug>` with the section, query and hash dropped.
  Source only (2026-12-09, `e86b5bebe9`); a bogus slug on a lane with no
  backend should show the failed state.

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
  the same head.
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
