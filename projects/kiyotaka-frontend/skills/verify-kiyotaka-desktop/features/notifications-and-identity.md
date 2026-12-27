# Notifications and app identity

The packaged app is named OpenMarket, with bundle id `xyz.openmarket.desktop` and the mascot icon, so the dock, the
menus ("Quit OpenMarket") and an OS notification's sender all read OpenMarket. The page's HTML5 `Notification` maps to
a native notification. An installed build keeps its profile in `OpenMarket`; an unpackaged launch in `OpenMarket Dev`.
The shell also hands eight analytics events (`app-opened`, `update-installed`, `update-ready`, `signin-started`,
`signin-completed`, `signin-failed`, `policy-shown`, `beta-notice-dismissed`) to the page through
`openmarketDesktop.analytics`, which forwards them through its own PostHog as `desktop:<event>`; the shell holds no key.
Since 0.1.8 the shell also reports its crashes and failed loads as three more `desktop:` events, which ride their own
channel and the page's beacon instead (see [crash recovery and reports](./crash-recovery-and-reports.md)). Last driven 2026-12-28 on product tree `237cbe6499` (`origin/main`, 8 commits after `9ba696da18`; `desktop/` unchanged there and, but for its README, at that night's tip `51adabb614`), on the locked console: the `notify` scenario timed out at its canvas wait again (108 s with its pack), and the `canvas:visible` scratch copy ran it in 73 s to 12 of 17, the same five red checks. Before that, driven 2026-12-24 on product tree `f8c62fa04d` (`origin/main`, 82 commits after `be62323078`; `desktop/` unchanged), on the locked console: the `notify` scenario timed out at its canvas wait again (101 s with its pack), and the `canvas:visible` scratch copy ran it in 53 s to 12 of 17, the same five red checks. Before that, driven 2026-12-23 on product tree `be62323078` (`origin/main`, 81 commits after `38b24349f1`; `desktop/` unchanged), on the locked console: the `notify` scenario timed out at its canvas wait again (94 s with its pack), and the `canvas:visible` scratch copy ran it in 60 s to 12 of 17, the same five red checks. Before that, driven 2026-12-22 on product tree `38b24349f1` (`origin/main`, 43 commits after `bf2f6b1f7b`; `desktop/` changed only in the view sizing, `2a1a975aaa`, and `parity.mjs`), on the locked console: the `notify` scenario timed out at `launch.mjs:102` again (133 s with its pack), and the `canvas:visible` scratch copy ran it in 96 s to 12 of 17, the same five red checks (`bridgeUnchanged`, `screenUnlocked`, `notificationCaptured`, `osAuthorized`, `dockCaptured`; `appName` OpenMarket, `quitLabel` "Quit OpenMarket"). Before that, driven 2026-12-21 on product tree `bf2f6b1f7b` (`origin/main`, 29 commits after `05209501ae`; `desktop/` and `desktop/tools/verify/` unchanged), on the locked console: the `notify` scenario timed out at `launch.mjs:102` again (109 s with its pack), and the `canvas:visible` scratch copy ran it in 75 s to 12 of 17, the same five red checks (`bridgeUnchanged`, `screenUnlocked`, `notificationCaptured`, `osAuthorized`, `dockCaptured`; `appName` OpenMarket, `quitLabel` "Quit OpenMarket"). Before that, driven 2026-12-20 on product tree `05209501ae` (`origin/main`, 20 commits after `1933c0df9f`; `desktop/` and `desktop/tools/verify/` unchanged), on the locked console: the `notify` scenario timed out at `launch.mjs:102` again (108 s with its pack), and the `canvas:visible` scratch copy ran it in 76 s to 12 of 17, the same five red checks (`bridgeUnchanged`, `screenUnlocked`, `notificationCaptured`, `osAuthorized`, `dockCaptured`; `appName` OpenMarket, `quitLabel` "Quit OpenMarket"). Before that, driven 2026-12-19 on product tree `1933c0df9f` (`origin/main`, 111 commits after `e807755591`; `desktop/` and `desktop/tools/verify/` unchanged), on the locked console: the `notify` scenario timed out at `launch.mjs:102` again (111 s with its pack), and the `canvas:visible` scratch copy ran it in 82 s to 12 of 17, the same five red checks (`bridgeUnchanged`, `screenUnlocked`, `notificationCaptured`, `osAuthorized`, `dockCaptured`). Before that, driven 2026-12-18 on product tree `e807755591` (`origin/main`, 72 commits after `a3d2fa60f4`; `desktop/` and `desktop/tools/verify/` unchanged), on the locked console: the `notify` scenario timed out at `launch.mjs:102` again (87 s with its pack), and the `canvas:visible` scratch copy ran it in 49 s to 12 of 17, the same five red checks. Before that, driven 2026-12-17 on product tree `a3d2fa60f4` (`origin/main`, 133 commits after `435636987f`; `desktop/` and `desktop/tools/verify/` unchanged), on the locked console. The `notify` scenario itself timed out twice at `launch.mjs:102` before its page checks and printed no summary (104 s and 89 s with its pack; see Gotchas). A scratch copy that waits for `canvas:visible` ran it in 55 s: 12 of 17, with the same five red checks as on 2026-12-16. Before that, driven 2026-12-16 by the `notify` scenario on product tree `435636987f` (`origin/main`, 67 commits after `5bb4b10984`; `desktop/` and `desktop/tools/verify/` unchanged), on the locked console: 12 of 17 in 56 s with its pack, on its own, with the same five red checks (`bridgeUnchanged`, `screenUnlocked`, `notificationCaptured`, `osAuthorized`, `dockCaptured`); `appName` `OpenMarket`, `quitLabel` `Quit OpenMarket`. Before that, driven 2026-12-15 by the `notify` scenario on product tree `5bb4b10984` (`origin/main`, 39 commits after `d6a48d4bcd`; `desktop/` and `desktop/tools/verify/` unchanged), on the locked console: 12 of 17 in 142 s with its pack, on its own, with the same five red checks (`bridgeUnchanged`, `screenUnlocked`, `notificationCaptured`, `osAuthorized`, `dockCaptured`); `appName` `OpenMarket`, `quitLabel` `Quit OpenMarket`. Before that, driven 2026-12-14 by the `notify` scenario on product tree `d6a48d4bcd` (`origin/main`, 33 commits after `597a708095`; `desktop/` and `desktop/tools/verify/` unchanged), on the locked console: 12 of 17 in 56 s with its pack, on its own, with the same five red checks (`bridgeUnchanged`, `screenUnlocked`, `notificationCaptured`, `osAuthorized`, `dockCaptured`); `appName` `OpenMarket`, `quitLabel` `Quit OpenMarket`. Before that, driven 2026-12-13 by the `notify` scenario on product tree `597a708095` (`origin/main`, 34 commits after `18619218fb`; `desktop/` and `desktop/tools/verify/` unchanged), on the locked console: 12 of 17 in 1049 s, fifth in a sequence, with the same five red checks (`bridgeUnchanged`, `screenUnlocked`, `notificationCaptured`, `osAuthorized`, `dockCaptured`). Before that, driven 2026-12-12 by the `notify` scenario on product tree `18619218fb` (`origin/main`, 77 commits after `61e5181b22`; `desktop/` and `desktop/tools/verify/` unchanged), fifth in a sequence, in 966 s (50 s the night before; its pack ran slow), on the locked console: 12 of 17 with the same five red (`bridgeUnchanged`, `screenUnlocked`, `notificationCaptured`, `osAuthorized`, `dockCaptured`). Before that, driven 2026-12-11 by the `notify` scenario on product tree `61e5181b22` (`origin/main`, 143 commits after `a73b7098c5`; `desktop/` and `desktop/tools/verify/` unchanged), first in a second sequence, in 50 s, on the locked console: 12 of 17 with the same five red (`bridgeUnchanged`, `screenUnlocked`, `notificationCaptured`, `osAuthorized`, `dockCaptured`). Before that, driven 2026-12-10 by the `notify` scenario on product tree `a73b7098c5` (`origin/main`, 160 commits after `e86b5bebe9`; `desktop/` and `desktop/tools/verify/` unchanged), first in a second sequence, in 51 s, on the locked console: 12 of 17 with the same five red (`bridgeUnchanged`, `screenUnlocked`, `notificationCaptured`, `osAuthorized`, `dockCaptured`). Before that, driven 2026-12-09 by the `notify` scenario on tree `e86b5bebe9` (`origin/main`, 77 commits after `5affe8a380`; `desktop/` unchanged), first in a second sequence after the scratch drives, in 51 s, on the locked console: 12 of 17 with the same five red (`bridgeUnchanged`, `screenUnlocked`, `notificationCaptured`, `osAuthorized`, `dockCaptured`). Before that, driven 2026-12-08 by the `notify` scenario on tree `5affe8a380` (`origin/main`, 69 commits after `a9e024b20f`; `desktop/` unchanged), first in a second sequence after the scratch drives, in 52 s, on the locked console: 12 of 17 with the same five red (`bridgeUnchanged`, `screenUnlocked`, `notificationCaptured`, `osAuthorized`, `dockCaptured`). Before that, driven 2026-12-07 by the `notify` scenario on tree `a9e024b20f` (`origin/main`, 42 commits after `f3e42e8cc2`; `desktop/` unchanged), fifth in a sequence after `crash`, in 51 s, on the locked console: 12 of 17 with the same five red (`bridgeUnchanged`, `screenUnlocked`, `notificationCaptured`, `osAuthorized`, `dockCaptured`). Before that, driven 2026-12-06 by the `notify` scenario on tree `f3e42e8cc2` (`origin/main`, 475 commits after `5e29a3a700`; `desktop/` unchanged), fifth in a sequence after `crash`, in 52 s, on the locked console: 12 of 17 with the same five red (`bridgeUnchanged`, `screenUnlocked`, `notificationCaptured`, `osAuthorized`, `dockCaptured`). Before that, driven 2026-12-05 by the `notify` scenario on tree `5e29a3a700` (`origin/main`, 48 commits after `395a5ed78f`; `desktop/` unchanged), fifth in a sequence after `leave`, in 52 s, on the locked console: 12 of 17 with the same five red, and `page.bridge` read the same seven members. Before that, driven 2026-12-04 by the `notify` scenario on tree `395a5ed78f` (`origin/main`, 41 commits after `9bee4fa4a1`; `desktop/` unchanged), after `crash` in one sequence, on its own in 54 s, on the locked console: 12 of 17 with the same five red, and `page.bridge` read the same seven members. Before that, driven 2026-12-03 by the `notify` scenario on tree `9bee4fa4a1` (`origin/main`, 53 commits after `2c7f921bfc`; `desktop/` unchanged), after `crash` in one sequence with `update` (169 s for both with both packs), on the locked console: 12 of 17 with the same five red, and `page.bridge` read the same seven members. Before that, driven 2026-12-02 by the `notify` scenario on tree `2c7f921bfc` (`origin/main`, 96 commits after `f4e35b1c7b`; `desktop/` unchanged), after `crash` in one sequence with `update` (265 s for both with both packs), on the locked console: 12 of 17 with the same five red, and `page.bridge` read the same seven members. Before that, driven 2026-12-01 by the `notify` scenario on tree `f4e35b1c7b` (`origin/main`, 36 commits after `76acdfb963`; `desktop/` unchanged), after `crash` in one sequence with `update`, on the locked console: 12 of 17 with the same five red (`bridgeUnchanged`, `screenUnlocked`, `notificationCaptured`, `osAuthorized`, `dockCaptured`), and `page.bridge` read the same seven members. Before that, driven 2026-11-30 by the `notify` scenario on tree `76acdfb963` (`origin/main`, 41 commits after `ae816e402e`; `desktop/` unchanged), after `crash` in one sequence, in 57 s on the locked console: 12 of 17 with the same five red, and `page.bridge` read the same seven members. Before that, driven 2026-11-29 by the `notify` scenario on tree `ae816e402e` (`origin/main`, 25 commits after `511ce25e50`; `desktop/` unchanged), on its own in 50 s on the locked console: 12 of 17 with the same five red, and `page.bridge` read the same seven members. Before that, driven 2026-11-28 by the `notify` scenario on tree `511ce25e50` (`origin/main`, 122 commits after `78e0c2f534`; `desktop/` unchanged), on its own in 51 s on the locked console: 12 of 17 with the same five red, and `page.bridge` read the same seven members. Before that, driven 2026-11-27 by the `notify` scenario on tree `78e0c2f534` (`origin/main`, 81 commits after `1d1a3e1410`; `desktop/`, `desktop/tools/verify/` and the shell's own code unchanged; `src/pages/desktop/return.page.vue` and `src/utility/desktop/` changed only for cTrader's return, `c588843264`), on its own in 50 s on the locked console: 12 of 17, with `bridgeUnchanged`, `screenUnlocked`, `notificationCaptured`, `osAuthorized` and `dockCaptured` red, as on every locked night. Before that, driven 2026-11-26 by the `notify` scenario on tree `1d1a3e1410` (`origin/main`, 76 commits after `ec531568de`; `desktop/`, `src/pages/desktop/`, `src/utility/desktop/` and `desktop/tools/verify/` unchanged), on its own in 56 s on the locked console: 12 of 17, with `bridgeUnchanged`, `screenUnlocked`, `notificationCaptured`, `osAuthorized` and `dockCaptured` red. Before that, driven 2026-11-25 by the `notify` scenario on tree `ec531568de` (`origin/main`; `desktop/` 0.1.11 and `desktop/tools/verify/` unchanged since `5a11c4970d`), on its own in 50 s on the locked console: 12 of 17, the same five reds (`bridgeUnchanged`, `screenUnlocked`, `notificationCaptured`, `osAuthorized`, `dockCaptured`). Before that, driven 2026-11-24 by the `notify` scenario on tree `5a11c4970d` (`origin/main`; `desktop/` 0.1.11), on its own in 51 s on the locked console: 12 of 17, red `bridgeUnchanged`, `screenUnlocked`, `notificationCaptured`, `osAuthorized` and `dockCaptured`, as on every locked night. Before that, driven 2026-11-21 by the `notify` scenario on tree `92f4a841ef` (`origin/main`; `desktop/` 0.1.11), on its own in 50 s with its
pack, on the locked console: 12 of 17, the same five red (`bridgeUnchanged`, `screenUnlocked`, `notificationCaptured`,
`osAuthorized`, `dockCaptured`), with `osAddedRequest` true; the summary's `page.bridge` read seven members, the new
`holdsSession` among them. Before that, driven
2026-11-20 by the `notify` scenario on tree `cf9dbea566` (`origin/main`; `desktop/` 0.1.11), on its own in 50 s with its
pack, on the locked console: 12 of 17, the same five red (`bridgeUnchanged`, `screenUnlocked`, `notificationCaptured`,
`osAuthorized`, `dockCaptured`), with `osAddedRequest` true. Before that, driven
2026-11-19 by the `notify` scenario on tree `70ca7763c6` (`origin/main`; `desktop/` unchanged, 0.1.10), with `update` in 156 s for both, on the locked console: 12 of 17, the same five red. Before that, driven
2026-11-18 by the `notify` scenario on tree `c5bba6b889` (`origin/main`; `desktop/` unchanged, 0.1.10), with `update` in 153 s for both, on the locked console: 12 of 17, red `bridgeUnchanged`, `screenUnlocked`, `notificationCaptured`, `osAuthorized` and `dockCaptured`, the split of the earlier locked nights. Before that, driven
2026-11-17 by the `notify` scenario on tree `eb485636f1` (`origin/main`; `desktop/` unchanged, 0.1.10), with `update` in
143 s for both, on the locked console: 12 of 17, `osAddedRequest` read `Added notification request: [ hasError: 0 hasCompletionHandler: 1 ]`, and
`screenUnlocked`, `notificationCaptured`, `dockCaptured`, `osAuthorized` and the stale `bridgeUnchanged` went red, the same
split as on 2026-11-13 and 2026-11-14. Before that, driven
2026-11-16 by the `notify` scenario on tree `6bfc742bc8` (`origin/main`; `desktop/` unchanged, 0.1.10). It ran with
`update` in 162 s for both, at a load average of 3 to 6, with the console session unlocked. Result: 15 of 17, the most
since the lane was written. `screenUnlocked`, `notificationCaptured` and `dockCaptured` passed: `screencapture` could
read the display, so the Screen Recording precondition was met that night. `unit-04-notification.png` shows macOS's own
authorization banner, `"OpenMarket" Notifications` / "Notifications may include alerts, sounds, and icon badges.", with
the mascot icon, over the shell window. That frame is the first live proof that the OS names the sender OpenMarket and
uses its icon. It is the permission request, not the page's notification. `unit-04-dock.png` passed but shows no dock,
because the dock autohid (`dockAutohide: true`). The two reds were `osAuthorized`, because nobody allowed the request,
and the stale `bridgeUnchanged`. Both captures are full-screen frames of the console, so they also show whatever else
is on it. Before that, driven
2026-11-14 by the `notify` scenario on tree `c7d4eccfac` (`origin/main`; `desktop/` unchanged, 0.1.10), run with `update`
in 180 s for both at a load average of 5 to 7 with the console session locked: 12 of 17, the same five reds as on
2026-11-13 (`963af59de1`, run on its own in 53 s): `screenUnlocked` (the lock), `osAuthorized`, `notificationCaptured`,
`dockCaptured` and `bridgeUnchanged`; the OS answered `Requested authorization [ didGrant: 0 hasError: 1 ... ]` and then
`Added notification request: [ hasError: 0 hasCompletionHandler: 1 ]`. Before that, driven
2026-11-12 by the `notify` scenario on tree `74ccd3cdcc` (`origin/main`; `desktop/` unchanged, 0.1.10), run on its own
in 66 s at a load average of 12 to 15, with the console session unlocked for the first time since 2026-10-28: 13 of 17.
`screenUnlocked` passed (`screenLocked: false`), the bundle, profiles, names and bridge read as below, and the OS again
answered `Added notification request: [ hasError: 0 hasCompletionHandler: 1 ]`. `notificationCaptured` and
`dockCaptured` failed with "could not create image from display" on the unlocked console, which is the missing Screen
Recording grant, and `osAuthorized` and `bridgeUnchanged` failed as before. Before that, driven
2026-11-10 by the `notify` scenario on tree `c2c02b7b42` (`origin/main`, desktop 0.1.10): 12 of 17 checks, run with
`update` in 158 s for both at a load average of 4 to 6 on 10 cores, the same split as every run since 2026-10-29 (327 s on 2026-11-09 at 15 to 19). The bundle read `OpenMarket`,
`xyz.openmarket.desktop`, `icon.icns` and `Signature=adhoc` (`unit-04-bundle-icon.png` is the mascot icon), and the OS
answered `Added notification request: [ hasError: 0 hasCompletionHandler: 1 ]`. Four reds are the same as on every run
since 2026-10-27. The fifth, `screenUnlocked`, is the lane reading a locked console session (`screenLocked: true` in the
summary); a locked screen also blocks both captures, so it is an unmet precondition, not a regression. Three reds are
the known ones, `osAuthorized`, `notificationCaptured` and `dockCaptured`: macOS never authorizes notifications for an
ad-hoc build. The fourth, `bridgeUnchanged`, is the lane's stale two-member bridge assertion (`launch.mjs:672`; the
bridge has held more since 0.1.8 and seven members on a packaged build since `a2c0975b7b`, see
[returns](./return-channel-and-bridge.md)). A visible banner waits on a Developer ID build. The analytics hand-off has
no lane; a scratch drive proved its shell half on 2026-12-16 (see `identity-analytics`), and
`desktop/tests/main/analytics.test.ts` covers the rest.

## Sub-features

- `identity-bundle` bundle name, id, icon and an ad-hoc seal under the bundle id.
- `identity-names` `app.getName()` is OpenMarket and the quit item reads "Quit OpenMarket".
- `identity-profiles` the packaged profile is `OpenMarket`, the unpackaged one `OpenMarket Dev`.
- `notify-native` the page's `Notification` fires `show`, and the OS accepts the request.
- `notify-banner` the banner and the dock appear on screen.
- `notify-no-question` the page already holds the notification permission, so nothing in the app asks for it:
  `Notification.permission` reads `granted` on a fresh profile (live 2026-12-25 on `27d9246f9e` and 2026-12-26 on `66d0505d53`, scratch drive on production; the
  grant is `GRANTED` in `desktop/src/main/permissions.ts`). A web button that shows only while the browser has not been
  asked never shows in the shell, such as "Notify me" on a dashboard being built
  (`src/components/dashboards/start/BuildStrip.vue`, `mayAsk`; source-read the same night). Dashboards sit behind the flag
  `wrun-dashboards` since `8dcdffd9e9`, on production too since 2026-12-26 (`adf4683d32`).
- `identity-analytics` the eight shell events reach the page's PostHog as `desktop:<event>`, and every web event
  carries `client: 'desktop'` and `desktopVersion`. The hand-off to a page is live 2026-12-16 on `435636987f` (scratch
  drive): a stub page that called `openmarketDesktop.analytics.onEvent` at load received `app-opened` with `os`, `arch`
  and `firstLaunch` true, and false on a relaunch of the same profile. The other seven events and the page's send to
  PostHog are live verification pending. The three
  crash events (`page-crashed`, `process-crashed`, `page-load-failed`) are not on this channel from 0.1.9; the crash
  lane proves they reach a page, with a stub page standing in for the chart's beacon. Since `2582c7c232` that beacon
  names a signed-in account as `u:<accountId>` in place of the PostHog person id (`beaconDistinctId`,
  `src/utility/chunk-recovery.util.ts`; source-read 2026-11-21, spec-only).

## How to get to it (user POV)

- An alert fires while OpenMarket is open, and a notification from OpenMarket appears.

## Driving it with control-kiyotaka-desktop

Preconditions:

- `doctor --prod` exit `0`, and no OpenMarket bundle on disk outside this checkout's `desktop/dist-app/`.
- For the two captures: an unlocked console session, and a terminal app that holds Screen Recording (Terminal or
  Ghostty) running the command. An agent's process tree normally has neither.

- **Run it.** `control-kiyotaka-desktop run launch <dir> notify`. It packs the app, checks the bundle, fires
  `new Notification('OpenMarket', { body: 'test' })` from the chart page, reads the OS's answer from the unified log,
  and tries `screencapture` for the banner and then the dock.
- **Pass on an ad-hoc build.** Every check true except `osAuthorized`, `notificationCaptured`, `dockCaptured`, and
  `bridgeUnchanged` until the lane learns the new bridge; `osAddedRequest` reads
  `Added notification request: [ hasError: 0 ]`. `screenUnlocked` goes red too when the console session is locked;
  report that run's captures as blocked on the lock. Treat any other red as a regression.
- **Pass on a Developer ID build.** All 17 true. This needs the signed build installed and the lane pointed at it; the
  scenario packs its own ad-hoc build, so today the operator captures the banner by hand from the installed app.
- **Proof.** The JSON summary, `unit-04-bundle-icon.png`, and `unit-04-notification.png` and `unit-04-dock.png` when
  they could be taken.

## Gotchas

- The lane can die in `waitForCandles` with "locator resolved to hidden <canvas width="0" height="0"
  class="titan-charts-tools-grid">" while the chart is up and priced. The engine hides its unused canvases since
  `d80484db20`, and the lane waits for the first one. Until `launch.mjs` waits for a visible canvas, copy it to the
  run's scratch folder, change that locator to `canvas:visible` and run `notify` from the copy (2026-12-17). See the
  [index](./README.md) Driving conventions.
- A Playwright-attached shell never shows the PostHog send. posthog-js (1.435.8) drops every capture while
  `navigator.webdriver` is true: on 2026-12-16 one production launch sent no event in two minutes, and another's only
  PostHog request in its first minute or so was `/chart/ph/flags/`, so the client had started. Read that silence as the filter, never as a lost event; confirm the send in PostHog or from a plain launch.
- An unsealed bundle (Electron's linker signature) is refused outright with `UNErrorDomain error 1`; `package:dev`
  seals ad-hoc under the bundle id for that reason. A release built with signing skipped would lose every
  notification, which is why `package:release` forces signing.
- `screencapture -x` fails with "could not create image from display" without Screen Recording, locked or not.
- The dock autohides on the mini. Rest the pointer on the bottom edge, or the dock capture shows no dock.
- The profile checks set `CFFIXED_USER_HOME` to a scratch home; `HOME` alone is ignored by the packaged app, and a
  probe that relied on it once created the real `~/Library/Application Support/OpenMarket`.
