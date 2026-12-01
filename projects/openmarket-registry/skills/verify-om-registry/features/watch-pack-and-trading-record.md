# Watch pack page and trading record

A watch pack's page shows its watches: the market rules it watches, the steps each one runs, and
for a watch whose steps trade, a "Trading record" section. The creator's om pushes the record, and
the page draws it as an account curve with a performance panel per range, then scrolling lists of
open positions, closed trades with their profit or loss, the signals behind them and the fills. The catalog lists watch packs under their own "Watch packs" card,
with a badge naming the account a trading pack uses.

Last verified 2026-12-02 on openmarket-registry `afb1b7c4` (fresh detached worktree, Bun 1.3.14,
lane 18150 with seed tokens `dev-token` and `other-token`, watch-pack kinds on with a dummy topics
service, an https share origin and `OM_REGISTRY_CHART_APP_URL`). Scope: a recipe-only watch pack
with a paper `book` step published through the real route, its page before and after a paper
record with a win, a loss, two signals and a `markets` entry with a chart, the performance panel,
the "Trades" and "Signals" list tabs, the market links to the chart app, the "$" view and the 1D
range, a "Thesis" disclosure, the record door's refusals including the stale-snapshot conflict, the
record's delete, a v1.0.1 that turns the step into a Hyperliquid order, the catalog card and row,
install and follow receipts, and the follow and wanted refusals. Limitations: no followable or shared pack (that needs a device proof, the topics
service and the relay), no real-money record (that needs a signed wallet proof and venue access),
no Polymarket record and no record with two or more runs, so the "Record received, its wallet
isn't proven yet." states, the "Positions" and "Fills" tabs, the runs table, the Polymarket icons,
outcome chips and market links were not seen; "No record of this step's current kind yet." was not reachable (see
Gotchas); "Open on charts" was not pressed.

## Sub-features

- `watch-page`: breadcrumb "@scope / name", the pack name, its account badge ("Paper account"),
  radios "Overview", "N Version(s)" and "Contents", then SOURCES ("1 market rule", the rule) and
  STEPS ("2 steps · 1 chain"). The Watch pack card's Permissions fact reads "Paper trades only, no
  venue orders" for paper steps and "Real venue orders, once you arm it" for an order step.
- `record-empty`: a trading pack with no record shows h2 "TRADING RECORD", the badge, "Reported by
  the creator's om" and "No record received yet."
- `record-hidden`: from source (`src/trading-record-page.ts` `HIDDEN_WORDS`), a stored record that
  no longer fits the step reads "No record of this step's current kind yet.", and a real record
  with no wallet proof reads "Record received, its wallet isn't proven yet.". Live verification
  pending for both.
- `record-shown`: after a record lands, the panel leads with a headline: "Return since <Mon D>",
  plus ", as of <Mon D> <hh:mm> UTC" when the record is more than ten minutes old, then the signed
  money ("-$10.00", red with a down arrow for a loss) and the percent in brackets without a sign
  ("(0.10%)", only when the run sent `starting_value`). Then the group "Performance", one
  definition list per range with Return ("-$10.00 (0.10%)"), "Max drawdown" ("-0.20%"; from
  source "Account drawdown" on some records), "Win rate" ("50%") and Trades ("2"); the range
  radios switch which list shows, and a range with no data reads "–" in every cell. (The runs
  table, with Run, "Started, UTC", Return, the drawdown, Trades and "Win rate", shows only for two
  or more runs.) Then the radiogroups "Show" ("%", "$") and "Range" ("1D", "1W", "1M", "All"), a
  curve group named "Paper account curve, N points. …", the caption "Curve: paper account value,
  marked to market, from each run's start", and "No open positions." when nothing is open.
- `record-lists`: the radiogroup "Lists" holds a tab per list that has rows, each named by the
  list and its count: "Positions N", "Trades N", "Signals N" (when the record carries
  `decisions`) and "Fills N". The first open tab is Positions when one is open, else Trades. Each
  list is a region of the same name ("Trades", "Signals") holding a list of records that scrolls in
  its own box; there are no column heads. A trade record reads the market's monogram icon ("B"),
  the market with a "Long" or "Short" chip ("BTC Long"), "Closed 2026-12-01 16:01 UTC", "110.00 to
  90.00", then "-$20.00" over "-18.18%". A signal record reads the market, its time, the outcome
  word ("Closed", "Opened") and the reason words ("Stop hit") under it. Each record has a "Thesis"
  disclosure: a trade's reads "Open <reason>" and "Close <reason>" when the fills carry reasons; a
  signal's reads "Signal <signal>". A market name links to `<chart app>/new?symbol=EXCHANGE:SYMBOL`
  when the record's `markets` entry carries `chart`, and is plain text otherwise. From source, a
  position reads "2.00 at 50.00, now 45.00", and a delayed paper record adds "Shown N minutes
  late." after "No open positions."
- `record-door`: `PUT` and `DELETE /v1/packages/:scope/:name/trading-record/:watch/:step` under
  the scope owner's bearer. PUT answers `{"package","watch","step","checks":{"matches","not_found",
  "unchecked"}}`; DELETE answers `{"package","watch","step","deleted":true}`, or `false` when no
  record was stored. Refusals: no bearer 503 `verifier_not_configured`, another account 403
  `forbidden`, a non-JSON body 400 `bad_request`, and 422 `invalid_trading_record` with an
  `issues` line for an `as_of` more than ten minutes ahead, a `step_id` that is not the path's, or
  a paper record against an order step ("basis: this step trades on real money"). A snapshot whose
  `as_of` is older than the stored one answers 409 `trading_record_conflict` ("a newer snapshot of
  this record is already stored").
- `record-dropped`: publishing a version whose step no longer fits the stored record deletes the
  record; the page then reads "No record received yet." under the new badge ("Hyperliquid").
- `catalog-watch-row`: the home page gains a "Watch packs N package(s)" card, and the row reads
  "@scope/name", "Paper account", "watch pack", the version and the description.
- `install-receipt`: `POST /v1/packages/@scope/name/<version>/install-receipt` under a bearer
  answers `{"recorded":true,"install_accounts":1,"follows_granted":[]}`, then `"recorded":false`
  for the same account, and `{"recorded":false,"reason":"owner",…}` for the scope owner. The
  summary's `install_accounts` and the page's Installs row read 1. `…/follow-receipt` answers the
  same shape without raising the count.
- `follow-and-wanted`: on a recipe-only pack, `GET …/follow` answers 422 `follow_not_live` ("This
  package has no verified live signal."), and `POST …/wanted` with `{"blank":"city","answer":"kl"}`
  answers 400 `unknown_blank` ("@acme/desk has no blank city") because the recipe has no list-backed
  blank (a body without a list-key `answer` answers 400 `bad_request` first); an anonymous `GET
  …/wanted` answers `{"wanted":[]}`.
- Real-money records, followable packs, share links and a wanted list: live verification pending.

## How to get to it (user POV)

- Open `/@scope/name` for a watch pack, or pick it from the catalog's "Watch packs" card.
- A creator's om pushes the record as their watch trades; nobody types it in.

## Driving it with control-om-registry

Preconditions:

- A lane started with watch-pack kinds on. A bare lane cannot boot them on `http://127.0.0.1`
  alone: the share origin must be https, and the topics service must be named.
  `WATCH_PACK_KINDS_ENABLED=on ALERT_TOPICS_URL=http://127.0.0.1:9 ALERT_TOPICS_SERVICE_KEY=lane-dummy OM_REGISTRY_ALERT_SHARE_ORIGIN=https://registry-lane.invalid OM_REGISTRY_STATIC_TOKENS='{"dev-token":{"account_id":"acct-dev","tier":"pro"},"other-token":{"account_id":"acct-other","tier":"pro"}}' $CR up`.
  The second token is the other account for the refusals and the receipts.
  A recipe-only pack never calls the topics service, so the dummy URL is enough.
- `$CR doctor` passes.

- **Build the pack.** From the driven worktree, write the tarball with the repo's tarball builders
  (they only make bytes; the row still goes through the real publish). Use a script in your scratch
  directory that imports `CONDITION_WATCH` and `recipeMember` from `test/alert-share-helpers.ts`
  and `makeManifest`, `makePackageTarGz` from `test/helpers.ts`. Give the watch the actions
  `judge` (`kind:"ai"`, `payload.output.type:"paper_signal"`) and `book` (`kind:"money"`,
  `input:{watch_id:"btc-dip",action_id:"judge"}`, `payload:{mode:"book",account:"new"}`), with
  manifest `{spec_version:"1.3",name:"@acme/desk",kind:"watch-pack"}`. The tarball holds
  `om-package.json` and `watches/btc-dip.json`.
- **Publish.** The publish `curl` from [Publish a package](./publish-a-package.md) answers 200 with
  `"listing_url":"…/@acme/desk"`.
- **Page before the record.** `$CR browser open $O/@acme/desk`; `get text main` reads "TRADING
  RECORD", "Reported by the creator's om" and "No record received yet.", and the Permissions fact
  "Paper trades only, no venue orders". Save the pair.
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
  `step_id:"judge"` (422).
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
  twice, then with `dev-token`. Second view: `GET …/summary` reads `"install_accounts":1`.
- **Catalog.** `$CR browser open $O/` shows the link "Watch packs 1 package" and the row's "Paper
  account" badge.
- **Delete.** `curl -sS -X DELETE …/trading-record/btc-dip/book -H 'authorization: Bearer dev-token'`
  answers `"deleted":true`, and the page reads "No record received yet." again.
- **A kind change drops the record.** Push the record again, then publish 1.0.1 whose `book` step is
  `payload:{mode:"order",terms:{venue:"hyperliquid",asset:"BTC",size_mode:"quote"}}` behind a judge
  with `output:{type:"word",words:["buy","sell","none"]}`. The page's badge turns to "Hyperliquid",
  Permissions reads "Real venue orders, once you arm it", the panel reads "No record received yet.",
  and a DELETE answers `"deleted":false`.

## Gotchas

- The row's "Paper account" and "watch pack" badges are not in `snapshot -c`; read them with
  `get text main` or the screenshot.
- From source, not driven: with `WATCH_PACK_KINDS_ENABLED=on` and only an http public URL the boot
  fails, because the share origin goes through `canonicalRegistryOrigin`, which refuses http; and
  without `ALERT_TOPICS_URL` and `ALERT_TOPICS_SERVICE_KEY` it refuses to boot. The lane above sets
  all three and boots.
- A PUT with no bearer answers 503 `verifier_not_configured` on a seed-token lane.
- The "%", "$" and range radios sit under their labels, so `check @eN` is refused as covered.
  Click the label text with `find text '<label>' click --exact`.
- A list tab's label splits its name and count ("Signals" and a `span` "2"), so `find text
  "Signals 2"` and `find text "Signals" --exact` both find nothing. Click the label by its `for`:
  `label[for="tr-0-signals"]` (`tr-<watch index>-<list>`).
- The ranges cut the same record: on a record younger than a day, "1D" and "All" read the same
  Performance cells.
- "No record of this step's current kind yet." is hard to reach: a publish that changes a step's
  kind runs `dropStaleTradingRecords` (`src/server.ts`), and the door refuses a record that does
  not fit the latest step. Only a record stored before the drop runs shows it.
- An order step's judge must emit a word (`buy`, `sell`, `none`); a `paper_signal` judge fails the
  publish with 422 `watching_reader_unsatisfied`. `terms` needs `asset` and `size_mode`, and an
  unknown key such as `size` fails with 422 `invalid_watch_pack`.
- ", as of <date> <time> UTC" joins the headline only when the record is more than ten minutes
  old (`TRADING_RECORD_STALE_AFTER_MS` in `src/trading-record-page.ts`), so a fresh `as_of` hides
  it. A two-hour-old `as_of` shows it.
- Write the eleven-minutes-ahead snapshot just before its PUT. A file written ten minutes earlier
  is no longer ahead: the door stores it (200), and the stored record is then newer than a
  two-hour-old one, which answers 409 `trading_record_conflict`. DELETE the record to push an
  older snapshot again.
- A watch already published in one package is refused in the next: a second package from the
  same account (in another scope) that copies the watch file `btc-dip` answers 409
  `watch_already_published` and names the package that holds it. Give each fixture pack its own
  watch slug, or delete the other package first.
- From source, not driven: `OM_REGISTRY_TRADING_RECORD_VENUE_CHECKS` is on when unset, so a
  Polymarket record's PUT asks Gamma for its markets' facts; without network the PUT still
  succeeds and the page shows the outcome chips without market links.
- From source, not driven: a pack that ships no recipes (posts only) takes its trading steps, and
  so its badge and record panel, from the manifest's `trading_steps` (`shownTradingSteps` in
  `src/trading-record-steps.ts`); a pack with recipes infers them from its money steps, as above.
