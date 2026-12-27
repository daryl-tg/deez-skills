# Paper trading accounts

*Re-driven 2026-12-28 (nightly), tree `afc721de1` (origin/main, v0.513.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`) with a scripted OpenAI-compatible model on 18121. **First live proof of `paper-judge-skip` (#2882)**, both reasons. Also `create` with and without `--yes`, `ls`, `show`, `set`, `paper_signal_invalid`, a hand lot at the ask, `log`, `digest`, the `digest-set` refusal, `close` (`queued: true`) and `reset --yes` (`generation 1`, cash 1000, no lots). Not re-driven: `give`, the ticket cap, the Paper tab. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261228/r1/` (`cli/04-paper.txt`, `cli/07-judge-skip.txt`, `cli/19-ended.txt`).*

*Re-driven 2026-12-22 (nightly), tree `84ba691c6` (origin/main, v0.512.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`). The whole recipe: `create` with and without `--yes`, `set`, the ticket cap, two hand lots, a `close` (`queued on the desk (paper-hand-…); the lot was paper-desk-…'s`, then `log --outcome closed` with the P&L), `digest`, a stored `digest-set`, `give` before and after the arm, a `reset`, and the Paper tab. A book step fed by `event push` booked a lot only once the row text carried `"op":"open"`. New gap: after a `reset` a closed decision loses its market (see Gotchas). Not driven: `reset-all`, `paper_give_step_ambiguous`, a judge-fed chain. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261222/r1/` (`cli/30-*` to `cli/40-*`, `cli/70-*` to `cli/76-*`, `cli/p*`, `03-paper.png`).*

*Re-driven 2026-12-05 (nightly), tree `33df98e9cb` (origin/main, v0.508.1+internal), guest lane on 18156 through `bootstrap.internal.ts`. First live proof of #2915 (`paper-give`): `paper create vom-give` and `vom-other`, a hand lot on `vom-give` (`paper open … --signal '{"market":{"venue":"hyperliquid","coin":"BTC"},"side":"long","limit_price":200000,"exit":{"max_hold_secs":7200}}'`, filled at 49471, owner `paper-desk-<uuid>`), and two imported watches `book-give` and `book-other`, each with one `book` step on its own account. `paper give vom-give <lot> --watch book-give` without `--yes` exit 2 `confirmation_required`; before the arm `paper_give_no_book_step` (`book-give has no enabled book step on vom-give`, hint `… and is armed`); `--watch book-other` the same refusal; `--watch nope-watch` `watch_not_found`; after `watch arm book-give --yes`, an unknown lot `paper_lot_unknown` (`vom-give holds no lot pl_nope`), the give `lot <id> on vom-give is now book-give's (step book)`, and a second give `paper_lot_not_desks` (`… belongs to book-give, not the desk`, hint `Only a hand-opened or adopted lot can be given.`). `paper show` then read `owner_watch_id` and `opened_by_watch_id` `book-give`, and the dashboard Paper tab (through Aside) listed the lot and its `opened` decision under Watch `book-give`. Over MCP stdio `paper_lot_give` (input `account`, `lot_id`, `watch`) opened an approval card (`approval_pending`), denied with `om deny`. Not driven: `paper_give_step_ambiguous`, `paper_give_market_held`, the book step closing the given lot. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261205/r1/` (`g-paper-*.txt`, `g-give-*.txt`, `paper-tab.png`, `g-mcp-full-2.json`).*

*Re-driven 2026-12-04 (nightly), tree `f72a2c13b9` (origin/main, v0.508.1+internal), bare lane on 18154 through `bootstrap.internal.ts`. Since #2898 the entry cap reads per UTC day everywhere: `paper create vom-desk --entries 6 --yes --format text` and `paper show` print `Rules: ticket $25.00 (cap $50.00), 6 entries a UTC day, $250.00 open, one position per market`, and `paper set vom-desk --entries 5 --yes` prints `Paper vom-desk: ticket $25.00, 5 entries a UTC day, $250.00 open` (live). Source only: #2906 lifts the late fence on model-run watches, and #2882's `{"skip":…}` answer. Not driven: everything else.*

*Re-driven 2026-12-03 (nightly), tree `ea78ecf6a4` (origin/main, v0.505.0+internal), guest lane on 18152 through `bootstrap.internal.ts`. First live proof of #2849 (`paper-mark-to-market`): `paper create vom-curve --cash 1000 --yes`, one hand lot (`paper open vom-curve --yes --signal '{"market":{"venue":"hyperliquid","coin":"BTC"},"side":"long","limit_price":200000,"exit":{"max_hold_secs":7200}}'`, `queued: true`, `desk: on`, cash $974.99); `paper_equity_samples` held one row at the fill (19:23:11Z, mark 59707.5) and a second at 19:28:11Z (mark 59717.5, equity 999.995) with no new decision. Also re-driven: `paper create vom-book` for the share dry runs. The dev-only source passage is retired (the fence was removed by 818a13e591). Source only: the stalled settle's payout. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261203/r1/` (`cli/mtm-*`).*

*Re-driven 2026-12-02 (nightly), tree `3d72c81c6f` (origin/main, v0.501.0+internal), guest lane on 18152 through `bootstrap.internal.ts`. First live proofs of #2821: `paper create t1 --ticket 500 --yes` exits 2 `paper_ticket_above_cap` and `--ticket-cap 500` passes; `paper set` refuses a ticket over the cap and a cap under the ticket; `Fees: polymarket taker fee`, and `+ 3 bps` after `--fee polymarket=3`; a Hyperliquid hand lot opened at the best ask (60796, book 60795/60796) and closed at the best bid (60780), its P&L `-$0.03` net of fees on `paper log` and `paper ls`. Source only: Polymarket book depth (`partial_fill`, `no_depth`), the taker-fee charge, wide-spread marks, split settlement, liquidation (#2825), the bracket template (#2817). Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261202/r1/` (`cli/7*`, `cli/8*`).*

*Re-driven 2026-12-01 (nightly), tree `0cdd5aa108` (origin/main, v0.501.0+internal), guest lane on 18150 through `bootstrap.internal.ts`. `paper ls`, `paper create vom-1201 --yes` (`cash 1000`, `desk: off`), `paper show`, and `paper digest vom-1201` in text and JSON, with #2794's `Since:` row and `since_ms`/`until_ms`; a `book` step on that account added to a watch on a dev-only source (#2800). Not driven: a fill, so the `this period` labels; #2791's booking on a held timer check; #2789's book step on an `agent.*` feed (needs the relay). Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261201/r1/` (`cli/paper.txt`, `cli/pcreate.txt`, `cli/pshow.txt`, `cli/pdig*.txt`, `cli/book1.txt`).*

*Re-driven 2026-11-28 (nightly), tree `a5dfab1169` (origin/main, v0.499.0+internal), guest lane on 18184 through `bootstrap.internal.ts`. `paper create vom-book --yes` (`cash 1000`, `desk: off`), `paper ls`, and an imported watch with one `book` step on that account (the `payload` and `channels` shape below), which reads `the book step is not approved yet · om watch arm book-probe` in `watch list`. Not driven: an arm, a booking, the Paper tab. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261128/r1/` (`cli/13`, `cli/15`, `cli/54`).*

*Source-checked 2026-11-25 (nightly) against origin/main `d5ff40419` (v0.497.0+internal): #2707's late fence added as `paper-late-fence`; `paper ls` answered `{"accounts":[]}` on a guest lane. Nothing else driven.*

*Re-driven 2026-11-22 (nightly), tree `01482928a5` (origin/main, v0.496.0+internal), guest lane on 18188 through `bootstrap.internal.ts`. `paper create nightly-1122` without `--yes` exits 2 `confirmation_required`; with `--yes` it answered `{account: {id: pa_…, cash: 1000}, desk: "off"}`; `paper ls`, `paper show` (rules and fees) and `paper digest --format text` (`Cash: $1,000.00`, `Open: 0 lots`). Not re-driven: a hand lot, signals, fees on a fill, settlement, `paper.decision`, `paper.arm_from_chat`. (`cli/82-*`.) Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261122/r1/`*

*Re-driven 2026-11-21 (nightly), tree `3c4839c59d` (origin/main, v0.496.0+internal), guest lane on 18188 through `bootstrap.internal.ts`. `paper create vom-paper --cash 5000 -y` (`desk: off`), `paper ls`, `paper show` (`Fees: polymarket 0 bps, hyperliquid 4.5 bps, market data 5 bps`), `paper set --fee nope=abc` `paper_fee_invalid`, and one hand lot: `paper open vom-paper --yes --signal '{"market":{"venue":"hyperliquid","coin":"BTC"},"side":"long","limit_price":200000,"exit":{"max_hold_secs":3600}}'` answered `queued: true`, `desk: on`; `paper log` then read `opened  Hyperliquid BTC  paper-desk-<uuid>/book  @ <mid>` and `paper show` one open lot of $25.00 with cash $4,974.99. Refusals seen on the way: no `--signal` is `required option '--signal <json>' not specified`; a signal with no `market`, `limit_price` or `exit` is `invalid_options`; an unknown exit key names the seven it takes (`at`, `max_hold_secs`, `on_resolution`, `tp_price`, `sl_price`, `tp_pct`, `sl_pct`). Not re-driven: a book step on a watch, settlement, `paper.arm_from_chat`, the digest. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261121/r1/` (`cli/a0-*`).*

*Re-driven 2026-11-20 (nightly), tree `ba18e48ef3` (origin/main, v0.496.0+internal), guest lane on 18188 through `bootstrap.internal.ts`, the guest sign-in minted at boot. `paper create vom-paper` without `--yes` `confirmation_required`; with `--yes --fee hyperliquid=3` (`cash 1000`, `desk off`); `paper ls`; `paper show` `fees {polymarket:0, hyperliquid:3, market_data:5}`; `paper set --fee nope=1` `paper_fee_invalid`; `--fee hyperliquid=4.5` saved; `paper log --outcome adjusted` empty; `config set paper.arm_from_chat on|off`. The desk also showed as `quiet  paper desk: vom-paper` in the om chat catch-up. Not re-driven: lots, `paper.decision`, the arm review. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261120/r1/` (`cli/55-paper.txt`).*

*Re-driven 2026-11-19 (nightly), tree `1e71657cdd` (origin/main, v0.496.0+internal; #2575 merged as `14d78e17b9`), guest lane on 18188 through `bootstrap.internal.ts`. First live proofs on main: `paper show --format json` carries `fees` `{polymarket:0, hyperliquid:4.5, market_data:5}` on a new account, the text form prints `Fees: polymarket 0 bps, hyperliquid 4.5 bps, market data 5 bps`; `paper set --fee hyperliquid=2 --fee polymarket=1 --yes` and `paper create --fee polymarket=3 --yes` store theirs (a second `show` agrees); `--fee hyperliquid=`, `bogus=1` and `hyperliquid=1001` are each exit 2 `paper_fee_invalid`; `log --outcome adjusted` reads `{entries:[],next_cursor:null}`; `paper open fee-book --yes` booked a Hyperliquid ETH lot off the public mid, its `paper log` entry and the `/events/v1` `paper.decision` event both carry `market:{venue:"hyperliquid",id:"ETH",label:"Hyperliquid ETH"}`, and the Paper tab's Open lots and Decisions tables both read `Hyperliquid ETH` under MARKET; `event push` into the desk is exit 2 `paper_desk_doorless`; `arm-prepare` on an imported book chain answers `terminal_required:true` with the paper reason, `false` with `paper.arm_from_chat on`, and `true` again after `off`; `backtest run` on that watch is `backtest_unsupported_step`. Not re-driven: a list answer, settlement, the digest's lot counts, `watch execute history`. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261119/r1/` (`cli/40-47`, `02-paper-tab.png`).*

*Driven 2026-11-16 (feature run, branch `daryl/paper-engine` at `d630c88743`, unmerged), lane on 18150 from source with a dummy `OM_API_KEY`, dead om service URLs, a scripted openai-compatible fake model and `OM_PAPER_PRICE_FIXTURE`. One judge answering a three-trade list booked three lots through one book step (`signal_index` 0 to 2), the SOL lot closed by its own exit, `paper show` printed `Fees`, `paper set --fee` changed one venue, `arm-prepare` answered `terminal_required` true then false as `paper.arm_from_chat` flipped, a scripted void refunded a Polymarket lot, six `paper.decision` events arrived, the Decisions table showed a Market column, and `om backtest` refused the book watch by step. Evidence: `http://127.0.0.1:8098/paper-engine-20261116/r1/`. These merged with #2575 (`14d78e17b9`).*

*Driven 2026-11-16 (feature run, branch `daryl/paper-multi-signal`, commit `e114cc338d`, unmerged), guest lane on 18150 from source. First live proof of booking: `paper open --yes` (arms the desk, books one Hyperliquid lot off the public mid), an imported watch with one inputless `book` step armed by `watch arm --yes`, and one `event push` whose text is a JSON array of two signals, booking two lots (`money_invocations` `signal_index` 0 and 1). The second lot closed on its own `max_hold_secs` exit under `signal_index 1, leg 1`, and the Paper tab's Decisions table agreed. Evidence: `http://127.0.0.1:8098/paper-multi-signal-20261116/r1/`. The array answer and `signal_index` merged with #2575.*

*Re-driven 2026-11-16 (nightly), tree `53885683de` (origin/main, v0.495.0+internal), guest lane on 18188 started through `bootstrap.internal.ts` (PR #24's wrapper), booted with no guest 429. `create --yes`, `create` without `--yes` (exit 2), `ls`, `show`, `digest --format text`, `show nope` (`paper_book_unknown`), bare `om paper` (lists, like `ls`). First live proofs: `set --ticket 10 --yes`, `log` (empty, and `--outcome bogus` exit 2 `invalid_options`), `digest-set on --cadence weekly --yes` (exit 2 `paper_digest_day`), `open --signal '{bad'` (exit 2 `paper_signal_invalid`) and `reset --yes` (`generation 1`). Not driven: the Paper tab. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261116/r1/`.*

*Re-driven 2026-11-14 (nightly), tree `05300a3142` (origin/main, v0.495.0+internal), guest lane on 18185 started through `bootstrap.internal.ts`, booted with no guest 429. `paper create verify-book --yes` (`cash: 1000`, `desk: off`), `paper ls` (`starting_cash 1000`, `open_lots 0`), `paper show verify-book` (rules `ticket 25`, `ticket_cap 50`, `entries_per_day 4`, `open_stakes 250`), and `paper digest --format text` (`Paper verify-book`, `Cash: $1,000.00`, `Fills: none`). Not re-driven: the Paper tab, reset. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261114/r1/` (`cli/paper-kscript.txt`).*

*Re-driven 2026-11-11 (nightly), tree `0ad4768f66` (origin/main, v0.494.0), guest lane on 18181, booted with no guest 429. Refusals only: `paper create` without `--yes` exits 2 `confirmation_required`, and `paper show` on a name that does not exist exits 2 `paper_book_unknown` with the `om paper ls` hint. Not re-driven: create with `--yes`, `ls`, `digest`, the Paper tab. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261111/r1/`.*

*Re-driven 2026-11-10 (nightly), tree `c9bc93a355` (origin/main, v0.493.1), guest lane on 18143, booted with no guest 429. `paper create verify-book --yes` (cash 1000, `desk: off`) and `paper show`. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261110/r1/` (`cli/paper-*.txt`).*

*Re-driven 2026-11-09 (scheduled maintenance), tree `0d3d29cd27` (origin/main, v0.493.0), bare lane on 18145 (dummy `OM_API_KEY`, dead service URLs) with a scripted fake model on 18144. `paper create verify-book --yes` (`cash 1000`, `desk off`), `paper ls --format json`. Evidence: `http://127.0.0.1:8098/verify-om-maint-20261109/r1/`.*

*Re-driven 2026-11-09 (nightly), tree `5bfa0ccf6` (origin/main, v0.492.0), guest lane on 18143, booted with no guest 429. `paper create lane-paper --yes` (`cash` 1000, `desk: off`), `paper show`; without `--yes` exit 2 `confirmation_required`. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261109/r1/` (`cli/42-43`).*

*Re-driven 2026-11-08 (nightly), tree `5590b4d1c` (origin/main, v0.492.0), guest lane on 18141, booted in 2 s with no guest 429. `paper create verify-book --yes --format json` (`cash` 1000, `desk: off`), `paper show verify-book` (`ticket` 25, `ticket_cap` 50). Not re-driven: `paper ls`, `digest`, `log`, reset and close. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261108/r1/` (`cli/62-63`).*

*Re-driven 2026-11-07 (nightly), tree `05f450fc5` (origin/main, v0.492.0), guest lane on 18141, booted with no guest 429. `paper create verify-book --yes --format json` (`cash: 1000`, `desk: off`), `paper ls`, `paper show verify-book` (`rules.ticket 25`). Not re-driven: digest, trades. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261107/r1/` (`cli/75-77`).*

*Re-driven 2026-11-06 (nightly), tree `50fcc594b` (origin/main, v0.492.0), guest lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), booted at 19:18Z with no guest 429, host load average 10 falling to about 3.3. `paper create verify-book --cash 1000` without `--yes` exit 2 `confirmation_required`; with it `cash 1000`, `desk off`; `paper ls`, `paper digest` (`Cash: $1,000.00`). Not re-driven: the Paper tab. Evidence: `http://127.0.0.1:8098/vom-nightly-20261106/r1/` (`cli/paper-*`).*

*Re-driven 2026-11-05 (nightly), tree `3a0ea623e` (origin/main, v0.492.0), guest lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), booted in 2 s at 19:19Z with no guest 429, host load average about 4.4. `paper create verify-book` without `--yes` exit 2 `confirmation_required`; with it `cash 1000`, `desk off`; `paper ls`, `paper show`, `paper digest` (`Cash: $1,000.00`). Not re-driven: the Paper tab. Evidence: `http://127.0.0.1:8098/vom-nightly-20261105/r1/` (`cli/paper-*`).*

*Re-driven 2026-11-04 (nightly), tree `9acb5fb56` (origin/main, v0.491.0), guest lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), booted in 2 s at 19:19Z with no guest 429, host load average about 3.5. `paper create verify-book` without `--yes` exit 2 `confirmation_required`; with `--yes` `{cash:1000, desk:"off"}`; `ls`; `digest --format text` (`Cash: $1,000.00`, `Equity: $1,000.00`). The Paper tab was not re-driven. Evidence: `http://127.0.0.1:8098/vom-nightly-20261104/r1/` (`cli/140-143`).*

*Re-driven 2026-11-03 (nightly), tree `777ee7f21` (origin/main, v0.488.0), lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 2.8; the first `up` died on a guest sign-in 429 (35 minutes) and the lane booted in 3 s at 19:55Z. `paper create verify-book` without `--yes` exit 2 `confirmation_required`; with `--yes` `{cash:1000, desk:"off"}`; `ls`, `show` (rules: ticket 25, cap 50, 4 entries a day), `digest --format text` (`Steps: none`, `Cash: $1,000.00`). The Paper tab was not re-driven. Evidence: `http://127.0.0.1:8098/vom-nightly-20261103/r1/` (`cli/110-114`).*

*Re-driven 2026-11-02 (scheduled maintenance), tree `587ce2d0b` (origin/main, v0.480.3), lane on 18168 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 5. `paper create verify-book` without `--yes` → `confirmation_required`; with `--yes` → `cash 1000`, `desk off`; `ls`, `show` (`ticket 25`, `ticket_cap 50`, `entries_per_day 4`), `digest --format text` (`Paper digest`, `Steps: none`); the Strategies **Paper** tab lists `verify-book` under Account, Cash, Open lots, Staked, Open value, Realized P&L.*

*Re-driven 2026-11-02 (nightly), tree `2567b7974` (origin/main, v0.480.3), lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 4. `paper create verify-book` without `--yes` exit 2 `confirmation_required`; `create verify-book --cash 5000 --yes` and `verify-book-b --cash 1000 --yes` returned the `pa_` ids; `ls` listed both with `starting_cash` and zeroed lots; `show verify-book` returned `rules` (`ticket 25`, `ticket_cap 50`, `entries_per_day 4`, `open_stakes 250`), `lots: []`, `desk: off`; `digest --format text` opened `Paper digest` / `Steps: none` then one block per account; `paper list` failed `did you mean 'ls'`. The Paper tab listed both rows under `Pretend money on local paper accounts…`. Not driven: open, close, reset-all, `digest-set`, the scheduled edition, and the target-step rows (#2176, #2188, #2192, #2242) which need a target step. Evidence: `http://127.0.0.1:8098/vom-nightly-20261102/r1/` (`cli/121-127`, `strategies-paper-tab.png`).*

*Re-driven 2026-11-01 (nightly), tree `7ce379c45` (origin/main, v0.480.3), lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 2.9. `paper create verify-book --yes` → `cash: 1000`, `desk: off`; `paper ls` listed it with `starting_cash` and `open_lots: 0`; `paper show` returned `account` (`generation 0`, `venue null`, `holds []`), the five `rules`, `lots: []` and `desk`; `paper digest --format text` printed `Paper digest`, `Steps: none`, `Paper verify-book`, `Cash: $1,000.00`, `Equity: $1,000.00`, `Open: 0 lots`, `Fills: none`, `Skips: none`. The Strategies Paper tab showed the paragraph and the `verify-book` row. Evidence: `http://127.0.0.1:8098/vom-nightly-20261101/r1/` (`cli/70-73`, `dash-strategies-paper*`).*

*Re-driven 2026-10-31 (nightly), tree `dfefe0a21` (origin/main, v0.480.2), lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 1.6. `paper create verify-book --yes` → `cash: 1000`, `desk: off`; `paper ls` listed it with `starting_cash`, `open_lots: 0`; `paper digest --format text` printed `Paper digest`, `Steps: none`, `Paper verify-book`, `Cash: $1,000.00`, `Fills: none`, `Skips: none`. The Strategies Paper tab showed the paragraph and the `verify-book` row. Evidence: `http://127.0.0.1:8098/vom-nightly-20261031/r1/` (`cli/70-72`, `dash-strategies-paper*`).*

*Re-driven 2026-10-30 (scheduled maintenance), tree `3cb50a821` (origin/main, v0.478.0), fresh lane on 18165, host load average about 140. `paper create maint1030 --yes` gave `cash: 1000` and `desk: off`; `paper ls` listed it; `paper digest` read `Steps: none` with `Cash: $1,000.00`. Evidence: `http://127.0.0.1:8098/verify-om-maint-20261030/r1/`.*
*Re-driven 2026-10-30 (nightly, empty read only), tree `3cb50a821` (origin/main, v0.478.0), lane on 18163: `paper ls --format json` returned `{accounts:[]}` on a fresh lane. Nothing else was re-driven. Evidence is local only (the `8098` renderer did not answer): `artifacts/vom-nightly-20261030/r1/`.*

*Re-driven 2026-10-29 (scheduled maintenance, smoke depth), tree `7ec575e55` (origin/main, v0.467.0 plus #2194), fresh lane on 18161. `paper create maint1029` without `--yes` exited 2 `confirmation_required`; with it, it returned `{account:{id:"pa_…", name, cash:1000}, desk:"off"}`. `paper show` returned `{account, rules}`, and the text `paper digest` opened `Paper digest` / `Steps: none` / `Paper maint1029` / `Cash: $1,000.00`. Evidence: `http://127.0.0.1:8098/verify-om-maint-20261029/r1/`.*

*Verified: 2026-10-29 (nightly), tree `32ca0d6c7` (origin/main, v0.467.0), lane on 18103. Newly driven: `paper digest`. After `paper create acct-a --cash 5000 --yes` and `acct-b --cash 1000`, the all-accounts digest opened with `Steps: none` (new with #2192) and then one block per account (`Cash`, `Equity`, `Open: 0 lots`, `Fills: none`, `Skips: none`). `paper digest acct-a` had no `Steps` paragraph. The Paper tab listed both rows and `Total $6,000.00`. Not driven: open, close, reset-all, `digest-set`, the scheduled edition, and the #2176/#2188/#2192 target-step rows (they need a target step). Evidence: `http://127.0.0.1:8098/vom-nightly-20261029/r1/` (`paper-digest.txt`, `07-paper-tab.png`).*

*Re-driven 2026-10-28 (scheduled maintenance, smoke depth), tree `186030b63` (origin/main): `paper ls`, `paper create verify-book-1028 --yes` (cash 1000, `desk: off`) and `paper show`. `/paper` rendered only the shell, as documented. Steps not named here keep the record below. Evidence: `http://127.0.0.1:8098/verify-om-maint-20261028/r1/`.*

*Verified: 2026-10-28, tree `a8fa10974` (origin/main, v0.466.0), lane on 18103. `paper create verify-book` without `--yes` exited 2 `confirmation_required`; with it, it returned `{account:{id:"pa_…", cash:1000}, desk:"off"}`. `paper ls` returned the eight mapped fields, and `paper list` failed `unknown command 'list'; did you mean 'ls'?`. Newly driven: `paper show verify-book`, which returned `account` (with `generation`, `venue`, `holds`), `rules` and `lots: []`. The Paper tab showed the explanatory paragraph, the six columns and the row, plus `No equity recorded yet`, `No open lots.` and an empty Decisions table. Not driven: open, close, reset-all, digest, and the #2176 resting stop/limit on a lot (needs a target step). Previous stamp `8fe6a8432` is an ancestor (10 commits).*

A paper account is pretend money held locally: no venue, no credentials, no real
order ever placed. A user opens one from the CLI, and it shows up in the
dashboard beside the real strategies. It is the most guest-reachable of the
product's money-shaped surfaces, because none of it is money.

## Sub-features

- `paper-create` opens a named account with starting cash.
- `paper-ls` lists accounts with cash, open lots, staked, open value and P&L.
- `paper-tab` renders the same accounts in the dashboard.
- `paper-desk` is the per-account automation switch, `off` on a new account.
- `paper-fees` (#2575, live 2026-11-19; #2821, live 2026-12-02): each account charges a fee per venue in bps, shown as `Fees:` on `show`, `set` and the TUI paper card; `create` and `set` take `--fee <venue>=<bps>`, and new rules and fees apply from the next booking. Since #2821 a Polymarket fill also pays the venue's taker fee (shares x rate x p(1-p), the rate read from Polymarket), so the row reads `Fees: polymarket taker fee, hyperliquid 4.5 bps, market data 5 bps`, or `polymarket taker fee + 3 bps` with `--fee polymarket=3`. The JSON `fees` still holds only the bps. A settlement at resolution pays no fee (source).
- `paper-ticket-cap` (#2821, live 2026-12-02): a ticket above the cap is refused on `create` and `set`: exit 2 `paper_ticket_above_cap` `ticket $500.00 is above the ticket cap $50.00`, hint `Pass --ticket-cap 500 or more, or --ticket 50 or less.` (`set --ticket-cap 10` on a $25 ticket: `ticket $25.00 is above the ticket cap $10.00`). `--ticket-cap <dollars>` is new on both verbs; `show` then reads `Rules: ticket $500.00 (cap $500.00), …`. An account made before this keeps its rules until its ticket or cap is next set (source).
- `paper-mark-to-market` (#2849, live 2026-12-03): every paper book holding an open lot is marked at live marks after each exit-lane pass, at most once every 5 minutes (`PAPER_MARK_TO_MARKET_EVERY_MS`), whether or not it is published as a trading record (before #2849 only a published book was). Each mark is a `paper_equity_samples` row `{book_id, at, cash, equity, marks_json}`, which feeds the equity curve and the digest's return between fills; a book with no lot, or a lot with no mark, gets none. A resolution close is flagged `settled` and no longer refused `stale_quote` when the daemon stalls between reading and booking; a stop's own price must still be fresh (source). Recipe: one hand lot, then read `sqlite3 -readonly <home>/accounts/guest/om.sqlite "select datetime(at/1000,'unixepoch'), equity, marks_json from paper_equity_samples"` five minutes later.
- `paper-venue-fills` (#2821): a Hyperliquid fill buys at the best ask and sells at the best bid of the L2 book; marks stay at the mid (live 2026-12-02). P&L is net of the close's fee and the entry fees on every surface (live: `paper log` `closed … @ 60780  P&L -$0.03`). Source only: a Polymarket fill walks the book inside the limit (a thin book part-fills, `Stake: $4.20 of $25.00 (book)`, decision `partial_fill`; nothing inside the limit skips `no_depth`), asks round up to the tick and bids down, a book wider than 10 cents marks at the last trade, a quiet book is no longer `stale_quote`, an exit books at the price it tripped on, a 50-50 resolution settles at what the venue pays (`Settled: split, 0.5 a share`; an unpaid outcome sends one `settlement held` notice with `om paper close`), and a perp or leveraged lot is liquidated at its liquidation price (`liquidated` on the channel line, `liquidation` on `paper log`; chain lots only, #2825).
- `paper-decisions` (#2575, live 2026-11-19): each decision carries its market (`paper log` text adds `Hyperliquid ETH`, JSON `market:{venue,id,label}`), the daemon publishes `paper.decision` on `/events/v1`, and the dashboard's Decisions table gains a MARKET column (Open lots shows the same label).
- `paper-arm-from-chat` (#2575, live 2026-11-19): `paper.arm_from_chat` (default `off`) decides whether a paper chain arms from a chat card or only at the terminal.
- `paper-late-fence` (#2707, #2906, source only): a paper book at the end of a slow chain is no longer fenced at five minutes from the fire, so it books its trade where it used to skip with `a step ran out of time · money skipped: 1`. Since #2906 a watch whose sources are all timers or model runs has no fence of its own (`actWithinMs` in `runner/watch-engine/spec.ts` returns none); an explicit `act_within` still binds. Orders, transfers and purchases keep the five-minute limit. Provoking it needs a chain slower than five minutes; `packages/cli/test/paper-book-late-fence.test.ts`, `late-fence.test.ts` and `late-fence-fence.test.ts` pin it.
- `paper-judge-skip` (#2882, live 2026-12-28): a `paper_signal` ai step may answer `{"skip":"<one sentence>"}`; `om watch history` then reads `no_decision: <why>` (clipped to 200 characters, whole in `--format json`), and a `skip` that is missing or not a string reads `no_decision: the step booked nothing`. Driven: `{"skip":"spread too wide"}` reads `no_decision: spread too wide`, `{"skip":3}` reads `no_decision: the step booked nothing`, and a real signal books the lot. A book step can itself skip with `watch_ended` once the watch is past its end date ([watch-sunset.md](watch-sunset.md)).
- `paper-give` (#2915, live 2026-12-05): `om paper give <account> <lot> --watch <watch> [--step <id>] [--yes]` hands one open desk lot (a hand trade or an adopted lot) to a watch's armed book step on the same account; the watch then owns, reports and closes it. At the terminal the question reads `Give paper lot <lot> on <account> to <watch>?` over one sentence; the rows `Account:`, `Market:`, `To:` and `Paper: not a venue account` are on the chat and MCP card (source, `cmd/paper.ts:316-336`, `actions/paper/_hand.ts:208-215`). Success prints `lot <id> on <account> is now <watch>'s (step <step>)`; the lot's `owner_watch_id` and `opened_by_watch_id` both become the watch, and its decisions move with it. Refusals: `paper_give_no_book_step` (no enabled book step on that account, which includes an unarmed one), `paper_lot_unknown`, `paper_lot_not_desks`, `watch_not_found`, and from source `paper_lot_not_open`, `paper_give_step_ambiguous`, `paper_give_market_held`. The action `paper_lot_give` is tier 3 on chat, MCP and the CLI.
- `paper-digest` renders the digest now, without posting it. The all-accounts form opens with a `Steps:` paragraph: `Steps: none`, or the step count with `Holding` and `Realized`. Each account block may add `Step: <id> of <watch>` rows for target-step lots (#2192).

## How to get to it (user POV)

- `om paper create <name>` in a terminal, then `om paper ls`.
- Or open the dashboard, go to Strategies, and choose the `Paper` tab.

## Driving it with control-om

Preconditions: a lane the run started. Nothing else — no account, no model
credential, no venue.

- **Create.** `control-om om -- paper create verify-book --yes --format json`
  returns `{"account":{"id":"pa_<uuid>","name":"verify-book","cash":1000},"desk":"off"}`.
  **`--yes` is required**: without it the call exits with
  `{"error":"confirmation_required", ...}` because the verb is confirm-gated, so
  a non-interactive drive that omits it reads as a failure.
- **List.** `control-om om -- paper ls --format json` returns `accounts[]` with
  `id`, `name`, `cash`, `starting_cash`, `open_lots`, `open_stakes`,
  `open_value`, `realized_pnl`. **The verb is `ls`, not `list`** — `om paper
  list` fails with `unknown command 'list'; did you mean 'ls'?`.
- **Show one book.** `control-om om -- paper show verify-book --format json`
  returns `account` (`id`, `name`, `cash`, `starting_cash`, `generation`,
  `venue`, `holds`), `rules` (`ticket 25`, `ticket_cap 50`, `entries_per_day
  4`, `open_stakes 250`, `one_position_per_market`), `fees` (bps per venue: `polymarket`, `hyperliquid`, `market_data`; a new account starts at 0, 4.5 and 5, an account made before #2575 holds 0 for each), `lots: []` and `desk`
  (driven 2026-10-28). Each lot carries its `exit`. Since #2176, a target
  step rests the package's nearest closing stop and limit there
  (`{"sl_price", "tp_price"}`), and the `paper-exits` loop fills them when the
  mark crosses. That needs a target step, which a guest lane cannot drive (see
  README).
- **Digest.** `control-om om -- paper digest --format text` prints
  `Paper digest`, then `Steps: none`, then `Paper <name>` blocks with `Cash`,
  `Equity`, `Open: N lots`, `Fills` and `Skips`. Without `--format` the call
  outside a TTY prints `{"digests":[{"title","body"}]}`. `paper digest <name>`
  renders one account, titled `Paper <name>`, with no `Steps` paragraph. Nothing
  is posted or stored. The `Steps` paragraph appears only while the digest's
  sections include positions or fills. Since #2794 each block opens with
  `Since: <date> at <HH:MM> <zone>` (live 2026-12-01: `Since: Nov 30 at 03:20
  Asia/Kuala_Lumpur` on an account made a minute earlier, the period's start
  24 hours back, not the account's birth), each digest in the JSON carries
  `since_ms` and `until_ms`, and the period labels read `Realized this period`
  and `P&L this period` (source; no fill was made).
- **A book step's account on `watch action add`** (live 2026-12-01): the book
  payload takes `account` only (`account_id` is `Unrecognized key`). The
  dev-only source fence that drive also showed (`watching_dev_gated_money`)
  was removed on 2026-12-03 (818a13e591).
- **Cross-check the other surface.** Open `control-om url /strategies`, click
  `tab "Paper"`, and assert the table: a paragraph reading
  `Pretend money on local paper accounts. Nothing here is a venue account.`
  above columns `ACCOUNT`, `CASH`, `OPEN LOTS`, `STAKED`, `OPEN VALUE`,
  `REALIZED P&L`, with a row per account. Before any account exists the tab
  shows the empty state `No paper accounts yet: om paper create <name>.`
- **Proof.** Keep the create and `ls` JSON and the Paper-tab snapshot. The
  account id ties them together.

### Booking through a book step

- **Price with Hyperliquid.** Since #2821 a guest lane fills a `hyperliquid`
  buy at the best ask and a sell at the best bid, so a long's `limit_price`
  must sit at or above the ask. Read the book with a POST of
  `{"type":"l2Book","coin":"BTC"}` to `https://api.hyperliquid.xyz/info`
  just before `paper open` and `paper close`, and compare the lot price on
  `paper show` and `paper log`.
- **Arm the desk by hand.** `paper open <account> --yes --signal '<json>'`
  (a working signal on 2026-11-21:
  `{"market":{"venue":"hyperliquid","coin":"BTC"},"side":"long","limit_price":200000,"exit":{"max_hold_secs":3600}}`)
  arms the desk watch and books one lot through the errands money lane
  (`[errands-money] delivered … --book` in the lane log).
- **The desk takes hand trades only.** A plain `event push` into
  `paper-desk-<uuid>` exits 2 `paper_desk_doorless` (`a paper account's desk takes hand trades only (om paper open); the event was NOT stored`, hint `Place a hand trade with paper_open or paper_close.`; the ingest door answers 409 with the same body).
  To drive a book step, import a watch with one inbound `accept_all`
  source and one money step `{"mode":"book","account","account_id"}` with no
  `input`, then `watch arm <slug> --yes`. The step's fields go under the
  action's `payload` (`{"id":"book","kind":"money","payload":{…}}`; flat
  fields are `invalid_spec`), and on a home with no channel the action needs
  `"channels": []`, else the import is `watching_action_destination_unresolved`
  (both live 2026-11-28; the whole file is in
  [watch-trading-record.md](watch-trading-record.md)). Its row text is parsed as the
  signal, which must carry `"op":"open"` or `"op":"close"` (`paper open
  --signal` needs no `op`; without it the step row reads `money_word_unlisted:
  the paper signal does not parse: paper_signal.op: expected "open" or
  "close"` and nothing is booked, live 2026-12-22), or a JSON array of up to 10 signals, each booked as its own lot.
- **Read the claims.** `sqlite3 <lane home>/om.sqlite "select root_row_id,
  signal_index, leg_index, state, json_extract(receipt,'$.outcome') from
  money_invocations"`. An exit close appears as the next `leg_index` under
  the lot's own `signal_index`.
- **Drive a judge-fed book chain.** An unattended ai step refuses a guest sign-in (`credential unusable for unattended work`). A guest home works when the model is `openai-compatible` (live 2026-12-28): boot with the four `OPENMARKET_LLM_*` variables below and leave the om URLs alone. Import the watch from JSON with the judge step (`"output":{"type":"paper_signal"}`) and a `money` step (`"mode":"book"`, the account and its id, `"input":{"watch_id","action_id"}` naming the judge), then `watch arm <w> --yes` and `event push`. For a keyless home instead, boot with `--env OM_API_KEY=om_dummy_proto`, the om service URLs at `http://127.0.0.1:9`, and `OPENMARKET_LLM_PROVIDER=openai-compatible`, `OPENMARKET_LLM_BASE_URL`, `OPENMARKET_LLM_MODEL`, `OPENMARKET_LLM_API_KEY` pointing at a scratch fake model. Export the same LLM variables in the shell that runs `control-om om -- watch arm`: the arm seals the model in the CLI process, so a daemon-only `--env` answers `no LLM is configured on this home`. Hyperliquid paper prices come from Hyperliquid's own public API, so the dead om URLs do not stop a booking.
- **Arm review over RPC.** `POST /rpc/v1/watch/arm-prepare {watch, chain_id}` with `Authorization: Bearer <lane runner.token>` answers `terminal_required` and `terminal_reason`. A paper chain (book or target steps) answers `true` with `These steps trade on paper: approve at the installing machine's terminal, or turn on paper.arm_from_chat.` until `om config set paper.arm_from_chat on`, then `false` (live 2026-11-19); a money chain keeps `Money steps require approval on the installing machine's terminal.`, and `paper.auto_arm` answers a chat arm card only while `arm_from_chat` is on; the chain id is `data.watch.chains[0].id` from `POST /rpc/v1/watch/show`.
- **Script a resolution.** `OM_PAPER_PRICE_FIXTURE` is re-read on every quote and resolution check; a key `pm:<condition>` set to `"open"`, `{"resolution":"resolved","winner":"Yes"}` or, since #2821, `{"resolution":"split","payouts":{"Yes":0.5,"No":0.5}}` settles (source: `{"resolution":"void"}` is no longer read and falls through to the live price) that market's lots within one exit-lane pass, and `pm:<condition>:<outcome>` sets its price.
- **Get the Paper tab.** It needs `bun run build:dashboard` in the worktree
  and a lane restart (`control-om down`, then `up`, which keeps the home).
  Before that, `/strategies` shows `Dashboard build pending`.

## Gotchas

- The Paper surface lives as a TAB on `/strategies`, not at `/paper`. The
  standalone `/paper` route exists only in the OSS export build — see
  [the ops dashboard](./ops-dashboard.md) for why, and for the dead link that
  points at it.
- `paper create` is confirm-gated despite creating nothing real; that is the
  CLI's blanket treatment of account-shaped verbs, not a sign it touches money.
- A new account's `desk` is `off`. Nothing automates against it until that
  changes, so a driver waiting for activity on a fresh book waits forever.
- `log`, `set` and `reset` were driven at `db6e76ef5` and again 2026-11-16
  (shapes in the stamps). `reset` without `--yes` is refused with
  `confirmation_required`. `set` takes `--rename`, `--ticket`, `--ticket-cap`, `--entries`,
  `--open-stakes` and a repeatable `--fee <venue>=<bps>` (0 to 1000; `create`
  takes `--fee` too, and a bad one is exit 2 `paper_fee_invalid`, hint `Venues:
  polymarket, hyperliquid, market_data. Bps: 0 to 1000. Example: --fee
  hyperliquid=4.5`); `log` takes `--outcome opened|skipped|closed|reviewed|adjusted`,
  `--watch`, `--limit` and `--cursor`. Driven refusals: `log --outcome bogus`
  (exit 2 `invalid_options`), `digest-set on --cadence weekly` with no `--day`
  (exit 2 `paper_digest_day`, hint `--day fri`), `open --signal '<not JSON>'`
  (exit 2 `paper_signal_invalid`). `reset --yes` answers
  `{account, generation: 1, cash: 1000, watches: [<armed book watches>]}`, and a
  stored `digest-set on --cadence weekly --day fri --yes` answers `{"on":true,
  "runs":"fri at 08:00 home time","goes_to":"the home's default notice
  channel"}` (both live 2026-12-22). `digest-set maybe` exits 2
  `paper_digest_state`. `reset-all` was not driven.
- **After a `reset`, a closed decision has no market** (product gap, live
  2026-12-22): `paper log` answers `market: null` for the `closed` row that read
  `Hyperliquid BTC` before, and the Paper tab leaves its MARKET cell empty. The
  `opened` rows keep theirs. `paper_log` reads a close's market off the lot row
  (`actions/paper/log.ts:104-108`), which the reset removes.
- `paper create` also writes a `watches/paper-desk-<account uuid>.json` desk
  watch, even with `desk: off`. `watch archive` refuses it while the account
  exists (see [watch archive](./watch-archive.md)).
- **`desk` is not always `off`.** `paper create` from a human terminal or chat
  sets `desk: "on"` when the setting `paper.auto_arm` reads on (`on`, `true`, `1`
  or `yes`; `actions/paper/create.ts`, `runner/paper/desk.ts`). A fresh guest
  lane leaves it unset, so `"desk":"off"` is the lane's answer, not a
  constant. MCP and the daemon never arm the desk.
- The Paper tab first renders a single row `Loading paper accounts…` for a second
  or two before the table (driven 2026-10-26). A snapshot taken right after the
  tab click finds no column headers. Wait for `columnheader "ACCOUNT"` before
  asserting.
