# Script editor and kScript

The script editor is a drawer docked alongside the terminal, never a dockview
tab, where a user writes a TypeScript Indicator, runs it in the browser or the
cloud lane, and sees the result mount as an overlay through the frontend
adapter. **kScript is retired on this tree:** since `722911b50f` (2026-10-31)
the browser kScript engine and the kScript authoring lane are deleted, and
since `4f7be7723c` (2026-11-01) **a kScript document opens nowhere**: every
door refuses it with a warning toast (asked for 3 s, shown about 5 s since
`eac2e5f2fb`, see Gotchas), the read-only viewer and its frozen bar are
deleted too (source, read on `a4488341f6`). Source re-read
2026-12-29 on `93419404a9`, not driven: the New indicator screen offers to
connect an AI (`ks-connect-ai-row`), and the Strategy Tester's trades read as
dates (`ks-tester-trade-dates`). Source re-read
2026-12-28 on `51adabb614`, not driven: an AI agent can write and backtest a strategy
(`ks-agent-draft`). Source re-read 2026-12-27 on
`9ba696da18`, not driven: an unpublished script shows in the alert menus with
the reason it cannot take one (`ks-draft-alert-row`), and the broker pause
offer left with cTrader. Re-driven 2026-12-18 against
`e807755591` (`origin/main`, 72 commits past `a3d2fa60f4`), lane `18140`,
a no-session lane through Aside's REPL: the ticker's
`tb-editor-toggle-btn` raised `Verify your email to unlock Indicator
editor` (`We'll send a 6 digit code to .`), and `Escape` cleared it; the
read-only drawer through Super Search was not opened tonight. Source, not
driven: Convert from Pine counts left-out Pine features for analytics
only, and the ready line and report panel still count rows
(`713acd6197`); a script colour setting declared with `theme` follows the
chart's own colours until it is picked (`ddf7f4e7e3`). Before that,
re-driven 2026-12-03 against
`9bee4fa4a1` (`origin/main`, 53 commits past `2c7f921bfc`), lane `18123`, a
no-session lane: `super-search-result-panels:Editor-btn` opened the drawer
read-only again (`kscript-run-btn`, no `kscript-save-btn`), and the Convert
from Pine dialog, mounted through its store, showed the new note for a
paste over 200 settings (see `ks-pine-large-note`). Before that, re-driven
2026-11-27 against
`a79bf68710` (`origin/main`, 78 commits past `1d1a3e1410`), lane `18109`, a
no-session lane: `editor` in Super Search listed
`super-search-result-panels:Editor-btn` (`Script Editor`), whose click
opened the drawer with no wall (`kscript-run-btn`, no `kscript-save-btn`),
and `tb-editor-toggle-btn` raised `Verify your email to unlock Indicator
Editor` (again on 2026-11-29 on `ae816e402e`, lane `18111`). Source, not
driven on 2026-11-29: the footer counts a running Pine conversion's fix
attempts out of 6, `Fixing, attempt {attempt} of 6`
(`footer-pine-convert-btn`, `eed00d4473`; walled by `KATA`); the Publish
dialog shows `indicator-publish-top-plan-note` (`Needs {n} slots: only Max
charts can run it. Max charts have {limit}.`) when a script charges more
slots than Plus allows, and an Indicator may now charge up to its own
plan's per-chart slots, up to the Max limit (`ae816e402e`; Publish needs an
account); a source read that still answers is no longer cut at 45 s and a
failed rebuild is retried (`acabcc2eac`), with no handle to drive. Source,
not driven on 2026-11-30 (`51a3af0e08`; the editor's write paths need an
account): kit `0.125.0` (`54af54be91`) adds seven `WRUN_DECL_*`
wrong-number warnings to the console's Problems tab and the code (they
never block Run or Publish; `// om-allow update-in-branch: <reason>` and
`// om-allow update-shared: <reason>` silence two), a `Profile run` button
in the console's Resources tab (`kscript-profile-run`, disabled with no
tab, browser scripts only) with the desktop palette command `Profile this
script` (`featureCommands:profile-script`), and `log.info`, `log.warning`
and `log.error` lines in the console; kit `0.127.0` (`9d8d66742e`) lets an
Indicator declare up to 1,024 settings (was 128), with an error past it.
Source, 2026-12-01 on `336a641123`: kit `0.127.1` (`a4365b6c3f`) raises
the publish cap to 128 inputs (was 32). The browser build never counts
inputs: the registry applies the cap at publish, a file declaring 128
builds with every input on its sheet, and an alert still reads at most
32 inputs.
Source, walled (`KATA`): a Pine conversion that hears nothing for
15 minutes ends with `The conversion stopped responding` and Try again
(`319ce4e7a0`). Before that, re-driven 2026-11-26 against
`1d1a3e1410` (`origin/main`, 76 commits past `ec531568de`), lane `18108`, a
guest JWT: `tb-editor-toggle-btn` raised the `Indicator Editor` wall again.
Before that, re-driven 2026-11-25 against
`ec531568de` (`origin/main`, 142 commits past `8cd7ad448e`), lane `18107`, a
guest JWT: `tb-editor-toggle-btn` raised the `Indicator Editor` wall
(`guestLoginFeatureId` `script-editor`); the read-only drawer was not
re-opened. Before that, re-driven 2026-11-24 against
`8cd7ad448e` (`origin/main`, 269 commits past `92f4a841ef`), lane `18106`, a
guest JWT: the Panels menu's `tb-panels-row-editor` raised the `Indicator
Editor` wall; the read-only drawer through Super Search was not re-opened.
Source only: a wrun run failure now names its kind and its interval chips
(`3802ae7428`), and a wrun run on an RTH chart reads the extended session per
input (`1e8d45d3f7`). Re-driven 2026-11-21 against
`92f4a841ef` (`origin/main`, 103 commits past `7c937b0a1f`), lane `18104`, a guest JWT with the backend answering:
`tb-editor-toggle-btn` raised the `Indicator Editor` wall
(`guestLoginFeatureId` `script-editor`); the read-only drawer was not
opened. Since `e17d9f325a` the strategy tester offers a server test over
the plan's most recent candles on a `1m` chart
(`strategy-deep-run-bar`; up to 50,000 candles on Plus and 100,000 on
Max, a lock and an upgrade prompt on Free, off unless the script socket
lists `wrun-deep-run`, never on a governed venue), and since `93bebabc94`
a script's US market clock is read off the market kind table (source,
not driven: the tester is behind the wall). Before that, re-driven 2026-11-20 against
`7c937b0a1f` (`origin/main`, 82 commits past `413f86e5af`, lane `18104`, a no-session lane with the backend unreachable): `tb-editor-toggle-btn` raised
`Verify your email to unlock Indicator Editor` with an empty address (the
no-session form of the wall) and `.cm-editor` stayed `0`; the read-only
drawer was not opened. Since `e72a775508` a script plot of a near-neutral
colour is lifted to grey, not pure red, and since `c9aa8fde68` and
`77575cedb5` an indicator's coarser Timeframe draws on stock, forex and
index charts and a `1W` Timeframe reads weekly candles (source, not driven:
no catalog, and those planes are unrouted here). Before that, re-driven 2026-11-19 against
`413f86e5af` (`origin/main`, 184 commits past `cff04f9a01`, lane `18103`, a
guest JWT): `tb-editor-toggle-btn` raised the `Indicator Editor` wall
(`guestLoginFeatureId` `script-editor`). Before that, re-driven 2026-11-18 against
`cff04f9a01` (`origin/main`, 79 commits past `60b7e6b190`, lane `18103`, a guest JWT):
`tb-editor-toggle-btn` raised the `Indicator Editor` wall
(`script-editor`), cleared by `Escape`. Before that, re-driven 2026-11-17
against `60b7e6b190` (`origin/main`, 60 commits past `6bfc742bc8`, lane `18103`, a no-session lane on the internal gateway: the backend was unreachable, so there was no guest token; see the README's Baseline preconditions): the Panels menu's
`tb-panels-row-editor` raised `Verify your email to unlock Indicator Editor`
(an empty address), not the `Indicator Editor` wall, so the wall was not
proved that night. Before that, re-driven 2026-11-16 against
`6bfc742bc8` (`origin/main`, 187 commits past `c7d4eccfac`, lane `18103`, a
guest JWT, the internal gateway): with the Orderbook open the toggle was
folded away (`No element found`); on a fresh chart with no panel
`tb-editor-toggle-btn` raised the `Indicator Editor` sign-in card. Source
since `c7d4eccfac`: a trapped draft Indicator now says what it tripped on, in
which function and line, what called it and on which bar (`bfd3b8bf97`,
`3d4e84942c`), and the editor marks the whole failing statement with an info
mark on the call site (`495697b685`, `371be63a20`), built by a trap replay
from the run's own compile request (`6ebd427ce4`, `a165a5b235`,
`2658296f51`; `src/utility/scriptEditor/wrun-trap-replay.controller.ts`,
`runtime-lint-marks.util.ts`). Not driven: the editor's write paths wall a
guest. Before that, re-driven 2026-11-14 against
`c7d4eccfac` (`origin/main`, 62 commits past `963af59de1`, lane `18103`, a
guest JWT, the public v2 gateway): `tb-editor-toggle-btn` raised
`script-editor` once the Tape was closed (with a right-side panel open the
bar folds the toggle away and `find testid` reports `No element found`).
Before that, re-driven 2026-11-13 against
`963af59de1` (`origin/main`, 87 commits past `74ccd3cdcc`, lane `18103`, a
guest JWT): `editor` in Super Search listed `super-search-result-panels:Editor-btn`
(`Script Editor`), whose click opened the drawer with no wall
(`kscript-run-btn`, no `kscript-save-btn`), and `tb-editor-toggle-btn` raised
`script-editor` (`Indicator Editor / Sign in or create an account`). In
range, a restored built-in row that was converted to its twin is no longer
wiped after the add (`0b1d34073c`, source). Before that, re-driven 2026-11-12 against `74ccd3cdcc` (`origin/main`, 113 commits past
`c2c02b7b42`, lane `18103`, a guest JWT): `tb-editor-toggle-btn` raised the
`script-editor` wall. Before that, re-driven 2026-11-10 against
`c2c02b7b42` (`origin/main`, lane `18103`, a guest JWT): `editor` in Super
Search listed one row, `super-search-result-panels:Editor-btn` (`Script
Editor`), whose click opened the drawer with no wall (`kscript-run-btn`, no
`kscript-save-btn`); `kscript-close-editor-btn` closed it and the Panels
`editor` row raised `script-editor`. Before that, re-driven 2026-11-09 against
`32dd0c6354` (`origin/main`, lane `18103`, a guest JWT): `editor` in Super
Search, row `super-search-result-panels:Editor-btn`, opened the drawer with no
wall (`kscript-run-btn`, no `kscript-save-btn`), `kscript-close-editor-btn`
closed it, and the Panels `editor` row raised `script-editor`. Since
`ee1fae1b4d` the console find box is a shared search field
(`kscript-console-find-input`; `kscript-console-find-close-btn` is gone, source).
Re-driven 2026-11-08 against
`943281a2eb` (`origin/main`, lane `18103`, a guest JWT): `editor` in Super
Search, row `super-search-result-panels:Editor-btn`, opened the drawer with
no wall (`New indicator`, `No indicators yet.`, `No script open`, one
`.cm-editor`, `kscript-run-btn`, no `kscript-save-btn`), and the Panels
`editor` row raised `script-editor`. Since `a169947dca` a wrun indicator that
draws nothing says so in its legend and a slow sandbox worker is waited on
for up to 180 s (source; see the indicators guide). Re-driven 2026-11-07 against
`dced88e06a` (`origin/main`, lane `18103`, a guest JWT): `editor` in Super
Search, then `super-search-result-panels:Editor-btn`, opened the drawer with
no wall (`kscript-run-btn`, `kscript-slots-btn`, `script-explorer-new-btn`,
`No indicators yet.`) and no venue banner on COINBASE BTC-USD;
`kscript-close-editor-btn` closed it. The venue wall now classifies by plane
(`opra`, `stocks` or `cme`); a stocks plane would read `Custom scripts can't
use {venue} stock data yet`, but since `d02874f2a8` every US tape is
scriptable, so that banner is a fallback only (source). Re-driven 2026-11-06 against
`8bcd72f8f5` (`origin/main`, lane `18103`, a guest JWT): the Super Search
`editor` row `super-search-result-panels:Editor-btn` opened the drawer with no
wall (`New indicator`, `No indicators yet`, `No script open`, one
`.cm-editor`). Re-driven 2026-11-05 against
`87a325f4ab` (`origin/main`, lane `18103`, a guest JWT): the Super Search
`editor` row opened the drawer with no wall (`New indicator`, `No indicators
yet`, `No script open`, `kscript-run-btn` present, no `kscript-frozen-bar`),
and the Panels `editor` row raised `script-editor`; no commit in
`8436920004..87a325f4ab` touched the editor shell (source). Re-driven 2026-11-03 against
`215896e614` (`origin/main`, lane `18103`, a guest JWT): the Super Search
`editor` row `super-search-result-panels:Editor-btn` opened the drawer with no
wall (`New indicator`, `No indicators yet`, `No script open`, one
`.cm-editor`), and the Panels `editor` row raised `script-editor`. Before
that, DRIVEN on 2026-11-02 against product tree `a4488341f6` (`origin/main`),
lane `18103`, a guest lane with no JWT: ks-open through Super Search (the row
`super-search-result-panels:Editor-btn` titled `Script Editor`; within 3 s the
drawer was not `inert`, `editor-workspace-skeleton` gone, `kscript-run-btn`
and `kscript-close-editor-btn` present, no `kscript-save-btn`, no
`kscript-template-picker`, no `kscript-frozen-bar`, the text `New indicator`
and `No script open`, one `.cm-editor`), `tb-editor-toggle-btn` raising the
`script-editor` wall, and the retired handles absent from the DOM
(`kscript-frozen-bar`, `kscript-sunset-notice`, `legend-diagnostic-card-sunset`,
`kscript-legacy-notice`, `activity-bar-view-kscript-btn`: 0 matches). One
thing to know: after `kscript-close-editor-btn` the drawer went `inert` but
kept `kscript-run-btn` mounted, so assert `inert`, not the button's absence.
Earlier, 2026-11-01 on `120d5d5d32` (`origin/main`, lane `18103`, no JWT): ks-open
through Super Search (the drawer read `New indicator No indicators yet. Manage
groups No script open`, `kscript-run-btn` present, no `kscript-save-btn`, no
template picker, no `kscript-frozen-bar`, one `.cm-editor`), the ticker-bar
toggle `tb-editor-toggle-btn` raising the `script-editor` wall, and the retired
handles (`kscript-sunset-notice`, `legend-diagnostic-card-sunset`,
`kscript-legacy-notice`) absent from the DOM. Earlier, 2026-10-28 on
`29c9cda0a2` (`origin/main`, lane `18103`, no JWT): ks-open through Super Search (`global-nav-search-btn`,
query `editor`, row `super-search-result-panels:Editor-btn`, label
`Script Editor`) gave a non-inert drawer reading `No script open`, with
`kscript-run-btn`, `kscript-close-editor-btn`, no `kscript-save-btn`, no
template picker, and one `.cm-editor` that ignored typing; the Panels `editor`
row raised the `script-editor` wall. Re-driven 2026-10-29 on `78ec9625d9`, same
lane and session, with the same result: the `editor` row opened one
`.cm-editor` with no wall, pressed `x` and `y` left it empty, and the Panels
`editor` row raised `script-editor`.
WRUN launch-box/ring, Pine conversion, Kata hand-offs, and AI provenance remain
authenticated coverage obligations.

## Sub-features

- `ks-open` the Editor panel opens (guest: **via Super Search only**).
- `ks-run` an own TypeScript Indicator compiles and mounts as an overlay
  (authed). A kScript document no longer runs anywhere: its tab has no Run.
- `ks-lint` the editor reports a TypeScript problem rather than mounting (authed).
- `ks-protected` a protected / WRUN script returns from the backend lane (authed);
  a protected kScript document opens nowhere, like any kScript document.
- `ks-wrun-launch` the WRUN launch box/ring and Pine conversion hand-offs create
  the appropriate hosted or TypeScript draft, including retained conversion
  failures and the shared hosted-run path (authed, entitlement-dependent).
- `ks-pine-large-note` a Pine paste with more than 200 settings shows
  `Expect a partial result` in the Convert from Pine dialog before Convert,
  and such a script opened from another door waits at the paste instead of
  converting at once (`d32f61c0b7`). The note is driven through the store
  only: the user's doors are signed-in, and Convert itself needs Kata.
- `ks-decl-warnings` the editor warns about wrong-number declarations
  (`WRUN_DECL_*`) in Problems without blocking Run or Publish, and the
  Resources tab's `Profile run` profiles the open browser script (kit
  `0.125.0`, `54af54be91`; authed, live verification pending).
- `ks-broker-pause` on a broker chart a script cannot run on, the pause
  card said which market to switch to (`145768364a`). Removed: it served
  cTrader charts only, and cTrader is gone (`69b4a850d9`; source,
  2026-12-27).
- `ks-draft-alert-row` (`38c204fabe`) a script on the chart that is not
  published yet shows in the alert menus, disabled, with `Publish the
  Indicator before adding an alert.` (`alert-add-menu-refused-<overlayId>`).
  Source only (2026-12-27, `9ba696da18`),
  `src/utility/chart/alert-overlay-target.util.ts`. Signed in: run an
  unpublished draft, open the Alerts panel's `+` and read the row.

Guests can open the drawer read-only, but creating a new script requires an
account and raises the sign-in wall. Do not describe the guest Run button as a
silent no-op without first identifying the current tab and source-delivery state.
- `ks-draft-hidden` (`acc2cee0da`) an unsaved script hidden with its eye or
  its pane stays hidden through a symbol switch, a reload and a return to
  the layout; Run shows it again. Source only (2026-12-24,
  `src/utility/chart/draft-overlay-hide.leaf.ts`); it needs a signed-in
  session.

- `ks-feed-row` (`3d109a2ac1`) under Run, a `Data feeds` row
  (`kscript-feed-row`) lists the feeds the open script loads and how many
  slots they take (`kscript-feed-slots`); a press on a feed's chip
  (`kscript-feed-<source>-btn`) starts it off, and `kscript-feed-card`
  explains it. Make room can offer the same (`make-room-choose-feeds-btn`),
  and Publish notes that every feed counts
  (`indicator-publish-every-feed-note`). Source only (2026-12-25,
  `27d9246f9e`), `src/components/scriptEditor/shell/EditorFeedRow.vue`.
  Needs a signed-in session and a script with a switchable feed.
- `ks-agent-draft` (`9859977279`) a connected AI agent can write an
  Indicator on the open chart: a row in the editor
  (`kscript-agent-draft-row`) reads `<agent> is writing`, then `<agent>
  finished. Version <n>`, with stop, allow and close
  (`kscript-agent-draft-stop`, `kscript-agent-draft-allow`,
  `kscript-agent-draft-close`). Since `0f3d40e53f` it can write and backtest a
  strategy too: the row can read `Loading candles`, and the Strategy Tester
  opens on a new strategy. Source only (2026-12-28, `51adabb614`),
  `src/components/scriptEditor/shell/AgentDraftRow.vue`; the tester part is
  from `docs/features/collab/agent-indicator-draft.md`. Needs a signed-in,
  verified session on a computer and a connected agent.
- `ks-news` (`70400d8c9b`) a coloured `New in wrun` tab
  (`kscript-news-tab`) stands before the script tabs. Pressing it covers the
  code with a page of what changed (`wrun-news-page`), one `Learn more` per
  item (`wrun-news-learn-<anchor>`), a picture to replay
  (`wrun-news-marks-replay`) and `See earlier updates`
  (`wrun-news-earlier`); Run is off while the page is open.
  `kscript-news-tab-close-btn` removes the tab until the next edition
  (kept per account in `kiyo.wrunNews.v1:<edition>:<account|guest>`). Super
  Search `What's new in wrun` and the settings row
  (`settings-indicator-whats-new`) open the same page for a signed-in person
  on a computer; a guest or a phone gets the docs page. An established
  account with a script of its own also gets one card over the chart
  (`release-notice-card-open`). Source only (2026-12-26, `66d0505d53`),
  `src/components/wrun/news/WrunNewsPage.vue`. Signed-out recipe: open the
  read-only drawer through Super Search `Editor`, press `kscript-news-tab`,
  expect `wrun-news-page`, close the tab, reload, expect it gone.
- `ks-cost-tips` (`e2ae17d6b8`) after a browser Run, the Resources tab names
  the costly parts of the script (`kscript-resources-tips`,
  `kscript-resources-tip-<drawings|cells|barCount|warmup>`), and shows none
  for a cheap script. Source only (2026-12-26, `66d0505d53`),
  `src/utility/scriptEditor/wrun-cost-tips.util.ts`. Needs an authoring
  session and, for example, a script with 150 drawings.
- `ks-connect-ai-row` (`d4b53d05ee`) the New indicator screen has a second
  row, `wrun-launch-box-connect-ai` (`Claude, Codex or Cursor writes on this
  chart. Free.`), which opens the connect window (`connect-ai-window` in the
  Super Search guide). With an AI connected it says so by name. Source only
  (2026-12-29, `93419404a9`), `src/components/wrun/launch/ConnectAiRow.vue`.
  Needs a signed-in session on a computer.
- `ks-tester-trade-dates` (`7a983ec2cf`) the Strategy Tester's Trades tab
  shows every entry and exit as a date, the ones on warm-up bars too, where it
  could read `Bar N`. A trade with no time reads `no date`. Source only
  (2026-12-29, `93419404a9`),
  `src/components/strategy-tester/parts/StrategyTradesTab.vue` (rows
  `strategy-trade-row-<id>`). Needs a signed-in session and a strategy.
- `ks-agent-waits-for-chart` (`7a983ec2cf`, `05087530dd`) an agent that
  changes the market or interval and then tests or reads the chart gets an
  answer for the new chart, or is told that the chart is still changing.
  Source only (2026-12-29, `93419404a9`), `src/agent-bridge/chart-settled.ts`.
  Needs a connected agent.
- `ks-tab-switch-selection` (`e44a85e631`) text selected in one script is not
  carried to the next: select all, press another `kscript-tab-<id>`, press
  Backspace, and the second script keeps its text. Source only (2026-12-29,
  `93419404a9`), `src/utility/scriptEditor/replaced-selection.extension.ts`.
  Needs two scripts; use throwaway ones.

## How to get to it (user POV)

- Click the `</>` button in the ticker bar, or open Super Search (the
  `Search or ask anything ⌘K` capsule in the top navbar) and pick the `Script Editor` row.
- Close it with the drawer's own close button. `Escape` does not close it.
- In an authenticated WRUN-capable lane, use the launch box/ring or Pine paste
  conversion affordance before asserting a hosted run or TypeScript draft. Pine
  conversion accepts up to 256 KB and can retain a failed conversion for review;
  inspect run output for Browser/Cloud origin and AI/Kata/Pine provenance.

## Driving it with control-kiyotaka

Preconditions:

- Baseline from [chart boot](./chart-boot-and-data-plane.md), guest modal dismissed.

- **Open the panel — and on the guest lane the ticker-bar toggle will NOT do it.**
  `TBEditorToggle` calls `handleGuestAccess(FeatureId.SCRIPT_EDITOR)` before
  toggling, so a guest click raises the sign-in wall and the drawer stays `inert`.
  Driven live, the click left `dialogStore.isAuthenticationDialogOpen = true` and
  `guestLoginFeatureId = "script-editor"` with `.cm-editor` still `0`. Use it only
  to prove the wall — and note it leaves that dialog covering the chart, which
  blocks every later click until you clear it with `Escape` (see the chart-boot
  gotcha; a lane reload works too but costs a full re-boot):

  ```bash
  ./control-kiyotaka browser find testid tb-editor-toggle-btn click
  ./control-kiyotaka browser eval "(()=>{const d=document.querySelector('#tc-container-0').__vueParentComponent.setupState.dialogStore;return JSON.stringify({auth:d.isAuthenticationDialogOpen,feature:d.guestLoginFeatureId})})()"
  ```

  **Super Search is the ungated route, and it opens from the top navbar.**
  `tb-super-search-btn` was deleted with `TBSuperSearchButton.vue`; the door is
  now `global-nav-search-btn` (`Ask anything ⌘K`), proven live 2026-10-27 with
  `super-search-overlay` mounted and `isAuthenticationDialogOpen` false. The
  ticker bar's `tb-super-search-full-btn` exists only in full-chart mode. **The row's label oscillates the
  same way** (`superSearch.panels.editor` has been `Script Editor` and `Indicator Editor`
  within two weeks), so match either rather than pinning one: fill the query,
  then click whichever of the two the overlay actually rendered.

  ```bash
  ./control-kiyotaka browser find testid global-nav-search-btn click
  ./control-kiyotaka browser find testid super-search-input fill "editor"
  # read the row's current wording rather than guessing which spelling shipped
  ./control-kiyotaka browser eval "(()=>{const o=document.querySelector('[data-testid=super-search-overlay]');return (o.innerText.match(/[A-Za-z ]*Editor/)||[''])[0].trim()})()"
  ./control-kiyotaka browser find text "<that string>" click
  ```

  **Drive the input by its testid, and give the overlay time.** The overlay
  mounts lazily: for the first seconds `isSuperSearchOpen` is already `true`
  while the overlay is absent from the DOM entirely — no `super-search-overlay`,
  no input, so `find placeholder "Search the platform"` fails and an inputs
  census does not list it. That reads as a dead button. It is not; poll for
  `[data-testid=super-search-overlay]` before typing. Once mounted the input does
  carry the `Search the platform` placeholder, but `super-search-input` is the
  handle that does not depend on the timing. The overlay also carries
  `super-search-bubble-{indicators,tools,settings,shortcuts}-btn`.

  The `Indicator Editor` row needs a query — but Super Search is not empty before one:
  it opens on suggested "who to follow" rows, so rows on screen are not proof your
  query landed. Match the row you want, never the row count. Give the overlay a
  beat, too: right after `isSuperSearchOpen = true` the input exists and is
  visible while `find placeholder` still misses it, and the same call succeeds a
  few seconds later. There is no keyboard route:
  `keyboardShortcuts.constants.ts` registers no editor action, so do not look for a
  `chartShortcuts` binding.
- **Confirm it opened with `inert`, not with a name or a chunk.** `EditorDrawer`
  renders on every desktop boot and is `inert` while closed, so a
  `role=complementary` region named `Editor` is present from first paint and
  proves nothing. The open/closed bit is the attribute:

  **Do not key the probe on the drawer's exact name — it oscillates.** The label
  is `navbar.tickerBarEditor.openEditor`, which has been `Editor`, then
  `Indicator Editor`, then `Editor` again inside two weeks; an equality check
  matches nothing and returns `undefined` for `inert`, which reads as the drawer
  never rendering. Match the substring instead, which survives both spellings.
  The drawer carries no testid of its own (`DockDrawer.vue` renders
  `role="complementary"` with a bound `aria-label` and class `dock-drawer`), so
  this regex is the stable handle. The desktop boot carries five complementary
  drawers — the editor plus `Objects`, `Journal`, `News`, `Trade`:

  ```bash
  ./control-kiyotaka browser eval "(()=>{const a=[...document.querySelectorAll('[role=complementary]')].find(e=>/Editor/.test(e.getAttribute('aria-label')||''));return JSON.stringify({label:a?.getAttribute('aria-label'),exists:!!a,inert:a?.hasAttribute('inert')})})()"
  ```

  A closed drawer reads `{exists:true, inert:true}` with empty text — that is the
  resting state, **not** a failed chunk and not a backend problem.
  **Open reads `inert:false` at once, and then the drawer is EMPTY for about 25
  seconds.** `inert` flips within a second of the Super Search click while
  `innerText.length` stays `0`, `children` sits at `2` and `kscript-run-btn` does
  not exist; the content appears around t+25s and settles by t+30s. Nothing marks
  the gap — no chunk error, no spinner — so a verifier who budgets ten or fifteen
  seconds reads an open-but-blank drawer and reports the editor as broken.
  `[data-testid=editor-workspace-skeleton]` is the marker for that state: while it
  is present the workspace chunk has not resolved, and `EditorDrawer` gates
  `KScriptWorkspace` on both its own (very large) chunk import and
  `awaitDeferredLocaleGate()`. One pass measured ~25s; a later pass on a newer
  tree still had the skeleton up past 105s with no console error, so treat the
  wait as unbounded on a dev lane and assert on the skeleton clearing rather than
  on a deadline.
  **Do not wait on `.cm-editor` as the open-proof.** A guest has no writable
  buffer, but CodeMirror still mounts read-only: driven 2026-10-27, a guest drawer
  read `.cm-editor` `1` once the skeleton cleared (earlier passes read `0`).
  Assert `inert`, the skeleton clearing and `kscript-run-btn` instead.
- **Close the drawer with `kscript-close-editor-btn`.** `Escape` leaves it open,
  and while it is open with focus in CodeMirror, app shortcuts such as `Meta+/`
  go to the editor instead of the app. Blur first (`document.activeElement.blur()`)
  before pressing an app shortcut.
- **The template picker is authed-only — a guest never sees it.** It renders behind
  `canWriteKScript`, which is `useJwtStore().isLoggedIn`, and that getter excludes
  `ROLES.GUEST` by construction. On the guest lane
  `[data-testid=kscript-template-picker]` is absent, CodeMirror mounts read-only,
  and the editor column reads `No script open`. Authed, a blank tab opens on the
  picker (`role=region` named `Start with a template`): take `Blank script`
  (`kscript-template-blank-btn`) or a card (`kscript-template-<id>`).
  Do not poll `.cm-editor` as the open-proof on either lane — see `inert` above.
- **Run is the driving action, and it has a handle.** Nothing mounts until you
  click it: `find testid kscript-run-btn click`, accessible name `Run` (or
  `Backtest` on a strategy tab). **Save and publish do not render without an
  account** (`canEditActiveScript`), so a guest finds no handle rather than a wall:
  live, a guest drawer had `kscript-run-btn` present and `kscript-save-btn` absent.
  Run itself is a no-op for a guest, because there is no tab to run.

  **Where a script runs is a user-settable chip, not a property of the script.**
  `effectiveRunTarget` defaults to Browser for open code and Cloud for protected or
  private code, but the user can flip it
  (`kscript-run-target-frontend-btn` / `kscript-run-target-backend-btn`);
  `runTargetLocked` is `isStrategyScript && !isTypeScriptTab`, so only a
  non-TypeScript strategy is locked. Read the chip before deciding which log to
  chase.
- **Only strategies are run-target locked now.** A TypeScript Indicator tab
  defaults to Browser but can pick Cloud, so `runTargetLocked` is true for
  strategies alone — do not report a TypeScript tab offering Cloud as a bug.
- **The WRUN/Indicator lane gate was DELETED, not merely flipped.**
  `isWrunRegistrySectionEnabled()` no longer exists; the lane is unconditional and
  ignores `kiyo.flag-overrides`. So the blank template is always
  `kscript-template-blank-btn`, `kscript-template-blank-legacy-btn` is gone from
  source entirely, and "TypeScript is primary" is simply how the editor works.
  The picker region is now titled `New indicator`, not `Start with a template`.
  `script-explorer-new-legacy-btn` and `isKscriptAuthoringFrozen()` are gone
  from source (`722911b50f`): the frozen rule is now `isTabAuthoringFrozen`
  in `src/store/editor-shell.ts`, true for any tab whose language is not
  `wrun-ts` or whose load is still pending.
- **kScript is retired, with no date and no flag (source, `722911b50f` and
  `d7500721fc`, read on `120d5d5d32`; the retired handles' absence driven
  2026-11-01).** `src/constants/kscript-retired-at.constants.ts`,
  `VITE_KSCRIPT_RETIRED_AT`, the `kscript-sunset` and `kscript-twin-convert`
  flags, the browser kScript engine (`src/workers/kscript-engine.worker.ts`),
  the editor analysis worker, the kScript grammar and
  `src/services/protected-kscript-cache.service.ts` are all deleted.
  **The read-only viewer went next (`4f7be7723c`, read on `a4488341f6`).**
  `KScriptLegacyNotice.vue` and its frozen bar (`kscript-frozen-bar` with
  `-copy`, `-port`, `-port-kata`, `-docs` and `-author`), the activity-bar view
  `activity-bar-view-kscript-btn`, `script-explorer-show-kscripts-btn` and
  `useKscriptView.ts` are deleted; its text left in
  `4f813bb937`, and `Port with Kata` survives only in the Indicators
  dialog's detail panel and the kScript notice on the Marketplace's Sell
  tab. A kScript document
  now opens nowhere: `openScriptInEditor.ts` (`refuseKscriptSource`),
  `IndicatorDialogV2.vue` (`onOpenInEditor` and an initial script id on
  mount) and `editor-shell.ts` `openScript` (`noteKscriptRetired()`) each
  answer with a warning toast asked for 3 s; since `eac2e5f2fb`
  `readableTimeout` (`src/utility/common/toast.util.ts`) keeps a toast up for
  at least 500 ms plus 60 ms per character, so this 76-character body stays
  about 5.1 s and a "gone by 3 s" assertion fails (source, read on
  `215896e614`), `kscriptSunset.card.retiredBody` (`This
  indicator was written in kScript, which is retired. It no longer draws.`),
  a drawer the refused call had opened closes again (`closeDrawerLeftEmpty`),
  and `sanitizeHydratedState` drops any persisted tab whose language is not
  `wrun-ts`. `kscript-plain-editor` is now only the debug and large-source
  fallback, a saved tab whose language is still unknown shows
  `kscript-language-pending` (`Loading` or `Couldn't load this`), and the
  activity bar's `activity-bar-docs-btn` is always the Indicator docs link.
  The kScript access screens (the offers inbox, `useScriptGrants`,
  `dialogStore.offersInboxHostOpen`) are deleted as well (`b568527235`; groups
  keep tiers, members and Indicators) and the `script-offers` flag is gone.
  On the chart a saved kScript row that reads `retired` leaves the workspace at
  its restore (`src/utility/chart/kscript-retired-rows.util.ts`, ring events
  `kscript-sunset-row-removed` and `kscript-sunset-row-held`); a built-in with a
  twin route converts instead, and a lossy conversion shows the
  `kscript-sunset-settings-reset` toast (`-dismiss-<indicatorId>`), which is all
  `KscriptSunsetNotice.vue` renders now (it lives at
  `src/components/chart/KscriptSunsetNotice.vue`, not under
  `scriptEditor/shell`; `kscript-retired-rows.util.ts` and
  `kscript-sunset.util.ts` are unchanged on `a4488341f6`). The countdown chips, the
  `kscript-sunset-notice` toast with its `-show-btn`, `-dismiss-btn`,
  `-remove-all-btn` and `-keep-btn`, and the legend card
  `legend-diagnostic-card-sunset` are gone; the only chip key left is
  `kscriptSunset.chip.retired`, mapped from the cloud's `KSCRIPT_RETIRED` answer.
  Alerts on a retired script read `Paused: kScript is retired`. A guest has no
  kScript rows, so a guest lane can prove only the absence of the old handles
  (2026-11-01: all three absent). The ledger is the product repo's
  `docs/features/indicators/kscript-retirement.md`.
- **A run-target menu sits in the toolbar for a writer (source).**
  `kscript-run-target-menu-btn` with `-backend-btn`, `-frontend-btn` and
  `-backend-hint` renders only when the user can write kScript and a non-library
  tab is open, so it is signed-in only.
- **A no-JWT lane raises a VERIFY prompt, not the sign-in wall.**
  `handleGuestAccess` gates on `isGuest() || !isEmailVerified()`, and on a lane
  with no `jwtMetadata` the second term fires: `isAuthenticationDialogOpen` stays
  false and `guestLoginFeatureId` is never set. Asserting either after clicking
  `tb-editor-toggle-btn` will fail even though the drawer correctly stays inert —
  check the verify prompt instead. Kata's activity-bar entry is also VISIBLE on a
  no-JWT lane (it hides only for a real guest) while still being walled.
- **The drawer no longer goes blank for ~25s — confirmed live.** Driven: the
  skeleton was present 4s after the click and gone by 12s with `kscript-run-btn`
  rendered, and the drawer's `aria-label` read `Editor` while the Super Search row
  read `Script Editor` — both matched by the substring probe, which is why it is
  written that way. `EditorDrawer` uses
  `lazyWithRetry` with `EditorWorkspaceSkeleton` as the loading component, so
  `editor-workspace-skeleton` paints from the first frame of an open, and a failed
  chunk shows an inline "Couldn't load this." with Try again rather than a
  skeleton that never clears. The old "empty with nothing marking the gap"
  gotcha is obsolete. The workspace chunk still loads on open or button intent,
  so a first open is slower than a warm one.
- **Kata is a second wall inside the drawer.** The activity bar carries a Kata
  entry for non-guests whose click runs `handleGuestAccess(FeatureId.KATA)` — a
  different feature id from `SCRIPT_EDITOR`, so an authed-but-ungranted account
  can open the editor and still be walled here. It is desktop-only and
  signed-in-only, and it is also toggleable from Super Search.
- **`ks-pine-large-note` (driven 2026-12-03 on `9bee4fa4a1`, a no-session
  lane; `d32f61c0b7`).** A guest has no door to the dialog: the Super
  Search `convert-from-pine` row is listed only for a signed-in desktop
  session, and the ticker toggle raises the email card. Open the drawer
  through Super Search (`editor`, then
  `super-search-result-panels:Editor-btn`), then call the store:
  `$pinia._s.get('pineConvert').openDialog({})`. The dialog `Convert from
  Pine` mounts with its textarea `pine-convert-source`. Set the textarea's
  value to `//@version=5`, `indicator("x")` and 201 lines
  `a<i>=input.int(<i>,"a<i>")`, then dispatch `input`. The
  `role=status` strip `pine-convert-large-note` read `Expect a partial
  result` / `At 201 settings, Convert usually brings over fewer than
  half. About 10 minutes.`, with `Cancel` and `Convert` still offered.
  With 200 lines the strip was absent. The count is `input(` and
  `input.<kind>(` calls outside comments and strings
  (`countPineSettings`, `src/utility/scriptEditor/pine-source.util.ts`).
  Close with `Cancel`. Not driven: the hold at the paste for a script
  that arrives through `takeStart`, the `largeNoteShown` event, and
  Convert itself.
- **Mount a script.** A kScript indicator is registry key `TECHNICAL_SCRIPT` with
  `ovType` in params, so a mounted script asserts exactly like an indicator:
  `./control-kiyotaka browser eval "(()=>JSON.stringify(window.tc[0].metadata.map(m=>m.settings?.ovType ?? m.type)))()"`.
- **Syntax-check a file without the UI**, when the claim is only that a source
  compiles: `curl -s -o /dev/null -w '%{http_code}' "$(./control-kiyotaka url)src/<path>"`.
  `200` compiled, `500` compile error. The `/chart/` base prefix is required.
- **The kScript gates are gone with the engine.** `test:kscript-grammar` and
  `test:kscript-editor` are no longer in `package.json` on `120d5d5d32`; what
  remains is `./control-kiyotaka cli -- pnpm run test:kscript-roles` (the mount
  plan, run result and lazy merge specs) and
  `tests/utility/chart/no-kscript-engine.spec.ts`, which pins the deletion.
- **Proof.** The editor frame, the engine read naming the mounted `ovType`, and a
  screenshot of the drawn overlay. For a lint claim, capture the error surface in
  the editor, not the console.

## Gotchas

- **A long Style group name wraps (`3286d2cd79`, source; authed lane).** In a
  wrun Indicator's settings a Style group head wraps between words onto a
  second line, ellipsizes only one over-wide word, and keeps the full name in
  its `title`; room stays for the apply mark and the reset, so rows do not
  jump. The partial-bar shading row reads `Bars with missing prints`
  (`98af74515b`). Twins moved: Big Trades `@om-core/big-trades` `0.11.0`,
  Pivot Points standard `0.1.4` (`src/constants/wrun-twins.json`); on
  `6bfc742bc8` they were `0.12.0` (`5ca53ece24`) and `0.1.6` (`f16f0b44f3`);
  on `60b7e6b190` Big Trades is `0.13.0` (`5123080fc9`) and Pivot Points
  standard is still `0.1.6`; on `cff04f9a01` Big Trades is `0.14.0`
  (`d14df5186e`).
- **A browser-run Indicator fails in the browser; a cloud-run one fails on the
  server.** A client-side error is in `./control-kiyotaka browser console`; a
  cloud run that "loads forever" needs its `clientRequestId` from the in-app
  debug dump, grepped in the kscript-backend logs. Looking in the wrong place is
  the standard way this costs an hour. A kScript document fails nowhere now: it
  has no Run.
- **A guest's read-only editor still reads `contenteditable="true"`.** Driven
  2026-10-28: `.cm-content` carried `contenteditable="true"`, yet focusing it and
  pressing `x` and `y` left the document empty with no wall. The read-only state
  is CodeMirror's, not the attribute, so prove it by typing and reading the text.
  **Read the text after a beat, not straight after the input.** Driven
  2026-10-29: `document.execCommand('insertText', false, 'ZZZ')` on the focused
  `.cm-content`, read in the same eval, showed `ZZZ` in the DOM; a read one
  second later showed the document empty again, because CodeMirror reverts the
  DOM edit it refuses. A same-tick read reports a guest edit that never
  happened.
- **OPRA data in user scripts is no longer flag-gated (source, `61f23cdf65`).**
  `packages/wrun-chart-host/src/utility/chart/opra-user-scripts-gate.util.ts`
  answers on in every context, so what still gates a user script on an OPRA chart
  is a signed-in session and the OPRA entitlement and tier. The flag RECORD is
  not deleted: `opra-user-scripts` is still a `FeatureFlag` member on
  `a4488341f6` (`feature-flags.constants.ts`, marked launched 2026-10-27);
  the gate simply no longer reads it. Stale comments still name it
  (`KScriptWorkspace.vue`, `useIndicatorCatalogV2.ts`). Its CME twin,
  `cme-user-scripts`, was a dark flag and since `ebea84a61a` also opened a CME
  chart's own options chains to a user study (signed-in only). **Since
  `c3c9f29e30` that flag is retired:** a user script runs on CME on the
  viewer's CME entitlement alone (signed in, not a guest, CME data terms
  not refused; `src/utility/chart/cme-user-scripts-entitlement.util.ts`),
  and a guest stays walled. Not driven.
  Since `a6b1b28fe1` three more dark flags, `cme-lanes`, `opra-lanes` and
  `stocks-lanes`, open strategy testing, Cloud runs and every alert kind on
  their plane; a strategy or Cloud run on CME pauses only while `cme-lanes`
  is dark, and CME run output stays out of every AI sender (`4d8081f074`).
  Source only. **Since `b3dc63472c` the CME wall names the way out (source
  on `511ce25e50`, signed-in, not driven):** a Cloud run reads `Cloud runs
  can't read CME data. Choose {browser} under {runOn} to run this script
  here.`, a Protected script reads that one `runs on our servers, which
  can't read CME data` and runs here when published as Compiled or Open
  source, and the publish menu's Protected option gains `Does not run on
  CME charts.` (`sharing-code-hosted-cme-line`). The old `CME chart studies
  run in the browser.` string is gone. In the wrun chart host, a script's
  text can now be placed by location and a tint shifted by bars
  (`b894000ccf`), and the missing-feed note names only an input the run
  reads (`0cf1bceeea`); authored scripts only.
- **The kScript stand-in paints on more charts (source, `f047751c9a`).** Stock,
  forex, commodity, DEX, index and CME charts now get the stand-in candles
  (`kscript-standin-chart.util.ts`). Not driven.
- Protected and WRUN scripts need the authed lane and a real entitlement. On the
  guest lane they are unreachable — report that with the attempted path.
- **`Engine analysis worker is paused; safe editing remains available.` no
  longer exists.** The analysis service and its worker were deleted with the
  kScript engine (`722911b50f`); the string is absent from `src/` on
  `120d5d5d32`. A recipe that waits for it is describing the old editor.
- **`New indicator` does not open an empty kScript buffer.** It is guest-walled,
  and when it does run it opens a prefilled **TypeScript Indicator** starter.
  TypeScript is now the primary language. The old notice `kScript is the legacy
  indicator language. New indicators are written in TypeScript.` and the
  `New kScript (legacy)` label are gone from source (removed by `09b0189a9b`),
  and so are the `New kScript` sidebar string and the dismissible
  `kscript-legacy-notice` (`722911b50f`): the only New button is
  `explorer.newIndicator` = `New indicator`, which creates a TypeScript draft.
  A guest drawer reads `No script open`; read the drawer's text before
  asserting wording. A recipe that assumes kScript is
  the only language is describing the old editor.
- Indicator output reaches the engine **only** through the frontend adapter. If
  an overlay mounts with the wrong shape, the claim belongs to the adapter
  contract, not the editor.
- The editor's diagnostics are subordinate to the engine. A behavior that
  disagrees with the engine is an editor bug, so never "fix" it by asserting the
  editor's version in a proof. The kScript grammar (`kscript.grammar`) and the
  `test:kscript-grammar` lane went with the engine.
