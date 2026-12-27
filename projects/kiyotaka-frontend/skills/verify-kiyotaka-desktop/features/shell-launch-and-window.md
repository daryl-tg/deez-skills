# Shell launch and window

The shell opens one window on the production chart (`https://openmarket.xyz/chart/`, the only channel since 0.1.0-beta.6;
a dev lane overrides it with `OPENMARKET_DESKTOP_URL`), takes a single-instance lock so a second launch focuses the
first window, and remembers the window's position, size and maximized state across launches. The window has no system
title bar: a 36 px bar view above the page carries Back, Forward, the page title and an update button, and draws its
own tooltips; on Windows and Linux the menu bar stays hidden until Alt. A packaged release build shows a one-time
"You're on the OpenMarket desktop beta 🎉" notice on first launch. When the page's process dies, the bar's view covers the window with a recovery screen and the
page reloads; see [crash recovery and reports](./crash-recovery-and-reports.md). Since 0.1.10 (`ade12fe660`) the two
views fill what the screen shows of the window, never the raw content size: in full screen they fit the display,
maximized its work area, and they lay out again on a resize, on entering or leaving full screen, on maximize and
unmaximize, and on every display change (`desktop/src/main/view-area.ts`); some Linux desktops (Mint Cinnamon) report a
content size past the screen, which cut the page's right edge and footer in full screen through 0.1.9. Since
`2a1a975aaa` (2026-12-21, package still 0.1.11) a window with several displays is sized by a display its content size
fits, not by its position alone: a Wayland window reports its position as 0,0, so a maximized or full-screen page on a
second, larger display used to be cut to the first one's size. Since
`a2c0975b7b` a close, a quit, a reload and an update's restart ask first while the page holds a trading session; see
[leave guard](./leave-guard.md). Last driven 2026-12-28 on product tree `237cbe6499` (`origin/main`, 8 commits after `9ba696da18`; `desktop/` unchanged there and, but for its README, at that night's tip `51adabb614`), on the locked console: the `window` lane timed out at its canvas wait again (66 s), the `canvas:visible` scratch copy ran it to 9 of 12 in 107 s, a priced first launch (`49,821.39` over candles) and the same three relaunch checks red, and the view-sizing scratch drive passed windowed, maximized, restored, wrong display and display change in 8 s; full screen is not proved again (`isFullScreen()` read false and the bounds 1400 by 900 when they were measured). Before that, driven 2026-12-24 on product tree `f8c62fa04d` (`origin/main`, 82 commits after `be62323078`; `desktop/` unchanged), on the locked console: the `window` lane timed out at its canvas wait again (67 s, no summary), the `canvas:visible` scratch copy ran it to 9 of 12 in 104 s, a priced first launch (`47,233.67 ▼ BTC-USD`, candles in `unit-01-chart.png`) and the same three relaunch checks red, and the view-sizing scratch drive passed windowed, maximized, restored, wrong display and display change in 8 s, with full screen not proved again (`isFullScreen()` read false by the time the bounds were read). Before that, driven 2026-12-23 on product tree `be62323078` (`origin/main`, 81 commits after `38b24349f1`; `desktop/` unchanged), on the locked console: the `window` lane timed out at its canvas wait again (62 s, no summary), the `canvas:visible` scratch copy ran it to 9 of 12 in 104 s, a priced first launch (`46,886.22 ▼ BTC-USD`, `unit-01-chart.png` opened: candles, no dialog) and the same three relaunch reds, and the view-sizing scratch drive passed windowed, maximized, restored, wrong display and display change again (its full-screen read is not proof: the window was back at 1400 by 900 when the bounds were read). Before that, driven 2026-12-22 on product tree `38b24349f1` (`origin/main`, 43 commits after `bf2f6b1f7b`; `desktop/` changed only in the view sizing, `2a1a975aaa`, and `parity.mjs`), on the locked console at a load average of about 16 to 27 on 10 cores: the `window` lane timed out at its canvas wait again (`launch.mjs:102`, 65 s, no summary), the `canvas:visible` scratch copy ran it to 9 of 12 in 108 s, a priced first launch (`44,610.18 ▼ BTC-USD`, 15 canvases, `unit-01-chart.png` opened: candles, VWAP, no dialog) and the same three relaunch reds (`relaunchBtcTitle`, `relaunchCanvas`, `relaunchMaximized`), and a scratch drive proved the new display check (`launch-view-area`). Before that, driven 2026-12-21 on product tree `bf2f6b1f7b` (`origin/main`, 29 commits after `05209501ae`; `desktop/` and `desktop/tools/verify/` unchanged), on the locked console at a load average of about 11 on 10 cores: the `window` lane timed out at its canvas wait again (`launch.mjs:102`, 65 s, no summary), and the `canvas:visible` scratch copy ran it to 9 of 12 in 106 s, a priced first launch (`46,643.67 ▼ BTC-USD`, 15 canvases, `unit-01-chart.png` opened: candles, VWAP, no dialog) and the same three relaunch reds (`relaunchBtcTitle`, `relaunchCanvas`, `relaunchMaximized`). Before that, driven 2026-12-20 on product tree `05209501ae` (`origin/main`, 20 commits after `1933c0df9f`; `desktop/` and `desktop/tools/verify/` unchanged), on the locked console at a load average of about 11 to 14 on 10 cores: the `window` lane timed out at its canvas wait again (`launch.mjs:102`, 66 s, no summary), and the `canvas:visible` scratch copy ran it to 9 of 12 in 108 s, a priced first launch (`47,158.28 ▼ BTC-USD`, 15 canvases, `unit-01-chart.png` opened: candles, VWAP, no dialog) and the same three relaunch reds (`relaunchBtcTitle`, `relaunchCanvas`, `relaunchMaximized`). Before that, driven 2026-12-19 on product tree `1933c0df9f` (`origin/main`, 111 commits after `e807755591`; `desktop/` and `desktop/tools/verify/` unchanged), on the locked console at a load average of 10 to 29 on 10 cores: the `window` lane timed out at its canvas wait again (`launch.mjs:102`, 74 s, no summary), and the `canvas:visible` scratch copy ran it to 9 of 12 in 108 s, its first launch a priced candle frame (`45,978.13 ▲ BTC-USD`, `unit-01-chart.png`, opened), the same three relaunch checks red. Before that, driven 2026-12-18 on product tree `e807755591` (`origin/main`, 72 commits after `a3d2fa60f4`; `desktop/` and `desktop/tools/verify/` unchanged), on the locked console: the `window` lane timed out at its canvas wait (`launch.mjs:102`, 65 s, no summary; see Gotchas), and a scratch copy that waits for `canvas:visible` ran it to 9 of 12 in 103 s, its first launch a priced candle frame (`45,898.65 ▼ BTC-USD`, `unit-01-chart.png`, opened), the same three relaunch checks red. Before that, driven 2026-12-17 on product tree `a3d2fa60f4` (`origin/main`, 133 commits after `435636987f`; `desktop/` and `desktop/tools/verify/` unchanged), on the locked console at a load average of 17 to 25: `window` 9 of 12 in 108 s on its own with its build, its first launch a priced candle frame (`43,805.61 ▲ BTC-USD`, `unit-01-chart.png`, opened, no prompt), the same three relaunch checks red. Before that, driven 2026-12-16 on product tree `435636987f` (`origin/main`, 67 commits after `5bb4b10984`; `desktop/` and `desktop/tools/verify/` unchanged), on the locked console at a load average of 13 to 21: `window` 9 of 12 in 106 s on its own with its build, its first launch a priced candle frame (`45,456.87 ▼ BTC-USD`, `unit-01-chart.png`, opened, no prompt), the same three relaunch checks red (`relaunchBtcTitle`, `relaunchCanvas`, `relaunchMaximized`). Before that, driven 2026-12-15 on product tree `5bb4b10984` (`origin/main`, 39 commits after `d6a48d4bcd`; `desktop/` and `desktop/tools/verify/` unchanged), on the locked console at a load average of about 27: `window` 9 of 12 in 172 s on its own with its build, its first launch a priced candle frame (`46,224.19 ▼ BTC-USD`, `unit-01-chart.png`, opened, no prompt), the same three relaunch checks red (`relaunchBtcTitle`, `relaunchCanvas`, `relaunchMaximized`). Before that, driven 2026-12-14 on product tree `d6a48d4bcd` (`origin/main`, 33 commits after `597a708095`; `desktop/` and `desktop/tools/verify/` unchanged), on the locked console: `window` 9 of 12, first in a call with `leave` (113 s for the call with its build), its first launch a priced candle frame (`47,949.65 ▲ BTC-USD`, `unit-01-chart.png`, opened, no prompt), the same three relaunch checks red (`relaunchBtcTitle`, `relaunchCanvas`, `relaunchMaximized`); a first call with `links` lost its summary when `links` threw. Before that, driven 2026-12-13 on product tree `597a708095` (`origin/main`, 34 commits after `18619218fb`; `desktop/` and `desktop/tools/verify/` unchanged), on the locked console: `window` 9 of 12 in 813 s, first in a sequence, its first launch a priced candle frame (`47,709.07 ▲ BTC-USD`, `unit-01-chart.png`, opened, no prompt), the same three relaunch checks red (`relaunchBtcTitle`, `relaunchCanvas`, `relaunchMaximized`). Before that, driven 2026-12-12 on product tree `18619218fb` (`origin/main`, 77 commits after `61e5181b22`; `desktop/` and `desktop/tools/verify/` unchanged), on the locked console: `window` 9 of 12 in 1081 s, first in a sequence (105 s the night before; `leave` and `notify` ran many times slower in the same sequence too, at a load average of 9 to 14, while `crash` took its usual 46 s), its first launch a priced candle frame (`47,390.74 ▲ BTC-USD`, `unit-01-chart.png`, opened), the three relaunch checks red on the lock. Before that, driven 2026-12-11 on product tree `61e5181b22` (`origin/main`, 143 commits after `a73b7098c5`; `desktop/` and `desktop/tools/verify/` unchanged), on the locked console: `window` 9 of 12 in 105 s, first in a sequence, its first launch a priced candle frame (`47,486.6 ▼ BTC-USD`, `unit-01-chart.png`, opened), the three relaunch checks red on the lock. Before that, driven 2026-12-10 on product tree `a73b7098c5` (`origin/main`, 160 commits after `e86b5bebe9`; `desktop/` and `desktop/tools/verify/` unchanged), on the locked console: `window` 9 of 12 in 106 s, first in a sequence, its first launch a priced candle frame (`49,665.90 ▼ BTC-USD`, `unit-01-chart.png`, no dialog over the chart), and the same three relaunch checks red; `capture` was not attempted. Before that, driven 2026-12-09 on product tree `e86b5bebe9` (`origin/main`, 77 commits after `5affe8a380`; `desktop/` unchanged), on the locked console: `window` 9 of 12 in 106 s, first in a sequence, its first launch a priced candle frame (`47,640.29 ▼ BTC-USD`, `unit-01-chart.png`, no dialog over the chart), and the same three relaunch checks red; `capture` was not attempted. Before that, driven 2026-12-08 on product tree `5affe8a380` (`origin/main`, 69 commits after `a9e024b20f`; `desktop/` unchanged), on the locked console: `window` 9 of 12 in 105 s, first in a sequence, its first launch a priced candle frame (`47,715.52 ▼ BTC-USD`, `unit-01-chart.png`), and the same three relaunch checks red; `capture` was not attempted. Before that, driven 2026-12-07 on product tree `a9e024b20f` (`origin/main`, 42 commits after `f3e42e8cc2`; `desktop/` unchanged), on the locked console: `window` 9 of 12 in 107 s, first in a sequence, its first launch a priced candle frame (`46,746.23 ▲ BTC-USD`, `unit-01-chart.png`), and the same three relaunch checks red; `capture` was not attempted. Before that, driven 2026-12-06 on product tree `f3e42e8cc2` (`origin/main`, 475 commits after `5e29a3a700`; `desktop/` unchanged), on the locked console: `window` 9 of 12 in 107 s, first in a sequence, its first launch a priced candle frame (`43,178.29 ▲ BTC-USD`, `unit-01-chart.png`), and the same three relaunch checks red; `capture` was not attempted. Before that, driven 2026-12-05 on product tree `5e29a3a700` (`origin/main`, 48 commits after `395a5ed78f`; `desktop/` unchanged), on the locked console: `window` 9 of 12 in 106 s, first in a sequence, its first launch a priced candle frame (`48,171.57 ▼ BTC-USD`, `unit-01-chart.png`, the top bar showing the new "Guest mode" word button), and the same three relaunch checks red; `capture` was not attempted. Before that, driven 2026-12-04 on product tree `395a5ed78f` (`origin/main`, 41 commits after `9bee4fa4a1`; `desktop/` unchanged), on the locked console: `window` 9 of 12 in 106 s, first in a sequence, its first launch a priced candle frame (`52,102.75 ▲ BTC-USD`, `unit-01-chart.png`), and the same three relaunch checks red; `capture` was not attempted. Before that, driven 2026-12-03 on product tree `9bee4fa4a1` (`origin/main`, 53 commits after `2c7f921bfc`; `desktop/` unchanged), on the locked console: `window` 9 of 12 in 107 s, first in a sequence, its first launch a priced candle frame (`59,737.06 ▼ BTC-USD`, `unit-01-chart.png`), and the relaunch's title, canvas and maximized checks red as on every locked night; `capture` was not attempted. Before that, driven 2026-12-02 on product tree `2c7f921bfc` (`origin/main`, 96 commits after `f4e35b1c7b`; `desktop/` unchanged), on the locked console: `window` 9 of 12 in 121 s, its first launch a priced candle frame (`60,451.27 ▼ BTC-USD`, `unit-01-chart.png`), and the relaunch's title, canvas and maximized checks red as on every locked night; `capture` was not attempted. Before that, driven 2026-12-01 on product tree `f4e35b1c7b` (`origin/main`, 36 commits after `76acdfb963`; `desktop/` unchanged), on the locked console: `window` 9 of 12 in 108 s, its first launch a priced candle frame (`58,118.6 ▼ BTC-USD`, `unit-01-chart.png`) through the router's new `createHomeHistory()`, and the relaunch's title, canvas and maximized checks red as on every locked night; `capture` was not attempted. Before that, driven 2026-11-30 on product tree `76acdfb963` (`origin/main`, 41 commits after `ae816e402e`; `desktop/` unchanged), on the locked console: `window` 9 of 12 in 106 s, its first launch a priced candle frame (`60,251.51 ▲ BTC-USD`, `unit-01-chart.png`) and the relaunch's title, canvas and maximized checks red as on every locked night; `capture` was not attempted. Before that, driven 2026-11-27 on product tree `78e0c2f534` (`origin/main`, 81 commits after `1d1a3e1410`; `desktop/`, `desktop/tools/verify/` and the shell's own code unchanged; `src/pages/desktop/return.page.vue` and `src/utility/desktop/` changed only for cTrader's return, `c588843264`), on the locked console: `window` with `links` 9 of 12 in 147 s. Its first launch on production read `BTC-USD` with no price, and its frame (`unit-01-chart.png`) shows the guest chart's legend with empty values and "Loading chart...", no candles; the lane's `btcTitle` matches `/BTC/` alone, so it passed. The relaunch's title, canvas and maximized checks were red, as on every locked night. A scratch Playwright launch of the unpackaged shell on production eight minutes later read a priced title from its first sample (`60,720.68 ▲ BTC-USD`) and drew candles under the guest signup prompt, while "Your network is slow" came and went; the empty first launch was production's data being slow, not the shell. Before that, driven 2026-11-26 on product tree `1d1a3e1410` (`origin/main`, 76 commits after `ec531568de`; `desktop/`, `src/pages/desktop/`, `src/utility/desktop/` and `desktop/tools/verify/` unchanged), on the locked console: `window` on its own 9 of 12 in 108 s, its first launch on production titled `60,293.36 ▲ BTC-USD` with a candle frame, and the relaunch's title, canvas and maximized checks red as on every locked night; `capture` was not attempted. Before that, driven 2026-11-25 on product tree `ec531568de` (`origin/main`; `desktop/` 0.1.11 and `desktop/tools/verify/` unchanged since `5a11c4970d`), on the locked console: `window` on its own 9 of 12 in 103 s, its first launch on production a candle frame titled `59,703.5 ▲ BTC-USD` (the combined `window links` run drew the same chart and then threw in `links`, so its `window` summary never printed), the second instance focused, and `relaunchBtcTitle`, `relaunchCanvas` and `relaunchMaximized` red on the lock. `capture` was not attempted on the lock. Before that, driven 2026-11-24 on product tree `5a11c4970d` (`origin/main`; `desktop/` 0.1.11; `index.ts`, `window-state.ts` and `launch.mjs` unchanged), on the locked console: `window` 9 of 12 in 103 s, its first launch on production a candle frame titled `61,350.01 ▼ BTC-USD` with no guest signup prompt yet, the second instance focused, and the three relaunch checks red on the lock as before; `capture` was not attempted. Before that, driven 2026-11-21 on product tree `92f4a841ef` (`origin/main`; `desktop/` 0.1.11;
`a2c0975b7b` added the leave guard's close handler to `index.ts`, which asks nothing of a guest chart), with the
console session locked at a load average of 5 to 14 on 10 cores: `window` on production, run on its own, passed 9 of 12
in 105 s (the first launch drew `58,244.0 ▲ BTC-USD` with candles and VWAP in `unit-01-chart.png`; the second instance
and the saved maximized bounds passed; the three relaunch checks red on the lock), and `capture --prod` logged
`desktop: loaded https://openmarket.xyz/chart/` and failed after 240 s with no display surface (258 s in all). The
dev-lane `capture` and the sign-in capture were not run, because the lock gives them no frame either. A scratch drive
of the unpackaged shell on the dev lane the same night drew `58,238.74 ▼ BTC-USD` (see the leave guard guide). Before
that, driven 2026-11-20 on product tree `cf9dbea566` (`origin/main`; `desktop/` now 0.1.11, and `d5f716e49d`'s Microsoft Store checks in
`index.ts` and `updater.ts` do nothing on macOS), with the console session locked at a load average of 3 to 6 on 10
cores: `window` on production, run on its own, passed 9 of 12 in 105 s (the first launch drew `62,151.89 ▲ BTC-USD` with
candles and VWAP in `unit-01-chart.png`; the second instance and the saved maximized bounds passed; the three relaunch
checks red on the lock), and `capture --prod` logged `desktop: loaded https://openmarket.xyz/chart/` and failed after
240 s with no display surface (258 s in all). The dev-lane `capture` was not run: the lane's backend host did not
resolve (see the [index](./README.md)). Before that, driven
2026-11-19 on product tree `70ca7763c6` (`origin/main`; `desktop/` unchanged since `c2c02b7b42`, still 0.1.10), with the
console session locked at a load average of about 2.5 on 10 cores: `window` on production, run on its own, passed 9 of 12
in 104 s (the first launch drew `62,451.49 ▼ BTC-USD` with candles and VWAP in `unit-01-chart.png`; the second instance
and the saved maximized bounds passed; the three relaunch checks red on the lock), and `capture --prod` logged
`desktop: loaded https://openmarket.xyz/chart/` and failed after 260 s with no display surface. Before that, driven
2026-11-18 on product tree `c5bba6b889` (`origin/main`; `desktop/` unchanged since `c2c02b7b42`, still 0.1.10), with the
console session locked at a load average of about 3.5 on 10 cores: `window` on production, run on its own, passed 9 of 12
(the first launch drew `63,938.57 ▲ BTC-USD` with candles and VWAP in `unit-01-chart.png`; `secondInstanceLine`,
`secondInstanceExited` and `oneWindow` passed; `relaunchBtcTitle`, `relaunchCanvas` and `relaunchMaximized` red on the
lock), as on the earlier locked nights. Before that, driven
2026-11-17 on product tree `eb485636f1` (`origin/main`; `desktop/` unchanged since `c2c02b7b42`, still 0.1.10), with the
console session locked at a load average of 3 to 7 on 10 cores. The `window` scenario on production, run on its own,
passed 9 of 12 in 102 s: the first launch drew `64,958.82 ▲ BTC-USD` with candles and VWAP in `unit-01-chart.png`, the
second instance and the saved bounds passed, and the three relaunch checks went red on the lock. `capture --prod` logged
`desktop: loaded https://openmarket.xyz/chart/` and failed after 240 s with no display surface. The dev-lane `capture`
and the sign-in capture were not run, because the dev lane's `doctor` failed on its backend (see the
[index](./README.md), a backend proxy host that does not resolve). Before that, driven
2026-11-16 on product tree `6bfc742bc8` (`origin/main`; `desktop/` unchanged since `c2c02b7b42`, still 0.1.10), with the
console unlocked (`IOConsoleLocked` false) at a load average of 3 to 6 on 10 cores. `capture` on the warmed dev lane
(`65,073.99 ▲ BTC-USD`, 18 canvases) and `capture --prod` (`65,067.55 ▼ BTC-USD`) both drew candles with VWAP under the
guest signup prompt. This is the first production capture since 2026-10-28 that is not the boot splash.
`capture --prod --path '?login=1'` drew the one-card sign-in dialog with Google and X and no Passkey pill. The `window`
scenario on production, run on its own, passed 9 of 12 in 103 s and again in 102 s, then 12 of 12 in 28 s. In the two
red runs the three relaunch checks failed with `relaunchCapture: {}` and no `unit-01-relaunch.png`. The relaunch child
logged `desktop: loaded` and no `capture:` line before the lane's 90 s kill (then `launch.mjs:117`, `:120` since the
leave lane's lines). In the green run the
child ran 14 s and drew a maximized candle frame at the saved 120,110 bounds. A hand relaunch of `capture.js` on the
red run's profile (`desktop/.verify-userdata/window`) drew the same frame in 16 s. So the relaunch also fails on an
unlocked console; the cause is not isolated. The combined `run launch ... window links` printed the relaunch's capture
line (maximized, priced) before `links` threw. Before that, driven
2026-11-14 on product tree `c7d4eccfac` (`origin/main`; `desktop/` unchanged since `c2c02b7b42`, still 0.1.10) with the
console session locked, at a load average of 5 to 7 on 10 cores, the same result as 2026-11-13 on `963af59de1`. The
`window` scenario on production, run on its own, passed 9 of 12 in 103 s: the first launch, the second instance and the
saved bounds passed, and the three relaunch checks (`relaunchBtcTitle`, `relaunchCanvas`, `relaunchMaximized`) went red
on the lock, the same split as from 2026-10-29 to 2026-11-10. `capture --prod` logged `desktop: loaded
https://openmarket.xyz/chart/` and then failed after 240 s with "the window had no display surface", leaving only
`shell-chart-prod.shell.log`; the last frames are 2026-11-12's. In the combined `run launch ... window links` the
`links` half throws, so no JSON summary prints and the `window` result is lost; run `window` on its own. Before that, driven
2026-11-12 on product tree `74ccd3cdcc` (`origin/main`; `desktop/` unchanged since `c2c02b7b42`) with the console session
unlocked for the first time since 2026-10-28, at a load average of 5 to 20 on 10 cores. The `window` scenario on
production, run on its own, passed 12 of 12 in 36 s: first launch `73,736.4 ▲ BTC-USD`, the second instance focused it,
and the relaunch captured a maximized candle frame at the saved 120,110 bounds (`unit-01-relaunch.png`). `capture` on
the warmed dev lane passed every check (`73,770.5 ▼ BTC-USD`, 18 canvases) and its PNG shows candles under the guest
signup prompt; `capture --prod` passed every check on a priced title, yet its PNG shows the boot splash at 0 percent (see
Gotchas); `capture --prod --path '?login=1'` drew the one-card sign-in dialog with Google and X and no Passkey pill. A
scratch drive proved full screen (`launch-view-area`). Since `f4e57b0390` (after `c2c02b7b42`) the window and tab title
read one display name, `BTC-USD` with no spaces, where earlier runs read `BTC - USD`; no lane matches the separator.
Before that, driven
2026-11-10 on product tree `c2c02b7b42` (`origin/main`, desktop 0.1.10 from `920afc7199`) with the console session
locked and the machine at a load average of 4 to 6 on 10 cores. The `window` scenario on production, run on its own, passed 9 of 12 in
102 s, the same split as every run since 2026-10-29: the first launch logged `desktop: loaded
https://openmarket.xyz/chart/` with the title `74,699.1 ▲ BTC - USD` and a candle frame (`unit-01-chart.png` shows
the 1h BTC-USD candles with VWAP, not the splash), the second instance focused it (`desktop: second instance,
focusing`, exit 0, one window), and the saved bounds (moved to 120,110 at 1280 by 800, maximized) matched on relaunch.
The three relaunch checks (`relaunchBtcTitle`, `relaunchCanvas`, `relaunchMaximized`) went red because the relaunch is
a `capture.js` launch, which a locked screen leaves with no frame (`relaunchCapture: {}`). No `capture` was attempted
from 2026-10-31 to 2026-11-09 for that reason; on 2026-10-29 and 2026-10-30 every `capture` got no frame. The last
captures were on 2026-10-28 on `5365748ef3`: the dev-lane frame showed the boot splash, and the production frames
showed candles and the sign-in screen. The `window` scenario was last 12 of 12 that day. No lane drives the title bar's buttons or the view sizing, but on 2026-11-09 a scratch Playwright drive of the unpackaged shell on the dev lane proved
them (see `launch-titlebar` and `launch-view-area`). The Alt menu bar and the beta notice have no live driver (unit tests in `desktop/tests/main/` only; the beta notice never shows on a dev
lane or an unpackaged launch). Windows and Linux are unproven on a real machine.

## Sub-features

- `launch-chart` the window loads the chart and candles stream.
- `launch-single` a second launch logs `desktop: second instance, focusing`, exits `0` and leaves one window.
- `launch-user-agent` every request the window sends ends its user agent with `OpenMarketDesktop/<version>`, after
  Electron's own tokens (`desktop/src/main/user-agent.ts`), and the page never branches on it. Live 2026-12-16
  (`435636987f`, scratch drive, no lane): three requests to a stub server ended `OpenMarketDesktop/0.1.11`.
- `launch-window-state` moved, resized and maximized bounds come back on relaunch. A first launch on a fresh profile
  opens at 1400 by 900 (`DEFAULT_BOUNDS`, `desktop/src/main/window-state.ts`; live 2026-12-09 on `e86b5bebe9`, the
  `window` lane's first launch logged `desktop: window bounds {"x":260,"y":30,"width":1400,"height":900}` on the
  mini's 1920 by 1080 display, and its relaunch the saved `{"x":120,"y":110,"width":1280,"height":800}`).
- `launch-login` the sign-in screen renders in the shell with email code, password, Google and X, and no passkey pill.
  Since `4b8f78a775` (2026-11-03, after `1af9ebbe07`) the dialog is one card: Email me a code, Sign in with a password
  instead, "Or continue with" and a row of outlined pills (Passkey, Google, X in a browser; Google and X in the shell,
  where `PasskeyService.isSupported()` is false under the bridge). Since `37afa417b0` (2026-11-04, after `8436920004`)
  the Turnstile widget (`login-signup-turnstile`) sits between the address and "Email me a code", and an unticked
  Cloudflare checkbox keeps the button off with "Complete the security check above to continue." under the fields.
  The shell frame of the new card was first captured 2026-11-12 on `74ccd3cdcc` (`shell-login-prod.png`).
- `launch-view-area` the bar and page views fill the visible window: the display in full screen, its work area when
  maximized, re-laid on full screen, maximize and display changes. Windowed, resized and maximized live on macOS
  2026-11-09 (`27fb2d4621`, scratch drive, no lane reads the bounds): the bar view was `{0,0,W,36}` and the page view
  `{0,36,W,H-36}` at 1400 by 900, at 1280 by 800, and maximized on the 1920 by 1080 display (work area 1920 by 1050,
  page 1920 by 1014), and again after unmaximize. Full screen live 2026-11-12 (`74ccd3cdcc`, scratch drive, unlocked
  console): `setFullScreen(true)` took, the content read 1920 by 1080 on the 1920 by 1080 display, the bar view
  `{0,0,1920,36}` and the page `{0,36,1920,1044}`, and after `setFullScreen(false)` both came back to 1400 wide (page
  `{0,36,1400,864}`). On 2026-11-09 `setFullScreen(true)` left `isFullScreen()` false for 12 s on the locked console. The Linux cut shows only on some Linux desktops;
  `desktop/tests/main/view-area.test.ts` covers it. Since `2a1a975aaa` the display named by the window's position is
  kept only when it is the sole display or the content size is within 64 px of it (`DISPLAY_FIT_MARGIN`); otherwise the
  closest display within 64 px is used, and with none the content size is left alone. Live 2026-12-22 (`38b24349f1`,
  scratch drive on a stub page, macOS with two 1920 by 1080 displays, locked console): with `getDisplayMatching` faked
  to a 1536 by 864 display beside the real one, a maximized page still filled 1920 by 1014; with that small display
  faked as the only one, it was trimmed to 1536 by 828; with the real calls back, a display change laid it out at 1920
  by 1014 again. Full screen did not hold on the locked console that night: `isFullScreen()` read true once, then false
  within 500 ms with no `enter-full-screen` event. The Wayland report itself is unproven on a real machine.
- `launch-held-version` the app, like every desktop browser, opens the chart from a copy of the start page kept on the
  device for up to a day, and mounts nothing until the server says that version may still run (`load-half`; one browser in
  five from `016b7a9188`, all of them since `ea080c5a38`, on production in `731f963d9c`; contract
  `docs/features/perf/startup-performance/held-version.md`). The person sees the same chart. So **the app can run a web
  version up to a day behind production, and View, Reload and View, Return to OpenMarket both keep it. View, Force Reload
  takes the newest.** Read `window.__kiyoBuildId` and `window.__kiyoHeldVersion.held` before you report that a deployed
  change is missing in the shell. A fresh profile is never held on its first load. Internal accounts (admin,
  frontend_dev, QA) and every host but `openmarket.xyz` keep nothing (source-read). Live 2026-12-28 on `237cbe6499` (scratch drive on production
  `731f963d9c`, no switch set by hand): the copy was saved on the second load, Reload and Return to OpenMarket opened it
  (`held` true, `state` `ok`, a 59 ms wait, priced), Force Reload did not, and neither did a Reload once the copy was
  dated 25 hours back. Nobody drove a held copy older than the served one, a rollback or an urgent release
  (`build/urgent-release.json`); no lane reads any of it.
- `launch-titlebar` the bar's Back, Forward, title and update button, disabled while a block or sign-in screen covers
  the window. Live 2026-11-09 (`27fb2d4621`, scratch drive, no lane): Back and Forward start disabled, Back turns on after a page navigation; clicking Back returned to
  `/chart/` and turned Forward on, clicking Forward returned to the page; hovering a button draws the bar's own `#tip` (Back, Forward, "Check for updates") and it
  hides when the pointer leaves; `#title` carried the page's title (`75,768.3 ▼ BTC - USD`); clicking `#update` in an unpackaged launch logs `desktop: update check skipped,
  unpackaged` and leaves the label unchanged. The disabled state under a block or sign-in screen is still undriven. `capture` grabs the page view only, so the bar is never in a frame. The crash
  lane's frames are screenshots of the bar's own view, which grows to cover the window for a recovery screen: on
  2026-11-06 they showed Back, Forward, the page title ("Stub chart", or the URL while the load failed) and a round
  arrow at the right above the screen. That proves the bar draws; its buttons and tooltips are still undriven.
- `launch-beta-notice` the one-time beta notice on a packaged release build. Live verification pending: no lane packs
  a non-dev-lane build.

## How to get to it (user POV)

- Open OpenMarket from the dock or taskbar. The chart appears in its own window under the app's own title bar.
- Open it again while it runs. The existing window comes forward.
- Move or maximize the window, quit, and open it again.
- Press the top bar's Guest mode button, or open `?login=1`, to see the sign-in screen.

## Driving it with control-kiyotaka-desktop

Preconditions:

- Baseline from the [index](./README.md): lane up on the recorded port, `doctor` exit `0`.

- **Capture the chart.** Run `control-kiyotaka-desktop capture <dir>/shell-chart.png`. It prints the shell's
  `desktop: window bounds` and `desktop: loaded http://127.0.0.1:<port>/chart/` lines, the `capture:` JSON, then a
  checks line that must read every check `true`, with a title such as `73,770.5 ▼ BTC-USD`. Open the PNG: it must
  show candles, not the boot splash (see Gotchas). The PNG and `<dir>/shell-chart.json` survive.
- **Against the deployed chart.** `control-kiyotaka-desktop doctor --prod`, then
  `control-kiyotaka-desktop capture <dir>/shell-chart-prod.png --prod`. The loaded line names
  `https://openmarket.xyz/chart/`.
- **The sign-in screen.** `control-kiyotaka-desktop capture <dir>/shell-login-prod.png --prod --path '?login=1'`.
  Open the PNG: "Sign in or create an account", Email me a code, Sign in with a password instead, "Or continue with",
  then Google and X pills. There is no Passkey pill in the shell; the same dialog in Chromium shows one
  (`login-signup-passkey-btn`, "Passkey", read on `/chart/auth` on 2026-11-04), which is the proof of
  `src/services/passkey.service.ts` refusing passkeys under the bridge. No Turnstile widget shows for clean traffic;
  when Cloudflare asks for its checkbox, it shows between the address and "Email me a code", and the button stays off
  until it is ticked (see [sign-in](./browser-signin-and-checkout.md)).
- **Single instance and window state.** `control-kiyotaka-desktop run launch <dir> window`. It passes with 12 checks,
  `loadedLine`, `btcTitle`, `canvas`, `secondInstanceLine`, `secondInstanceExited`, `oneWindow`,
  `maximizedBeforeQuit`, `relaunchLoadedLine`, `relaunchBtcTitle`, `relaunchCanvas`, `relaunchBoundsEqualMoved` and
  `relaunchMaximized`, and saves `unit-01-chart.png` and `unit-01-relaunch.png`.
- **Title bar and view bounds (no lane; a scratch script).** Launch through Playwright exactly as `launch.mjs` does:
  `_electron.launch({ args: ['.', '--user-data-dir=<fresh dir under desktop/.verify-userdata/>'], cwd: 'desktop', env: { ...process.env, OPENMARKET_DESKTOP_URL: '<lane>' } })`,
  on a built `desktop/dist` and a fresh profile only. The bar is the window whose URL starts `data:text/html`: read and click `#back`, `#forward`, `#update`, `#title`, hover then read
  `#tip`. Bounds come from the main process: `app.evaluate(() => { const win = globalThis.openmarketShell.window(); return win.contentView.children.map((v) => v.getBounds()); })`,
  beside `win.getContentSize()`, `win.isFullScreen()`, `win.isMaximized()` and `screen.getDisplayMatching(win.getBounds())`. The bar is the child 36 px tall; compare the page with `viewArea` in
  `desktop/src/main/view-area.ts`. For full screen, call `win.setFullScreen(true)` from `app.evaluate`, poll
  `isFullScreen()` for up to 20 s, then read the bounds; it needs an unlocked console. One true read is not enough on
  a locked one: read `isFullScreen()` again beside the bounds, because it can drop back within 500 ms. Stop on any
  Turnstile screen.
- **The wrong-display case (no lane; a scratch script).** Launch as above on a stub page. In `app.evaluate(({ screen }) => ...)`
  replace `screen.getDisplayMatching` with a function returning a copy of the real display whose `bounds` and `workArea`
  are 1536 by 864, and `screen.getAllDisplays` with one returning that copy and the real display. Call `win.maximize()`
  and read the bounds: the page must fill the real work area. Then return only the small copy from `getAllDisplays`,
  `screen.emit('display-metrics-changed')`, and the page must shrink to 1536 by 828, which proves the fake is read.
- **The held version (no lane; a scratch script).** Launch on production on a fresh profile and wait for a priced title.
  Poll `caches.match(new URL('/chart/held-version', location.origin).href, { cacheName: 'kiyo-held-version' })`. A first load
  saved nothing in 10 s or in 25 s, so click the View menu's `reload` item from the main process and poll again: the copy came on the
  second load. Then click `reload`, `home` and `force-reload` in turn, waiting each time for a new
  `performance.timeOrigin` and a priced title, and read `__kiyoHeldVersion`: `held` true and `state` `ok` for the first
  two, `held` false for the third. For the day limit, put the entry back with its `x-kiyo-live-at` header set 25 hours
  ago and click `reload`: `held` is false. 6 of 6 in 30 s. No `kiyo:exp:load-half` switch is needed since `ea080c5a38`.
  For the offline half see [crash](./crash-recovery-and-reports.md) `crash-offline-worker`.
- **The sent user agent (no lane; a scratch script).** Start an HTTP server on a free agent port that answers `/chart/`
  and records `request.headers['user-agent']`, launch as above with `OPENMARKET_DESKTOP_URL` set to its `/chart/` URL,
  and read the recorded headers. The stub needs no web lane, backend or unlocked console, and takes seconds.
- **Unit level for the bar and the notice.** `control-kiyotaka-desktop cli -- pnpm --filter @openmarket/desktop test`
  (40 files, 485 tests on 2026-12-28, `51adabb614`) covers `titlebar`, `view-area`, `beta-notice`, `navigation` and `user-agent`. That is not a
  live proof.
- **Proof.** The PNG, its JSON report, and the doctor output with its exit code.

## Gotchas

- **A priced title does not prove the frame.** The route drops the boot splash after a double
  `requestAnimationFrame` (`src/main.ts`), and rAF stops while the window is hidden. On the unattended mini the shell
  window goes `document.visibilityState === 'hidden'` 30 to 40 s after launch. A production boot usually finishes before
  that, but not always: on 2026-11-12 `capture --prod` passed on `73,731.9 ▲ BTC-USD` with 15 canvases and its PNG showed
  the splash at 0 percent, while the warmed dev lane's frame showed candles. A dev-lane boot often does not, so on 2026-10-27 both dev-lane captures passed every check, with a priced title and
  15 canvases, while their PNGs showed the splash at 54 and 82 percent. Open the PNG. For a dev-lane frame, run with
  the console session awake and the window unobscured, or take the frame from `--prod`. Since `b81c907799` a few
  routes hold the splash until their page decides to stay (`holdBootLoader` in `src/router/routes.ts`: `/desktop/signin`,
  `/auth/authorize`, `/registry-sso`, `/handoff`, a Pulse address and the Board's post page), so a splash frame there can
  be a page about to leave; the chart route holds nothing, and the `window` lane's first frame on 2026-12-10 drew
  candles (source-read the same night, `a73b7098c5`).
- **A locked screen gives no frame at all.** With the console session locked (`ioreg -n Root -d1 -a | grep -A1
  CGSSessionScreenIsLocked` reads `<true/>`), `capturePage()` rejects with "Current display surface not available for
  capture". `capture.js` has no catch, so the shell logs `desktop: loaded` and then never quits, and `capture` hangs.
  On 2026-10-29 this happened to every capture and to the `window` scenario's relaunch, and on 2026-10-31 to the
  relaunch again: `relaunchCapture` was `{}`, so `relaunchBtcTitle`, `relaunchCanvas` and `relaunchMaximized` went
  red. Read the lock state before a run and skip `capture` when it is locked; the hang is certain. Stop only your own
  shell, with `pkill -TERM -f 'user-data-dir=<checkout>/desktop/.verify-userdata/control/capture-profile'`. Report the
  frame as blocked on the lock. It is not a product regression. Unlocking the screen is the operator's job.
- **Turnstile is a soft gate now.** auth-service hides the widget for clean traffic, so the sign-in capture usually
  shows no widget at all. When a widget does show, only `--prod` proves it: the dev lane's env carries Cloudflare's
  test sitekey, which reads Success! over a red "For testing only" strip. On 2026-11-05 that sitekey put
  `XXXX.DUMMY.TOKEN.XXXX` in the widget's hidden `cf-turnstile-response` with no box drawn, so the dev lane never shows
  the disabled "Email me a code" and its "Complete the security check above to continue." line; that state is
  source-read only (`AuthFormView.vue` `humanCheckPending`).
- A fresh guest chart shows the guest signup prompt ("See what moves price.", Join for free,
  `guest-signup-modal-close-btn`, `GuestSignupPromptDialog.vue`) some seconds after it loads, in Chromium and in the
  shell (the `returns` frame on 2026-11-04). It is not the first-run onboarding, which never starts for a guest. The
  shell frames on 2026-10-27 caught the chart before it appeared.
- No backend means no candles: the env file is missing or the dev backend is down, and the chart reads "Retrying data
  request...". `doctor`'s backend line catches the second; `lane up` refuses the first.
- `capture` settles 60 s after load. A cold lane compiles the module graph on the first page load, so lower
  `CAPTURE_SETTLE_MS` only on a warm lane.
- The first launch's canvas wait is a race since `d80484db20`: a timeout at `launch.mjs:102` on a hidden
  `titan-charts-tools-grid` is the lane, not an empty chart (see the [index](./README.md) Driving conventions). It
  failed `window` on 2026-12-18. Copy `launch.mjs` to the run's scratch folder with that locator changed to
  `canvas:visible` and absolute imports into the checkout's `desktop/`, and run `window` from the copy.
- The `window` scenario's relaunch is a plain launch through `capture.js`. Playwright on a populated profile can stall
  on a paused service worker and time out with an empty URL.
- An unpackaged launch keeps its profile in `OpenMarket Dev`; an installed build uses `OpenMarket`. Every recipe here
  passes `--user-data-dir`, so neither is touched.
