# Links and menu

A top-level navigation stays in the window only for an https `/chart/` page on the channel's own host (or the dev
lane's origin), any https page on `accounts.google.com` or `x.com`, and the `/api/v1/auth-v2/` sign-in routes on the
chart host; `/chart/desktop/sign` always leaves. A `window.open` of a `/chart/` page navigates the window in place;
any other `window.open` and any other navigation goes to the system browser, and only https, http and mailto reach it.
The native menu carries app (File on Windows and Linux), edit, view and window menus. View holds Back, Forward and
Return to OpenMarket plus reload and zoom; the app menu holds Check for Updates, which becomes Restart to Update.
Since `a2c0975b7b` a reload, Return to OpenMarket and Restart to Update ask first while the page holds a trading
session (see [leave guard](./leave-guard.md)).
There is no Developer menu and no Switch Channel in any build since 0.1.0-beta.6 (`desktop/src/main/menu.ts`,
`desktop/src/main/channels.ts`), and `launch.mjs` has no `channel` scenario. A right-click on a field gives a native
edit menu, downloads save to Downloads without a prompt, and only chart pages hold permissions (clipboard-read and the
microphone are asked once and remembered). Live verification pending since this file's last green run: the `links`
scenario was last green 2026-10-12 on `6e93464b59`. It has failed at its first click, before any check, on every run from 2026-10-27 to 2026-11-26. On 2026-11-27 on `78e0c2f534` it passed 15 of 15 with `window` (147 s), and that green is not a fix: the production chart had no candles yet ("Loading chart...", then "Your network is slow" in `unit-02-external-link.png`), so the guest signup prompt never rose and the watermark click went through (`desktop: external https://percept.one/`, `dismissedGuestTip` false). A scratch launch of the same shell on production eight minutes later drew candles under the prompt, which is still there, so read the next green against its frames before calling the gap closed. On 2026-11-28 on `511ce25e50` (`desktop/`, `launch.mjs` and `GuestSignupPromptDialog.vue` unchanged) the first launch drew candles (`unit-01-chart.png`, `59,769.09` on the ticker) and the lane went red again with `window` (170 s), at `launch.mjs:237`, the same `dialog-style dialog-overlay backdrop-dim` interception, so the 2026-11-27 green was the empty chart. The same night the scratch mirror that closes the guest signup prompt first passed 15 of 15 in 52 s on production (`closedSignupPrompt` true, `dismissedGuestTip` false, `https://percept.one/` recorded; the frame shows candles and the watermark with the prompt gone); this copy is all of `launch.mjs` with the one step added, so it also ran `darwinSecondInstanceReopens`. Earlier runs (again 2026-11-26 on `1d1a3e1410`, 180 s with `window` in one run, at `launch.mjs:237`, the same `dialog-style dialog-overlay backdrop-dim` interception of the watermark click; again 2026-11-25 on `ec531568de`, 168 s with `window` in one run, at `launch.mjs:237`, the same `dialog-style dialog-overlay backdrop-dim` interception of the watermark click; the scratch mirror was not re-run; and 2026-11-24 on `5a11c4970d`, 63 s, at `launch.mjs:237`, the guest signup prompt's `backdrop-dim` overlay intercepting the watermark click; the scratch mirror was not re-run that night), under high and low machine load and on a locked and an unlocked console; the last was
2026-11-21 on tree `92f4a841ef` (`origin/main`; `launch.mjs` gained only the `leave` scenario, three lines above the
click, and `GuestSignupPromptDialog.vue` is unchanged), run on its own (65 s on the locked console), with the same
`dialog-style dialog-overlay backdrop-dim` interception, now at `launch.mjs:237`. The same night the scratch drive that
closes the guest signup prompt first passed 14 of 14 again on that tree in 28 s (production chart,
`58,151.05 ▼ BTC-USD`; `links-scratch-external-link.png` shows the chart and its watermark with the prompt gone), so the
link policy, the menu and the close-then-activate lifecycle hold and the lane's red is still its missing step. Before
that, 2026-11-20 on tree `cf9dbea566` (`origin/main`; `launch.mjs` and `GuestSignupPromptDialog.vue` unchanged), run on its own
(63 s on the locked console), with the same `dialog-style dialog-overlay backdrop-dim` interception at `launch.mjs:234`.
The same night a scratch drive that mirrors the scenario and closes the guest signup prompt before the click passed 14
of 14 on that tree (see Driving): the link policy, the menu and the macOS close-then-activate lifecycle work, and the
lane's red is its missing step. That is the first live proof of the link policy since 2026-10-12; it is a scratch
drive, not the lane. Before that,
2026-11-19 on tree `70ca7763c6` (`origin/main`; `launch.mjs` and `GuestSignupPromptDialog.vue` unchanged), in the combined
`run launch ... window links` on the locked console (167 s), the same `dialog-style dialog-overlay backdrop-dim`
interception at `launch.mjs:234` over `chart-watermark-link`, which again lost the `window` summary. Before that,
2026-11-18 on tree `c5bba6b889` (`origin/main`; `launch.mjs` and `GuestSignupPromptDialog.vue` unchanged), in the combined
`run launch ... window links` on the locked console, which threw at `launch.mjs:234` with the same interception and so
printed no `window` summary either; run `window` on its own to read it. Before that,
2026-11-17 on tree `eb485636f1` (`origin/main`; `launch.mjs` and `GuestSignupPromptDialog.vue` unchanged), run on its own
(63 s on the locked console), with the same `dialog-style dialog-overlay backdrop-dim` interception at
`launch.mjs:234`. Before that, 2026-11-16 on tree `6bfc742bc8`, in the combined `run launch ... window links`
(92 s on the unlocked console), the same interception. Before that,
2026-11-14 on tree `c7d4eccfac` (`origin/main`; `launch.mjs` and `GuestSignupPromptDialog.vue` unchanged), in the
SKILL.md's combined `run launch ... window links` (185 s on the locked console at a load average of 5 to 7), the same
interception at `launch.mjs:234`, which again lost the `window` summary; on 2026-11-13 on `963af59de1` the same combined
run took 166 s; on
2026-11-12 on tree `74ccd3cdcc`, 104 s at a load average of 14 to 16, run on its own, with the same
`dialog-style dialog-overlay backdrop-dim` interception at `launch.mjs:234`; on 2026-11-10 on `c2c02b7b42`, 63 s, run on its own (on 2026-11-08 a combined `run launch ... window links crash`, and on 2026-11-10 the SKILL.md's own `run launch ... window links`, lost the `window` summary to this throw
and the 2026-11-08 one never reached `crash`, so run each scenario on its own): `locator.click: Timeout 30000ms exceeded` at `launch.mjs:234` (`:230` before the crash lane's lines), after `desktop: loaded
https://openmarket.xyz/chart/`, with the `dialog-style dialog-overlay backdrop-dim` element "intercepts pointer
events" over `chart-watermark-link`. That overlay is the guest signup prompt ("See what moves price.", Join for free;
`src/components/dialogs/guest-prompt/GuestSignupPromptDialog.vue`, `guestPrompt.*`, closed by
`guest-signup-modal-close-btn`), not the first-run onboarding: `FirstRunOnboarding.vue` never starts for a guest
(`firstRunStartBlocker`, `src/components/onboarding/first-run-handoff.ts`). On 2026-11-04 the same prompt showed
over the returns frame in the shell and in Chromium on the dev lane. It is a product-lane gap, not load: `launch.mjs`
clicks "Got it" on the "Draw by holding" tip and waits up to 10 s for `.dialog-overlay` to detach (`launch.mjs:226`,
`:231`; `:223` and `:228` before the leave lane's lines), then clicks the watermark (`:237`) without closing this prompt.
That "Got it" no longer exists on a computer: since the tip became a design-system dialog (`aa2160eaca` on `main`
2026-12-16, on production since `99a1c8dc2f` on 2026-12-17) it closes by its header X, `ink-tutorial-close`, and only
the phone sheet keeps `ink-tutorial-got-it` (`src/components/chart/InkTutorialDialog.vue`). The lane's 15 s click finds
no button and leaves the tip over the chart (source and live, 2026-12-20). `launch.mjs` changed between `bf1c9bac3c` and `8bcd72f8f5` only to add the `crash` scenario, and
`GuestSignupPromptDialog.vue` and `src/composables/dialogs/useGuestSignupPrompt.ts` did not change between `8436920004`
and `27fb2d4621`.
The context menu and the chart CSV download were last driven live by the gaps lane's guest rows (see
[Electron gaps](./electron-gaps.md)); since `12906d4136` a field on the chart page gets the native edit menu too (only
the plot, `#main-chart`, cancels the event).
The permission prompts, a download collision or failure, mouse side buttons and the Windows and Linux menus are proved
by unit tests only.

## Sub-features

- `links-external` a link or navigation off the allowlist opens in the system browser and the window stays put.
- `links-window-open` a `window.open` of a `/chart/` page navigates in place; any other URL leaves the window. The sign
  page's rule is a prefix, so every address under `/chart/desktop/sign` leaves too: Connect Discord uses
  `/chart/desktop/sign/discord` for that (`754f2671d2`). Live 2026-12-24 on `f8c62fa04d` (scratch drive on production): a
  `window.open` and an in-page navigation to it each logged `desktop: external` and left the window on `/chart/`, while
  `/chart/connect/discord` stayed in the window. The same again every night to 2026-12-29, `237cbe6499`.
- `links-website-doors` the chart's doors to the website and the docs leave for the system browser, with the window left on
  the chart. Super Search "What's new in wrun" (`super-search-result-featureCommands:wrun-whats-new-btn`, `79a239fa46`)
  opens `https://openmarket.xyz/wrun/reference/release-notes` for a guest. Since `70400d8c9b` (on production as `efcb7c160b`)
  a signed-in person gets the script editor's own "New in wrun" page in the window instead (`src/utility/wrun/open-wrun-news.util.ts`),
  whose "Learn more" links (`wrun-news-learn-<anchor>`, `wrun-news-earlier`) are the ones that leave; that page is
  source-read only (2026-12-26). The Integrations door
  opens `https://openmarket.xyz/integrations` for a guest, and Settings > Connections has "Add to server"
  (`https://openmarket.xyz/discord/add`, `src/utility/integrations/integrations.util.ts`, flag `integrations`). Since
  `dc37aee901` (on production as `c6b6808d0e`) the server can turn that flag on for guests too, a moment after the first chart paint
  (`askGuestLaunchFlags`), so the row can appear in a guest's Products menu with no release. Live
  every night from 2026-12-25, `27d9246f9e`, to 2026-12-29, `237cbe6499` (scratch drive on production as a guest): the search row pressed with Enter, and the two Integrations
  addresses by `window.open`; each logged `desktop: external`. The Integrations rows themselves were not pressed: the
  flag reads off for a guest unless minted.
- `links-visual-frame` a dashboard's custom visual (the author's own HTML in a locked frame,
  `src/dashboards/visual/visual-document.ts`) cannot leave the window or reach the browser. The shell guards only the top
  page's navigations, so the frame's own sandbox and policy hold it. Live every night from 2026-12-25, `27d9246f9e`, to 2026-12-29, `237cbe6499` (scratch drive on
  production): the product's own `visualProbe()` text, wrapped as the app wraps it, read "blocked" for `fetch`, an image,
  `parent.document`, `localStorage`, `window.open` and `top.location`; its Leave button left the frame at `about:blank`,
  nothing reached `openExternal`, and the chart stayed. A real dashboard needs a signed-in account with the flag
  `wrun-dashboards` on and was not opened.
- `links-ctrader-end` a person who had linked cTrader gets one card, "cTrader trading has ended" with "What
  happened" (`ctrader-end-notice`, `src/components/ctrader/CTraderEndNotice.vue`). Since `c204454979` (on production as
  `d1291298bd`) it is owed to a browser that still holds the old lane's mark and also to every account the server lists (flag
  `ctrader-ended-notice`), so it can show in an app that never linked cTrader. It
  opens a statement (`ctrader-end-dialog`) whose two links leave for the system browser with the chart in place; Got it
  or the X clears the lane's marks and writes `kiyo.notice.ctrader-end.closed:<account id>`, and the card does not come back for that account. A
  guest's profile with no mark never sees it. Until 2027-01-05 the Brokers list also holds a muted cTrader row whose
  "What happened" (`trading-hub-ctrader-what-happened`) opens the same statement (source-read; a guest finds no Brokers row in Super
  Search). Live 2026-12-27 on `9ba696da18`, 2026-12-28 and 2026-12-29 on `237cbe6499` (scratch drive on production, the mark `kiyo.ctrader.session` written by
  hand); a profile that really linked cTrader and a listed account were not available.
- `links-connect-ai` "Connect your AI" (the bottom bar's `footer-agents-btn`, Super Search, and the release window's
  `release-connect`; `7e92f1677c` and `d30066e74a` on production) hands a chat app to the system browser. Claude's app
  copies an address and opens `https://claude.ai/customize/connectors`, ChatGPT copies a sentence and opens our plugin page
  on `chatgpt.com`, and a connected Claude's "Open Claude" opens `https://claude.ai/new`
  (`src/components/dialogs/ConnectAgentDialog.vue`, `src/constants/agent-connect.constants.ts`). **"Set up manually"
  (`connect-agent-manual-link`, under Other) and "Manage" (`connect-agent-manage-link`) replace the chart in the shell
  (product gap).** The web app gives both a new tab, the first so that the wait for the AI runs on beside it, but they are `/chart/console/agents`
  pages, which the shell loads in its only window, so the chart, the dialog and its wait are gone until Back. Live
  2026-12-29 on `237cbe6499` (scratch drives on production `d30066e74a` as a guest): the three chat-app addresses by `window.open` each logged `desktop:
  external` with the chart in place; a new-tab link to `/chart/console/agents` replaced the document in the one window (a guest lands on the
  console's Pricing page), and View, Back brought the priced chart back; `?whatsnew=latest` opened the release window
  (`ai-release`) and its Connect your AI asked a guest to sign in. The bottom bar shows a guest no button. The dialog itself,
  its copies and both links' own press are live verification pending: they need a signed-in account.
- `links-market-address` a market link from our bots (`/chart/?symbol=ETHUSDT&fresh=1`, `src/router/guards/chart-symbol-link.guard.ts`)
  loaded in the shell's window opens that market and drops both words from the address. Live 2026-12-29 on `237cbe6499`
  (scratch drive on production, a guest: `1,553.22 ▲ ETHUSDT` in 4 s on `/chart/`). Signed in, `fresh=1` opens a temporary
  chart instead of the last layout (source-read). Such a link pressed in Discord or Telegram opens the browser, not the app.
- `links-telegram` Connect Telegram needs no address of its own in the shell, unlike Discord: the link is finished in
  Telegram, so the window starts it and goes on asking (`src/composables/useTelegramConnection.ts`, `3ee7d834e0`, on
  production as `3dbd063329` since 2026-12-28; contract `docs/features/account/telegram-connect.md`). The press opens the one-time `https://t.me/...`
  address in the system browser and asks for no empty tab. "Add to group" in Settings, Connections
  (`connections-telegram-add-btn`) opens `https://openmarket.xyz/telegram/add`, and `/chart/connect/telegram`, where the bot's own
  Connect button lands, is a `/chart/` page, so it stays in the window: opened there as a guest it
  went to the sign-in page with `redirect=/connect/telegram` (live 2026-12-29). Signed in, the page now asks first
  (`connect-telegram-open`, "Open Telegram"), then waits (`connect-telegram-waiting`) with `connect-telegram-open-again` and
  `connect-telegram-copy` (`d2f0f11d71`, on production as `d109ed16ec`, source-read). The shell's half is live 2026-12-28 and 2026-12-29 on `237cbe6499` (scratch drive on production,
  made-up addresses, 5 of 5): a `window.open` and a new-tab link to `t.me` and the add address each logged
  `desktop: external` with the chart in place, and an empty tab was refused. "Back to Telegram" on the connect page
  (`connect-telegram-back`) is still a same-tab link, and a link like it raised the 4 s blank (`links-refused-blank`). `useTelegramConnection.spec.ts` holds
  the address against the shell's own link policy and passed on `93419404a9`. The real press, the wait, the page's signed-in states and Post
  to Telegram are live verification pending: they need a signed-in account with the flag `telegram-bot`.
- `links-article-guest` **a public article opened in the shell by a guest leaves a dead page behind (product gap).** Since `e2bd17140c`
  (on production as `e2aed1abfe`) an article or Collection address (`/chart/home/article/<id>`, `/chart/home/collection/<id>`)
  opens `ArticleGuestPage.vue` for anyone without Home. When the server says the article is not public, and for every
  Collection, the page asks to sign in, with "Open the chart" under it, and nothing leaves the window. When the article is
  public the page sends itself to `https://openmarket.xyz/api/v1/share/article/<id>/-`. The shell opens that in the system
  browser and keeps the window where it is, so the page blanks for the 4 s below and then reads "Loading the article" with
  no button and no bar for as long as it was watched (12 s). View's Return to OpenMarket and Back each led back to the
  priced chart. Live every night from 2026-12-26, `66d0505d53`, to 2026-12-29, `237cbe6499` (scratch drive on production as a guest, the server's
  `card.json` answer stubbed both ways, a made-up id). A real public article, and a signed-in account without the Home flag, were not driven.
- `links-refused-blank` **a refused in-page navigation blanks the page for four seconds (product gap).** When the page
  itself goes to an address the shell sends out (`location.href`, `location.assign`, a same-tab anchor), the web app's
  unload veil (`index.html`, `kiyotaka-unloading` on `<html>`, set on `beforeunload`) covers the page in its plain
  background, and since the page never leaves, only the veil's 4 s timer takes it off. A `window.open` raises no veil.
  Live 2026-12-29 on `237cbe6499` (scratch drive on production): 4006 ms for `location.href` and 4003 ms for an anchor, none for
  `window.open` (4001 to 4024 ms from 2026-12-24 to 2026-12-28); the chart was back after it. Who does it without asking for the shell, source-read: the Sharing window's
  Connect Discord (`useVendorConnection.ts`, `FirstRunPage.vue`), Back to Telegram on the connect page (`links-telegram`), the public article above (`links-article-guest`, live), the marketplace's redirect checkout
  (`EmbeddedCheckoutDialog.vue`), and Connect Discord in Settings on a chart older than `754f2671d2`.
- `links-signin-routes` the auth-v2 sign-in routes stay in the window; Google and X sign-in started by the page leave
  for the browser (see [browser sign-in](./browser-signin-and-checkout.md)).
- `menu-items` the menus, their ids (`app`, `edit`, `view`, `window`) and the macOS close-then-activate lifecycle.
  View also holds Reload, Force Reload, Actual Size, Zoom In, Zoom Out and Toggle Full Screen (`desktop/src/main/menu.ts`
  item ids `reload`, `force-reload`, `reset-zoom`, `zoom-in`, `zoom-out`, `fullscreen`); the `links` lane reads only
  `menuTop` and `noDeveloperItems`, so those items are source-read, not driven (2026-11-02). On 2026-11-20, and again
  on 2026-11-21 on `92f4a841ef`, a scratch drive read the View menu's item ids from the running shell: `back`, `forward`, `home`, `reload`,
  `force-reload`, `reset-zoom`, `zoom-in`, `zoom-out` and `fullscreen`; it clicked none of them. On 2026-12-16 on
  `435636987f` a scratch drive clicked them on a stub page: `reload` and `force-reload` each asked the server once more
  (the second with `cache-control: no-cache`; on the real chart `reload` can open a version kept on the device and only
  `force-reload` takes the newest, see [launch](./shell-launch-and-window.md) `launch-held-version`), `zoom-in` and `zoom-out` moved the page's zoom level by 0.5 and
  `reset-zoom` took it back to 0. `fullscreen` was not clicked.
- `menu-history` View, Back (Cmd+[ or Alt+Left), Forward and Return to OpenMarket, plus mouse side buttons on Windows
  and Linux. Live 2026-12-16 on `435636987f` (scratch drive on production, the items clicked from the main process):
  from `/chart/etfs` Back landed on `/chart/world/japan`, Forward on `/chart/etfs` and Return to OpenMarket on
  `/chart/`, which drew candles again. The shortcuts and side buttons are undriven.
- `links-root-address` a World, ETF, Calendar, Screener, Home or plans page stays under `/chart/` in the shell, where a browser tab on
  `openmarket.xyz` shows it at the host root (`/world`, `/etfs`, `/calendar`, `/screener`, `/heatmap`, `/home`, and since `ae883e3e11` `/pricing`). The page keeps the base because it finds
  `window.openmarketDesktop` (`src/router/home-address-host.ts` `insideAppWindow`); the link policy counts only
  `/chart/` as the app, so a `window.open` of the root form goes to the system browser. Live 2026-12-16 on `435636987f`
  as a guest on production for World, a country page and ETFs, 2026-12-17 on `a3d2fa60f4` for a fund's page (`/chart/etfs/IVV`, its root form leaving for the browser), and for `https://openmarket.xyz/world` leaving,
  2026-12-18 on `e807755591` for the Calendar (`/chart/calendar` and `/chart/calendar/earnings` stayed, with the
  week's events; a `window.open` of `https://openmarket.xyz/calendar` and an in-window move to
  `https://openmarket.xyz/calendar?country=us` each logged `desktop: external` and left the window on its page, 6 of
  6), and 2026-12-19 on `1933c0df9f` for the Screener (`5645e4378b`, on production as `b488f3ba18`): as a guest,
  `/chart/screener/etfs?q=gold` stayed under `/chart/` with the ETF table ("102 of 5,859 ETFs"), `/chart/heatmap/coins`
  ended on the chart home `/chart/` with candles because the Screener's markets flag is dark for a guest
  (`src/router/guards/screener-page.guard.ts`; only the ETF table opens dark), and a `window.open` of
  `https://openmarket.xyz/screener/etfs` and an in-window move to `https://openmarket.xyz/heatmap/coins` each logged
  `desktop: external` and left the window where it was, 6 of 6; and 2026-12-22 on `38b24349f1` for the plans page (on
  production as `0d3815e0b7`): as a guest, the top bar's plans door (`nav-plans-door`) opened its menu (`plans-menu`:
  Plus, Max, Compare plans), Compare plans landed in place on `/chart/plans`, `/chart/pricing` stayed under `/chart/`
  with both plans and their prices, and a `window.open` of `https://openmarket.xyz/pricing` and an in-window move to
  `https://openmarket.xyz/pricing?from=nav` each logged `desktop: external` and left the window where it was. Since `41ad78a27b` (on production as `064aa38ce2`)
  that door opens a dialog instead of the menu. Live 2026-12-23 on `be62323078`, as a guest on production:
  `nav-plans-door` opened the plans dialog over the chart (Plus and Max tiles with prices, Monthly or Annual, "Get Plus",
  Compare plans, Not now), Compare plans landed in place on `/chart/plans`, and "Get Plus" closed the dialog and raised
  the sign-in card under "Purchases", with nothing sent to the browser. The Screener's new chart view (`72172c934b`)
  keeps the rule: `/chart/screener/etfs/chart` stayed, showing the ETF table to a guest because the markets flag is dark,
  `/chart/screener/stocks/chart` ended on the chart home for the same reason, and a `window.open` of
  `https://openmarket.xyz/screener/etfs/chart` left for the browser. A Home page needs a signed-in account and is live verification pending.
- `links-blank-tab` a `window.open('', '_blank')`, or the `about:blank` popup form, returns null: the shell denies every
  new window, and `about:blank` is not an address it hands to the browser. A web flow that opens the tab first, inside
  the click, and fills it in later must handle null or take its own path in the shell. Live 2026-12-17 on `a3d2fa60f4`
  (scratch drive on production, 10 of 10 with the fund page below). Who does it on that tree, source-read: Wrapped's
  "Post on X" (`WrappedStory.vue` `postOnX`) returns with no message, so the button does nothing in the app, a product
  gap (behind `charts-wrapped` on `main` and, since `d246b6d015` on 2026-12-18, on `origin/production`; since
  `4eb96b0efd` the tab it would send goes to `x.com/intent/tweet?text=` with a `share.openmarket.xyz` link, source-read
  2026-12-19 on `1933c0df9f`, still after the null return); Synoptic's checkout (`SynopticStreamPage.vue` `startCheckout`) ends in its `POPUP_BLOCKED` line, whose link
  leaves for the browser; the NinjaTrader link takes the system browser in a packaged app; a clan owner's Stripe
  pages ask `isDesktopShell` first and go straight to the browser (`clan-paid.ts` `openClanStripeTab`, `52cefc2f05`, source-read
  2026-12-26); a Board layout
  applies in the same window; the phone chat's share sheet never mounts here. Wrapped's copy and download buttons use
  no tab.
- `in-window-context-menu` undo, redo, cut, copy, paste and select all on a field, the chart page's fields included
  since `12906d4136`; Copy on selected text; on the plot, the app's own menu and no native one.
- `in-window-downloads` silent save to Downloads, `name (1).ext` on a collision, an error dialog on a failure.
- `in-window-permissions` notifications and fullscreen granted silently; clipboard-read and microphone asked once
  ("OpenMarket remembers your answer."); camera and everything else denied.

## How to get to it (user POV)

- Click the chart watermark's link, a docs link or a share link. The browser opens it; the app stays on the chart.
- Use Cmd+Q, copy and paste, zoom, full screen, and Back or Forward from the menus.
- Right-click in a text field, download a CSV or a screenshot, or paste into the chart.

## Driving it with control-kiyotaka-desktop

Preconditions:

- `control-kiyotaka-desktop doctor --prod` exit `0`. The scenario loads production and needs no lane.

- **Links and menu.** Run `control-kiyotaka-desktop run launch <dir> links`. When green, the shell logs
  `desktop: external https://percept.one/`, `desktop: external https://percept.one/?from=navigation` and
  `desktop: external https://openmarket.xyz/wrun`; the chart's `window.open` no longer logs an external line, because
  it lands in place on `https://openmarket.xyz/chart/?from=window-open`. Its checks are `menuTop`,
  `noDeveloperItems`, `clickStayedOnChart`, `clickOneExternalLine`, `clickOpenedInBrowser`, `clickNoNewWindow`,
  `navigationStayedOnChart`, `navigationOpenedInBrowser`, `windowOpenDocs`, `windowOpenSign`,
  `windowOpenChartInPlace`, `updateCheckSkippedUnpackaged`, `darwinStaysOpenWithNoWindow`,
  `darwinSecondInstanceReopens` and `darwinActivateReopens`. It saves `unit-02-external-link.png`.
- **Known red since 2026-10-27 (last 2026-12-29, `237cbe6499`, 65 s at its canvas wait, the scratch mirror 15 of 15 in 64 s on its first run; 2026-12-24, `f8c62fa04d`, 67 s at its canvas wait, `launch.mjs:102`, before the overlay step, the scratch mirror 15 of 15 in 63 s on its first run; 2026-12-23, `be62323078`, 66 s at its canvas wait, before the overlay step, the scratch mirror 15 of 15 in 63 s on its first run; 2026-12-22, `38b24349f1`, 67 s at its canvas wait, `launch.mjs:102`, before the overlay step, the scratch mirror that closes the tip by `ink-tutorial-close` 15 of 15 in 74 s on its first run; 2026-12-21, `bf2f6b1f7b`, 64 s on its own at its canvas wait, `launch.mjs:102`, before the overlay step, the scratch mirror that closes the tip by `ink-tutorial-close` 15 of 15 in 66 s on its first run; 2026-12-20, `05209501ae`, 65 s on its own at its canvas wait, the scratch mirror 15 of 15 in 67 s on its fourth run, after three red runs that still clicked the retired "Got it"; 2026-12-19, `1933c0df9f`, 67 s on its own at its canvas wait, `launch.mjs:102`, before the overlay step, the looping scratch mirror 15 of 15 in 37 s on its first run; 2026-12-18, `e807755591`, 62 s on its own at its canvas wait, `launch.mjs:102`, before the overlay step, the scratch mirror 15 of 15 in 31 s on its second run; 2026-12-17, `a3d2fa60f4`, 67 s on its own at `launch.mjs:237`, the scratch mirror 15 of 15 in 40 s the same night; 2026-12-16, `435636987f`, 64 s on its own at `launch.mjs:237`; 2026-12-15, `5bb4b10984`, 76 s on its own at `launch.mjs:237`; 2026-12-14, `d6a48d4bcd`, 176 s for the call at `launch.mjs:237`, after `window`; 2026-12-13, `597a708095`, 953 s at `launch.mjs:237`, after `window`; 2026-12-12, `18619218fb`, 65 s; 2026-12-11, `61e5181b22`, 64 s; 2026-12-10, `a73b7098c5`, 63 s; the scratch mirror not repeated).** On 2026-12-20, `05209501ae`, it went red again at its canvas wait (`launch.mjs:102`, 65 s on its own), and the scratch mirror passed 15 of 15 in 67 s only on its fourth run, once it closed the tip with `ink-tutorial-close` (see Driving). The scenario clicks a "Got it" button the tip has not shown on a computer since 2026-12-17, then clicks `chart-watermark-link`.
  A `.dialog-overlay` (the guest signup prompt, `guest-signup-modal-close-btn`) intercepts the click and Playwright times out after 30 s at
  `launch.mjs:237` (`:234` until the leave lane's lines went in above it), so no summary prints. The throw ends the whole `run launch` call: a scenario before `links` in the same call prints no summary and one after it never runs (2026-12-14, `window links leave`), so give `links` its own call. Until the lane dismisses that dialog, report every links sub-feature as
  pending and quote the timeout. The parity sweep closes the same prompt itself.
- **While the lane is red: a scratch drive.** Copy `linksScenario`'s steps into a script outside the repo (resolve
  `playwright` from `desktop/package.json` with `createRequire`, import `tools/verify/shell-page.mjs`, launch `.` with
  `-r` and the absolute path of `tools/verify/quiet-mac.cjs` on its own fresh `.verify-userdata/<name>` profile, replace `shell.openExternal` with
  a recorder as the lane does), wait for `canvas:visible` where the lane waits for the first canvas (see the
  [index](./README.md) Driving conventions), and add one step before the watermark click: for up to 75 s, click
  `guest-signup-modal-close-btn` or `ink-tutorial-close` (the X on the "Draw by holding" tip) whenever one is
  visible, until no `.dialog-overlay` has been seen for 3 s. Do not click `ink-tutorial-got-it`: it is the phone sheet's
  button and is not in a computer's DOM since 2026-12-17. On 2026-12-20 a mirror that still clicked it failed three
  times: the guest prompt rose after its 3 s quiet window and covered the watermark, and with a longer window the tip
  stood for 120 s with nothing to press. With `ink-tutorial-close` it passed 15 of 15 in 67 s (`closedGuestPrompt` and
  `dismissedGuestTip` both true, `https://percept.one/` opened, `unit-02-external-link.png` shows candles and the
  watermark with neither dialog). Closing each once in a fixed order is not enough: on
  2026-12-18 the tip came up after both closes had given up, covered the watermark, and the click timed out; the loop
  then passed 15 of 15 in 31 s. Run it with `desktop/` as the
  working directory. On 2026-11-20 on `cf9dbea566` (production chart, `61,834.99 ▲ BTC-USD`, locked console) that drive
  passed 14 of 14: `menuTop`, `noDeveloperItems`, `clickStayedOnChart`, `clickOneExternalLine`, `clickOpenedInBrowser`
  (`https://percept.one/`), `clickNoNewWindow`, `navigationStayedOnChart`, `navigationOpenedInBrowser`,
  `windowOpenDocs`, `windowOpenSign`, `windowOpenChartInPlace`, `updateCheckSkippedUnpackaged`,
  `darwinStaysOpenWithNoWindow` and `darwinActivateReopens`; it has no second-instance step, so
  `darwinSecondInstanceReopens` stays the lane's. The "Got it" tip did not show; the guest signup prompt ("See what
  moves price.") did. On 2026-11-21 on `92f4a841ef` the same script passed the same 14 in 28 s. On 2026-11-28 on `511ce25e50` a copy of the whole `launch.mjs` in the run's scratch folder, with its imports, `ROOT` and the `electron` require pointed at the worktree's `desktop/` and that one step added, passed 15 of 15 in 52 s with `node -r ./tools/verify/quiet-mac.cjs <copy> <dir> links` run from `desktop/` (`OPENMARKET_DESKTOP_URL` unset), `darwinSecondInstanceReopens` included. On 2026-11-29 on `ae816e402e` the same copy passed 15 of 15 in 52 s again (`closedGuestPrompt` true, `dismissedGuestTip` false), while the lane on its own went red at `launch.mjs:237` in 63 s. On 2026-12-01 on `f4e35b1c7b` the same copy passed 15 of 15 in 52 s (`closedGuestPrompt` true, `dismissedGuestTip` false, `https://percept.one/` opened), while the lane went red at `launch.mjs:237` in 64 s. On 2026-11-30 on `76acdfb963` the same copy passed 15 of 15 in 54 s (`closedGuestPrompt` true, `dismissedGuestTip` false, `https://percept.one/` opened), while the lane went red at `launch.mjs:237` in 63 s. On 2026-12-02 on `2c7f921bfc` the same copy passed 15 of 15 in 43 s (`closedGuestPrompt` true, `https://percept.one/` opened), and its `dismissedGuestTip` read true for the first time: once the prompt closed, the "Got it" click found a button (the frame, taken after both, shows candles and the watermark with neither); the lane went red at `launch.mjs:237` in 69 s. On 2026-12-03 on `9bee4fa4a1` the same copy (its `playwright` import now taken as the CommonJS default, since a named `_electron` import of the resolved `index.js` path fails under Node 26) passed 15 of 15 in 39 s (`closedGuestPrompt` and `dismissedGuestTip` both true, `https://percept.one/` opened, a candle frame at `59,659.22`), while the lane went red at `launch.mjs:237` in 64 s. On 2026-12-04 on `395a5ed78f` the same copy passed 15 of 15 in 41 s (`closedGuestPrompt` and `dismissedGuestTip` both true, `https://percept.one/` opened), while the lane went red at `launch.mjs:237` in 63 s. On 2026-12-05 on `5e29a3a700` the same copy passed 15 of 15 in 43 s (`closedGuestPrompt` and `dismissedGuestTip` both true, `https://percept.one/` opened, a candle frame at `48,017.09`), while the lane went red at `launch.mjs:237` in 63 s. On 2026-12-06 on `f3e42e8cc2` the same copy passed 15 of 15 in 40 s (`https://percept.one/` opened, a candle frame at `43,300.91`), while the lane went red at `launch.mjs:237` in 63 s; that night the copy's "Got it" click found no "Draw by holding" tip within its 15 s (`dismissedGuestTip` false, cause not isolated; `InkTutorialDialog.vue` changed only its close button) and its `guest-signup-modal-close-btn` click closed the prompt. On 2026-12-08 on `5affe8a380` the same copy passed 15 of 15 in 52 s with its build (`https://percept.one/` opened, a candle frame at `47,561.9` with the watermark and neither dialog), while the lane went red at `launch.mjs:237` in 64 s; for a third night the "Got it" click found no tip (`dismissedGuestTip` false). On 2026-12-09 on `e86b5bebe9` the same copy passed 15 of 15 in 40 s with its build (`https://percept.one/` opened, a candle frame at `47,656.19` with the watermark and neither dialog), while the lane went red at `launch.mjs:237` in 63 s on the same `dialog-style dialog-overlay backdrop-dim` interception; the tip was back after three nights without it (`closedGuestPrompt` and `dismissedGuestTip` both true). `05378fba32`, in that night's range, makes the guest signup prompt and the tip wait while a menu or popover is open (`dialogStore.autoOpenHeldBy()`); a fresh guest opens none, so the prompt still rises over the lane's click. On 2026-12-07 on `a9e024b20f` the same copy passed 15 of 15 in 52 s with its build (`https://percept.one/` opened, a candle frame at `46,754.09`), while the lane went red at `launch.mjs:237` in 63 s; the "Got it" click again found no tip (`dismissedGuestTip` false, with `InkTutorialDialog.vue` unchanged in the range) and the prompt closed by its button. Report it as a scratch drive, never as the `links` lane, and keep the lane's red in the report.
- **Menu history and root addresses (no lane; a scratch script).** Launch as the scratch drive above does, on
  production, and close the guest signup prompt. Set `window.location.href` to `https://openmarket.xyz/chart/world`,
  then `/chart/markets/japan`, then `/chart/etfs`, waiting for each path (the second lands on `/chart/world/japan`).
  Click the `back`, `forward` and `home` items with
  `app.evaluate(({ Menu }, id) => Menu.getApplicationMenu().getMenuItemById(id).click(), id)` and read `page.url()`
  after each. `window.open('https://openmarket.xyz/world')` must reach the `openExternal` recorder and leave the URL
  alone. It passed 8 of 8 on 2026-12-16 on `435636987f`, on the locked console. For the Calendar, set it to
  `https://openmarket.xyz/chart/calendar`, then `/chart/calendar/earnings`, and read that each path stays under
  `/chart/calendar` about 10 s later; then `window.open('https://openmarket.xyz/calendar', '_blank')` and
  `window.location.href = 'https://openmarket.xyz/calendar?country=us'` must each reach the recorder with a
  `desktop: external` line and leave the window on `/chart/calendar/earnings`. It passed 6 of 6 on 2026-12-18 on
  `e807755591` in 38 s, on the locked console. For the Screener, set it to
  `https://openmarket.xyz/chart/screener/etfs?q=gold`, then `/chart/heatmap/coins`, and read each about 12 s later:
  the ETF table stays under `/chart/screener/etfs`, and for a guest the heatmap lands on `/chart/` (the markets flag is
  dark; a signed-in account with `screener-all-markets` on stays on `/chart/heatmap/coins`). Then
  `window.open('https://openmarket.xyz/screener/etfs', '_blank')` and
  `window.location.href = 'https://openmarket.xyz/heatmap/coins'` must each reach the recorder with a
  `desktop: external` line and leave the window under `/chart/`. Only the ETF table proves a Screener page itself
  for a guest; `/chart/screener/cex` would also end on the chart home. It passed 6 of 6 on 2026-12-19 on `1933c0df9f`
  in 45 s, on the locked console. For the plans page, click `nav-plans-door`, wait for `plans-dialog-title`, click
  `plans-dialog-secondary-btn` (Compare plans) and read `/chart/plans`; on a fresh launch open it again, click
  `plans-dialog-cta-btn` and read the sign-in card (a guest only; never press it signed in, it starts a checkout); set the location to `https://openmarket.xyz/chart/pricing` and read
  that it stays; then `window.open('https://openmarket.xyz/pricing', '_blank')` and
  `window.location.href = 'https://openmarket.xyz/pricing?from=nav'` must each reach the recorder. The door shows for a
  guest and for an account with no plan. It passed 2026-12-22 on `38b24349f1` with the
  older `plans-menu`, and the dialog steps passed 2026-12-23 on `be62323078`, 2026-12-24 on `f8c62fa04d`, 2026-12-25 on `27d9246f9e`, 2026-12-26 on `66d0505d53`, 2026-12-27 on `9ba696da18` and 2026-12-28 and 2026-12-29 on `237cbe6499`, all on the locked
  console. Close both guest overlays inside the same loop that presses the door: on 2026-12-24 a script that gave up
  after 10 quiet seconds met the signup prompt late, and one that closed only the prompt met the drawing tip after it. It proves the shell's half only; the root form in a browser tab is the
  web app's own check.
- **Refused navigation and the Discord door (no lane; a scratch script).** Launch as the scratch drive above does, on
  production, and wait for a priced title. Watch the `kiyotaka-unloading` class on `<html>` with a `MutationObserver`.
  `window.open('/chart/desktop/sign/discord', '_blank', 'noopener,noreferrer')` must reach the `openExternal` recorder
  with no class change; `window.location.href = '/chart/desktop/sign/discord'` must reach it too, and the class comes on
  and goes off about 4 s later. Take a frame only after that: one taken inside the 4 s is a plain white or black page.
  Both halves passed every night from 2026-12-24, `f8c62fa04d`, to 2026-12-29, `237cbe6499`.
- **The Telegram addresses (no lane; a scratch script).** Launch as the scratch drive above does, on production, and wait
  for a priced title. `window.open` a made-up `https://t.me/<name>?start=<text>`, then append a link to the page and press
  it three times: that address and `https://openmarket.xyz/telegram/add` with `target="_blank"`, and
  `https://t.me/<name>` with no target. Pass `noWaitAfter: true` to the click: Playwright otherwise waits for the
  navigation the shell cancelled and times out. Each has to reach the recorder with the URL unchanged, and the last one raises
  `kiyotaka-unloading` until its 4 s timer. 17 s.
- **Connect your AI, the release window and a market link (no lane; scratch scripts).** Launch as the scratch drive above
  does, on production, and wait for a priced title. `window.open` the three chat-app addresses with
  `'noopener,noreferrer'`: each reaches the recorder and the URL stays. Append a link to `/chart/console/agents` with
  `target="_blank"`, mark the document (`window.__sameDocument = true`) and press it with `noWaitAfter: true`: the mark
  goes, `BaseWindow.getAllWindows()` still counts one (the shell has no `BrowserWindow`), and the View menu's `back` item brings the priced chart. Load
  `?whatsnew=latest`, wait for `ai-release` and press `release-connect`: a guest gets the sign-in card; stop there, it holds
  Turnstile. Load `?symbol=ETHUSDT&fresh=1` and wait for a **price** beside ETH in the title: the name alone shows while
  the chart still says "Loading chart...". 12 to 25 s each.
- **Guest article page (no lane; a scratch script).** Launch as the scratch drive above does, on production. Stub the
  server's answer with `page.context().route('**/share/article/*/card.json*', ...)`: a `404` for an article that is not
  public, `200` with `{"id":"<the same 24 hex digits>"}` for a public one. `window.open('/chart/home/article/<id>', '_blank')`
  lands in place. With the `404`, wait for `article-guest-private-sign-in-btn` and read that the recorder stays empty; the
  Collection address reads the same with no stub. With the `200`, the recorder gets the `/api/v1/share/article/` address
  once; wait past the 4 s blank, then read `article-guest-loading`: while the gap stands it is still there and no
  `article-guest-chart-link` is. About 25 s.
- **The cTrader end card (no lane; a scratch script).** Launch as the scratch drive above does, on production. Read that
  `ctrader-end-notice` is absent, set `localStorage['kiyo.ctrader.session']` to any value and reload: the card shows.
  Close a guest overlay that covers it, press `ctrader-end-notice-open`, then `ctrader-end-dialog-announcement` and
  `ctrader-end-dialog-tradingview`: the recorder gets two addresses and the URL does not change. Press
  `ctrader-end-dialog-done`: the only `ctrader` key left in `localStorage` is `kiyo.notice.ctrader-end.closed:guest_<id>`, and a
  reload shows no card. A script that expects no key at all fails there since 2026-12-28. It passed 6 of 6 every night from 2026-12-27, `9ba696da18`, to 2026-12-29, `237cbe6499`, in about 20 s.
- **Website doors and the locked frame (no lane; a scratch script).** Launch as the scratch drive above does, on
  production, and close both guest overlays. Press `global-nav-search-btn`, fill `super-search-input` with "what's new in
  wrun", wait for the row and press Enter: the recorder gets the release-notes address and the URL does not change. For
  the frame, import `src/dashboards/visual/visual-document.ts` with `node --experimental-strip-types` (it has no
  imports), write `visualShell(visualDocument(visualProbe(), words), 'https://openmarket.xyz')` to a file, and append an
  `<iframe sandbox="allow-scripts" referrerpolicy="no-referrer">` with that `srcdoc` to the chart page. Read `#report` in
  the inner frame: every line but the last three has to say blocked. Then click `#leave` there and read the recorder, the
  page URL and the frame list. Both passed every night from 2026-12-25, `27d9246f9e`, to 2026-12-29, `237cbe6499`, in about 25 s. Press the row as a
  guest: signed in, it opens the script editor's page and sends nothing out.
- **Empty tab and fund page (no lane; a scratch script).** Launch as the scratch drive above does, on production, and
  close the guest signup prompt. Evaluate `window.open('', '_blank') === null` and
  `window.open('about:blank', '_blank', 'popup,width=520,height=760') === null`: both must be true, with nothing in the
  `openExternal` recorder, one window, the URL unchanged and a `desktop: refused external about:blank` line each.
  `window.open('https://x.com/intent/post?text=probe', '_blank')` must reach the recorder. Then go to
  `https://openmarket.xyz/chart/etfs/IVV` and `https://openmarket.xyz/chart/screener/etfs` and read that each path stays.
  It passed 10 of 10 on 2026-12-17 on `a3d2fa60f4` in 35 s, on the locked console.
- **Unit level.** `control-kiyotaka-desktop cli -- pnpm --filter @openmarket/desktop test` covers `link-policy`,
  `menu`, `navigation`, `context-menu`, `downloads`, `permissions` and `permission-consent`. It is not a live proof.
- **Proof.** The lane's JSON summary and its PNG.

## Gotchas

- `launch.mjs`'s usage string still lists `channel` (and since `a2c0975b7b` `leave`), but `SCENARIOS` has no `channel`: `run launch <dir> channel`, alone or in a
  list, throws `unknown scenario channel` before anything runs. Old `channel`, `updateChannel` and `developerMenu` keys
  in a profile's `config.json` are ignored.
- The scenario prints its JSON only after every requested scenario finishes. A throw in `links` loses the `window`
  summary from the same invocation; run `window` on its own.
- The lane replaces `shell.openExternal` with a recorder, so no browser tab opens on the machine. The proof is the
  recorded URL plus the `desktop: external` line, which only a dev lane logs.
- The guest chart has no docs link in its footer. The watermark pill (`chart-watermark-link`) is the one external link
  a guest sees.
