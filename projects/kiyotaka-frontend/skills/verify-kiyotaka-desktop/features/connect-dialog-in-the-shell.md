# Connect dialog in the shell

Since `72633c0a7a` (2026-10-23) the Hyperliquid connect dialog is a thin shell over the "Link Hyperliquid" sheet, one
link flow for every broker, which reads the account before any signature. Inside the desktop shell its wallet step drops
every open-in-wallet-app link, the install row and the rescan row, since no wallet app browser or extension exists
there. With no extension found it leads with "Extensions don't run in the desktop app..." and lists WalletConnect
(`hl-connect-walletconnect`) first, then Sign in your browser (`hl-connect-desktop-handoff`), with the
`hl-connect-signs-in-browser` line naming the browser approval and the in-app trading key. Choosing Sign in your browser
opens a separate handoff screen (`hl-link-handoff`, "Finish in your browser, then come back here"). Choosing
WalletConnect opens the pairing screen (`hl-link-pairing`, `hl-connect-wc-qr`). A browser window keeps its extension
rows; since `22b11ec723` (2026-12-08) its no-extension screen reads "No wallet in this browser" and leads with a "Use a
wallet on your phone" button when WalletConnect is on offer, while the shell keeps "You need a wallet first", its own
lead and its two rows (`src/utility/trading-link/link-no-wallet.util.ts`, where `useHLLinkSheet.ts` passes no phone
lead inside the shell; source-read 2026-12-09 on `e86b5bebe9`, with the spec's two shell tests green). The
signed-out step ("Turn on trading" reaching `signedOutStep` with `signInOffered`) was last proved by the parity sweep's
`hl-enable` on `1570b59d69` (2026-10-12). On every sweep with steps since (2026-10-27 on `7290d33d10`, 2026-10-28,
2026-10-29, 2026-10-31, 2026-11-02, 2026-11-04 on `8436920004`, and 2026-11-08 on `537639ebca` (`origin/main`), on a
lane with candles and at loads from 3 to 7 on the last four), the step failed on a 15 s click timeout in both hosts,
with a failed restore in both. That is the sweep's `sym-switch` cascade, the "Draw by holding" tip left open over the
chart, not a shell difference (see [parity](./parity-sweep.md)), so those passes
prove nothing about the dialog. On 2026-11-10 on `c2c02b7b42` and 2026-11-12 on `74ccd3cdcc` (the dialog's files and the wallet utilities unchanged; `5ebb4bb5b4` touches only the nav's wallet button in a grid with a Pulse chart) it timed out the same way again behind the same open Indicators dialog. On 2026-11-13 on `963af59de1` (the dialog's files unchanged but for `useHLLinkSheet.ts` and `hl-link-problems.ts`: a sign or finish step Hyperliquid refuses now shows the venue's words in a "Hyperliquid said" row on its problem card; source-read) and on 2026-11-14 on `c7d4eccfac` (the dialog's files, the link step and the wallet list unchanged) the sweep was not run, because the dev lane had no candle history. On 2026-11-21 on `92f4a841ef` (the dialog's files, the link step and the wallet list unchanged since `cf9dbea566`) `hl-enable` timed out the same way (15 s click, failed restore, both hosts) behind the Indicators dialog that `ind-search` left open. On 2026-11-24 on `5a11c4970d` (the same files unchanged) it timed out the same way again, and on 2026-11-25 on `ec531568de` (the same files unchanged) once more. On 2026-11-26 on `1d1a3e1410` (the dialog's files, the link step and the wallet list unchanged) the sweep was not run: the dev lane's v2 streaming host did not resolve. On 2026-11-20 on `cf9dbea566` (the dialog's files, the link step and the wallet list unchanged) the sweep was not run, because the dev lane's backend host did not resolve; the dialog's spec file ran instead (88 of 89, see Driving). On 2026-11-19 on `70ca7763c6` (the dialog's files, the link step and the wallet list unchanged) `hl-enable` timed out the same way (15 s click, failed restore, both hosts) behind the Indicators dialog that `ind-search` left open. On 2026-11-18 on `c5bba6b889` (the dialog's files, the link step and the wallet list unchanged) `hl-enable` timed out the same way (15 s click, failed restore, both hosts) behind the Indicators dialog that `ind-search` left open. On 2026-11-16 on `6bfc742bc8` (the dialog's files, the link step and the wallet list unchanged) `hl-enable` timed out the same way (15 s click, failed restore, both hosts) behind the Indicators dialog that `ind-search` left open. On 2026-11-09 on `27fb2d4621` `hl-enable` timed out the same way (15 s click, failed restore, both hosts), but the cascade now starts earlier: the sweep's single Escape no longer closes the Indicators dialog (see [parity](./parity-sweep.md)). On 2026-11-01 and 2026-11-03 the sweep threw before any step, because the dev lane had
no candle history. The dialog's source (`HLConnectDialog.vue`, `HLLinkWalletStep.vue`, `useHLLinkSheet.ts`) changed
between `5475ab32d5` and `27fb2d4621` only in `96c64ceeb2` (2026-11-05), which points a paper Hyperliquid perp pane
at the account a finished link just added; the signed-out step never reaches it. The signed-in rows, the handoff screen and the pairing screen have no live recipe through this
wrapper; `tests/components/dialogs/HLConnectDialog.spec.ts` covers them.

## Sub-features

- `connect-signed-out` the sheet's signed-out step ("Sign in to link Hyperliquid."). A guest no longer has a door to it
  on the bar: since `1379d4f79d` (2026-10-19) the wallet button and the exchange-key search rows show only in a
  signed-in session (`isHLTradingAvailable`, `src/utility/hyperliquid/venue-flags.util.ts`). Read live 2026-12-25
  on `27d9246f9e` in the shell on production as a guest: `tb-wallet-btn` count 0. The step itself needs a signed-in session whose
  wallet is not linked and was not reached that night.
- `connect-rows` signed in, with no extension: WalletConnect, then Sign in your browser, and no open-in-app, install or
  rescan row. The screen's title stays "You need a wallet first"; the browser's phone-first variant ("No wallet in this
  browser", `22b11ec723`) never shows in the shell.
- `connect-foot` `hl-connect-signs-in-browser` names the browser approval and the in-app trading key.
- `connect-handoff-screen` after choosing Sign in your browser, the `hl-link-handoff` screen reads "Finish in your
  browser, then come back here".
- `connect-pairing` the WalletConnect pairing screen with its QR, Copy, and refresh on expiry. Its wallet list
  (`HLWalletListPanel.vue`, lazy-loaded by `HLLinkPairing.vue`) was redone in `ee1fae1b4d`: a head with only `hl-wallet-list-back`, a search field on its own row
  (`hl-wallet-list-search`, clear `hl-wallet-list-search-clear-btn`), and the first Escape clears the words, the next closes the list. Since `725fcd1b35` the list keeps one 260 px box: six still rows stand in it until the first page is
  read, a failed read's line (`hl-wallet-list-error`) sits inside it, and a later panel first draws the page an earlier
  one read. The dialog card keeps one height (at most 540 px) on every step and scrolls its body. Source-read
  2026-11-09 and 2026-12-23 (`be62323078`); live verification pending (needs a signed-in account).

## How to get to it (user POV)

- Sign in, open a Hyperliquid ticket or the ticker bar's wallet button, and choose Turn on trading. The Link
  Hyperliquid sheet's wallet step lists WalletConnect and Sign in your browser.

## Driving it with control-kiyotaka-desktop

Preconditions:

- Baseline from the [index](./README.md): `lane up`, and candles; `doctor` may stay red on its backend line alone.
- A WalletConnect project id in the lane's env, or no WalletConnect row registers and the sheet shows only the
  handoff row. The main checkout's env file has none; unit 7 passed the public production id as
  `VITE_WALLETCONNECT_PROJECT_ID` in the vite process's environment.

- **Signed-out step.** `control-kiyotaka-desktop run parity <dir> hl-enable`. **Red by design as a guest step since
  2026-10-19** (see `connect-signed-out`): the button it clicks is not drawn. It clicks `tb-wallet-btn`, waits for
  `hl-connect-dialog`, and passes on `signedOutStep` and `signInOffered` with the pair
  `parity-mac-hl-enable-{shell,browser,diff}.png` under 0.5 percent.
- **Wallet rows.** Live verification pending. It needs a signed-in OpenMarket account in the shell. Unit 7 set
  `userStore.user` and opened the dialog from the page; that proves the rows the dialog draws from discovery, not the
  path to them, so do not report it as a user-path proof.
- **Spec level.** `control-kiyotaka-desktop cli -- pnpm vitest run --config vitest.node.config.ts
  tests/components/dialogs/HLConnectDialog.spec.ts`. The shell's rows are its tests "leads with the phone, then Sign in
  your browser, and no open-in-app row in the desktop shell" and "sends the desktop handoff to the browser and says so
  while it waits". `tests/utility/hyperliquid/wallet/desktop-shell.spec.ts`, named here until 2026-11-20, no longer
  exists (`ef44039505` cut it). On 2026-11-20 on `cf9dbea566` the file ran 88 of 89, both shell tests green. The one
  red, "offers the wallet this account last used here before the first one the browser lists", threw `Cannot read
  properties of undefined (reading 'setItem')` at its bare `localStorage.setItem`, alone and beside another file. The
  mini runs Node 26.6.0 and the repo pins 24.22.2 (`.node-version`); Node 25 and later define their own `localStorage`
  global, and that is the cause: on 2026-12-19 on `1933c0df9f` the file ran 87 of 88 under plain Node 26.6.0 and 88 of 88
  with `NODE_OPTIONS=--no-experimental-webstorage`, which turns Node's own `localStorage` off and leaves happy-dom's.
  Run the spec with that option on the mini; read a red without it as the Node version. On 2026-12-02 on `2c7f921bfc` the file ran 87 of 88 under Node 26.6.0 with the same one red, both shell tests green; `4b7fafc3f4` dropped only the done step's Plus-for-volume offer and left the shell's rows alone (source-read). On 2026-12-03 on `9bee4fa4a1` (`HLConnectDialog.vue` and `useHLLinkSheet.ts` unchanged since) it ran 87 of 88 under Node 26.6.0 with the same one red, both shell tests among the 87. On 2026-12-04 on `395a5ed78f` (both files still unchanged) the same: 87 of 88, both shell tests green in a verbose run. On 2026-12-05 on `5e29a3a700` (both files still unchanged) the same: 87 of 88, both shell tests green in a verbose run. On 2026-12-06 on `f3e42e8cc2` the same: 87 of 88 under Node 26.6.0, both shell tests green in a verbose run; `HLConnectDialog.vue` lost one line, `HLLinkWalletStep.vue` and `HLWalletListPanel.vue` changed only their logo seats and header controls, with no desktop line added or removed. On 2026-12-07 on `a9e024b20f` (`HLConnectDialog.vue` and the spec unchanged in the range) the same: 87 of 88 under Node 26.6.0, both shell tests green in a verbose run. On 2026-12-08 on `5affe8a380` (both unchanged in the range) the same: 87 of 88 under Node 26.6.0, the red being "offers the wallet this account last used here before the first one the browser lists" on the bare `localStorage`, and both shell tests green in a verbose run. On 2026-12-09 on `e86b5bebe9` (`22b11ec723` changed `HLConnectDialog.vue`, `HLLinkWalletStep.vue`, `useHLLinkSheet.ts` and the spec for the browser's phone-first no-wallet screen; the spec's "offers the phone from the wallet-less screen only while a connector lists it" is now "leads the wallet-less screen with the phone while a connector lists it") the file ran 87 of 88 under Node 26.6.0 with the same one red, and both shell tests green in a verbose run.
- **Proof.** The parity pair, plus the sheet's DOM order (`hl-connect-walletconnect` before
  `hl-connect-desktop-handoff`) when an account is available.

## Gotchas

- `isDesktopShell()` reads `window.openmarketDesktop`, never the user agent, so a browser tab cannot pass for the
  shell and an injected stub is not the bridge. Check `Object.keys(window.openmarketDesktop)` reads
  `analytics, holdsSession, onReturn, reports, updates, version` (plus `browserSignIn` on a packaged build) before
  trusting a capture. Read live 2026-11-21 on `92f4a841ef`: six members in the unpackaged shell and seven in the
  packaged dev build; `holdsSession` is new since `a2c0975b7b` (five and six on 2026-11-09).
- The button reads "Turn on trading" and the sheet's title "Link Hyperliquid"; "Enable trading" is gone.
- The flow entry points render only behind the `hyperliquid-trading` and `pulse` flags; the parity sweep turns them on
  through the dev build's `kiyo.flag-overrides`, which changes no auth state.
- `docs/features/desktop/desktop-shell.md` (around lines 132 to 140) still describes a "Use WalletConnect" footer and a
  held row. The product doc is stale there; this guide follows the source.
