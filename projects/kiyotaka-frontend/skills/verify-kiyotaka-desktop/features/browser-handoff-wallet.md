# Browser handoff wallet

"Sign in your browser" is a wallet that signs with the extensions in the user's default browser. The shell opens
`/chart/desktop/sign?r=<request>` in that browser; the page shows what it is about to sign, asks the chosen extension,
and navigates to `openmarket://return?id=<id>&payload=<base64url>`, which resolves the waiting request in the app. A
declined prompt, a wrong account or a wrong chain comes back as a refusal at once. Request kinds are `connect`,
`hl-approve-agent` (with an optional `revoke` worded as a throwaway agent), `hl-approve-builder-fee`,
`hl-usd-class-transfer` (since `b0d7a91522`, 2026-11-01: USDC between the account's own spot and perps balances, the
page titled "Transfer USDC" with Transfer "Spot to perps" or "Perps to spot", Amount and Network rows; the amount must
read exactly as the trading store writes it, at most six fraction digits), `evm-sign-message`, `solana-sign-message`
and `solana-connect`, and every request carries `issuedAt`, the app's clock when it opened the page; an old request
reads expired. It has an EIP-1193 face for Hyperliquid (connect, approveAgent, approveBuilderFee, usdClassTransfer,
personal_sign) and a Wallet Standard face for the 1-click link proof (connect, signMessage, and no transaction
signing). Since `f4bb7f889b` the invalid and expired requests fill the window with the shared state page (the mascot,
the same title and detail, the pill "Open the chart" on `desktop-sign-invalid-action` or `-expired-action`, no card);
`desktop-sign-refused`, the inline notice in the working card, is unchanged. Last driven 2026-12-27 on product tree `9ba696da18` (`origin/main`, 208 commits after `66d0505d53`; `desktop/` unchanged), on a warmed testnet lane (250 bars) whose REST backend host did not resolve, with the console locked.
Both wallet lanes are red as they stand, and both causes are now proved to be in the lane scripts, not the app (see
Driving). `run sign` failed its `desktop-sign-summary` wait (85 s); a scratch copy that adds `issuedAt` to the request passed
13 of 14 in 55 s, the signature recovered to the account and the tampered request drew "This signing link isn't valid". `hl`,
through the `canvas:visible` scratch copy, stopped at the `personal_sign` request (`handoff.mjs:645`, 216 s); a second copy
that signs the app's own message passed all 16 checks in 227 s, the first full pass since 2026-10-12: connect, approveAgent,
the wrong-chain refusal (settled 144 ms after its return), `personal_sign`, and the silent relaunch. Hyperliquid testnet
refused the approval itself ("Must deposit before performing actions"), which the lane allows for an unfunded account. The
frames were opened. `solana` was not run. Before that, driven 2026-12-25 on product tree `27d9246f9e` (`origin/main`, 67 commits after `f8c62fa04d`; `desktop/` unchanged), on a testnet lane (250 bars in the warm shell) whose REST backend host did not resolve, with the console locked: `run sign` onboarded MetaMask 13.50.0 and failed its `desktop-sign-summary` wait (76 s), and `hl`, through a scratch copy that waits for `canvas:visible`, went through connect and one approveAgent round trip (three `desktop: external`, two `desktop: return`) and stopped at the crossed-chain request (`handoff.mjs:317` from 619, 199 s), as on 2026-11-18 and 2026-11-06. Its one frame shows the testnet agent request. The dead backend did not stop either lane; `solana` and the sign page's states were not run. On 2026-12-23, on product tree `be62323078` (`origin/main`, 81 commits after `38b24349f1`; `desktop/` unchanged), agent-browser's Chromium on the dev lane read both state pages again, the invalid and the expired request, each with its title, detail and "Open the chart"; nothing else on this path was driven. On 2026-12-18, on tree `e807755591` (`origin/main`), Aside's Chromium on the dev lane read both state pages again, a truncated `r` (`desktop-sign-invalid`, "This signing link isn't valid") and a `connect` request a day old (`desktop-sign-expired`, "This signing request has expired"), each with "Open the chart" on its `-action`, while the lane's backend host did not resolve; nothing else on this path was driven. On 2026-12-15, on tree `5bb4b10984` (`origin/main`), agent-browser's headless Chromium on the dev lane (Aside's daemon on the mini listened on its port and answered nothing in 30 s) read both state pages, a truncated `r` (`desktop-sign-invalid`, "This signing link isn't valid") and a `connect` request a day old (`desktop-sign-expired`, "This signing request has expired"). On 2026-12-14, on tree `d6a48d4bcd`, on 2026-12-13, on tree `597a708095`, on 2026-12-12, on tree `18619218fb`, on 2026-12-11, on tree `61e5181b22`, and on 2026-12-10, on tree `a73b7098c5` (`origin/main`), Aside's Chromium on the dev lane read both state pages, a truncated `r` and a `connect` request a day
old, with the lane's backend host unresolved; nothing else on this path was driven. Last driven 2026-11-26 on tree `1d1a3e1410` (`origin/main`; the sign page, `sign-request.util.ts`, the handoff and wallet utilities, `handoff.mjs` and `desktop-sign.mjs` unchanged), on a testnet lane warmed to `60,162.8 BTC-USD` whose v2 streaming host did not resolve: `hl` once, through connect and two approveAgent round trips to the `personal_sign` stall at `handoff.mjs:645` (200 s), and `run sign` red at its `desktop-sign-summary` wait (93 s); the sign page's states were not re-read. Before that, driven 2026-11-25 on tree `ec531568de` (`origin/main`; the sign page, `sign-request.util.ts`, the handoff and wallet utilities, `handoff.mjs` and `desktop-sign.mjs` unchanged), on a testnet lane warmed to `59,667.27 ▼ BTC-USD` with the console locked: `run sign` failing its summary wait (79 s in all), and `hl` once through connect and two approveAgent round trips (three `desktop: external`, three `desktop: return`) to the `personal_sign` stall at `handoff.mjs:645` (189 s); the six sign-page states were not re-read and `solana` was not run. Before that, driven 2026-11-24 on tree `5a11c4970d` (`origin/main`; the sign page, `sign-request.util.ts`, the handoff and wallet utilities, `handoff.mjs` and `desktop-sign.mjs` unchanged), on a testnet lane warmed to `61,329.77 ▲ BTC-USD` with 250 bars and the console locked: the six sign-page states in one Playwright pass of fresh Chromium pages, with the same words as below; `run sign` onboarding MetaMask 13.50.0 and failing its 60 s summary wait (78 s in all); and `hl` once through connect and two approveAgent round trips (three `desktop: external`, three `desktop: return`) to the `personal_sign` stall at `handoff.mjs:645` (195 s); `solana` was not run. Before that, driven 2026-11-21 on tree `92f4a841ef` (`origin/main`; the sign page, `sign-request.util.ts`, the handoff and wallet utilities, `handoff.mjs` and `desktop-sign.mjs` unchanged since `cf9dbea566`), on a testnet lane warmed to `58,204.20 ▼ BTC-USD` with 250 bars, with the console session locked, with the same results as 2026-11-19: the six sign-page states in one Playwright pass of fresh Chromium pages (`pages/sign-*.png`: the agent summary with its origin and no-wallet rows, expired, a truncated `r` invalid, "Transfer USDC" Spot to perps 25.5 and Perps to spot 100, `1.2345678` invalid), `run sign` onboarding MetaMask 13.50.0 and failing `desktop-sign-summary` after 60 s (76 s in all; `desktop-sign.mjs` still carries no `issuedAt`), and `hl` once through connect and two approveAgent round trips (three `desktop: external`, three `desktop: return`) to the `personal_sign` stall at `handoff.mjs:645` (191 s); `solana` was not run. Not run 2026-11-20 on tree `cf9dbea566` (the sign page, `sign-request.util.ts`, the handoff and wallet utilities, `handoff.mjs` and `desktop-sign.mjs` unchanged): the testnet dev lane's backend host did not resolve, so `doctor` failed and the sign-page states, `run sign` and `hl` did not run; the deployed sign page answers an automated Chromium with Cloudflare's check (see [sign-in](./browser-signin-and-checkout.md) Gotchas). Last driven 2026-11-19 on tree `70ca7763c6` (`origin/main`; the sign page, `sign-request.util.ts`, the handoff and wallet utilities, `handoff.mjs` and `desktop-sign.mjs` unchanged since `c7d4eccfac`), on a testnet lane warmed to `62,536.7 ▼ BTC-USD` with 250 bars and the console session locked. The six sign-page states read as below in one Playwright pass of fresh Chromium pages (`sign-kinds/sign-*.png`, `kinds.json`). `run sign` failed `desktop-sign-summary` (82 s, MetaMask 13.50.0, still no `issuedAt`). `hl` went through connect and two approveAgent returns to the `personal_sign` stall at `handoff.mjs:645` (197 s), as on 2026-11-16; `solana` was not run. Before that, driven 2026-11-18 on tree `c5bba6b889` (`origin/main`; the sign page, `sign-request.util.ts`, the handoff and wallet utilities, `handoff.mjs` and `desktop-sign.mjs` unchanged since `c7d4eccfac`), on a testnet lane warmed to `63,925.41 ▼ BTC-USD` with 250 bars and the console session locked. The six sign-page states read as below in fresh Chromium sessions (`sign-kinds/sign-*.png`); a hand-built `hl-approve-agent` request needs `agentName` `openmarket valid_until <ms>` no later than `issuedAt` plus the validity, or it reads `desktop-sign-invalid`. `run sign` failed `desktop-sign-summary` (71 s, MetaMask 13.50.0). `hl` returned connect and the first approveAgent, then stopped at the crossed-chain request (`handoff.mjs:317` from `:619`, 200 s), the 2026-11-06 stop rather than the `personal_sign` stall. Before that, driven 2026-11-16 on tree `6bfc742bc8` (`origin/main`; the sign page, `sign-request.util.ts`, the handoff and wallet utilities, `handoff.mjs` and `desktop-sign.mjs` unchanged since `c7d4eccfac`). The testnet lane was warmed to `64,888.24 ▼ BTC-USD` with 250 bars. The six sign-page states read as below in one Playwright pass of fresh Chromium pages (`sign-kinds/sign-*.png`, `kinds.json`). `run sign` failed `desktop-sign-summary` (79 s, MetaMask 13.50.0, still no `issuedAt`). `hl` went through connect and two approveAgent returns to the `personal_sign` stall at `handoff.mjs:645` (193 s). `solana` stopped at the Phantom pin (24 s). `d3a6f8a893` (after `c7d4eccfac`) opens the Agent trading arm card from four doors, the Hyperliquid wallet menu among them; no lane here reaches it. Before that, driven 2026-11-14 on tree `c7d4eccfac` (`origin/main`; the sign page, `sign-request.util.ts`, the handoff
and wallet utilities, `handoff.mjs` and `desktop-sign.mjs` unchanged), on a testnet lane warmed to `68,888.2 ▼ BTC-USD`
with 1 bar while the v2 streaming host did not resolve, with the console session locked, with the same results as
2026-11-13 on `963af59de1`: the six sign-page states in one Playwright pass of fresh Chromium pages
(`sign-kinds/sign-*.png`: the agent summary, expired, a truncated `r` invalid, "Transfer USDC" Spot to perps 25.5 and
Perps to spot 100, `1.2345678` invalid), `run sign` failing `desktop-sign-summary` (72 s, MetaMask 13.50.0;
`desktop-sign.mjs` still carries no `issuedAt`), `hl` once through connect and two approveAgent returns to the
`personal_sign` stall at `handoff.mjs:645` (211 s), and `solana` at the Phantom pin (21 s, "Phantom CRX is not the
pinned 26.32.0 build", `handoff.mjs:95`). Before that, driven 2026-11-12 on tree `74ccd3cdcc` (`origin/main`; the sign page, `sign-request.util.ts`, the
handoff and wallet utilities, `handoff.mjs` and `desktop-sign.mjs` unchanged since `c2c02b7b42`), on a testnet lane
warmed to `73,659.9 ▲ BTC-USD` with 250 bars and the console session unlocked, with the same results: the six sign-page
states in one Playwright pass of fresh Chromium pages (`chromium-pages/page-sign-*.png`), `run sign` failing
`desktop-sign-summary` (139 s, MetaMask 13.50.0), `hl` once to the `personal_sign` stall at `handoff.mjs:645` (205 s;
three `desktop: return`), and `solana` at the Phantom pin (42 s). Before that, driven 2026-11-10 on tree `c2c02b7b42` (`origin/main`; nothing on this path changed since `8bcd72f8f5`), with
the console session locked, with the same results as on 2026-11-07 to 2026-11-09: the six sign-page states by hand, `run sign` failing
`desktop-sign-summary` (72 s, MetaMask 13.50.0), `hl` once through the connect and two approveAgent round trips to the `personal_sign`
stall at `handoff.mjs:645` (204 s; three `desktop: external`, three `desktop: return`), and `solana` at the Phantom pin
(`handoff.mjs:95`, "Phantom CRX is not the pinned 26.32.0 build"). The testnet lane was warmed in Chromium to a `BTC - USD` title first. On 2026-11-07, with the
console session locked. By hand in Chromium on the dev lane, one state at a time through `about:blank`, a fresh
`hl-approve-agent` request drew the title, summary, origin and no-wallet rows, a day-old one `desktop-sign-expired`, a
truncated `r` `desktop-sign-invalid`, and the transfer kind "Transfer USDC" with "Spot to perps" or (`toPerp: false`)
"Perps to spot" and "25.5 USDC", while `1.2345678` drew `desktop-sign-invalid` in the same session. On a testnet lane
warmed in Chromium first (a `BTC - USD` title; the streaming host did not resolve), with the browser session closed
before each pack, `run sign` onboarded MetaMask 13.50.0 and failed `desktop-sign-summary` after 60 s as before (77 s in
all). The `hl` scenario ran once, 190 s: the connect and two approveAgent round trips went through (three `desktop:
external`, three `desktop: return`), then it timed out at the `personal_sign` request (`handoff.mjs:226` from 238 from
`hlScenario` at 645), `completed: false`. The `solana` scenario stopped at the Phantom pin in 19 s. On 2026-11-06, on
`8bcd72f8f5`, the one `hl` run stopped at the crossed-chain request instead (`handoff.mjs:317` from 619, 196 s). On 2026-11-05, on `bf1c9bac3c`, the sign page was proved by hand in Chromium, one state
at a time: a fresh `hl-approve-agent` request drew
`desktop-sign-page-title` "Authorize a trading key", the summary (key name, agent address, Valid until, Hyperliquid
Testnet, Account), `desktop-sign-origin` and `desktop-sign-no-wallet`; a day-old `issuedAt` drew `desktop-sign-expired`
"This signing request has expired"; a truncated `r` drew `desktop-sign-invalid` "This signing link isn't valid"; and the
`hl-usd-class-transfer` kind drew "Transfer USDC" with Transfer "Spot to perps", Amount "25.5 USDC", Network
"Hyperliquid Testnet" and Account (`toPerp: false` and `100` read "Perps to spot" and "100 USDC"), while an amount of
`1.2345678` drew `desktop-sign-invalid` (on 2026-11-05 only in a fresh browser session; see Gotchas). The `hl`
scenario ran twice, 153 s and 206 s. The first stopped on the very first request, the connect: one `desktop: external
.../desktop/sign?r=...`, then the sign page showed no MetaMask row for 90 s (`desktop-sign-wallet` filtered by
`MetaMask`, `signInBrowser` at `handoff.mjs:307` from `hlScenario` at 495). The lane log held `Failed to fetch
dynamically imported module` lines and a `[VUE_ROUTER_R0011] Unexpected error when starting the router` in that
window, about a minute after the pack made vite reload every open page on the lane (see the [index](./README.md)), so
read it as a page that never booted, not a wallet result; the cause is not isolated. The second went through the connect and two approveAgent round trips
(three `desktop: external`, three `desktop: return`) and then timed out at the `personal_sign` request (`timed out
waiting for the shell to hand the sign page to the browser`, `waitFor` at `handoff.mjs:226` from `nextSignPage` at 238
from `hlScenario` at 645), `completed: false`. On 2026-11-04 one run stopped on the crossed-chain request
(`handoff.mjs:317` from 619, the MetaMask row clicked and no return) and the next reached the `personal_sign` stop; on
2026-11-03 one stopped at the crossed-chain request's wallet row (`handoff.mjs:307`) and the next reached the same
stop. The `personal_sign` stop has repeated on every candle-lane run since 2026-10-27
(`7290d33d10`), at very different loads; its cause is the lane's own message (see Driving). The crossed-chain stop is not
isolated. A `waitForChart` stop (`handoff.mjs:230`) means the page never booted: on 2026-10-28, 2026-11-01 and the
first run of 2026-11-03 that was a dev lane with no candles or a cold vite (see the [index](./README.md)). The
sign-page lane and the `solana` scenario failed at their own preconditions again (see Driving).
The last fully green runs of the scripts as committed were 2026-10-12 (`hl` on `3a5f33b9a0`,
`solana` on `60e27509cc`, sign lane on `133c5af8ca`). Turn on trading, a relaunch with trading enabled, an order and the
1-click link are blocked on a signed-in OpenMarket account; the order also needs a funded testnet account.

## Sub-features

- `sign-page` the page decodes the request, shows its summary before any wallet (a trading key, a builder fee, a USDC
  transfer between spot and perps, a message, or a connect), signs, and returns; a tampered request offers no wallet,
  and an old one reads "This signing request has expired". Both dead ends are state pages with "Open the chart", a
  link to `/chart/` (live 2026-12-12, `18619218fb`, and 2026-12-11, `61e5181b22`).
- `sign-refusals` `rejected`, `wrong-account` and `wrong-chain` go back on the return URL and settle the app's call.
- `handoff-hl-connect` the registry's `desktop-handoff:browser` row connects through the page, and a relaunch
  restores it with no browser trip.
- `handoff-hl-approve` approveAgent signs through the page and recovers to the wallet's account.
- `handoff-personal-sign` `personal_sign` signs through the `evm-sign-message` kind (live 2026-12-27, `9ba696da18`). The page
  draws "Sign a message" with the whole message and the account. Only one message is allowed, the earned-Plus link
  (`buildEarnedPlusLinkMessage`: the title "OpenMarket: link Hyperliquid wallet", then User, Address, Issued and Nonce lines).
  Any other text fails in the app with `the sign page cannot read this request: unpinned-message`, and no browser opens.
- `handoff-solana` the Wallet Standard face connects and signs a link-proof message with a valid Ed25519 signature.
- `handoff-oneclick-link` the 1-click link step (`one-click-link-choose`, `one-click-link-wallet`) lists the handoff
  wallet among the wallets that sign messages, as the linked wallet only.

## How to get to it (user POV)

- In the Link Hyperliquid sheet choose Sign in your browser. The browser opens OpenMarket's sign page; choose your
  wallet, approve, and allow the browser to open OpenMarket.

## Driving it with control-kiyotaka-desktop

Preconditions:

- `control-kiyotaka-desktop lane up --testnet`, then `doctor` exit `0`, or red on its backend line alone (2026-12-25: both
  wallet lanes got as far as on a healthy night).
- No OpenMarket bundle on disk outside this checkout's `desktop/dist-app/`.
- The pinned MetaMask zip and Phantom CRX download once into `node_modules/.cache/desktop-sign/` and
  `node_modules/.cache/desktop-handoff/`, checked by sha256.

- **Sign page by hand.** Build `hl-approve-agent` requests with `kind`, `id`, `issuedAt: Date.now()`, the signing
  account's `address`, an `agentAddress`, a `nonce` (the `issuedAt` works), an `agentName` of
  `openmarket valid_until <ms>`, `hyperliquidChain: 'Testnet'` and `signatureChainId: '0x1'`, base64url the JSON, and
  open `http://127.0.0.1:<port>/chart/desktop/sign?r=<b64>` with `control-kiyotaka-desktop browser`. A fresh request shows
  `desktop-sign-page-title` "Authorize a trading key", `desktop-sign-summary` (key name, agent address, Valid until,
  network), `desktop-sign-origin`, and with no extension `desktop-sign-no-wallet`. `issuedAt` a day old shows
  `desktop-sign-expired`; a truncated `r` shows `desktop-sign-invalid`. No wallet is asked in any of these. A request
  missing any declared field reads `desktop-sign-invalid`, the expired one included (2026-11-12: built without
  `address`, the fresh and the day-old request both read invalid), and the `valid_until` ms may sit at most 180 days
  past `issuedAt` (`HL_AGENT_VALIDITY_MS`, `sign-request.util.ts` `agentName`).
- **The transfer kind by hand.** Build `{ kind: 'hl-usd-class-transfer', id, issuedAt: Date.now(), address, amount:
  '25.5', toPerp: true, nonce: issuedAt, hyperliquidChain: 'Testnet', signatureChainId: '0x1' }` the same way. It
  shows `desktop-sign-page-title` "Transfer USDC" and `desktop-sign-summary` with Transfer "Spot to perps", Amount
  "25.5 USDC", Network "Hyperliquid Testnet" and Account; `toPerp: false` reads "Perps to spot". An amount the trading
  store would not write (`'1.2345678'`, seven fraction digits) shows `desktop-sign-invalid`. The page draws these on
  any lane; the request's `hyperliquidChain` names the network.
- **Re-front before each read.** agent-browser's tab drifts to hidden and the boot splash waits on
  `requestAnimationFrame`, so a read that finds `#skeleton-loader` still present after a minute is the hidden tab, not
  the page. Run `browser --session <s> tab t1` before every poll (on 2026-11-01 the expired state read empty for 60 s
  on the first pass and after two polls once re-fronted).
- **Sign page lane.** `control-kiyotaka-desktop run sign <dir>` signs with MetaMask, 14 checks, among them
  `the signature recovers to the requested account` and `a tampered request raises no MetaMask prompt`. On 2026-10-27
  and again on every run to 2026-11-04 it onboarded MetaMask (13.50.0) and then failed `desktop-sign-summary` after
  60 s:
  `qa/tests/e2e/desktop-sign.mjs` builds its request with no `issuedAt`, which
  `src/utility/desktop/sign-request.util.ts` rejects, so the page shows `desktop-sign-invalid`. That is a product-lane
  gap, proved 2026-12-27 on `9ba696da18`: a scratch copy beside the script with `issuedAt: Date.now()` added under the
  request's `nonce` passed 13 of 14 in 55 s. Pass it `--base http://127.0.0.1:<port>/chart/`, with the `/chart/`. The one red,
  `the navigation and the fallback link are the same URL`, is a second lane gap: it reads an `href` from
  `desktop-sign-return`, which is a button on purpose, so the return URL cannot be copied.
- **EIP-1193 face.** `control-kiyotaka-desktop run handoff <dir> hl`. The shell logs
  `desktop: external http://127.0.0.1:<port>/chart/desktop/sign?r=...` for each request and `desktop: return <id>`
  for each answer. When green, all 16 checks pass, among them `pageHandsBackWrongChain`, `refusalSettlesAtOnce`,
  `personalSignatureRecoversToOwner`, and the silent relaunch with no `desktop: external` line. As it stands the lane
  cannot get there, for two reasons in `handoff.mjs`:
  - `waitForChart` (`:231`) waits for the engine's hidden first canvas (see the [index](./README.md) Driving conventions).
  - The `personal_sign` step (`:635`) signs a made-up message ("OpenMarket earned Plus wallet link", with a `Lane` line). The app
    refuses it before any browser opens, and the lane does not read that answer: it waits and reports `timed out waiting for
    the shell to hand the sign page to the browser` at `:645`. This is where every run that got that far has stopped since 2026-10-27.

  Until the script is fixed, run a scratch copy beside it with `canvas:visible` and a message from
  `buildEarnedPlusLinkMessage` (`src/utility/hyperliquid/earned-plus-message.util.ts`, imported in the page by its dev-server
  URL): 16 of 16 in 227 s on 2026-12-27, `9ba696da18`. Start it with `OPENMARKET_DESKTOP_URL` set to the lane's `/chart/`.
- **Other stops seen in `hl`.** The crossed-chain request (`handoff.mjs:317` from 619, the MetaMask row clicked and no return)
  stopped runs on 2026-11-04, 2026-11-06, 2026-11-18 and 2026-12-25 and passed on the others; its cause is not isolated, so run
  again. A `waitForChart` stop, or no MetaMask row on the connect page (`:307` from 495), is a page that never booted: a
  cold vite, a lane with no candles, or a page that a pack reloaded. Warm the lane (see the [index](./README.md)) and run again.
- **Wallet Standard face.** `control-kiyotaka-desktop run handoff <dir> solana`. When green, all 7 checks pass; the
  wallet's features are exactly `solana:signMessage`, `standard:connect` and `standard:events`. On every run from
  2026-10-27 to 2026-11-05 it stopped at `Phantom CRX is not the pinned 26.32.0 build` (`handoff.mjs:95`). A new pin will not
  be enough: its message (`:772`, "OpenMarket 1-click wallet link") does not match the pinned link proof either
  (`ONE_CLICK_LINK_PROOF` in `sign-request.util.ts`), so expect the same refusal (source-read 2026-12-27).
- **Proof.** The lane summaries and their PNGs, among them `unit-09-handoff-prompt.png` and
  `unit-09-oneclick-signmessage.png`; for the hand drive, one frame per state plus the testids read.

## Gotchas

- The lanes replace the system browser with Playwright Chromiums carrying real extensions on seeds made for the run.
  Seeds and passwords live only in the lane process; the profiles are deleted on exit. Never copy a lane screenshot
  that shows a seed.
- The `hl` scenario drives the face through the app's own modules imported by their dev-server URLs, which works only
  on a dev lane. It proves the provider, the bridge, the round trip and the venue boundary, not the Turn on trading
  button.
- MetaMask 13.50 draws dapp prompts in its side panel, which Playwright does not expose; the lane opens the pending
  prompt's route in a tab. The signature is still MetaMask's own.
- The Phantom pin ages: the Web Store serves only the current build, so a fresh machine fails the sha256 check until
  the pin is bumped. Onboarding stops before Phantom's username screen, which would register a name with Phantom.
- A closed browser tab sends nothing back. The app's sign budget is the backstop for a sign request, and the caller's
  connect budget for a connect.
- `docs/features/desktop/desktop-shell.md`'s request-kind table and its `eth_signTypedData_v4` row (around lines 250
  to 260 and 401) still name five kinds and two typed-data types; `hl-usd-class-transfer` and
  `HyperliquidTransaction:UsdClassTransfer` are described in `docs/features/hyperliquid/account-panel.md` (around line
  914) instead. The product doc is stale there; this guide follows the source.
- The transfer's door in the app is the Balances sheet's Transfer (`hl-balances-transfer`, `hl-transfer-amount`,
  `hl-transfer-max`), signed-in with trading on, so the trip from the shell to the page is pending; only the page's
  states are proved. Since `49461bebcd` (2026-11-02's tree) the Balances tab withholds Transfer for a wallet in
  Hyperliquid's unified account or portfolio margin mode (the venue refuses `usdClassTransfer` there), so a
  signed-in drive of that trip needs a wallet in the default mode.
- A long-lived browser session can stop booting pages. On 2026-11-05 the session kept open across two packs drew five
  sign states, then sat on `#skeleton-loader` for the bad-amount request for two minutes with the tab visible, twice;
  the body read "Startup is taking longer than expected" and the console held `Failed to fetch dynamically imported
  module`. `browser close`, a fresh session warmed on `/chart/` and the same URL drew `desktop-sign-invalid` at once.
  The cause is not isolated. Read a stuck page in a long-lived session as the session, not the sign page.
