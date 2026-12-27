# Crash recovery and reports

Since 0.1.8, when the page's process ends (a crash, running out of memory, a kill), the shell covers the window with
"This page stopped working" / "Reloading it now…" and reloads the page a second later. The fourth death in ten minutes
is held instead: "This page keeps stopping" / "It stopped 4 times in the last 10 minutes, so OpenMarket stopped
reloading it. Reload to try again." with a Reload button. A load that fails, or a reload that has not committed after
15 s, shows "This page didn't load" / "Check your connection, then reload." with Reload. A committed document lifts the
screen. The title bar's own process always comes back, past the limit every 30 s. Every death of the page, the title
bar or another process (the GPU, the network service), and every failed load becomes a report (`desktop:page-crashed`,
`desktop:process-crashed`, `desktop:page-load-failed`), a page's with its memory over its last minute. From 0.1.9 each
report is kept in `crash-reports.json` in the profile under its own `reportId` and handed to every chart page load that
subscribes through `openmarketDesktop.reports`, until the page acks it once its beacon left; at most 20 are kept, and
one handed to 10 subscribing loads with no ack is dropped. Crashpad uploads a minidump for each crash to Sentry from a
release or internal build. Sources: `desktop/src/main/process-gone.ts`, `crash-reporter.ts`, `index.ts`,
`titlebar.ts`, `desktop/src/preload/index.ts`, and on the page `src/utility/desktop/desktop-analytics.util.ts`; the
contract is `docs/features/desktop/desktop-shell.md#crash-reports`. Last driven 2026-12-28 on product tree `237cbe6499` (`origin/main`, 8 commits after `9ba696da18`; `desktop/` unchanged there and, but for its README, at that night's tip `51adabb614`) on the locked console: `crash` 34 of 34 in 50 s with its build, `firstReportAfterMs` 1374, `crash-held.png` opened. Before that, driven 2026-12-24 on product tree `f8c62fa04d` (`origin/main`, 82 commits after `be62323078`; `desktop/` unchanged) on the locked console, under a 330 s limit that did not fire: `crash` 34 of 34 in 45 s with its build, no stage 6 stall, `firstReportAfterMs` 1336, `crash-held.png` opened. Before that, driven 2026-12-23 on product tree `be62323078` (`origin/main`, 81 commits after `38b24349f1`; `desktop/` unchanged) on the locked console, under a 330 s limit that did not fire: `crash` 34 of 34 in 45 s with its build, no stage 6 stall, `firstReportAfterMs` 1352, `crash-held.png` opened. Before that, driven 2026-12-22 on product tree `38b24349f1` (`origin/main`, 43 commits after `bf2f6b1f7b`; `desktop/` changed only in the view sizing, `2a1a975aaa`, and `parity.mjs`) on the locked console, under a 330 s limit that did not fire: `crash` 34 of 34 in 60 s with its build, no stage 6 stall, `firstReportAfterMs` 1918, `crash-held.png` opened ("This page keeps stopping", "It stopped 4 times in the last 10 minutes"). Before that, driven 2026-12-21 on product tree `bf2f6b1f7b` (`origin/main`, 29 commits after `05209501ae`; `desktop/` and `desktop/tools/verify/` unchanged) on the locked console, under a 330 s watchdog that did not fire: `crash` 34 of 34 in 52 s with its build, no stage 6 stall, `firstReportAfterMs` 1753, `crash-held.png` opened ("This page keeps stopping", "It stopped 4 times in the last 10 minutes"). Before that, driven 2026-12-20 on product tree `05209501ae` (`origin/main`, 20 commits after `1933c0df9f`; `desktop/` and `desktop/tools/verify/` unchanged) on the locked console, under a 330 s watchdog that did not fire: `crash` 34 of 34 in 52 s with its build, no stage 6 stall, `firstReportAfterMs` 1766, `crash-held.png` opened ("This page keeps stopping", "It stopped 4 times in the last 10 minutes"). Before that, driven 2026-12-19 on product tree `1933c0df9f` (`origin/main`, 111 commits after `e807755591`; `desktop/` and `desktop/tools/verify/` unchanged) on the locked console: `crash` 34 of 34 with exit 0, `firstReportAfterMs` 1673, `crash-held.png` opened ("This page keeps stopping"), but in 633 s, not the usual 46: it stalled in stage 6 for about nine minutes after the offline launch's `load failed ... ERR_EMPTY_RESPONSE (-324)` line, the first stall since 2026-11-26. The crash profile's Electron ignored SIGTERM; a SIGKILL by pid let stage 6 return, and stage 7 then ran and passed (see Gotchas). Before that, driven 2026-12-18 on product tree `e807755591` (`origin/main`, 72 commits after `a3d2fa60f4`; `desktop/` and `desktop/tools/verify/` unchanged) on the locked console: `crash` 34 of 34 in 46 s with its build, `firstReportAfterMs` 3606. Before that, driven 2026-12-17 on product tree `a3d2fa60f4` (`origin/main`, 133 commits after `435636987f`; `desktop/` and `desktop/tools/verify/` unchanged) on the locked console: `crash` 34 of 34 in 45 s with its build, `firstReportAfterMs` 1317, `crash-held.png` opened ("This page keeps stopping"). Before that, driven 2026-12-16 on product tree `435636987f` (`origin/main`, 67 commits after `5bb4b10984`; `desktop/` and `desktop/tools/verify/` unchanged) on the locked console: `crash` 34 of 34 in 44 s with its build, `firstReportAfterMs` 1432, `crash-held.png` opened ("This page keeps stopping"). Before that, driven 2026-12-15 on product tree `5bb4b10984` (`origin/main`, 39 commits after `d6a48d4bcd`; `desktop/` and `desktop/tools/verify/` unchanged) on the locked console: `crash` 34 of 34 in 72 s with its build, `firstReportAfterMs` 3385, `crash-held.png` opened ("This page keeps stopping"). Before that, driven 2026-12-14 on product tree `d6a48d4bcd` (`origin/main`, 33 commits after `597a708095`; `desktop/` and `desktop/tools/verify/` unchanged) on the locked console: `crash` 34 of 34 in 47 s with its build, `firstReportAfterMs` 1467, `crash-held.png` opened ("This page keeps stopping"). Before that, driven 2026-12-13 on product tree `597a708095` (`origin/main`, 34 commits after `18619218fb`; `desktop/` and `desktop/tools/verify/` unchanged) on the locked console: `crash` 34 of 34 in 49 s with its build, `firstReportAfterMs` 1319, `crash-held.png` opened. Before that, driven 2026-12-12 on product tree `18619218fb` (`origin/main`, 77 commits after `61e5181b22`; `desktop/` and `desktop/tools/verify/` unchanged) on the locked console: `crash` 34 of 34 in 46 s with its build on the first run, no stall, `firstReportAfterMs` 1845, `crash-held.png` opened; the down page's scratch drive was not repeated. Before that, driven 2026-12-11 on product tree `61e5181b22` (`origin/main`, 143 commits after `a73b7098c5`; `desktop/` and `desktop/tools/verify/` unchanged) on the locked console: `crash` 34 of 34 in 44 s with its build on the first run, no stall, `firstReportAfterMs` 1350, `crash-held.png` opened; the down page's scratch drive was not repeated. Before that, driven 2026-12-10 on product tree `a73b7098c5` (`origin/main`, 160 commits after `e86b5bebe9`; `desktop/` and `desktop/tools/verify/` unchanged) on the locked console: `crash` 34 of 34 in 43 s with its build on the first run, no stall, `firstReportAfterMs` 1323; the down page's scratch drive was not repeated. Before that, driven 2026-12-09 on product tree `e86b5bebe9` (`origin/main`, 77 commits after `5affe8a380`; `desktop/`, `desktop/tools/verify/` and `public/down.html` unchanged) on the locked console: `crash` 34 of 34 in 43 s with its build on the first run, no stall, `firstReportAfterMs` 1317, and the down page's scratch drive again. Before that, driven 2026-12-08 on product tree `5affe8a380` (`origin/main`, 69 commits after `a9e024b20f`; `desktop/`, `desktop/tools/verify/` and `public/down.html` unchanged) on the locked console: `crash` 34 of 34 in 44 s with its build on the first run, no stall, `firstReportAfterMs` 1363, and the down page's scratch drive again. Before that, driven 2026-12-07 on product tree `a9e024b20f` (`origin/main`, 42 commits after `f3e42e8cc2`; `desktop/`, `desktop/tools/verify/` and `public/down.html` unchanged) on the locked console: `crash` 34 of 34 in 45 s with its build on the first run, no stall, `firstReportAfterMs` 1365, and the down page's scratch drive again. Before that, driven 2026-12-06 on product tree `f3e42e8cc2` (`origin/main`, 475 commits after `5e29a3a700`; `desktop/`, `desktop/tools/verify/` and `public/down.html` unchanged) on the locked console: `crash` 34 of 34 in 44 s with its build on the first run, no stall, `firstReportAfterMs` 1378, and the down page's scratch drive again. Before that, driven 2026-12-05 on product tree `5e29a3a700` (`origin/main`, 48 commits after `395a5ed78f`; `desktop/`, `desktop/tools/verify/` and `public/down.html` unchanged) on the locked console: `crash` 34 of 34 in 43 s with its build on the first run, no stall, `firstReportAfterMs` 1388, and the down page's scratch drive again. Before that, driven 2026-12-04 on product tree `395a5ed78f` (`origin/main`, 41 commits after `9bee4fa4a1`; `desktop/`, `desktop/tools/verify/` and `public/down.html` unchanged) on the locked console: `crash` 34 of 34 in 43 s with its build on the first run, no stall, `firstReportAfterMs` 1327, and the down page's scratch drive again. Before that, driven 2026-12-03 on product tree `9bee4fa4a1` (`origin/main`, 53 commits after `2c7f921bfc`; `desktop/` and `desktop/tools/verify/` unchanged) on the locked console: `crash` 34 of 34 in 45 s with its build on the first run, no stall, `firstReportAfterMs` 1295; the same night a scratch drive put the down page in the shell for the first time (`crash-down-page`). Before that, driven 2026-11-27 on product tree `78e0c2f534` (`origin/main`, 81 commits after `1d1a3e1410`; `desktop/`, `desktop/tools/verify/` and the shell's own code unchanged; `src/pages/desktop/return.page.vue` and `src/utility/desktop/` changed only for cTrader's return, `c588843264`), under a 330 s watchdog on the locked console: `crash` 34 of 34 in 43 s on the first run, with no stall, `firstReportAfterMs` 1303. Before that, driven 2026-11-26 on product tree `1d1a3e1410` (`origin/main`, 76 commits after `ec531568de`; `desktop/`, `src/pages/desktop/`, `src/utility/desktop/` and `desktop/tools/verify/` unchanged), under a 330 s and then a 300 s watchdog on the locked console at a load average of about 3 to 5 on 10 cores: both runs stalled in stage 6 after the offline launch's `load failed ... ERR_EMPTY_RESPONSE (-324)` line, and neither finished on its own. In each, the watchdog's SIGTERM to the wrapper was followed by stage 7's launch and a 34 of 34 summary written to the log, with exit 143; the crash profile's Electron was then stopped by pid. Read that as the stage 6 stall of Gotchas, not a pass in the usual 43 s. Before that, driven 2026-11-25 on product tree `ec531568de` (`origin/main`; `desktop/` 0.1.11 and `desktop/tools/verify/` unchanged since `5a11c4970d`): 34 of 34 in 43 s on the first run, on the locked console. Before that, driven 2026-11-24 on product tree `5a11c4970d` (`origin/main`; `desktop/` 0.1.11; `crash.mjs` unchanged): 34 of 34 in 44 s on the first run, on the locked console. Before that, driven 2026-11-21 on product tree `92f4a841ef`
(`origin/main`; `desktop/` 0.1.11; `crash.mjs` unchanged, and `a2c0975b7b` moved the shell's `quitting` mark to module
level for the [leave guard](./leave-guard.md) without changing when a death counts) by the `crash` scenario, run on its
own under a 300 s watchdog with the console session locked, at a load average of 6 to 13 on 10 cores: 34 of 34 in 44 s
on the first run, no stall, first report after 1425 ms, the dump's `sentry[release]` `openmarket-desktop@0.1.11`, a
769,776-byte minidump, `heldReport` `hold` with `recentCrashes` 7, and the three frames as described. Before that,
driven 2026-11-20 on product tree `cf9dbea566`
(`origin/main`; `desktop/` 0.1.11) by the `crash` scenario, run on its own under a 300 s watchdog with the console
session locked, at a load average of 3 to 5 on 10 cores: the first run stalled in stage 6 (see Gotchas) and was stopped
at 300 s; the re-run passed 34 of 34 in 44 s, first report after 1373 ms, the dump's `sentry[release]`
`openmarket-desktop@0.1.11`, a 769,776-byte minidump, `heldReport` `hold` with `recentCrashes` 7, and the three frames
as described. Before that, driven 2026-11-19 on product tree `70ca7763c6`
(`origin/main`; `desktop/` unchanged since `c2c02b7b42`) by the `crash` scenario under a 300 s watchdog, run on its own
with the console session locked, at a load average of about 3.3 on 10 cores: 34 of 34 in 44 s on the first run, the
first report after 1358 ms, no stall. Before that, driven 2026-11-18 on product tree `c5bba6b889` by the `crash` scenario, run on its own with the console session
locked, at a load average of about 3.5 on 10 cores: the first run stalled in stage 7 (see Gotchas) and was stopped after
10 minutes; the re-run passed 34 of 34 checks in 46 s, the first report after 1360 ms. Before that, driven 2026-11-17 on product tree `eb485636f1`
(`origin/main`; `desktop/` unchanged since `c2c02b7b42`) by the `crash` scenario, run on its own: 34 of 34 checks in 45 s
with the console session locked, at a load average of 4 to 7 on 10 cores; the first report arrived after 1280 ms. Before
that, driven 2026-11-16 on product tree `6bfc742bc8`
(`origin/main`; `desktop/` unchanged since `c2c02b7b42`) by the `crash` scenario, run on its own: 34 of 34 checks in 42 s
with the console session unlocked, at a load average of 3 to 6 on 10 cores. Before that, driven 2026-11-14 on product tree `c7d4eccfac`
(`origin/main`; `desktop/` unchanged since `c2c02b7b42`) by the `crash` scenario, run on its own: 34 of 34 checks in 46 s
with the console session locked, at a load average of 5 to 7 on 10 cores; the first report arrived after 1388 ms, the
dump carried `sentry[release]` `openmarket-desktop@0.1.10`, and `crash-held.png` shows "This page keeps stopping" with
Reload. On 2026-11-13 on `963af59de1` the same 34 of 34 passed in 45 s, the first report after 1435 ms. Before that, driven 2026-11-12 on product tree `74ccd3cdcc`
(`origin/main`; `desktop/` unchanged since `c2c02b7b42`) by the `crash` scenario, run on its own: 34 of 34 checks in 61 s,
with the console session unlocked and a load average of 12 to 15 on 10 cores; the analytics events read three `app-opened`, ten
`page-crashed`, two `page-load-failed` and one `process-crashed`, and the offline screen read "This page didn't load"
with Reload. Before that, driven 2026-11-10 on product tree
`c2c02b7b42` (`origin/main`, desktop 0.1.10; `desktop/` unchanged since `537639ebca`, whose `desktop/src/` changed since `dced88e06a` only in `ade12fe660`'s view
sizing) by the `crash` scenario: 34 of 34 checks in 44 s, the same as on 2026-11-06 to 2026-11-09, including the
shell's `tsc` build, with the console session locked and a load average of 4 to 5 on 10 cores; `crash-held.png` shows
"This page keeps stopping" with Reload under the bar's Back, Forward and "Stub chart". The lane runs against a stub
chart, not the real one, so the page's own beacon to PostHog and a real Sentry ingest are unproven; so is the page's
keyboard focus after a recovery, and Windows.

## Sub-features

- `crash-reload` a killed page shows the reloading screen, reloads, and the screen goes once the page commits.
- `crash-oom` a dedicated worker and then the page itself run out of memory (V8 capped at 64 MB); the page dies and
  comes back, and on macOS the report reads `crashed`, not `oom`.
- `crash-dump` Crashpad's minidump reaches the minidump endpoint with the release, the environment, the launch id and,
  for the worker, its script in `electron.v8-oom.stack` and `v8-oom-location: Reached heap limit`.
- `crash-hold` the fourth death in ten minutes holds the screen with Reload, does not reload, and the death waits on
  disk.
- `crash-report-handover` the reloaded page gets each report as it loads, by `reportId`, with `handOvers` 1; its ack
  empties the disk; a page that dies before it acks leaves the same `reportId`s to the next page; a page that never
  subscribes costs no hand-over; the held death arrives after a relaunch as its first hand-over.
- `crash-load-failed` a refused load, and a first load while offline, show "This page didn't load"; Reload brings the
  page back.
- `crash-titlebar-gpu` the title bar's and the GPU's process deaths are reported while the page lives, and the bar
  comes back.
- `crash-early` a page killed before its first document commits still comes back.
- `crash-down-page` a page load our servers answer with a 5xx is not a failed load: the window shows Cloudflare's down
  page (`public/down.html`, since `b797934290`; contract `docs/features/ui/down-page.md`). Since `6119c4a7f2` and
  `535cf0dd01` (both on production) it is a still notice with no mascot scene: a warning mark, "OpenMarket is not loading
  right now", "This page keeps checking and reloads the moment OpenMarket is back.", a line that orders already at a
  broker or exchange stay there, Reload with "Checking again in 13…", and "Updates on X" and "Discord" at the top right,
  which leave for the system browser. It checks the same address after about 15 s, 30 s, then every 60 s, stays on a
  5xx, and reloads into the chart on any other answer; Reload checks at once.
- `crash-offline-worker` once the chart has loaded once, a load while offline is answered by the web app's service worker,
  not by the shell: "We couldn't load this page" with "Try again" (`build/vite-plugins/sw-navigation-error.ts`), and
  Try again brings the priced chart back once the network is. "This page didn't load" is the first load's screen. Live
  2026-12-27 on `9ba696da18` (scratch drive on production, from a held version, which the failed check drops).

## How to get to it (user POV)

- Nothing to open: when the chart's tab crashes or runs out of memory, the window shows "This page stopped working"
  and the chart comes back by itself a second later.
- If it keeps crashing, the window stays on "This page keeps stopping" until you click Reload.
- With no connection at launch, the window shows "This page didn't load"; click Reload once you are back online.
- When OpenMarket's servers are down, the window shows "OpenMarket is not loading right now" with Reload and a
  countdown; the chart opens by itself once the site answers again.

## Driving it with control-kiyotaka-desktop

Preconditions:

- A checkout with `desktop/` at 0.1.9 or later and `doctor` reporting the Electron binary. No lane is needed: the
  scenario serves its own stub chart and minidump endpoint on `127.0.0.1` port 0 (an OS-picked port, outside the
  reserved ranges), sets `OPENMARKET_DESKTOP_URL` and `OPENMARKET_DESKTOP_CRASH_URL` itself, and ignores the
  wrapper's lane URL. It does not pack, so the one-packaged-copy rule does not apply.
- Each launch uses a fresh profile under `desktop/.verify-userdata/`. `tools/verify/quiet-mac.cjs` keeps the window
  from activating the app, so the run does not take the keyboard from whoever is at the machine.

- **Run it.** `control-kiyotaka-desktop run launch <dir> crash`. It builds the shell with `tsc`, launches it unpackaged
  under Playwright with `--js-flags=--max-old-space-size=64`, and walks seven stages: kill the page; run a worker and
  then the page out of memory; kill until the hold, then three crash-loop rounds (Reload, kill about 3 s after load),
  one round with acks withheld, a `?nosub` page, quit and relaunch; refuse a load and click Reload, kill the title bar,
  SIGKILL the GPU; launch offline and Reload; kill the page while its first response is held. The shell logs
  `desktop: page process gone, <reason> <code>, reload|hold` for each death.
- **Pass.** The summary's `crash.checks` all true, 34 of them: `chartLoaded`, `reloadingScreenShown`,
  `reloadedAfterKill`, `reportOnReload`, `reportAckedOffDisk`, `firstReported`, `firstCarriesMemory`,
  `screenGoneAfterReload`, `reloadedAfterWorkerOom`, `workerOomReported`, `dumpUploaded`, `dumpNamesTheWorker`,
  `heldScreenShown`, `noReloadWhileHeld`, `reportsKeptOnDisk`, `loopDeathsReportedByReportId`, `unackedSentAgain`,
  `loopEndsWithOneHeld`, `unsubscribedPageCostsNothing`, `heldReportAfterRelaunch`, `allDeathsReported`,
  `diskEmptiedAfterDelivery`, `failedScreenShown`, `reloadButtonReloads`, `loadFailureReported`, `titlebarReported`,
  `titlebarBack`, `gpuReported`, `offlineLaunchScreenShown`, `reloadAfterOfflineLaunch`,
  `screenGoneAfterOfflineReload`, `firstResponseHeld`, `earlyDeathComesBack` and `screenGoneAfterEarlyDeath`, and
  `pass: true`. If `reloadedAfterKill` fails the lane returns after the first stage with only its checks.
- **Read.** `firstReportAfterMs` (1315 ms on 2026-11-06, 1435 ms on 2026-11-13, 1388 ms on 2026-11-14, 1280 ms on 2026-11-17, 1360 ms on 2026-11-18, 1358 ms on 2026-11-19, 1373 ms on 2026-11-20, 1425 ms on 2026-11-21, 1333 ms on 2026-11-28 on `511ce25e50`, 1321 ms on 2026-11-29 on `ae816e402e`, 1284 ms on 2026-11-30 on `76acdfb963`, each 34 of 34 in 44 s on the first run; 1290 ms on 2026-12-01 on `f4e35b1c7b`, 34 of 34 in 43 s; 1546 ms on 2026-12-02 on `2c7f921bfc`, 34 of 34 on the first run, 50 s with its build; 1295 ms on 2026-12-03 on `9bee4fa4a1`, 34 of 34 on the first run, 45 s with its build; 1327 ms on 2026-12-04 on `395a5ed78f`, 34 of 34 on the first run, 43 s with its build; 1388 ms on 2026-12-05 on `5e29a3a700`, 34 of 34 on the first run, 43 s with its build; 1378 ms on 2026-12-06 on `f3e42e8cc2`, 34 of 34 on the first run, 44 s with its build; 1365 ms on 2026-12-07 on `a9e024b20f`, 34 of 34 on the first run, 45 s with its build; 1363 ms on 2026-12-08 on `5affe8a380`, 34 of 34 on the first run, 44 s with its build; 1317 ms on 2026-12-09 on `e86b5bebe9`, 34 of 34 on the first run, 43 s with its build), `dump` (`sentry[release]`
  `openmarket-desktop@<desktop/package.json version>`: 0.1.11 since `286ae64e72` (read 2026-11-20), 0.1.10 since
  `920afc7199`, 0.1.9 on 2026-11-06,
  `sentry[environment]` `desktop-dev`, a minidump of about 770 KB), `crashLoop` (one `reportId` per round, each with
  `handOvers` 1), `heldReport` (`action: hold`, `recentCrashes` 7, the memory fields) and `events`.
- **Proof.** The JSON summary and three frames: `crash-reloading.png` ("This page stopped working"), `crash-held.png`
  ("This page keeps stopping" with "It stopped 4 times…" and Reload) and `crash-load-failed.png` ("This page didn't
  load" with Reload). Each frame is a Playwright screenshot of the title bar's view, so it draws on a locked console.
- **The down page (no lane; a scratch script).** Serve a stub on `127.0.0.1` port 0 that answers `/chart/` by its
  `Accept`: a page load (`text/html`) gets `502` with `public/down.html` as the body until the app is up, then `200`
  and a stub page titled "Stub chart"; the page's check (a `fetch`, `*/*`) gets `502` until you flip it to `200`,
  which marks the app up. Launch the unpackaged shell with Playwright's `_electron` as the lanes do (`-r` with the absolute path
  of `tools/verify/quiet-mac.cjs`, as `crash.mjs` builds it, `.`, a fresh `--user-data-dir` under `desktop/.verify-userdata/`, cwd `desktop/`,
  `OPENMARKET_DESKTOP_URL` set to the stub's `/chart/`) on a built `desktop/dist`, take the site through
  `tools/verify/shell-page.mjs`, and wait for `#r` (Reload). Read the `om-down-page` marker, `#s` (the countdown) and
  the shell log: no `desktop: page load failed` line. Wait for the first check (about 15 s, a fifth either way) and
  see the page stay; flip the check to `200`, click `#r`, and wait for the title "Stub chart" with exactly one more page
  load. On 2026-12-03 on `9bee4fa4a1` that drive passed seven of its eight checks, the eighth being the script's own wrong header test (Gotchas): the page in 479 ms, the first check at 17.1 s
  kept it, Reload's check reloaded it once into the stub, no `page load failed` line (`down-page-shell.png`, on the
  locked console). On 2026-12-04 on `395a5ed78f` the same drive, reading the header as `no-cache`, passed every check: the page in 930 ms, the first check at 17.9 s (`502`, `cache-control: no-cache`) kept it, Reload's check got `200` and one page load opened the stub, no `page load failed` line (`down-page-shell.png`, `down-page-reloaded.png`). On 2026-12-05 on `5e29a3a700` the same drive passed every check again: the page in 470 ms, the first check at 13.4 s (`502`) kept it, Reload's check got `200` and one page load opened the stub, no `page load failed` line. On 2026-12-06 on `f3e42e8cc2` the same drive passed all seven of its checks: Reload on the page at once, the first check at 14.4 s (`502`, `cache-control: no-cache`) kept it, Reload's check got `200` and one page load opened the stub, no `page load failed` line (`down-page-shell.png` shows "Checking again in 14…"). On 2026-12-08 on `5affe8a380` the same drive passed all seven: Reload on the page in 446 ms, the first check at 13.4 s (`502`, `cache-control: no-cache`) kept it, Reload's check got `200` and one page load opened the stub, no `page load failed` line (`down-page-shell.png` shows "Checking again in 11…"). On 2026-12-09 on `e86b5bebe9` the same drive passed all seven: Reload on the page 275 ms after the launch call, the first check at 13.4 s (`502`, `cache-control: no-cache`) kept it, Reload's check got `200` and one page load opened the stub, no `page load failed` line (`down-page-shell.png` shows "OpenMarket is not loading right now" with Reload and "Checking again in 13…", `down-page-reloaded.png`); a first attempt that night died in the script's own teardown (Gotchas). On 2026-12-07 on `a9e024b20f` the same drive passed all seven again: Reload on the page at once, the first check at 15.7 s (`502`, `cache-control: no-cache`) kept it, Reload's check got `200` and one page load opened the stub, no `page load failed` line (`down-page-shell.png` shows "Checking again in 15…", `down-page-reloaded.png`). Report it as a scratch drive.
  On 2026-12-27 on `9ba696da18`, and again 2026-12-28 on `237cbe6499`, the same drive on the redrawn page passed 7 of 7 in 18 to 21 s: the page at once, the first check at
  14.5 s (`502`, `cache-control: no-cache`) kept it, Reload's check got `200` and one page load opened the stub. A
  second launch pressed its two links: `https://x.com/openmarket_xyz` and `https://discord.gg/openmarket` each logged
  `desktop: external` and the window stayed.
- **Offline after a first load (no lane; a scratch script).** Launch on production, wait for a priced title, call
  `page.context().setOffline(true)` and reload: the page reads "We couldn't load this page". Then `setOffline(false)` and
  press "Try again". `session.defaultSession.enableNetworkEmulation` does not cut the network here: with it the reload drew a
  live chart (2026-12-27).
- **Unit level.** `desktop/tests/main/process-gone.test.ts`, `crash-reporter.test.ts` and `report-hand-over.test.ts`
  run in `control-kiyotaka-desktop cli -- pnpm --filter @openmarket/desktop test`. Not a live proof.

## Gotchas

- The frames show the stub chart's title ("Stub chart") or its `127.0.0.1:<port>/chart/` URL, never the real chart.
- Pass `quiet-mac.cjs` to `-r` by its absolute path. On 2026-12-04 a bare `tools/verify/quiet-mac.cjs` (no `./`), which Node
  resolves as a package name, left `electron.launch` attached to the debugger with no window until Playwright's
  180 s timeout; the absolute path launched at once.
- In a scratch drive, read `app.process().pid` before `app.close()`. With Playwright 1.64 a call to `app.process()`
  after the close throws `Cannot read properties of undefined (reading '_object')`, which on 2026-12-09 ended the
  down page's first drive in its `finally` with no summary; the shell had already quit, and the re-run passed.
- The down page's check sets `cache: 'no-store'`, and Chromium sends that as `cache-control: no-cache` on the wire; a
  stub that looks for `no-store` in the header reads red on a working page. Its countdown stops while the page is
  hidden (the page's own hidden-tab rule), and the unattended mini hides the shell window 30 to 40 s after launch, so
  drive the Reload press inside that window rather than waiting for the 30 s and 60 s checks. Cloudflare's own rule,
  and a real 5xx from production, have no driver.
  A recovery over the real chart has no driver: the lane cannot crash the production page on demand without its stub.
- The scenario asserts the report reached a page and was acked, using the stub's own `fetch` to its server. The real
  page's `startDesktopReports` beacon (`sendOwnBudgetBeacon` to the app's one event path, `ANALYTICS_CAPTURE_PATH` `/e/` in
  `src/environment/analytics-capture-path.ts`, since `d4bd244850`; `/i/v0/e/` before, which EasyPrivacy now blocks) and its PostHog fields (`$os`, `docRid`,
  `tabId`; since `6da97b450d` no `appVersion`, only `buildId` and `desktopVersion`) are covered by `tests/utility/desktop/desktop-analytics.reports.spec.ts` only.
- Crashpad's upload to the real Sentry project is rate-limited to one an hour and only from a release or internal
  build; the lane's dump goes to its own stub endpoint.
- `reloadingScreenShown` polls a short window and `reportOnReload` must arrive within 6 s; under heavy machine load
  read a red on those two against the load figures before calling it a regression.
- The returns lane's `bridgeTwoMembers` and the notify lane's `bridgeUnchanged` still expect a two-member bridge; the
  `reports` member, and since `a2c0975b7b` `holdsSession`, are more reasons they read red (see [returns](./return-channel-and-bridge.md)).
- **The scenario can stall in stage 6 or 7 with no summary.** On 2026-11-20 the first run stalled in stage 6: the
  offline launch logged `page load failed, ERR_EMPTY_RESPONSE` and `load failed ... ERR_EMPTY_RESPONSE (-324)`, then
  nothing until the 300 s watchdog, where a passing run goes on to stage 7's launch. A `sample` again showed the shell's
  main thread in the Node inspector's dispatcher. That Electron ignored SIGTERM and went only on SIGKILL: after stopping
  a stalled run, check `ps` for its pid before the re-run, which launches on the same `.verify-userdata/crash` profile.
  The re-run passed 34 of 34 in 44 s. On 2026-11-18 the first run printed the early death's
  `page process gone, killed 2, reload` and `load failed ... ERR_ABORTED (-3)`, then nothing for 10 minutes: the shell's
  main thread sat in the Node inspector's dispatcher (a `sample` of the Electron main process), so the untimed
  `app.close()` in `quit` (then `launch.mjs:104`; `:110` since the leave lane's lines) or the `killPage` evaluate never returned. The three frames were already
  written. Wrap `run launch ... crash` in a watchdog of about 5 minutes, stop only the `launch.mjs` and Electron pids
  under your own checkout, and run it once more; the re-run passed 34 of 34 in 46 s. A timeout on those two calls is a
  lane change in `desktop/tools/verify/` (product-lane gap).
  On 2026-12-19 a lane run with no watchdog stalled in stage 6 the same way. A SIGKILL of only the crash profile's
  Electron (its command line names `.verify-userdata/crash` under your checkout) let stage 6's quit return; stage 7
  then ran, and the lane printed 34 of 34 with exit 0 after 633 s. Its checks stand; report the stall and the kill
  beside them, because the exit code alone reads as a clean run.
