# Browser sign-in, checkout return and the download door

Since 0.1.6 the packaged app signs in through the system browser. The login dialog shows "Sign in with your browser"
(`login-signup-browser-btn`) when the bridge reports `browserSignIn`; the shell cancels the page's
`/api/v1/auth-v2/browser`, `/google` or `/twitter` navigation, opens the same route in the browser with a PKCE challenge
and `redirect_uri=openmarket://oauth/callback`, and covers the window with "Finish signing in in your browser" (Open the
Browser Again, Cancel; it expires after ten minutes). The browser lands on `/chart/desktop/return#to=<callback>`, which
opens the app; the shell exchanges the code at `/api/v1/auth-v2/native/exchange`. Since 0.1.7 a desktop buyer pays in
the browser: Stripe opens externally with a toast, then lands on `/chart/desktop/checkout-return`, which opens
`openmarket://checkout?kind=paid|cancelled|portal...`, and a paid return loads `payment-status` in the window. Passkeys
are never offered inside the shell. In an ordinary browser, super search offers "Download the OpenMarket desktop app"
(and the signed-in profile menu a `desktop-app` row), hidden in the shell and on phones. Since `a2c0975b7b` (after
`cf9dbea566`) the same return page also ends a NinjaTrader link that a packaged app started in the browser: it reads
"Signed in to NinjaTrader. Open OpenMarket to finish linking" for a link to finish, or "NinjaTrader wasn't linked" with
the reason for one refused, and hands the app its `openmarket://return?id=ninjatrader.<attempt>` record either way.
Since `2bf8b7cd57` a market-data bag's checkout return (`product=md-bag`) must carry its `bag` id to read as paid, and
since `07dd64063f` the shell keeps that id on the payment-status address it opens. Since `0d46716e6d` the page that
address loads draws a market-data bag's return on the page ground in one column, with no card
(`payment-status-page--bag`); the plain Stripe states keep theirs. Since `c588843264` (after `1d1a3e1410`) the return
page also ends a cTrader sign-in a packaged app started in the browser (`return-ctrader-page`, `ctrader-link-shell`).
Since `f4bb7f889b` (after `e86b5bebe9`) every dead end of the return, checkout-return, signin and sign pages fills the
window with the shared state page (`src/components/common/StatePage.vue`): the mascot, an `h1`, an optional detail
line and one pill, on the page ground with no card and `role="alert"`. Its root keeps the page's old testid and adds
`<id>-mark`, `-title`, `-detail` and `-action`; the working states keep their card.
On 2026-12-23, on product tree `be62323078` (`origin/main`, 81 commits after `38b24349f1`; `desktop/` unchanged), agent-browser's headless Chromium on the dev lane (Aside's daemon did not answer) read the 2026-12-18 states again, with the lane's backend host still unresolved: the return page valid, the NinjaTrader and cTrader handoff and `cancelled` states, and invalid for a non-app target and a bad attempt id; the checkout-return page paid, canceled, portal, `?kind=bogus` invalid, a paid bag with and without its id, and `?product=md-bag` canceled; the signin page landing on `/chart/auth?redirect=/desktop/signin`; and super search's one "desktop app" result over a priced chart with 250 bars. The same night the packaged shell took the `openmarket://checkout` links on production (see `checkout-shell`).
On 2026-12-18, on tree `e807755591` (`origin/main`, 72 commits after `a3d2fa60f4`; `src/pages/desktop/` and `src/utility/desktop/` unchanged), Aside's Chromium (CLI 2.26.1215.1717) on the dev lane read the same states again, with the lane's backend host still unresolved: the return page valid, the NinjaTrader and cTrader handoff and `cancelled` states, the invalid state page for a non-app target and for a bad attempt id; the checkout-return page paid, canceled, portal, `?kind=bogus` invalid, a paid bag with and without its id, and `?product=md-bag` canceled; the signin page signed out, landing on `/chart/auth?redirect=/desktop/signin` ("Sign in or create an account"); and super search's one "desktop app" result over the dev lane's priced chart. The first cold load of the return page's valid state still showed the boot screen at 34 % after 70 s; the retry drew the card. Evidence: `nightly-20261218-desktop/aside-pages/`. No page was read on 2026-12-16 or 2026-12-17 (see Gotchas). On 2026-12-15, on tree `5bb4b10984` (`origin/main`, 39 commits after `d6a48d4bcd`; `src/pages/desktop/` and `src/utility/desktop/` unchanged), agent-browser's headless Chromium on the dev lane (Aside's daemon on the mini listened on its port and answered nothing in 30 s) read the same states: the return page valid, the NinjaTrader and cTrader handoff and `cancelled` states, the invalid state page for a non-app target and for a bad attempt id; the checkout-return page paid, canceled, portal, `?kind=bogus` invalid, and a paid bag with and without its id; the signin page signed out, landing on `/chart/auth?redirect=/desktop/signin`; and super search's one "desktop app" result, over a chart that drew no candles ("Connection lost. Reconnecting..."). The first cold load of the return page's valid state, at a load average of about 27, showed the boot failure page ("Startup is taking longer than expected", `[failed to load external] main.ts`); a retry drew the card after a 31 s boot. Evidence: `nightly-20261215-desktop/chromium-pages/`. On 2026-12-14, on tree `d6a48d4bcd` (`origin/main`, 33 commits after `597a708095`; `src/pages/desktop/` and `src/utility/desktop/` unchanged), on 2026-12-13, on tree `597a708095` (`origin/main`, 34 commits after `18619218fb`; `src/pages/desktop/` unchanged, and `49e7a4c6dd` deleting `src/icons/dynamic/StateMark.vue`, so `StatePage.vue` draws the mascot itself again with the same `-mark`, `-eyes` and `-glance` testids), on 2026-12-12, on tree `18619218fb` (77 commits after `61e5181b22`; the mascot then drawn by `StateMark.vue`), on 2026-12-11, on tree `61e5181b22` (`origin/main`, 143 commits after `a73b7098c5`; `src/pages/desktop/` and `src/utility/desktop/` unchanged), and on 2026-12-10, on tree `a73b7098c5`, Aside's Chromium on the dev lane
read the page states below, although the lane's backend host still did not resolve and `doctor`
failed on it. These pages call no backend: the lane's only proxy errors were the token refresh, the service notices
and the live-feed server list. It read the return page valid, the NinjaTrader and cTrader handoff and `cancelled`
states (cTrader's first live read), and the new invalid state page for a non-app target and for a bad attempt id; the
checkout-return page paid, canceled, portal, invalid, and a paid bag with and without its id; the signin page signed
out, landing on `/chart/auth?redirect=/desktop/signin`; and super search's one "desktop app" result over a chart with
live candles. Evidence: `nightly-20261210-desktop/chromium-pages/` under the maintenance run artifacts.
On 2026-12-09, on tree `e86b5bebe9` (`origin/main`), no page was read: the dev lane's backend host did not resolve
again, as on every night since 2026-11-27. A source read against `src/locales/en.json` corrected three quoted lines
that two 2026-12-02 copy commits reworded (`c00f65c3c5`, `82d92add1e`, both first on `main` in the 2026-12-06 tree):
the failed password line is now "Couldn't sign in with that email and password. Try again.", the over-long password
line "Use 60 characters or fewer", and the cancelled checkout return "Checkout canceled" (the payment-status page's
cancelled title is "Payment canceled"). Dated live reads below keep the wording of their night.
On 2026-11-27, on tree `78e0c2f534` (`origin/main`, 81 commits after `1d1a3e1410`), no page was read: the dev lane's
backend host did not resolve (`getaddrinfo ENOTFOUND`, `ping` "Unknown host"), so `doctor` failed on three tries over
13 minutes and the lane was not driven. The cTrader states, the refactored payload reader and
`LoginCodePanel.vue`'s moved bot-check line are source-read, with `return-target.util.spec.ts`, `return.page.spec.ts`
and `ctrader-desktop-link.util.spec.ts` passing (77 tests). On 2026-11-26, on tree `1d1a3e1410` (`origin/main`, 76 commits after `ec531568de`; `desktop/`, `src/pages/desktop/`, `src/utility/desktop/` and `desktop/tools/verify/` unchanged), Chromium on the dev lane read, one fresh page each: the return page valid, invalid for a non-app target and for a bad attempt id; the NinjaTrader linked state and its `cancelled` and `region_unavailable` lines; the four checkout-return states, a paid bag with its id, a paid bag without one (invalid) and a bag alone (cancelled); the signin page landing on `/chart/auth?redirect=/desktop/signin`; and `super-search-result-featureCommands:desktop-app-btn` as the only result for "desktop app". `9fd6809fe0` changed `stripe-handoff.util.ts`: a checkout or billing button now shows a busy look, which the shell frees at once after it opens Stripe in the system browser with its toast, and a web tab frees on `pageshow` or after 10 s (source-read; the hand-off itself is unchanged). The shell's checkout scratch drive was not repeated. On 2026-11-25, on tree `ec531568de` (`origin/main`;
`desktop/`, the four desktop pages and `src/utility/desktop/` unchanged; `PaymentStatus.vue` changed by `0d46716e6d`,
`NinjaTraderConnectDialog.vue` by `2994fc9844`, `useTurnstile.ts` by `8dc63c5c5d`), Chromium on the dev lane (`doctor`
exit 0, a priced BTC title) read, one fresh page each: the four checkout-return states, a paid bag with its id
("Payment received") and without one (invalid), the NinjaTrader return's linked state and its `cancelled` line, a bad
attempt id and a non-app target both reading "This sign-in link isn't valid. Start again from the app.", and
`payment-status?product=md-bag&session_id=cs_test_1&bag=<id>` as a guest: "We could not find this order" with "Open my
chart" and "See my plan", on the page ground with no card (`chromium-pages/payment-status-bag.png`). The console was
locked, and the shell's own checkout drive was not repeated. On 2026-11-24, on tree `5a11c4970d`
(`origin/main`; `desktop/src/main/checkout-return.ts` changed by `07dd64063f`; the four desktop pages, the sign-in
card, the download gate, `featureCommands.ts` and the NinjaTrader gate unchanged), Chromium on the testnet dev lane
(`doctor` exit 0, 250 bars) read every page state listed for 2026-11-21 below, with the same words, in one Playwright
pass; the console was locked. A scratch drive of the packaged dev build on the same lane then proved the shell's fix:
the paid market-data bag's link landed on
`/chart/payment-status?product=md-bag&session_id=cs_test_1&bag=0b1c2d3e-aaaa-bbbb-cccc-1234567890ab`, where a guest's
page read "We could not find this order" for the made-up bag, not "Payment cancelled"; a bag id outside its pattern
(`bag=bad%20id`) logged `desktop: dropped openmarket://checkout` and left the window where it was; cancelled, portal,
an unknown kind and a plain paid return read as on 2026-11-21. On 2026-11-21, on tree `92f4a841ef` (`origin/main`; `return.page.vue`, `return-target.util.ts` and
`checkout-return.util.ts` changed as above; the checkout-return, signin and sign pages, the sign-in card, the download
gate and `featureCommands.ts` unchanged), Chromium on the testnet dev lane (`doctor` exit 0, 250 bars) read, in one
Playwright pass: the return page for a sign-in and for an invalid link; the NinjaTrader return's linked state and each
refusal line (`cancelled`, `region_unavailable`, `expired`, `disabled`, `paused`, `unavailable`, an unknown code and an
unreadable payload), with a bad attempt id and a non-NinjaTrader return record both reading invalid; the four
checkout-return states; a paid bag with its id ("Payment received"), a paid bag without one (invalid) and a cancelled
bag; `/desktop/signin` on `/chart/auth?redirect=/desktop/signin` with "Sign in or create an account" and a Passkey pill;
and `super-search-result-featureCommands:desktop-app-btn` as the only result for "desktop app". The frames of the pages
that open the app came out white on the first shot and drew on a second one three seconds later (see Gotchas). The
console was locked, so the shell's sign-in capture was not taken, and the refusal line was not re-driven. The same
night a scratch drive gave the shell's checkout handling its first live proof, on the packaged dev build against the
dev lane: `openmarket://checkout` links handed over as a second launch's argument logged `desktop: checkout cancelled`,
`desktop: checkout portal` and `desktop: checkout paid`, an unknown kind logged `desktop: dropped
openmarket://checkout`, and the paid one moved the window from the chart to
`/chart/payment-status?product=plus&session_id=cs_test_1` ("Confirming your payment"). It also showed a product gap: a
paid market-data bag's link landed on `payment-status?product=md-bag&session_id=cs_test_1` with its `bag` id dropped,
and the page read "Payment cancelled" (see `checkout-shell` and Gotchas). The shell
half of the NinjaTrader link (the Connect button, the waiting screen and the redeem) was not driven: it needs a
signed-in account with futures trading on and a packaged build. On 2026-11-20, on tree `cf9dbea566` (`origin/main`; the four desktop pages, the sign-in card, the download gate, `featureCommands.ts` and `stripe-handoff.util.ts` unchanged), no page was read: the dev lane's backend host did not resolve, so `doctor` failed and the lane was not driven, and a read of the deployed pages in headless Chromium got Cloudflare's "Performing security verification" page on every URL instead of the app (see Gotchas). On 2026-11-19, on tree `70ca7763c6` (`origin/main`; the four desktop pages, the download gate, `featureCommands.ts` and `stripe-handoff.util.ts` unchanged; `AuthFormView.vue` changed only so the failure line glides with the card, `23b81f7130`, same testid), Chromium on the testnet dev lane read the same: return valid and invalid, the four checkout-return states, `/desktop/signin` on `/chart/auth?redirect=/desktop/signin` with "Sign in or create an account" and `login-signup-passkey-btn`, and `super-search-result-featureCommands:desktop-app-btn` the only result for "desktop app". Four page frames came out as 3.7 KB white images on the first pass with every testid read; a second pass that re-fronted the tab before each `screenshot` drew them. The console was locked, and the refusal line was not re-driven. Before that, on 2026-11-18, on tree `c5bba6b889` (`origin/main`; the four desktop pages, `login-signup-dialog/`, `useTurnstile.ts`, `auth-refusal.util.ts`, `passkey.service.ts`, the download gate and `stripe-handoff.util.ts` unchanged; `featureCommands.ts` changed in comments only and still registers `desktop-app`), Chromium on the dev lane read the return page valid and invalid, the four checkout-return states, `/desktop/signin` landing on `/chart/auth?redirect=/desktop/signin` with "Sign in or create an account", `login-signup-passkey-btn` and a disabled `login-signup-submit-btn` on the empty card, and super search's only result for "desktop app", `super-search-result-featureCommands:desktop-app-btn`. The console was locked, so the shell's own sign-in capture was not driven, and the refusal line was not re-driven. Before that, on 2026-11-16, on tree
`6bfc742bc8` (`origin/main`; the four desktop pages, `login-signup-dialog/`, `useTurnstile.ts`, `auth-refusal.util.ts`,
`passkey.service.ts`, `featureCommands.ts` and the download gate unchanged; `ProfilePanel.vue` changed only to name an
Ultimate plan, `61ac3de124`), every Chromium read below held again on the dev lane with 250 bars, in one Playwright
pass. That covered the return page valid and invalid, the four checkout-return states, the signin redirect, the card's
testids, the refusal line and the super-search command as the only result. The refusal drive needs a password the card
accepts: `passwordRules()` then wanted 8 to 20 characters, and a 21-character password kept
Log In disabled with no message. Since `058bc8ccc3` (after `511ce25e50`) it wants 8 to 60 (`PASSWORD_MIN_LENGTH` and
`PASSWORD_MAX_LENGTH`, `src/helpers/inputRules.ts:50` and `:51`), the range sign-up, reset and change already set, and the card
checks the password untrimmed; an Enter on a longer one reads "Use 60 characters or fewer" under the
fields (`validation.password.maxLength`; "Maximum password length is 60 characters" until `c00f65c3c5`; source-read 2026-11-29 on `ae816e402e`, `tests/helpers/passwordRules.spec.ts` 21 of 21; not driven, the dev
lane's backend did not resolve). The shell's production capture showed the code card in a state never seen live
before. Cloudflare drew its "Verify you are human" checkbox (`login-signup-turnstile`) under an address the console
had typed (see the index's `capture` convention). `login-signup-field-message` read "Complete the security check
above to continue.", and "Email me a code" was disabled. No Passkey pill showed. `14c0c29f8b` (after `c7d4eccfac`)
signs a tab out only on the backend's own 401 or 403, not a proxy's. It adds no copy (source-read). On 2026-11-14, on tree
`c7d4eccfac` (`origin/main`; the four desktop pages, `useTurnstile.ts`, `passkey.service.ts`, the download gate and
`stripe-handoff.util.ts` unchanged), every read below held again in Chromium on the dev lane, through one Playwright
pass of fresh pages through `about:blank`, on a lane with 1 bar (none of these pages needs candles): the return page
valid and invalid, the four checkout-return states, the signin redirect, the card's placement (address, then
`login-signup-turnstile`, then `login-signup-failure`, then `login-signup-submit-btn`, off while empty and on once an
address was typed) and the super-search command as the only result. The same reads held on 2026-11-13 on `963af59de1`
through agent-browser. Since `51738ed440` (after `74ccd3cdcc`) the card carries `login-signup-failure` and
`login-signup-failure-line`, present and empty on a fresh card: a password or passkey sign-in that fails says why over
the button it was pressed on, where it used to raise a toast, and an edit, the next press or a reset of the card clears
it (`AuthFormView.vue` `signInFailure`, `src/components/common/FailureLines.vue`). Since `c93de362ff` (2026-11-14, after
`963af59de1`) the line is the app's own translated words for the refusal's tag and status
(`src/utility/auth/auth-refusal.util.ts`), never the server's English sentence; an unknown address and a wrong password
read the same line, so it does not confirm an address. Live 2026-11-14: a guest password sign-in as
`nightly-refusal@example.com` (`/api/v1/auth-v2/start` answered 404) read "Could not sign in with that email and
password. Try again." (`auth.errors.failedPasswordLogin`) over Log In, and one more typed character in the password
cleared it (`pages/page-signin-refused.png`). The shell's sign-in capture failed on the locked console (see
[launch](./shell-launch-and-window.md)). On 2026-11-12, on tree `74ccd3cdcc` (`origin/main`; the desktop pages, the sign-in
card's files, `useTurnstile.ts`, `passkey.service.ts`, the download gate and `stripe-handoff.util.ts` unchanged since
`c2c02b7b42`), every read below held again in Chromium on the dev lane (250 bars), through one Playwright pass of
fresh pages rather than agent-browser, and `capture --prod --path '?login=1'` drew the shell's one-card dialog for the
first time: Email me a code, Sign in with a password instead, "Or continue with", then Google and X, with no Passkey
pill and no Turnstile widget (clean traffic), while Chromium's card listed `login-signup-passkey-btn` "Passkey". Before
that, on 2026-11-10, on tree `c2c02b7b42`
(`origin/main`; none of the four desktop pages changed since `bf1c9bac3c`; the super-search one-row-per-action fold
only merges rows that set `collapsesInto`, which the `desktop-app` command does not), the return page (valid and invalid), the four
checkout-return states, the signin redirect, the sign-in card and the super-search command read exactly as below in
Chromium on the dev lane (250 bars; on 2026-11-07 the same reads held over 1 bar, which these pages do not need; `ee1fae1b4d`'s dialog restyle left every testid here in place), each opened through `about:blank` (a hash-only change to the same route keeps the page already shown, so an
invalid `#to=` opened straight after a valid one still reads "Signed in"), one page at a time with the tab re-fronted
before each read: the return page (valid: `desktop-return-title`
"Signed in. Open OpenMarket to finish", `desktop-return-open`, href with no hash; invalid: `desktop-return-invalid`),
the four checkout-return states ("Payment received", "Checkout cancelled", "Billing updated", and
`desktop-checkout-return-invalid` with `desktop-checkout-return-chart`, each with the query wiped), the signin page's
redirect to `/chart/auth?redirect=/desktop/signin` ("Sign in or create an account"), and the super-search command
(`super-search-result-featureCommands:desktop-app-btn`, "Download the OpenMarket desktop app", the only result for
"desktop app", set through the input event; with no candles no overlay covered the search button). The sign-in card on
`/chart/auth` read `login-signup-submit-btn` "Email me a code", `-use-password-btn`, `-passkey-btn` "Passkey",
`-google-btn`, `-twitter-btn` "X" and `-tos-link`; `-forgot-password-btn` shows only in the password step. Since
`37afa417b0` (2026-11-04, after `8436920004`) the Turnstile widget sits under the address it vouches for
(`login-signup-turnstile`, between the email field and `login-signup-submit-btn`, read live in document order on
2026-11-05 and 2026-11-07 to 2026-11-12), no longer at the foot of the card. While Cloudflare shows its checkbox and it is unticked
(`humanCheckPending`), "Email me a code" stays disabled and `login-signup-field-message` reads "Complete the security
check above to continue." Since `45a3754bef` (after `8bcd72f8f5`) the code step runs its own check,
`login-signup-code-turnstile`, under the step whenever its send has no token in hand: on a resend, and on the first
send when the address's check failed or had not answered when the entry's wait ran out. That check loads Cloudflare's
script again if it failed, and a checkbox Cloudflare asks for shows under the step and holds the send until ticked.
The reason a send went without a token (`script`, `render`, `challenge:<code>`, `timeout`, `unrendered`) goes only to
analytics (`signin:code-dialog`) and auth-service, never to the screen; only auth-service refusing the code for its bot check shows a toast (see `signin-human-check`). The dev lane's test sitekey never asks: on
2026-11-07 to 2026-11-12 the button was disabled with an empty address and turned on once an address was typed (not
submitted). The
disabled state was seen live in the shell's production card on 2026-11-16 (above). The code step's own check is
source-read only. `4b8f78a775` (2026-11-03, after `1af9ebbe07`) rebuilt `AuthFormView.vue` as one card: the providers
sit in one row of outlined pills under "Or continue with", a successful password, code, passkey or 2FA sign-in shows a
welcome screen (`login-signup-welcome`) and then reloads once behind index.html's sign-in handoff card
(`handOffSignIn`, `src/utility/auth/signin-handoff.util.ts`), and `ResendCountdown.vue` is new. The shell's browser
sign-in does not take that path: its PKCE exchange is in the main process (`desktop/src/main/index.ts`,
`browser-signin.ts`) and never calls `handOffSignIn`. The `DesktopBrowserSignIn` row (`login-signup-browser-btn`,
gated on the bridge's `browserSignIn`) is unchanged in what it shows; since `978f9741dd` (2026-11-07, after
`dced88e06a`) its code loads with the sign-in dialog's chunk in a shell that offers it, so the card's first paint holds
the row instead of growing by it (source-read; `signin-button` has no live driver). The passkey gate (`PasskeyService.isSupported()` is false under
`window.openmarketDesktop`) is unchanged. The four desktop pages, `featureCommands.ts`'s `desktop-app` command (id,
aliases, gate) and `ProfilePanel.vue`'s `desktop-app` row did not change between `1af9ebbe07` and `bf1c9bac3c`.
`2f56d17937` and `2ab15d9784` restyle the page's own sign-in leave (the welcome fade and the reload's handoff card),
which the shell's browser sign-in never takes. The
shell's production sign-in screen with no passkey row was last captured 2026-10-28 on `5365748ef3`, before the
one-card rebuild; from 2026-10-29 to 2026-11-08 the console session was locked, so `capture` got no frame or was not
attempted (see [launch](./shell-launch-and-window.md)). The
shell half of sign-in and checkout (the button, the waiting screen, the exchange, the `openmarket://oauth` and
`openmarket://checkout` handling) has no live driver: it needs a packaged non-dev build or
`OPENMARKET_DESKTOP_BROWSER_SIGNIN=1`, a real orange and, for checkout, a Stripe session.
`desktop/tests/main/browser-signin.test.ts` and `checkout-return.test.ts` cover it.

## Sub-features

- `signin-button` the login dialog's "Sign in with your browser" in the shell. Live verification pending.
- `signin-waiting` the title-bar screen "Finish signing in in your browser" and its expiry. Live verification pending.
- `signin-exchange` the `openmarket://oauth/callback` exchange and its landing: signed in, two-factor, or
  `auth/login?error=<provider>_auth_failed`. Live verification pending.
- `signin-return-page` `/desktop/return#to=<openmarket://oauth/callback...>` reads "Signed in. Open OpenMarket to
  finish" (`desktop-return-title`) and "If OpenMarket didn't open by itself, click the button." (`desktop-return-desc`)
  with `desktop-return-open`, and wipes the hash. Only that callback and a NinjaTrader or cTrader return record pass
  (`src/utility/desktop/return-target.util.ts`; cTrader since `c588843264`); any other `#to` shows the state page
  `desktop-return-invalid`: `-title` "This sign-in link is not valid", `-detail` "Start the sign-in again from the
  desktop app." and `-action` "Open the chart", a plain link to `/chart/` (live 2026-12-18, `e807755591`, 2026-12-15, `5bb4b10984`, 2026-12-14, `d6a48d4bcd`, 2026-12-13, `597a708095`, 2026-12-12, `18619218fb`, and 2026-12-11, `61e5181b22`; until
  `f4bb7f889b` one line in the card, "This sign-in link isn't valid. Start again from the app.")
- `return-ninjatrader-page` `/desktop/return#to=<openmarket://return?id=ninjatrader.<32 hex>&payload=<base64url>>`
  (`a2c0975b7b`). A payload of `{"handoff":"<43 characters>"}` reads "Signed in to NinjaTrader. Open OpenMarket to
  finish linking" and "Press Open OpenMarket within 2 minutes. After that, connect again from the app." A payload of
  `{"code":"<code>"}` reads "NinjaTrader wasn't linked" over one line per code: `cancelled` "Sign-in was cancelled on
  NinjaTrader's page, so nothing was linked. Open OpenMarket to go back."; `region_unavailable` "NinjaTrader trading
  isn't available in your region. Open OpenMarket to go back."; `expired` "The sign-in took too long. Open OpenMarket
  and connect again."; `disabled` and `paused` "OpenMarket has paused NinjaTrader linking for now. Open OpenMarket and
  try again later."; `unavailable` "OpenMarket couldn't finish the link right now. Open OpenMarket and try again
  later."; any other code, or a payload that does not read, "Something went wrong. Open OpenMarket and connect again."
  Every state keeps `desktop-return-open`, because a refused link still goes back to the app, which waits on it. An
  attempt id that is not 32 lower-case hex, or a return record whose id starts neither `ninjatrader.` nor `ctrader.`,
  shows `desktop-return-invalid`. All live 2026-11-21 on `92f4a841ef` in Chromium on the dev lane. Since `c588843264`
  the payload is read by one reader for both brokers (`src/utility/desktop/link-return.util.ts`;
  `src/ninjatrader/desktop-link.ts` re-exports it under its old names), with the same shapes and words (source-read
  2026-11-27, `78e0c2f534`). Since `ac91429ffd` a `code` payload may also carry `retryAfter` (a number, or up to 16
  characters of `[a-z0-9_]`) and `gate` (the same shape) beside it, and nothing else; a handoff still takes no sibling.
  Such a payload reads its code's line above, where before that commit it did not read and showed "Something went
  wrong". The page shows no wait; the app reads it (source-read 2026-11-28, `511ce25e50`, with
  `return-target.util.spec.ts`, `return.page.spec.ts` and `tests/ninjatrader/refusal-doors.spec.ts` passing; no page was
  read because the dev lane's backend host did not resolve, and no spec reads the page with the new fields).
- `return-ctrader-page` `/desktop/return#to=<openmarket://return?id=ctrader.<32 hex>&payload=<base64url>>`
  (`c588843264`). A `{"handoff":"<43 characters>"}` payload reads "Signed in to cTrader. Open OpenMarket to finish
  connecting" and "Press Open OpenMarket within 2 minutes. After that, connect again from the app." A `{"code":"<code>"}`
  payload reads "cTrader wasn't connected" over one line per code (`desktopReturn.ctrader.*`, `CTRADER_REFUSAL_KEYS` in
  `src/pages/desktop/return.page.vue`): `cancelled` "Access was not allowed on cTrader's page, so nothing was connected.
  Open OpenMarket to go back."; `region_blocked` "cTrader trading is not available in your country. Open OpenMarket to
  go back."; `expired` "The sign-in took too long. Open OpenMarket and connect again."; `wrong_user` "This browser is
  signed in to another OpenMarket account, so nothing was connected. Sign out of OpenMarket here, or sign in to the
  account the app uses, then open OpenMarket and connect again."; `disabled` and `unavailable` "OpenMarket couldn't
  finish the sign-in right now. Open OpenMarket and try again later."; any other code, or a payload that does not read,
  "Something went wrong. Open OpenMarket and connect again." Every state keeps `desktop-return-open`. NinjaTrader's
  `region_unavailable` is not a cTrader code (it reads as the failure line here), and cTrader's is `region_blocked`.
  Live verification pending: source-read 2026-11-27 on `78e0c2f534`; on that night the dev lane's backend host did not
  resolve, so `doctor` failed and no page was read.
- `ctrader-link-shell` in a shell whose bridge reports `browserSignIn` and with the flag `fx-ctrader-desktop` on
  (`isCTraderDesktopLink`, `src/utility/ctrader/ctrader-desktop-link.util.ts`), the cTrader connect sheet's press opens
  cTrader's sign-in in the system browser through `GET /api/v1/ctrader/link/start?client=desktop` and a
  `/api/v1/ctrader/link/launch` URL, then waits: "cTrader's sign-in opens in your browser…"
  (`ctrader.link.desktopWaitLead`), with **Open the browser again** (`desktopOpenAgain`) and a 25 s stalled line. The
  page takes only its own `ctrader.<attempt>` record from `onReturn`; a `{ code }` record answers the wait and ends
  nothing, and a handoff within 13 minutes is redeemed (`POST /api/v1/ctrader/link/redeem`,
  `linkCTraderInDesktop` in `src/services/ctrader-link.service.ts`, `src/store/ctrader-trading.ts`). Any other shell
  (the flag off, or no `browserSignIn`, as in an unpackaged launch) shows "cTrader can't be connected in this app yet.
  Open openmarket.xyz in a browser to connect it." (`ctrader-connect-web-only`, `CTraderConnectDialog.vue`) in place of
  the disclosure and its button, with no Add accounts. The contract is the web repo's `docs/features/ctrader/README.md`,
  "The desktop app". Live verification pending: the desktop route needs a signed-in account with `fx-ctrader` and
  `fx-ctrader-desktop` on, a packaged build and a cTrader ID; the web-only notice needs `fx-ctrader` on, which a guest
  can light through `kiyo.flag-overrides` only in a dev build, so it needs the dev lane (source-read 2026-11-27,
  `78e0c2f534`).
- `ninjatrader-link-shell` in a shell whose bridge reports `browserSignIn` (packaged, not an AppImage), Connect in the
  NinjaTrader connect dialog opens NinjaTrader's sign-in in the system browser and the dialog waits. Since
  `2994fc9844` the dialog is a stepped card (`data-step`): on a first connect (`readConnectSeen('ninjatrader')` false)
  it opens on a picture step (`BrokerConnectPicture`), then the page step carries the facts
  (`ninjatrader-connect-disclosure`, `ninjatrader-connect-risk-line`) and Connect (`ninjatrader-connect-submit`), with
  `ninjatrader-connect-back` back to the picture once it was turned; the wait follows
  (`ninjatrader-connect-browser`: "NinjaTrader's sign-in is open in your browser. Finish there, then press Open
  OpenMarket within 2 minutes.", with `ninjatrader-connect-browser-cancel`); the page takes its own
  `ninjatrader.<attempt>` record from `onReturn` and redeems it. The wait ends after ten minutes; a handoff older than
  two minutes reads "That NinjaTrader sign-in can't be used anymore..." (`src/services/ninjatrader.service.ts`
  `linkInDesktop`, `src/store/ninjatrader-trading.ts`, `src/ninjatrader/desktop-link.ts`). Since `ac91429ffd` a
  refused record's `retryAfter` and `gate` reach the dialog: an `unavailable` refusal names who paused the sign-in
  ("NinjaTrader is limiting sign-ins right now." for `throttle`, "OpenMarket has paused new NinjaTrader sign-ins for a
  short time." for `links` or `all`, "Too many NinjaTrader sign-ins failed in the last hour." for `user`, "NinjaTrader
  sign-ins are paused for a short time." with no gate), then "Try again in {wait}." or "Try again later.", and Connect
  stays held until the wait runs out (`src/ninjatrader/refusal-copy.ts`, `refusal-hold.ts`,
  `NinjaTraderConnectDialog.vue`). Live verification pending: it needs a signed-in account with futures trading and
  the NinjaTrader flag on, a packaged build, and a NinjaTrader account.
- `signin-start-page` `/desktop/signin` reads "Sign in to the OpenMarket app" and "Checking your sign-in…" while it
  checks the account, then sends a signed-out visitor to `/auth?redirect=/desktop/signin` (live 2026-12-11, `61e5181b22`). Since `b81c907799` the route holds the boot splash until the page decides to stay, so a signed-out
  visit never paints the page (source-read). Since `f4bb7f889b` its two dead ends are state pages with the pill "Open the chart":
  `desktop-signin-expired` "This sign-in link has expired" ("It may have been started in another browser. Start the
  sign-in again from the desktop app.") and `desktop-signin-refused` "This page cannot finish the sign-in" ("Start the
  sign-in again from the desktop app."); both are source-read, since they need a signed-in browser.
- `signin-no-passkey` the shell's sign-in screen has no Passkey pill; Chromium's does (`login-signup-passkey-btn`).
  Both halves live 2026-11-12 on `74ccd3cdcc`: the shell frame `shell-login-prod.png` (one card, Google and X only) and
  Chromium's card on the dev lane.
- `signin-human-check` the Turnstile widget (`login-signup-turnstile`) sits between the address and "Email me a code";
  an unticked Cloudflare checkbox keeps the button off with "Complete the security check above to continue." A code
  step whose send has no token (a resend, or an address check that failed or ran out of time) runs its own check,
  `login-signup-code-turnstile`, and holds the send while Cloudflare's checkbox shows. "Email me a code" waits at most
  5 s for a token (`TURNSTILE_WAIT_MS`, `src/composables/useTurnstile.ts:114`; `abcb149af8` made it 10 s and
  `1b5ad78f88` put it back), showing only the button's loading state, while Cloudflare retries an error every 2 s
  (`retry: 'auto'`). Since `4fe6fb323e` (after `27fb2d4621`) a code auth-service refuses for its bot check
  (`LOGIN_CODE_HUMAN_CHECK_REQUIRED`, `src/components/dialogs/LoginCodePanel.vue:523`, `leaveForHumanCheck`) shows the error toast "We
  couldn't confirm you're human. Complete the check on the sign-in screen and request a new code." and returns to the
  address step, instead of "invalid code". Placement live in Chromium on the dev lane; the disabled state, the wait,
  the code step's check and the bot-check refusal need a sitekey that asks or a refusing auth-service, so they are
  source-read only (2026-11-10, `c2c02b7b42`; the line moved, unchanged, on `c7d4eccfac`, and again by 2026-12-09 on
  `e86b5bebe9`, where the function starts at `:523`).
- `signin-refusal` a refused sign-in or account action reads in the app's own words (`c93de362ff`,
  `src/utility/auth/auth-refusal.util.ts`): a failed password sign-in "Couldn't sign in with that email and password.
  Try again." on `login-signup-failure-line` ("Could not sign in ..." until `c00f65c3c5`, 2026-12-02, which gave the
  sign-in and account errors one "Couldn't" pattern; `auth.errors.failedPasswordLogin` in `src/locales/en.json`,
  source-read 2026-12-09 on `e86b5bebe9`), a passkey that timed out "That took too long. Try your passkey again.",
  and the code panel's send and create-account toasts (`LoginCodePanel.vue` `refusalLine`) "Too many tries. Try again
  in {time}." when a 429 names a wait. The password line is live 2026-11-14 on `c7d4eccfac` in Chromium on the dev
  lane as a guest, with the wording of that date; the passkey, rate-limit and create-account lines are source-read.
- `checkout-return-page` `/desktop/checkout-return` reads "Payment received" (`?product=<p>&session_id=cs_...`),
  "Checkout canceled" (`?product=<p>`; "Checkout cancelled" until `82d92add1e`, 2026-12-02, which moved the English
  bundle to American spelling) or "Billing updated" (`?flow=portal`) with `desktop-checkout-return-open`, wipes
  the query, and shows `desktop-checkout-return-invalid` with `desktop-checkout-return-chart` for anything else. Since
  `f4bb7f889b` that is the state page: `-invalid-title` "This link is not valid" and the pill "Go to the chart", a link
  to `/chart/`, with no detail line (live 2026-12-11, `61e5181b22`). Since
  `2bf8b7cd57` a market-data bag (`product=md-bag`) is paid only with its id, `&bag=<id>` of up to 64 letters, digits
  and hyphens: with it the page reads "Payment received"; without it the page reads invalid; with no `session_id` it reads the cancelled state ("Checkout cancelled" live 2026-11-21 on
  `92f4a841ef` and 2026-11-24 on `5a11c4970d`). The link the page then opens carries `bag` (`checkoutReturnLink`,
  source-read), and since `07dd64063f` the shell keeps it (live, see `checkout-shell`).
- `checkout-shell` the shell's `openmarket://checkout` handling: it logs `desktop: checkout <kind>`, brings the window
  forward (source-read; the drive did not read focus), and for a paid return loads
  `payment-status?product=<p>&session_id=<id>` in the window, with `&bag=<id>` when the return carried one; cancelled
  and portal leave the page as it was, and anything its parser refuses logs `desktop: dropped openmarket://checkout`,
  a repeated key or a `bag` outside 1 to 64 letters, digits and hyphens among them. Live 2026-11-24 on `5a11c4970d`
  through a scratch drive of the packaged dev build (see Driving): all four kinds, the window moving from `/chart/` to
  `/chart/payment-status?product=plus&session_id=cs_test_1`, a paid market-data bag landing on
  `payment-status?product=md-bag&session_id=cs_test_1&bag=0b1c2d3e-aaaa-bbbb-cccc-1234567890ab` (a guest's page reads
  "We could not find this order" for the made-up bag; `market-data-bag-return`, `src/pages/PaymentStatus.vue`), and
  `bag=bad%20id` dropped. Since `0d46716e6d` that bag page has no card: `market-data-bag-return-title`, `-desc`,
  `-chart` ("Open my chart") and `-plans` ("See my plan") sit on the page ground (live in Chromium 2026-11-25 on
  `ec531568de`; the shell loads the same page). On 2026-11-21 on `92f4a841ef`, before `07dd64063f`, the bag's link lost its id and the page
  read "Payment cancelled". Live again 2026-12-23 on `be62323078`, the packaged dev build on the production chart:
  `cancelled` and `portal` each logged `desktop: checkout <kind>` and left the window on `/chart/`, and `kind=bogus` and
  `bag=bad%20id` each logged `desktop: dropped openmarket://checkout`; the paid kinds were not driven, so no made-up
  session id was sent to production. The same four links gave the same four answers 2026-12-24 on `f8c62fa04d`, 2026-12-25 on `27d9246f9e` and 2026-12-26 on `66d0505d53`. A cold start's held landing, a real Stripe session and the page's own poll are still
  undriven.
- `discord-connect-shell` Connect Discord in the shell (`754f2671d2`, on production as `b3e1fb131a` since 2026-12-24): Settings, the share dialog's Post to Discord row and the ask-to-join card all run `startDiscordLink`
  (`src/utility/discord/discord-link-start.util.ts`). In the shell it opens `/chart/desktop/sign/discord` in the system
  browser and toasts "Connect Discord in your browser, then come back here."; it starts no link in the window, because
  Discord can finish one only in the browser that started it. For 30 minutes each return to the window reads the
  account once, until the link shows and the toast "Discord connected" says so. A deployed chart older than that commit
  sends the page itself to Discord, which the shell hands to the browser, so a link started there cannot finish. The
  shell's half, that the address leaves the window, is live 2026-12-24 on `f8c62fa04d`, 2026-12-25 on `27d9246f9e` and 2026-12-26 on `66d0505d53` (see
  [links](./links-menu-and-channel.md) `links-window-open`). The press, the toast and the re-read are live verification
  pending: they need a signed-in account.
- `discord-connect-page` `/desktop/sign/discord` redirects to `/connect/discord?from=desktop`
  (`src/pages/connect/discord.page.vue`, route `ConnectDiscord`). Signed out it goes to
  `/auth?redirect=/connect/discord?from=desktop`. Signed in it reads "Connect Discord", "Signed in as <username>"
  (`connect-discord-account`), what the bot can and can never do, "Only continue if you just pressed Connect in the
  OpenMarket app, and this is the account you use there. ..." and "Continue to Discord". Its card's testid names the
  state: `connect-discord-confirm`, `-leaving`, `-linked`, `-already`, `-cancelled`, `-taken`, `-otherBrowser`,
  `-wrongHost`, `-failed` or `-accountUnread`. With `from=desktop` the linked and already-linked cards say "You can close this
  tab and go back to the OpenMarket app." (`connect-discord-next`). A stopped link never says that: its card reads "Not
  connected", the reason and "Try again" (`connect-discord-retry`), for the desktop app too. A failure
  (`?error=discord_link_failed&reason=cancelled`) shows signed in or not, so a guest can read that state. The deployed
  page drew it 2026-12-25 on `27d9246f9e`: "Not connected", "Nothing changed. You can close this tab.", "Try again". It was opened
  inside the shell window (`/chart/connect/discord` stays there), not in a browser. The page in a browser and every
  signed-in state are live verification pending.
- `download-door` super search's `super-search-result-featureCommands:desktop-app-btn` "Download the OpenMarket desktop
  app" in a browser. The profile-menu row is signed-in only (a guest's profile button opens sign-in). Hidden in the shell, live on
  2026-11-09 (`27fb2d4621`, scratch Playwright drive of the unpackaged shell on the dev lane): super search for "desktop app" read "No results found" with no `desktop-app` row, and the
  control query "indicators" returned 72 rows in the same palette.

## How to get to it (user POV)

- In the app, press the top bar's Guest mode button, then Sign in with your browser. Finish in the browser and accept "Open OpenMarket?".
- In the app, upgrade a plan. Pay in the browser; the page says "Payment received" and opens the app on its payment
  status.
- In a browser, press Cmd+K and type "desktop app".

## Driving it with control-kiyotaka-desktop

Preconditions:

- Baseline from the [index](./README.md): `lane up`, and the lane served from this checkout. The pages run in plain
  Chromium with no account and call no backend, so `doctor`'s backend line may fail without blocking them (2026-12-10).
  On this machine the operator drives browser pages with Aside (`aside repl --incognito`); the reads below are the same.
  Pass `--incognito` every time: `aside repl --help` in CLI 2.26.1220.1820 lists it as a flag, so do not count on it as
  the default (read from the help on 2026-12-23, not driven).

- **Return and checkout pages.** For each URL, `control-kiyotaka-desktop browser --session <s> open about:blank`, then
  `open <url>`, then wait for `#skeleton-loader` to go (re-front with `browser --session <s> tab t1` between waits), then
  read every `[data-testid^=desktop-]` and `location.href`:
  - `http://127.0.0.1:<port>/chart/desktop/return#to=` plus `encodeURIComponent('openmarket://oauth/callback?code=x&state=y')`:
    `desktop-return-title`, `desktop-return-open`, and an href with no hash.
  - `.../desktop/return#to=https%3A%2F%2Fevil.example`: `desktop-return-invalid`, `-title` "This sign-in link is not
    valid", `-action` "Open the chart"
  - `.../desktop/checkout-return?product=plus&session_id=cs_test_1`: "Payment received".
  - `.../desktop/checkout-return?product=plus`: "Checkout canceled".
  - `.../desktop/checkout-return?flow=portal`: "Billing updated".
  - `.../desktop/checkout-return?kind=bogus`: `desktop-checkout-return-invalid` "This link is not valid".
  - `.../desktop/checkout-return?product=md-bag&session_id=cs_test_1&bag=0b1c2d3e-aaaa-bbbb-cccc-1234567890ab`:
    "Payment received". The same URL without `&bag=...`: `desktop-checkout-return-invalid`. `?product=md-bag` alone:
    "Checkout canceled".
  - `.../desktop/return#to=` plus `encodeURIComponent('openmarket://return?id=ninjatrader.0123456789abcdef0123456789abcdef&payload=<p>')`,
    with `<p>` the unpadded base64url of one-key JSON: `{"handoff":"<43 of A-Z a-z 0-9 _ ->"}` reads
    `desktop-return-title` "Signed in to NinjaTrader. Open OpenMarket to finish linking"; `{"code":"cancelled"}`
    (`eyJjb2RlIjoiY2FuY2VsbGVkIn0`) reads "NinjaTrader wasn't linked" with its line on `desktop-return-desc`. Swap the
    code for `region_unavailable`, `expired`, `disabled`, `paused`, `unavailable` or an unknown one. An id of `XYZ`
    reads `desktop-return-invalid`.
  - The same with `id=ctrader.0123456789abcdef0123456789abcdef` (`return-ctrader-page`, handoff and `cancelled` live 2026-12-11): a handoff
    payload reads "Signed in to cTrader. Open OpenMarket to finish connecting"; `{"code":"cancelled"}` reads "cTrader
    wasn't connected" with its line on `desktop-return-desc`. Swap the code for `region_blocked`, `expired`,
    `wrong_user`, `disabled`, `unavailable` or an unknown one.
  - `.../desktop/signin`: lands on `/chart/auth?redirect=/desktop/signin`, "Sign in or create an account". A read
    before the account check settles sees the page itself, with no `desktop-` testids, so read again before calling
    it a miss.
- **The shell's checkout handling (no lane; a scratch script).** After a lane that packs (`returns`, or
  `pnpm package:dev` in `desktop/`), launch `desktop/dist-app/mac-arm64/OpenMarket.app/Contents/MacOS/OpenMarket` with
  Playwright's `_electron` (`executablePath`, `args: ['--user-data-dir=<fresh dir under desktop/.verify-userdata/>']`,
  `OPENMARKET_DESKTOP_URL` set to the lane's `/chart/`), take the site page through `tools/verify/shell-page.mjs` and
  wait for a BTC title. For each link, spawn the same executable with the same `--user-data-dir` and the link as its
  last argument: the second instance exits `0` and the first takes the link, as the `returns` scenario's argv step
  does. Read the shell's `desktop: checkout <kind>` or `desktop: dropped openmarket://checkout` line, then
  `globalThis.openmarketShell.page().getURL()` from `app.evaluate`. Links: `openmarket://checkout?kind=cancelled&product=plus`,
  `?kind=portal`, `?kind=bogus`, `?kind=paid&product=plus&session_id=cs_test_1`, and the bag,
  `?kind=paid&product=md-bag&session_id=cs_test_1&bag=0b1c2d3e-aaaa-bbbb-cccc-1234567890ab`, and a refused bag,
  `?kind=paid&product=md-bag&session_id=cs_test_1&bag=bad%20id`. A guest's payment-status page read "Confirming your
  payment" for the made-up plus session and "We could not find this order" for the made-up bag; nothing is charged.
  Read the URL six seconds after each link: a dropped link leaves the previous one's address. Report it as a scratch
  drive.
- **No passkey in the shell.** `control-kiyotaka-desktop capture <dir>/shell-login-prod.png --prod --path '?login=1'`
  shows no Passkey pill; the same dialog in Chromium (`browser ... click '[data-testid="profile-guest-mode-btn"]'`)
  shows one.
- **The card and its human check.** In Chromium on `/chart/auth` (the signin page lands there), read every
  `[data-testid^=login-signup]` with its text and `disabled`, then type an address and read again. The address field
  has no testid: it is `input[name=email]`, and the native-setter and `input`-event form below fills it. Prove the
  placement with `compareDocumentPosition`: the email input, then `login-signup-turnstile`, then
  `login-signup-submit-btn`. On the dev lane the submit is disabled while the address is empty and enabled once it is
  typed; a disabled submit with the field message "Complete the security check above to continue." needs a sitekey
  that asks for the checkbox.
- **The refusal line.** On the same card, click `login-signup-use-password-btn`, type an address that has no account
  (`nightly-refusal@example.com`) and a password of 8 to 60 characters (`passwordRules`, `src/helpers/inputRules.ts`; 8 to 20 before `058bc8ccc3`)
  with keystrokes (Playwright `pressSequentially`), press Log In (`login-signup-submit-btn`), and poll
  `login-signup-failure-line` for "Couldn't sign in with that email and password. Try again." ("Could not ..." until
  `c00f65c3c5`; match on "sign in with that email and password" to read either); type one more character
  and read it empty. On 2026-11-14 a pass that set both fields with Playwright `fill()` left Log In disabled for 30 s
  (cause not isolated); the keystroke pass turned it on. One attempt per run: the address is a real auth-service call.
- **Download door.** In Chromium, once the chart shows its guest button, close whatever overlay covers it (the
  "Draw by holding" tip's `ink-tutorial-close` or the guest signup prompt's `guest-signup-modal-close-btn`; see
  Gotchas) and poll until no `.dialog-overlay` remains, then click `global-nav-search-btn`,
  then `browser ... fill '[data-testid="super-search-input"]' 'desktop app'`, wait about three seconds, and read
  `super-search-result-featureCommands:desktop-app-btn`. If `fill` answers "Element not found" while the input is in
  the DOM, set the value from `eval` instead: `Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,
  'value').set.call(i, 'desktop app'); i.dispatchEvent(new Event('input', { bubbles: true }))` on
  `i = document.querySelector('[data-testid=super-search-input]')`, wrapped in an arrow function that runs at once:
  agent-browser's `eval` shares one global scope across calls, so a second top-level `const i` throws "Identifier 'i'
  has already been declared". Either way the row is the only result.
- **Proof.** One PNG per page plus the read testids and href; the two sign-in frames side by side.

## Gotchas

- When `aside guide` ends with "Aside CLI <version> is available", stop the browser steps and report them as blocked: the
  operator updates Aside, and agent-browser is no substitute for that stop. On 2026-12-16 (`2.26.1215.1717` over
  `1.26.1126.1735`) no page in this guide was read for that reason, and again on 2026-12-17. The line is the guide's last, so read to the end.
  On 2026-12-18 Aside ran `2.26.1215.1717` and its guide ended with no such line, so the pages were read again. On
  2026-12-19 it ended with the line again (`2.26.1218.1125` over `2.26.1215.1717`), so no page was read.
- When `aside repl` answers "Could not connect to Aside at http://127.0.0.1:21420" while `lsof` shows its daemon
  listening (2026-12-15: no answer to a plain `curl` in 30 s), the daemon is wedged; it is the operator's, so do not
  restart it. Read the pages with `control-kiyotaka-desktop browser` (agent-browser) and the recipe above, and say so in
  the run notes. It was wedged again on 2026-12-23 (CLI 2.26.1220.1820, the daemon listening, `curl` no answer in 5 s).
  Four agent-browser sessions side by side then read all 17 states. Read a testid's text as
  `(e.innerText || '')`: the state pages' mark, eyes and glance are SVG nodes with no `innerText`, and a bare `.trim()`
  throws on every poll. Under a load average near 27 the first cold load of a page can show the app's boot failure page
  ("Startup is taking longer than expected", `[failed to load external] main.ts`) or keep `#skeleton-loader` past
  40 s; open the PNG, and read the page again before calling it a miss (the retry booted in 31 s).
- The deployed pages are no stand-in for the dev lane. On 2026-11-20 Playwright's headless Chromium asked
  `https://openmarket.xyz/chart/desktop/return`, `/chart/desktop/checkout-return`, `/chart/desktop/sign` and `/chart/`
  itself, and each answered Cloudflare's interstitial ("Performing security verification", "Verify you are human")
  with no app markup: no `desktop-` testid rendered and the chart's title never named BTC. That is the site's bot
  check working; do not work around it. The shell's own production launches (`window`, `capture --prod`) were not
  challenged the same night. With the dev lane down, report the browser pages as blocked.
- A valid return or checkout-return state fires `openmarket://` on mount, and macOS hands it to whichever
  `xyz.openmarket.desktop` bundle is on disk. A packing lane can leave its pack in `desktop/dist-app/`: on
  2026-12-18, after `notify`, `update` and a scratch copy of `notify`, `doctor` counted one copy there, and the first
  valid return page was read with it on disk.
  Nothing launched, but delete the run's own `desktop/dist-app/` before reading these pages, and check with
  `pgrep -fl 'dist-app/.*/OpenMarket'` afterwards.
- A page that opens the app on mount draws late in headless Chromium. On 2026-11-21 the first Playwright screenshot of
  every valid return and checkout-return state was a 4.7 KB white frame, taken two seconds after its testids read
  correctly with the tab visible; a second screenshot three seconds later drew the card. The invalid states, which
  open nothing, drew on the first shot. Shoot those pages twice and open the PNG. The same held in Aside on 2026-12-10:
  every card state shot 1.2 s after its testids was a 6.8 KB white frame, a shot 4 s later drew the card, and the
  state pages drew at once. The white frame is the app's unload veil, not the page: the mount's `openmarket://`
  hand-off fires `beforeunload`, `index.html` puts `kiyotaka-unloading` on `<html>` (an opaque `::before` over
  everything, the vite pill included), and since no navigation commits, its 4000 ms timer takes it off. On 2026-12-13,
  on `597a708095`, Aside read the class on `<html>` at 1.5 s with the card at opacity 1 behind it, and no class at 6 s
  with the card drawn. Wait until `html.kiyotaka-unloading` is gone before the shot.
- `tests/pages/desktop/checkout-return.page.spec.ts` failed on its "Checkout cancelled" words until `d3f6c2ce98`
  (2026-12-25); it passes on `66d0505d53` (`tests/pages/desktop` and `tests/utility/desktop`, 8 files, 42 tests).
  `bedda5a2bb` deleted `tests/pages/desktop/sign.page.spec.ts`; `sign.page.builder.spec.ts` stays.
- The checkout-return page reads `flow`, `product`, `session_id` and, for `product=md-bag`, `bag`, not `kind`; `kind` exists only on the
  `openmarket://checkout` link the page builds. `?kind=portal` alone is invalid.
- `open` of the same route with only a new hash does not remount the page. Go through `about:blank` between URLs.
- agent-browser's headless tab drifts to `hidden`, and the boot splash waits on `requestAnimationFrame`, so a page read
  too early sees no testids and a splash frame. Re-front the tab and wait for `#skeleton-loader` to disappear. A DOM
  read can succeed while the frame still comes out blank: on 2026-10-31 two of seven page PNGs were a 3.7 KB white
  frame with every testid read correctly. Run `browser --session <s> tab t1` right before `screenshot`, not only between
  waits; the re-shot frames drew. agent-browser takes a tab id (`t1`); on 2026-11-04 `tab 1` answered "Expected a tab
  id like `t1`".
- The pages wipe their hash or query on mount, so read `location.href` after the wipe to prove it and keep the URL you
  opened in the run notes.
- `browser ... keyboard type 'desktop app'` after the search click left `super-search-input` empty on 2026-11-01, with
  the input focused, so the panel kept its default shortcuts and showed no `desktop-app` row. `fill` on the input's
  testid put the words in and the row came. On 2026-11-02 `fill` on the same testid answered "Element not found" right
  after the search click, while a DOM read found `super-search-input` present, visible and focused
  (`document.activeElement` was the `.ssv3-pill-input`); setting the value through the native setter and an `input`
  event (see Driving) listed the row at once. A missing row after `keyboard type` or `fill` is the driver, not the
  door: read the input's value and the DOM before calling it a miss.
- With candles on the lane, a fresh guest chart raises one of two overlays over `global-nav-search-btn`: the guest
  signup prompt ("See what moves price.", `.dialog-overlay`, `guest-signup-modal-close-btn`, `GuestSignupPromptDialog.vue`)
  or the "Draw by holding" tip (`ink-tutorial`, `ink-tutorial-close`). It is not the first-run onboarding, which never
  starts for a guest. agent-browser's click answers "is covered by <div.dialog-style.dialog-overlay>". On 2026-11-02 a
  click right after the guest button appeared went through, a click after a minute hit the overlay, and one close
  click reported done while the overlay still intercepted 1.5 s later. On 2026-11-04 the first load showed the prompt,
  and a reload in the same session showed the tip instead. Read which close testid the overlay holds, click it, and
  poll until no `.dialog-overlay` remains before the search click. The prompt is what stops the `links` lane (see
  [links](./links-menu-and-channel.md)).
- A page read that returns no `desktop-` testid with `#skeleton-loader` still present after a minute is a hidden tab,
  not the page: on 2026-11-01 the invalid return page and the expired sign request both read empty that way on the
  first pass, and read correctly after two polls when `tab t1` ran before every poll. Re-front before each read, not only
  before the screenshot.
- A shell older than `07dd64063f` shows a paid market-data bag as cancelled: its `checkoutLanding` leaves `bag` off the
  payment-status address, and an empty bag id is the page's cancelled state (live 2026-11-21 on `92f4a841ef`; fixed
  and live 2026-11-24 on `5a11c4970d`). A released 0.1.11 build predates the fix, so read the build before reading
  "Payment cancelled" after a bag's paid return as a regression.
- No lane signs in through the browser end to end. `open 'openmarket://oauth/callback?...'` with no pending sign-in only
  logs `desktop: sign-in return dropped, none-pending`.
