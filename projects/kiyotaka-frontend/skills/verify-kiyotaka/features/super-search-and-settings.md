# Super Search, settings pages and the guest wall

Super Search is the command palette a user opens from the `Search or ask
anything ⌘K` capsule in the top navbar (`global-nav-search-btn`). One query searches panels, commands, themes,
formulas and more, and a row runs its action. The Settings pages dialog holds
keyboard shortcuts, performance, language and release notes, and a guest can
open all four.
Every guest-walled control raises the same sign-in dialog, and this entry is
where that shared wall is described.
Source re-read 2026-12-29 on `origin/main` `93419404a9` (51 commits past
`51adabb614`), not driven (Aside reported a newer CLI again): Agents is now
`Connect your AI` and `Your AI` (`connect-ai-window`); the newest release is
`4.70.0` with a window of its own (`release-ai-window`); a clan has a trade
history (`ss-clan-trade-history`); `Post to Discord` is behind `integrations`
(`share-discord`). The clan and Board settings were traced for the first time.
Source re-read 2026-12-28 on `origin/main` `51adabb614` (81 commits past
`9ba696da18`), not driven (Aside reported a newer CLI again): Telegram can be
connected and posted to (`connect-telegram`, `share-telegram`, dark behind
`telegram-bot`); a launch flag can reach a signed-out visitor
(`guest-launch-flags`).
Source re-read 2026-12-27 on `origin/main` `9ba696da18` (231 commits past
`66d0505d53`), not driven (Aside reported a newer CLI again): launch
windows open from `Watch`, not a badge (`set-notes`); the Black Friday sale
is gone; pay buttons say `Terms apply.` (`plans-pay-terms`); a clan has a
bell (`ss-clan-bell`).
Source re-read 2026-12-26 on `origin/main` `66d0505d53` (124 commits past
`27d9246f9e`), not driven (Aside reported a newer CLI again): `New dashboard`
needs a flag and `What's new in wrun` opens the editor's news page
(`ss-new-doors`); `New feed` is hidden everywhere; clans can charge a price
(`ss-clan-paid`).
Source re-read 2026-12-25 on `origin/main` `27d9246f9e` (67 commits past
`f8c62fa04d`), not driven (Aside reported a newer CLI again): release 4.69.0
is a weekly roundup, so `?whatsnew=latest` no longer opens the What's new
window (`set-weekly-roundup`); Super Search adds `New dashboard`, `Creator
feeds`, `Indicator stats`, `Integrations` and `What's new in wrun`; the CME
form is a new contract form (`cme-contract-form`); clan and call changes are
in `ss-social-1225`.
Source re-read 2026-12-24 on `origin/main` `f8c62fa04d` (82 commits past
`be62323078`), not driven (Aside reported a newer CLI again): the
plans page sells CME data as two halves with a Plus price (`plans-page`);
a clan opens in its Lobby with rooms on the left (`ss-social`); the Board
says post where it said om; `Post to Discord` and `/connect/discord` are
new (`share-discord`, `connect-discord`); a guest on a profile link gets
the sign-in card (`guest-profile-link`); undo takes a theme change back.
Driven 2026-12-23 on `be62323078`, lane `18150`, a no-session lane
driven with agent-browser (Aside would not connect), backend
unreachable: the palette's Screener, date range, PM Signal and Stats
rows, a theme change and back, the chart's right-click menu, the
shortcuts page, and `/chart/pricing`.
Created 2026-10-27; last DRIVEN on
2026-12-18 against product tree `e807755591` (`origin/main`, 72 commits
past `a3d2fa60f4`), lane `18140`, a no-session lane through Aside's REPL
with the backend unreachable: `global-nav-search-btn` (`Search or ask
anything ⌘K`) opened `super-search-overlay` with the bubbles
`super-search-bubble-<indicators|tools|settings|shortcuts>-btn`; `theme`
listed the eight colour themes (`super-search-result-themes:color:<name>-btn`,
Seoul first), `themes:shuffle` and the `dark`, `gray` and `cream` modes;
a right click on the chart listed `chart-ctx-settings`, which opened
`settings-panel` with `settings-target-picker-btn`,
`settings-search-btn` and `settings-page-list`; the Watchlist and
Indicator editor walls read `Verify your email to unlock <feature>`.
Source re-read 2026-12-22 on `38b24349f1`, not driven (Aside again
reported a newer CLI): the top bar has a plans door and `/pricing` shows
the plans page (`plans-page`); Super Search adds three feeds rows (see
`feed-catalogue` in the feed views guide) and loses the Pulse page's row
(`8393f7bc43`); the top bar's Board button is gone, and the Board still
opens from Super Search (`b15dc1ca37`, `ss-social`).
Source re-read 2026-12-21 on `bf2f6b1f7b`, not driven (Aside again
reported a newer CLI): a member's clan page was the wall first, with no
band and no chat (`97acaaaa8a`; replaced by the Lobby and rooms in
`b3419a5439`, `ss-social` clan board); the clan trades
sheet adds a Lighter door and keeps a disconnected broker's shared row
(`0cb1d866a5`, `d05498c61e`); an article's cards draw in one frame and
are chosen inside the block menu (`a1b305f9da`, `124e2c98c0`); a post
has one shape on every surface, the role beside the time
(`0cbfac37fe`); a chart capture that fails on a foreign abort toasts
`Failed to take screenshot` and closes the dialog (`95397b1cc0`; signed
in, a guest's camera is walled); Super Search finds the renamed crypto
Screener markets by their old names (`411fa4741d`, see the panels
guide's `rp-etf`).
Source re-read 2026-12-20 on `05209501ae`, not driven (Aside reported a
newer CLI): the Board's call pill reads `Notify me` and `Notifying`, a
graded call's notice is named, a call's chart draws on every market
(`4d1dcbe8d7`), the right column follows the feed (`5070983efa`), and
Super Search's `Date range` rows no longer throw when built outside a
component, which took every local row of that search down with them
(`2b1b116845`, see the boot guide's `boot-date-ranges`).
Source, not driven: `/wrapped` opens the story over the chart (see the
boot guide's `boot-wrapped`); no one is shown a share's use count any
more, the maker included (`1a8f37e4d5`); Board search says when it fails
(`social-search-failed`, `social-search-retry`) and finds `$`-prefixed
markets (`fa31bd89c5`); a rate-limited clan line says why and counts down
(`9004e92af3`); the mod queue shows reply reports (`183b85427a`); a live
stream shows `stream-health-capsule` when it drops or catches up
(`dcb587443d`). Before that, last DRIVEN on
2026-12-06 against product tree `f3e42e8cc2` (`origin/main`, 475 commits
past `5e29a3a700`), lane `18124`, a no-session lane, through Aside's REPL:
the Settings nav in `ACCOUNT`, `APP` and `HELP` groups with its own
`Appearance` page and `Language` for the old Preferences page, names in
sentence case (`Keyboard shortcuts`, `Release notes`, `Scales and
spacing`, `Trading hours`, `On screen`), Chart settings' pages as a tab
strip with a glyph Reset, the `Lite charts off` notice at the bottom
centre, and the layout tab keys missing from the shortcut list (a product
gap). Before that, last DRIVEN on
2026-12-03 against product tree `9bee4fa4a1` (`origin/main`, 53 commits past
`2c7f921bfc`), lane `18123`, a no-session lane: `variational` and `link
variational` still list only `symbols:open-search-btn`, now for three
reasons (see the Polymarket row below); no palette row was added, removed
or renamed in the range. Before that, last DRIVEN on
2026-12-02 against product tree `2c7f921bfc` (`origin/main`, 101 commits past
`336a641123`), lane `18121`, a no-session lane: under the `om-social-network`
override Board settings' Notifications page has no `Trading focus` row
(`5c2b30d0a9`, see `ss-social`); Super Search gained
`featureCommands:svp-mode-levels-only` (see `ind-svp-levels-only`), and
`attached exits` lists no row for a guest (`trade:futures-exits-follow`
needs futures trading, `7865db4491`). Source, not driven: the Black Friday
chart strip now runs to 2026-12-03 08:00 UTC and speaks to Free members only
(`6b8e878562`). Before that, last DRIVEN on 2026-12-01 against product tree
`336a641123` (`origin/main`, 32 commits past
`51a3af0e08`), lane `18113`, a no-session lane, under the
`om-social-network` override: `board` lists the new `Clans` and `Articles`
rows and no `My vibes`, and Board settings has seven pages with no Vibes
(see `ss-social`). Source, not driven: the signed-in Alert lines look rows
(see `ss-alert-look`). Before that, last DRIVEN on
2026-11-30 against product tree `51a3af0e08` (`origin/main`, 40 commits past
`ae816e402e`), lane `18112`, a no-session lane: Appearance's Chart fold
gained `Crosshair Style` and `Crosshair Width` (see `set-crosshair`);
Session breaks on the Trading Hours page now shows `Break color`, `Break
style` and `Break width` (see `set-session-breaks`); Release Notes leads
with `4.62.0 Latest` and its pane opens on the row's title (see
`set-notes`); under the `om-social-network` override, `board` lists the
social rows and `Board settings` opens for a guest (see `ss-social`). The
settings search still shows a row inside a closed fold as a blank gap (see
Gotchas). Before that, last DRIVEN on
2026-11-29 against product tree `ae816e402e` (`origin/main`, 25 commits past
`511ce25e50`), lane `18111`, a no-session lane: the empty box's directory
now puts Build your own in the right column with Convert from Pine first
(see `ss-open`), the new `Zoom price with time` switch worked from Super
Search and from Scales & Spacing with no wall and stretched a Manual price
range on a body zoom (see `set-zoom-price`), and the password pane refused
7 and 61 characters and took 60 (see `guest-refusal`). Before that, last
DRIVEN on
2026-11-28 against product tree `511ce25e50` (`origin/main`, 125 commits
past `a79bf68710`), lane `18110`, a no-session lane: Chart settings is now
a list of pages (`set-pages`), Super Search's `Price line width` row opened
Scales & Spacing on that row, the settings search found `tooltips` but
showed the row blank (see Gotchas), and Shift+T opened My layouts with no
wall (`set-layouts`). Not driven: the Trading page (an account that draws
on a chart), the Events rows (`market-events` flag), `Save as theme` past
its wall. Before that, last DRIVEN on
2026-11-27 against product tree `a79bf68710` (`origin/main`, 78 commits past
`1d1a3e1410`), lane `18109`, a no-session lane: `dark` listed
`super-search-result-themes:mode:dark-btn` (`Dark Mode OFF`) on a
`body--light` page; `release notes` and `Enter` opened Release Notes with
86 rows led by `4.61.0 Latest`, `4.59.0`, `4.53.0 Spotlight`, `4.50.0`
(the guest JWT counted 84 the night before and named no `4.50.0`; the
releases table has no diff, so the extra rows follow the viewer's audience,
not traced); `editor` opened the Script Editor drawer with no wall; every
wall read as the email card (`Verify your email to unlock <feature>`,
empty address). Before that, last DRIVEN on
2026-11-26 against product tree `1d1a3e1410` (`origin/main`, 76 commits
past `ec531568de`), lane `18108`, a guest JWT: Super Search's `release
notes` row opened Release Notes with 84 versions led by `4.61.0 Latest`
(see `set-notes`), and the guest's `/chart/plans` showed the new `Strategy
backtest` row and the Plus card's backtest line, with no `Custom
intervals` line (see `plans-page`); `voice` listed no voice row. Not
driven: the checkout buttons' busy look (signed-in). Before that, last
DRIVEN on 2026-11-25 against product tree `ec531568de` (`origin/main`, 142 commits
past `8cd7ad448e`), lane `18107`, a guest JWT: Super Search's `release
notes` row opened Release Notes with 83 versions led by `4.59.0 Latest`
(see `set-notes`), and the guest's `/chart/plans` drew no Black Friday sale
(see `plans-page`). Not driven: the palette's typed store search for
indicators (`wrunRegistry`, from two characters) and every signed-in row.
Before that, last DRIVEN on
2026-11-24 against product tree `8cd7ad448e` (`origin/main`, 269 commits
past `92f4a841ef`), lane `18106`, a guest JWT with the backend answering:
the plans page's live-data section with its new US options card, its place
above `Compare features` and the US stocks billing switch, and a guest's
US-options `Add` raising `Purchases` (see `plans-page`); the new
`OPRA real-time options data` row for a guest (see `ss-opra-data`); no
`Draw a trade` and no voice row; an OSI code listing no contract row (see
`ss-long-code`); Release Notes, still 82 versions (see `set-notes`); and
the walls `watchlist`, `script-editor`, `news`, `multi-chart`, `billing`
and the TPO chart type's `Time Price Opportunity`. Not driven: the cart
with a plan in it and the live-data ask after Get Plus (signed-in), and the
sign-up marketing box (needs a fresh email and a code). Before that, last
DRIVEN on 2026-11-21 against product tree `92f4a841ef` (`origin/main`, 103 commits past `7c937b0a1f`),
lane `18104`, a guest JWT with the backend answering: digits
typing an interval into the palette (see `ss-typed-interval`); the rows
`plans` (`See OpenMarket plans`, which opens `/chart/plans` in a new tab),
`trade panel` with its `⌥ ⇧ T` chord, and no row for `ctrader`, `black
friday`, `one click` or `ninjatrader` (see `ss-rows`); the plans page at
its new address with `/chart/plus` redirecting to it (see `plans-page`,
rewritten); the footer timezone menu with its `Exchange` row and search
(see `set-timezone`, rewritten); Release Notes with 82 versions led by
`4.53.0` (see `set-notes`); a first settings nav click that took, five
times in five (see Gotchas); and the guest walls `watchlist`, `news`,
`script-editor`, `multi-chart`, `alert`, `chart-actions`, `billing` and
`default`. Not driven: the Black Friday surfaces, a Max holder's look,
the moved-member card and the plan limit messages (signed-in). Before
that, last DRIVEN on
2026-11-20 against product tree `7c937b0a1f` (`origin/main`, 82 commits past
`413f86e5af`, lane `18104`, a no-session lane with the backend unreachable):
Super Search whole on its first frame, `channel` leading with the Parallel
Line tool, `one click trading` listing nothing, `auto scale` listing
`axis:auto-scale` (see `ss-rows`); the settings pages with all ten nav items
and a first nav click that did not take (see Gotchas); Release Notes with 84
versions led by `4.53.0` and no `4.57.0` row (see `set-notes`); the Lite
charts chip, card and Performance switch (see `set-lite`); the plans page
with no member-only content (see `plans-page`); and the Watchlist and editor
walls as verify-email cards. Not driven: any guest wall, the moved-member
notice and `Add a year`, and share links. Before that, last DRIVEN on
2026-11-19 against product tree `413f86e5af` (`origin/main`, 184 commits past
`cff04f9a01`, lane `18103`, a guest JWT with the backend answering):
`global-nav-search-btn` and `release notes` to
`super-search-result-settings:tab:notes-btn`, whose page led with `4.53.0`
(82 versions) and, under the `pane-sides` dev override, with `4.56.0` (83;
see `set-notes`), and `/chart/plus`'s broker answer in its plain wording (see
`plans-page`). Before that, last DRIVEN on
2026-11-18 against product tree `cff04f9a01` (`origin/main`, 79 commits past `60b7e6b190`, lane `18103`,
a guest JWT on the internal gateway): `dark mode` to
`super-search-result-themes:mode:dark-btn` (`Dark Mode OFF`) and back,
`options chain` (no rows), `polymarket` and `variational` (only
`symbols:open-search-btn`), the Watchlist (`watchlist`), editor
(`script-editor`) and heatmap (`orderbook-heatmap`) walls, and `/chart/plus`
(see `plans-page`). Before that, last DRIVEN on
2026-11-17 against product tree `60b7e6b190` (`origin/main`, 60 commits past `6bfc742bc8`, lane `18103`, a no-session lane on the internal gateway: the backend was unreachable, so there was no guest token; see the README's Baseline preconditions): Super Search's
`theme` fill (four theme rows and a `THEMES 12` group) and, with no
session, the wall's other face: every `handleGuestAccess` door (Indicators
Add, Watchlist, Indicator Editor) raised `Verify your email to unlock
<feature>` with an empty address, because the account was neither a guest
nor verified (see Gotchas). Before that, last DRIVEN on
2026-11-16 against product tree `6bfc742bc8` (`origin/main`, 187 commits past
`c7d4eccfac`), lane `18103`, a guest-JWT lane on the internal gateway: a long
market code in the palette (see `ss-long-code`), the Highlights and Clean
look rows (see `set-highlights`), and the plans page at `/chart/plus` (see
`plans-page`). Before that, last DRIVEN on
2026-11-14 against product tree `c7d4eccfac` (`origin/main`, 62 commits past
`963af59de1`), lane `18103`, a guest-JWT lane with the v2 gateway pointed at the public `wss://api.chart.ore.openmarket.xyz/v2/` (see the README's Baseline preconditions): the price line style rows (see `set-price-line`), the
Tooltips row and switch (see `set-tooltips`), a typed `EURUSD` in the palette
(see `ss-forex`), the absent trade rows, the password pane's refusal line (see
`guest-refusal`) and Release Notes for a guest. Before that, last DRIVEN on
2026-11-13 against product tree `963af59de1` (`origin/main`, 87 commits past
`74ccd3cdcc`), lane `18103`, a guest-JWT lane: the `Settings` row and its
dialog (see `ss-settings`), `performance`, the formula gate (see
`ss-formula`), Release Notes still leading with `4.53.0` for a guest (see
`set-notes`), `editor`, a `Fixed Range Volume Profile` tool row, and the
`watchlist`, `script-editor` and `indicators` walls. Before that, last DRIVEN on
2026-11-12 against product tree `74ccd3cdcc` (`origin/main`, 113 commits past
`c2c02b7b42`), lane `18103`, a guest-JWT lane: the first-row cursor, joined
words, the Tape section row, `Go to date` and the typed interval (see
`ss-cursor` and `ss-typed-interval`), plus the `watchlist`, `script-editor`,
`indicators` and multi-chart walls. Before that, last DRIVEN on
2026-11-10 against product tree `c2c02b7b42` (`origin/main`, 60 commits past
`32dd0c6354`), lane `18103`, a guest-JWT lane. Driven that day: the palette's
one row per action (`chat`, `hide all drawings`, `magnet`, `keyboard
shortcuts`, `candle`, `spline`, see `ss-one-row`), `dark` flipping
`body--light` to `body--dark` and back, `expand` running full chart with no
pointer, `editor` to `panels:Editor`, `Meta+/` to the four-page nav, and the
Lite charts notice on a cold boot reading its words (the raw-key gap is
closed, see Gotchas). Before that, last DRIVEN on
2026-11-09 against product tree `32dd0c6354` (`origin/main`, 60 commits past
`943281a2eb`), lane `18103`, a guest-JWT lane. Driven that day: `dark` flipping
`body--light` to `body--dark` and back, `heatmap` listing the indicator rows and
the two commands, `editor` to `panels:Editor`, the empty palette's
`super-search-keycap` (`⌘ K`), the clear control's new name `Clear`, the
Performance page and Lite charts (see `set-lite`), the `4.53.0` Release Notes
row first, and the timezone list (`UTC-8 Los Angeles`). Before that, last
DRIVEN on 2026-11-08 against product tree `943281a2eb` (`origin/main`, 59 commits past
`dced88e06a`), lane `18103`, a guest-JWT lane. Driven that day: `dark`
toggling `body--light` to `body--dark` and back with no wall, `heatmap`
listing the heatmap indicator rows and the `heatmapMagnifier` and
`openHeatmapPanel` commands, the footer's timezone menu (see `set-timezone`),
and a heatmap kind pill raising `orderbook-heatmap`. Before that, DRIVEN on
2026-11-07 against product tree `dced88e06a` (`origin/main`, 81 commits past
`8bcd72f8f5`), lane `18103`, a guest-JWT lane. Driven that day: `ninjatrader`
listing only `super-search-result-symbols:open-search-btn` (the new
NinjaTrader row is absent for a guest, see Gotchas), `release notes` to the
Release Notes page (82 versions, `4.53.0 Latest Spotlight The US tape.`
first; nav `settings-pages-nav-{shortcuts,language,notes}-btn` only),
`editor` to `super-search-result-panels:Editor-btn` and the drawer, and
`dark mode` to `themes:mode:dark` (`Dark Mode OFF`, then `ON`) flipping
`body--light` to `body--dark` and back. Before that, DRIVEN on
2026-11-06 against product tree `8bcd72f8f5` (`origin/main`, 119 commits past
`87a325f4ab`), lane `18103`, a guest-JWT lane. Driven that day: `anchored vwap`
listing an indicator row with its cover and a tool row tagged `Drawing tool`
(see `ss-rows`), `release notes` to the Release Notes page (82 versions,
`4.53.0 Latest Spotlight The US tape.` first) and the `4.53.0` spotlight with
its `Open AAPL on Trades` (see `set-notes`), `editor` to the drawer, and the
`watchlist` wall. Before that, DRIVEN on
2026-11-05 against product tree `87a325f4ab` (`origin/main`, 123 commits past
`8436920004`), lane `18103`, a guest-JWT lane. Driven that day: `carbon`
listing `super-search-result-themes:color:CarbonCore-btn`, whose click set
`theme-carbon`; `editor` opening the drawer (`New indicator`, `No indicators
yet`, `No script open`) with no wall; `Meta+/` (nav `shortcuts`, `language`,
`notes`) and Release Notes (`4.49.0` newest); the camera's `screenshot` wall
and its sign-in card with the Turnstile hold (see the wall bullet); and
`/chart/?twofa=true` (address cleaned, `twofa-verify-code-input` shown).
Before that, DRIVEN on
2026-11-04 against product tree `8436920004` (`origin/main`), lane `18103`, a
guest-JWT lane with the gateway resolving. Driven that day: `hide candles` and
`show candles` (`metadata[0].isHidden` true then false), `editor` opening the
drawer, `Meta+/` (nav `shortcuts`, `language`, `notes`), Release Notes (81
versions, `4.49.0` first), the rebuilt one-card sign-in wall from the
Watchlist seat (`watchlist`), its password pane, the `alert` wall, and
`?twofa=true` (`auth-return`). Before that, DRIVEN on
2026-11-03 against product tree `215896e614` (`origin/main`), lane `18103`, a
guest-JWT lane with the gateway name mapped in the browser (see the README).
Driven that day: `SPY / GLD`, which **charts the ETFs again** (`NYSE SPY /
GLD`, title `SPY / USD / GLD / USD`, 252 bars; see Gotchas), `hide candles`
and `show candles` (`candles-visible:off` then `:on`, `metadata[0].isHidden`
true then false), `volt` (`theme-kiyotaka`) and back through `terracotta`
(`theme-percept`), `gray` raising `light-mode`, `editor` listing
`super-search-result-panels:Editor-btn`, `Meta+/` to Keyboard Shortcuts
(nav `shortcuts`, `language`, `notes`), Release Notes (81 versions, `4.49.0`
first, no `4.52.0`, the list scrolling inside `.rn-sidebar__scroll`), the
walls named in the guest-wall bullet, and the new sign-in return flags
(`auth-return`). Before that, DRIVEN on 2026-11-02 against product tree
`a4488341f6` (`origin/main`), lane `18103`, a guest lane with no JWT.
Driven: the empty box (`super-search-directory`
present, no `super-search-section-toggle-*`, no starters), `liquidations`
listing the Tape row (`super-search-result-panels:Tape-btn`, the retired
panel's alias), `tape sounds` listing `super-search-result-tape:tape-toggle:sound-btn`
(`Tape sounds · Tape: play a sound on live prints`, `OFF`; listed for a
guest, not clicked), `clips` and `pepe` listing nothing, `Volt`
(`theme-kiyotaka`) and Terracotta back, `Dark Mode` both ways, `Gray`
raising `light-mode`, `SPY/GLD` charting `BINANCE.F SPYUSDT / NYSE GLD/USD`
(a third resolution, see Gotchas), `hide candles` and `show candles`
(`candles-visible:off` and `:on`, `metadata[0].isHidden`), a how-to question
(`No results found`), the `Explore` row's `workspace` wall, the camera's
`screenshot` wall, `Meta+/` (nav `shortcuts, language, notes`; no voice
text), Release Notes (81 versions, `4.49.0 Latest`, `4.0.0 Spotlight
OPENMARKET V4`), the Preferences page (13 `language-option-*`,
`appearance-mode-{dark,gray,light,cream}`, 8 `preferences-theme-*`), and
the walls from `tb-watchlist-toggle-btn` and `Alt+W` (`watchlist`),
`tb-options-btn` (`terminal`), `tb-news-toggle-btn` (`news`),
`tb-editor-toggle-btn` (`script-editor`), an official row's Add and the
legend menu's `Move to new pane` (`indicators`), a `?wrunRef=` link
(`indicators`), the heatmap switch (`orderbook-heatmap`),
`alert-add-menu-price-btn` (`alert`), the matrix cell (`multi-chart`) and the
seven walled Panels rows. Earlier, 2026-11-01 on `120d5d5d32`
(`origin/main`, lane `18103`, no JWT). Driven: the empty box (placeholder `Search the
platform`, directory sections `market, orderflow, build, automate, learn`, no
`trade`, no starters), `volt` (`theme-kiyotaka`) and back to `Percept`, whose
row is now titled **Terracotta** (`theme-percept`), the `Dark Mode` toggle
(`body--light` to `body--dark` and back), `gray` raising the `light-mode` wall,
`SPY / GLD` (it now charts Solana tokenized `SPYx/USDC` and `GLDx/USDC`, see
Gotchas), `candles-visible:off` and `:on` (`metadata[0].isHidden`), a how-to
question (still `No results found`, `surface:false`), `Meta+/` to Keyboard
Shortcuts, Release Notes (81 versions, `4.49.0` newest, `4.0.0` `OPENMARKET
V4`), the Preferences page (13 `language-option-*`, appearance modes `dark,
gray, light, cream`, 8 `preferences-theme-*`), and the wall from the camera
(`screenshot`), the matrix cell (`multi-chart`), `tb-watchlist-toggle-btn` and
`Alt+W` (`watchlist`), `tb-editor-toggle-btn` (`script-editor`),
`tb-options-btn` (`terminal`), the heatmap switch (`orderbook-heatmap`),
`alert-add-menu-price-btn` (`alert`), a `?wrunRef=` link (`indicators`) and
the seven walled Panels rows. Earlier, 2026-10-29 on `78ec9625d9`
(`origin/main`, lane `18103`, no JWT): the capsule and its empty box (directory groups
and key hints, no Ask starters for a guest), the `volt` theme row (Volt applied,
Percept restored), a how-to question (`No results found`: the dev backend's
`/ask/config` answers `surface:false`, so no Guides section), the `candles`
Ask command rows, the `editor` and `SPY / GLD` rows, `Meta+/` to Keyboard
Shortcuts with the close corner clear of the title row, Release Notes (81
versions, `4.49.0` newest, `4.0.0` now titled `OPENMARKET V4`), and the wall from
the camera, `tb-layout-entry-2H-btn`, `tb-options-btn`, the heatmap switch,
`alert-add-menu-price-btn`, `Alt+W` and the seven walled Panels rows. Earlier:
2026-10-28 on `29c9cda0a2` (`dark`, `orderbook`, `gex`, `0dte`, `options chain`,
`polymarket`, a package link). Not driven: the `Mod+J` key, the account
settings pages (they need a signed-in session), a Gray or Cream pick past its
wall, the Guides section (needs `surface:true`), the Ask plan cards and command
chips (signed-in), a Gray or Cream pick past its wall, and the per-provider
gates on the other providers. Also driven 2026-11-01: the new `Explore` row
(`super-search-result-featureCommands:layout-templates-btn`, the rebuilt
Layouts window's template catalogue, `5db5e38f15`) raises the wall with
`guestLoginFeatureId = "workspace"` for a guest.

## Sub-features

- `ss-open` the capsule opens Super Search with no guest gate.
- `ss-rows` an indicator row leads with its store cover, a drawing-tool row
  says `Drawing tool`, and the foot names what Enter does (`Add`, `Draw`,
  `Open`).
- `ss-theme` a `dark` or `light` query toggles the theme, and a theme name
  (`volt`, `percept`, ...) applies that colour theme.
  Since `0c20cd35e1` Cmd+Z takes a theme change back (the undo step reads
  `Change theme`; source, 2026-12-24). Guest recipe: pick a theme, press
  Cmd+Z with the chart focused, expect the old theme.
- `ss-formula` a ratio query such as `SPY / GLD` plots a formula chart.
  Since `6c72ba88c1` a chain of three to five symbols (`SPY / GLD / TLT`,
  `BTC + ETH + SOL`) plots too, and a sixth keeps its row greyed with the
  cap sentence (`948593bc85`; see the symbol guide's `sym-formula-chain`).
  Source only (2026-12-19, `1933c0df9f`).
- `ss-grey-reason` (`fe17468c83`) a row the active chart cannot serve
  stays listed, dimmed, and says why on the line under its title in place
  of its subtitle (`.ss-row-reason`, wrapped, never cut): the words the
  Indicators dialog or the menu gives that row, else `Not available on
  this chart`. Its click and Enter do nothing. The reason stays at full
  strength while the title and icon dim. Replay's refusal moved from the
  short tag to this line. Guest recipe: on a chart that refuses a chart
  type or an indicator, search its name, read `.ss-row--disabled
  .ss-row-reason`, press Enter and expect no change. Source only
  (2026-12-17, `a3d2fa60f4`;
  `src/components/superSearch/SuperSearchResultRow.vue`).
- `ss-settings` a `settings` query lists one `Settings` row that opens the
  Settings dialog, and a launch word (`open`, `go to`, `show`) before a name
  finds the same rows. A ticker-shaped word is never a bare alias of a
  settings or axis row, so `eth` leads with Ethereum, not `Extended hours
  shading`: the aliases are now `eth session`, `rth session`, `mnq limit`
  and `mes limit` (`8f0f28b377`; source, 2026-12-07 on `a9e024b20f`).
- `set-shortcuts` `Meta+/` opens Settings on the Keyboard shortcuts page;
  keys print as Apple glyphs (`⌥ ⌘ H`) on a Mac (`74698522be`). Since
  `d605846eee` Space is a second key of the replay play and pause row, and
  the page no longer marks the Space pair as a clash; while a replay
  session is on the chart the watchlist step keys (Space, Shift+Space and
  the arrows) do nothing (`7e0e1cb83b`). Source only (2026-12-08,
  `5affe8a380`); a replay needs a signed-in session. Since `09872d78a8`
  `Alt+Shift+E` (`toggleSession`, in the default and TradingView keymaps,
  rebindable; the page lists it under the chart keys) flips the active
  chart between regular and extended hours wherever the footer's session
  control (`footer-session-toggle-btn`) could, full chart mode included,
  and does nothing where it could not (no session control, or the other
  row disabled at this interval); a held key flips once. The toast
  (`toast.tradingHours`, 1.5 s) is titled with the new hours and reads
  `to switch back` with the key caps. Super Search's `Switch to RTH` and
  `Switch to ETH` rows now also show on a stock with extended hours, not
  only on futures, with new aliases `extended hours`, `pre market`,
  `premarket`, `after hours` and `regular hours`
  (`src/composables/chart/useKeyboardShortcuts.ts`,
  `src/utility/chart/chart-data-session-controls.util.ts`,
  `src/composables/superSearch/providers/featureCommands.ts`). Source only
  (2026-12-14, `d6a48d4bcd`); a guest can drive it on a CME futures root
  or AAPL with extended hours on, asserting the toast title and the
  `footer-session-toggle-btn` label before and after; the store field
  that holds the choice is not yet confirmed live.
- `set-appearance` the desktop Settings nav has its own `Appearance` page
  (mode and chart colors); `Language` holds only the language list.
- `set-layout-tab-keys` `⌘1` to `⌘8` (Ctrl elsewhere) bring the layout tab
  at that position to the front and `⌘9` the last one; the tab strip takes
  the key even where no tab moves (`defcf26546`). Since `dd353bf81c` a
  tab's hover is a card: its name with its key (`workspace-tab-tooltip-key`,
  `⌘3` on a Mac, `Ctrl+3` elsewhere; none past tab 8 but the last), the
  market and interval, the frame with `N charts`, and `Edited <when>`;
  no card while a tab is lifted or a menu is open. Source only
  (2026-12-08); a guest's single tab should read `⌘1` or `Ctrl+1`.
- `set-lite` the Performance page's Lite charts switch, its chip, and the
  notice a slow device gets when the preset turns itself on.
- `set-notes` the Release notes page lists versions, and the selected
  release's `Watch` button (`release-notes-watch-btn`) opens its launch
  window. There is no Spotlight badge any more, and only 4.70.0, 4.69.0,
  4.68.0, 4.67.0, 4.66.0 and 4.57.0 have a window, each shown to its own
  audience
  (`72e93371a2`); notes older than 90 days leave, so the list ends at 4.39.0
  or a little after (`26687592ba`; source, 2026-12-29). On a computer the
  selected
  release's pane starts with the row's title (`2987c6990e`). Since
  `d4b53d05ee` the catalog's latest is `4.70.0` (`This week in OpenMarket`,
  2026-12-28, no audience), so the page should lead with `4.70.0 Latest`
  (source, 2026-12-29 on `93419404a9`).
- `set-whats-new` the What's new window (`eeb8dd81d9`): a 940 px desktop
  window (`release-notes-sheet`) with a list of the release's changes
  (`release-notes-changes`, rows `release-notes-row` with `role=tab` and
  `data-change`) beside the selected change (`release-notes-change`: its
  clip `release-notes-clip`, title, body, `release-notes-try-btn`,
  `release-notes-readmore-btn`, `release-notes-replay-btn`), a `More` pane
  (`release-notes-more`) for changes with no clip, and a foot with Reach
  out and `Share on X` (`release-notes-share-x-btn`, only on the viewer's
  latest release). Share on X opens
  `https://x.com/intent/tweet?text=…&url=https://openmarket.xyz/new/<slug>`
  (the More pane shares `/new`). Settings > Release notes is NOT this
  window. `?whatsnew=<slug|latest>` is read after chart ready for any
  visitor, a guest included, and then dropped from the address. **It does
  not reach this window on the current catalog:** the latest release,
  `4.70.0`, is told only by its spotlight, so `latest` and an unknown slug
  open that window (`release-ai-window`; source, 2026-12-29), and a clip slug
  of an
  older release opens Settings > Release notes at that change
  (`resolveWhatsNewTarget`, `openAt`; source, 2026-12-25). The boot
  auto-open never fires for a guest, and a phone gets
  `ReleaseNotesPhoneCard` instead.
  Clip slugs: `delta-bubbles-pro`, `alert-sounds`, `notifications`,
  `gex-levels`, `extended-hours`, `profile-delta`, `reverse-a-position`,
  `fib-levels`. Source, 2026-12-07 on `a9e024b20f`; live verification
  pending.
- `ss-social` behind the `om-social-network` flag (`e5425d5a72`; off for
  everyone unless minted), Super Search lists the OM social network's rows
  (since `b15dc1ca37` the top bar has no Board button, and the profile
  menu has no Board row; source, 2026-12-22):
  the Board panel and page, Messages, Notifications, Saved posts (`Saved
  oms` before `c2b34df209`), Clans
  (`8ada088371`), Articles (`3ba685cc84`), Board settings, Write a post (was
  `Write an om`),
  Write an article and a Board tile under the layout picker. `New feed` is
  hidden from every door since `aa9ca13cef` (`made-feeds-doors.ts`); a
  made feed's own link still opens.
  `My vibes` is gone since `ffc0e633ed`. Board settings is a dialog of
  grouped rows with folded push notification groups (`eae248b745`). Since
  `0654a60cb7` this flag is the Board's only flag (`om-board` is retired)
  and the pages live under `/chart/home` (see `ss-social`). The `explore`
  row (`Explore the Board`, added in `9da27b8478`) is removed since
  `3f3ed5918c` together with the Board's Explore place: `/home/explore`
  now redirects to Home for everyone, and the Board's left menu lists the
  viewer's own clans instead (`social-page-clans`,
  `social-page-clan-<clanId>`, `social-page-clans-more`). A bare `explore`
  still leads with the Layouts window's templates row. Source only
  (2026-12-10, `bf129a8550`; `src/composables/superSearch/providers/social.ts`,
  `src/router/routes.ts`). Since `2afd8b6cc6`
  three call tools list beside the drawing tools, only while the Board is
  open for a signed-in account (`socialDoorState() === 'open'`): `Target`
  (`Price gets here`), `Range` (`Price stays between`) and `Path` (`Here
  first, then there`), found by `call`, `call target`, `call range` and
  `call path` (`src/composables/superSearch/providers/tools.ts`). A row
  arms the tool, and a press on the main price pane draws the claim (Range:
  press and drag; Target: one press; Path: two to six points,
  `social-call-node-<n>`) and opens the card on the drawing
  (`social-call-card`, `social-call-card-add`); Escape or a second press
  disarms it. The Call form is gone since `d47501a4a0`: the post box's
  `social-composer-call` pill opens the call maker (`social-call-maker`,
  tools `social-call-maker-tool-<tool>`, field `social-call-maker-field`
  `Say it. BTC to 72k next week`, `social-call-maker-add` `Add call`), and
  call words typed in the post box offer `social-call-offer-line`. Source
  only (2026-12-11, `61e5181b22`;
  `src/components/academy/social/cards/make/maker/SocialCallMaker.vue`).
  Source only (2026-12-09, `e86b5bebe9`): a no-session lane under the
  override reads the door as `guest`, so it should list no such row.
  **Clan trades** (`ba35e31903`, `3ef45bec88`; behind `om-social-network`
  only, signed in, desktop; product doc
  `docs/features/academy/clan-trades.md`): a clan member shares live
  positions with chosen clans. Doors: the Board panel's menu
  (`social-rail-menu-btn`, then `social-rail-menu-trades` `Clan trades`),
  Board settings' Trades page (`social-settings-nav-trades`, row
  `social-settings-trades-clans-row`, button
  `social-settings-trades-clans` `Choose clans`), and two Super Search
  rows in the `social` provider, `social:clan-trades` (`clan trades`,
  `clan positions`) opening the panel and `social:clan-trades-share`
  (`share my positions`, `stop sharing trades`) opening the sharing sheet.
  The panel (`clan-trades-panel`, head `clan-trades-head`, tabs
  `clan-trades-tab-<item>`, filters `clan-trades-everyone`,
  `clan-trades-picked`, `clan-trades-live`, rows `clan-trade-row-<id>`,
  empty and gate states `clan-trades-none`, `clan-trades-gate`,
  `clan-trades-refused`, a person with no clan `clan-trades-no-clan`)
  pairs with a read-only chart layer: entry lines with the person's face
  on the entry candle (ids prefixed `om-clan-trade:`, at most 8 people
  drawn, a face press picks or unpicks) and a legend
  (`clan-trade-legend`). A member's clan page carries a Trades block on a
  wide window (`social-clan-trades`). The sharing sheet
  (`clan-trade-sheet`, `clan-trade-sheet-share`, per clan
  `clan-trade-sheet-open-<clanId>`, `-mode-<mode>`, `-when-<when>`,
  `-stop`) has venue doors in the order Hyperliquid (the Board's wallet
  row), NinjaTrader (the chart's broker connection; Allow opens
  `clan-trade-ask` and waits up to 30 s), Bybit, Binance and Lighter.
  Bybit and Binance take a read-only mainnet key in `clan-trade-key`,
  both fields masked; since `0cb1d866a5` Lighter takes one field,
  `Read-only token`, with the link `Create one on Lighter`
  (`clan-trade-key-token-link`), and lists as `#<account index>`. Since
  `d05498c61e` a shared NinjaTrader account the server no longer lists
  keeps its row, `<label> · Sim · Not connected`, with its switch on and
  no markets button; switched off, it saves the share without it and
  stays until the sheet closes, disabled, with the tip `Connect <venue>
  on the chart to share it`. Source only (2026-12-21). Reads go to
  `API_ENDPOINT/social` (`/clan-trades/mine`, `/clans/:clanId/positions`,
  `/clan-trades/keys`). Source only (2026-12-15, `5bb4b10984`).
  **The Post dialog and the call maker** (`533ad50725`, `a470e7a7d1`):
  the floating Post dialog now carries the feed box's Article and Call
  tools (`social-composer-call`; not on a reply, quote or edit); Article
  hands the draft to the desk and the dialog closes, and Call opens the
  maker from the dialog. The maker (600x542) gains a bar-size row
  (`social-call-maker-sizes`, `social-call-maker-size-<1m|5m|15m|1h|4h|1d|1w>`)
  and draws candles for every chartable market, not crypto only, read in
  the browser under the account's own access; `social-call-maker-chart-none`
  reads `No candles for this market`, a failure `Candles did not load`
  with `social-call-maker-bars-retry`. **The `@` list tags people only**
  (`abb753c1f4`): no indicator, layout or overlay rows in the composer,
  replies, the lens menu or Board search; a bare `@` lists the people the
  viewer follows; a guest or an ended session gets the sign-in row
  (`academy-mention-sign-in`, `academy-lens-sign-in`,
  `social-search-sign-in`) before any request. Source only (2026-12-15,
  `5bb4b10984`). Recipe: signed in with the override and a clan, open
  `social-rail-menu-trades` and expect `clan-trades-panel`; search
  `clan trades`; open the Post dialog and expect `social-composer-call`,
  then the maker's `social-call-maker-size-1h` on a stock; type `@` and
  expect only people. A no-session lane can prove only the `@` sign-in
  row.
  **The call is the post** (`2762bc20a6`): an om whose one card is a call
  its own author made is drawn as a call post, with no frame: the fields
  Market, then Above, Below, Stays in or Path, then By or Until
  (`social-call-block`, `social-call-status`), over a chart that runs to
  the row's edges. Its track pill sits beside the `…` menu (`<row
  testid>-track`), and the author gets none. Any other call (several
  cards, someone else's call, a quote, an article, the guest om page)
  keeps the frame, with the pill as `social-call-track`. Since
  `4d1dcbe8d7` the pill reads `Notify me` with a bell (title `Get a
  notice when this call hits or misses`) and is hidden once the call is
  graded; a graded call's notice is one named row (`{a} called it`,
  `{a}'s call missed`, `{a}'s call was voided`, `A call was graded` for a
  tracker, `Your call was graded` for the author) quoting the call, and a
  call's chart draws on every market: crypto, pools and prediction venues
  read the shared call route, CME, US stock, FX and ICE markets read the
  reader's own series (nothing when the reader cannot read it), and OPRA
  draws none (`socialCallBarsLane` in
  `src/composables/academy/social/cards/call/social-call-bars-lane.ts`).
  Source only (2026-12-20, `05209501ae`). The separate call page is gone: a call's
  address shows the om itself, larger, with `Share` in the action row.
  The pill acts in place (`c0e33905be`): since `4d1dcbe8d7` it reads
  `Notifying` with a filled bell (before, `Tracking`), no chart or page
  opens, and a second press while the first is running does
  nothing (`fb1c953f3c`). A call past its target reads `at the target`
  (`c52a47a845`). **Join requests** (`e29b1d0d99`): up to three show whole
  with their note and `Accept`, `Decline` and `View profile`
  (`social-clans-members-request-<userId>`, `-accept-`, `-decline-`,
  `-profile-<userId>`), more scroll; an invitation's one way in is the
  clan poster's button, as `social-clans-page-pass` has none. A stale clan
  trade row is dimmed and shows its clock only then (`e5fb725516`). On a
  phone the notification center opened on another tab no longer clears the
  Board count (`0126466a5e`). Source only (2026-12-16, `435636987f`); all
  of it needs a signed-in session with the override and Board data.
  **Since 2026-12-16** (source only, 2026-12-17, `a3d2fa60f4`, same
  needs): a call post shared in a message is drawn as the call post too,
  one shaded block with the track pill (`Notify me` since `4d1dcbe8d7`)
  on its head line and no `…` menu or action
  row (`39fbfd4aa6`), so a quote no longer keeps the frame. Home's pill
  for waiting oms (`social-page-new-oms`) shows as soon as the feed is
  scrolled more than 8 px, and scrolling back to the top by hand puts them
  on top (`d980b72f8c`). An edit sent too late, or any refused send, keeps
  the box and its words and says why in `social-post-modal-reason`
  (`a32d5f0363`). Saved reads on past a first page whose rows are all
  hidden (`fb3567f6f8`). Every icon of the folded Board menu has its own
  tooltip beside the rail (`f1dc62b3b0`).
  **The 2026-12-11 Board redesign is taken back out** (`49e7a4c6dd`,
  then `93a78bd12d` for the clan frame built on it; source only,
  2026-12-13, `597a708095`). Still gone on `d6a48d4bcd`: the desktop
  X-frame groups (`social-page-group-*` on the desktop sidebar), the
  hidden person-to-person messages (`SOCIAL_DMS_HIDDEN`) and the one
  messenger window (`social-messenger-back`); the chart's messenger opens
  one window per chat (`social-messenger-window-<id>`, `-expand-<id>`,
  `-minimise-<id>`; `SocialMessengerHost.vue`). The wall's `Replies` tab
  was never removed (`WALL_TABS` is `oms`, `replies`, `omified` on both
  trees); since `58260eaacb` each of its rows reads `Replying to
  @<handle>`. Since `12faa0d93b` and `dae39d3c1b` the Board's pickers,
  menus and sheets hold still from their first frame.
  **Parts of the redesign came back on 2026-12-14** (source only,
  `d6a48d4bcd`; all behind `om-social-network`, a guest or absent read is
  off; override `{"om-social-network":true}`):
  - Desktop menu (`dba70240ab`, `c3a852a8a1`;
    `src/components/academy/social/page/SocialPlaces.vue`): the redesign's
    look with four rows, Home, Notifications, Clans and Saved
    (`social-page-place-<id>` with `-count`; a guest gets Home only), no
    Chat, Lists or Articles row and no group labels, then the Post pill
    (`social-page-post`, `New post`), joined clans (`social-page-clans`,
    `social-page-clan-<clanId>`, `social-page-clans-more`), and a foot of
    `social-page-place-settings` and `social-page-place-chart`;
    `social-page-logo` is a Home door and the account card is
    `social-page-account` with `-banner`, `-headline` and `-location`. Since
    `6bb340fe0d` your main clan has its own row just above `Clans`
    (`social-page-main-clan`, `-count`), one press from any Board page; the
    old clan line on the account card (`-clan`) is gone, and the joined
    clans list holds only the others (source, 2026-12-24). Log out left the
    menu. The 2026-11-26 left-rail reading
    below is history.
  - Settings (`b040142ad4`, `6fba52a537`): `/chart/home/settings` is one
    list of the seven pages (`board-settings-page`,
    `board-settings-search`, `social-settings-page-row-<page>`, hits
    `board-settings-search-hit-<n>`, `-none`, `-results`);
    `/home/settings/<section>` opens one (`social-settings-page-<section>`)
    with a back arrow; on desktop only the list ends with
    `social-page-account-logout`, which asks once; the right column shows
    beside it.
  - Articles (`6dc854d61d`): `/home/articles` on desktop is two panes,
    drafts first with a reading pane (`articles-place`, `-list`, `-pane`,
    `-write`, `-filter`, `-filter-<option>`, `-input`, `-empty-write`,
    `-drafts-more`, `-published`, `-more`; the open draft is
    `?article=<id>`); the phone keeps one column. No menu row leads there:
    Super Search `Articles` (signed in) and the article doors do.
    Since `a1b305f9da` a card inside an article draws in one frame, 720
    px wide with a 54 px head, through the Board's own card blocks
    (`article-card`): a watchlist card shows five rows with `Show all
    <n>` and `Show fewer` (`article-watch-more`), an indicator card the
    writer's values (`article-settings-values`), an alert card its
    distance to the level (`article-alert-line`); a draft's card draws
    but never acts. Since `124e2c98c0` `/` in the editor opens
    `article-slash-menu`, and Indicator, Layout, Watchlist, Alert, Market
    poll and Verified trade each open a page inside the menu
    (`article-slash-page-<kind>`, `article-slash-page-back`); Esc goes
    back one level, then closes, and a card already in the article says
    `This card is already in the article.` Source only (2026-12-21).
  - Right column (`eed9257279`, `60b5f09dd1`, `200d93119b`;
    `social-board-page-side`, `-side-column` (since `5070983efa`, which
    removed `-side-scroll` and `-side-body`), `-side-top`,
    `social-page-side`): signed in, News (`social-page-side-news`, rows
    `-news-row-<i>`), `-talking`, `-charting`, `-indicators`, then Who to
    follow (`social-suggested`, pill Follow buttons) and the legal foot;
    a guest gets Who to follow and the foot, and Who to follow leads for
    a reader following fewer than 5. No post box. It drops out at 1099 px
    and below, is not rendered on a phone, and hides on Messages, Clans,
    Articles and clan boards. Since `5070983efa` it has no scroller of
    its own: it travels with the feed until its foot meets the window
    bottom going down, or its top meets the window top going up, then
    holds (the way X's does); a column shorter than the window stays at
    the top. Source only (2026-12-20, `05209501ae`). Since `9443dbd9a9` a
    clan board gave its chat more width than the wall; since
    `97acaaaa8a` the board has no chat beside the wall. **Since `b3419a5439` a clan is a set of
    rooms, and a plain `/clan/<slug>` visit opens the Lobby** (the Wall when
    the clan offers no Lobby). The left column is the clan's card
    (`social-clans-head`, `-head-members`, and `social-clans-head-more`,
    whose menu `social-clans-head-menu` holds Invite, `Edit clan` for those
    who may, `Look` on a phone or a narrow window only, Who can post for the
    owner, Copy link, Membership for a paying member, a report row, Leave and
    Remove clan; source, 2026-12-27) over a list of places
    (`SocialClanNav.vue`): `Rooms` with Lobby and Clan chat, `Clan` with
    Wall, Calls, Trades, Library, Members and Media, and `Personal` with
    Your threads and Bookmarks. Each is
    `clan-nav-<lobby|chat|wall|calls|trades|library|members|media|threads|saved>`,
    and `?tab=<id>` opens one from the address. The two rooms are
    `social-clans-board-lobby` and `social-clans-board-chat`; Trades
    (`clan-trades-page`) and the Library open in the centre, search
    (`clan-search-input`) sits on the right and folds into the head on a
    narrow window, and a phone shows `clan-mobile-<wall|lobby|chat|calls|library>`
    and `clan-mobile-more`. The old wall tabs and the `Public Lobby` door are
    gone. A post opens in place with `?post=<omId>`. A post on the wall and
    in the feed has one shape, a 40 px face in its own column and the role
    beside the time (`Owner · now`, `0cbfac37fe`); a clan post with a reason
    or a repost has one line over the name, not two (`4fff8e714f`). Source
    only (2026-12-24, `f8c62fa04d`); recipe: signed in, a clan member,
    `om-social-network` on, 1,440 px wide, open `/clan/<slug>`, expect
    `social-clans-head` and `social-clans-board-lobby`, press
    `clan-nav-wall`, then `clan-nav-library`.
  - Clans from outside and in the share sheet (source, 2026-12-24): a
    signed-in visitor sees one head over the public Lobby
    (`social-clans-page-lobby-head`, `Anyone can write here`, then the way
    in), and after leaving a clan its Lobby says `You left <name>. You are
    now a guest in its public Lobby.` (`6303f000a9`). The share sheet adds
    an indicator, layout or watchlist to a clan's Library (`clan-page-add`,
    `795485cb74`). An `admin` account that is not the owner gets `Remove
    clan` in the clan's menu, with a confirm (`social-clans-head-remove`,
    `social-clans-page-remove`, `5975771915`). Never press it to verify.
  - Posts and articles (source, 2026-12-24, all signed in): the Board says
    post, repost and quote where it said om (`c2b34df209`). The reply box is
    one field with a `+` menu (`social-composer-add`), and replies sort from
    one menu (`social-thread-sort`: Top, Newest, Helped first;
    `70046ff3f7`). A call posted past its target reads `Void: the price was
    already past the target when posted` (`02c3d0680b`). An article's
    actions follow its words in a foot that stays at the window's bottom
    (`article-reader-foot`), then the writer and the next part
    (`article-next-part`; `aab6b3b01b`), and a draft whose save fails keeps
    `Saved on this device` with Copy (`article-desk-copy`, `fd614a2ad5`).
    Cmd or Ctrl on any row or name of a Home page opens it in a new tab, a
    chart press included (`/?press=<key>`, taken out of the address on
    arrival), and Back closes an open list or sheet first and returns to the
    same scroll place (`b035b71a12`).
  - Phone (`2845fa90bf`, `095fd30c97`, `8e01371a30`, `b1c39b747d`): with
    the flag on, the bottom bar's Chat slot is `Board`
    (`mobile-nav-btn-Board`, unread `mobile-nav-btn-badge`; a signed-in
    phone keeps last session's answer so the slot never flips after
    boot); with it off it stays `mobile-nav-btn-Chat`. Pressing it opens
    the last Board place or Home; pressing it again scrolls to the top,
    then Home. The OM Board tile left the app Home Explore grid. Phone
    Home (`/chart/home`) has `social-home-top`, `social-page-head`, the
    Places face `social-home-face` (`Places`, `social-home-face-count`),
    doors `social-home-door-search`, `-inbox`, `-messages` (each with
    `-count`; a guest gets `social-home-sign-in` and search only), tabs
    `social-page-tabs-<id>`, and a round `social-write-button` (signed
    in, Home only) in place of the inline post box; posting opens a
    full-height sheet. `/home/places` (`SocialPlacesList`) and
    `/home/search` (`SocialSearchPhone`) are phone only
    (`socialPhoneGuard`; a wider window goes to Home):
    `social-places-page` holds the account card, groups
    `social-page-group-connect` (Clans, Notifications, Chat) and
    `social-page-group-library` (Saved; the Feeds row is hidden since `aa9ca13cef`), rows
    `social-page-place-<clans|notifications|messages|saved|feeds>`,
    joined clans, `social-page-place-settings`,
    `social-page-account-logout` (Log out lives here on a phone) and
    `social-page-back`; a guest sees `social-page-guest`, `-sign-in` and
    `-sign-up`. On a signed-in flagged phone the Chat doors (Super Search
    `Chat`, which folds into the social Chat row again, author chat, clip
    share, chat market links) open the Board's Chat place. Phone sheets
    lost the corner X (`mobile-sheet-close` is gone) and close by the
    handle, a swipe or the backdrop. The bar has a square top edge.
  - Phone notification center (`caa219ab6e`): signed in with the flag
    on, the Board head bell, the Places Notifications row and the app
    Home bell (`mobile-insights-notifications-btn`, `-count`) open
    `mobile-notification-center` with tabs
    `mobile-notification-center-tabs-<board|alert|order|other>` (Board
    first), `mobile-notification-mark-all-read-btn`,
    `mobile-notification-settings-btn` and
    `mobile-notification-filter-toggle-btn`, which act on the visible
    tab.
  Recipe (not driven): set the override, sign in, and at 1440x900 open
  `/chart/home`, expect the four `social-page-place-*` rows and no
  `social-page-place-messages`; open `/chart/home/settings` and expect
  `board-settings-page`; at 390x844 touch expect `mobile-nav-btn-Board`,
  press `social-home-face` and expect `/chart/home/places`; a guest with
  the override at 390x844 expects `social-home-sign-in`.
- `ss-alert-look` signed in, the Alert lines rows `Line`, `Tag` and
  `Hidden` (`alerts:look:*`) set how alert lines draw, the same choice as
  the Alerts settings (`0dbfcddd80`; source, a guest gets none). The
  chart menu's Alert lines submenu is gone since `ea00ce5ff0`.
- `ss-ask-commands` a query lists app commands as palette rows (hide candles,
  swap candle colours, and the rest) and a click runs them.
- `guest-wall` a walled control raises the sign-in dialog and names its feature.
- `guest-profile-link` (`30c3cc0638`) signed out, `/user/<name>` opens the
  chart at `/?redirect=/user/<name>`; after the first candles the sign-in
  card for `Author profile` opens. Signing in goes on to the profile, and
  closing the card takes `redirect` out of the address. Only profile links
  do this. Source only (2026-12-24, `src/utility/auth/guest-return.util.ts`).
  Signed-out recipe: open `/chart/user/nope`, wait for candles, expect the
  card, press `Escape`, and read `location.search`.
- `share-discord` (`754f2671d2`, dark behind `integrations` since
  `d2f0f11d71`; absent and guest read off) on a saved chart you own, `Post to
  Discord` posts it to a
  Discord channel. Its doors: the share dialog's row
  (`post-to-discord-row`), the screenshot dialog
  (`screenshot-post-discord-btn`), the layout settings menu
  (`workspace-settings-menu-post-discord`), the active tab's menu and Super
  Search (`post-to-discord`). Source only (re-read 2026-12-28,
  `src/components/dialogs/share/PostToChat.vue`, shared with Telegram since
  `3ee7d834e0`). A real post reaches
  other people: verify only up to the channel picker.
- `connect-discord` (`754f2671d2`, no flag on the page) `/connect/discord`
  is where the Discord bot's Connect button lands. Signed out it goes to
  the sign-in and back. Signed in it names the account
  (`connect-discord-account`), offers `Continue to Discord`
  (`connect-discord-continue`) under a small line, `Did someone send you this
  link? Close this page.` (`connect-discord-warning`), and closes with an X
  (`connect-discord-cancel`; new card in `d2f0f11d71`); a linked account sees
  its names, and a failure says why (`connect-discord-reason`,
  `connect-discord-retry`). `/desktop/sign/discord` redirects to it. Source
  only (2026-12-24, `src/pages/connect/discord.page.vue`). Signed-out
  recipe: open `/chart/connect/discord` and expect the sign-in page.
- `connect-telegram` (`3ee7d834e0`) `/connect/telegram` links the OpenMarket
  bot on Telegram to the account. Signed out it goes to the sign-in and back.
  Signed in with `telegram-bot` off it says `Telegram isn't available right
  now. Try again later.` With the flag on it names the account and offers
  `Open Telegram` (`connect-telegram-open`); an X closes it
  (`connect-telegram-cancel`; new card in `d2f0f11d71`). While it waits it
  says to press Start and then Connect, with `connect-telegram-open-again` and
  `connect-telegram-copy`; a link that ran out offers
  `connect-telegram-new-link`; the page's
  state is in its wrapper, `connect-telegram-<state>`. Source only (2026-12-28, `51adabb614`),
  `src/pages/connect/telegram.page.vue`. Signed-out recipe: open
  `/chart/connect/telegram` and expect the sign-in page. Signed in, stop
  before `Open Telegram`: it makes a private link to the account.
- `connections-telegram` (`3ee7d834e0`, dark behind `telegram-bot`) Settings >
  Connections has a Telegram row (`connections-telegram-card`) with Connect
  (`connections-telegram-connect-btn`), and Disconnect
  (`connections-telegram-disconnect-btn`) asks first. Source only (2026-12-28, `51adabb614`),
  `src/pages/settings/Connections.vue`. Needs a signed-in session.
- `share-telegram` (`3ee7d834e0`, dark behind `telegram-bot`) `Post to
  Telegram` sends a saved chart you own to a group. Its doors match
  Discord's: `post-to-telegram-row`, `screenshot-post-telegram-btn`,
  `workspace-settings-menu-post-telegram`, the active tab's menu and Super
  Search (`post-to-telegram`). With no account linked it offers Connect; with
  no group it says `Add the bot to a group, use it there once, then come
  back.` Source only (2026-12-28, `51adabb614`), `src/components/dialogs/share/PostToChat.vue`. A real post
  reaches other people: verify only up to the group picker.
- `guest-launch-flags` (`dc37aee901`) once its first chart has painted, a
  page with a guest token asks the server which launch flags are public and
  keeps the ones that are on, so a launched feature can appear a moment after
  load. Before this a guest had only the build's own table. A `true` in
  `kiyo.flag-overrides` still wins on a dev lane. Source only (2026-12-28, `51adabb614`),
  `src/store/feature-flags.ts` (`askGuestLaunchFlags`). Which flags the server
  lists is not in this repo. Recipe: with a guest token, watch for the request
  to `/feature-flags/public` after the candles.
- `auth-return` a sign-in return flag in the address (`?oauth=true`,
  `?twofa=true`) is spent from the address on arrival; `?twofa=true` opens the
  authenticator-code step.
- `ss-guides` a help question lists the best user-guide sections under `Guides`
  (live verification pending: it needs the backend's `/ask/config` to answer
  `surface:true`).
- `set-timezone` the footer's timezone menu sets the zone every chart time
  reads: a pinned `Exchange` row shows each chart on its market's own
  clock, then one row per city with its UTC offset at the current
  instant, and a search box narrows the list (`2c00cd33c6`, `c75024f3ca`).
- `ss-cursor` until the pointer or an arrow moves, the highlighted row is the
  first row after every keystroke, and words typed apart find one name.
- `ss-typed-interval` the comma key, a number-row digit or a Numpad digit
  opens the palette to type an interval (`30e7cf86f1`).
- `set-pages` Chart settings has the pages Appearance, Scales and spacing,
  Trading hours and On screen (plus Trading for an account that draws on a
  chart), then Indicators. On desktop they are a side list since
  `81e127a8e7` (`settings-page-list`, `role=tablist` named `Pages`, rows
  `role=tab` with the testids `chart-settings-page-<id>-btn`), opening on
  Appearance: from 608 px of panel the rows read icon and name, and below
  608 px (the 384 px default float included) they fold to a band of icons
  named only by `aria-label`, with `chart-settings-page-heading` naming the
  open page (`src/components/dialogs/OverlaySettingsDialog.vue`). The
  chart's own pages have no `settings-page-menu-btn` any more (that menu
  stays for an indicator's pages and the drawing tool window). A phone keeps
  the list with a back arrow. A search field finds a setting on any page.
  Source only (2026-12-11, `61e5181b22`).
- `set-crosshair` Appearance's Chart fold sets the crosshair's line style
  (Solid, Dashed, Dotted) and width (1 to 4 px) per chart; unset reads
  Dashed, 1 px (`6e0a09a8f2`).
- `set-session-breaks` with Session breaks on (intraday only), the Trading
  Hours page sets the break lines' colour, style and width; the futures
  session-gap line keeps its own look (`74c76cdca6`).
- `set-zoom-price` one account switch, `Zoom price with time`, makes a
  wheel or trackpad zoom over the chart also widen or narrow a Manual
  price range by the same amount, so candles keep their shape; off by
  default, it sits on the Scales & Spacing page under Scale mode and as a
  palette row, desktop only (`879b97fd8c`).
- `set-layouts` My layouts (Shift+T) lists the layouts by group; an empty
  search offers `Clear search` (`6f7a1e7619`). Since `fa980bec9c` the
  Layouts window is a sidebar dialog: the search and the places on the
  left (`Yours`: My layouts, Favorite templates and, signed in, Made by
  you; `Explore`: Trending and six kinds of template), the list on the
  right with Select and New layout in its header.
- `set-price-line` the Scales & Spacing page (its Price axis group's
  Advanced fold) sets the last price line's width and its bullish and
  bearish colours, and the palette finds each row.
- `set-tooltips` one switch hides or shows the app's tooltips, on the On
  Screen page (the `Every chart` group's Advanced fold) and as a palette
  row.
- `ss-forex` a forex pair typed in the palette (`EURUSD`, `XAU/USD`) lists the
  pair and charts it.
- `guest-refusal` a refused sign-in says so in the app's words, never the
  server's.
- `ss-long-code` a market code longer than 12 characters (an OSI option code,
  `1000000MOGUSDT`, `FRED:CPIAUCSL`) still offers `Open symbol search`, and
  an OSI code lists its contract where `opra` is on (a guest included since
  `6b3e077975`).
- `ss-opra-data` an `options` or `opra` query lists `OPRA real-time options
  data` wherever `opra` is on, a guest included; it opens the US options
  purchase, which a guest meets as the `Purchases` wall.
- `set-highlights` the chart's `Highlights` switch calms volume bars and bar
  indicators unless a bar stands far above its usual size; the palette row and
  the On Screen page row toggle it.
- `set-parity-rows` (`3f6a42a157`) every Chart settings group is a card of
  one-line rows, and the pages gain the TradingView parity rows. Appearance
  shows rows per chart type (Candles: `Color by`, `Body`, `Borders`,
  `Wicks`; Bars: `HLC bars`, `Thin bars`; Line, Area and Baseline: `Price
  source`; Baseline: `Base level` and its four colours) and the Chart group
  gains `Grid style`, `Axis text size` and `Axis lines`. Scales and spacing
  gains `Previous day close`, `High and low`, `Bid and ask`, a `Price line`
  style row and their colour dots (`Previous day close color` and the
  rest). Trading hours gains `Date format`, `Day of week` and the event
  rows; on a daily bar the session rows are held with `Needs an intraday
  chart interval. A daily or longer bar holds the whole session.` (a held
  row shows `chart-settings-held-tip` on hover). On screen gains the
  legend's `Title`, `Logo`, `Prices`, `Change` and `Background` rows and
  `Scale buttons`. Each new row is a Super Search row of its own
  (`src/composables/superSearch/providers/chartStyleKeys.ts`, ids
  `toggle:<key>` and `chart-style:<key>`, desktop only); a held row keeps
  its row with the reason as the subtitle. Source only (2026-12-10,
  `bf129a8550`; product doc `docs/features/chart/chart-settings-rows.md`).
  Guest-reachable: open Chart settings, switch the chart type, and search
  `grid style`, `bid color` or `date format`. Since `84f77f5f9e` and
  `3b427187e6` (engine `1329.179`) a candle, bar, area, HLC area or
  baseline style row (`Color by`, `Body`, `Borders`, `Wicks`, `HLC bars`,
  `Thin bars`, the fill and level rows; the Line rows always) shows, and
  its Super Search row is offered, only where the engine draws its states
  differently
  (`src/utility/chart/main-series-style-capabilities.util.ts`); `Thin
  bars` now defaults on, and off draws thick bars. Source only
  (2026-12-12, `4feda540a8`); on a Bars chart, assert `Thin bars` reads on
  and that turning it off thickens the bars in a frame.
- `set-state-pages` (`f4bb7f889b`) a missing, failed or empty page is one
  state page (`StatePage`). An unknown address under `/chart/` shows
  `error-404`: `This page is not here` (`error-404-title`), `The address
  may be wrong, or the page has moved.` (`error-404-detail`) and `Open the
  chart` (`error-404-home-btn`, to `/`). The old `Page Not Found` and
  `Return home` text is gone. The public post, clip and clan pages use the
  same state page (see [om page](./om-guest-page.md) and
  [clip page](./clip-guest-page.md)). Source only (2026-12-10); a guest
  reaches it at `/chart/zzz-nope`.
- `auth-password-fallback` (`92ca064cb7`) the retired password sign-in
  fallback is gone: the password pane (`login-signup-use-password-btn`)
  stays, and an account that only had the old password now reads `This
  account signs in with a code, a passkey, or a linked provider.` and `Use
  a sign-in code to continue.` Since `f07dc9b132` `/auth` on a lapsed
  account session waits behind the start screen instead of painting the
  form and reloading. Source only (2026-12-10); the lapsed case needs a
  signed-in browser whose token has expired.
- `plans-page` `/chart/plans` (moved from `/chart/plus`, which redirects,
  `7e88ad6552`) shows the plans, the live exchange data add-ons (CME
  futures, US stocks with a monthly or yearly switch, US options) with
  their bag, then the compare list and the questions to a guest; the top plan is
  named Max in customer copy (`0ebf5de381`). A member moved from annual Plus to Ultimate also
  gets a `4.57.0` notice at boot and an `Add a year` control here
  (`ebbd08ef1d`; signed-in members only, source). Since `ae883e3e11` the
  same page also answers at `/pricing` (`/chart/pricing` under the base; a
  root host keeps `/pricing` in the bar), and a guest or a free account on a
  computer has a gem in the top bar, `nav-plans-door` (`Plans` for a guest,
  `Upgrade` for an account). Since `41ad78a27b` it opens a dialog on the
  chart, not a menu (`src/components/dialogs/PlansDialog.vue`): a picture,
  the plans (`plans-dialog-plan-*`), Monthly or Annual
  (`plans-dialog-billing-monthly`, `-annual`), `plans-dialog-cta-btn`
  (`Get Plus`), `Compare plans` and `Not now`. A free account's footer
  chip (`footer-plan-chip-btn`) opens the same dialog. Since `bd0771b1a2`
  and `9e5c411ff7` CME data is one wide card
  (`console-subscription-cme-addon-card`) with two halves, `Top of book` and
  `Full depth` (`-cme-addon-tier-l1`, `-tier-depth`), each with its price
  (`-price`, `-price-depth`) and button (`-cta-btn`, `-cta-depth-btn`).
  Where the server sells a lower price with Plus, a switch
  (`-plus-switch`: `-with-plus-btn`, `-without-plus-btn`) strikes the full
  price and shows the percentage off, the plan columns gain a CME line, and
  the questions start with `How much is CME live data?`, so there are six
  and the numbers in older `-faq-q-<n>-btn` recipes move by one. The
  product's docs give $7 and $45 a month with a plan, $15 and $60 without.
  In Settings, a CME subscriber whose price depends on Plus reads the price
  without it (`subscriptions-cme-renewal-hint`). Source only (2026-12-24,
  `src/pages/console/components/plans/CmeDataBlock.vue`); guest recipe:
  `/chart/pricing`, and where the switch shows, press `-without-plus-btn`
  and expect both prices to rise.
  Driven 2026-12-23:
  `/chart/pricing` landed on `/pricing` with `$35`, `$348 a year`, `Get
  Plus` and the CME and US stocks add-ons. **The door needs a guest token
  or a known free account:** a no-session lane drew no `nav-plans-door`
  and its Free chip opened nothing, so the dialog is source only. Guest
  recipe: press `nav-plans-door`, switch the billing, press `Not now`. Do
  not start a checkout.

The editor row is covered in [script editor](./script-editor-and-kscript.md)
`ks-open`.

- `set-weekly-roundup` (`9c8bdac054`, `024bdfdc32`, release 4.69.0) the
  weekly roundup window (`weekly-roundup`): `See what’s new.`, three
  highlights (`Screen your watchlist`, `Jump to a date range`, `Add to
  ChatGPT`, handles `[data-item="watch|dates|chat"]`), `Not now` and `View
  all 20 updates` (`[data-item="all"]`), which opens a reader with topic
  links and small examples; `feature-spotlight-close-btn` closes it. Since
  4.70.0 this window opens only from `release-notes-watch-btn` on the 4.69.0
  row; the boot and `?whatsnew=latest` belong to `release-ai-window`. While it
  was the newest, an account older than a week that had not seen it got a
  notice card over the first chart (`release-notice-card`, `20 updates this
  week`, `Explore
  what’s new`); `release-notice-card-open` and `release-notice-card-close`
  both mark it seen. A guest never gets the card. The newest release takes the
  boot from the older launch windows; only the notice to members moved to
  Max (`4.57.0`, held until the end of February 2027) still comes first. Source only (2026-12-25,
  `27d9246f9e`), `src/components/releaseNotes/WeeklyRoundup.vue`. Signed-out
  recipe (changed 2026-12-29): in Settings > Release notes pick 4.69.0, press
  `release-notes-watch-btn`, expect `weekly-roundup`, press
  `[data-item="all"]`, then close it.
- `ss-new-doors` Super Search lists `New dashboard`
  (`featureCommands:new-dashboard`; since `8dcdffd9e9` only with the
  `wrun-dashboards` flag, which a dev lane turns on by itself; a guest gets
  the sign-in card), `What's new in wrun` (`wrun-whats-new`; since
  `70400d8c9b` it opens the editor's news page, `ks-news`, and for a guest
  or a phone the docs page; also in the editor's settings,
  `settings-indicator-whats-new`), `Creator feeds`
  (`feeds-creator-home`, signed in with `feeds`), `Indicator stats` (the
  author of a published Indicator) and `Integrations`
  (`settings:integrations`, below). Source only (2026-12-25, `27d9246f9e`).
  Signed-out recipe: search `wrun changelog` and expect the row.
- `integrations-door` (`60dfadd485`) with the `integrations` flag on, the
  Products menu ends with `Integrations` (`nav-products-integrations-btn`).
  A signed-in person goes to Settings > Connections, whose first group is
  then `Integrations`: `See what they do` (`connections-integrations-more`),
  `Add to server` on Discord (`connections-discord-add-btn`) and the Claude
  and ChatGPT row (`connections-agents-connect-btn`, behind the agent
  gates). With `telegram-bot` on too, the group adds a Telegram row with `Add
  to group` (`connections-telegram-add-btn`); that row shows under Discord
  even with `integrations` off (`3ee7d834e0`). A guest goes to the website's
  page, which was `Page not found` for anyone without the flag. The menu row
  can now reach a real guest when the server lists the flag as public
  (`guest-launch-flags`). Source only (2026-12-28, `51adabb614`),
  `src/utility/integrations/integrations.util.ts`. Recipe: set
  `kiyo.flag-overrides` to `{"integrations":true}`, open Products, expect
  the row; do not press Add to server.
- `cme-contract-form` (`beabfbcd5e`) signed in, the CME Non-Professional
  form asks yes or no questions, employment status and a home address, then
  a contract checkbox, `Confirm and continue` or `Don't accept`
  (`declaration-question-<id>`, `-employment-select`, `-contract-checkbox`,
  `-confirm-btn`, `-decline-btn`, each behind the venue's own prefix). The
  old legal name, employer, occupation and Professional or Non-Pro buttons
  are gone. Settings > Subscriptions keeps the receipt
  (`subscriptions-cme-contract-receipt-btn`). Source only (2026-12-25,
  `27d9246f9e`),
  `src/components/dialogs/market-data/MarketDataContractForm.vue`. Recipe: a
  test account in the CME flow; stop before confirm, it is a contract.
- `plans-bag-bar` (`a22a7a5778`) the plans page's cart bar
  (`market-data-bag-bar`) hangs on the page body and stays at the bottom of
  the window while the page scrolls. Source only (2026-12-25, `27d9246f9e`),
  `src/components/market-data-bag/MarketDataBagBar.vue`. Needs a signed-in
  account with an item in the cart.
- `ss-social-1225` Board and clan changes, all behind `om-social-network`
  and signed in. **Calls:** a market with no feed to settle it is refused
  (`OpenMarket has no price feed that can settle this market.`), so is a
  formula chart (`This chart plots a formula. Use a single market.`); an
  ended call not yet graded reads `Result coming`; the chart in a call
  labels its candles and the called price (`social-call-mini-label`,
  `social-call-mini-called`). **Trades:** trades closed in the last day stay
  listed (`clan-trades-closed`, `Last 24 hours`); the share sheet of a
  person in no clan says `You are in no clan yet`
  (`clan-trade-sheet-no-clans`, `clan-trade-sheet-find-clan`), and a linked
  wallet or key has a `More` button (`clan-trade-sheet-more-<id>`). **Seats
  and invites:** an offered seat is accepted or declined on the clan page
  (`social-clans-page-take-seat`, `social-clans-page-decline-seat`) or in
  the notification (`social-inbox-clan-<action>-<id>`); a sent invite can be
  taken back (`social-clans-invite-cancel-<userId>`), and the invited person
  may read `This invite was taken back or has ended.` **Live pages:** other
  members' posts, edits and deletes arrive with no reload, and a reader who
  scrolled down gets a new posts button (`social-clan-wall-new`); hiding
  another member's chat line asks first. **Composer:** the People audience
  is gone and a kept one opens as `Only me`; a refused picture says why
  (`This file is over 5 MB.`). Commits `50e1c41cf8`, `9262a0e8e3`,
  `9ced881cf6`, `13b3e50f21`, `69147d6849`, `06b51d3f45`, `3850bdab89`,
  `350989c56e`. Source only (2026-12-25, `27d9246f9e`). Recipe: a clan
  member with a second account; read `social-composer-audience-*` for no
  `people`, and search a market with no feed in
  `social-call-maker-market-input`; cancel only an invite the run sent.
- `ss-clan-paid` (`52cefc2f05`) a clan can charge one monthly price. An
  outsider's button names it and opens a pay sheet
  (`social-clans-join-pay`, `-price`, `-renews`, `-terms`) that hands over
  to Stripe; by approval, the request comes first. A paying member finds
  the seat under the clan's More menu (`social-clans-head-membership`,
  `social-clans-membership`) and in Marketplace purchases
  (`marketplace-purchase-row-<order>`, with open, pay, stop and resume); a
  failed renewal shows a strip (`social-clans-pay-failed`) and a paid seat
  on its way a bar (`social-clans-seat-bar`). The owner sets it at
  `/clan/<slug>/settings/paid` (`social-clans-set-paid`), and an admin
  reviews at `/home/mod?tab=paid` (`social-mod-paid`). There is no web
  flag beyond `om-social-network`: a new price needs the gateway's
  `marketplace.clanMemberships.enabled`, which is off by default, so a
  missing settings section is not a defect. The owner also gets a Super
  Search row (`clan-paid`) once a price is set or can be set. A clan can also be reported
  from its page (`social-clans-page-report`, `social-clans-head-report`).
  Source only (2026-12-26, `66d0505d53`),
  `docs/features/academy/paid-clans.md`. Open and read; never pay, stop,
  remove, report or act as staff. The signed-out half is `omg-clan-paid`
  in [the om page](./om-guest-page.md).
- `ss-clan-article` (`b54ff468d4`, `d2f6c7bd7d`, `e2bd17140c`) a clan's Add
  menu offers a published article for its Library
  (`social-clan-add-article`, `social-clan-add-pick-article`,
  `social-clan-add-write` when there is none), with no post on the Wall.
  Editing an article shows who can view it: an article for clan members
  only is locked (`social-article-publish-audience-locked`), and a public
  one can move into a clan for good
  (`social-article-publish-into-clan`). The Clans place answers a held seat
  or an invite on the spot
  (`social-clans-place-waiting-line-accept-<clanId>`,
  `social-clans-place-waiting-invite-join-<inviteId>`). Source only
  (2026-12-26, `66d0505d53`). Needs a signed-in writer and a test clan;
  stop before Share or Publish.
- `ss-small-1226` smaller changes. Ask can open the Options desk
  (`3922254b51`, signed in, a market with options). Settings > Connections
  holds `connections-agents-connect-btn` and
  `connections-hl-diagnostics-btn` disabled while they load (`6b60a2972c`).
  The bell's list (`notification-popover`) closes when another menu opens
  (`37b56b0218`). Moving an indicator to another pane reads `Move pane` in
  the footer's Undo (`817cee3e6d`). Source only (2026-12-26, `66d0505d53`).

- `plans-pay-terms` (`ea099a95d4`, `cdd07c997f`) every pay button is followed
  by `Cancel anytime.` and a `Terms apply.` link to
  `https://openmarket.xyz/terms`: the plans sheet (`plans-dialog-fine`), the
  plans pages, the market data bag, Subscriptions and the feeds plans.
  Source only (2026-12-27, `9ba696da18`), `src/components/common/TermsApplyLink.vue`. Guest recipe: press
  `nav-plans-door`, read `plans-dialog-fine`, check the link's address, press
  `Not now`. A no-session lane draws no plans door.
- `ss-clan-bell` (`0e1619c019`, `1981cd29ab`) a member picks what the clan
  tells them about: `social-clans-head-bell` (`clan-more-bell` on a narrow
  window) opens `social-clans-hear-tray`, `Tell me when a member`, with `Makes
  a call`, `Opens or closes a trade`, `Adds to the Library` and `Posts
  anything`. Source only (2026-12-27, `9ba696da18`),
  `src/components/academy/social/clans/board/head/SocialClanHearTray.vue`.
  Needs a member's session on a test clan; each choice saves at once.
- `ss-clan-moderate` (`7263cc1da2`, `ecfa5bf49c`, `39599de112`) an owner or
  moderator can hide a member's wall post (`Hide from the clan`, then `Put it
  back in the clan`; the row reads `Hidden by the clan`), is asked before a
  Library section is deleted, and can undo a removal
  (`social-clan-thing-remove-undo`). Source only (2026-12-27, `9ba696da18`),
  `src/components/academy/social/row/SocialOmMenu.vue`. Needs a test clan;
  stop at the question.
- `ss-clan-1227` smaller Board and clan changes. A shared watchlist shows
  `Copy from <date>` (`social-clan-copy-line`) and its sharer can press
  `social-clan-copy-update` (`7263cc1da2`). An invited person can press
  `social-clan-invitation-decline`; sending an edit to a published
  article is headed `Update the live article`; a blocked person's page says `You blocked
  <handle>`; a CME call with no accepted terms reads `social-call-locked`
  with `social-call-terms-door` (`ecfa5bf49c`). On a phone the Look sheet
  uploads a clan picture (`social-clans-look-picture-upload`) and a shared
  layout opens with no try bar (`7cdfd6845b`). Source only (2026-12-27, `9ba696da18`). Needs a signed-in
  session with the Board; press nothing that writes.
- `ss-clan-chat-wait` (`bb05fd79e6`) a clan, Lobby or Global message sent too
  fast says why it was not sent and counts down to when it can go
  (`social-messages-wait-<threadId>`), with Send disabled. Source only (2026-12-28, `51adabb614`),
  `src/components/academy/social/messages/`. Needs a signed-in session;
  those messages are real, so use a test clan.
- `ss-clan-library-news` (`4c2e30ad58`) the clan Library's first page says
  `Update available` to the person who shared a watchlist that has since
  changed (`social-clan-copy-news`), and shared stocks read `NVDA`, not
  `NVDA/USD`. Source only (2026-12-28, `51adabb614`),
  `src/components/academy/social/clans/board/thing/SocialClanCopyLine.vue`.
  Needs a signed-in member with a shared watchlist.
- `ss-call-size` (`a60dd29e69`) the call maker opens on the candle size of the
  chart it was started from. Source only (2026-12-28, `51adabb614`), `docs/features/academy/social-cards.md`.
  Signed-in recipe: from a `4h` chart start a call and expect
  `social-call-maker-size-4h` selected; do not post.
- `ss-board-from-article` (`cd43461649`) on a phone, Board in the bottom menu
  opens the Board from an article, and coming back from the chart returns to
  the place you left. Source only (2026-12-28, `51adabb614`), `src/components/mobile/MobileBottomTabBar.vue`.
  Needs the Board on a phone width.
- `set-theme-saved-background` (`7e0e524653`) a theme saved in Gray or Cream
  keeps the chart background picked in it after Reset. Source only (2026-12-28, `51adabb614`),
  `src/constants/chart.theme.ts`. Needs a signed-in session: pick a
  background, `Save as theme…`, Reset, pick the theme again.
- `connect-ai-window` (`d4b53d05ee`, `5b87f8ca73`) `Connect your AI` replaces
  Agents. Doors: the bottom bar button (`footer-agents-btn`), Super Search
  (`agents:connect-agent-dialog`), `?connect=agent`, and Settings >
  Connections (`connections-agents-connect-btn`). The window
  (`connect-agent-dialog`, its step in `data-state`) asks which AI
  (`connect-agent-pick-claude`, `-chatgpt`, `-codex`, `-cursor`, `-other`),
  then shows the steps with one button (`connect-agent-copy-btn`) and waits.
  For ChatGPT and the Claude app that button also opens their site. Other adds
  `Set up manually` (`connect-agent-manual-link`). The console page and its
  Super Search row read `Your AI`; the old words `agent` and `MCP` still find
  both. Source only (2026-12-29, `93419404a9`),
  `src/components/dialogs/ConnectAgentDialog.vue`. Needs a signed-in session
  on a computer with `agents-surface`. Stop before the copy button on ChatGPT
  and the Claude app.
- `connect-ai-connected` (`d4b53d05ee`) once an AI is connected the window
  stays open with its name, what it may do and things to ask it; two or more
  show as a list (`connect-agent-agent`). It ends in `connect-agent-open-btn`
  or `connect-agent-done-btn`, with `connect-agent-another-btn` below. The
  bottom bar button then shows the AI's name, or `{count} connected`. Source
  only (2026-12-29, `93419404a9`),
  `src/components/dialogs/connect-ai/ConnectedView.vue`,
  `src/components/footer/FooterAgents.vue`. Needs a connected agent.
- `release-ai-window` (`d4b53d05ee`, release 4.70.0) the newest launch window
  (`ai-release`, `Describe it. Your AI writes it.`): a demo that plays, four
  examples (`release-example-vwap`, `-gaps`, `-dip`, `-cross`),
  `release-replay` once it ends, and a list of the other updates
  (`[data-item="all"]`). On a computer the foot takes an idea (`release-idea`)
  and `release-connect` opens the connect window with it; a guest gets the
  sign-in card. `feature-spotlight-close-btn` closes it. An account that has
  not seen it gets a small card first (`release-notice-card`, `Watch it run`).
  Source only (2026-12-29, `93419404a9`),
  `src/components/releaseNotes/AiRelease.vue`. Signed-out recipe: open
  `/chart/?whatsnew=latest`, expect `ai-release`, press an example, then close
  it.
- `share-post-picture` (`d2f0f11d71`) opening Post to Discord or Telegram
  first shows the picture that will be posted (`post-to-discord-picture`,
  `post-to-telegram-picture`). A market that may not be pictured says it posts
  as a link. A temporary chart cannot be posted. Source only (2026-12-29,
  `93419404a9`), `src/components/dialogs/share/PostToChat.vue`. Same lane as
  `share-discord`; stop before Post.
- `ss-ask-starters` (`7a97137f54`, `487e4ccf21`) the starter `Add two RSIs, 14
  and 30` adds both, and a long request in Russian or Hindi gets an answer
  where it failed. Source only (2026-12-29, `93419404a9`),
  `src/ask/starters.ts`, `src/ask/pick/input.ts`. Signed in.
- `set-account-device-copies` (`3ba10957d5`) on one browser each account, and
  the signed-out visitor, keeps its own recent markets, Super Search history,
  Screener views and alert preferences, and signing out puts the pinned top
  bar panels back to the defaults. An unsent Reach out draft from before this
  change is dropped. Source only (2026-12-29, `93419404a9`),
  `src/utility/auth/account-copy-keys.leaf.ts`. Needs two accounts; signed
  out, the keys in local storage end in `:guest`.
- `set-ages-language` (`d5d7413613`) words such as `today` and `3d ago` follow
  the app language. Source only (2026-12-29, `93419404a9`),
  `src/utility/i18n/age-format.util.ts`.
- `ss-clan-trade-history` (`6cd18b752d`) a clan's Trades page has Open and
  History (`clan-trades-page-views`; address `?tab=trades&trades=history`).
  History (`clan-trade-history`) has a tile for each member
  (`clan-history-everyone`, `clan-history-member-<userId>`), a record band
  (`clan-history-record`) and the closed trades by day (`clan-history-list`).
  A press on a row opens that market's chart, `Show earlier`
  (`clan-history-earlier`) goes further back, and the end says when the
  history starts. On the chart, picking one person in the Clan trades panel
  draws their past trades on this market: a dashed line, a dot at the entry,
  the face at the exit. The sharing sheet says closed trades stay in the
  clan's history (`clan-trade-sheet-kept`). Source only (2026-12-29,
  `93419404a9`),
  `src/components/academy/social/clans/board/trades/history/SocialClanTradeHistory.vue`,
  `src/composables/academy/social/trades/useClanTradeChartLayer.ts`. Needs the
  Board and a clan whose members share trades; do not press Stop.
- `ss-layout-try` (`4c62a2ac63`) `Open` on a layout shared in a clan, on a
  profile or in the follow tray opens it as a try and saves nothing until Keep
  (`social-cards-try-bar`, `social-cards-try-bar-keep`). Away from the chart
  it opens in a new tab. Source only (2026-12-29, `93419404a9`),
  `src/composables/academy/social/cards/social-made-card.ts`. Needs the Board.
  The button's spoken name still says `Open {name} beside your layout`.
- `ss-post-menu` (`3e8c2f0dfe`) a post's `...` menu puts an icon before each
  line, and the staff lines sit under a plain head (`social-mod-head`) with no
  grey bar. Source only (2026-12-29, `93419404a9`),
  `src/components/academy/social/mod/SocialModTools.vue`. The staff lines need
  a moderator.
- `ss-chat-steady` (`647f87a027`, `b2ad9617b7`) in the Board's chats a new
  message does not move the lines you are reading, a missed stretch fills in
  by itself, and a clan chat opens on the newest lines
  (`social-clans-chat-skeleton` until then). A line that did not save says so.
  Source only (2026-12-29, `93419404a9`),
  `src/composables/academy/social/messages/useReaderAtEnd.ts`,
  `src/store/social/clan-chat.ts`. Another person's change in a busy clan can
  take about 10 seconds to show (`3edde111c0`), so wait before you call it
  missing.
- `ss-home-kept` (`ae6c8ee7ab`) Home opens on up to ten posts kept from the
  last visit while the fresh ones load, and an account that had Home last time
  does not wait for its flag. Source only (2026-12-29, `93419404a9`),
  `src/store/social/feed-kept.ts`,
  `src/composables/academy/useOmSocialFlag.ts`. Needs the Board: visit Home,
  slow the network, reload.
- `ss-clan-settings` (older screens, traced 2026-12-29) Edit clan
  (`social-clans-head-settings`) shows only to the owner and to people with
  the edit right. A window of 1100 px or more opens a page
  (`social-clan-settings`, sections `social-clans-set-nav-<section>`); a
  narrower one or a phone opens a sheet (`social-clans-settings-dialog`).
  Profile holds the picture, banner, colour, motto and, for the owner, name
  and tag; Clan page holds the pitch (40 to 280 characters), up to three picks
  and three sessions, and one link; Joining (`social-clans-set-join-open`,
  `-approve`, `-invite`) and seats are the owner's; Lobby holds the welcome
  line, and Board the pinned note and sections. Deleting asks for the clan's
  name on the page and only once more in the sheet. Source only (2026-12-29,
  `93419404a9`), `src/pages/academy/social/SocialClanSettingsPage.vue`,
  `src/components/academy/social/clans/manage/SocialClanSettingsSheet.vue`.
  Use a test clan; never confirm Delete.
- `ss-clan-roles-members` (older screens, traced 2026-12-29) the owner makes
  roles (`social-clans-roles-list`, `social-clans-roles-add`) with a name,
  colour, icon and the rights Accept members, Moderate and Edit the clan. The
  member list (`social-clans-members`) shows requests to people who can accept
  them, and pressing a member opens `social-room-person-menu` with Roles,
  Remove from clan and Hand over the clan as the viewer's rights allow. A
  moderator removes one member every 20 minutes. Removed people can be let
  back in with one press. Source only (2026-12-29, `93419404a9`),
  `src/components/academy/social/clans/manage/SocialClanMembers.vue`,
  `src/components/academy/social/clans/manage/roles/`. Use a test clan.
- `ss-clan-start-invite-leave` (older screens, traced 2026-12-29) `Start a
  clan` (`social-clans-start-dialog`) asks for a name, a tag, a pitch and who
  can join; an account that owns a clan is told so instead, since one is the
  limit. Any member can invite (`social-clans-invite-dialog`) with a link of
  their own, and `New link` ends the old one. A clan that approves members
  takes a request with an optional note (`social-clans-join-note`). Leaving
  (`social-clans-leave-sheet`) makes an owner choose the next owner first.
  Your profile's clan stack (`social-wall-clan-stack`) opens the order of your
  clans, which picks the tag by your name. Source only (2026-12-29,
  `93419404a9`),
  `src/components/academy/social/clans/start/SocialClanStartSheet.vue`,
  `src/components/academy/social/clans/page/SocialClanLeaveSheet.vue`. Never
  create or leave a clan on production.
- `ss-board-settings-controls` (older screens, traced 2026-12-29) the Board's
  settings (`social-settings-dialog`, or `/home/settings/<page>`): Privacy
  sets who can reply, mention and see follows, saves your posts as a file and
  deletes them all after your handle is typed; Feed picks the tab Home opens
  on, reposts and Reset; Blocked lists blocked and muted people and muted
  words; Messages sets who can write to you, the spam filter and read receipts
  (off at first). Source only (2026-12-29, `93419404a9`),
  `src/components/academy/social/settings/`. Needs the Board; never confirm
  the delete.
- `ss-unmapped-rows` (found 2026-12-29 by reading the providers) Super Search
  rows no recipe covers yet. For anyone, a guest included: `Symbol last price
  label`, `Session bands` (below 1d), `Weak magnet`, `Strong magnet`, `Show
  all drawings`, `Open the docs`, `Open the Indicator Hub`, `Keep time range
  on interval change`, `12-hour clock`, `Tape (Time & Sales)`, `Pace gauge`;
  on a computer also `Import watchlist` and the `Orderbook DOM (Ladder)`
  columns. Signed in: `Browse live streams`, `Your purchases`, `Sell an
  Indicator`, `Daily agent limit`, `Futures size presets`, `Show alert lines`.
  A press on a futures row (Flatten, Reverse, Breakeven, Cancel all) sends a
  real order: never press those. Source only (2026-12-29, `93419404a9`),
  `src/composables/superSearch/providers/`. Rows read
  `super-search-result-<provider>:<id>-btn`; some may still raise a wall when
  pressed.

## How to get to it (user POV)

- Click `Search or ask anything ⌘K` in the top navbar, then type.
- Press `⌘/` (`Meta+/`) for Keyboard shortcuts; the same dialog's left nav has
  Appearance, Language and Release notes.
- Click any walled control as a guest (the camera, a multi-chart layout, the
  watchlist seat) to meet the sign-in dialog.
- Right-click the chart and pick `Chart settings…` for the list of pages;
  the magnifier in its head searches every page.
- Press Shift+T for My layouts.

## Driving it with control-kiyotaka

Preconditions: baseline from [chart boot](./chart-boot-and-data-plane.md), with
the top overlay cleared. Read the wall's state with:

```bash
DS="document.querySelector('#tc-container-0').__vueParentComponent.setupState"
./control-kiyotaka browser eval "JSON.stringify({auth:$DS.dialogStore.isAuthenticationDialogOpen,f:$DS.dialogStore.guestLoginFeatureId})"
```

- **`ss-open`.** `find testid global-nav-search-btn click`, then poll for
  `[data-testid=super-search-overlay]` before typing. The input is
  `super-search-input`. The overlay also carries
  `super-search-bubble-{indicators,tools,settings,shortcuts}-btn`. Result rows
  are sections with buttons `super-search-result-<id>-btn`, under
  `super-search-section-toggle-<category>-btn` headers keyed by the row
  CATEGORY, not the provider (`SuperSearchDialog.vue`; driven 2026-11-01:
  `orderbook` listed `-orderbook-`, `-panel-` and `-indicator-` toggles).
  **The empty box, driven 2026-10-29.** A guest's placeholder reads `Search the
  platform`, and the empty box shows the directory groups under
  `super-search-directory`. **Since `917261f149` (driven 2026-11-29 on
  `ae816e402e`) the order is `market, orderflow, trade, automate, build,
  learn`**, and the first half fills the left column: a guest (no `trade`
  section) read `market` and `orderflow` on the left and `automate`,
  `build` and `learn` on the right. `build` (`BUILD YOUR OWN`) lists
  `super-search-result-featureCommands:convert-from-pine-btn` (`Convert
  from Pine`), `super-search-result-settings:kata:panel-btn` (`Ask Kata`, an
  `OFF` toggle for a guest) and `super-search-result-panels:Editor-btn`
  (`New indicator in wrun`). Read the order from each
  `super-search-directory-<id>` box's position. The foot line is
  `super-search-key-hints` and
  `super-search-key-hints-enter`. The Ask starters (`super-search-starters`,
  `super-search-starter-{rsi,funding,alerts}-btn`), `super-search-ask-examples`
  and `super-search-other-results` are absent for a guest: they need the Ask
  lane, which needs a signed-in session (`askLaneOn` in
  `src/composables/superSearch/useSuperSearch.ts`).
- **`ss-theme`.** Fill `dark`. The `THEMES` section shows `Dark Mode` with an
  `on-off-toggle-btn`. Click it and read
  `document.body.className.match(/body--(light|dark)/)[0]`: driven, it went
  `body--light` to `body--dark` with no wall. Toggle it back afterwards.
- **Colour themes, driven 2026-10-29 and 2026-11-01.** Fill `volt`: the `THEMES`
  section lists `super-search-result-themes:color:Kiyotaka-btn` titled `Volt`
  (theme id `Kiyotaka`, English name Volt). Its click set the body class from
  `theme-percept` to `theme-kiyotaka` with no wall. In light mode the frame
  barely changes, so the class is the proof. Restore with `percept` or
  `terracotta`: the row `super-search-result-themes:color:Percept-btn` is now
  titled **Terracotta** (`en.json` renamed the display name; the id and the
  `theme-percept` class did not change, and the alias still matches `percept`).
  The other colour ids are Seoul, Shanghai, Classic, Sourgum, Carbon and Quartz
  (Carbon's row is `themes:color:CarbonCore`; since `2a87dabdda` its volume
  bars are translucent greys and the candles show through them, driven
  2026-11-05),
  plus `themes:shuffle`. **Modes, driven 2026-11-01:** `dark` lists one row,
  `themes:mode:dark` titled `Dark Mode OFF`; its click flipped `body--light` to
  `body--dark` and a second click back. There is no `themes:mode:light` row.
  `gray` lists `themes:mode:gray`, whose click raised the wall with
  `guestLoginFeatureId = "light-mode"`; Cream is the same door. Both are
  offered on every desktop (`canPickAppearanceModes()` is `!isMobileDevice()`),
  not only in the desktop shell.
- **`ss-guides`, attempted 2026-10-29: pending.** Fill
  `how does the footprint work`. On the operator's dev backend a guest got `No
  results found` and no `super-search-guides-section`, because
  `GET /api/v1/ask/config` answered `{"enabled":false,"surface":false,...}`.
  With `surface:true` the code-only Guides section should list up to three
  `super-search-result-guides:<kbId>-btn` rows (source:
  `useSuperSearch.ts`, the Guides block). Read the config first with
  `eval "fetch('/api/v1/ask/config').then(r=>r.text())"`. The Apply card and the
  command chips (`e21fa5b62c`) need the Ask lane, so a signed-in session.
- **`ss-ask-commands`, re-driven 2026-10-29 with the same result.** Fill `candles`. The `command`
  section lists `super-search-result-askCommands:ask-command:candles-visible:off-btn`
  and its `:on` twin. A click closed the overlay and set
  `tc[0].metadata[0].isHidden` to `true` with no wall, and the frame shows only
  VWAP and volume; the `:on` row restored it. The rows come from
  `src/composables/superSearch/providers/askCommands.ts` over the catalog in
  `src/ask/commands/rows/`: only rows marked `palette: true` that take no
  argument or a toggle are listed, and a row whose `available()` refuses (a
  guest, a phone, one chart) is left out per build. `alert lines` listed nothing
  for a guest. `zoom` listed only the older `commands:zoomIn` / `zoomOut` and
  hover-lens rows: zoom-reset and go-to-date are Ask-only verbs, not palette
  rows (still so on 2026-11-10: `zoomIn` and `zoomOut` have no second door).
  The Ask plan cards (`super-search-ask-plan-card`) are absent for a guest.
- **`ss-one-row`: one row per action (`e1ce349c4a`; driven 2026-11-10 on
  `c2c02b7b42`).** A keyboard command that has a palette row of its own
  (`src/constants/keymapSecondDoors.constants.ts`) folds into that row, which
  keeps the key caps; the `commands:` row is dropped when both would list.
  The pairs: `showKS` into `settings:tab:shortcuts`, `advancedSettings` into
  `settings:chart-settings`, `hideToolSidebar` into
  `settings:global:tool-sidebar`, `toggleMagnetMode` into `tools:magnet`,
  `toggleChat` into `panels:Chat`, `toggleWatchlistPanel` into
  `panels:WatchlistPane`, `toggleObjectsPanel` into `panels:Objects`,
  `toggleJournalPanel` into `panels:Journal`, `openHyperliquidView` and
  `openCallsPanel` into their `featureCommands:` rows, `hideAllDrawings` into
  `objects:objects-hide-all-drawings`, `spline` and `candle` into
  `chartStyle:`, and every tool key into its `tools:<tool>` row. Driven:
  `hide all drawings` listed one row, under `SHORTCUTS`, with `⌘ ⌥ H` caps;
  `chat` listed only `panels:Chat`; `magnet` listed `tools:magnet` and no
  `commands:toggleMagnetMode`; `keyboard shortcuts` listed
  `settings:tab:shortcuts` with `⌘ /`; `candle` and `spline` listed their
  `chartStyle:` rows (`spline` is titled `Chart Style: Line`). The Top band
  repeats rows that also list in their section, so count unique testids. A
  Top band row can carry a `.ss-row-badge` naming its section (`TOOLS`,
  `SETTINGS`, `CHART STYLE`, `SYMBOLS` were read). `Chat` and `Hide all
  drawings` now toggle from the palette (source); `market events` listed
  nothing for a guest. `expand` lists `commands:expandChart` (`⌥ Enter`),
  which since the same commit runs with no pointer on the chart: its click
  set the chart store's `activeExpandChartIndex` from `null` to `0` (driven;
  see the ticker bar guide's `tb-full-chart`).
- **Options-panel words find nothing for a guest — driven 2026-10-28.** Since
  `29c9cda0a2` the Options panel row carries extra names (`options chain`,
  `0dte`, `options profile`, `options panel`, `the options` and variants). For a
  guest `0dte` and `options chain` returned no rows at all, because the panels
  provider lists only panels `canOpen` allows
  (`src/composables/superSearch/providers/panels.ts:172`) and the Options panel
  is signed-in. `orderbook` still lists `panels:OrderbookPanel`, and `gex` lists
  the `OPTIONS_GEX`, `OPTIONS_HEATMAP` and `OPTIONS_GEX_CURVE` indicator rows.
- **No Polymarket row for a guest — driven 2026-10-28.** `polymarket` returned
  only `symbols:open-search`. The `Link Polymarket` command
  (`providers/polymarket.ts`) is listed only for a signed-in session (the
  `polymarket-execution` flag graduated in `b1f10f1e3b`). Re-driven
  2026-11-18: `polymarket` and `variational` listed only
  `symbols:open-search-btn`. Re-driven 2026-12-03 on `9bee4fa4a1`:
  `variational` and `link variational` listed only
  `symbols:open-search-btn`. Since `92785ff743` the Variational
  `cex-connect-*` and `trading-hub-link-*` rows need a signed-in session,
  the `variational-execution` flag and a build on Variational's network
  (`cexVenueOnBuildNetwork`: Omni trades on its testnet, so a build
  without `VITE_CEX_TESTNET=true` never lists them), and their subtitle
  is the venue's own link hint (`linkHintKey`). It is no longer just a
  signed-in venue like Bitget.
- **`ss-formula`.** Fill `SPY / GLD`. The `FORMULA` section offers
  `super-search-result-formula:SPY/GLD-btn` (`Plot SPY ÷ GLD`). Driven, a click
  switched the chart to `NYSE SPY / GLD` with title `SPY / USD / GLD / USD` and
  252 bars, with no wall. Restore the symbol afterwards. **Since `e023fe8c84`
  and `f3f2993a12` (driven 2026-11-13 on `963af59de1`) a hyphen with no
  spaces is a formula only between two known tickers**: `BTC-ETH` listed
  `super-search-result-formula:BTC-ETH-btn` (`Plot BTC − ETH`, `Formula ·
  Spread`), while `bid-ask` and `order-book` listed no formula row (`bid-ask`
  led with `axis:bid-ask-line` and `axis:bid-ask-label`). `SPY / GLD` still
  lists `Plot SPY ÷ GLD` (`Formula · Ratio`). The terms are checked against
  the local market list, so on a fresh device with no list loaded yet the
  syntax alone decides (source). Since `6c72ba88c1` a chain of three or more
  terms is picked in `chainTypedFormulaAssets` (two terms still in
  `pairTypedFormulaAssets`) and the row id joins every term with its
  operator; the multi-term id is not driven (source, 2026-12-19).
- **`ss-settings` (driven 2026-11-13 on `963af59de1`; `f3f2993a12`).** Fill
  `settings`: `super-search-result-settings:dialog-btn` (`Settings`) led,
  then `settings:tab:my-info`, `settings:chart-settings:display` and the
  other tabs. Its click opened `settings-pages-body` with a guest's nav
  `shortcuts`, `performance`, `language` and `notes`, and no wall. `open
  settings` listed it second (behind `Toolbar after drawing`): the launch
  word is stripped and ranks no higher than a synonym. `performance` listed
  `super-search-result-settings:tab:performance-btn` first, then
  `settings:global:high-performance` (`Performance Mode`). Close with
  `settings-pages-close-btn`.
- **`set-my-info` (driven 2026-12-17 on `3b54405de3`, landed on
  `main` as `cd81f185d2`).** Account settings without a login, when
  the backend is unreachable: merge `id`, `username`, `firstName`, `lastName`
  and `email` into the `user` store's `user`, then call the `dialog` store's
  `toggleSettingsPagesDialog(true, 'my-info')`. The page mounts for a guest,
  in page memory only; saving stays unproven. `setAppearanceLocal(mode)` on
  the `user` store draws all four modes without the sign-in wall. At rest the
  values are text (`profile-field-<key>-value`), and a click leaves no caret.
  `profile-edit-btn` turns the editable ones into `profile-field-<key>-input`;
  `Escape` drops the draft and keeps Settings open, and the next one closes
  it. With `myinfo-security-tab-btn` open over an edit, one `Escape` closes
  Settings. On `main` at `4899471b0e` the values were read-only inputs that
  took a caret, and the first `Escape` closed Settings. Aside needs an
  incognito window already open for `aside repl --incognito`, and closing its
  last tab closes that window.
- **`set-shortcuts`.** Blur any focused editor first
  (`eval "document.activeElement.blur()"`), then `press Meta+Slash`. Proof:
  `settings-pages-body` and `keyboard-shortcuts-search-input`. A guest's nav is
  `settings-pages-nav-{shortcuts,performance,language,notes}-btn` (driven
  2026-11-09 on `32dd0c6354`). Close with
  `settings-pages-close-btn`.
- **`ss-rows`, re-driven 2026-11-20 on `7c937b0a1f`.** The overlay shows
  whole on its first frame (`28f0ccf993`): a `MutationObserver` read
  `.ssv3-overlay` and `.ssv3-pill-input` at `opacity` `1`, `animation-name`
  `none`, no `entered` class, at insert. Tool rows take their aliases from
  the tool search's registry (`9a0ab7a3cf`): `channel` led with
  `super-search-result-tools:ParallelLine:Tool-btn` (`Parallel Line`,
  `Drawing tool`), then CCI, Donchian and Keltner, then Fib Channel,
  Disjoint Channel and Flat Top/Bottom. `auto scale` listed
  `axis:auto-scale` (`Auto Scale ON`), `axis:scale-price-only` and
  `commands:changeScaleMode`; the row's return to Auto now eases
  (`02de83a38a`, source). `one click trading` listed nothing: the
  `one-click-trading` row exists only with a connected Hyperliquid session
  (`2426af0110`, source). `hyperliquid btc` listed only the `Open symbol
  search` row. A symbol row under the cursor warms its market (see the
  chart boot guide's `boot-intent-warm`; not driven here).
- **`ss-rows` (driven 2026-11-06 on `8bcd72f8f5`, `6c0164fd35`).** Typing
  `anchored vwap` listed `super-search-result-wrun-registry:wrun-registry:@om-core/anchored-vwap-btn`
  leading with its store cover (`.isp img`), then
  `super-search-result-tools:AnchoredVwap:Tool-btn` with a bare tool glyph
  (`.ss-row-tool-glyph`) and the kind line `.ss-row-kind` reading `Drawing
  tool`, then the `as window` row and `super-search-result-indicators:VWAP-btn`
  (`.isp` with no image: a built-in with no cover gets the store's Official
  picture box). Indicator rows no longer show a category pill in the Top band.
  The foot's Enter hint follows the active row: `Draw` on the tool row and
  `Add` after one `ArrowDown` (read the `kbd` parents; the hint has no
  testid). Only real drawing instruments carry `Drawing tool`; magnet,
  switch and Remove rows do not.
- **`set-notes`.** `find testid settings-pages-nav-notes-btn click`. Proof: the
  `release-notes-version-<ver>-btn` rows (81 on 2026-10-28, `4.49.0` newest).
  **Driven 2026-11-30 on `51a3af0e08` (a no-session lane)** from Super
  Search (`release notes`, `Enter`): 87 rows led by `4.62.0 Latest` (`New
  indicators, Net Flow filters and more.`, November 30, 2026), then
  `4.61.0`, `4.59.0`, `4.53.0 Spotlight`. The selected row's pane
  (`.rn-content`) opened on its own with the title `New indicators, Net
  Flow filters and more.` first, then `New` and `Order Flow Signals.`,
  `Naked Levels.`, `A new symbol search.` One open looked empty: the tab
  had drifted hidden, so the frame was stale and the row count read `0`;
  after `browser tab t1` the same page read 87 rows and a filled pane. The
  per-release dialog (`ReleaseNotesDialog.vue`) labels New, Improved and
  Fixed on its rail and keeps the counter and arrows for the phone card
  (source, not driven).
- **`ss-social` (driven 2026-11-30 on `51a3af0e08`, a no-session lane,
  under the override).** Set `localStorage['kiyo.flag-overrides']` to
  `{"om-social-network":true}` and reload (read on a dev build only;
  remove the key after). A `Create` button joined the top nav and the
  footer showed `OM Board`. `board` in Super Search listed
  `super-search-result-panels:Board-btn` first, then
  `featureCommands:academy-btn` (`Open OM Board`), and the `social:` rows
  `notifications`, `messages`, `board-tile` (`The Board feed as one cell of
  ...`), `settings` (`Board settings`, `Profile, privacy and
  notifications`), `saved` (`Saved oms`), `vibes` (`My vibes`) and `write`
  (`Write an om`). A click on `super-search-result-social:settings-btn`
  opened `social-settings-dialog` with no wall, nav
  `social-settings-nav-<id>` for profile, privacy, notifications, feed,
  messages, vibes, trades (`Verified trades`) and blocked. Notifications
  (`social-settings-page-notifications`) shows From, Trading focus and a
  replies switch (`Trading focus` is gone since `5c2b30d0a9`; see the
  2026-12-02 note below), then four folded push groups,
  `social-settings-notify-group-<id>` with `-count` and `-toggle`:
  Conversations `All on`, Reactions `3 of 4 on`, People `Off`, From
  OpenMarket `2 of 5 on`. The Reactions toggle opened Vibes, Omifies,
  Likes (`In app only`), Replies marked Helped and My cards. Not driven:
  the dialog's settings search (no testid found), a change saved with the
  backend down, a push click marking the Board row (`b3befadb13`, signed in
  only), and the social routes (`SocialOm` `om/:id`, `SocialMessages`,
  `SocialProfile` `u/:handle`, ...).
  **Re-driven 2026-12-01 on `336a641123` (a no-session lane, the same
  override).** `board` listed `panels:Board`, `featureCommands:academy`
  (`Open OM Board`), `social:notifications`, `socialArticles:place`
  (`Articles`), `social:board-tile`, `social:settings`,
  `academy:open-academy` (`OM Board`), `social:messages`, `social:saved`
  and `social:clans` (`Clans`); `clans` lists `social:clans`, and `vibes`
  lists no social row (`ffc0e633ed`). `write` lists `social:write` (`Write
  an om`), `social:write-article` and the `commands:socialNewOm` and
  `commands:socialNewArticle` palette rows. `socialArticles:*` is gated on
  `!jwt.isGuest`, which a no-session lane reads `false`, so a real guest
  should not see `Articles` (source). The settings nav is seven pages:
  profile, privacy (`Privacy and safety`), notifications, feed, messages,
  trades (`Verified trades`; since `ba35e31903` also `Clan trades`,
  `social-settings-trades-clans`, see the Clan trades note above, source)
  and blocked (`Blocked and muted`). The push
  groups now read Conversations `3 of 4 on` (Replies, Mentions, Messages,
  and the new `Links to your articles`), Reactions `2 of 3 on` (Omifies,
  Likes `In app only`, Replies marked Helped, My cards `Kept, forked,
  collaboration`), People `Off`, From OpenMarket `2 of 4 on` (Calls
  graded, Verified trade stamps, Moderator and staff notices, Weekly
  digest). The routes moved to `/chart/home` (`1175653aff`,
  `0654a60cb7`); each `browser open` below then 12 s, reading
  `$router.currentRoute.value.name`: `/chart/board/saved` became
  `/chart/home/bookmarks` (`SocialSaved`, `social-page-saved-feed-failed`);
  `/chart/home?lens=clans` (`Academy`) selected the `Clans` tab and held
  `social-clans-home-loading`; `/chart/home/articles` (`SocialArticles`)
  showed `articles-place-failed`; `/chart/clan/test` (`AcademyCommunity`)
  showed `social-clans-page-failed` (`This did not load`, `Try again`);
  since `db95a641a1` that address sends a visitor without a session to
  the clan guest page instead (`ClanGuest`, see the om page's
  `omg-clan`; source, 2026-12-08).
  Each page's right column showed `social-suggested-failed`. The left rail
  reads Home, Notifications, Messages, Clans, Articles, Saved, Settings
  and `New om`. **The Clans tab's skeleton never clears on a no-session
  lane:** `loadMine()` returns at once without a viewer
  (`src/store/social/clans.ts`), so `social-clans` keeps `mineLoaded` and
  `mineFailed` both `false` and the column stays `loading` (still so after
  45 s); a signed-in read that fails shows the feed instead
  (`clansColumnView`). Not driven: the root addresses (`root-addresses`
  flag, `/home` and `/@handle` at the host root), `/@handle` and
  `/@handle/article/<id>` (a guest gets the page's guest twin,
  `omg-article` in [the om page](./om-guest-page.md), since `e2bd17140c`), the clan sheets, articles editor and clan chat (signed in, the
  backend).
  **Driven 2026-11-26 on `1d1a3e1410` (a guest JWT)** from Super Search
  (`release notes`, `Enter`): 84 rows led by `4.61.0 Latest` (`Custom
  intervals, free on every plan.`, November 25, 2026), then `4.59.0`,
  `4.53.0 Spotlight`, `4.49.0`; no `4.60.0` and no `4.58.0` row. `4.61.0`
  has no audience, so every viewer sees it and it takes `Latest`. Its body
  reads `Chart on candle sizes between the presets, like 18m, 90m and 2d,
  on every plan, Free included. Open the interval menu, press Custom, type
  a size and press Use.` and `Where they do not run yet: Alerts, Replay and
  the order book heatmap stay on the regular intervals.` That last clause
  is out of date: `3cacf4483d`, an hour later, runs the Order Book Heatmap
  at seven custom sizes (a product copy gap). Count the rows with a quoted
  prefix selector, `[data-testid^="release-notes-version-"]`, and re-read
  before trusting a `0`: an unquoted prefix read three seconds after the
  palette's `Enter` gave `0` while the page was up, and the quoted read a
  minute later gave 84 (timing and quoting were not separated).
  **Driven 2026-11-25 on `ec531568de` (a guest JWT)** from Super Search
  (`release notes`, `Enter`): 83 rows led by `4.59.0 Latest` (`TPO chart,
  trading in replay and more.`, November 24, 2026, no spotlight badge),
  then `4.53.0 Spotlight` (`The US tape.`), `4.49.0`, `4.48.0`; no
  `4.60.0` row. `4.60.0` is the cTrader launch with the `ctrader`
  audience (`fx-ctrader` on a computer), and the list hands `Latest` to
  the newest entry the viewer can see (`releasesForViewer`), so a guest's
  `Latest` is `4.59.0`. The `4.53.0` spotlight replay now starts from the
  second row. A testid holding dots breaks a CSS attribute selector
  without quotes: select by prefix and read `dataset.testid`.
  **Driven 2026-11-24 on `8cd7ad448e` (a guest JWT)** from the palette row
  `super-search-result-settings:tab:notes-btn`: 82 rows led by `4.53.0
  Latest Spotlight The US tape. November 5, 2026`, then `4.49.0`, `4.48.0`
  and `4.45.0`, down to `1.1.0`; the nav read Keyboard Shortcuts,
  Performance, Preferences and Release Notes.
  **Driven 2026-11-21 on `92f4a841ef` (a guest JWT):** 82
  `release-notes-version-<ver>-btn` rows, `4.53.0` (`Latest`, `Spotlight`,
  `The US tape.`, `November 5, 2026`) first, then `4.49.0`, `4.48.0` and
  `4.45.0`, down to `1.1.0`; no `4.57.0` row and no `4.58.0` row (the
  Black Friday release, removed by `41ad78a27b`). The palette row
  is `super-search-result-settings:tab:notes-btn`. The nav reads Keyboard
  Shortcuts, Performance, Preferences and Release Notes for a guest.
  **Driven 2026-11-20 on `7c937b0a1f` (no session):** 84 versions, led by
  `4.53.0 Latest Spotlight The US tape. November 5, 2026`, then `4.50.0`
  and `4.49.0`; no `release-notes-version-4.57.0-btn`, whose audience is
  the moved-to-Ultimate member (`ebbd08ef1d`, source). The first nav click
  after the open may not take (see Gotchas).
  **Driven 2026-11-19 on `413f86e5af`:** a guest's page led with `4.53.0
  Latest Spotlight The US tape.` (82 versions). With
  `kiyo.flag-overrides` `{"pane-sides":true}` and a reload it led with
  `4.56.0 Latest Spotlight Panes on any side. November 18, 2026` (83
  versions). `4.56.0` (`92d1f0f188`) has the audience `pane-sides`, which
  needs the flag on a desktop layout, so with the flag dark nobody gets it.
  Its launch window is gone (`72e93371a2`); a guest never gets one at boot.
  **Driven 2026-11-13 on `963af59de1`:** a guest's page still led with
  `4.53.0 Latest Spotlight The US tape.` and listed no `4.54.0`. `4.54.0`
  (`Alerts on drawings.`, `3b007b5f4f`) has the audience `drawing-alerts`,
  which lists it only for a signed-in session since `06e62c10c2` graduated
  `drawing-alert-one-click`; a guest never sees it. Its launch window is
  gone (`72e93371a2`).
  **Driven 2026-11-06 on `8bcd72f8f5`:** the Super Search row
  `super-search-result-settings:tab:notes-btn` (query `release notes`) opened
  the page with 82 rows, `4.53.0 Latest Spotlight The US tape. November 5,
  2026` first: its audience is `stocks`, and a guest then read `us-equities-full`
  ON (since `06e62c10c2` the flag is gone and the spotlight is everyone's). A version row's click only selects it. **To replay a
  launch window (source, 2026-12-27):** click
  `release-notes-version-4.69.0-btn`, then `release-notes-watch-btn`, expect
  `weekly-roundup`, and close it with `feature-spotlight-close-btn`. The
  badge and the `4.53.0` window this pass drove are gone.
  Poll for the rows: a nav click made straight after `Meta+/` once left the page
  on Keyboard Shortcuts, and a second open and click switched it within 2 s.
  The `language` row reads `Preferences`; since the design-system round it
  reads `Language` and the appearance modes moved to `Appearance` (driven
  2026-12-06).
  Re-driven 2026-10-29: 81 rows, `4.49.0` newest. The `4.0.0` row now reads
  `4.0.0 Spotlight OPENMARKET V4` (`dc9ed408ee`), and the page body carries no
  `Kiyotaka`. Source holds 88 entries on `215896e614`; `4.52.0` (`Trade
  futures.`, `audience: 'futures'`, `12f71dc90b`), `4.51.0` (`options`) and
  `4.50.0` (`wrun-launch`) are filtered by audience, so a guest's count is a
  viewer's, not the file's. Re-driven 2026-11-03: 81 rows, `4.49.0` first,
  `1.1.0` last, no `4.52.0`. The version list now scrolls inside
  `.rn-sidebar__scroll` (`overflow-y: scroll`, with an edge fade) and
  `.rn-sidebar` itself no longer scrolls (`90a639ffaa`). That day the first
  `find testid settings-pages-nav-notes-btn click` left the page on Keyboard
  Shortcuts again; an `eval` click on the same node switched it, so poll for
  `[data-testid^=release-notes-version-]` after the click and click once
  more if it reads `0`.
- **The close corner, driven 2026-10-29.** Since `4f5cc1622e` every settings
  page reserves the close button's gutter: `.settings-page-title-row` carries
  `padding-right: 30px` and `settings-pages-close-btn` sits in it. A guest's
  Keyboard Shortcuts page showed no `Reset all` button (it appears only with a
  customised shortcut), so the overlap fix itself was not seen.
- **`guest-wall`.** `find testid global-nav-screenshot-btn click` raised it with
  `guestLoginFeatureId = "screenshot"`. The form carries
  `login-signup-submit-btn`, `login-signup-use-password-btn`,
  `login-signup-passkey-btn`, `login-signup-google-btn`,
  `login-signup-twitter-btn`, `login-signup-forgot-password-btn` and
  `login-signup-tos-link`. Clear it with `press Escape`.

  Feature ids driven on 2026-10-27, by door:

  | Door | `guestLoginFeatureId` |
  |---|---|
  | `global-nav-screenshot-btn` | `screenshot` |
  | an official row's Add in the Indicators dialog | `indicators` |
  | `tb-layout-matrix-cell-1-1-btn` | `multi-chart` |
  | `tb-watchlist-toggle-btn` | `watchlist` |
  | `tb-news-toggle-btn` | `news` |
  | `tb-editor-toggle-btn` | `script-editor` |
  | `tb-options-btn` (absent for a guest since `b1f10f1e3b`) | `terminal` (until then) |
  | `tb-heatmap-toggle-btn` (turning the heatmap on) | `orderbook-heatmap` |
  | `tb-heatmap-kind-<kind>-btn` (2026-11-08) | `orderbook-heatmap` |
  | `alert-add-menu-price-btn` | `alert` |
  | `Alt+W` with the chart focused (2026-10-28) | `watchlist` |
  | `tb-panels-row-replay` (2026-10-28) | `chart-actions` |
  | `tb-panels-row-scanner` (2026-10-28; the row shows only when pinned since `ea00ce5ff0`) | `terminal` |
  | `tb-panels-row-footprint` (2026-10-28) | `volume-footprint` |
  | `tb-panels-row-chat` (2026-10-28) | `community-chat` |
  | a package link, `?indicator=` or `?wrunRef=` (2026-10-28) | `indicators` |
  | `tb-panels-row-watchlist`, `-news`, `-editor` (2026-10-28) | `watchlist`, `news`, `script-editor` |
  | `themes:mode:gray` or `themes:mode:cream` (2026-11-01) | `light-mode` |
  | `featureCommands:layout-templates`, the `Explore` row (2026-11-01) | `workspace` |
  | `indicator-menu-pane-move`, the legend menu's `Move to new pane` (2026-11-02) | `indicators` |

  Re-driven 2026-11-02 on `a4488341f6`, every id unchanged (the camera, the
  row Add, the matrix cell, the seat, `Alt+W`, News, Editor, Options, the
  heatmap switch, the alert price item, the seven Panels rows, Gray, Explore,
  `?wrunRef=`), plus the pane-move door above. The wall's heading is the
  feature's name (`Technical Indicators` for `indicators`) over `Sign in or
  create an account`.

  Re-driven 2026-10-28 with the same ids: the camera, an official row's Add,
  `tb-options-btn`, `tb-heatmap-toggle-btn` and `alert-add-menu-price-btn`;
  `multi-chart` from `tb-layout-entry-2H-btn` rather than the matrix cell; and
  `watchlist`, `news` and `script-editor` from their Panels rows
  (`tb-panels-row-<id>`) rather than the bar seats.
  Re-driven 2026-10-29 on `78ec9625d9`, every id unchanged: `screenshot`,
  `multi-chart` (`tb-layout-entry-2H-btn`), `terminal` (`tb-options-btn` and
  the Scanner row), `orderbook-heatmap`, `alert`, `watchlist` (`Alt+W` and its
  row), `news`, `community-chat`, `volume-footprint`, `script-editor` and
  `chart-actions`. The wall needs a moment to render: an `Escape` sent straight
  after the click can land first and leave the wall up, so read
  `isAuthenticationDialogOpen` before clearing.
  Re-driven 2026-11-01 on `120d5d5d32`, every id unchanged, plus `light-mode`
  from the Gray row and `watchlist` from `tb-watchlist-toggle-btn` itself (the
  seat is in the bar while no panel is open). The store's JSON comes back from
  `browser eval` with escaped quotes (`{\"open\":true}`), so a shell match
  on `"open":true` never fires; strip the backslashes or match `open\":true`.
  One pass lost its first seven wall drives to that.

- **`set-lite`: Lite charts (`14e97da372`, `b62ef4c998`, `fe722ed806`; driven
  2026-11-09 on `32dd0c6354`).** `find testid settings-pages-nav-performance-btn
  click` opens `performance-settings-page`, whose `light-charts-setting-row` holds
  one `on-off-toggle-btn` (`aria-checked`). The state is `localStorage`
  `kiyo:pref:light-charts` (`1`, or absent when off); a click also writes
  `kiyo:pref:light-charts:decided`. While on, the chart carries
  `light-charts-chip` (name `Lite charts on`, no visible text); a click opens
  `light-charts-card` with `light-charts-turn-off`, and turning it off raises a
  `Lite charts off. Change it anytime in Settings. Undo` notice. **Since
  `a7ea04f3c7` that notice is an action message (driven 2026-12-06):**
  `toast-action` at `570,794`, 299 by 58, bottom centre above the footer,
  close `toast-action-close`; `.q-notification` matches nothing any more.
  The Performance page's own switch raises no notice either way. Drive that
  notice's `Undo` by its row, not `find role button --name "Undo"`, which picks
  the footer's undo first. No gate: a guest reaches it. Not driven: the chart
  settings On Screen page's copy of the row and the phone drawer's.
  **Only the hardware class offers it now (`21126deb8b`, source).** The
  `Panning choppy?` ask after choppy drags is gone: measured stutter is
  telemetry only. A device the older boot-time probe alone had switched on,
  with no decision stored and no hardware group, is switched off once and
  silently when its settled probe reads a fast display (source,
  `src/utility/chart/lite/lite-hint.ts`), so a reused profile can lose
  `kiyo:pref:light-charts` with no notice. A fresh profile is unaffected.
  **The auto-on notice changed (`3f5157eca1`, source).** It now reads `Lite
  charts is on` / `Smoother panning on this computer. Turn it off anytime
  in Settings.` with `Turn off` only, as a timed card in the top-right
  banner stack (`toast-banner`, `toast-banner-close`); `Keep` is gone, and a
  close or a timeout stores no decision. Aside's browser on the mini does
  not count as a weak device, so the notice did not fire there.
  **`Keep` stored the decision (driven 2026-11-10 on `c2c02b7b42`; the
  button is gone).** The
  auto-on writes `kiyo:pref:light-charts` `1` but no `:decided` key; `Keep`
  wrote `kiyo:pref:light-charts:decided` `on`, the chip stayed, and a later
  navigation back to `/chart/` raised no notice.
- **`set-timezone` rebuilt with an `Exchange` zone and a search
  (`2c00cd33c6`, `c75024f3ca`; driven 2026-11-21 on `92f4a841ef`, a guest
  JWT).** `find testid footer-timezone-select click` opens a list of 109
  `role=option` rows (`.timezone-region`) under a search field
  `footer-timezone-search` (placeholder `Search time zones`). The first
  row is `timezone-row-exchange` (`Exchange`, `Market's own time`, and the
  current chart's zone, `UTC` on a crypto chart); it is the only row with
  a testid. The rest are one row per city with its offset (`Honolulu
  UTC-10`, `Alaska UTC-9` and on); `New York` also carries `ET`. Filling
  the search with `tok` left `Tokyo UTC+9` and `Tokelau UTC+13` and hid
  the Exchange row; `new y` left `New York ET UTC-5`; `zzzz` read `No time
  zone matches`. Clicking `timezone-row-exchange` set the `user` store's
  `settings.timezoneMode` to `exchange` and left `settings.activeTimezone`
  alone. In that mode the footer read `UTC` on BINANCE.F BTCUSDT and, on
  `EQUITIES · TRADES AAPL`, `UTC-5` with the clock `15:46:13` against
  `20:46:13` UTC. A city row returns to a fixed zone: the `Reykjavik` row
  (search `utc` lists Casablanca, Dublin, Lisbon, London and Reykjavik,
  all `UTC`) set `timezoneMode` `fixed` with `Atlantic/Reykjavik`, the
  boot zone; there is no bare `UTC` row any more. No wall rose for the
  guest, and a reload drops a guest's pick. Not driven: a CME chart on
  Chicago time, the time axis's menu row and the phone Settings page.
- **`set-timezone` as driven 2026-11-08 on `943281a2eb` (`2cad385819`; the
  list and the `UTC` row below are stale since `c75024f3ca`).** `find testid footer-timezone-select click`
  opens a list of `role=option` rows (`.timezone-region`, no per-row testid),
  each a city under its offset for the current instant: after the US clocks
  went back, `Los Angeles` read `UTC-8`. Click the row by its city text. The
  pick wrote `user` store `settings.activeTimezone`
  (`{label:'UTC-8', timezone:'America/Los_Angeles'}`), the footer read
  `UTC-8` and its clock `12:06:18` against `20:06` UTC, and no wall rose for
  the guest. To restore, pick the zone the run started on: the bare `UTC`
  label's row stored `Atlantic/Reykjavik`, not the boot zone. Since `2cad385819` chart times read the
  zone's offset at each instant, so a time on the far side of a clock change
  shows its own offset (source, `src/utility/chart/display-timezone-offset.util.ts`).
  The Settings pages' Timezone page is the phone's
  (`platform: 'mobile'` in the settings provider); a desktop uses the footer.
- **Trade settings' menus are ComboBoxes (`18c8a69659`; source).** The fill
  sound and idle menus (`trade-settings-fill-sound-tone`,
  `trade-settings-idle`) are ComboBoxes: the row testid wraps a
  `combo-box-trigger-btn` with `combo-box-option-<value>` rows, not a native
  select. The page needs a
  signed-in trading context.

- **Proof.** The store read, the overlay or page testid, and a screenshot.
- **`set-price-line` (driven 2026-11-14 on `c7d4eccfac`; `fd7c368a8c`).** Fill
  `price line width` and click `super-search-result-axis:price-line-width-btn`
  (the palette also lists `Bullish price line` and `Bearish price line`; all
  three open the page and toggle nothing; the row's subtitle still reads
  `Price axis`). **Since `1607afdb85` (driven 2026-11-28 on `511ce25e50`)**
  the docked settings card opens on `chart-settings-page-scales`
  (`chart-settings-page-title` `Scales & Spacing`, `Scales and spacing`
  since the sentence-case round), scrolled to the row, with
  the Price axis group's Advanced fold (`price-axis-advanced`) already open;
  `price-axis-line-width` (`Price line width`, `1 px`),
  `price-axis-line-bullish` and `price-axis-line-bearish` (colour pickers)
  sit in that fold under `Last price`. The old `chart-settings-page-priceAxis`
  page is gone. They show only while Last price is
  `Line` or `Both`: its `segmented-label-btn` hid all three, and
  `segmented-line-btn` brought them back. The width is a scrub number whose
  value span covers its input, so a click on the input fails with `covered by
  <span.scrub-number__value>`: run `browser click "[data-testid=price-axis-line-width]
  .scrub-number__value"`, type the width and press `Enter`. Proof:
  `chartStore.mergedAllCharts[0].metadata.customChartStyles` read
  `{"priceLineWidth":2}`; the card's `overlay-settings-reset-defaults-btn`
  cleared it to `{}`. An edit made while the tab is hidden never reaches the
  store (the write waits for an animation frame): re-front the tab first.
- **`set-pages` as a tab strip (driven 2026-12-06 on `f3e42e8cc2`;
  `3ee2abb6b8`, `52840504c1`).** Open Chart settings from the chart's
  context menu (`chart-ctx-settings`, which reads `Chart settings…`). The
  panel opens straight on the Appearance page: `chart-settings-root` is in
  the DOM but hidden, so a `waitForSelector` on it times out. The page
  buttons are tabs (`role=tab`, `aria-selected`) with the old testids:
  `chart-settings-page-appearance-btn` (`Appearance`, selected),
  `-scales-btn` (`Scales and spacing`), `-hours-btn` (`Trading hours`),
  `-screen-btn` (`On screen`) and `-indicators-btn` (`Indicators`), plus
  `settings-page-menu-btn`, whose menu lists the same five as
  `settings-page-menu-<id>-btn` (**gone for the chart's pages since
  `81e127a8e7`**: the tabs now sit in the side list `settings-page-list`,
  an icon band named by `aria-label` under 608 px of panel, so find them by
  testid or name, not by text; source only, 2026-12-11). A tab click shows `chart-settings-page-<id>`
  (the hours page showed). The head: `settings-target-picker-btn` (`Main`,
  name `Choose what to set up`), `settings-search-btn` (`Search settings`),
  `overlay-settings-reset-defaults-btn` (a glyph with no text, name `Reset
  to defaults`), `settings-panel-mode-btn` (`Dock in the Objects panel`)
  and `overlay-settings-close-btn` (`Close`). Appearance's theme row ends
  in `chart-settings-theme-save-as-btn` (`Save as theme…`) and
  `chart-settings-theme-reset-btn` (`Reset`); its Candles card reads `Up
  color` and `Down color`. The list-and-back-arrow recipe below is the phone
  flow now.
- **`set-pages` (driven 2026-11-28 on `511ce25e50`; `1607afdb85`).** Open
  Chart settings from the chart's context menu (`mouse move 400 400`,
  `mouse down right`, `mouse up right`, then `find testid chart-ctx-settings
  click`). The panel's head reads `Main` and the body is `chart-settings-root`:
  `chart-settings-page-appearance-btn` (`Appearance`, value `Terracotta`),
  `chart-settings-page-scales-btn` (`Scales & Spacing`),
  `chart-settings-page-hours-btn` (`Trading Hours`),
  `chart-settings-page-screen-btn` (`On Screen`), then under `On this chart`
  `chart-settings-page-indicators-btn` (`Indicators`, value `1 indicator` in
  `chart-settings-page-indicators-value`). A guest sees no
  `chart-settings-page-trading-btn` (listed only for an account that draws on
  a chart). A page row opens `chart-settings-page-<id>` with
  `chart-settings-page-title` and `chart-settings-back-btn` back to the list.
  The old tab ids live on as sections: `chart-settings-section-{style,
  priceAxis,pane,source,sessions,timeAxis,events,display,trading}`
  (Appearance holds `style`; Scales & Spacing holds `priceAxis`, `pane` and
  `source`; Trading Hours holds `sessions`, `timeAxis` and `events`; On
  Screen holds `display`). Less used rows sit in closed `Advanced` folds
  (`price-axis-advanced`, `pane-space-advanced`, `chart-source-fold`,
  `chart-style-{volume,chart}-fold`, `display-settings-fold-{chart,app}`),
  each opened by its `<fold>-toggle` button (`Advanced`, `N more` while
  shut). **Search:** `settings-search-btn` opens `settings-search-input`;
  a match shows under a caption with its page's name
  (`.i-settings-search-page`), and `zzqqxx` showed `settings-search-empty`
  (`No settings match “zzqqxx”` / `Some settings show only when another
  setting is on.`). `scale mode` showed the `Scale mode` row normally, but a
  row inside a closed fold shows blank (see Gotchas). Close the panel with
  `overlay-settings-close-btn`; `Escape` leaves it open. Not driven: the
  Appearance theme tiles (`chart-settings-theme-<key>-btn`) and the live
  `chart-style-preview`.
- **`set-crosshair` (driven 2026-11-30 on `51a3af0e08`; `6e0a09a8f2`, a
  no-session lane).** Open Chart settings (`set-pages`), then
  `chart-settings-page-appearance-btn` and `chart-style-chart-fold-toggle`.
  The fold lists `Crosshair Style` (`Crosshair style` since the
  sentence-case round, source; `chart-style-crosshair-style`, read
  `Dashed`) and `Crosshair Width` (`chart-style-crosshair-width`, read `1
  px`) under the Crosshair colour. Click the row's testid, then `find role
  option click --name "Dotted" --exact` (options Solid, Dashed, Dotted;
  widths `1 px` to `4 px`). Dotted and `3 px` stored
  `mergedAllCharts[0].metadata.customChartStyles` `crosshairStyle: 3,
  crosshairWidth: 3`, and `#tc-inner-0` carried `--tc-crosshair-width`
  `3px`, `--tc-crosshair-dash` `3px`, `--tc-crosshair-gap` `6px`; the
  crosshair drew dotted and thick. Solid read dash `4px`, gap `0px`.
  Dashed and `1 px` cleared all three variables and stored `crosshairStyle:
  2, crosshairWidth: 1`. Super Search's settings rows gained keywords for
  both rows (source). Not driven: a reload. The `Reset style` button is gone
  (`9a42f868bc`); the head's glyph `overlay-settings-reset-defaults-btn`
  resets the page. Since `c1a5606ddd` the glyph shows only on Appearance,
  Scales and spacing, Trading hours and On screen (none on Trading or
  Indicators), and it resets every row of that page, the Advanced fold
  included, as one undo step (`PAGE_RESETS` in
  `src/components/dialogs/ChartSettingsPages.vue`; source, 2026-12-10).
- **`set-session-breaks` (driven 2026-11-30 on `51a3af0e08`; `74c76cdca6`,
  BINANCE.F BTCUSDT 1h).** `chart-settings-page-hours-btn`, then the
  `Session breaks` switch (an `on-off-toggle-btn` beside the label; it is
  disabled at 1d and above). On, three rows appear:
  `time-axis-session-break-color` (`Break color`, with
  `time-axis-session-break-color-reset` once a colour is picked),
  `time-axis-session-break-style` (`Break style`, `Dashed`) and
  `time-axis-session-break-width` (`Break width`, `1 px`). Solid and `3 px`
  stored `customChartStyles.sessionBreakStyle` `1` and `sessionBreakWidth`
  `3`, and the chart drew solid 3 px break lines (frame
  `13-session-break-rows.png`). Off again, the three rows left the DOM.
  Not driven: the colour picker (`colorsByMode.<mode>.sessionBreakColor`).
- **`set-zoom-price` (driven 2026-11-29 on `ae816e402e`; `879b97fd8c`, a
  no-session lane).** Fill `zoom price` in the palette: one row,
  `super-search-result-settings:toggle:zoom-price-with-time-btn` (`Zoom
  price with time OFF`). A click turned it `ON` with no wall and set
  `<pinia>.get('user').settings.zoomPriceWithTime` to `true` (the key is
  absent before the first flip; source lists it among a guest's saved
  settings, a reload not driven). On the
  Scales & Spacing page the row is `pane-zoom-price-with-time`, in the
  `Scale` group under `Scale mode`, main pane only; its switch is
  `[data-testid=pane-zoom-price-with-time] [data-testid=on-off-toggle-btn]`,
  named `Zoom price with time` in the a11y tree (`switch`, `checked`). The
  page row and the palette row write the same value. The engine reads it as
  `window.tc[0].settings.bodyZoomScalesManualPrice`. **Behaviour proof:**
  pick `Manual` under Scale mode, then zoom the body with a synthetic wheel
  (see the boot guide's Gotchas); read the visible bars from
  `metadata[0].viewport` and the price span from
  `canvasChartController.api.priceScaleControllers[0].priceScaleValues`.
  Off: 254 to 185 bars, price ticks unchanged at 53000 to 66500. On: 185 to
  135 bars and ticks 53000-66500 to 55000-65000, about the same factor. An
  Auto pane never reads the switch. Put Auto back and the switch off after.
- **`set-layouts` (driven 2026-11-28 on `511ce25e50`; `6f7a1e7619`).**
  `press Shift+T` opened `layouts-dialog` on `layouts-my-layouts-pane` with
  no wall for a guest (tabs `layouts-tab-my-workspaces` and
  `layouts-tab-community-browse`, `layouts-search-input`,
  `layouts-dialog-new-layout-btn`, `layouts-dialog-close-btn`). The list
  head carries `layouts-select-btn` (`Select`) and `layouts-sort-btn`
  (`Last Opened`; `Last opened` since the sentence-case round, source) beside the group (`layouts-group-previous7`, `Previous 7
  days`, `layouts-group-count` `1`); the `n layouts` total is gone. The
  guest's one row is `layouts-row-guest-workspace` (`Guest Workspace BTC-USD
  · 1h Active`) with `layouts-row-favorite-…` and `layouts-row-more-…`
  (shown on hover). `Select` is `disabled` while the only row is the active
  layout, so a guest cannot reach select mode (`layouts-select-toggle-all-btn`,
  `layouts-select-done-btn` and the bottom bar are source only). Fill
  `zzqqxx`: `layouts-my-layouts-empty` read `No layouts match` / `Try another
  name, or clear the search.` with `layouts-clear-search-btn` (`Clear
  search`), whose click emptied the field and brought the row back.
  **Handles since `fa980bec9c` (source, 2026-12-17, `a3d2fa60f4`; not
  driven).** Four of the handles above are gone with the tabs:
  `layouts-tab-my-workspaces` is `sidebar-dialog-item-myLayouts`,
  `layouts-tab-community-browse` is `sidebar-dialog-item-trending`,
  `layouts-search-input` is `sidebar-dialog-search` (with
  `sidebar-dialog-search-clear`), and `layouts-dialog-close-btn` is
  `sidebar-dialog-close`; `layouts-group-count` is gone with no
  replacement. The other places are `sidebar-dialog-item-favorites`,
  `-madeByYou` (signed in only), `-orderFlow`, `-scalping`, `-dayTrading`,
  `-swing`, `-derivatives` and `-multiChart`, in place of the template
  chips. `layouts-select-btn` and `layouts-dialog-new-layout-btn` sit in
  the pane's header; `layouts-select-by-btn` (`Select by`) joins select
  mode. An empty search reads `No results for "<words>"` / `Check the
  spelling or try a new search.` A delete or an unpublish is confirmed in
  the dialog (`delete-workspace-inline`, `unpublish-layout-inline`, each
  with a `-cancel-btn` and a `-confirm-btn` of its own family), and a
  delete leaves `layouts-deleted-undo-btn`. A range or tick chart's row
  reads its size (`BTCUSDT · 1000R`), not `1m` (`e040ff4c25`). Guest
  recipe: `press Shift+T`, expect `sidebar-dialog-item-myLayouts` and the
  guest row; click `sidebar-dialog-item-trending` and expect
  `layouts-templates-pane`; fill `zzqqxx` in `sidebar-dialog-search`;
  click `sidebar-dialog-close`.
- **`set-tooltips` (driven 2026-11-14; `af600b6397`).** Fill `tooltips`: the
  row `super-search-result-tooltips:global:tooltips-btn` reads `Tooltips Hide
  tooltips ON`. Its click wrote `localStorage['kiyotaka:tooltips:v1']` `off`
  and put `tips-off` on `document.body`; the row then read `Show tooltips
  OFF`, and a second click wrote `on`. Since `1607afdb85` (driven
  2026-11-28 on `511ce25e50`) the row lives on the On Screen page
  (`chart-settings-page-screen-btn`), under the `Every chart` caption
  (`display-settings-group-app`) inside its Advanced fold
  `display-settings-fold-app`, shut by default and remembered per device
  (the old `display-settings-group-general` and
  `chart-settings-page-display-btn` are gone): `tooltips-setting-row`
  (`Tooltips`, `The small box that names a button when the pointer rests on
  it`) with an `on-off-toggle-btn` (`aria-checked` `true`). Desktop only.
  The app now draws its own tooltip in
  place of the browser's `title` box.
- **`ss-forex` (driven 2026-11-14; `40c9e7f45c`).** Fill `EURUSD`:
  `super-search-result-symbols:forex:EUR-btn` (`EURUSD Euro · Forex`) leads,
  then `symbols:open-search`. `XAU/USD` listed `symbols:forex:XAU-btn`
  (`XAUUSD Gold (one troy ounce) · Forex`). The EUR row charted `FX_OTC`
  `EUR/USD` (252 bars), and on `4h` the bars held through 65 s
  (`9089a0c6c6`).
- **`ss-long-code` (driven 2026-11-16 on `6bfc742bc8`; `b68e436042`).** Fill
  `AAPL261120C00360000`: the list read `No results found` over
  `super-search-result-symbols:open-search-btn` (`Open symbol search for
  "AAPL261120C00360000"` with `Tab`); before `b68e436042` a market text over
  12 characters was dropped. `queryShape.ts` now reads the shape
  (`symbolQueryShape`, `symbolLookupText`), and `No results found` waits while
  an OSI lookup is pending. The contract row (`symbols:contract:OPRA|…`, a
  title like `AAPL 20 Nov 2026 360 Call`) needs the `opra` flag. **A guest
  reads it on since `6b3e077975`** (`GUEST_DEFAULT_FLAGS`; `isOn('opra')`
  read `true` on 2026-11-24 on `8cd7ad448e`), yet that night
  `AAPL261218C00300000`, `AAPL261218C00250000` and `SPY261218C00600000`
  each listed only the `open-search-btn` row after 5 to 12 s, most likely
  because the OPRA plane is unrouted on this seat, as the stocks and CME
  planes are. The sample code above expired on 2026-11-20: use a live
  expiry and a strike the chain lists.
- **`ss-opra-data` (driven 2026-11-24 on `8cd7ad448e`, a guest JWT).** Fill
  `options`: the list leads with
  `super-search-result-featureCommands:opra-realtime-data-btn` (`OPRA
  real-time options data`, under `SHORTCUTS`), then the Trinity layout rows
  and the options wrun registry rows. The row shows wherever `opra` reads
  on, which now includes a guest (its aliases include `opra`, `options
  data` and `us options data`). Clicking it raised the sign-in card headed
  `Purchases` (`toggleOpraPurchaseFlow`; the flow itself is signed-in).
- **`set-highlights` (driven 2026-11-16 on `6bfc742bc8`; `8f44e9c9cc`).**
  Fill `highlights`: `super-search-result-settings:toggle:bar-highlights-btn`
  leads (`Highlights ON`); a click turned it to `Highlights OFF` and a second
  back on. The store field is the main pane's `axis.barHighlights`
  (`chartStore.setBarHighlights`); `window.tc[0].metadata[0]` does not carry
  it, so read the row. The On Screen page row (the Display page before
  `1607afdb85`; the settings search found it there on 2026-11-28) is
  `display-settings-row-barHighlights` after Momentum arrows (source). The
  same commit ends the VWAP line in a plate (`VWAP Session 64877.03` in
  every frame of the pass) with a `Label` switch in VWAP's Display group
  (source). Fill `clean look`: `settings:toggle:layout-look-clean-btn`
  (`Look: Clean OFF`, `d8a23b47d6`) is listed, and it acts only in a
  multi-chart layout, which a guest cannot open.
- **`plans-page` states the backtest reach (`9bb0a4f8f7`, `c81044a554`;
  driven 2026-11-26 on `1d1a3e1410`, a guest JWT).** The compare table's
  Build group carries `console-subscription-compare-backtestCandles`
  between Private scripts and Published layouts: `Strategy backtest` / `How
  far back one test goes on a 1m chart, for a strategy added from
  Indicators.` / `50,000 candles`. The Plus card's key features list
  `console-subscription-plus-point-backtestCandles` `50,000 candles per
  backtest` (since `09696bf8e3` it read `50,000 candles per strategy
  backtest`, and since `0fa8c09509` it reads `50,000 1m candles per
  Strategy Tester backtest`, the interval from
  `DEEP_RUN_OFFERED_INTERVALS_LABEL`; source, 2026-12-10 on `bf129a8550`). A guest's page has one paid column (Plus); the source gives
  Ultimate `100,000` and Free no line. A guest sees no `Custom intervals`
  row or card line: both follow `typed-interval-widths`, which reads off for
  a guest; a signed-in viewer sees the row on every plan since `7248dba544`
  (source). Since `9fd6809fe0` a checkout button shows a spinner with
  `aria-busy="true"` and, after 1 s, `Taking you to secure checkout`
  (`BusyLabel.vue`, `CheckoutWaitLine.vue`; the Plus sheet, the bag's Pay
  and the `/plus` confirm; source, signed-in). The Black Friday
  headline and prices are gone for everyone (`80d73b5819`; source,
  2026-12-27).
- **`plans-page` moved and rebuilt (`7e88ad6552`, `2bf8b7cd57`,
  `c16023b51a`; driven 2026-11-21 on `92f4a841ef`, a guest JWT).** `open
  /chart/plus?ref=vk` landed on `/chart/plans?ref=vk`: the old address
  redirects and keeps the query. The page reads `Elite charting` over
  `console-subscription-billing-{monthly,annual}-btn` (`Monthly`,
  `Yearly` with `Save 17%`, Yearly picked), one
  `console-subscription-plus-card` (`Plus`, `$29/mo` with `$35` struck,
  `$348 a year`, `console-subscription-cta-plus-btn` `Get Plus`, `10
  indicators on every chart`, a `KEY FEATURES` list and
  `console-subscription-plus-point-<key>` rows), a top bar
  `console-subscription-toolbar` holding
  `console-subscription-start-free-btn` (`Start with Free`),
  `console-subscription-compare` (`Compare features`, the views
  `-compare-view-differences` and `-view-all`, the note `18 features.`,
  group heads `-compare-group-<key>` and rows such as
  `-compare-watchlistSymbols` reading `500` for Plus),
  `console-subscription-exchange-data` (`Live exchange data`, `Add-ons,
  billed on their own. They work with any plan. Crypto is live on every
  plan.`) with `console-subscription-cme-addon-card` (`$7/mo`, `Without
  it: 10 min delayed`, tiers `-cme-addon-tier-{l1,depth}`,
  `-cme-addon-cta-btn` `Add live data`; `Add` on 2026-11-24) and
  `console-subscription-stocks-addon-card` (`-stocks-addon-cta-btn`
  `Add`), the bag `market-data-bag-bar` (`market-data-bag-count` `0
  add-ons`, `-sum` `$0/mo`, `market-data-bag-continue` `Continue`), `Have
  a code?`, and `console-subscription-faq` (`Questions`) with five
  `console-subscription-faq-q-<n>-btn` rows: `What happens when I
  upgrade?`, `What happens to my charts if I downgrade?`, `Can I switch
  between monthly and yearly?`, `Which markets can AI agents read?` and
  `Are yearly payments refundable?` (now `Can I cancel anytime?`, whose
  answer says payments already made are not refunded; `cdd07c997f`, source,
  2026-12-27). A guest's press on
  `console-subscription-stocks-addon-cta-btn` raised the sign-in card
  headed `Purchases` (`guestLoginFeatureId` `billing`) and the bag stayed
  at `0 add-ons`. The words `Max` and `Ultimate` appeared nowhere on a
  guest's page and no `black-friday-*` or sale node was present. **On
  2026-11-25 (`ec531568de`, a guest JWT) the page read `Elite charting` and
  `Yearly` `Save 17%` with `$29/mo` over a struck `$35`, and no sale.** The
  sale code is deleted since (`80d73b5819`). Gone
  from the 2026-11-19 page: `console-subscription-free-bar`,
  `console-subscription-faq-live-link`, the eleven-question list and its
  broker answer (`q-10`). Super Search's `plans` leads with
  `featureCommands:plus-page` (`See OpenMarket plans`; `ultimate` finds it
  too) and `Enter` opened `/chart/plans` in a new browser tab: close it
  with `browser tab close t2` and return with `browser tab t1`. Not
  driven: a Max card and a Max holder's look (`ad5a38e0d5`), the bag's
  sheet and checkout (`market-data-bag-sheet`, signed-in), and
  the moved member's flipping card (`2a9b9d4e9c`).
  **Re-driven 2026-11-24 on `8cd7ad448e` (a guest JWT).** The section
  `console-subscription-exchange-data` (`Live exchange data`, the same
  subtitle) now comes BEFORE `console-subscription-compare` in the page
  (`bf28d48d70`), and it holds three cards: CME futures (`$7/mo`, `Top of
  book` and `Full depth`, button `Add`), US stocks and, new for a guest,
  US options (`console-subscription-opra-addon-card`, `Live trades and
  quotes on every listed US option.`, `$4.95/mo`, `Without it: 15 min
  delayed`, `console-subscription-opra-addon-cta-btn` `Add`). The US
  stocks card gained a `Billing` switch,
  `console-subscription-stocks-addon-cycle-1m` and `-cycle-1y`
  (`aria-checked`); `Yearly` kept `console-subscription-stocks-addon-price`
  at `$19/mo` and showed `-stocks-addon-billed` `Billed $228 a year.` (no
  `-offer` line without a server sale). A guest's press on
  `console-subscription-opra-addon-cta-btn` raised `Purchases` and the bag
  stayed at `0 add-ons`. The Plus card, the billing pills, the five
  questions and the absence of `Max`, `Ultimate` and `black-friday` nodes
  were unchanged. Source only: with a plan in the cart the bar adds
  `market-data-bag-bar-plan` and the sheet is titled `Cart`
  (`72628180ca`); payment comes first and the exchange forms follow the
  paid return (`784eeb5207`); Get Plus and Get Max ask about live data
  (`PlanAddonAskDialog.vue`, `9380ec3b8c`); and a buy link signs the
  visitor in first and keeps the link through the reload (`f1905618f7`).
- **`plans-page` as driven before the move (2026-11-16 on `6bfc742bc8`; re-driven 2026-11-19 on
  `413f86e5af`: `console-subscription-faq-q-10-btn` `My broker is connected.
  What goes live?` expanded to its plain last sentence, `The heatmap, the DOM,
  TPO and alerts stay 10 minutes delayed.` Since `37d2147e5e` that sentence
  becomes the depth wording (`The DOM and the heatmap's newest columns are
  live when your broker account has market depth; …`) where a connected
  session may write the book (`isNinjaTraderDepthOn()` or
  `isFuturesByofKindOn('book')`), which a guest never reads (source).
  Re-driven 2026-11-18 on
  `cff04f9a01`: the Plus card with `50 indicator alerts` and `200 price
  alerts`, still no Ultimate card; an Ultimate card lists 1,000 price and 250
  indicator alerts since `5bdb3ba1fc`, source).** Open
  `/chart/plus` as a guest: `console-subscription-billing-{monthly,annual}-btn`,
  `console-subscription-plus-card` (`Plus`, `$29/mo` annual, `$348 a year`,
  `console-subscription-cta-plus-btn` `Get Plus`), the indicator row and
  points, `console-subscription-free-bar` with
  `console-subscription-start-free-btn`, `console-subscription-compare`, the
  live-data add-ons, `Have a code?`, and since `6231da90e9` a `Questions?`
  block of eleven `console-subscription-faq-q-<n>-btn` rows and
  `console-subscription-faq-live-link`. `console-subscription-faq-q-0-btn`
  opened `What data is included on the Free plan?` (`Every market and every
  chart type. Crypto is live. CME futures are free on a 10 minute delay and US
  stocks on a 15 minute delay …`, `See what is live, by market`). The page
  fades in behind a loader, so wait about 10 s before shooting. No Ultimate
  card and no `console-subscription-sale-strip` showed: the plan list and the
  sale come from the backend (`b4a028d14d`, `427c082876`), and the Ultimate
  offer at a plan limit is signed-in only.
- **`guest-refusal` (driven 2026-11-14; `c93de362ff`).** Raise the wall
  (`global-nav-screenshot-btn`), click `login-signup-use-password-btn`, fill
  `.login-signup-overlay input[type=text]` with a made-up address and
  `input[type=password]` with 8 to 60 characters, then
  `login-signup-submit-btn`. Proof: `login-signup-failure` read `Could not
  sign in with that email and password. Try again.`, and the console logged
  `[auth] signIn refused` with `ZKP_USER_NOT_FOUND`. An unknown address and a
  wrong password read the same line on purpose. Never submit `Email me a
  code` (it sends a real code). **The length rule is 8 to 60 since
  `058bc8ccc3` (driven 2026-11-29 on `ae816e402e`, a no-session lane).**
  Press `Enter` after each fill: 7 characters read `Minimum password length
  is 8 characters` and 61 read `Maximum password length is 60 characters`
  in `login-signup-field-message`, both with `Log In` disabled; 60
  characters cleared the line and enabled `Log In`, so the same `Enter`
  submitted and read the failure line above. The message fills only after
  an `Enter` that did nothing and clears on the next edit. On a no-session
  lane the camera raises `Verify your email to unlock Share Your Chart`
  (`Share your chart` since the sentence-case round, source)
  instead of this card; open the card with `eval
  "<pinia>.get('dialog').openAuthenticationDialog()"`.
- **Release Notes for a guest (driven 2026-11-14).** The `4.55.0` `Trade with
  Tradovate.` release (`1a7075d760`; text only since `72e93371a2`) is for the
  `ninjatrader` audience (`futures-trading` and `futures-ninjatrader` on), so
  a guest's list still starts at `release-notes-version-4.53.0-btn` (`4.53.0
  Latest Spotlight The US tape.`) with no `4.55.0` row.

- **`ss-social` Notifications (re-driven 2026-12-02 on `2c7f921bfc`, a
  no-session lane, the same override).** `board settings` in Super Search,
  `super-search-result-social:settings-btn`, then
  `social-settings-nav-notifications`: the page read `From` (`Mixed`),
  `Push notifications` and the four groups (Conversations `3 of 4 on`,
  Reactions `2 of 3 on`, People `Off`, From OpenMarket `2 of 4 on`) and
  `Reset to defaults`; `document.body.innerText` held no `Trading focus`
  and the page no separate replies switch. The feed digest card and the
  focus capsule went with it (source). Remove `kiyo.flag-overrides` after.
- **Palette rows (driven 2026-12-02 on `2c7f921bfc`).** `svp levels only`
  lists `super-search-result-featureCommands:svp-mode-levels-only-btn`
  only while a Session VP is mounted. `attached exits` listed nothing for
  a guest: `trade:futures-exits-follow` (`Attached exits follow the
  position`, opening the Hub Preferences row
  `trading-hub-preferences-futures-exits-follow-row`) sits behind
  `isFuturesTradingOn()`, a signed-in kill switch.

## Gotchas

- **The Chart settings search shows a row inside a closed `Advanced` fold
  as a blank gap (product gap, driven 2026-11-28 on `511ce25e50`; still
  there 2026-11-30 on `51a3af0e08`).** Fill
  `tooltips` in `settings-search-input`: the `On Screen` caption shows and
  `tooltips-setting-row` is in the DOM with its text, but the frame is
  empty under the caption, because its fold's `.saf__rows` computes
  `visibility: hidden`. The fold's scoped rule `.saf:not(.saf--open)
  .saf__rows[data-v-…]` outranks `[data-settings-searching]
  .saf__rows[data-v-…]` (`src/components/common/SettingsAdvancedFold.vue`).
  A row outside a fold (`scale mode`) shows, and a fold the user opened
  shows. Do not read a match off `offsetParent` or a DOM count; read the
  computed `visibility` and open the PNG.
- **The first settings nav click right after the dialog opens can be undone
  (driven 2026-11-20 on `7c937b0a1f`).** `press Meta+Slash`, a 1 s wait and
  a click on `settings-pages-nav-language-btn` (or `-notes-`) left
  `.nav-item.active` on `shortcuts`, four times in four. A later click on
  the same item took (`notes` then listed 84 versions), and so did every
  click after it. Click, read `.nav-item.active`, and click again when it
  has not moved. Seen on a no-session dev lane only; the cause was not
  traced, and whether a built app does the same was not checked.
  **Not reproduced with a guest JWT (driven 2026-11-21 on `92f4a841ef`):**
  `press Meta+/`, a 1.2 to 1.5 s wait and one click on
  `settings-pages-nav-language-btn` moved the active nav item and showed
  the Preferences page (`APPEARANCE`, `Dark`, `Gray`, `Light` …), five
  times in five. Read the page under the nav, not
  `settings-pages-body`'s first line: the body's text starts with the nav
  list itself.
- **The settings nav in groups (driven 2026-12-06 on `f3e42e8cc2`, a
  no-session lane).** `ACCOUNT`: `settings-pages-nav-my-info-btn`
  (`Account settings`), `-subscriptions-btn` (`Billing`), `-connections-btn`
  (`Connections`), `-api-btn` (`API`), `-referral-btn` (`Referrals`);
  `APP`: `-appearance-btn` (`Appearance`), `-language-btn` (`Language`),
  `-shortcuts-btn` (`Keyboard shortcuts`), `-performance-btn`
  (`Performance`); `HELP`: `-support-btn` (`Reach out`), `-notes-btn`
  (`Release notes`); `Sign out` at the foot. `Appearance` (headings `Mode`,
  `Chart colors`) holds `appearance-mode-{dark,gray,light,cream}` and the
  `preferences-theme-<name>` tiles; `Language` holds the 13
  `language-option-*` rows alone. One click moved the active item each
  time. Release notes still led with `release-notes-version-4.62.0-btn`,
  under `NOVEMBER 2026`.
- **`set-layout-tab-keys` (source `defcf26546`; key driven 2026-12-06).** A
  guest has one layout tab (`workspace-tab-guest-workspace`), so nothing
  switches; a `keydown` of `Meta+1` dispatched on `window` came back
  `defaultPrevented: true`, as the strip claims every such key. The
  commit's two shortcut rows (`Go to layout tab 1 to 8`, `Go to the last
  layout tab`) are not on the Keyboard shortcuts page: its search for
  `layout tab` read `No shortcuts found for "layout tab"`, because the page
  lists only keymap commands and these sit outside the keymap
  (`src/pages/settings/KeyboardShortcuts.vue`). That is a product gap. A
  switch between two tabs needs a signed-in session.
- **A no-session lane shows the signed-in settings nav (driven 2026-11-20).**
  `settings-pages-nav-{my-info,subscriptions,connections,api,referral,support,shortcuts,performance,language,notes}-btn`
  with `Sign Out` at the foot, where a guest gets four items.
- **With no session the wall is the email card (driven 2026-11-17 on
  `60b7e6b190`).** `handleGuestAccess` (`src/composables/useGuestAccess.ts`)
  raises the sign-in wall only for a guest; an account that is not a guest
  and not verified gets `promptEmailVerification` instead. A lane whose
  backend is unreachable has no token at all, `jwt.isGuest` reads `false`,
  and every walled door then shows `Verify your email to unlock <feature>`
  with `We'll send a 6 digit code to .` (no address) and `Send me a code`,
  while `dialogStore.guestLoginFeatureId` stays `null`. Do not count that card
  as the guest wall; restore the backend (see the chart boot guide's Gotchas)
  and re-drive.
- **A fresh headless device gets Lite charts by itself, with a staying notice
  (driven 2026-11-09 on `32dd0c6354`).** The software GL lane counts as a weak
  class: about 12 s into a boot with no stored decision the preset turned on and a
  `.q-notification` read `Lite charts is on. Smoother panning on this computer,
  same charts. Keep Turn off` with no timeout. Since `3f5157eca1` it is a
  timed `toast-banner` at the top right with `Turn off` only (source; see
  `set-lite`). It stays over the bottom of the
  frame until you act, so include it in the overlay check, and record the state
  in any drag or performance read. **It waits for its words (`bf17ae49cd`;
  driven 2026-11-10 on `c2c02b7b42`).** The 2026-11-09 cold boot read raw keys
  (`perfHints.liteCharts.autoOnLine`, `autoOnSub`, `keep`); boot toasts now
  wait, capped, for their locale bundle. The 2026-11-10 cold boot read the
  words, and a page-text match on `perfHints.` found nothing. A raw key there
  is now a regression. When the notice fires: at mount for a 2-core or a
  4-core 8 GB device, otherwise after the probe settles (5 s plus an idle
  slot) once the GPU reads as software (source, `lite-hint.ts`).

- **NinjaTrader has a Super Search row and Connections aliases a guest never
  sees (`3dd3e5d0c3`; source, absence driven 2026-11-07).** The provider
  `ninjatrader.ts` lists one command, `Link NinjaTrader`
  (`tradingHub.unlinked.link`, subtitle `Trade ES, NQ and the other CME
  contracts from their charts…`, aliases such as `connect ninjatrader`,
  `tradovate`, `futures broker`), which opens the trading hub on its broker
  page. It is listed only when `isTradingHubDesktop()`,
  `isFuturesTradingFlagOn()` and `isNinjaTraderOn()` all hold
  (`futures-ninjatrader`, web only). `settings.ts` sends a word of three or
  more letters that starts `ninjatrader` or `tradovate` to the Connections
  page at `data-setting="futures-ninjatrader"`, and `rithmic`, `futures` or
  `broker` to `futures`, while those cards stand. A guest reads both flags
  off: `ninjatrader` lists only the symbols fallback, and the guest settings
  nav has no Connections page. The row's testid is presumably
  `super-search-result-ninjatrader:link-btn` (not seen live).
- **`guestLoginFeatureId` is not cleared when the wall closes.** It keeps the
  last id after `Escape`, so read `isAuthenticationDialogOpen` first. A stale id
  beside `auth:false` means nothing was walled.
- **The wall has no close button; `Escape` clears it.** It shares the
  `.dialog-style.dialog-overlay` shell with the signup modal, and
  `guest-signup-modal-close-btn` is absent on it.
- **The Settings dialog is a `.q-dialog`.** It stays open under a second
  `Escape` from some states, and it covers other controls. Close it with
  `settings-pages-close-btn` and re-count the overlays.
- **`Meta+/` goes to CodeMirror while the editor drawer has focus.** The first
  press on 2026-10-27 did nothing for that reason.
- **Light mode is open to guests.** An older inventory note said it raises
  `LIGHT_MODE`. Driven, dark and light toggled freely. Gray and Cream are listed
  for every desktop guest and their pick raises `light-mode` (driven
  2026-11-01), so a frame after a Gray pick is a frame of the wall.
- **`SPY / GLD` charts the ETFs again (driven 2026-11-03 on `215896e614`).**
  The row `super-search-result-formula:SPY/GLD-btn` switched the chart to
  `NYSE SPY / GLD` (title `2.07938 ▼ SPY / USD / GLD / USD`, 252 bars), as on
  2026-10-29. The switch took about 15 s behind a `Connecting` chip, so poll
  the title rather than reading it at once. Which commit in
  `a4488341f6..215896e614` restored it was not traced; the formula legs are
  picked in `pairTypedFormulaAssets` and `nativeFormulaVenues`
  (`src/utility/symbol-selection/typed-formula.util.ts`). The gap recorded
  below is closed on this tree.
- **History: `SPY / GLD` left the ETFs on two trees (driven 2026-11-01 on
  `120d5d5d32`, again 2026-11-02 on `a4488341f6`).** On 2026-11-02 the
  formula row `formula:SPY/GLD` (`Plot SPY ÷ GLD · Formula · Ratio`) charted
  `BINANCE.F · NYSE SPYUSDT / GLD/USD` with the title `SPYUSDT / GLD / USD`
  (464 bars): `GLD` is back on NYSE, but `SPY` resolves to a BINANCE.F
  `SPYUSDT` perp. On 2026-11-01 it resolved to Solana tokenized stocks
  (`SOLANA SPYx/USDC:4pCZ…` over `GLDx/USDC`, 440 bars), and on 2026-10-29 to
  `SPY / USD / GLD / USD` (252 bars). `9ffb5345bf` and `eb1f3b83be` (tokenized
  pools kept out of a plain search) moved it off Solana; `528a31b434` (search
  ranking) was the suspect for `SPY` leaving the ETF. It was a product gap,
  closed by 2026-11-03; `footer-undo-btn` (`Undo Change symbol`) puts the
  previous chart back. The 2026-11-01 frame also showed `Connection lost.
  Reconnecting…` from that chart on, which turned out to be the gateway outage
  below, not the formula.
- **`auth-return`: the sign-in return flags are spent on arrival (source,
  `0a0d1b8313`, `dd6c6f4161`; driven 2026-11-03).** The Chart route runs
  `signInReturnGuard` (`src/router/guards/sign-in-return.guard.ts`) before
  `chartBeforeEnter`, which no longer reads them. Open
  `/chart/?oauth=true`: 3 s later `location.search` was `''`, the page had
  one navigation entry (no reload loop) and the chart drew 488 bars. Open
  `/chart/?twofa=true` as a guest: the address was clean and
  `dialogStore.isOAuthTwoFADialogOpen` read `true`, with the dialog `Verify
  Code / Enter the 6-digit verification code from your authenticator app` on
  top. Press `Escape` to clear it. Completing either flow needs a real
  sign-in. Re-driven 2026-11-04 on `8436920004`: the same clean address and
  one navigation entry, and the dialog is now a shell around the card's 2FA
  panel, one code field instead of six boxes: `twofa-verify-close-btn`,
  `twofa-verify-code-input`, `twofa-verify-back-btn`,
  `twofa-verify-submit-btn` (`Verify & Continue`) and
  `twofa-verify-recovery-link-btn` (`Use a recovery code instead`).
- **The wall is one sign-in card, a sheet (`4b8f78a775`, driven
  2026-11-04).** Its visible title is still the feature's name (the
  Watchlist seat's wall is headed `Watchlist`, the camera's `Share Your
  Chart`, Replay's `Chart Actions`), then `Sign in or create an account / One
  email. We send you a code, no password.`, `Email me a code`, `Sign in with a
  password instead`, and an `Or continue with` row of pills: `Passkey`,
  `Google`, `X`. The overlay is `.dialog-style.dialog-overlay` with
  `dialog-style--sheet backdrop-dim login-signup-overlay`; the page behind it
  no longer scales or blurs (`d9636e8a6b`). A testid listing now starts with
  `login-signup-welcome-spoken` and `auth-mascot`, then
  `login-signup-field-message`, `-submit-btn`, `-use-password-btn`,
  `-passkey-btn`, `-google-btn`, `-twitter-btn` and `-tos-link`; the hidden
  `Back to log in / Forgot your password?` pane that used to sit first is gone.
  `login-signup-use-password-btn` swaps in the password pane (`Email`,
  `Password`, `Forgot Password`, `Log In`; `Forgot password` since the
  sentence-case round, source) with `-forgot-password-btn` and
  `-use-code-btn`. `Escape` clears it (`isAuthenticationDialogOpen` false), but
  the card leaves through an animation: while the tab is hidden the overlay
  stays in the DOM as `dialog-style--leaving` (pointer events off), and the
  overlay union reads `1` until the tab is visible again.
  **`Email me a code` waits for Cloudflare's checkbox (`37afa417b0`, driven
  2026-11-05 for clean traffic).** The card now lists
  `login-signup-turnstile` after `auth-mascot`, and a hidden
  `cf-turnstile-response` input. With an empty email the submit is disabled;
  after filling an email on the lane the token was present (21 characters), no
  checkbox drew (`login-signup-turnstile` 0 px high, no `is-challenging`) and
  `Email me a code` was enabled. When Cloudflare does show its checkbox the
  button stays disabled and the field message reads `Complete the security
  check above to continue.` until it is ticked (source; the code panel's
  `login-signup-code-turnstile` says `Complete the check above to continue.`),
  and a submit waits up to 5 s for the token. Never submit: that sends a real
  code. **A failed check retries, and a refused code goes back to the address
  (`abcb149af8`, `1b5ad78f88`, `4fe6fb323e`; source).** Cloudflare retries a
  failed challenge itself (every 2 s), the 5 s wait is unchanged (it went to
  10 s and back), and a first send with no token still goes out. When the
  server refuses a code for its bot check, the code panel toasts `We couldn't
  confirm you're human. Complete the check on the sign-in screen and request a
  new code.` and returns to the address step, not to `invalid code`. Not
  driven: it needs a real code. The sign-in form also fades out before the card shrinks to the welcome
  (`2ab15d9784`, source).
- **A gateway outage reads as `Reconnecting…` in `connection-status-chip`
  (seen 2026-11-01; on desktop since `b2623958e8` the yellow
  `connection-strip` says it instead, `Still reconnecting` with a Reload
  button after 30 s, driven 2026-11-05; see
  [chart boot](./chart-boot-and-data-plane.md)).** From about 21:55 UTC the tailnet-only name
  `tsdb-gateway.int.ore.kiyotaka.ai` stopped resolving on the mini (public DNS
  answers NXDOMAIN; only `100.100.100.100` knows it), the console filled with
  `v2 Streaming socket error` and `v2 Orderbook socket error`, OI and funding
  read `—`, Tape and Orderbook stayed empty, and `doctor`'s `v2 gateway` line
  flipped to `UNREACHABLE`. A reload still drew 440 candles from the OHLCV
  cache (`main-cache-painted-marked` in the ring). Read `doctor` and the chip
  before calling an empty live panel a regression.
- **`ss-cursor` (driven 2026-11-12, `a44bdd903d`).** The active row carries
  `.ss-row--active`; read it with
  `document.querySelector('.ss-row--active').closest('[data-testid]')`. With
  no pointer move, `are` and then `area` each left the first row active
  (`area` led with `chartStyle:area`), so Enter runs what is shown first. The
  Ask card's Edit selects all the words (source). Words typed apart read as
  one name (`compounds.ts`): `heat map` listed the Order Book and Options
  heatmaps, and `full screen` and `fullscreen` both listed only
  `commands:toggleExpandChart` (`Toggle chart fullscreen`). `go to date`
  lists `commands:history-btn` (`Go to date ⌥ G`). `move chart` lists nothing
  on one chart; the four `Move chart left/right/up/down` rows need a layout
  of two or more, which a guest cannot open (source, `6d36f36a68`).
- **`ss-typed-interval` (driven 2026-11-12, `3a64fcc3af`).** Click the chart,
  `press Comma`, then `keyboard type "15"`: the palette opened with `Select
  15m interval` first and active, and Enter set `activeInterval` to `15m`.
  `7` listed `customIntervals:typed-interval-unavailable-btn` (`Not available
  on this chart`) first; `7q` is not read as an interval and listed only
  `Open symbol search for "7q"`. The `typeInterval` command has no palette
  row of its own.
  **Digits are doors too (`30e7cf86f1`; driven 2026-11-21 on
  `92f4a841ef`).** With the page holding the keys, `press 5` opened the
  palette with `5` typed and `commands:select5mInterval` first (then an
  indicator, `featureCommands:layout-preset-big-topleft-5` and
  `customIntervals:interval-5s`); `Enter` set `5m`. `press 1`, `press 5`,
  `Enter` set `15m`. See the ticker guide's `tb-digit-keys`.
- **`ss-rows` on 2026-11-21 (`92f4a841ef`, a guest JWT).** `trade panel`
  listed `commands:toggleTradePanel` (`Trade panel`, `⌥ ⇧ T`,
  `ef98d427d4`) and `panels:Tape`. `plans` led with
  `featureCommands:plus-page` (`See OpenMarket plans`). `ctrader` listed
  no `Link cTrader` row (an indicator and two registry rows matched the
  letters) and `spotware` only `Open symbol search`: the door needs the
  flag `fx-ctrader`, which read `false` for the guest (`249761fa12`).
  `black friday` and `one click` listed nothing, and `ninjatrader` only
  `Open symbol search`. `release notes` listed `settings:tab:notes`.
- **Super Search mounts lazily.** `isSuperSearchOpen` goes true before the
  overlay is in the DOM, so poll for `super-search-overlay`.
- **Provider changes in `120d5d5d32..a4488341f6` (source, read on
  `a4488341f6`; the guest-visible ones driven 2026-11-02).** `panels.ts`
  gives the Tape row the aliases `liquidations`, `trades and liquidations`,
  `trade & liquidations` and the former name (`superSearch.panels.tapeFormerName`,
  `Trade & Liquidations`), and `TradeAndLiquidations` left `WIDGET_PANELS`
  (driven: `liquidations` lists `panels:Tape`). `tape.ts` adds the toggle row
  `tape-toggle:sound` (`Tape sounds`, `ba8e2cc280`; driven, listed `OFF`).
  `memecoins.ts` answers only a pasted Solana mint (`pastedSolanaAddress`;
  `9ffb5345bf`, `eb1f3b83be`, `89adcfc7d5`), so a word such as `pepe` lists
  no memecoin row (driven), and `symbols.ts` keeps `isBlkExchange` tokenized
  pools out of the exact-ticker row. `academy.ts` adds `academy:open-clips`
  (`clips`, `reels`, `videos`) behind `isChartClipsOn()` (`om-social-network`
  and `chart-clips` since `0654a60cb7`; `om-board` before), so a guest sees no clips row (driven: `clips` lists
  nothing). `settings.ts` holds the four `Ask before sending` rows,
  `trade:confirm-order` (`New orders`), `trade:confirm-change` (`Changes`),
  `trade:confirm-cancel` (`Cancels`) and `trade:confirm-position` (`Flatten,
  Reverse and Cancel all`), one set for every account since `72b80f37c7`
  (they replaced the `trade:futures-*-confirm` rows), behind the signed-in
  trading gate on desktop and phone. `quickTrade.ts` adds `quick-trade-pill`
  (`Quick trade pill`), listed only while a mounted pill has published its
  pane. A guest gets neither (driven 2026-11-14: `ask before sending` and
  `quick trade` list nothing).
  `featureCommands.ts` dropped its `trade-history` and `open-trades` rows for
  a `show-on-chart` row and `show-on-chart:<family>` toggles, listed only while
  the trader's own account draws on a pane (`useOwnChartPanes().listed`), so
  a guest gets none (source). `tools.ts` makes the `magnet`
  toggle restore its last strength and adds `drawing-constrain` (`Align 45°`)
  on phones only. `indicators.ts` gains `chartLifts` for Big Trades on a stock
  Live price chart. Ask's do lane is now picked by Jev from the feature
  registry (`src/ask/pick/*`; `src/ask/decide/route.ts` and `parts.ts` are
  deleted, `8826196f40`) and `runUndo` undoes every record of a run; nothing a
  guest sees changed (`askLaneOn` still needs a signed-in session).
  `src/store/feature-flags.ts` only memoises its map (`flagsSnapshot`);
  `GUEST_DEFAULT_FLAGS` was `{}` then; since `726acfee48` and `b5d0fe6b0f`
  it is `{gateway-v3: false}` (a guest never rides the v3 wire).
- **The appearance modes carry testids (driven 2026-11-02).** The Preferences
  page's modes are `appearance-mode-{dark,gray,light,cream}` beside the 13
  `language-option-*` rows and the 8 `preferences-theme-*` tiles. The Release
  Notes nav is `settings-pages-nav-notes-btn` (a `-release-notes-` guess
  finds nothing).

**Palette rows and the chart menu, driven 2026-12-23 on `be62323078` (no session).**
Typing found `screener:market:coins`, `screener:heatmap:coins` and
`screener:chart:coins` (`Chart: <market>`, `72172c934b`; Screener rows
need `screener-all-markets`), `dateRanges:dateRange:<id>`,
`pmSignal:door` and `panels:VolumeStats`; no `black-friday` row is left. A
right click on the plot listed the price card, copy price, add alert,
paste, add to watchlist, reset view, grid, settings, report a problem and
remove indicators. Send it as `pointerdown` and `contextmenu` events on the
canvas: a raw `mouse down right` opened the axis menus but not this one.
`chart-ctx-add-alert-on` (an alert on an indicator) was absent with only
VWAP on the chart.
