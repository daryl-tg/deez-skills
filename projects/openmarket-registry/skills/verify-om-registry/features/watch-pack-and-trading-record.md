# Watch pack page and trading record

A watch pack's page shows its watches: a "When / Then" section that names the sources it listens to,
each with its site's logo, and the steps it runs, and for a watch whose steps trade, a "Trading
record" section above it. The creator's om pushes the record, and the page draws it as an account
curve with a performance panel per range, then scrolling lists of open positions, closed trades with
their profit or loss, the signals behind them and the fills, and how many times the judge was asked
and how many of those it traded. A pack whose manifest carries `parts` also shows its steps, the
agents they run and the paper book, and the agent's own page lists the watches that use it. A priced
pack shows its results and never its edge: no recipe, no blanks, and a trading record cut down to
closed trades. The catalog lists watch packs under their own "Watch packs" card, with a badge naming
the account a trading pack uses. A creator can also share a watch live: followers get its posts, and
its recipe only when the creator ships it. With `OM_REGISTRY_WATCH_PAGE_V2` on (as in production),
every watch pack's page leads with a cover head and two buttons, drops its tabs and action card, and
folds the developer's facts into Details.

Re-driven 2026-12-29 on openmarket-registry `38ba492d` (two commits since `0547318a`; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside reported a newer CLI and could not connect; lanes
18130 and 18124): the 2026-12-28 scope again, and proved for the first time, two refusals of
`wanted-list`. Folders and the rules a pack is published under have their own guide, [Folder
listings](./folder-listings.md).
Re-driven 2026-12-28 on openmarket-registry `0547318a` (three commits since `579e9af6`; fresh
detached worktree, Bun 1.3.14; HTTP only, because Aside reported a newer CLI; the 2026-12-27 lanes,
18142 with the relay stub): proved for the first time, the seventeenth record's refusal and a row on
`/watches` with both the Return and Live chart tabs. The 2026-12-27 pass saw the series alone
because its record had no closed trade and was read within a minute.
Re-driven 2026-12-27 on openmarket-registry `579e9af6` (the same tree as 2026-12-26; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside reported a newer CLI; lane 18140 with a stand-in for
the venues, lane 18142 with the relay stub): proved for the first time, `venue-checks`, a Polymarket
record and its market link, `follow-under-a-pack`, and the provider record on a share's Series
block. Not driven: the Return and Live chart tabs of a row with a book and a series. A share with
both was published and took a record, but its row on `/watches` drew the series alone, and this pass
did not find out why.
Re-driven 2026-12-25 on openmarket-registry `364d63cd` (14 commits since `3c5d19fc`; fresh detached
worktree, Bun 1.3.14; because Aside could not connect to its browser, the browser steps ran on
`agent-browser`; the 2026-12-24 lanes again, and lanes 18192 and 18194): proved for the first time,
an agent that 21 watches use, a stranger's view of an ask three people made, and a topic read that
is redirected.
Re-driven 2026-12-24 on openmarket-registry `3c5d19fc` (the same tree as 2026-12-23; fresh detached
worktree, Bun 1.3.14; because Aside could not connect to its browser, the browser steps ran on
`agent-browser`): proved for the first time, the installable page at 390 px, the blanks with scripts
off, a favicon that does not load, and the Series block of a feed with one reading (lane 18098
against a relay stub on 18108). `end-pill` below is not on `main`: nothing in `src/` at `3c5d19fc`
reads `ends_on`, so this pass did not drive it.
Re-driven 2026-12-23 on openmarket-registry `3c5d19fc` (no change to watch packs since `106a0dfb`;
fresh detached worktree, Bun 1.3.14; because Aside's daemon listened but answered nothing, the
browser steps ran on `agent-browser`): the 2026-12-22 HTTP lanes again, and the head measured for
the first time on lane 18130, on four installable pages: at 1280 px `h1.wp` 26px and `p.pitch` 15px
beside a 192 by 192 px cover, their tops level; at 390 px the cover above the title, `h1.wp` 24px,
no sideways scroll.
Re-driven 2026-12-19 on openmarket-registry `f02f15fd` (no change to watch packs since `106a0dfb`;
fresh detached worktree, Bun 1.3.14; the 2026-12-18 lanes and scripts again, HTTP only, because
Aside reported a newer CLI): the 2026-12-18 HTTP scope with the same results, and for the first
time a withdrawal freeing an ask at the limit of ten (`wanted-list`). The browser steps and the
Chart block's lane did not run.
Re-driven 2026-12-18 on openmarket-registry `106a0dfb` (fresh detached worktree, Bun 1.3.14; the
2026-12-17 lanes again with `OM_REGISTRY_RANK_KEY`, HTTP, and Aside's REPL for the browser steps;
lanes 18130, 18132, 18134 and 18172): proved in a browser for the first time (Aside),
`blanks-dropdown` on `/@acme/haze` (open, search, "No matches", Enter into the copy line, the short
list, Escape, Tab, typing on the button, opening above) and the "Show 2 more" fold of
`latest-posts` after eight posts. Over HTTP, after `805cf4a2`: `install-receipt` with no
`install_accounts` and the owner's exact `{"recorded":false,"reason":"owner"}`, the new
`wanted-list` answers (`count` 1, the anonymous empty list, the owner's "Wanted: Hanoi X" with no
count, the withdraw's `{"wanted":{"withdrawn":true}}`, the ten-ask and rate limits), and no
Installs row in a watch pack's About. Not driven: a stranger's view of an ask three people made,
a Polymarket record, the "wallet isn't proven" words, and the record's ranges, tabs and hover in a
browser.
Re-driven 2026-12-17 on openmarket-registry `25a32e59` (the same product tree as 2026-12-16; fresh
detached worktree, Bun 1.3.14; HTTP only, because Aside still reported a newer CLI,
2.26.1215.1717 over the installed 1.26.1126.1735; lanes 18130, 18132, 18134 and 18172 with the
2026-12-16 scope again): proved for the first time, the limits of `wanted-list`.
Re-driven 2026-12-16 on openmarket-registry `25a32e59` (!361, the one `src/` commit since
`7ddf6303`; fresh detached worktree, Bun 1.3.14; HTTP only, because Aside still reported a newer
CLI, 2.26.1215.1717 over the installed 1.26.1126.1735; lanes 18130 (community on) and 18132 (off)
with the v2 page and search v2 on, 18134 with the v2 page off and then on with venue checks off, all
against one relay stub on 18138; lane 18172 for the 2026-12-12 scope): proved for the first time,
live shares published with a device proof, and with them `installable-page`, `follow-only-page`,
`latest-posts`, `series-block`, `live-follow` and `wanted-list`; also the served half of
`blanks-dropdown`, a wallet-proven real-money record (`record-real`), and the same packs with the v2
page off. Not driven: anything a browser computes (the dropdown opening, the `--set` answer reaching
the copied line, "Show N more", sizes), a Polymarket record and the "wallet isn't proven" words.
Re-driven 2026-12-12 on openmarket-registry `4da4467b` (one CI-only commit since `fc9fa4bf`; `src/`
unchanged; fresh detached worktree, Bun 1.3.14; HTTP only, with Bun `fetch` scripts, because Aside
still reported a newer CLI, 2.26.1210.2014 over the installed 1.26.1126.1735; lane 18160 with watch
packs): the desk page (When / Then, the paper permissions, no "Place on a chart", `h1.wp`), the
record door with its 503, 403, 400 and 422 `not_a_trading_step`, delete, the install receipt's
`edge` and the retract, the priced desk with results only, and its record headline (-$10.00, 0.10%,
Trades 2, Win rate 50%).
Re-driven 2026-12-11 on openmarket-registry `fc9fa4bf` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts, because Aside still reported a newer CLI; lane 18160 with the
watch-pack env, the service keys and SSO, and lane 18164 with the community). Proved from the served
page and stylesheet after !357: the head's markup (`div.wp-title > h1.wp`, then `p.pitch`, then the
owner's cover "Edit") and the new rules (`.pk h1.wp` 26px, 24px at 520px and below;
`.pk h1.wp ~ .pitch, .pk .wp-title ~ .pitch` 15px on 23px lines in `--fg2`; above 520px the column
beside the cover a flex column of `min-height: 192px` with `.wp-acts` pushed to its foot and the
cover Edit placed under it). Not measured: no browser ran, so the rendered sizes and the alignment
with the cover's bottom edge are unproved. Re-driven: the record-empty page, When / Then, the
Permissions fact, no "Place on a chart", the record door with its 503, 403, 400 and
`not_a_trading_step`, "-$10.00" and 0.10%, the delete, the receipts with their `edge`, the retract
(wrong edge, the service key's 403 `owner_only`, the real edge), `receipt_retract` in health, the
priced desk's results-only page and the catalog badge.
Re-driven 2026-12-10 on openmarket-registry `f87db906` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts; lane 18160 with the watch-pack env, the service keys and SSO).
Aside still reported a newer CLI, so no browser ran and nothing was measured or clicked. Proved
from the served page and stylesheet after !355 and !356: the record's title is the text "Trading
record" and the served rule `.pk section.tr .tr-top h2` sets 22px with `text-transform: none`,
so it now renders in sentence case (it read "TRADING RECORD" in a browser before); the same rule
covers "This watch works in 2 steps", "Paper book", Blanks, "Make it yours" and the follow-only
Details title; no rail holds "Place on a chart" or a `?place=` link; the rail is wrapped in
`div.pk-sidecol > div[data-ui-side-column]`. Re-driven: the record-empty page, When / Then and the
paper Permissions fact, the record door and its four refusals, `not_a_trading_step`, the Judged
rows, "-$10.00", "(0.10%)", "Thesis" and the chart links, the delete, the receipts with their
`edge`, the retract (a wrong edge, the service key's 403 and the 503 first), `receipt_retract` in health, the priced desk's
results-only page, the composite page's "Paper book", name-only agent card and "repaired 3 days
ago", and the pin refusal `dependency_ref_unknown_watch`. Not re-driven: the kind change's drop,
priced blanks and search, `expect` and the logos' second view.
Re-driven 2026-12-09 on openmarket-registry `caeca839` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts; lane 18160 with the watch-pack env, the `orange` and `mirror` keys
and SSO). No browser was driven: Aside reported a newer CLI and the update is the operator's
call, so the page was read as served markup and nothing was measured or clicked. Proved for the
first time: When / Then (`when-then`: the heading and sentence for the paper desk, a real-money
step, a pack with no steps and a composite; the "Sources" and "Steps" labels; the bundled logos
for a Binance source and for reuters.com, the favicon URL for an unknown host and the monogram
for a timer; source names linking their site; the `img-src` for the favicon service) and its
absence on a priced pack. Re-driven: the record door and its eight refusals, the paper record's
headline, panel values, the Trades and Signals lists with their chart links, the Judged rows, a
six-trade list carrying `tr-list-long` beside a two-row list without it, the delete, the kind
change and the dropped record, receipts with their `edge` and the retract, the follow and wanted
refusals, the priced desk's results-only record and rail, owner-only blanks, relevance search,
the composite page with its name-only agent card and the four pin and repair refusals, a recipe's
`expect`, and the pinned agent's grant for a buyer. Not driven: the curve's hover, the ranges,
the tabs' clicks, the lists' scrolling and the logos' rendered sizes.
Re-driven 2026-12-08 on openmarket-registry `3859a2f2` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lanes 18160 and 18164): the paper desk's record with trades, signals, `markets`
and `judged` ("TRADING RECORD", "Judged 20", "Latest", "-$10.00", "(0.10%)", "Trades 2", "Signals
2", "Paper trading"), the door's 503, 403, 400 and three 422s, the Signals tab, a Thesis, the market
links to the chart app, "$" and 1D; the priced desk anonymously ("Buyers get the recipe.", "Open
positions are shown once they close.", no Thesis or SOURCES); priced blanks for the owner only and
the relevance search; the composite pack's name-only card anonymously and linked card for the
owner, "repaired 3 days ago", no "Needs om with agents", "Used by 2 watches", and the pin and
repair refusals; `expect` byte for byte; and, new in `3859a2f2` and proved for the first time, the
install receipt's `edge` and its retract door (`install-receipt`, `receipt-retract`). The kind
change's drop and the record's delete were not re-driven.
Re-driven 2026-12-07 on openmarket-registry `52176278` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lanes 18130 and 18134): the paper desk's record ("-$10.00", "(0.10%)", the Judged
and Latest rows, the Performance group, "Trades 2", "Signals 2", the Signals tab, "Thesis", market
links, "$" and 1D), the door's refusals, the receipts (`install_accounts` 1) and a follow receipt,
the priced desk read anonymously, priced blanks shown to the owner only and relevance search, the
composite pack anonymously and for its owner ("Used by 2 watches", "repaired 3 days ago" to "1
Version"), the pin and repair refusals, `expect`, the delete and the drop on a kind change.
Re-driven 2026-12-06 on openmarket-registry `5c7fcfd1` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lane 18130 with the community off and lane 18134 with it on, both with watch-pack
kinds, a dummy topics service, an https share origin, `OM_REGISTRY_CHART_APP_URL`, the key door and
the seed tokens). Scope: the paper desk and the priced desk published, a paper record with two
trades, two signals and `markets`, then one with `judged`: "Judged 20 since Dec 1 · 2 traded" and
"Latest Dec 5: Fair sits near the bid" on the desk, "Judged 20 since Dec 1" alone on the priced
desk; the record door's 503, 403, 400, the eleven-minutes-ahead 422, `not_a_trading_step`, the 409
conflict, and 422 for a `judged.latest_at` outside `since`..`as_of`; the Signals tab, a trade's
"Thesis" ("Open Second entry", "Close Stop hit"), the market links to `<chart
app>/new?symbol=HYPERLIQUID_FUTURES%3ABTC`, "$" and 1D; the receipts, the follow and wanted
refusals; the priced pack's results-only page ("Buyers get the recipe.", "Open positions are shown
once they close.", "Trades 2"); a 1.0.1 order step turning the badge to "Hyperliquid" with "No
record received yet." and a DELETE answering `"deleted":false`; the composite pack's name-only card
anonymously and linked card for the owner, "Used by 1 watch", "repaired 3 days ago" opening "1
Version", the `dependency_unused` and `last_repair.at` refusals. The rest of the scope below was
last driven on the date it names.
Last verified 2026-12-08 for list consistency, on openmarket-registry `5b81309b` (!353, same rig
with the 6-position book given 6 closed trades and 18 signals, Aside at 1280 and 390): every long
tab's box 420px, every chip 20px with a 1px border, one chip row above a bold title on Polymarket
and Hyperliquid rows. The rig's `key-login.ts` import is optional since main removed the key door.
Last verified 2026-12-08 for the record lists only, on openmarket-registry `576653e7` (!351, Aside
repl on a rig copied from `~/Documents/dev-notes/registry-feed-pins/rig` into
`~/Documents/dev-notes/registry-positions-pill-scroll/rig`, port 18151, with a 4-position and a
6-position paper Polymarket book): no scroll box at 4 rows and the page moves on a wheel, a 420px
box with a 10px scrollbar at 6 rows that hands the wheel to the page at its end, and the pick chip
above the question at 1280 and 390 wide.
Last verified 2026-12-04 on openmarket-registry `9dddc92b` (fresh detached worktree, Bun 1.3.14,
headless Playwright because Aside could not inspect its windows; lane 18120 with the community off
and lane 18124 with it on, both with watch-pack kinds, a dummy topics service, an https share
origin, `OM_REGISTRY_CHART_APP_URL`, the key door and both seed tokens). Scope: the paper desk's
"Paper trading" badge (page head, record tab, curve name, home row) after a paper record, the
record door's answer (unchanged, four keys), and the composite pack's agent card: a name-only card
for an anonymous reader with the community off, a linked card with the agent's title, type,
tagline and publisher for its owner and, with the community on, for anyone; no pill on the page
head, the home row's "Needs om with agents" badge, and "Used by 1 watch" after following the card.
The rest of the scope below was last driven 2026-12-03 on `83624184`:
a recipe-only pack with a paper `book` step, its page before and after a paper record with a
win, a loss, an open position, two signals and a `markets` entry, the "Positions", "Trades" and
"Signals" tabs, "Shown 5 minutes late", the market links, "$" and 1D, "Thesis", the record door's
refusals with the stale-snapshot conflict, delete, the drop on a v1.0.1 order step, the receipts,
the follow and wanted refusals; a priced one-time pack with the same kind of record (results only)
and a priced subscription pack with blanks next to its free twin (page, summary, metadata batch,
relevance search, catalog badge); a composite pack whose `parts` pin a private agent (parts section,
pill, catalog badge and chip, the agent link for the owner and a buyer, "Used by 2 watches"), its
refusals, `last_repair` with its two refusals, and a recipe carrying `expect`. Limitations: no
followable or shared pack (that needs a device proof, the topics service and the relay), so the
Series block, its trust line, "Open on charts" and the posts-only page were not seen; no real-money,
Polymarket or multi-run record, so "Record received, its wallet isn't proven yet.", the "Fills" tab,
the runs table, the address row and the Polymarket chips were not seen; "No record of this step's
current kind yet." was not reachable (see Gotchas).

## Sub-features

- `end-pill` (feature run 2026-12-23, MR branch `daryl/watch-ended-labels` on a lane with local
  contracts 5.91.0, unmerged; driven with a real om share from om PR #3066): a watch whose recipe
  carries `ends_on` wears "Ends Dec 31" before the date, "Closing" while its trading record's
  `lifecycle.state` is closing, and "Ended Dec 22" after (the UTC day, or the record's word). It
  shows beside the title, in the record panel's pills and on the scope rows (driven); Discover,
  catalog and /watches cards carry it from source (not driven: the community switch was off). The
  record's `lifecycle.ends_on` wins over the published date. A watch with no trading steps still
  draws it as a pill (`TITLE_PILL_STYLE`). Evidence: `http://127.0.0.1:8098/watch-sunset/r1/`
  (`03-registry-closing.png`, `05-registry-ended.png`, `06-registry-scope-row.png`,
  `08-registry-ends.png`). Lane env that let a real om share land: `WATCH_PACK_KINDS_ENABLED=on`,
  `ALERT_TOPICS_URL=http://127.0.0.1:9`, `ALERT_TOPICS_SERVICE_KEY=<any>`,
  `OM_REGISTRY_ALERT_SHARE_ORIGIN=https://registry-lane.invalid`, `OM_REGISTRY_RANK_KEY`, and a
  static token the om lane sends as `OM_API_KEY`.
- `watch-page` (with `OM_REGISTRY_WATCH_PAGE_V2` off; on, see `installable-page` and
  `follow-only-page`): breadcrumb "@scope / name", the pack name, its account badge ("Paper
  trading"; a real-money step reads its venue, "Hyperliquid"), radios "Overview", "N Version(s)" and
  "Contents", then the "Trading record" panel for a pack whose steps trade, then When / Then
  (`when-then`). The SOURCES ("1 market rule") and STEPS ("2 steps · 1 chain") headings are gone
  since `caeca839`. The Watch pack card's Permissions fact reads "Paper trades only, no venue
  orders" for paper steps and "Real venue orders, once you arm it" for an order step. No rail
  carries "Place on a chart" or a `?place=` link (removed in `1e43a6fc`). Every section title
  (Trading record, This watch works in N steps, Paper book, Blanks, Make it yours, Series, Latest
  posts, Comments) has one 22px sentence-case size. The head (since `fc9fa4bf`, !357, on both watch
  pages): the title `h1.wp` (inside `div.wp-title` with the account badge) is 26px, 24px on a phone,
  and the description under it (`p.pitch`) is 15px on 23px lines in the second text colour. Wider
  than a phone, the column beside the 192px cover is at least the cover's height, with the follow
  buttons (`.wp-acts`) pushed to its foot, so a head that fits ends on the cover's bottom edge; a
  head with no buttons (a recipe pack's with the v2 page off) grows its description to that edge
  instead. A longer description runs on past the cover and always shows whole. The owner's cover
  "Edit" sits under that column. From the served markup and stylesheet; the rendered layout is not
  yet driven in a browser.
- `installable-page`: with `OM_REGISTRY_WATCH_PAGE_V2` set to exactly `1`, `true` or `on` (since
  `25a32e59`, `installActsHtml` in `src/pages.ts`), every watch pack that is not follow-only (a
  recipe share, an install-only pack, a priced pack) is `main.pk.wp2` with no tab radios, no meta
  line and no action card. The head ends in `div.wp-acts`: first `button#open-om`, then the copy
  line `div.wp-copy[data-copy]`:

  | Pack and reader | Button (`data-open`, `data-verb`) | Copied line and its label |
  |---|---|---|
  | has a recipe, free | "Install" (`install`, `install`) | `om install @scope/name`, "Copy install" |
  | priced, not bought, monthly | "Subscribe" (`buy`, `subscribe`) | `om buy @scope/name`, "Copy command" |
  | priced, not bought, one-time | "Buy" (`buy`, `buy`) | `om buy @scope/name`, "Copy command" |
  | its owner | `div.pk-btn.muted` "Your watch" | the install or `om watch follow @scope/name` line |

  With a live share, a line above the buttons reads "last post N ago" or "no post yet"
  (`p.wp-live`). The body runs Blanks, Series, When / Then, the trading record, the parts and the
  comments, then a closed `details.wp-details` "Details" ("permissions, file fingerprint,
  versions") with Facts, Versions and Contents. The rail's About reads Price, Install ("Runs on
  your machine", or "Nothing to install" for a share with no recipe) and, with a live share, Last
  post. Since `805cf4a2` there is no Installs row for any viewer. With the community on, Reviews
  leads the rail, and `?tab=versions` and `?tab=contents` open under "← Overview"; with it off
  those queries change nothing.
- `follow-only-page`: with the v2 page on, a free share with no recipe (`share_mode:
  "fires_only"`) has the same shape with Follow (`data-open="follow"`) and "Copy to SDK", which
  copies `om watch follow <origin>/@scope/name`. Its Details say "what each post carries, signer,
  file fingerprint" and list the post kinds with their fields, "Up to 20 posts an hour.", Signer,
  Topic and Door. About reads "Nothing to install". With the v2 page off the same share keeps the
  tabs, says "The recipe stays with the author: nothing to install, nothing to read on your
  machine. You follow the author's copy." and shows no post, only "Last post 6 days ago".
- `latest-posts`: on a public door's follow-only page, `section.wt#latest-posts` "Latest posts"
  lists the posts the registry saw, newest first: the headline, its short age ("6d") and, for a
  post with a link, a card naming the site ("upbit.com") that opens in a new tab. Six show; the
  rest sit behind `label[for="posts-full"]` "Show N more": after eight posts it reads "Show 2
  more", and a click shows all eight. With none it reads "No posts yet. The
  first one appears here the moment it lands.". A `knock` door shows the time alone, never a post.
- `blanks-dropdown`: since `25a32e59` a blank with listed answers is served as
  `select[data-blank][data-ui-combo]`, with the v2 page on or off, and the page's script
  (`COMBO_SCRIPT` in `src/ui/controls.ts`) puts a flat button over it, named by the blank and its
  answer ("Place Singapore"). A click opens the listbox "Place" under the button (11 options) with
  focus in the box "Search place…". The search folds case and accents ("kua" leaves only Kuala
  Lumpur, "sao" only São Paulo) and reads "No matches" when nothing fits ("zzzq"). Enter picks. With
  the v2 page on, the answer goes into the head's copy line (`.wp-copy[data-blank-base]`) as the
  answer's slug, `om install @acme/haze --set place=kuala-lumpur`, and the blanks table adds "Yours:
  Kuala Lumpur". A short list (Detail, two answers) opens with no search box and focus on the chosen
  answer ("Brief"); ArrowDown and Enter add `--set detail=full`. Escape closes and returns focus to
  the button; Tab closes; typing on the focused button ("tok") opens the search holding those
  letters. With no room below (a 520 px tall viewport) the list opens above the button. From source:
  the search box comes with eight or more answers, Home and End move too, and with the v2 page off
  the answer goes into the rail's command. With scripts off the native selects stay (Place with 11
  options, Detail with 2) under the plain line `om install @acme/haze`, with no copy button or
  reset. At 390 px the list opens inside the window, and an answer shows "Reset".
- `when-then`: `section#when-then` (`src/pages.ts` `whenThenSection`) opens with a heading and one
  sentence. A watch with steps reads "This watch works in 2 steps" and "It listens to 1 source,
  runs 1 AI step, then keeps a paper book." (a real-money step: "then trades real money."); a
  watch with no steps reads "What this watch listens to" and "It listens to 2 sources.". Under
  the label "Sources" (`p.wt-word`) a card leads with a stack of logos and "1 source has something
  new" ("2 sources have something new"), then a row per source: its logo, its name and its rule
  ("BINANCE_FUTURES:BTCUSDT", "price < 60000 on BINANCE_FUTURES/BTCUSDT"). A page source's name
  links its site. Under the label "Steps" each step is numbered: "1 judge", "AI · answers with a
  paper trade" and its prompt; "2 book", "Paper book · places the paper trade". An order step
  reads "Real money · places the trade", and a judge with choices "AI · answers with one of buy,
  sell, none". The section ends "Installs disarmed. Arm it when you are ready:" and `om watch arm
  <watch> <step>`. From source, a composite with no recipe reads "The author's sources have
  something new.".
- `source-logos`: every source mark is `img.lg` with an empty `alt`, 20 px in the stack and 16 px in
  a row (`src/ui/site-logos.ts`). A venue or a host the registry bundles a logo for (Binance,
  reuters.com) names `/static/png-<hash>.png`, which answers 200 `image/png` with an immutable cache
  and an ETag. Any other host names `https://www.google.com/s2/favicons?domain=<host>&sz=40`
  (`sz=32` in a row), and every page's `img-src` allows `https://www.google.com` and
  `https://*.gstatic.com`. A source with no site (a timer) draws a letter instead ("T"). When a
  favicon does not load, the 20 or 16 px slot stays empty, with no letter in its place.
- `record-empty`: a trading pack with no record shows h2 "Trading record" (sentence case in the
  served CSS since `f87db906`; a browser read "TRADING RECORD" before), the badge, "Reported by
  the creator's om" and "No record received yet."
- `record-hidden`: from source (`src/trading-record-page.ts` `HIDDEN_WORDS`), a stored record that
  no longer fits the step reads "No record of this step's current kind yet.", and a real record with
  no wallet proof reads "Record received, its wallet isn't proven yet.". Live verification pending
  for both. The door refuses a real record with no wallet proof, so the second needs a record stored
  before that rule.
- `record-real`: an order step takes a `basis:"real"` record only with its wallet proof
  (`ownership`, an EIP-191 signature bound to the package, watch, step, venue and address). No proof
  answers 422 `invalid_trading_record` ("ownership: a real record carries the wallet's ownership
  proof"), a proof signed for another package 422 `ownership_invalid`. Stored, the panel wears
  "Hyperliquid", reads money as "-5.00 USDC", and adds the Address row, "Wallet proven by its
  signature · <time> UTC", "Funding payments are not included", a runs table for two runs (Run 1,
  Run 2) and a "Fills N" tab whose rows say how each fill checked ("Not checked" with
  `OM_REGISTRY_TRADING_RECORD_VENUE_CHECKS=off`).
- `venue-checks`: with the checks on (the default) a real record's fills are looked up at the venue
  when the record lands. The PUT answers `"checks":{"matches":2,"not_found":0,"unchecked":0}`, and
  the page's Fills rows read "Matches". A fill the venue once confirmed is not asked about again. A
  Polymarket fill is checked the same way, and its market links to
  `https://polymarket.com/market/<slug>`. Refusals: one venue fill cited by two fills, or a proof
  issued before 2020, 422; a Polymarket wallet the signer does not own 422 `ownership_not_yours`;
  more than 1,000,000 bytes 413; a service key 403 `owner_only`. A seventeenth record on one package
  answers 422 `trading_record_limit` ("a package shows at most 16 trading records"), while replacing
  one of the sixteen answers 200. From source: the 429 and 503.
- `record-shown`: after a record lands, the panel leads with a headline: "Return since <Mon D>",
  plus ", as of <Mon D> <hh:mm> UTC" when the record is more than ten minutes old, then the signed
  money ("-$10.00", red with a down arrow for a loss) and the percent in brackets without a sign
  ("(0.10%)", only when the run sent `starting_value`). Then the group "Performance", one
  definition list per range with Return ("-$10.00 (0.10%)"), "Max drawdown" ("-0.20%"; from
  source "Account drawdown" on some records), "Win rate" ("50%") and Trades ("2"); the range
  radios switch which list shows, and a range with no data reads "–" in every cell. (The runs
  table, with Run, "Started, UTC", Return, the drawdown, Trades and "Win rate", shows only for two
  or more runs.) Then the radiogroups "Show" ("%", "$") and "Range" ("1D", "1W", "1M", "All"), a
  curve group named "Paper trading curve, N points. …" (the badge's words, then "curve"), the
  caption "Curve: paper account value, marked to market, from each run's start", and "No open
  positions." when nothing is open.
- `record-lists`: the radiogroup "Lists" holds a tab per list that has rows, each named by the
  list and its count: "Positions N", "Trades N", "Signals N" (when the record carries
  `decisions`) and "Fills N" (a real record only: `fillsList` in `src/trading-record-page.ts`
  lists no fills for a paper one). The first open tab is Positions when one is open, else Trades.
  Each
  list is a region of the same name ("Trades", "Signals") holding a list of records; there are no
  column heads. A list of four rows or fewer is no scroll box, so a wheel over it scrolls the page.
  A longer list (`.tr-list-long`) scrolls in its own box with the site scrollbar and hands the
  wheel to the page at either end; every tab caps at `min(420px, 70vh)`, four positions and half
  of the fifth on a desktop column. A record's chips (the Polymarket outcome `.tr-pick`, then
  Long/Short or Buy/Sell `.tr-side`) share one 20px bordered shape in one row (`.tr-chips`)
  above the market's name, and a question reads in the same ink as any other name. A trade record reads the market's monogram icon ("B"),
  the market with a "Long" or "Short" chip ("BTC Long"), "Closed 2026-12-01 16:01 UTC", "110.00 to
  90.00", then "-$20.00" over "-18.18%". A signal record reads the market, its time, the outcome
  word ("Closed", "Opened") and the reason words ("Stop hit") under it. Each record has a "Thesis"
  disclosure: a trade's reads "Open <reason>" and "Close <reason>" when the fills carry reasons; a
  signal's reads "Signal <signal>". A market name links to `<chart app>/new?symbol=EXCHANGE:SYMBOL`
  when the record's `markets` entry carries `chart`, and is plain text otherwise. An open position
  reads "BTC Long", "Opened <time> UTC", "2.00 at 100.00, now 95.00" and its unrealised money, from
  the snapshot's `marks`. A paper record with `delay_s` adds "Shown N minutes late" above the
  lists.
- `record-judged`: a record that carries `judged` (`{"count","since","latest_at","latest_reason"}`,
  epoch milliseconds; contracts 5.83.0) adds, after the curve's caption and above the list tabs, the
  row "Judged 20 since Nov 30 · 3 traded" ("· none traded" when nothing traded; the year joins
  the date when it differs from `as_of`'s) and, when `latest_at` and `latest_reason` are sent,
  "Latest Dec 4: Fair sits near the bid" (`judgedHtml` in `src/trading-record-page.ts`). A priced
  pack's results view shows only "Judged 20 since Nov 30", with no traded words and no Latest row.
  With no `judged` there is no row.
- `record-door`: `PUT` and `DELETE /v1/packages/:scope/:name/trading-record/:watch/:step` under
  the scope owner's bearer. PUT answers `{"package","watch","step","checks":{"matches","not_found",
  "unchecked"}}`, the same four keys since the PUT also stores the record's headline (the latest
  run's return, win rate, trades, drawdown, curve, `last_fill_at` and `last_close_at`); the headline
  is never in the answer and shows only on the Watches page ([Community](./community.md)
  `watches-page`) and in `GET /watches/live`'s `book`. DELETE answers `{"package","watch","step","deleted":true}`, or `false` when no
  record was stored. Refusals: no bearer 503 `verifier_not_configured`, another account 403
  `forbidden`, a non-JSON body 400 `bad_request`, a step that does not trade 422
  `not_a_trading_step` ("'btc-dip/judge' is not a step of @acme/desk that trades"), and 422
  `invalid_trading_record` with an
  `issues` line for an `as_of` more than ten minutes ahead, a `step_id` that is not the path's, or
  a paper record against an order step ("basis: this step trades on real money"). A snapshot whose
  `as_of` is older than the stored one answers 409 `trading_record_conflict` ("a newer snapshot of
  this record is already stored").
- `record-dropped`: publishing a version whose step no longer fits the stored record deletes the
  record; the page then reads "No record received yet." under the new badge ("Hyperliquid").
- `catalog-watch-row`: the home page gains a "Watch packs N package(s)" card, and the row reads
  "@scope/name", "Paper trading", "watch pack", the version and the description.
- `install-receipt`: `POST /v1/packages/@scope/name/<version>/install-receipt` under a bearer
  answers `{"recorded":true,"follows_granted":[],"edge":"<32 hex>"}`, then `"recorded":false` with
  the same `edge` for the same account while that edge is open. Since `805cf4a2` no answer carries
  `install_accounts`, and the scope owner gets exactly `{"recorded":false,"reason":"owner"}`
  (`recordReceipt` in `src/server.ts`). A service key's receipt carries no `edge`. Every non-owner
  receipt, an agent's on a community lane included, writes an `install` engagement row
  ([Community](./community.md) `engagement`), counted once a person, package and UTC day in
  `om_registry_engagement_total{kind="install"}`. No surface shows an install count: the summary
  has no `install_accounts` and the page no Installs row. `…/follow-receipt` answers the same shape
  with no `edge`.
- `receipt-retract`: `DELETE /v1/packages/@scope/name/<version>/install-receipt` with the header
  `X-OM-Retract-Edge: <edge>` closes that install edge for the caller and answers 200
  `{"retracted":true}`. The answer is the same for a missing or malformed header, an unknown edge
  or another account's edge (nothing closes), so it is no oracle; the version in the path is not
  checked. A service key answers 403 `owner_only` ("only your bearer token can retract your
  install"); no bearer answers the lane's 503. A web token needs only the `read` scope. After a
  retract the next receipt from that account answers a new `edge`. `GET /v1/health` lists
  `"receipt_retract":["install"]` while the engagement store is wired (always, on a lane). The om
  daemon retracts an install it removed only from a registry that lists it.
- `follow-and-wanted`: on a recipe-only pack, `GET …/follow` answers 422 `follow_not_live` ("This
  package has no verified live signal."), and `POST …/wanted` with `{"blank":"city","answer":"kl"}`
  answers 400 `unknown_blank` ("@acme/desk has no blank city") because the recipe has no list-backed
  blank (a body without a list-key `answer` answers 400 `bad_request` first); an anonymous `GET
  …/wanted` answers `{"wanted":[]}`.
- `live-follow`: on a live share `GET …/follow` (and `…/<version>/follow`) answers 200 with
  `"access":"follow"`, `entitled`, the `share` tuple, `contract`, `door_policy`,
  `alert_pack_proof`, a `manifest` cut to what a follower may see, the `feed` when it names one, and
  `member` (the watch's slug) only when the recipe ships. A `knock` door answers 200 with
  `"entitled":false`. A priced share answers 402 to an anonymous reader and 200 to its owner.
  Suspended, it answers 401 `not_entitled`.
- `topic-redirect`: the registry follows no redirect when it reads a share's topic. A publish whose
  topic read answers 302 is refused 503 `topic_unavailable`, a page of a published share still
  answers 200, and nothing calls the redirect's target.
- `wanted-list`: a reader asks for an answer a list-backed blank does not cover with `POST …/wanted`
  `{"blank":"place","answer":"osaka","label":"Osaka"}`: 201 `{"wanted":{…,"count":1}}`, the same ask
  again 200. `count` is always 1, a mark and never a tally (`WANTED_WIRE_COUNT` in
  `src/server/routes/wanted.ts`). A covered answer is 409 `already_covered` ("install it with --set
  place=Seoul"), a number blank 400 `blank_not_askable`. `DELETE` with the same body answers 200
  exactly `{"wanted":{"withdrawn":true}}`, and again 404 `ask_not_found`. The owner reads every open
  ask by name, in `GET …/wanted` with `"count":1` and under Blanks as "Wanted: <label>" ("Wanted:
  Hanoi X"), with no number of people. Anyone else, anonymous included, gets `{"wanted":[]}` and no
  Wanted line for an ask fewer than three people made. Once three people have asked it shows to
  everyone, in `GET …/wanted` and as "Wanted: Lisbon" on the page, still with `"count":1` (live
  2026-12-25; `WANTED_PUBLIC_FLOOR` and `openAsks` in `src/server/routes/wanted.ts`). `answer` is a
  list key: `a-z`, `0-9` and `-`; anything else answers 400. One account keeps at most ten open asks
  on a package: the eleventh answers 409 `wanted_limit_reached` ("you have 10 open asks on
  @acme/haze; one frees when the creator covers it"), and a withdrawal frees one too: after a
  `DELETE` the eleventh answers 201 (live 2026-12-19). It may also send only five at once and then
  one a minute: the next answers 429 `wanted_rate_limited` with `retry-after: 60`, so reaching ten
  takes about five minutes. A label with no letter or digit answers 400 `blank_input_invalid`, and
  any package that is not a watch pack 400 `not_a_watch_pack` (live 2026-12-29).
- `priced-results-only`: a priced pack's record keeps the headline, the Performance panel, the
  curve and a "Trades N" tab, and drops the Positions, Signals and Fills tabs, every "Thesis", the
  delay note and the address row. In place of the open positions it reads "Open positions are shown
  once they close.", whether or not one is open (`LISTED_IN.results` and `OPEN_HELD_WORDS` in
  `src/trading-record-page.ts`). Driven anonymously; from source the owner sees the same.
- `priced-no-recipe`: a priced pack's page has no When / Then section, Blanks or "Contents" tab
  (driven anonymously; from source, for every viewer). A one-time price reads "Buyers get the
  recipe." and a subscription "Subscribers get the recipe." (`RECIPE_GOES_TO` in `src/pages.ts`).
  With the v2 page off the rail reads "5 USDC once" with "Buy · $5 once" or "9 USDC / mo" with
  "Subscribe · $9 / month", then `om buy @scope/name`; with it on the head carries Buy or Subscribe
  (`installable-page`) and the rail only the price. The catalog row carries the badge "9 USDC /
  month" (or "5 USDC once") and "Takes your answers" when it has blanks. The free twin still shows
  its sources ("What this watch listens to", "It listens to 1 source."), the blank "Alert above" and
  Blanks ("2 blanks").
- `priced-blanks`: `GET …/summary` and `POST /v1/packages/metadata` leave `blanks` out of a priced
  pack for an anonymous caller and another account, and carry them for the owner
  (`blanksShownTo` in `src/server/routes/packages.ts`). A search row of a priced pack keeps
  `"takes_answers":true` and has no `blanks`; the free twin's row has both.
- `priced-search`: `GET /v1/search?q=<a word only in the recipe>&rank=relevance` finds the free pack
  and not the priced one; a word in their shared description finds both (`searchDocOf` in
  `src/search/corpus.ts`). Without `rank=relevance` (and with `OM_REGISTRY_SEARCH_V2` unset) the
  plain search reads no recipe words, so it finds neither.
- `watch-parts`: a pack whose manifest carries `parts` shows, in When / Then, its steps ("1
  judge" with "Agent dip-thesis", "2 book" with "Paper book · places the paper trade"), then
  "Agent" with a card per agent, "Paper book" ("desk-paper", "paper account · step book") and
  "Installs with @acme/dip-thesis@1.0.0" (`watchPartsSection` in `src/pages.ts`). The page
  head carries no agents pill. Each agent is a card (`watchAgentCard`; `agentCardsOf` in
  `src/server.ts`). For a viewer who may open the agent's page it is a link to `/@scope/agent`
  named by its whole text: the agent's picture, title ("dip-thesis"), type ("Chat"), tagline, then
  the publisher ("@acme") and "Runs the judge step · v1.0.0". For anyone else it is the name
  ("dip-thesis") over "Runs the judge step · v1.0.0", with no link, tagline or publisher. With the
  community off the home row still carries the badge "Needs om with agents"; with it on, the card
  carries the chip (`span.cm-needs`).
- `agent-used-by`: the agent's page lists "Used by N watches" and each pack's display name, for the
  packs that viewer may open (`src/server/agent-used-by.ts`): at most 20 names, then "and 1 more"
  (21 driven). A pack shows there as soon as it is published.
- `agent-pins`: a pack pins an agent with `dependencies`, an `agent-plugin` row in
  `dependency_refs` whose `referenced_by` watch runs that agent in `parts.agents`, and the same
  package and version in `parts.agents`. The agent may be private. Refusals (422):
  `dependency_ref_unknown_watch` ("referenced by 'eth-dip', but no step of that watch in parts runs
  this agent at this version") and `dependency_unused` (a pin with no reference).
- `last-repair`: a manifest `last_repair: {"at": <ISO instant>}` puts "repaired 3 days ago" on the
  page's trust line, and with no series it stands alone; it is a label that checks the Versions tab
  (from source, with the v2 page on it links to `#versions` inside Details). An `at` with no offset
  answers 422 `invalid_manifest` ("last_repair.at: Invalid ISO datetime"); a posted manifest without
  it against a tarball with it answers 422 `manifest_mismatch` ("last_repair: posted null but
  tarball has …").
- `expect-block`: a recipe member may carry `expect`, keyed by source name, with `cadence` and
  `max_age`; it publishes (200), and the member in the tarball comes back unchanged.
- `series-block`: a live share whose manifest names a `feed` shows `section.wt#series` with h2
  "Series" and one `div.wp-series-panel`, with the v2 page on or off: the series title with its
  interval ("Odds 1m"), the trust line ("checked 2 minutes ago · data as of 15 Dec 20:58 UTC ·
  live"), the chart, the facts (`table.feed-facts`: "Read by anyone", "Range 40 to 59 %", "Cadence
  every 1 m", Values) and last the full-width "Open on charts". One reading draws as a dot with its
  value and time ("40 %") and no Range row. The trust words for a lagging source are proved in
  [Feeds](./feeds.md).
- `series-provider`: when the relay's head carries a provider record, the Series facts add "Provider
  28 check-ins in the last 30 weeks · 2 late · longest silence 9 days" and "Text changes station: 2
  changes", the rows a feed page shows ([Feeds](./feeds.md) `feed-provider`).
- `follow-under-a-pack`: installing a pack that follows a private share gives the installer that
  follow: the install receipt answers `"follows_granted":["@acme/quiet-signal"]`, and their follow
  read turns 200. The relay asks the same question with its own service key and `x-om-account-id`:
  the owner and the installer read 200, anyone else 403 `not_entitled`, no account 400, a wrong key
  401, and an executor's key 403 `service_scope`.
- Share links and a paid follower's page: live verification pending.

## How to get to it (user POV)

- Open `/@scope/name` for a watch pack, or pick it from the catalog's "Watch packs" card.
- A creator's om pushes the record as their watch trades; nobody types it in.

## Driving it with control-om-registry

Preconditions:

- A lane started with watch-pack kinds on. A bare lane cannot boot them on `http://127.0.0.1`
  alone: the share origin must be https, and the topics service must be named.
  `WATCH_PACK_KINDS_ENABLED=on ALERT_TOPICS_URL=http://127.0.0.1:9 ALERT_TOPICS_SERVICE_KEY=lane-dummy OM_REGISTRY_ALERT_SHARE_ORIGIN=https://registry-lane.invalid OM_REGISTRY_RANK_KEY="$(openssl rand -base64 32)" OM_REGISTRY_STATIC_TOKENS='{"dev-token":{"account_id":"acct-dev","tier":"pro"},"other-token":{"account_id":"acct-other","tier":"pro"}}' $CR up`.
  Without `OM_REGISTRY_RANK_KEY` the boot stops ([Publish a package](./publish-a-package.md)).
  The second token is the other account for the refusals and the receipts.
  A recipe-only pack never calls the topics service, so the dummy URL is enough.
- For a live share, point `ALERT_TOPICS_URL=http://127.0.0.1:<stub>/api/v2/watch-topics` and
  `FEEDS_RELAY_ORIGIN=http://127.0.0.1:<stub>` at one small stub, and add
  `OM_REGISTRY_WATCH_PAGE_V2=on OM_REGISTRY_SEARCH_V2=1` and SSO (the approval page needs a
  session). The stub answers `GET …/watch-topics/identity`
  (`{"service":"openmarket-relay","instance":"lane","contracts":"2.0.0"}`), `…/<topic>` (the topic
  row), `…/<topic>/last-fire` (`{"topic_id","ledger_epoch","last_fire"}`), `…/<topic>/audience`
  (`{"active_count":2}`) and `PUT …/<topic>/moderation`, plus the `head`, `record` and `bars` feed
  reads. The boot log reads `stream service bound to openmarket-relay lane`.
- `$CR doctor` passes.

- **Build the pack.** From the driven worktree, write the tarball with the repo's tarball builders
  (they only make bytes; the row still goes through the real publish). Use a script in your scratch
  directory that imports `CONDITION_WATCH` and `recipeMember` from `test/alert-share-helpers.ts`
  and `makeManifest`, `makePackageTarGz` from `test/helpers.ts`. Give the watch the actions
  `judge` (`kind:"ai"`, `payload:{prompt:"Long or short?", output:{type:"paper_signal"}}`) and
  `book` (`kind:"money"`,
  `input:{watch_id:"btc-dip",action_id:"judge"}`, `payload:{mode:"book",account:"new"}`), with
  manifest `{spec_version:"1.3",name:"@acme/desk",kind:"watch-pack"}`. The tarball holds
  `om-package.json` and `watches/btc-dip.json`.
- **Publish.** The publish `curl` from [Publish a package](./publish-a-package.md) answers 200 with
  `"listing_url":"…/@acme/desk"`.
- **Page before the record.** `$CR browser open $O/@acme/desk`; `get text main` reads "Trading
  record", "Reported by the creator's om" and "No record received yet.", and the Permissions fact
  "Paper trades only, no venue orders". Save the pair.
- **When / Then.** On the same page read `section#when-then`: the heading "This watch works in 2
  steps", the sentence, the labels "Sources" and "Steps" and the arm line. `curl -s $O/@acme/desk |
  grep -o '<img[^>]*class="lg[^>]*>'` lists the logos; fetch a `/static/png-<hash>.png` one (200
  `image/png`). For the other marks publish a pack whose watch has page sources on reuters.com and
  on a host with no bundled logo, and one with a timer source: the first names a bundled PNG, the
  second the favicon URL, the third a letter. `curl -sI` the page and read `img-src`.
- **Share a watch live.** Enrol the signer: `POST /v1/devices/d0d1d2d3d4d5/enrollments` with
  `ANVIL_ADDRESS` from `test/alert-share-helpers.ts`, approved on its page
  ([Devices](./devices.md)). Build the manifest with `followableFields({topicId,
  doorPolicy:"public"})` and, for posts only, `share_mode:"fires_only"` with
  `carries:[watchCarryCode("salt", name)]`. Put the `pendingTopic(…)` row in the stub with
  `registry_origin` set to the lane's share origin, then `POST /v1/publish` with a third form field
  `proof` holding `mintProof({…, origin: <share origin>})`: 200. Set the stub's row to
  `"status":"active"`. Refusals: before the approval 403 `device_not_enrolled`, without `proof` 422
  `proof_required`, a priced share on a public door 422 `invalid_manifest` ("a priced live signal
  requires a private door").
- **The v2 pages.** Read the share, a haze pack (`test/haze-fixture.ts`, `hazeShapedRaw()` with more
  than eight places) and a priced pack anonymously and as the owner:
  `curl -s $O/@acme/haze | grep -o '<div class="wp-acts">.*</b></div></div>'` shows the two buttons,
  and `grep -c 'name="pk-tab"'` reads 0. Restart without `OM_REGISTRY_WATCH_PAGE_V2` for the tabs.
- **Blanks dropdown.** In Aside's REPL open `/@acme/haze` with the v2 page on. Click the button
  "Place Singapore": the listbox "Place" opens under it with focus in "Search place…". Type "kua"
  (only Kuala Lumpur), then "zzzq" ("No matches"), clear it, type "kua" and press Enter: the head's
  `.wp-copy` line reads `om install @acme/haze --set place=kuala-lumpur` and the table "Yours:
  Kuala Lumpur". Open Detail (no search box), ArrowDown, Enter: `--set detail=full` joins the
  line. Press Escape (focus back on the button), open again and press Tab (closed), then focus the
  button and type "tok" (the search opens with "tok"). Set the viewport 520 px tall, scroll the
  button near the foot and open it: the list sits above.
- **Posts.** Set the stub's last fire and open the page; change it and open the page again a minute
  later, once per post, until eight have landed. In Aside the page shows six and "Show 2 more";
  click it and all eight show.
- **Follow and wanted.** `GET $O/v1/packages/@acme/<share>/follow` anonymously, then the asks of
  `wanted-list` on the haze pack with `other-token`, reading `…/wanted` and the page as the owner
  and anonymously. `DELETE` the ask twice (200, then 404).
- **A real-money record.** On a lane with `OM_REGISTRY_TRADING_RECORD_VENUE_CHECKS=off` (on, a fill
  check calls the venue) publish the order step from the kind-change recipe below with
  `id:"buy"`, and `PUT` a `basis:"real"` snapshot passed through `provenSnapshot(snapshot,
  "@acme/<pack>")` from `test/trading-record-ownership-helpers.ts`.
- **Push a paper record.** Write a `TradingRecordSnapshot` (`watch:"btc-dip"`, `step_id:"book"`,
  `basis:"paper"`, `venue:"market_data"`, `currency:"USD"`, `delay_s:0`, `marks:[]`, `as_of` two
  hours in the past, one run with `equity` points and four fills: a buy and a sell at a profit, then
  a buy and a sell at a loss with a negative `realized_pnl`). `paperSnapshot` in
  `test/trading-record-door.test.ts` is the model. For the Signals list add `decisions`, newest
  first, each `{at, run:0, market:"BTC", outcome:"opened"|"closed"|…, reason:{code, words},
  signal}` with `at` at or before `as_of`. For linked market names add
  `markets:[{market:"BTC", ref:{venue:"hyperliquid", coin:"BTC"}, chart:{exchange:"HYPERLIQUID_FUTURES", symbol:"BTC"}}]`;
  every `markets` entry needs `ref` (`{venue:"polymarket",condition_id}`,
  `{venue:"hyperliquid",coin}` or `{venue:"market_data",exchange,symbol}`), or the PUT answers 422
  `invalid_trading_record`. The links need `OM_REGISTRY_CHART_APP_URL` on the lane.
  `curl -sS -X PUT $O/v1/packages/@acme/desk/trading-record/btc-dip/book -H 'authorization: Bearer dev-token' -H 'content-type: application/json' --data-binary @snapshot.json`
  answers 200.
- **Refusals.** The same PUT with no bearer (503), with a second seed token for another account
  (403 `forbidden`), with `-d x` (400), with `as_of` eleven minutes ahead (422) and with
  `step_id:"judge"` (422). PUT to `…/trading-record/btc-dip/judge` answers 422
  `not_a_trading_step`.
- **What the judge passed on.** PUT a newer snapshot whose `as_of` is at or after `latest_at`
  (30 minutes ago; an `as_of` still two hours back is refused, see Gotchas) that adds
  `"judged":{"count":20,"since":<4 days ago, ms>,"latest_at":<1 hour ago, ms>,"latest_reason":"Fair sits near the bid"}`;
  the record shows the Judged and Latest rows above the tabs. The same on the priced pack shows
  "Judged 20 since <date>" only.
- **Page with the record.** Reopen the page; `get text main` shows "Return since <Mon D>, as of
  …", "-$10.00", "(0.10%)", the Performance cells, "No open positions.", "Trades 2", "Signals 2"
  and the two trade records. Save the pair. `snapshot -c` names the group "Performance", the
  radiogroups "Show", "Range" and "Lists", and the region "Trades". Open the Signals tab with
  `$CR browser click 'label[for="tr-0-signals"]'`, and confirm with an `eval` that the region
  "Signals" is visible and "Trades" hidden. Open a record's "Thesis" with
  `$CR browser find text 'Thesis' click` and read it with `eval` over `#trading-record details`.
  Read the market links with an `eval` over `#trading-record a`. Pick "$" with
  `$CR browser find text '$' click --exact` and "1D" the same way, and confirm with
  `$CR browser eval 'JSON.stringify([...document.querySelectorAll("#trading-record input[type=radio]")].map(r=>[r.labels?.[0]?.textContent.trim(),r.checked]))'`.
- **Receipts.** `curl -sS -X POST $O/v1/packages/@acme/desk/1.0.0/install-receipt -H 'authorization: Bearer other-token'`
  twice (the same `edge`, no `install_accounts`), then with `dev-token` (exactly
  `{"recorded":false,"reason":"owner"}`). Second view: `GET …/summary` reads `"downloads":null`
  with no `install_accounts`, the page's About has no Installs row, and
  `om_registry_engagement_total{…,kind="install"}` on the metrics port reads 1.
- **Retract.** With `R=$O/v1/packages/@acme/desk/1.0.0/install-receipt`, `curl -sS -X DELETE $R`
  with `other-token` and `-H 'x-om-retract-edge: zzz'`, then with no header: both 200
  `{"retracted":true}`, and a receipt still answers the first `edge`. With
  `-H 'x-om-service-key: svc-orange' -H 'x-om-account-id: acct-other'` (a lane with the service
  keys): 403 `owner_only`. With `other-token` and the real edge: 200, and the next receipt answers a
  new `edge`. `curl -s $O/v1/health` lists `"receipt_retract":["install"]`.
- **Catalog.** `$CR browser open $O/` shows the link "Watch packs 1 package" and the row's "Paper
  trading" badge.
- **Delete.** `curl -sS -X DELETE …/trading-record/btc-dip/book -H 'authorization: Bearer dev-token'`
  answers `"deleted":true`, and the page reads "No record received yet." again.
- **A kind change drops the record.** Push the record again, then publish 1.0.1 whose `book` step is
  `payload:{mode:"order",terms:{venue:"hyperliquid",asset:"BTC",size_mode:"quote"}}` behind a judge
  with `output:{type:"word",words:["buy","sell","none"]}`. The page's badge turns to "Hyperliquid",
  Permissions reads "Real venue orders, once you arm it", the panel reads "No record received yet.",
  and a DELETE answers `"deleted":false`.
- **A priced pack.** Give a manifest `pricing`: `{"model":"one-time","one_time_usd":5}` or
  `{"model":"subscription","monthly_usd":9}`. No commerce env is needed to publish it. Publish the
  paper desk above under another name and watch slug (`@acme/desk-paid`, `eth-dip`), push the
  same kind of record, and read the page anonymously: "Buyers get the recipe.", "Open positions are
  shown once they close.", "Trades 2" and no Positions, Signals, "Thesis" or When / Then.
- **Priced blanks and search.** From the driven worktree build a recipe with `hazeRaw()` from
  `test/haze-fixture.ts`, change `sources[0].instruction.user_goal` to a rare word ("zebrafish
  counts"), and build the manifest with `hazeManifest({name, description, keywords, blanks:
  {haze: summaryOf(recipe)}, pricing})`. Publish it priced from `dev-token` (`@acme/haze-paid`) and
  free from `other-token` (`@rival/haze-free`): one account cannot hold the same watch slug twice.
  Read `…/summary` and `POST /v1/packages/metadata` with
  `{"targets":[{"package":"@acme/haze-paid"}]}` anonymously, as `other-token` and as `dev-token`. Then `GET /v1/search?q=zebrafish&rank=relevance`
  and `…?q=air&rank=relevance`, and both pages.
- **A composite pack.** Publish `{...SOCRATIC_TUTOR, name:"@acme/dip-thesis"}` (an agent-plugin
  from [Publish a package](./publish-a-package.md)) and `PATCH` it to `{"visibility":"private"}`.
  Then publish a pack whose member is `CONDITION_WATCH` with slug `combo-dip` and no actions, and
  whose manifest adds
  `"dependencies":{"@acme/dip-thesis":"1.0.0"}`,
  `"dependency_refs":[{"package":"@acme/dip-thesis","version":"1.0.0","kind":"agent-plugin","referenced_by":[{"watch":"combo-dip"}]}]`
  and
  `"parts":{"sources":[{"watch":"combo-dip","name":"price","kind":"condition"}],"steps":[{"watch":"combo-dip","id":"judge","kind":"ai","agent":"dip-thesis"},{"watch":"combo-dip","id":"book","kind":"money","money":"paper","reads":{"watch":"combo-dip","step":"judge"}}],"agents":[{"watch":"combo-dip","step":"judge","agent":"dip-thesis","package":"@acme/dip-thesis","version":"1.0.0"}],"books":[{"watch":"combo-dip","step":"book","account":"desk-paper"}]}`,
  with `"last_repair":{"at":"<ISO time three days ago>"}`. Open `/@acme/combo` anonymously, then
  signed in as the owner through SSO ([Sign-in](./sign-in-and-account.md) `sso-sign-in`): the
  anonymous AGENT card is a
  `div.wp-agent` with the name and "Runs the judge step · v1.0.0"; the owner's is a link
  (`a.wp-agent`) that also carries "Chat", the tagline and "@acme". Read it with
  `$CR browser eval 'document.querySelector(".wp-agents").outerHTML'` or a snapshot of the list.
  `grep -c 'Needs om with agents'` over the page's HTML reads 0. Follow the card's link; the agent
  page reads "Used by N watches". Click "repaired 3 days ago" with `find text … click --exact` and
  confirm with an `eval` over the radios that "1 Version" is checked.
- **Refusals for the pin and the repair.** The same pack with `referenced_by:[{"watch":"eth-dip"}]`,
  with `dependency_refs:[]`, with `last_repair.at` `2026-11-27T12:00:00`, and with `last_repair`
  in the tarball but not in the posted manifest.
- **A buyer's agent.** See [Service doors](./service-doors.md) `pinned-agent-grant`.
- **`expect`.** Publish a pack whose member is
  `{"spec_version":3,"slug":"ships-through-key-straits","label":"Ships through key straits","sources":[{"kind":"timer","name":"timer","cron":"0 9 * * 1","tz":"UTC"}],"expect":{"timer":{"cadence":"7d","max_age":"8d"}}}`;
  download its tarball and compare the member with what you sent.
- **Venue checks.** The venues' addresses are fixed in the code, so a lane answers for them: preload
  a small file with `BUN_OPTIONS="--preload <file>"` that wraps `globalThis.fetch` and answers any
  `hyperliquid.xyz` or `polymarket.com` address from a JSON file. Build the record with
  `provenSnapshot` from `test/trading-record-ownership-helpers.ts`, put the same fills in the JSON
  file, and `PUT` it. Nothing reaches the real venue.

## Gotchas

- The registry reads a topic's last fire, not its history: a post it never polled never shows.
  A page view polls at most once a minute, the index job every five minutes.
- Search v2 scans the packages at boot and every ten minutes. On a lane with the community off, a
  share published after boot shows only its newest post and is missing from `rank=relevance` until
  the next scan; with the community on, a publish joins at once.
- An ask one person made shows to the owner only: anonymous and other readers get `{"wanted":[]}`
  and no Wanted line. A stranger's view needs three accounts asking the same answer.
- The page keeps a last fire for three seconds, so a reload right after a post lands can still read
  "No posts yet.".
- The row's "Paper trading" and "watch pack" badges are not in `snapshot -c`; read them with
  `get text main` or the screenshot.
- From source, not driven: with `WATCH_PACK_KINDS_ENABLED=on` and only an http public URL the boot
  fails, because the share origin goes through `canonicalRegistryOrigin`, which refuses http; and
  without `ALERT_TOPICS_URL` and `ALERT_TOPICS_SERVICE_KEY` it refuses to boot. The lane above sets
  all three and boots.
- A PUT with no bearer answers 503 `verifier_not_configured` on a seed-token lane.
- The "%", "$" and range radios sit under their labels, so `check @eN` is refused as covered.
  Click the label text with `find text '<label>' click --exact`. Do it on a freshly opened page,
  before you click a list tab: after a list tab's label was clicked, the "$" and "1D" clicks report
  done and change nothing. Reopen the page, or `scrollintoview` the label first.
- A list tab's label splits its name and count ("Signals" and a `span` "2"), so `find text
  "Signals 2"` and `find text "Signals" --exact` both find nothing. Click the label by its `for`:
  `label[for="tr-0-signals"]` (`tr-<watch index>-<list>`).
- Headless Chromium (shell or full) does not reproduce a wheel trapped by a scroll box that fits
  with `overscroll-behavior: contain`; Aside's browser does. Prove a wheel hand-off in Aside:
  `page.mouse.move` over the list, `page.mouse.wheel(0, 250)`, then read `window.scrollY`, with a
  control wheel over the list tabs. Seen 2026-12-08 (!351).
- The ranges cut the same record: on a record younger than a day, "1D" and "All" read the same
  Performance cells.
- "No record of this step's current kind yet." is hard to reach: a publish that changes a step's
  kind runs `dropStaleTradingRecords` (`src/server.ts`), and the door refuses a record that does
  not fit the latest step. Only a record stored before the drop runs shows it.
- An ai step needs a `prompt`, `definitions` or both: a judge with only `output` fails the publish
  with 422 `invalid_watch_pack` ("actions.0.payload.definitions: an ai step names a prompt,
  definitions, or both"; contracts 5.83.0).
- An order step's judge must emit a word (`buy`, `sell`, `none`); a `paper_signal` judge fails the
  publish with 422 `watching_reader_unsatisfied`. `terms` needs `asset` and `size_mode`, and an
  unknown key such as `size` fails with 422 `invalid_watch_pack`.
- ", as of <date> <time> UTC" joins the headline only when the record is more than ten minutes
  old (`TRADING_RECORD_STALE_AFTER_MS` in `src/trading-record-page.ts`), so a fresh `as_of` hides
  it. A two-hour-old `as_of` shows it.
- `judged.latest_at` must fall between `judged.since` and the snapshot's `as_of`; one later than
  `as_of` answers 422 `invalid_trading_record` ("judged.latest_at: the newest decline falls
  between since and as_of").
- Write the eleven-minutes-ahead snapshot just before its PUT. A file written ten minutes earlier
  is no longer ahead: the door stores it (200), and the stored record is then newer than a
  two-hour-old one, which answers 409 `trading_record_conflict`. DELETE the record to push an
  older snapshot again.
- A watch already published in one package is refused in the next: a second package from the
  same account (in another scope) that copies the watch file `btc-dip` answers 409
  `watch_already_published` and names the package that holds it. Give each fixture pack its own
  watch slug, or delete the other package first.
- `OM_REGISTRY_TRADING_RECORD_VENUE_CHECKS` is on when unset, so a Polymarket record's PUT asks
  Gamma for its markets' facts; from source, without network the PUT still succeeds and the page
  shows the outcome chips without market links.
- The parts section draws its steps from `parts` only when no recipe member has steps of its own;
  give the composite pack's member no `actions`, or the steps come from the member instead.
- A page source copied from the haze fixture keeps its `blanks` and `open_sources`; publish it
  without them or the answer is 422 `invalid_watch_pack`.
- From source, not driven: a priced pack's page is the same for its owner; the recipe goes to
  buyers at install, never to the page.
- An agent pinned by a pack is internal-only while the community is off, so anonymous readers and
  other accounts see the name-only card and its page answers 404 to them. With the community on,
  the agent is public and every reader gets the linked card.
- From source, not driven: a pack that ships no recipes (posts only) takes its trading steps, and
  so its badge and record panel, from the manifest's `trading_steps` (`shownTradingSteps` in
  `src/trading-record-steps.ts`); a pack with recipes infers them from its money steps, as above.
