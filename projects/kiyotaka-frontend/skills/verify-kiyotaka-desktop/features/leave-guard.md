# Leave guard

While the chart holds a futures trading session with working orders or open positions, the shell asks before the page
goes. The question is a native dialog: "Leave with a trading session open?", with the detail "This page holds working
orders or open positions. They stay at your broker, but this window stops showing and managing them until you connect
again." and two buttons, Leave and Stay. Stay is the default and Escape. It is asked on a window close, a quit and an
update's restart, at once and without waiting on the page, so a hung chart still closes on Leave. It is also asked on
a reload (Reload, Cmd+R, Return to OpenMarket and the page's own reloads), where it answers the page's own
`beforeunload`. Stay keeps the window and cancels the quit. Leave lets the close, quit, restart or reload go ahead.
Every other close and quit goes at once with no question, as before the guard. The page tells the shell through the
bridge's `holdsSession` member (`a2c0975b7b`, after `cf9dbea566`); the shell forgets it when a new document commits or
the page's process dies. Sources: `desktop/src/main/leave-guard.ts`, `desktop/src/main/index.ts`,
`desktop/src/preload/index.ts`, and on the page `src/store/futures-session.ts` (`tellShellHolding`, `holdsRows`); the
contract is `docs/features/desktop/desktop-shell.md#leaving-a-page-that-asks-to-stay`. Last driven 2026-12-28 on product tree `237cbe6499` (`origin/main`, 8 commits after `9ba696da18`; `desktop/` unchanged there and, but for its README, at that night's tip `51adabb614`), on a stub chart on the locked console: 19 of 19 in 10 s with its build, `plainCloseMs` 23, `hungCloseMs` 6, with no `Object has been destroyed` for the fourth night. Before that, driven 2026-12-24 on product tree `f8c62fa04d` (`origin/main`, 82 commits after `be62323078`; `desktop/` unchanged), on a stub chart on the locked console: 17 of 19 in 11 s with its build while three other lanes started beside it (`noErrorBeforeLeaveQuit` and `noMainProcessError` red on the `Object has been destroyed` race, see Gotchas), then 19 of 19 in 6 s twice, `plainCloseMs` 17 both times. Before that, driven 2026-12-23 on product tree `be62323078` (`origin/main`, 81 commits after `38b24349f1`; `desktop/` unchanged), on a stub chart on the locked console: 19 of 19 in 10 s with its build, `plainCloseMs` 24, `hungCloseMs` 6. Before that, driven 2026-12-22 on product tree `38b24349f1` (`origin/main`, 43 commits after `bf2f6b1f7b`; `desktop/` changed only in the view sizing, `2a1a975aaa`, and `parity.mjs`), on a stub chart on the locked console: 19 of 19 in 18 s with its build, `plainCloseMs` 48, `hungCloseMs` 83. Before that, driven 2026-12-21 on product tree `bf2f6b1f7b` (`origin/main`, 29 commits after `05209501ae`; `desktop/` and `desktop/tools/verify/` unchanged), on a stub chart on the locked console: 19 of 19 in 23 s on its own with its build, `plainCloseMs` 297, `hungCloseMs` 24. Before that, driven 2026-12-20 on product tree `05209501ae` (`origin/main`, 20 commits after `1933c0df9f`; `desktop/` and `desktop/tools/verify/` unchanged), on a stub chart on the locked console: 19 of 19 in 15 s on its own with its build, `plainCloseMs` 72, `hungCloseMs` 37. Before that, driven 2026-12-19 on product tree `1933c0df9f` (`origin/main`, 111 commits after `e807755591`; `desktop/` and `desktop/tools/verify/` unchanged), on a stub chart on the locked console: 19 of 19 in 10 s on its own with its build, `plainCloseMs` 43, `hungCloseMs` 14. Before that, driven 2026-12-18 on product tree `e807755591` (`origin/main`, 72 commits after `a3d2fa60f4`; `desktop/` and `desktop/tools/verify/` unchanged), on a stub chart on the locked console: 19 of 19 in 6 s on its own with its build, `plainCloseMs` 20, `hungCloseMs` 6. Before that, driven 2026-12-17 on product tree `a3d2fa60f4` (`origin/main`, 133 commits after `435636987f`; `desktop/` and `desktop/tools/verify/` unchanged), on a stub chart on the locked console: 19 of 19 in 7 s on its own with its build, `plainCloseMs` 21, `hungCloseMs` 11. Before that, driven 2026-12-16 on product tree `435636987f` (`origin/main`, 67 commits after `5bb4b10984`; `desktop/` and `desktop/tools/verify/` unchanged), on a stub chart on the locked console: 19 of 19 in 6 s on its own with its build, `plainCloseMs` 23, `hungCloseMs` 9. Before that, driven 2026-12-15 on product tree `5bb4b10984` (`origin/main`, 39 commits after `d6a48d4bcd`; `desktop/` and `desktop/tools/verify/` unchanged), on a stub chart on the locked console: 19 of 19 in 17 s on its own with its build, `plainCloseMs` 220, `hungCloseMs` 30. Before that, driven 2026-12-14 on product tree `d6a48d4bcd` (`origin/main`, 33 commits after `597a708095`; `desktop/` and `desktop/tools/verify/` unchanged), on a stub chart on the locked console: 19 of 19, second in a call after `window` (113 s for the call with its build), `plainCloseMs` 12, `hungCloseMs` 10. Before that, driven 2026-12-13 on product tree `597a708095` (`origin/main`, 34 commits after `18619218fb`; `desktop/` and `desktop/tools/verify/` unchanged), on a stub chart on the locked console: 19 of 19 in 9 s, third in a sequence after `window` and `links`. Before that, driven 2026-12-12 on product tree `18619218fb` (`origin/main`, 77 commits after `61e5181b22`; `desktop/` and `desktop/tools/verify/` unchanged), on a stub chart on the locked console: 17 of 19 in 467 s third in a sequence after `window` and `links`, with `noErrorBeforeLeaveQuit` and `noMainProcessError` red on the `Object has been destroyed` race (see Gotchas), then 19 of 19 in 7 s on its own. Before that, driven 2026-12-11 on product tree `61e5181b22` (`origin/main`, 143 commits after `a73b7098c5`; `desktop/` and `desktop/tools/verify/` unchanged), on a stub chart on the locked console: 19 of 19 in 6 s on its one run, third in a sequence after `window` and `links`. Before that, driven 2026-12-10 on product tree `a73b7098c5` (`origin/main`, 160 commits after `e86b5bebe9`; `desktop/` and `desktop/tools/verify/` unchanged), on a stub chart on the locked console: 19 of 19 in 6 s on its one run, third in a sequence after `window` and `links`. Before that, driven 2026-12-09 on product tree `e86b5bebe9` (`origin/main`, 77 commits after `5affe8a380`; `desktop/` unchanged, and `08e7a85203`'s accounts-menu change to `src/store/futures-session.ts` adds or removes no line naming `tellShellHolding` or `holdsRows`), on a stub chart on the locked console: 19 of 19 in 6 s on its one run, third in a sequence after `window` and `links`, with no `Object has been destroyed` line. Before that, driven 2026-12-08 on product tree `5affe8a380` (`origin/main`, 69 commits after `a9e024b20f`; `desktop/` unchanged, and `2f4dfbed33`'s exit-guard change to `src/store/futures-session.ts` adds or removes no line naming `tellShellHolding`), on a stub chart on the locked console: 19 of 19 in 6 s on its one run, third in a sequence after `window` and `links`. Before that, driven 2026-12-07 on product tree `a9e024b20f` (`origin/main`, 42 commits after `f3e42e8cc2`; `desktop/` unchanged, and the range adds or removes no line naming `tellShellHolding`), on a stub chart on the locked console: 19 of 19 in 6 s on its one run, third in a sequence after `window` and `links`. Before that, driven 2026-12-06 on product tree `f3e42e8cc2` (`origin/main`, 475 commits after `5e29a3a700`; `desktop/` unchanged, and the range adds or removes no line naming `tellShellHolding`), on a stub chart on the locked console: 19 of 19 in 7 s on its one run, third in a sequence after `window` and `links`, with no `Object has been destroyed` line. Before that, driven 2026-12-05 on product tree `5e29a3a700` (`origin/main`, 48 commits after `395a5ed78f`; `desktop/` unchanged, and `e7cbdd44b1`'s Rithmic change to `src/store/futures-session.ts` leaves `tellShellHolding` alone), on a stub chart on the locked console: 19 of 19 in 6 s on its one run, fourth in a sequence after `window`, `links` and `crash`, with no `Object has been destroyed` line. Before that, driven 2026-12-04 on product tree `395a5ed78f` (`origin/main`, 41 commits after `9bee4fa4a1`; `desktop/` unchanged), on a stub chart on the locked console: 19 of 19 in 7 s on its one run, third in a sequence after `window` and `links`, with no `Object has been destroyed` line. Before that, driven 2026-12-03 on product tree `9bee4fa4a1` (`origin/main`, 53 commits after `2c7f921bfc`; `desktop/` unchanged, and the exit-guard and partial-close work in `src/store/futures-session.ts` leaves `tellShellHolding` alone), on a stub chart on the locked console: 19 of 19 in 7 s on its one run, fourth in a sequence after `window`, `links` and a failed start of the links mirror, with no `Object has been destroyed` line. Before that, driven 2026-12-02 on product tree `2c7f921bfc` (`origin/main`, 96 commits after `f4e35b1c7b`; `desktop/` unchanged, and the exit and breakeven work in `src/store/futures-session.ts` leaves `tellShellHolding` alone), on a stub chart on the locked console: 19 of 19 on its one run, fourth in a sequence after `window`, `links` and the links mirror (9 s with its build), with no `Object has been destroyed` line. Before that, driven 2026-12-01 on product tree `f4e35b1c7b` (`origin/main`, 36 commits after `76acdfb963`; `desktop/` unchanged), on a stub chart on the locked console: 19 of 19 in 6 s on the first run, fourth in a sequence after `window`, `links` and the links mirror, and 19 of 19 on two runs on its own after `notify` and `update`; none logged `Object has been destroyed`. Before that, driven 2026-11-30 on product tree `76acdfb963` (`origin/main`, 41 commits after `ae816e402e`; `desktop/` unchanged since `a2c0975b7b`), on a stub chart on the locked console: the first run, third in a sequence after `window` and `links`, was 17 of 19 in 6 s (`noErrorBeforeLeaveQuit` and `noMainProcessError` red, see Gotchas); two runs on their own straight after were 19 of 19 in 8 s and 7 s. Before that, driven 2026-11-27 on product tree `78e0c2f534` (`origin/main`, 81 commits after `1d1a3e1410`; `desktop/`, `desktop/tools/verify/` and the shell's own code unchanged; `src/pages/desktop/return.page.vue` and `src/utility/desktop/` changed only for cTrader's return, `c588843264`): `leave` 19 of 19 in 6 s on a stub chart, on the locked console; `src/store/futures-session.ts` changed (`e554e437d8` keeps the Rithmic login in a reopened tab) without touching `tellShellHolding` or `holdsRows`. Before that, driven 2026-11-26 on product tree `1d1a3e1410` (`origin/main`, 76 commits after `ec531568de`; `desktop/`, `src/pages/desktop/`, `src/utility/desktop/` and `desktop/tools/verify/` unchanged): `leave` 19 of 19 in 11 s on a stub chart, on the locked console. `c63633a376` makes a dropped Rithmic session log in again from the login the tab keeps, and leaves `tellShellHolding` alone (source-read; whether the flag goes false between the drop and the reopen is unproven). Before that, driven 2026-11-25 on product tree `ec531568de` (`origin/main`; `desktop/` 0.1.11 and `desktop/tools/verify/` unchanged since `5a11c4970d`): `leave` 19 of 19 in 7 s on a stub chart, on the locked console; the scratch drive over the real chart was not repeated. Before that, driven 2026-11-24 on product tree `5a11c4970d` (`origin/main`; `desktop/` 0.1.11; `leave.mjs` and `leave-guard.ts` unchanged): `leave` 19 of 19 in 9 s on a stub chart, on the locked console; the scratch drive over the real chart was not repeated. First driven 2026-11-21 on
product tree `92f4a841ef` (`origin/main`; `desktop/` 0.1.11), with the console session locked at a load average of 5
to 14 on 10 cores: the `leave` scenario, run on its own, passed 19 of 19 in 10 s on its first run, on a stub chart.
The same night a scratch drive of the unpackaged shell on the dev lane's real chart (`58,238.74 ▼ BTC-USD`) passed 11
of 11 in 16 s: the page's `holdsSession(true)` made a close and a quit each ask once, with the words above, and Stay
kept the window and the app; a reload with the page's `beforeunload` set asked once and Stay kept the document;
`holdsSession(false)` let the next close go with no question. Not driven: a real futures session turning the flag on
(it needs a signed-in account with a connected broker and a working order or position), a real staged update's restart
(it needs a Developer ID build), the dialog as a person sees it (both drives answer it from the main process, so no
frame shows it), Windows and Linux.

## Sub-features

- `leave-plain-close` a page that told the shell nothing closes at once with no question, even with its own
  `beforeunload` set; on macOS the dock's activate opens a new window (`plainCloseForgotten`, `plainCloseNoError`,
  `plainCloseNotAsked`, `reopenedFromDock`).
- `leave-stay-close` a close while the page holds a session asks once, and Stay keeps the window
  (`stayCloseAskedOnce`, `stayCloseKept`).
- `leave-stay-quit` a quit asks once, Stay keeps the app running and ends the quit, so a page that dies afterwards
  still reloads (`stayQuitAskedOnce`, `stayQuitKeptRunning`, `crashAfterStayQuitReloads`).
- `leave-forget` a reloaded or crashed page holds nothing until it says so again (`reloadedPageForgetsSession`,
  `reloadedPageNotAsked`).
- `leave-hung-page` a page that holds a session and then stops answering is still asked at once, and Leave closes it
  (`hungCloseAskedOnce`, `hungCloseGone`, 28 ms on 2026-11-21).
- `leave-update-restart` every Restart to Update door (the menu item, the title-bar button, the page's update toast and
  the restart dialog's Restart Now) asks first; on Leave the window close the install brings within ten seconds asks no
  second time (`restartAskedOnce`, `restartWindowGone`). The lane calls the shell's `restartToUpdate` hook; it clicks
  none of the four doors and stages no update.
- `leave-quit` a quit answered Leave exits with no main-process error (`noErrorBeforeLeaveQuit`, `leaveQuitExited`,
  `noMainProcessError`).
- `leave-reload` a reload the page asks to keep shows the same question; Stay keeps the document. No lane check; the
  scratch drive below reads it.
- `leave-page-flag` the chart calls `holdsSession(true)` while any broker's session is connected, or reconnecting, with
  a working order or a position whose net quantity is not zero, and `holdsSession(false)` when none is
  (`src/store/futures-session.ts`). The page keeps one flag for all its sessions (`sessionsHolding`), and a session
  that another visible window of the same browser also holds does not count (`sessionHeldElsewhere`), since it
  outlives this page (source-read 2026-12-09 on `e86b5bebe9`). The shell takes the word only from the window's own
  page, from the main frame of a chart page, and only as a boolean. Live verification pending.

## How to get to it (user POV)

- In the app, connect a futures broker, leave a working order or an open position, then close the window, quit, press
  Cmd+R, or choose Restart to Update. The app asks "Leave with a trading session open?". Stay keeps everything as it
  was.
- With no working order and no position, the same actions go at once.

## Driving it with control-kiyotaka-desktop

Preconditions:

- `doctor --prod` exit `0` (the lane needs the checkout, the Electron binary and Playwright; it loads neither the dev
  lane nor production).
- Nothing else: no pack, no fixed port (the stub chart listens on an ephemeral `127.0.0.1` port), no unlocked console.

- **Run it.** `control-kiyotaka-desktop run launch <dir> leave`. It builds the shell, launches it unpackaged on a fresh
  profile (`desktop/.verify-userdata/leave`) against a stub page titled "Stub chart", swaps
  `dialog.showMessageBoxSync` from the main process to count the questions and answer them, and logs
  `desktop: loaded http://127.0.0.1:<port>/chart/` once per window.
- **Pass.** The JSON summary's `leave.checks` are all true and `pass` is true: 19 checks on macOS (`reopenedFromDock`
  is macOS only). A step that cannot run adds `ranToTheEnd: false` and `stoppedAt`. Run it under a watchdog of about
  300 s, as for `crash`.
- **Over the real chart.** The lane's page is a stub, so it does not show that the real chart page's word is taken. A
  scratch script outside the repo can: launch the unpackaged shell with Playwright's `_electron` on a fresh profile
  under `desktop/.verify-userdata/`, with `-r tools/verify/quiet-mac.cjs` and `OPENMARKET_DESKTOP_URL` set to the
  lane's `/chart/`; take the site page through `tools/verify/shell-page.mjs`; wait for a BTC title; swap
  `dialog.showMessageBoxSync` as the lane does, keeping the options it was called with; then run
  `globalThis.openmarketShell.page().executeJavaScript('window.openmarketDesktop.holdsSession(true)', true)` and close
  the window with `globalThis.openmarketShell.window().close()`. Read one question with the words above and an open
  window. For the reload, set `window.onbeforeunload` in the same `executeJavaScript` call (its second argument is the
  user gesture Chromium wants) and call `globalThis.openmarketShell.page().reload()`. Then send
  `holdsSession(false)`, clear the handler and close again: no question, and the window goes. Report it as a scratch
  drive beside the lane, never as the lane.
- **Unit level.** `control-kiyotaka-desktop cli -- pnpm --filter @openmarket/desktop test` runs
  `tests/main/leave-guard.test.ts` on fakes, and `tests/preload/index.test.ts` and `tests/main/contract.test.ts` hold
  the bridge member. Not a live proof.
- **Proof.** The lane's JSON summary with its check names and `desktop: loaded` lines. The lane writes no PNG.

## Gotchas

- Nothing draws the dialog in either drive: the main process answers it. A frame of the question needs a person at an
  unlocked console.
- A guest chart never sets the flag. `holdsSession(true)` typed from the page is what the drives use; it proves the
  shell's half, not the futures session's.
- `holdsSession` is absent in a shell from before the guard, so the page calls it as
  `window.openmarketDesktop?.holdsSession?.()`. The bridge now has seven members on a packaged build; see
  [returns](./return-channel-and-bridge.md) `bridge-shape`.
- A Stay on a close also clears the shell's `quitting` mark. Without that, a quit the user cancelled would leave crash
  recovery off for the rest of the launch; `crashAfterStayQuitReloads` is the check for it.
- The four Restart to Update doors have no driver of their own; see [updates](./updates-and-release.md)
  `update-titlebar` and `update-prompt`.
- **Intermittent main-process error after an update's restart (product gap, first seen 2026-11-30 on `76acdfb963`).**
  In one of three runs, between step 5 (`restartToUpdate()`, then the window's close) and step 6, the `did-navigate`
  handler in `desktop/src/main/index.ts` (`if (opened.window.isFocused()) contents.focus();`, about line
  691, `dist/main/index.js:471`) threw `TypeError: Object has been destroyed` as an uncaught main-process error. The
  lane records it in `beforeLeaveQuit.errors`, so `noErrorBeforeLeaveQuit` and `noMainProcessError` go red while the
  other 17 checks pass. The `sampleBackground` call in the same file already checks `isDestroyed()` first; this one
  does not. Re-run `leave` on its own before calling it a regression: a green re-run means the race lost, and the
  product gap stays open until the handler checks the window. On 2026-12-01 on `f4e35b1c7b`, with the handler
  unchanged, it did not show in three runs, on 2026-12-02 on `2c7f921bfc` not in one, on 2026-12-03 on `9bee4fa4a1` not in one, on 2026-12-04 on `395a5ed78f` not in one, on 2026-12-05 on `5e29a3a700` not in one, on 2026-12-06 on `f3e42e8cc2` not in one, and on 2026-12-07 on `a9e024b20f` not in one. It did not recur on 2026-12-13 on `597a708095` (third in a sequence, 9 s) or on 2026-12-14 on `d6a48d4bcd` (second in a call after `window`) or on 2026-12-15 on `5bb4b10984` or 2026-12-16 on `435636987f` (each on its own). It came back on 2026-12-12 on `18619218fb`, with the handler unchanged, third in a sequence on a slow night (467 s against 6 s; the lane log shows `desktop: page process gone, killed 2, reload` before the leave-quit step): the same `dist/main/index.js:471` line in `beforeLeaveQuit.errors`. The scenario on its own straight after passed 19 of 19 in 7 s. The third sighting was 2026-12-24 on `f8c62fa04d`, first in its track at a load average of about 14 (`dist/main/index.js:472` in that build, the same `contents.focus()` line); two runs straight after passed 19 of 19.
