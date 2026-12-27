# Return channel and bridge

The shell owns the `openmarket://` scheme. A packaged build claims it on launch with
`app.setAsDefaultProtocolClient`; a Microsoft Store install (`process.windowsStore`) skips that call and takes the
scheme from its package manifest, which electron-builder's appx target writes from `protocols`
(`desktop/src/main/index.ts`, `desktop/electron-builder.yml`; since `d5f716e49d`, source-read 2026-11-20 on
`cf9dbea566`, never driven). A browser that navigates to `openmarket://return?id=<id>&payload=<base64url>`
hands the result to the running app: macOS through `open-url`, Windows and a cold start through the launch arguments.
The main process tries three parsers in order, sign-in (`openmarket://oauth/callback`), checkout
(`openmarket://checkout`) and return; anything none of them takes is dropped as `desktop: dropped openmarket://<host>`.
A return logs `desktop: return <id>` and reaches the page through `window.openmarketDesktop.onReturn` only while the
window shows a chart page. The bridge's members are `version`, `onReturn`, `updates`, `analytics`, from 0.1.9
`reports` and, since `a2c0975b7b`, `holdsSession` (the page's word to the [leave guard](./leave-guard.md)), plus
`browserSignIn: true` on a build that signs in through the browser (`desktop/contract.json`). Since the same commit a
return record has a second reader on the page: a NinjaTrader link started in the app comes back as
`openmarket://return?id=ninjatrader.<attempt>&payload=<base64url>`, and the page that waits on that attempt redeems it
(see [sign-in](./browser-signin-and-checkout.md) `ninjatrader-link-shell`; the shell's parser and the record's shape
did not change). Last driven 2026-12-28 on product tree `237cbe6499` (`origin/main`, 8 commits after `9ba696da18`; `desktop/` unchanged there and, but for its README, at that night's tip `51adabb614`), against the production chart as a guest (see Driving), on the locked console: 20 of 21 in 59 s with its pack, `bridgeTwoMembers` the one red, `unit-03-return.png` opened. Before that, driven 2026-12-24 on product tree `f8c62fa04d` (`origin/main`, 82 commits after `be62323078`; `desktop/` unchanged), against the production chart as a guest (see Driving), on the locked console: 20 of 21 in 64 s with its pack, `bridgeTwoMembers` the one red, `bridge.keys` the same seven, `unit-03-return.png` opened (the record over candles, behind the guest signup prompt). Before that, driven 2026-12-23 on product tree `be62323078` (`origin/main`, 81 commits after `38b24349f1`; `desktop/` unchanged), against the production chart as a guest instead of a dev lane (see Driving), on the locked console: 20 of 21 in 68 s with its pack, `bridgeTwoMembers` the one red, `bridge.keys` the same seven members, the made-up Solana handoff resolved, the off-chart return held on Google's page and delivered back on the chart, and the cold start consumed; `unit-03-return.png` shows the `onReturn` banner over candles under the guest signup prompt. It was the first run since 2026-11-26: the nights between reported it blocked on the dev lane's backend, which it does not need. Before that, driven 2026-11-26 by the `returns` scenario on tree `1d1a3e1410` (`origin/main`, 76 commits after `ec531568de`; `desktop/`, `src/pages/desktop/`, `src/utility/desktop/` and `desktop/tools/verify/` unchanged), on a dev lane whose v2 streaming host did not resolve (a `BTC-USD` title with no candles): 20 of 21 in 77 s, `bridgeTwoMembers` red, `bridge.keys` the same seven (`analytics`, `browserSignIn`, `holdsSession`, `onReturn`, `reports`, `updates`, `version`). The return frame shows `onReturn` over the chart with "Your network is slow" and the guest signup prompt. Before that, driven 2026-11-25 by the `returns` scenario on tree `ec531568de` (`origin/main`; `desktop/` 0.1.11 and `desktop/tools/verify/` unchanged since `5a11c4970d`), on the dev lane warmed to a priced BTC title, with the console locked: 20 of 21 in 71 s, `bridge.keys` the same seven members, `bridgeTwoMembers` the one red. Before that, driven 2026-11-24 by the `returns` scenario on tree `5a11c4970d` (`origin/main`; `desktop/` 0.1.11), on a testnet dev lane warmed to `61,329.77 ▲ BTC-USD` with 250 bars and the console locked: 20 of 21 in 70 s, `bridge.keys` the same seven members, `bridgeTwoMembers` the one red. Before that, driven 2026-11-21 by the `returns` scenario on tree `92f4a841ef` (`origin/main`; `desktop/`
0.1.11), on a testnet dev lane warmed in Chromium to `58,204.20 ▼ BTC-USD` with 250 bars, with the console session
locked: 20 of 21 in 70 s with its pack, `bridgeTwoMembers` the one red, `bridge.keys` now seven members (`analytics`,
`browserSignIn`, `holdsSession`, `onReturn`, `reports`, `updates`, `version`), and `unit-03-return.png` showing the
`onReturn {"id":"abc",...}` banner over candles under the guest signup prompt. The same night a scratch drive of the
unpackaged shell read six members there (no `browserSignIn`). Not run 2026-11-20 on tree `cf9dbea566`: the dev lane's
backend host did not resolve, `doctor` failed on each of three tries, and the lane was not driven (see the
[index](./README.md)). Before that,
driven 2026-11-19 by the `returns` scenario on tree `70ca7763c6` (`origin/main`; `desktop/` unchanged), on a testnet dev lane warmed in Chromium to `62,536.7 ▼ BTC-USD` with 250 bars, with the console session locked: 20 of 21 in 78 s with its pack, `bridgeTwoMembers` the one red, `bridge.keys` the same six members, and `unit-03-return.png` showing the `onReturn` payload over candles under the guest signup prompt ("See what moves price."). Before that, driven 2026-11-18 by the `returns` scenario on tree `c5bba6b889` (`origin/main`; `desktop/` unchanged), on a dev lane warmed in Chromium to `63,997.11 ▲ BTC-USD` with 250 bars, with the console session locked: 20 of 21 in 71 s with its pack, `bridgeTwoMembers` the one red, `bridge.keys` the six members (`analytics`, `browserSignIn`, `onReturn`, `reports`, `updates`, `version`), and `unit-03-return.png` showing the `onReturn` payload over candles and the guest signup prompt. Before that, driven 2026-11-16 by the `returns` scenario on tree `6bfc742bc8` (`origin/main`; `desktop/` unchanged). The dev lane was
first warmed in Chromium to `65,057.31 ▼ BTC-USD` with 250 bars. Result: 20 of 21 in 72 s with its pack. Only
`bridgeTwoMembers` was red, and `bridge.keys` read the six members. `unit-03-return.png` shows the
`onReturn {"id":"abc",...}` banner over candles under the guest signup prompt. Before that, driven 2026-11-14 by the `returns` scenario on tree `c7d4eccfac` (`origin/main`; `desktop/` unchanged), on a dev lane
warmed in Chromium to `68,845.6 ▼ BTC-USD` with 1 bar (the v2 streaming host did not resolve): 20 of 21 in 84 s with its
pack, only `bridgeTwoMembers` red, `bridge.keys` reading the six members (`analytics`, `browserSignIn`, `onReturn`,
`reports`, `updates`, `version`); `unit-03-return.png` shows the `onReturn {"id":"abc",...}` banner over two bars,
"Loading chart..." and the "Your network is slow" bar. On 2026-11-13 on `963af59de1`, with 0 bars, the same 20 of 21 in
76 s. Before that, driven 2026-11-12 by the `returns` scenario on tree `74ccd3cdcc` (`origin/main`; `desktop/` unchanged since
`c2c02b7b42`), after the dev lane was warmed in Chromium (`73,802.2 ▲ BTC-USD`, 250 bars): 20 of 21 in 111 s with its
pack at a load average of 16, the same split, `bridge.keys` reading the six members; `unit-03-return.png` shows the
`onReturn {"id":"abc",...}` banner over candles and the guest signup prompt. Before that, driven 2026-11-10 by the `returns` scenario on tree `c2c02b7b42` (`origin/main`, desktop 0.1.10; `desktop/src/` last
changed in `ade12fe660`, the view sizing) against the dev lane, warmed in Chromium first (`74,737.0 ▲ BTC - USD` with
250 bars in the engine): 20 of 21 checks in 75 s including the `pnpm package:dev` pack (load average 4 to 5 on 10 cores; 106 s at 15 to 19 on 2026-11-09), the same split as on every run
from 2026-10-27 (69 s on `dced88e06a` on 2026-11-07, with 1 bar). On 2026-11-03 the first
run straight after `lane up` threw in `waitForCandles` (then `launch.mjs:94`, now `:100`; no BTC title in 60 s) before
any check, because the cold vite's first chart load failed its dynamic imports and the router never started (see the [index](./README.md)).
The shell logged `desktop: dropped openmarket://elsewhere`, a `desktop: return <id>` line for `abc`, `second`, the
handoff's uuid, `before-subscribe`, `held` and `cold`, and `desktop: external .../desktop/sign?r=...` (a
`solana-connect` request) for the handoff step. The red one, `bridgeTwoMembers`, still expects `onReturn, version`
while the bridge holds `analytics, browserSignIn, holdsSession, onReturn, reports, updates, version` (`launch.mjs:438`,
`:435` before the leave lane's lines; `bridgeVersion` on the next line read 0.1.11 on 2026-11-21 and passes); that is a stale lane assertion, not a regression. On 2026-11-04 and
2026-11-08 `unit-03-return.png` showed the `onReturn {"id":"abc",...}` banner over the 1h candles, with the guest
signup prompt ("See what moves price.") over the chart. On 2026-11-01, 2026-11-03 and from 2026-11-05 to 2026-11-07 the same frame had no history (two
bars under "Reconnecting..." or, from 2026-11-05, "Your network is slow" and an empty plot under the "Draw by holding"
tip) because the dev lane's
streaming host was unreachable; the scenario's checks need a canvas, not a price, so a green `returns` says nothing about candles, and only
the frame does. Windows registration
and delivery, both the call an installer build makes and the Store package's manifest, are unproven on a real machine. The sign-in and checkout links are covered in
[browser sign-in and checkout](./browser-signin-and-checkout.md).

## Sub-features

- `returns-parse` a malformed or other-host URL is dropped by scheme and host only.
- `returns-deliver` a return reaches the page's subscriber; one sent before any subscriber is queued for the first.
- `returns-held` a return that arrives while the window shows an OAuth page is held until the chart is back.
- `returns-argv` a second instance's argv carries a return, the Windows path.
- `returns-cold` a cold start through `open -a` logs the return before the window exists, then the chart takes it.
- `bridge-shape` `window.openmarketDesktop` has `analytics` (`onEvent`), `holdsSession` (a function taking a boolean;
  since `a2c0975b7b`), `onReturn`, `reports` (`onReport`, `ack`; from 0.1.9), `updates` (`onState`, `check`, `restart`)
  and `version`, and `browserSignIn` on a packaged build (or with `OPENMARKET_DESKTOP_BROWSER_SIGNIN=1`). The preload
  (`desktop/src/preload/index.ts`) carries them over the IPC channels `desktop:return`, `desktop:analytics`,
  `desktop:report`, `desktop:report-ready`, `desktop:report-ack`, `desktop:update-state`, `desktop:check-for-updates`,
  `desktop:restart-to-update` and `desktop:holds-session`; the lanes read the members, never the channels. The
  `returns` summary's `bridge.keys` read all seven on 2026-11-21 (six before `holdsSession`, from 2026-11-06); what
  `reports` carries is proved by the [crash lane](./crash-recovery-and-reports.md), and what `holdsSession` does by the
  [leave lane](./leave-guard.md).

## How to get to it (user POV)

- Choose Sign in your browser in a wallet or sign-in flow, finish in the browser, and accept the browser's "Open
  OpenMarket?" prompt. The app picks up where it left off.
- In a packaged app, press Connect in the NinjaTrader connect dialog, sign in on NinjaTrader's page in the browser, and
  press Open OpenMarket. The dialog in the app finishes the link.

## Driving it with control-kiyotaka-desktop

Preconditions:

- Baseline from the [index](./README.md): `lane up`, `doctor` exit `0`.
- `doctor` lists no OpenMarket bundle outside this checkout's `desktop/dist-app/`. The wrapper refuses otherwise.

- **Run it.** `control-kiyotaka-desktop run launch <dir> returns`. It packs the app with `pnpm package:dev`, launches
  `desktop/dist-app/mac-arm64/OpenMarket.app` on a fresh profile against the lane, and logs
  `desktop: loaded http://127.0.0.1:<port>/chart/`, `desktop: dropped openmarket://elsewhere`, and a
  `desktop: return <id>` line per delivery.
- **With the dev lane's backend down, run it against production.** The scenario needs a chart that boots, not a dev
  server: a packaged dev build takes any `OPENMARKET_DESKTOP_URL`. The wrapper always passes the lane's own URL, so call
  the script. Copy `desktop/tools/verify/launch.mjs` to a scratch file with its imports, `ROOT` and `electron` require
  pointed at the worktree's `desktop/` and `waitForCandles` waiting for `canvas:visible` (see the
  [index](./README.md) canvas-wait note), then from `desktop/` run
  `OPENMARKET_DESKTOP_URL=https://openmarket.xyz/chart/ node <copy> <dir> returns`. It packs the app, so check first that
  `doctor --prod` lists no other copy. It runs as a guest on fresh profiles, records `shell.openExternal` instead of
  opening it, and answers its own handoff request, so nothing is signed. Report it as a scratch copy on production.
- **Pass.** Every check true except `bridgeTwoMembers` until the lane learns the new bridge: `packagedProfileOpenMarket`,
  `packaged`, `packagedDevLaneLoadsOverride`, `bridgeVersion`, `otherHostDropped`, `returnLine`,
  `callbackGotSentRecord`, `unsubscribedGotNothing`, `unknownIdIgnoredByChart`, `oneWindow`, `canvas`,
  `secondInstanceArgvDelivered`, `handoffOpenedSignPage`, `pendingRequestResolved`,
  `sentBeforeSubscribeConsumedByChart`, `offChartHeld`, `heldDeliveredOnChart`, `coldStartReturnBeforeWindow`,
  `coldStartLoaded` and `coldStartConsumedByChart`. Read the summary's `bridge.keys` to judge `bridge-shape` yourself.
  The page console logs `desktop handoff: ignored return <id>` for a return no request waits on.
- **Proof.** The lane's JSON summary, `unit-03-return.png` (the chart after the first delivery), and
  `unit-03-cold-start.log` with `unit-03-cold-start-renderer.log`.

## Gotchas

- **One packaged copy.** With two `xyz.openmarket.desktop` bundles on disk, `open openmarket://...` went to the other
  copy, which launched with no `--user-data-dir`; with the copy moved aside, `open` failed `kLSApplicationNotFoundErr`.
  Playwright launches the executable directly, so a bundle in a new place is not registered until `open` or `lsregister`
  sees it.
- Only a packaged build registers the scheme. A dev launch (`pnpm start`) registers nothing, so an unpackaged shell
  never receives `open openmarket://...`. A Microsoft Store package does not make the call either: its manifest
  declares the scheme, because the package virtualizes the registry key the call writes.
- A packaged app ignores `-r` preloads, so no listener can be injected before load; the lane reads the chart's own
  subscription and the page's console instead.
- The bridge follows the window. While an OAuth page is in the window the preload still runs there, which is why the
  main process holds returns until a chart page is back.
- The `returns` scenario closes the "Draw by holding" tip with a "Got it" button (`launch.mjs:443`) that a computer
  has not shown since 2026-12-17: the tip now closes by its X, `ink-tutorial-close`. The click's failure is swallowed, so
  a returns frame can show the tip over the chart; read the frame for it and close it with `ink-tutorial-close` in a
  scratch drive (source-read 2026-12-20, `05209501ae`; on 2026-12-23 the frame showed the guest signup prompt instead).
- The `returns` scenario has no sign-in, checkout or NinjaTrader-link step; those links have no shell driver in the
  lane.
- `shell-version.util.ts` no longer names a spec that keeps `MIN_DESKTOP_SHELL_VERSION` equal to
  `desktop/contract.json`: `tests/utility/desktop/shell-contract.spec.ts` is gone, and the two are kept equal by hand
  (`a2c0975b7b`). `desktop/tests/main/contract.test.ts` still holds the shell to the file.
