# Voice control

A signed-in user holds `Alt+Shift+V` (or clicks the footer mic), says a chart command, and lets
go. A pill at the bottom-left of the chart grid shows the words, then one
readback line per step and, for indicator and drawing steps, the undo key. A
symbol that matches several markets asks "Which one?" before anything changes.
Trade verbs stop at Order Confirmation. Verified 2026-10-12 on product tree
`7347b94e69` (= `origin/main`), lane `18097`, no-JWT guest lane with the
`voice-control` flag forced on. Driven: the rig seam `window.__voiceControl.say`
(commit-only), the compound command, the remove-all command, the symbol tie and
its pick. NOT driven: the microphone itself (hold key, click mic, listening pill,
Deepgram or Web Speech), the parser route (needs auth), trade, drawings and
panels.

**Re-driven 2026-11-27 on tree `a79bf68710` (`origin/main`, 78 commits past `1d1a3e1410`), lane `18109`, a no-session lane: still unreachable.** The page held no element whose testid holds `voice` or whose `aria-label` holds `oice`.

**Re-driven 2026-11-26 on tree `1d1a3e1410` (`origin/main`, 76 commits past `ec531568de`), lane `18108`, a guest JWT: still unreachable.** No `voice-control-mic-btn`, `window.__voiceControl` `undefined`, a Super Search `voice` query listed only `symbols:open-search`, and no voice source changed in the range.

**Re-driven 2026-11-25 on tree `ec531568de` (`origin/main`, 142 commits past `8cd7ad448e`), lane `18107`, a guest JWT: still unreachable.** No `voice-control-mic-btn`, `window.__voiceControl` `undefined`, and a Super Search `voice` query listed only `symbols:open-search`. The gate (`voice-control-gate.util.ts`) had no diff; the new `src/agent-bridge/voice/voice-interval.ts` is a pure interval-name fold that Ask also reads (source).

**Re-driven 2026-11-24 on tree `8cd7ad448e` (`origin/main`, 269 commits past `92f4a841ef`), lane `18106`, a guest JWT: still unreachable.** A Super Search `voice` query listed no row; `window.__voiceControl` and the mic were not re-read that night.

**Re-driven 2026-11-21 on tree `92f4a841ef` (`origin/main`, 103 commits past `7c937b0a1f`), lane `18104`, a guest JWT with the backend answering: still unreachable.** `window.__voiceControl` was `undefined` and
`voice-control-mic-btn` absent; the only testid holding `mic` was the
search's `search-v2-category-economics-btn`.

**Re-driven 2026-11-20 on tree `7c937b0a1f` (`origin/main`, 82 commits past `413f86e5af`, lane `18104`, a no-session lane with the backend unreachable): still unreachable.** `window.__voiceControl` and
`voice-control-mic-btn` were both absent on a lane with no session.

**Re-driven 2026-11-19 on tree `413f86e5af` (`origin/main`, 184 commits past
`cff04f9a01`, lane `18103`, a guest JWT): still unreachable.** The only testid
holding `mic` was the search's `search-v2-category-economics-btn`. The index
and yield venue is no longer dark (signed-in since 2026-11-17, guests since
`03b9fb5888`), so the voice context's refusal of a last price on it
(`chartCarriesIndexOtc`) now applies to live charts (source).

**Re-driven 2026-11-18 on tree `cff04f9a01` (`origin/main`, 79 commits past `60b7e6b190`, lane `18103`, a
guest JWT): still unreachable.** No testid held `voice` or `mic` beyond the
search's `economics` ones. In range, the voice context refuses a chart's last
price on the index and yield venue (`chartCarriesIndexOtc`, dark), source.

**Re-driven 2026-11-13 on tree `963af59de1` (`origin/main`, lane `18103`, a
guest JWT): still unreachable.** `window.__voiceControl` was absent and no
voice or mic control rendered (the only `*mic*` testids were the search's
`economics` ones). In range, an alert level reads back at the market's price
step with no trailing zeros, and a market is named by its display name (a
Hyperliquid spot id reads as its pair; `voice-lifecycle.ts`,
`voice-catalogs.ts`, source).

**Re-driven 2026-11-12 on tree `74ccd3cdcc` (`origin/main`, lane `18103`, a
guest JWT): still unreachable.** No testid held `voice` or `mic`; in range,
the voice context stops sending a last close from a CME, OPRA, broker or
history-window chart, a signed-in change only (source).

**Re-driven 2026-11-10 on tree `c2c02b7b42` (`origin/main`, lane `18103`, a
guest JWT): still unreachable.** `typeof window.__voiceControl` read
`undefined`, `voice-control-mic-btn` was absent and no testid held `voice`;
no voice source changed since `32dd0c6354`.

**Re-driven 2026-11-09 on tree `32dd0c6354` (`origin/main`, lane `18103`, a
guest JWT): still unreachable.** `typeof window.__voiceControl` read
`undefined` and no `voice` or `-mic` testid existed; no voice source changed
since `943281a2eb`.

**Re-driven 2026-11-08 on tree `943281a2eb` (`origin/main`, lane `18103`, a
guest JWT): still unreachable.** `typeof window.__voiceControl` read
`undefined`, and no `voice` or `mic` testid existed. Source change since
`dced88e06a` (not driven): a spoken command now claims the gate session as
the person's own (`notePersonAct()` and `byPerson: true` in
`src/agent-bridge/voice/voice-lifecycle.ts`, `6650bbcbe7`).

**Re-driven 2026-11-07 on tree `dced88e06a` (`origin/main`, lane `18103`, a
guest JWT): still unreachable.** `typeof window.__voiceControl` read
`undefined` and no `[data-testid^=voice]` node existed; nothing under the
voice-control source changed since `8bcd72f8f5`.

**Re-driven 2026-11-06 on tree `8bcd72f8f5` (`origin/main`, lane `18103`, a
guest JWT): still unreachable.** `typeof window.__voiceControl` read
`undefined`, `voice-control-mic-btn` was absent and no node carried a voice
testid or label. In `87a325f4ab..8bcd72f8f5` only incidental edits reached
`src/agent-bridge/voice/` (`8bcf77ee46` bare stock tickers, `96c64ceeb2`
paper trading); nothing changed who can reach voice (source).
**Re-driven 2026-11-05 on tree `87a325f4ab` (`origin/main`, lane `18103`, a
guest JWT): still unreachable.** On a fresh guest boot `typeof
window.__voiceControl` read `undefined` and `voice-control-mic-btn` was absent;
the range's voice-adjacent commits (`f9adfb4c53` the STT token's server
clock, `54331e6699` the clip voice) are not guest-visible, and
`voiceControlEnabled()` is still `isSignedInSession()` (source).

**Re-checked 2026-11-17 on tree `60b7e6b190` (`origin/main`, 60 commits past `6bfc742bc8`, lane `18103`, a no-session lane on the internal gateway: the backend was unreachable, so there was no guest token; see the README's Baseline preconditions): no node matched
`[data-testid*=voice]`, `[aria-label*=Voice i]` or
`[aria-label*=microphone i]`, and no voice source changed since
`6bfc742bc8`.** **Re-checked 2026-11-16 on tree `6bfc742bc8` (`origin/main`, lane `18103`, a
guest JWT, the internal gateway): still unreachable.** After the guest pass the
page held no `[data-testid*=voice]`, `[aria-label*=oice]` or
`[aria-label*=icrophone]` node, and no voice source changed since
`c7d4eccfac`.
**Re-checked 2026-11-14 on tree `c7d4eccfac` (`origin/main`, lane `18103`, a
guest JWT): still unreachable.** After the guest pass the page held no
`[data-testid*=voice]` node. Since `963af59de1` only the voice bridge changed
(`src/agent-bridge/voice/`), which a guest never loads.
**Re-checked 2026-11-03 on tree `215896e614` (`origin/main`, lane `18103`, a
guest JWT): still unreachable.** After the full guest pass the page held no
`[data-testid^=voice]` node at all. Source on that tree: the key menu is
wrapped in `.voice-key-menu__scroll`, and a reserved-system key refusal now
carries a caption (`noticeLine`); neither is guest-visible.
**Re-driven 2026-11-02 on tree `a4488341f6` (`origin/main`, lane `18103`, no
JWT): still unreachable.** `typeof window.__voiceControl` read `undefined`
and `voice-control-mic-btn` was absent after the full guest pass; the
Keyboard Shortcuts page's text held no `voice`. `src/utility/voice-control/`
and `src/components/voiceControl/` have no diff in `120d5d5d32..a4488341f6`,
and `voiceControlEnabled()` is still `isSignedInSession()`.

**Re-driven 2026-11-01 on tree `120d5d5d32` (`origin/main`, lane `18103`, no
JWT): still unreachable.** `typeof window.__voiceControl` read `undefined`, and
`voice-control-mic-btn` and `voice-control-chip` were absent after the full
guest pass. `voiceControlEnabled()` still returns `isSignedInSession()`
(`src/utility/voice-control/voice-control-gate.util.ts`); the only voice-area
commits in `849fb08e95..120d5d5d32` touched the grammar (`88a347d270`,
`217811fe2c`, `bef0abfb94`: short names, go-to-date, the Ask feature
registry), and every `voice-*` testid still exists in source. New, source only:
the Settings dialog's Keyboard Shortcuts page hides the `voiceControlPushToTalk`
row for a session that is not signed in (`KeyboardShortcuts.vue`), and the
Super Search row `Hold to talk (Voice control key)` is listed only while
`useVoiceControlStore().available`, so a guest's shortcuts page and palette
carry no voice row either (the page was opened 2026-11-01; its text held no
`voice`).

**Re-driven 2026-10-29 on tree `78ec9625d9` (`origin/main`, lane `18103`, no
JWT): still unreachable.** `window.__voiceControl` was `undefined` and no
`voice-*` testid was in the DOM; `voice-control-gate.util.ts` still returns
`isSignedInSession()` and no voice source changed since `29c9cda0a2`.

**Re-driven 2026-10-28 on tree `29c9cda0a2` (`origin/main`, lane `18103`, no
JWT): still unreachable.** `window.__voiceControl`, `voice-control-mic-btn` and
every `voice-control-chip*` were absent. The opening paragraph's `⌥ Space` is
the 2026-10-12 key; see the corrections below, and note that the key is now
user-changeable (`voice-key-change` in `VoiceKeyModeMenu.vue`), so read the
current binding before you press one. Source on `29c9cda0a2` adds an Ask-only
`runCommand` verb (it never runs on the mic path), a command grammar
(`src/utility/voice-control/voice-command-grammar.util.ts`) with new readbacks,
and the Options panel's asked-for names (`options chain`, `0dte`). None of it is
driven.

**Re-driven 2026-10-27 on tree `7290d33d10` (lane `18103`, real guest JWT): still
unreachable.** `window.__voiceControl`, `voice-control-mic-btn` and every
`voice-control-chip*` were absent. Source on `df3fdcb62e` adds multi-chart
targeting (`src/utility/voice-control/chart-target.util.ts`: "open eth on the
second chart", "heikin ashi on chart 2"); it is not driven.

**VERIFIED-UNREACHABLE on the guest lane as of 2026-10-23 (tree `2a1ed750db`).**
The unmet prerequisite is a signed-in session; the route attempted was the
standard `control-kiyotaka up` guest lane, which has no mic, no chip and no
`window.__voiceControl` seam to call. Source-corrected 2026-10-22 — and this
entry's preconditions are now wrong.** The `voice-control` flag GRADUATED on
2026-10-19: `voiceControlEnabled()` is now just `isSignedInSession()`. Setting
`kiyo.flag-overrides` for it does nothing, and a guest or no-JWT lane gets no
mic, no chip, no keybinding, and no `window.__voiceControl` seam at all (the seam
installs only when the footer mic or chart chip mounts). Every recipe below needs
a SIGNED-IN desktop session. Two further corrections: the push-to-talk key is
`Alt+Shift+V`, not `⌥ Space` (changed 2026-10-13, the day after this entry was
written), and the Super Search entry is a toggle labelled "Hold to talk (Voice
control key)", not a launcher.

Handles the entry omits but which exist: `voice-control-chip-transcript`,
`-chip-live`, `-chip-readback`, `voice-control-chip-option-<n>`,
`voice-key-mode-menu` / `voice-key-mode-<mode>`, and
`voice-control-trade-heard` on the order-confirm dialog. A fake-microphone lane
already exists at `qa/voice-control/audio-lane.mjs`. The footer mic's
new-feature dot and its `voice-control-mic-dot` handle are gone
(`d1bccfe459`, source 2026-12-06 on `f3e42e8cc2`).

## Sub-features

- `vc-mic` the footer mic button renders for a signed-in session on a
  computer; there is no flag any more.
- `vc-compound` one sentence changes symbol, interval and indicator, with a readback.
- `vc-ask` a symbol tie lists the candidates and waits for a pick.
- `vc-remove-all` "remove all indicators" clears the pane, undoable.
- `vc-listening` the listening pill (sine wave, interim words, "release to run"). Not live-verified.

## How to get to it (user POV)

- Hold `Alt+Shift+V` over the chart, speak, release (the key can be changed
  in Keyboard shortcuts).
- Or click the mic in the footer after Undo and Redo, speak, click again.
- Super Search `Hold to talk (Voice control key)` switches how the key works;
  it does not start listening.

## Driving it with control-kiyotaka

Preconditions:

- Baseline from [chart boot](./chart-boot-and-data-plane.md), overlays cleared.
- **A SIGNED-IN desktop session.** There is no flag to force any more:
  `voiceControlEnabled()` is `isSignedInSession()`, so the override below —
  which earlier versions of this entry prescribed — does nothing. A guest or
  no-JWT lane has no mic, no chip, no keybinding, and no `window.__voiceControl`
  seam to call, because the seam installs only when the footer mic or chart chip
  mounts. Sign in before attempting anything in this entry.

- Proof the feature mounted: `JSON.stringify({seam:!!window.__voiceControl,mic:!!document.querySelector('[data-testid=voice-control-mic-btn]')})`
  reads both `true`. Driven live: mic at x 185, y 868, 28×28 in a 1440×900 viewport.

- **Compound command (`vc-compound`).** Run through the seam, commit-only:

  ```bash
  ./control-kiyotaka browser eval \
    "(async()=>JSON.stringify(await window.__voiceControl.say('btc on the fifteen minute with vwap',{theater:false})))()"
  ```

  Driven live from ETH 1h with no indicators: `status: applied`, readback
  `["BTC/USDT on Binance · Perp","Interval 15m","Added VWAP"]`, `undoable: true`.
  The pill (`[data-testid=voice-control-chip]`, `data-status=applied`) shows the
  three lines and `⌘ Z undo`; the title reads `BTCUSDT`. The local grammar
  answers this shape, so it works on a guest lane with the backend down.
- **Tie (`vc-ask`).** From a BTC chart, `say('eth on the fifteen minute with vwap')`
  does not resolve on its own: `__voiceControl.state()` reads `status: asking`
  with options `ETH/USDT · Binance · Perp` and `ETH/USDC · Binance · Perp`.
  `say` stays pending until `window.__voiceControl.pick(0)`; then it applies.
- **Remove all (`vc-remove-all`).** `say('remove all indicators')` reads back
  `Removed 2 indicators` (or `Removed VWAP` for one) with `undoable: true`.
- Proof triple: the `say` result and `state()`, the pill's `innerText`, a screenshot.

## Gotchas

- `say` resolves only after an ask is answered. A script that awaits it with no
  `pick` hangs until the command timeout. Read `state().ask` on a timer instead.
- Phrases the local grammar does not certify go to the parser route, which needs
  a signed-in session. On a guest lane they fail as `error: unavailable`. Driven:
  `eth on hyperliquid` and `eth on hyperliquid on the fifteen minute with vwap`.
- Long readbacks truncate with an ellipsis in the 520 px pill. Driven:
  `Added Relative Strength Index (RSI)` cuts off after an ETH + 15m compound.
- The pill fades 4 s after `applied`. Capture within that window, or wait it out
  for a clean chart.
- The store keeps its phase private, so the listening pill cannot be forced from
  outside. Proving it needs a real or fake microphone.
- The guest lane's release spotlight ("wrun is here") covers the top right. Its
  `Got it` button dismisses it.
