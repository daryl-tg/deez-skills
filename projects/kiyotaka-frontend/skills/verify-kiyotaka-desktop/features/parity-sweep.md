# Parity sweep

The sweep replays the `verify-kiyotaka` recipes in the packaged dev build and in Playwright's headless Chromium on one
dev lane, captures both hosts together at 1440 by 900, and diffs each pair with masks over live data. A pair fails when
more than 0.5 percent of its unmasked pixels differ, when its masks cover more than a quarter of the frame, or when its
plot region is blank in either capture; a step also fails when the hosts disagree on its state. It has a guest phase (25
steps plus the `login-wall` pair; 26 before `8393f7bc43` removed `pulse-page` with the Pulse page, 2026-12-20, so the
counts in the runs below include it) and a signed-in phase (72 `si-*` steps plus `si-oauth-<provider>`; `ad67d47c62`,
on 2026-11-02's tree, retired `si-panel-trades-liquidations` and renamed the `panel-tape` inventory row "Tape /
Footprint panel", since one tape now serves every market, and left the guest steps alone) that signs in as the
operator's real account on the deployed chart. Last driven 2026-12-28 on product tree `237cbe6499` (`origin/main`, 8 commits after `9ba696da18`; `desktop/` unchanged there and, but for its README, at that night's tip `51adabb614`), guest
steps named, on the same lane and lock as the three nights before: 14 green, 6 blocked at sign-in and 5 findings, shell and
Chromium alike. Four findings are the same as on 2026-12-25 below: `ind-search`, `sym-switch`, `hl-enable` and `cex-connect`. The
fifth, `ind-dialog`, was 0.52 percent apart, over the 0.5 line, and moves across it from night to night (0.55 on 2026-12-25, 0.01 on
2026-12-27): both hosts show the same words and pictures, and only the smoothing of the scaled preview pictures differs, so read it as no difference once you
have opened the pair. The first group's first shell launch, in a fresh clone of `desktop/`, timed out on `desktop: loaded` for the second night running
(load 12 to 17) and ran on the second try. On 2026-12-26 (`66d0505d53`: 14 green, 6 blocked, 5 findings) four packaged
groups at once (load 21 to 24 on 10 cores) turned `boot-candles`, `sym-scope` and `tb-layout-peek` red, and all three were green
at a load of about 10, so run two groups at a time and repeat a red step before reading it.
Before that, driven 2026-12-25 on product tree `27d9246f9e` (`origin/main`, 67 commits after `f8c62fa04d`; `desktop/` unchanged), guest
steps named, on a dev lane with 250 bars and its REST backend unresolved, console locked, as four separate runs of one
group each (see Driving) of 81 to 171 s: 14 green, 6 blocked at sign-in, 5 findings, the first greens since 2026-11-08. Shell and Chromium agree on every step that
completed. The Lite charts notice no longer moves the pairs (`boot-candles` 0.12 percent apart, `ind-catalog` 0.09, the
symbol steps 0.02). The findings, all in both hosts: `ind-dialog` 0.55 percent, just over the 0.5 line, inside the
catalog's preview pictures; `ind-search` the one Escape that leaves the dialog open; `sym-switch` a dead selector (see
Gotchas); `hl-enable` and `cex-connect` doors a guest does not have (see Gotchas). Not run 2026-11-26 on tree `1d1a3e1410` (`parity.mjs` unchanged; no selector the lanes read went dead since `ec531568de`): `nc -z tsdb-gateway.int.ore.kiyotaka.ai 443` failed with `getaddrinfo` before the first drive and after the last, and Chromium on the dev lane held 0 bars under a `BTC-USD` title with "Still reconnecting" after two minutes. `38f7e54b74` now glides the price fit when a late on-chart line lands, which may move the `boot-candles` and `ind-add` pair diffs (source-read). Last driven 2026-11-25 on tree `ec531568de` (`origin/main`; `parity.mjs` unchanged), guest steps named, on the dev lane (a priced BTC title, the shell's `boot-candles` frame a candle chart) with `nc -z` to the v2 host before and after, with the console session locked, in 9 min 42 s: 0 green, 6 blocked, 21 findings, the same split again (`ind-catalog` `all` 181 and `oscillators` 26 in each host, its pair 2.51 percent apart; `hl-enable` the 15 s click with a failed restore; `login-wall` no capture on the lock). Before that, driven 2026-11-24 on tree `5a11c4970d` (`origin/main`; `parity.mjs` unchanged), guest steps named, on a testnet lane with 250 bars and `nc -z` to the v2 host before and after, with the console session locked, in 9 min 43 s: 0 green, 6 blocked, 21 findings, the same split as 2026-11-21 (`ind-catalog` `all` 181 in each host, its pair 2.47 percent apart; `hl-enable` the 15 s click; `login-wall` no capture on the lock). Before that, driven 2026-11-21 on tree `92f4a841ef` (`origin/main`; `parity.mjs` unchanged, and no selector the lanes read went missing since `cf9dbea566`), guest steps named, on a testnet lane with 250 bars in Chromium and `nc -z` to the v2 host before and after, with the console session locked, at a load average of about 5, in 9 min 42 s with its pack: 0 green, 6 blocked and 21 findings, as on 2026-11-09 to 2026-11-19. `ind-search`'s restore timed out waiting for `indicator-panel-v2` to close in both hosts and every chart step from `sym-dialog` on timed out behind it; the completed pairs differed by 1.9 to 3.0 percent (`boot-candles` 2.46, `ind-catalog` 2.52, `ind-dialog` 3.01) with Chromium's Lite charts toast; `ind-catalog`'s hosts agreed (`all` 181, 26 oscillators); `login-wall`'s shell half wrote no capture on the locked console. The web changes read before the sweep moved no status: `234465b4e9` draws every dialog whole in its first frame, and `fa03fc2b92`, `09c2e1ef47` and `8df3506836` let Escape close the top bar's menus and the indicator menu, but `SearchField`'s first Escape still only clears its words, so the cascade is the same. For the signed-in phase, which no unattended run drives: `3686b10ead` adds a Black Friday card over the chart for a signed-in viewer behind its flag (`black-friday-close-btn`, `black-friday-not-now-btn`), which no `si-*` step closes, and `7e88ad6552` moves the plans page to `/plans` while `si-console-plans` still opens `console/plans` (source-read). Not run 2026-11-20 on tree `cf9dbea566` (`parity.mjs` unchanged; of the 188 literal testids and stems the five lane scripts read, none present at `70ca7763c6` is gone at the tip): the dev lane's backend host did not resolve, so `doctor` failed and the lane was not driven, although `nc -z` to the v2 host succeeded. Source-read for the next sweep: `9a0ab7a3cf` binds `;` to a tool search panel, `7fb07230c6` and `1df95642d2` open the main dialogs (Indicators and symbol among them) in one frame, `28f0ccf993` draws super search whole on its first frame, and `e19acd9a19` shows five legend row buttons while the pointer is in the pane, so the `ind-add` and `ind-legend` pairs may move in pixels; none puts a new overlay over a guest chart, and `GuestSignupPromptDialog.vue`, the Lite charts hint and `guest-default-flags.constants.ts` did not change. Last driven 2026-11-19 on tree `70ca7763c6` (`origin/main`; `parity.mjs` unchanged, and no selector the lanes read went missing since `c5bba6b889`), guest steps named, on a testnet lane with 250 bars in both hosts and `nc -z` to the v2 host before and after, with the console session locked, at a load average of about 4.5, in 9 min 44 s with its pack: 0 green, 6 blocked and 21 findings, as on 2026-11-09 to 2026-11-18. `ind-search`'s restore timed out waiting for `indicator-panel-v2` to close in both hosts and every chart step from `sym-dialog` on timed out behind it; the completed pairs differed by 1.8 to 2.9 percent (`boot-candles` 2.46, `ind-catalog` 2.50) with Chromium's Lite charts toast; `ind-catalog`'s hosts agreed again (`all` 181, 26 oscillators); `login-wall`'s shell half wrote no capture on the locked console. Before that, driven 2026-11-18 on tree `c5bba6b889` (`origin/main`; `parity.mjs` unchanged, and no selector it reads went missing since `eb485636f1`), guest steps named, on a lane with 250 bars and `nc -z` to the v2 host before the first drive, with the console session locked, at a load average of 4 to 6, in 9 min 45 s with its pack: 0 green, 6 blocked and 21 findings, as on 2026-11-09 to 2026-11-16. `ind-search`'s restore again timed out waiting for `indicator-panel-v2` to close and every chart step from `sym-dialog` on timed out behind it; the completed pairs differed by about 2.5 percent (`ind-catalog` 2.52) with Chromium's Lite charts toast in its frames. One result moved: `ind-catalog`'s hosts now agree, `all` 181 and 26 oscillators in each (181 against 179 on 2026-11-16). `login-wall`'s shell half wrote no capture on the locked console. Before that, driven 2026-11-16 on tree `6bfc742bc8` (`origin/main`; `parity.mjs` unchanged, and no selector it reads went missing since `c7d4eccfac`). The guest steps were named, on a lane with candles: 250 bars, and `nc -z` to the v2 host succeeded before the first drive and after the last. It ran at a load average of 3 to 12 in 13 min 47 s with its pack, and the result was 0 green, 6 blocked and 21 findings, as on 2026-11-12. The Escape cascade and the Lite charts toast still explain most of it. `ind-search` listed RSI in both hosts, but its restore timed out waiting for `indicator-panel-v2` to close, and every chart step from `sym-dialog` on timed out behind it. The completed pairs differed by 1.8 to 2.9 percent (`boot-candles` 2.46), and `parity-mac-boot-candles-diff.png` puts the difference on the toast and the legend bolt. Two results differed from 2026-11-12. `ind-catalog` passed `officialListed` and `kindNarrows` again in both hosts, but the hosts disagreed on `all`: 181 in the shell and 179 in Chromium, with 26 oscillators in each. The Official shelf's count arrived this time; the two-row difference is not isolated. `login-wall`'s shell half wrote no capture (`captured` and `loadedLane` false). The console locked itself during the sweep, and the gaps lane read it locked minutes later, so the shell half probably ran locked. Before that, on 2026-11-14 on tree `c7d4eccfac` and 2026-11-13 on `963af59de1` (`origin/main`; `parity.mjs` unchanged) it was not run: `nc -z tsdb-gateway.int.ore.kiyotaka.ai 443` did not resolve before the first drive or after the last, and the engine on the dev lane held 1 bar under `68,845.6 ▼ BTC-USD` and the "Still reconnecting" bar (0 bars under `BTC-USD` on 2026-11-13). Last driven 2026-11-12 on tree `74ccd3cdcc` (`origin/main`;
`parity.mjs` unchanged, and no testid it reads went dead since `c2c02b7b42`), guest steps named, with the console session
unlocked, at a load average of 4 to 15, on a lane with candles (250 bars, `nc -z` to the v2 host before and after), in
8 min 33 s with its pack: the same 0 green, 6 blocked and 21 findings, from the same Escape cascade from `ind-search` on
and the Lite charts toast (completed pairs 1.75 to 2.71 percent apart; `boot-candles` 2.45). Two things changed.
`ind-catalog` now fails `officialListed` and `kindNarrows` in both hosts: `all` read 0 where it read 181 on 2026-11-10,
while the narrowed Official list still counted 26 oscillators; `parity-mac-ind-dialog-*.png` shows the Official shelf
still drawing its skeleton cards, so the step read `indicator-store-see-all-official-btn` before the shelf's count
arrived. That is both hosts, so it is the web tree or the step's timing, not the shell; the cause is not isolated
(`49d3816c92`, which cuts repeat registry and panel requests, is the candidate in the range). And `login-wall` wrote its
shell capture on the unlocked console (`captured` and `loadedLane` true, `73,635.4 ▲ BTC-USD`), so its pair ran
(2.71 percent, the toast again). The browser host was Playwright's `chromium_headless_shell-1234`, which a
`playwright install` from `desktop/` (Playwright 1.64) had removed from the shared cache as unregistered; a sweep needs
that build present. Before that, driven 2026-11-10 on tree `c2c02b7b42` (`origin/main`, `parity.mjs`
unchanged since `30481b57f8`), guest steps named, with the console session locked, at a load average of 4 to 7, on a lane with
candles (250 bars, `nc -z` to the v2 host before), in 9 min 48 s with its pack: the same 0 green, 6 blocked and 21 findings as on
2026-11-09, from the same two causes below. `ind-search` again failed its restore ("timed out waiting for indicator-panel-v2
to close") in both hosts and every chart step from `sym-dialog` on timed out behind it; the completed pairs differed by
1.8 to 2.9 percent (`boot-candles` 2.449, `ind-dialog` 2.887), and `parity-mac-boot-candles-browser.png` again shows the
Lite charts toast, now with its caption "Smoother panning on this computer, same charts.", and the legend bolt.
`46208d6a31`'s Favorites tab in the Indicators dialog moved no testid the sweep reads, and `21126deb8b` removed only the
"Panning choppy?" ask, not the weak-class toast. Before that, on 2026-11-09 on tree `27fb2d4621`, guest steps named, with the console session locked, at a load average of 15 to 19, on a lane with candles (250 bars), in 10 min 21 s with its pack: 0 green, 6 blocked and 21
findings, against 10, 6 and 11 on 2026-11-08, and it is the web tree, not the shell. Two causes are read from the run. First, `ee1fae1b4d` (one search field across the app, after `537639ebca`): the first Escape in the Indicators
search box only clears its words (`src/components/common/SearchField.vue:186` on `597a708095`; `:183` when `ee1fae1b4d` landed it), so `ind-search`'s one `pressEscape` (`parity.mjs:605`) leaves the dialog open in both hosts (restore failed, "timed out waiting for indicator-panel-v2 to close"), and every later
chart step times out behind it, from `sym-dialog` on. Second, `b62ef4c998`'s Lite charts default: Playwright's headless Chromium took Lite charts on (its frames show it; the class was not read, and a software GPU fits `classReason`) and shows the staying toast "Lite charts is on." with Keep and Turn off (`src/utility/chart/lite/lite-hint.ts` `autoOnForWeakClass`, `timeout: 0`), plus a bolt in the legend, and the shell does neither on this machine, so every completed pair differs by about 2.4 to 2.9 percent (the toast's area), against 0.02 to 0.46 percent before. In `parity-mac-boot-candles-browser.png` the toast is visible and in the shell frame it is not. A scratch drive in the real shell the same night confirmed the Escape rule: after typing RSI, the first Escape left the dialog open with the words gone, and the second closed it. `sym-switch` timed out behind the open dialog, so the "Draw by holding" tip's own cascade could not show. `login-wall`'s shell half again wrote no capture (locked console). Before that, on 2026-11-08 on tree `537639ebca`, guest steps named, with the console session locked, at a load average of 4 to 6, on a
lane with candles (250 bars) after three blocked nights, in 8 min 31 s with its pack: the same 10 green, 6 blocked and
11 findings as on 2026-11-04, `ind-dialog` again just under the line (0.46 percent, 5,316 of 1,149,194), and
`sym-switch` failing `closed` in both hosts on `DERIBIT.F ETH_USDC-PERPETUAL` (0.07 percent apart). Its pair shows the
cause of the cascade in both hosts: the symbol dialog closed, and the "Draw by holding" tip (`InkTutorialDialog.vue`,
`ink-tutorial-close`) stood open over the ETH chart, so every later click and hover timed out. Before that, on
2026-11-04 on tree `8436920004`, guest steps named, with the console session locked and the machine at a load average of
3 to 7, on a lane with candles (250 bars in Chromium's engine before the sweep), in 8 min 36 s with its pack (Electron
44.9.3, Chromium 152 in the shell; the sweep dismissed `guest-signup-modal-close-btn` in both hosts). 10 green
(`boot-candles`, `ind-dialog`, `ind-catalog`, `ind-search`, `ind-add`, `sym-dialog`, `sym-results`, `sym-scope`,
`ks-super-search`, `ks-open`), 6 blocked at sign-in (`ind-legend`, `tb-layout-apply`, `ks-run`, `hl-order`,
`cex-order`, `oneclick-link`), 11 findings. `ind-dialog` turned green with every check true in both hosts
(`searchBox`, `dialogStyleOverlay`, `guestCapShown`, cap `1 / 3`): 0.46 percent of the unmasked pixels differed (5,307
of 1,148,915, masks over 11 percent of the frame), just under the 0.5 percent line; on 2026-10-29, 2026-10-31 and
2026-11-02 it was a finding at 1.6 to 1.7 percent, inside the dialog's suggestion and catalog cards, which draw
different content in the two hosts. Read it as content close to the line, not as a shell change. `sym-switch` failed
`closed` in both hosts again (`ethTitle` and `barsOver50` true in both, symbol `BINANCE.F ETHUSDT`, its pair 0.02
percent apart), and every later step failed on a click or hover timeout in both hosts (`tb-interval`, `tb-plot`,
`tb-panels` a 15 s click, the peeks a 30 s hover, `tb-plot`, `hl-enable` and `cex-connect` with a failed restore too).
`pulse-page` timed out waiting for the Pulse page. `login-wall` wrote no shell capture (`captured` and `loadedLane`
false): its shell half is a `capture.js` launch, and a locked screen gives it no frame (see
[launch](./shell-launch-and-window.md)). Chromium's half wrote its frame. The runs of 2026-10-27, 2026-10-28,
2026-10-29, 2026-10-31, 2026-11-02 and 2026-11-04, at very different loads, give the same cascade, so it is drift
between the sweep and the web tree, not load. On 2026-11-01 (`2646a76a83`) and 2026-11-03 (`1af9ebbe07`) the sweep
packed the app and threw in `waitForCandles` (`parity.mjs:456`, 180 s) before any step, and on 2026-11-05
(`bf1c9bac3c`), 2026-11-06 (`8bcd72f8f5`, 1 bar) and 2026-11-07 (`dced88e06a`, 1 bar) it was not run, because the dev lane's v2
streaming host (`tsdb-gateway.int.ore.kiyotaka.ai`) was unreachable or did not resolve while the lane's REST health
read `ok`; that was an environment block, not a sweep finding (see the [index](./README.md)). Source reads on
2026-11-04 to 2026-11-09 found no testid the sweep uses that went dead between `1af9ebbe07` and `27fb2d4621`.
`cex-connect`'s `keyFieldAbsent` check (`parity.mjs:935`) reads `link-paste-key-input`, a testid no revision of `src/`
has carried (`git log -S` finds none), so it is true in both hosts whatever the dialog shows and proves nothing.
A guest gets the US stocks tape: `bda0563ab1` (after `bf1c9bac3c`) listed `us-equities-full` for guests, and
`06e62c10c2` (2026-11-17) graduated the flag, so every session has it and `src/constants/guest-default-flags.constants.ts`
no longer names it. Since `03b9fb5888` (after `c5bba6b889`) that file lists `IndicesOtc` for guests, so a guest who
types DXY or a yield gets the index market, not the stand-in fund. A guest step on a stock symbol sees its trades and
time and sales; no guest step has run against either yet. The dead alternatives
it carries are older (`option-chain-row` in `si-option-chain`, beside the live `option-chain-strike*`;
`live-streams-card` and `marketplace-card` in masks; `workspace-more-0-btn` in the signed-in layouts rows). The
signed-in phase has not been driven in this map. The Windows sweep needs a VM and has never run.

## Sub-features

- `parity-chart` boot, symbol search, intervals, plot types, layout picker, Panels menu and the editor open the same
  in both hosts.
- `parity-indicators` the Indicators store, catalog, search and the engine add agree in both hosts.
- `parity-boundary` Turn on trading and Connect Binance reach the same signed-out step in both hosts. The Pulse step
  went with its page (`8393f7bc43`); `oneclick-link` is reported BLOCKED without a drive.
- `parity-login` the sign-in screen, as two plain launches.
- `parity-signed-in` the `si-*` and `si-oauth-*` rows on the deployed chart with the QA account. Live verification
  pending.

## How to get to it (user POV)

- None. This is a regression sweep over the web app's own recipes, run before a beta becomes stable.

## Driving it with control-kiyotaka-desktop

Preconditions:

- `lane up`, then more than 50 bars in the engine; `doctor` may stay red on its backend line alone (see the
  [index](./README.md)). Label every result with the tree `doctor` printed and its distance behind
  `origin/main`.
- The signed-in phase also needs `~/.config/kiyotaka-qa/account.env` (`KIYO_QA_EMAIL`, `KIYO_QA_PASSWORD`, optional
  testnet keys; `QA_ACCOUNT_ENV` overrides the path) and the operator's say-so, because it writes to a real account.

- **Guest steps.** Name them, because no step list means every step, the signed-in phase included:
  `control-kiyotaka-desktop run parity <dir> boot-candles ind-dialog ind-catalog ind-search ind-add ind-legend
  sym-dialog sym-results sym-scope sym-switch tb-interval tb-interval-peek tb-plot-peek tb-plot tb-layout-peek
  tb-layout-apply tb-panels ks-super-search ks-open ks-run hl-enable hl-order cex-connect cex-order
  oneclick-link login-wall`. A name `parity.mjs` does not know is skipped with no error, so check that every step you
  named printed a line. It packs the app first; `PARITY_REUSE_PACKAGE=1` reuses the build in `dist-app`. It writes
  `parity-mac-<step>-{shell,browser,diff}.png` per step, `parity-mac-summary.png` and `parity-mac-summary.json`, and
  prints `[parity] <step>: STATUS (reason)` lines and a `not settled:` line.
- **Run the guest steps in groups.** One failed restore (`ind-search`, `sym-switch`) leaves a dialog open and fails every
  later step of the same run, which is why whole runs from 2026-11-09 to 2026-11-25 read 0 green. Each run boots fresh, so
  put a step that is known to fail last in its group: `boot-candles ind-dialog ind-catalog ind-legend ind-search`;
  `ind-add sym-dialog sym-results sym-scope sym-switch`; `tb-interval tb-interval-peek tb-plot-peek tb-plot
  tb-layout-peek tb-layout-apply`; `tb-panels ks-super-search ks-open ks-run hl-order cex-order oneclick-link cex-connect
  hl-enable`. Two groups can run at once from two copies of `desktop/` (`cp -Rc`, each with its own `dist-app` and
  profile, `PARITY_REUSE_PACKAGE=1`). Copy before the lane has open pages, because the copy reloads them. `login-wall`
  needs an unlocked console.
- **Signed-in steps.** `run parity <dir> signed-in` (or named `si-*` steps). It creates a `qa-desktop-*` layout per
  host, restores the account's tabs afterwards, withholds layout deletes, and saves and restores the macOS clipboard.
  `PARITY_SIGNED_IN_URL` overrides the deployed chart. The wrapper still demands a lane for these, though the script
  does not.
- **Read the result.** Statuses are GREEN, FINDING, BLOCKED and NOT-RUN. A GREEN row needs every check true in both
  hosts, agreeing state, and a diff within threshold. The diff image tints masked pixels blue. A BLOCKED row names its
  sign-in stop; never count it as green. Exit `0` only when the sweep settles, which includes the account restore.
- **Proof.** The summary PNG and JSON, and the pair and diff for every finding.

## Gotchas

- **A pair caught across a minute differs everywhere** (2026-12-26, `66d0505d53`). `tb-interval` leaves the chart on 1m, so when a new bar
  opens between the shell's capture and Chromium's, every candle moves one bar and the diff tints the whole plot red
  (`tb-layout-peek`, 4.5 percent). Run that step again on its own before reading it as a finding. In a run
  of only `boot-candles`, `sym-dialog`, `sym-scope` and `tb-layout-peek` its hover timed out at 30 s (cause not isolated); alone it passed.
- **`hl-enable` and `cex-connect` cannot pass as guest steps** (both timed out in both hosts on
  2026-12-25, `27d9246f9e`; the cause is source-read). They click the wallet button (`tb-wallet-btn`) and the "binance api key" search row, and since `1379d4f79d` (2026-10-19)
  both show only in a signed-in session (`isHLTradingAvailable`). Earlier entries here read the same 15 s click timeout
  as part of the open-dialog cascade. In the shell on
  production as a guest the button count was 0 and the search gave only a symbols row and three guides. The two steps
  were not finished alone in a fresh boot (the run was cut at 115 s). Product-lane gap: the steps belong in the signed-in phase.
- **`sym-switch` clicks a row that no longer exists** (live every night from 2026-12-25, `27d9246f9e`, to 2026-12-28, `237cbe6499`, both hosts). It waits 15 s for
  `[data-testid^=asset-row-Ethereum]` (`parity.mjs:708`), and the search now names its rows `asset-row-grp_<hash>-btn`,
  and `asset-row-kind:group:Ethereum|1:perpetual-btn` for the market-kind rows under All. The frames show Ethereum's row
  first in both hosts. That is a lane gap in the product repo.
- **A finding in both hosts is not a shell finding.** Read `hosts.shell.checks` against `hosts.browser.checks` in the
  summary. On 2026-10-27 every FINDING but `ind-dialog` failed the same way in both hosts; on 2026-10-28 every FINDING
  but `ind-catalog` (Chromium alone) did. The chain starts at `sym-switch`: its `closed` check (`parity.mjs:720`,
  nothing on top) fails because the "Draw by holding" tip is open over the new symbol's chart, which
  `parity-mac-sym-switch-{shell,browser}.png` showed in both hosts on 2026-11-08. The sweep looks for that tip only in
  `clearFirstLoadOverlays` (at boot, `parity.mjs:468`, and after the flow reload, `:3889`), where on 2026-11-08 it had not shown yet (`meta.dismissed` lists
  only `guest-signup-modal-close-btn` in both hosts), and `beforeCapture` closes only the guest signup prompt, so the
  tip, once up, blocks every later click and hover. That is a lane gap in the product repo, to be fixed in `parity.mjs`. It
  does not point at the shell.
- **Two product-lane gaps as of 2026-11-09, still open 2026-11-10 (`parity.mjs` unchanged), both in `parity.mjs`.** `ind-search`'s `after` needs a second Escape, or a clear before it, and the same holds for any other step that types into a `SearchField` and closes with one Escape. The diff needs the Lite charts toast handled in both hosts. Seeding `kiyo:pref:light-charts:decided` before load is the source's route (`LIGHT_CHARTS_DECISION_KEY`, `src/utility/chart/light-charts.util.ts:43`), untried here. Read a fraction near 2.5 percent as that toast before anything else. Since `3f5157eca1` it is a timed top-right notification card (about 8 s, one Turn off button, no Keep; see the README's Lite charts convention), so a frame taken after it times out may not show it; the quotes from earlier runs above name the old staying toast. The signed-in `si-settings` step also went dead in `b62ef4c998`: `light-charts-setting-row` moved off the Source page to the Display page (`parity.mjs:2436` to `:2437`, `LiteChartsSettingRow.vue`), and the row label is now Lite charts; source-read, the signed-in phase was not run.
- **`si-pulse-wallet` now opens a memecoin chart** (source-read 2026-12-22, `38b24349f1`; not driven, signed-in phase).
  It goes to `pulse/<BONK mint>?chain=solana`, waits for `tb-pulse-token`, opens the trade rail with `t` when
  `pulse-trade-rail` is not up, and reads `onchain-wallet-btn` there. The link is for a signed-in session only; a guest is
  sent to the chart (`src/router/guards/pulse-route.guard.ts`).
- **`si-layout-export` cannot pass since `fa980bec9c`** (source-read 2026-12-17, `a3d2fa60f4`). The Layouts window is now
  the shared sidebar dialog (`layouts-dialog`), so `layouts-search-input` (`parity.mjs:2037` to `:2040` on `38b24349f1`) is gone; the
  search box is `sidebar-dialog-search`. The step is in the signed-in phase, which this map has not driven. Product-lane
  gap.
- The sweep closes the guest signup prompt itself (`meta.dismissed` lists `guest-signup-modal-close-btn` for
  both hosts); `launch.mjs`'s `links` scenario does not.
- A re-run on a reused package can fail before any step: `waitForCandles` timed out at 180 s once and
  `desktop: loaded` never came once, with `doctor` green both times. Check for leftover shells and Chromiums after a
  throw (none were left on 2026-10-27), and repack rather than reuse.
- **`doctor` green is not candles.** `doctor` reads the lane's REST health, and the chart's candles come over the v2
  streaming socket to another host. On 2026-11-01 health was `ok` and the sweep still threw in `waitForCandles` on a
  fresh pack, because that socket's host was unreachable; on 2026-11-02 `nc -z tsdb-gateway.int.ore.kiyotaka.ai 443`
  succeeded, Chromium on the lane read a priced title, and the sweep ran every step. A priced title is not enough: on 2026-11-03 Chromium read
  `76,718.5 ▲ BTC - USD` with 2 bars in the engine, and the sweep threw. Before a sweep, read
  `window.tc[0].metadata[0].rawData.length` in a browser on the lane (the sweep waits for more than 50), or the lane log
  for `v2 Streaming socket error`; with no history, report the sweep as blocked on the environment and name the host.
- Steps that would raise the sign-in dialog are reported BLOCKED and close Turnstile at once if it ever appears; the
  sign-in pair is two plain launches, `capture.js` in the unpackaged shell and Chromium's headless shell with
  `--screenshot`. Read that pair by eye.
- Playwright's Chromium hides scrollbars and the shell does not. F1, the Panels menu opening 6 px left, was a real
  web-app bug that only the shell showed; other pairs can hide the same class of bug.
- Discard and rerun every pair taken while the chart showed "Connection lost" or data stopped.
- The sweep follows the web tree, not the `verify-kiyotaka` map text. Where they disagree, the map is stale; record the
  drift in that map's feature file with a provenance line.
