# Clip guest page

A chart clip's public link, `/chart/clip/<id>`, plays for anyone: a guest sees
the clip as a video with captions, its title, author and market, and a Copy
link button, with Open on my chart (when the clip carries a chart snapshot) and
Reply (when the clip is not itself a reply) sending them to sign in. A clip
that is not public, a malformed id and a server error each show their own
state. Re-driven 2026-12-23 on `be62323078`, lane `18150`, a no-session lane driven with agent-browser (Aside would not connect), backend unreachable: `/chart/clip/zzz` read `This clip is not public`. Before that, re-driven 2026-12-18 on `e807755591` (`origin/main`, 72 commits past `a3d2fa60f4`), lane `18140`, a no-session lane through Aside's REPL with the backend unreachable: `/chart/clip/not-a-real-id` stayed on its address and read `This clip is not public`, `It may be private or deleted, or the link may be wrong.` and `Open the chart` (`clip-guest-page`, `clip-guest-private`, `clip-guest-home-link`). Before that, re-driven 2026-11-29 on `ae816e402e` (`origin/main`, 25 commits past `511ce25e50`), lane `18111`, a no-session lane with the backend unreachable: `/chart/clip/nightly-nonexistent-id` read `This clip is not public` and `Open the chart`; the clip page's sources had no diff in the range. Before that, re-driven 2026-11-27 on `a79bf68710` (`origin/main`, 78 commits past `1d1a3e1410`), lane `18109`, a no-session lane with the backend unreachable: `/chart/clip/nightly-probe-20261127` showed `clip-guest-page`, `clip-guest-private` (`This clip is not public`) and `clip-guest-home-link` (`Open the chart`, `/chart/`). Before that, re-driven 2026-11-26 on `1d1a3e1410` (`origin/main`, 76 commits past `ec531568de`), lane `18108`, a guest JWT: `/chart/clip/nightly-probe-20261126` showed `clip-guest-page`, `clip-guest-private` and `clip-guest-home-link` with `This clip is not public` and `Open the chart`. Before that, re-driven 2026-11-25 on `ec531568de` (`origin/main`, 142 commits past `8cd7ad448e`), lane `18107`, a guest JWT: `/chart/clip/nightly-probe-20261125` showed `clip-guest-page`, `clip-guest-private` (`This clip is not public`) and `clip-guest-home-link` (`Open the chart`); the clip page's sources had no diff in the range. Before that, re-driven 2026-11-24 on `8cd7ad448e` (`origin/main`, 269 commits past `92f4a841ef`), lane `18106`, a guest JWT with the backend answering:
`/chart/clip/nightly-probe-20261124` showed `clip-guest-page`,
`clip-guest-private` and `clip-guest-home-link` with `This clip is not
public` and `Open the chart`. Before that, re-driven 2026-11-21 on `92f4a841ef` (`origin/main`, 103 commits past `7c937b0a1f`), lane `18104`, a guest JWT with the backend answering:
`/chart/clip/nightly-probe-20261121` showed `clip-guest-page`,
`clip-guest-private` and `clip-guest-home-link` with `This clip is not
public` and `Open the chart`. Before that, re-driven 2026-11-20 on `7c937b0a1f` (`origin/main`, 82 commits past `413f86e5af`, lane `18104`, a no-session lane with the backend unreachable):
`/chart/clip/zzz` showed `clip-guest-page`, `clip-guest-private` and
`clip-guest-home-link` with the text `This clip is not public Open the
chart`. Before that, re-driven 2026-11-19 on `413f86e5af` (`origin/main`, 184 commits past `cff04f9a01`, lane `18103`, a guest JWT):
`/chart/clip/nightly-probe-20261119` showed `clip-guest-page`,
`clip-guest-private` and `clip-guest-home-link` with `This clip is not
public` and `Open the chart`. Before that, re-driven 2026-11-18 on `cff04f9a01` (`origin/main`, 79 commits past `60b7e6b190`, lane `18103`, a guest JWT):
`/chart/clip/nightly-probe-20261118` showed `clip-guest-page`,
`clip-guest-private` and `clip-guest-home-link` with `This clip is not
public` and `Open the chart`. Before that, re-driven 2026-11-17 on `60b7e6b190` (`origin/main`, 60 commits past `6bfc742bc8`, lane `18103`, a no-session lane on the internal gateway: the backend was unreachable, so there was no guest token; see the README's Baseline preconditions):
`/chart/clip/nightly-probe-20261117` showed `clip-guest-page`,
`clip-guest-private` and `clip-guest-home-link` with `This clip is not public`
and `Open the chart`. Before that, re-driven 2026-11-16 on `6bfc742bc8` (`origin/main`, 187 commits past
`c7d4eccfac`, lane `18103`, a guest JWT, the internal gateway):
`/chart/clip/nightly-probe-20261116` read `This clip is not public Open the
chart`; `ClipGuestPage.vue` did not change. Before that, re-driven 2026-11-14 on `c7d4eccfac` (`origin/main`, 62 commits past
`963af59de1`, lane `18103`, a guest JWT, the public v2 gateway):
`/chart/clip/zzz` showed `clip-guest-page`, `clip-guest-private` and
`clip-guest-home-link` (`This clip is not public Open the chart`); no clip
source changed. Before that, re-driven 2026-11-13 on `963af59de1` (`origin/main`, 87 commits past
`74ccd3cdcc`, lane `18103`, a guest JWT): `/chart/clip/zzz` showed
`clip-guest-page`, `clip-guest-private` and `clip-guest-home-link` (`This clip
is not public Open the chart`), and the link drew candles again in 6 s; no
router, clip or academy source changed. Before that, re-driven 2026-11-12 on `74ccd3cdcc` (`origin/main`, 113 commits past
`c2c02b7b42`, lane `18103`, a guest JWT): `/chart/clip/zzz` showed
`clip-guest-page`, `clip-guest-private` and `clip-guest-home-link` with the
text `This clip is not public Open the chart`; no source under the page
changed (the recorder's title now reads the market's display name,
`5a93d762c2`, which the guest page does not show). Before that, re-driven 2026-11-10 on `c2c02b7b42` (`origin/main`, lane `18103`, a
guest JWT): `/chart/clip/zzz` rendered `clip-guest-page` with
`clip-guest-private` and `clip-guest-home-link`, no `clip-video-player`, no
wall, and the link returned to `/chart/` with 250 bars; no clip page source
changed since `32dd0c6354`. Re-driven 2026-11-09 on `32dd0c6354` (`origin/main`, lane `18103`, a
guest JWT): `/chart/clip/zzz` rendered `clip-guest-page` with
`clip-guest-private` and `clip-guest-home-link`, no `clip-video-player`, no
wall, and the link returned to `/chart/` with 251 bars; the page's source did
not change since `943281a2eb`. Re-driven 2026-11-08 on `943281a2eb` (`origin/main`, lane `18103`, a
guest JWT): `/chart/clip/zzz` rendered `clip-guest-page` with
`clip-guest-private` and `clip-guest-home-link`, reading `This clip is not
public` and `Open the chart`; the guest page's source did not change since
`dced88e06a`. Re-driven 2026-11-07 on `dced88e06a` (`origin/main`, lane `18103`, a
guest JWT): `/chart/clip/zzz` rendered `clip-guest-page`,
`clip-guest-private` (`This clip is not public`) and `clip-guest-home-link`,
whose click returned to the chart (333 bars). The clip page source has no
diff since `8bcd72f8f5`; since `3dd3e5d0c3` the signed-in recorder refuses
an uncropped capture while NinjaTrader data shows (source). Before that,
re-driven 2026-11-06 on `8bcd72f8f5` (`origin/main`, lane `18103`, a
guest JWT): `/chart/clip/zzz` rendered `clip-guest-page`, `clip-guest-private`
and `clip-guest-home-link` (`This clip is not public`, `Open the chart`).
Re-driven 2026-11-05 on `87a325f4ab` (`origin/main`, lane `18103`, a
guest JWT): `/chart/clip/zzz` rendered the same three handles
(`clip-guest-page`, `clip-guest-private`, `clip-guest-home-link` to
`/chart/`), the text `This clip is not public Open the chart`, no sign-in wall
and no `clip-video-player`. That range rewrote the clip as a recorded video of
the pane plus a chart snapshot (`54331e6699`): the poster player and its
scene, hand and overlay layers are deleted, and the Take over door is gone
(source). A public clip is still not driven (no id). Created 2026-11-02 from a live drive on product tree
`a4488341f6` (`origin/main`), lane `18103`, a guest lane with no JWT: a
made-up id (`/chart/clip/zzz`) rendered `clip-guest-page` with
`clip-guest-private` (`This clip is not public`) and `clip-guest-home-link`
(`Open the chart`), with no sign-in wall. Re-driven 2026-11-04 on
`8436920004` (a guest JWT): the same three handles and no wall;
`ClipGuestPage.vue` has no diff in `215896e614..8436920004` (the clip
recorder and player now replay the author's surfaces, typed text, clicks and
keys, `6b7ef2cd2a`, which this page only shows on a published clip; replaced
by the video recording in `54331e6699`).
Re-driven 2026-11-03 on
`215896e614` (a guest JWT): the same three handles and text; `ClipGuestPage.vue`
and the `ClipGuest` route have no diff since `a4488341f6` (the clip commits in
between changed the recorder and the Board's hand overlay only). A real public clip was not driven
(no clip id is known to this map), nor the Board's own clip wall
(`/chart/board/clips` then), which redirected the guest to `/chart/`.
Since `0654a60cb7` (source, 2026-12-01 on `336a641123`) the wall is
`/chart/home/clips` and an old `/chart/board/...` address is rewritten to
`/home/...` (`homePathOfOldBoardPath`, `src/router/home-address.ts`); the
`/home` routes are behind `om-social-network`, so a guest without the
override still lands on the chart home.

## Sub-features

- `clip-private` a clip that is not public, or an id that is not a clip, shows
  the private state with a way back to the chart. Since `f4bb7f889b` it is
  the shared state page: the title `This clip is not public` gains the
  detail `It may be private or deleted, or the link may be wrong.`
  (`clip-guest-private-detail`) and `Open the chart`
  (`clip-guest-home-link`) is its action button, so the body text no longer
  reads `This clip is not public Open the chart` in one run. A failed read
  is the state page `The clip did not load` with `Check your connection,
  then try again.` (`clip-guest-failed`, `clip-guest-retry-btn`). Source
  only (2026-12-10, `bf129a8550`; `src/pages/ClipGuestPage.vue`).
- `clip-play` a public clip plays as a video with its title, author, market and
  Copy link (live verification pending: needs a published clip id).
- `clip-signin-doors` Open on my chart and Reply send a guest to the sign-in
  page, which returns to the clip on the Board (source only).

## How to get to it (user POV)

- Open a clip link someone shared: `https://<host>/chart/clip/<id>`. No sign-in
  is asked for.
- Click `Open the chart` to leave a private clip for the chart.

## Driving it with control-kiyotaka

Preconditions: the lane is up (`./control-kiyotaka doctor` green). No chart
boot is needed; the page is its own route.

- **Use the `/chart/` base.** The app is served under `/chart/`, so the route
  is `http://127.0.0.1:<lane>/chart/clip/<id>`. A bare
  `http://127.0.0.1:<lane>/clip/<id>` is answered by vite's base-URL hint
  (`The server is configured with a public base URL of /chart/ - did you mean
  to visit /chart/clip/<id> instead?`), not by the app.
- **`clip-private`.** `./control-kiyotaka browser open
  "http://127.0.0.1:<lane>/chart/clip/zzz"`, then poll
  `[data-testid=clip-guest-page]`. Proof (driven 2026-11-02): `clip-guest-page`
  and `clip-guest-private` present, `clip-guest-home-link` present, the body
  text `This clip is not public Open the chart`, and the dialog store's
  `isAuthenticationDialogOpen` `false`. A malformed id is answered without a
  network call (source: `src/pages/ClipGuestPage.vue`,
  `src/services/academy-guest.service.ts`). On the 2026-12-10 tree assert
  `clip-guest-private-title` and `clip-guest-private-detail` instead of
  the one-run body text (source; the detail line sits between the title
  and the link).
- **`clip-play`.** With a real public id, poll `clip-guest-title`,
  `clip-guest-author` and `clip-guest-market`; `clip-guest-copy-link-btn`
  copies the link. The player is `clip-video-player` around a `clip-video`
  element, with `clip-player-intro`, `clip-player-outro` (its
  `clip-player-outro-open-btn`) and a bar (`clip-player-bar`, `-play-btn`,
  `-time`, `-scrubber`, `-speed-btn`, `-mute-btn`, `-cc-btn`, `-open-btn`); a
  video that cannot play shows `clip-video-error`. A server error other than
  401, 403 or 404 shows `clip-guest-retry-btn`. Source only
  (`src/components/clips/ClipVideoPlayer.vue`, `ClipPlayerBar.vue`).
- **`clip-signin-doors`.** `clip-guest-open-chart-btn` (only when the clip has
  a `snapshotUrl`) and `clip-guest-reply-btn` (hidden on a clip that is itself
  a reply) push the `Auth` route with `redirect` set to the clip's Board path
  (`AcademyClip`, `clips/:id`); that is where a guest stops. Since the
  2026-12-10 tree (`bf129a8550`) both doors render only while signed out,
  and a signed-in visitor is moved to the Board path by the route guard
  `clipGuestBeforeEnter` before the page paints, and only when Home
  (`om-social-network`) and `chart-clips` are both on; a signed-in visitor
  with clips off stays on the guest page with no doors (`src/router/routes.ts`,
  `src/pages/ClipGuestPage.vue`). The Board's `clips` and `clips/:id`
  routes now carry `clipWallGuard`, which sends a viewer with clips off to
  Home. `clip-guest-take-over-btn` no longer exists (0 source matches on
  `87a325f4ab`). Source only.
- **The Board is not a guest door.** Since `0654a60cb7` the wall is
  `/chart/home/clips` (and `clips/:id`, `setup/:key` under `/home`), behind
  `om-social-network` AND `chart-clips` (`isChartClipsOn()`; the `om-board`
  flag is retired), and `/chart/board/...` is rewritten to `/home/...`
  (source). Before that, `/chart/board/clips` (and `clips/:id`,
  `setup/:key`, `c/:slug` under the Board) carry `meta.authorized: true` plus
  the `om-board` and `chart-clips` flags; a guest open of `/chart/board/clips`
  landed on `/chart/` (driven 2026-11-02).
- **Proof.** The page's testids, the private or title text, the wall state,
  and a screenshot of the page.

## Gotchas

- **The route is `authorized: false` by design (source, `routes.ts`,
  `ClipGuest`).** It is the only clip surface a guest reaches; the Super Search
  row `academy:open-clips` (`clips`, `reels`, `videos`) is listed only while
  `isChartClipsOn()` (`om-social-network` and `chart-clips` since
  `0654a60cb7`; `om-board` and `chart-clips` before), so a guest's `clips`
  query lists nothing (driven 2026-11-02).
- **Opening the route reloads the lane's page**, so a later chart drive in the
  same tab starts from a fresh boot: dismiss the overlays and wait for candles
  again, and re-front the tab (it drifted `hidden` after the reload on
  2026-11-02; see [chart boot](./chart-boot-and-data-plane.md) Gotchas).
- **Clips are recorded as a video of the author's pane with a chart snapshot
  (source, `54331e6699`; before it `d5d9e33713`, `ec8e001d2d`, `479b782d5c`,
  `f63becdf6a`, `79b1c41da2`, `f6e068a812`).** The Board's `clips` and
  `clips/:id` routes render `chart.vue` itself with `immersive: true`, and a
  guest gets no record button (`clip-record*`: 0 in the DOM, driven
  2026-11-02).
