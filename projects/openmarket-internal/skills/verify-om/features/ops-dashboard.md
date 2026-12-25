# The ops dashboard

*Re-driven 2026-12-26 (nightly), tree `f0a3a766d` (origin/main, v0.513.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper), a real `build:dashboard` bundle, agent-browser at 1440x900: Overview, Watches, a watch's page, News, Strategies, Computer, Connections, Channels, Venues, Receipts and the agent page. No drift. Not driven: Pause, the authoring forms. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261226/r1/` (`ui/`).*

*Re-driven 2026-12-17 (nightly), tree `c6f2c084d` (origin/main, v0.511.0+internal), lane on 18140, a real `build:dashboard` bundle, Aside at 1440x900: Overview, Watches, a watch's page, and the heading of eight more routes. `Watch fires` still reads 0. A watch's checkup suggestion and its chart events show nowhere on the dashboard. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261217/r1/`.*

*Re-driven 2026-12-16 (nightly), tree `780b8a62f` (origin/main, v0.511.0+internal), one bare lane on 18140 through `bootstrap.internal.ts` (dummy data key, stand-in model on 18143). Read through Aside at 1440x900 on a real bundle: Overview, Watches, Channels, Connections, Computer, Venues, Receipts, News, Strategies and one watch's detail page. Pause on a Watches row flipped it to `paused` / `Resume`, and `om watch list` agreed. No drift. The `Watch fires` tile still read 0 after fires. Not driven: channel edit and remove, the wizard, restart. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261216/r1/` (`01-*` to `04-*.png`, `02-dashboard-pages.txt`).*

*Re-driven 2026-12-13 (nightly), tree `2586b9c4fb` (origin/main, v0.511.0+internal), guest lane on 18160 through `bootstrap.internal.ts` (PR #24's wrapper), a real `build:dashboard` bundle (701,140 bytes) built before boot, driven through Aside's REPL at 1400x900. Overview: `Your market, in view.`, the four tiles `Total watches 5` (`4 watches enabled`), `Needs attention 2` (`Watch issues or unreadable files`), `Watch fires 0` (`Since the daemon started`, after three inbound fires: the known gap) and `Channels 0`; `Watch activity` with each watch's state, `Workspace` with `Restart daemon` (not pressed), and the ten nav links (nine plus `OM Chat (opens in a new tab)`). Watches at `/alerts`: `Create watch`, the filter buttons `All watches 5`, `Enabled 4`, `Paused 1`, `Needs attention 2`, `Search watches`, `Folder`, and `Pause` or `Resume` per row. Computer: `The browser om owns: who drives each window.`, a disabled `Take over`, `Computer off Browser missing. Run om computer setup Windows 0 of 4 in use`, `No window is in use.`, `No window to show.`. Strategies: tablist `Strategies or Paper`, an h3 `Strategy digest` (`No digest yet.`) and `No strategies yet.`. Not re-driven: News, Channels, Connections, Venues, Receipts, the strategy detail flicker. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261213/r1/` (`ui/01-overview.png`, `ui/02-watches.png`, `ui/05-computer.png`).*

*Re-checked 2026-12-05 (nightly), tree `33df98e9cb` (origin/main, v0.508.1+internal), guest lane on 18156, a real `build:dashboard` bundle (700,884 bytes), driven through Aside's REPL. The lane must be restarted after `build:dashboard`: a lane booted on the stubs kept serving `Dashboard build pending` until `control-om down` and `up`. The nav (Overview, Watches, News, Strategies, Computer, Channels, Connections, Venues, Receipts, OM Chat); `/computer` reads `Computer off Browser missing. Run om computer setup Windows 0 of 4 in use` with a disabled `Take over`; `/strategies` tab `Paper` lists `vom-give` and `vom-other` with a total row, the `Open lots` table with Watch `book-give` and a `Decisions` table with `Skips only`. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261205/r1/` (`computer-page.png`, `paper-tab.png`).*

*Re-checked 2026-11-25 (nightly), tree `d5ff40419` (origin/main, v0.497.0+internal), guest lane on 18188, a real `build:dashboard` bundle (700,469 bytes). The nav (Overview, Watches, News, Strategies, Computer, Channels, Connections, Venues, Receipts, OM Chat), the Watches page with three watches (tabs `All watches 3`, `Enabled 2`, `Paused 1`, `Needs attention 0`; `btcx` read `working` while its guest price stream was parked, under a `Checks delayed` banner), Overview, Computer and Strategies. (`01`-`05` PNGs.) Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261125/r1/`*

*Re-driven 2026-11-24 (nightly), tree `26d502c689` (origin/main, v0.496.0+internal), guest lane on 18188 through `bootstrap.internal.ts`, real bundle (`bun run build:dashboard`, 700 KB). The nav (Overview, Watches, News, Strategies, Computer, Channels, Connections, Venues, Receipts, OM Chat), `Watches` at `/alerts` with `All watches 5` and `Needs attention 1`, `/computer`, `/connections`, `/` and `/alerts/probe` reading `working`. Not re-driven: the create dialog, News, Strategies, Receipts. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261124/r1/` (`01-watches.png` to `05-probe.png`).*

*Re-driven 2026-11-22 (nightly), tree `01482928a5` (origin/main, v0.496.0+internal), guest lane on 18188 through `bootstrap.internal.ts`. The real bundle (`bun run build:dashboard`, 700,469 bytes), 1440x900. Nine nav links by name; `Watches` at `/alerts` listed the probe row; `Overview` (`Your market, in view.`, `Watch activity`, `Workspace`, `Restart daemon`), `Computer` (`Windows`, a disabled `Take over`), `Channels` (`Connect webhook`), `Connections` (`AI model`, `Coding agents`) by link; at the end `All watches 3`. Not re-driven: News, Strategies, Venues, Receipts, the watch detail, batch actions, forms, the restart button. (Frames 01, 02, 05; `cli/50` to `cli/54`.) Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261122/r1/`*

*Re-driven 2026-11-21 (nightly), tree `3c4839c59d` (origin/main, v0.496.0+internal), guest lane on 18188 through `bootstrap.internal.ts`, the real bundle (`bun run build:dashboard`), viewport 1440x900. The root (`Your market, in view.`, the nav links, `Watch activity`, `Workspace`), `Watches` at `/alerts` (`1 watch`, the `lane-probe` row with `Pause`), the watch detail at `/alerts/lane-probe` (`Sources and schedules`, `Connected steps`, `Setup`, `Delivery`, `History`, `Settings`), then `Computer`, `Channels`, `Connections`, `Venues`, `Receipts`, `News` and `Strategies` by link, each on its own path. Late in the pass the Watches page listed the held feed watch and the held X watch. Not re-driven: batch actions, filters, the Channels forms, the restart button. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261121/r1/` (frames 01, 02, 04 to 07, `cli/60` to `cli/66`).*

*Re-driven 2026-11-20 (nightly), nav and Watches only, tree `ba18e48ef3` (origin/main, v0.496.0+internal), guest lane on 18188 through `bootstrap.internal.ts`, the guest sign-in minted at boot, a real bundle from `bun run build:dashboard` (700,469 bytes). The nine nav links by accessible name land on `/`, `/alerts`, `/news`, `/strategies`, `/computer`, `/channels`, `/connections`, `/venues` and `/receipts`, each with its level-1 heading. Watches listed 6 watches with the filter counts `All 6`, `Enabled 5`, `Paused 1`, `Needs attention 2`, the folder `vomgrp`, and an X watch's `waiting` sentence on its row ([x-handle-watches.md](x-handle-watches.md)). Not re-driven: every page's contents, Channels and Computer actions. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261120/r1/` (`01-watches-x-waiting.png`, `cli/80-dashboard-nav.txt`).*

*Re-driven 2026-11-14 (nightly), tree `05300a3142` (origin/main, v0.495.0+internal), guest lane on 18185 started through `bootstrap.internal.ts`, booted with no guest 429. The nav reads Overview, Watches, News, Strategies, Computer, Channels, Connections, Venues, Receipts and `OM Chat (opens in a new tab)`. Watches (`/alerts`) lists `nightly-probe`, and Computer (`/computer`) renders `The browser om owns: who drives each window.` Other pages were not re-driven. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261114/r1/` (`dash/01-watches.png`, `dash/02-computer.png`).*

*Re-driven 2026-11-13 (nightly), tree `298c469dd7` (origin/main, v0.495.0+internal), guest lane on 18185 started through `bootstrap.internal.ts`, 1440x900. The nav now has **Computer** between Strategies and Channels (#2442): `/computer` shows heading `Computer`, `The browser om owns: who drives each window.`, a disabled `Take over` and a `Windows` region. Overview and Watches (`/alerts`, the probe under `Paused 1`) re-driven. Not re-driven: News, Strategies, Channels, Connections, Venues, Receipts. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261113/r1/` (`dash/`).*

*Re-driven 2026-11-11 (nightly), tree `0ad4768f66` (origin/main, v0.494.0), guest lane on 18181, booted with no guest 429, 1440x900. Overview (`Watch activity` lists the fired probe), Watches (`1 watch`, the row `working`, `Last update 5 min ago`), the watch's detail page, and Channels (`Connect webhook`). Not re-driven: News, Strategies, Connections, Venues, Receipts, the webhook channel flow. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261111/r1/`.*

*Re-driven 2026-11-10 (scheduled maintenance), tree `c9bc93a355` (origin/main, v0.493.1), guest lane on 18161 (`OM_FEED_ALLOW_LOOPBACK=1`) with a loopback hook listener on 18162: `dash-channels` end to end. **Connect webhook** with a loopback URL was refused by the network guard; a channel seeded with `om setup webhook … --allow-private-network` showed its card; **send test** reached the listener and the card read `sent` / `delivering`; **Edit webhook** added a bearer token (the next test carried `Authorization`); **Remove vom-hook?** removed it; with a watch routed to it, removal listed the watch and **Remove and disconnect watches** removed it. Also the Watches table and a timer's detail page (labels, no rhythm words). Evidence: `http://127.0.0.1:8098/verify-om-maint-20261110/r1/` (`01`-`10`).*

*Re-driven 2026-11-10 (nightly), tree `c9bc93a355` (origin/main, v0.493.1), guest lane on 18143, booted with no guest 429. Overview, Watches (`/alerts`: `nightly-probe` with `Pause`, `All watches 1`) and `/alerts/nightly-probe` (H1, `Sources and schedules`), at 1440x900. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261110/r1/` (`01-overview.png`, `02-watches.png`, `03-watch-detail.png`).*

*Re-driven 2026-11-09 (scheduled maintenance), tree `0d3d29cd27` (origin/main, v0.493.0), bare lane on 18145 (dummy `OM_API_KEY`, dead service URLs) with a scripted fake model on 18144. Overview H1 `Your market, in view.` and the nav (Overview, Watches, News, Strategies, Channels, Connections, Venues, Receipts, OM Chat); **Watches** → `/alerts` listing all four lane watches (`2 Enabled`, `2 Paused`). Evidence: `http://127.0.0.1:8098/verify-om-maint-20261109/r1/`.*

*Re-driven 2026-11-09 (nightly), tree `5bfa0ccf6` (origin/main, v0.492.0), guest lane on 18143, booted with no guest 429. Overview, Watches (`/alerts` row for `lane-probe`), the detail page at `/alerts/lane-probe`. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261109/r1/` (`overview.*`, `watches.*`, `detail.*`).*

*Re-driven 2026-11-08 (nightly), tree `5590b4d1c` (origin/main, v0.492.0), guest lane on 18141, booted in 2 s with no guest 429. 1440x900: Overview (`Your market, in view.`, `Watch activity`, `Workspace`), Watches at `/alerts` (`region "Watches"`, `1 watch`, `lane-probe` with `Pause`), and `/alerts/lane-probe` (`Sources and schedules`, `Connected steps`). Not re-driven: News, Strategies, Channels, Connections, Venues, Receipts. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261108/r1/` (`overview.png`, `alerts.png`, `detail.png`, `*.aria.txt`).*

*Re-driven 2026-11-07 (nightly), tree `05f450fc5` (origin/main, v0.492.0), guest lane on 18141, booted with no guest 429. Overview `/` and Watches `/alerts` (two rows, `Pause` and `Resume`, the `Search watches` box, four status filters) and `/alerts/lane-probe`, by role and name at 1440x900. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261107/r1/` (`01-watches.png`, `02-watch-detail.png`, `03-overview.png`, `dash-*.snap.txt`).*

*Re-driven 2026-11-06 (nightly), tree `50fcc594b` (origin/main, v0.492.0), guest lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), booted at 19:18Z with no guest 429, host load average 10 falling to about 3.3, `bun run build:dashboard` (693 KB). Every route's heading: `/` `Your market, in view.` and `Watch activity`, `/alerts` `Watches`, `/news` `News` and `Daily brief`, `/strategies` `Strategies` and `Strategy digest`, `/channels`, `/connections` (`AI model`), `/venues`, `/receipts`, `/alerts/lane-probe` (`Choose how you hear about updates`); the nav's nine links in order. Evidence: `http://127.0.0.1:8098/vom-nightly-20261106/r1/` (`00-overview.png`, `01-alerts.png`, `02-watch-detail.png`, `aria/dash_*.txt`).*

*Re-driven 2026-11-05 (nightly), tree `3a0ea623e` (origin/main, v0.492.0), guest lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), booted in 2 s at 19:19Z with no guest 429, host load average about 4.4, agent-browser at 1440x900. Every route's first heading rendered: `/` `Your market, in view.`, `/agent` `Conversations`, `/alerts` `Watches`, `/alerts/lane-probe`, `/news`, `/strategies`, `/connections`, `/channels`, `/venues`, `/receipts` (the last three after one `ERR_NETWORK_CHANGED` retry each). Evidence: `http://127.0.0.1:8098/vom-nightly-20261105/r1/` (`dash_*.png`, `dash_*.aria.txt`).*

*Re-driven 2026-11-04 (nightly), tree `9acb5fb56` (origin/main, v0.491.0), guest lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), booted in 2 s at 19:19Z with no guest 429, host load average about 3.5. Bundle rebuilt from this tree (692,671 bytes). H1s: `/` **Your market, in view.**, `/alerts` **Watches**, `/alerts/lane-probe` **lane-probe**, `/news` **News**, `/strategies` **Strategies**, `/channels` **Channels**, `/connections` **Connections**, `/venues` **Venues**, `/receipts` **Receipts**, `/agent` **What can I help with?**, all on the first load (no Chrome retry tonight); `/strategies/does-not-exist` had no H1 at 3 s. Not re-driven: the Paper tab. Evidence: `http://127.0.0.1:8098/vom-nightly-20261104/r1/` (`dash/dash-10…20`).*

*Re-driven 2026-11-03 (nightly), tree `777ee7f21` (origin/main, v0.488.0), lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 2.8; the first `up` died on a guest sign-in 429 (35 minutes) and the lane booted in 3 s at 19:55Z. Bundle rebuilt from this tree. H1s: `/` **Your market, in view.**, `/alerts` **Watches**, `/alerts/lane-probe` **lane-probe**, `/news` **News**, `/strategies` **Strategies**, `/channels` **Channels**, `/receipts` **Receipts**, `/agent` **What can I help with?**; `/connections` and `/venues` first loaded Chrome's `Your connection was interrupted` page (`ERR_NETWORK_CHANGED`, daemon healthy) and rendered **Connections** and **Venues** on a retry; `/strategies/does-not-exist` had no H1 at 3 s. Evidence: `http://127.0.0.1:8098/vom-nightly-20261103/r1/` (`dash-10…20`, `dash-retry_*.png`).*

*Re-driven 2026-11-02 (scheduled maintenance), tree `587ce2d0b` (origin/main, v0.480.3), lane on 18168 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 5. Bundle rebuilt from this tree (`bun run build:dashboard`). H1s: `/` **Your market, in view.**, `/alerts` **Watches**, `/strategies` **Strategies**, `/channels` **Channels**, `/connections` **Connections**, `/news` **News**, `/venues` **Venues**, `/receipts` **Receipts**, `/agent` **What can I help with?**; `/strategies/does-not-exist` had no H1 at 2.5 s. Main navigation: Overview, Watches, News, Strategies, Channels, Connections, Venues, Receipts, OM Chat (opens in a new tab); the **Watches** link lands on `/alerts`.*

*Re-driven 2026-11-02 (nightly), tree `2567b7974` (origin/main, v0.480.3), lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 4. On a bundle built from this tree: `/` H1 `Your market, in view.` with `Watch activity` and the nine-link `Main navigation` (no onboarding block: the home already held watches); the `Watches` nav link landed on `/alerts` (H1 `Watches`, `Create watch`, `All watches 4`, `Search watches`, `Folder`, the `Watches` region with a `Select <label>` checkbox, link and `Pause` per row); `/alerts/lane-probe` H1 `lane-probe` with `Choose how you hear about updates`; `/news` (`Daily brief`), `/strategies` (`Strategy digest`) and its `Paper` tab (`verify-book: equity`, `Open lots`, the `ACCOUNT` column with both books), `/channels`, `/connections` (`AI model`, read-only), `/venues`, `/receipts`, `/agent` (`Conversations`, `What can I help with?`). `/strategies/does-not-exist` rendered only the shell on the first read, `Back to Strategies` at 6, 12 and 18 s and nothing at 24 s (the flicker). The challenged feed's detail page read `broken`, `challenging this machine since …` and `Firecrawl can read it for you`. Evidence: `http://127.0.0.1:8098/vom-nightly-20261102/r1/` (`overview.png` … `strategy-unknown.png`, the `.aria.txt` pairs).*

*Re-driven 2026-11-01 (nightly), tree `7ce379c45` (origin/main, v0.480.3), lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 2.9. On a bundle built from this tree (`apps/dashboard/src` unchanged since `dfefe0a21`). Every route rendered its H1: `/` (`Your market, in view.`, the nine nav links, `Restart daemon`, `region "Watch activity"`), `/alerts` (`Watches`: `Create watch`, `Select visible watches`, one `checkbox "Select <label>"` per watch, five `Pause` and one `Resume` button for the six watches, `searchbox "Search watches"`, `combobox "Folder"`), `/alerts/lane-probe` (H1 is the label; `Edit watch`; `Setup`/`History`/`Delivery`/`Settings`; `Sources and schedules`, `Connected steps`, `Choose how you hear about updates`), `/news` (`Daily brief`, `Recent fires`, `Watches`), `/strategies` (`Strategy digest`; the Paper tab's paragraph, `ACCOUNT`…`REALIZED P&L` headers and the `verify-book` row), `/channels` (`Connect webhook`), `/connections` (`AI model`, `Coding agents`), `/venues`, `/receipts` (`No receipts in the last 24 hours.`), `/agent` (`Conversations`, `What can I help with?`). Clicking `Watches` landed on `/alerts`. `/strategies/does-not-exist` flickered again: the 404 text at 3, 6, 9 and 15 s, `Loading…` at 12 s. One oddity: on the first walk, three consecutive loads (`/strategies`, `/channels`, `/connections`) came back as Chrome's `chrome-error://chromewebdata/` page (`Your connection was interrupted`) while `/healthz` answered in under a millisecond and the lane log showed nothing; the retry four minutes later rendered all three. Evidence: `http://127.0.0.1:8098/vom-nightly-20261101/r1/` (`dash-*.aria.txt`, `dash-*.png`, `cli/dash-strategy-404-samples.txt`).*

*Re-driven 2026-10-31 (nightly), tree `dfefe0a21` (origin/main, v0.480.2), lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 1.6, on a bundle built from this tree (`apps/dashboard/src` unchanged since `3cb50a821`). Every route rendered its H1: `/` (`Your market, in view.`, `Restart daemon`, `region "Watch activity"`), `/alerts` (`Watches`: `Create watch`, `Select visible watches`, one `checkbox "Select <slug>"` and `Pause` per watch, `searchbox "Search watches"`, `combobox "Folder"`), `/alerts/lane-probe` (H1 is the label; `Edit watch`; `Setup`/`History`/`Delivery`/`Settings`; sections `Sources and schedules`, `Connected steps`, `Choose how you hear about updates`), `/news`, `/strategies` (Paper tab: the paragraph, `ACCOUNT`…`REALIZED P&L` plus a second table's `TIME`/`WATCH`/`OUTCOME`/`PRICE`/`REASON` headers, row `verify-book`), `/channels`, `/connections` (`AI model`, `Coding agents`), `/venues`, `/receipts` (`No receipts in the last 24 hours.`), `/agent` (`Conversations`, `What can I help with?`). `/strategies/does-not-exist` flickered again: the 404 text at 3 and 6 s, `Loading…` at 9 and 12 s, the 404 text at 15 s. Clicking the `Watches` link landed on `/alerts`. Evidence: `http://127.0.0.1:8098/vom-nightly-20261031/r1/` (`dash-*.aria.txt`, `dash-*.png`).*

*Re-driven 2026-10-30 (scheduled maintenance), tree `3cb50a821` (origin/main, v0.478.0), fresh lane on 18165, host load average about 140. Every route rendered its H1 on the 2026-10-27 dashboard bundle (the source is unchanged since): `/` ("Your market, in view."), `/alerts`, `/alerts/maint-1030`, `/agent`, `/news`, `/strategies`, `/channels`, `/connections`, `/venues`, `/receipts`. `/strategies/does-not-exist` read `Loading…` at 3 s, the flicker gap. The Overview **Watch fires** tile read 0 after two inbound fires. Evidence: `http://127.0.0.1:8098/verify-om-maint-20261030/r1/` (frames 20-30).*
*Re-driven 2026-10-30 (nightly, smoke depth), tree `3cb50a821` (origin/main, v0.478.0), lane on 18163, with a full `bun run build:dashboard` bundle (692,671 bytes). The nav listed Overview, Watches, News, Strategies, Channels, Connections, Venues, Receipts and `OM Chat (opens in a new tab)`. The H1s were `Your market, in view.`, `Watches` (with `Create watch` and the status filters `All watches 1`, `Enabled 1`, `Paused 0` and `Needs attention 0`), `News`, `Strategies` and `Strategy digest`, `Channels`, `Connections`, `Venues` and `Receipts`. `/alerts/probe-1030` read `working`. On a loaded host `/strategies` was blank for the first 6 s and rendered at 20 s. Not re-driven: the onboarding card, the `/strategies/<unknown>` flicker and the Overview tiles. Evidence is local only (the `8098` renderer did not answer): `artifacts/vom-nightly-20261030/r1/`.*

*Re-driven 2026-10-29 (scheduled maintenance, smoke depth), tree `7ec575e55` (origin/main, v0.467.0 plus #2194), fresh lane on 18161, with one inbound watch. `/` (**Your market, in view.**), `/alerts` (**Watches**), `/alerts/lane-probe`, `/agent`, `/news`, `/strategies`, `/channels`, `/connections`, `/venues` and `/receipts` rendered their headings with no page errors. After one inbound fire, the Overview's `Watch fires` tile still read `0`, with `/healthz` `alerts_fired_total: 0` (the known product gap). `/strategies/does-not-exist` rendered only the shell (217 characters, no heading). Evidence: `http://127.0.0.1:8098/verify-om-maint-20261029/r1/`.*

*Re-driven 2026-10-29 (nightly, smoke depth), tree `32ca0d6c7` (origin/main, v0.467.0), lane on 18103 with one watch: `/`, `/alerts`, `/alerts/probe-1029`, `/agent`, `/news`, `/strategies` (and its Paper tab), `/channels`, `/connections` (read only), `/venues` and `/receipts` rendered their headings and empty states. The Overview's `Watch fires` tile read `0 Since the daemon started` after two inbound fires. It reads `/healthz` `alerts_fired_total`, which counts condition fires only (product gap in the README). `/strategies/<unknown>` was not re-sampled. Evidence: `http://127.0.0.1:8098/vom-nightly-20261029/r1/`.*

*Re-driven 2026-10-28 (scheduled maintenance, smoke depth), tree `186030b63` (origin/main): `/`, `/alerts`, `/alerts/<slug>`, `/agent`, `/connections`, `/channels`, `/news`, `/paper` (shell only), `/receipts`, `/strategies`, `/strategies/does-not-exist` and `/venues` all rendered with no error text. Steps not named here keep the record below. Evidence: `http://127.0.0.1:8098/verify-om-maint-20261028/r1/`.*

*Verified: 2026-10-28, tree `a8fa10974` (origin/main, v0.466.0), fresh lane on 18104. The Overview showed `Your market, in view.`, the onboarding block (`Welcome to OpenMarket`, `Dismiss welcome`, `Create your first watch`, `More setup options ▸`), `Watch activity` with `See all`, `Workspace` with `Restart daemon`, and the nine-link `Main navigation`. `Watches` → `/alerts` showed `Create watch`, the filter chips (`All watches 1`, `Enabled 1`, `Paused 0`, `Needs attention 1`), the search box, `Folder` and a row with `Pause`. The other routes' headings matched: `/news` (columns `AGE`/`HEADLINE`/`WATCH`/`OUTCOME`; `WATCH`/`GOAL`/`STATE`/`LAST ACCEPTED`), `/strategies`, `/channels` (`Connect webhook`), `/venues` and `/receipts` (`No receipts in the last 24 hours.`). `/connections` was read only: Claude Code, Codex and Claude Desktop `Installed, not connected`; Cursor and OpenClaw `Not detected on this machine`. `/strategies/does-not-exist` still flickered, with `Loading…` at 12 s and 24 s over 30 s of 3 s samples, and `money/show` returned 404 `money_not_found`. `apps/dashboard/src` is unchanged since `8fe6a8432`. Previous stamp `8fe6a8432` is an ancestor (10 commits).*

The daemon serves a React SPA at `/`. It **used** to be a read-leaning window
onto daemon state; since v0.400.0 it also authors watches and embeds an agent
chat, each documented in its own entry ([watch authoring](./watch-authoring-ui.md),
[the agent panel](./agent-panel.md)). What remains here is the shell and the
observation surfaces: a daemon status pill, a left nav, and one page per concern
— Overview, Watches, News, Strategies, Computer, Channels, Connections, Venues and
Receipts, plus a link out to OM Chat. Overview shows watch counts and fires; a
fresh install also sees an onboarding checklist.

## Sub-features

- `dash-nav` moves between pages and writes a real path (`/alerts`, `/venues`).
  The nav LABEL and the route can disagree: `Watches` lives at `/alerts`.
- `dash-overview` shows four tiles (`Total watches`, `Needs attention`,
  `Watch fires`, `Channels`), daemon health and, on a fresh home, the
  onboarding wizard.
- `dash-computer` (`apps/dashboard/src/pages/computer.tsx`): h1 `Computer`,
  `The browser om owns: who drives each window.`, rows `Computer`, `Browser`
  and `Windows` (`0 of 4 in use`), a `Windows` region and a live-view canvas,
  and a `Take over` button that stays disabled until a window is picked. With
  no browser the `Browser` row reads `missing. Run om computer setup`.
- `dash-watches` lists metric alerts and event watches in one selectable list with
  status and last-update time, under the nav label `Watches` at `/alerts`.
- `dash-tables` renders News, Strategies, Channels, Venues and Receipts from
  their own RPC families.
- `dash-strategy-detail` opens one strategy at `/strategies/<id-or-slug>` from a
  slug link on `/strategies` (added since v0.329).
- `dash-header` reports daemon/check status and when it was last checked. The
  Overview's `Watch fires` metric shows fires since the daemon started.
- `dash-restart` restarts the daemon it is pointed at.
- `dash-channels` (`apps/dashboard/src/pages/channels.tsx`,
  `components/channel-editor.tsx`, `runner/http/rpc/channel.ts`): connect a
  webhook channel, send a test from its card, edit its URL, token and default
  flag, and remove it. Telegram, Discord and Slack are paired by `om setup`;
  their cards can be tested and removed here, but only webhook cards can be
  edited.

## How to get to it (user POV)

- Run `om dashboard`, which prints the URL and opens a browser.
- Or open the daemon's bind address directly.

## Driving it with control-om

Preconditions:

- `control-om doctor` reports `dashboard dist present`. Without the bundle the
  daemon does not boot at all, so a missing SPA is never the symptom you see.
- A browser session of your own: `export AGENT_BROWSER_SESSION=verify-om-<run>`
  and `agent-browser set viewport 1440 900`.

- **Open the root.** Run `agent-browser open "$(control-om url /)"` then
  `agent-browser snapshot -i -c`. A fresh lane shows heading `Your market, in
  view.` and the nav links `Overview`, `Watches`, `News`,
  `Strategies`, `Computer`, `Channels`, `Connections`, `Venues`, `Receipts`,
  `OM Chat (opens in a new tab)` (a rooms plug-in adds that last link, so a
  lane on the public entry shows nine) — note `Watches`, renamed from `Alerts`, and
  `Connections`, added in v0.400.0 — inside a `navigation "Main navigation"`
  landmark. Beside them a `Switch to light mode` theme toggle and an
  `Ask your agent` button.

  The Overview page itself was redesigned in v0.400.0 and no longer matches its
  old description. Its H1 is the headline `Your market, in view.`, NOT
  `Overview`; the level-2 page heading is gone; the restart control is
  `Restart daemon` inside a `region "Workspace"`; there is a
  `region "Watch activity"` with a `See all` link; and the onboarding block now
  reads `Welcome to OpenMarket` / `Dismiss welcome` / `Create your first watch`
  with a `Create a watch` link and `More setup options ▸`. The old
  `Pair a notification channel` step is gone: the channel step is renamed
  `Choose where updates arrive` and is now OPTIONAL, the only required step
  being `Create your first watch`. The collapsed view also has `More setup
  options ▸`; expanding it reveals optional `Connect a coding agent` and
  `Connect a trading venue` steps. The channel step offers a plain `Manage
  channels` link. A `copy` button still appears when a terminal or agent setup
  step is active; do not claim it is absent everywhere. The block is also
  state-dependent: it disappears once the home has a watch, so capture it on a
  genuinely fresh lane or not at all. On the fresh guest lane, the onboarding
  block showed `Welcome to OpenMarket`, `Dismiss welcome`, `Create your first
  watch`, and `More setup options ▸`.
- **Navigate by name.** Run
  `agent-browser find role link click --name "Watches"`, then
  `agent-browser get url` → `http://127.0.0.1:18101/alerts`. The label was
  renamed and the route was not, so drive by the label and assert the path. The
  route is a real path, not a hash, so the URL is assertable evidence on its own.
- **Read the list — there is no table any more.** v0.400.0 replaced the
  `/alerts` table with a selectable list, so every column assertion older than
  that is dead: there are no `columnheader` nodes at all. Run
  `agent-browser snapshot -c` on `/alerts` and assert the `region "Watches"`,
  which holds a `checkbox "Select visible watches"`, a `StaticText "N watch(es)"`,
  the line `Open a watch to manage its sources and steps`, and one `listitem`
  per watch carrying `checkbox "Select <label>"`, `link "<label>"`, the source
  count and goal as loose `StaticText`, a `time`, the status word, and a single
  action button reading `Pause` or `Resume` **according to the watch's state** —
  which makes that button the cleanest assertion on the page.
- **The page gained controls above the list**: a `Create watch` button (see
  [watch authoring](./watch-authoring-ui.md)), a
  `navigation "Filter watches by status"` holding `All watches N` / `Enabled N` /
  `Paused N` / `Needs attention N`, a `searchbox "Search watches"`, and a
  `combobox "Folder"` defaulting to `All folders`.
- **The strategy detail route.** `/strategies/<id-or-slug>` is a real route
  (`apps/dashboard/src/strategy-plane-full.tsx:27`; `app.tsx:101` spreads
  `{strategyRoutes}`), reached by clicking a slug on
  `/strategies`. On a guest lane there are no strategies to click, so drive it
  directly: `agent-browser open "$(control-om url /strategies/does-not-exist)"`
  renders the shell with `main` holding only a `Back to Strategies` link, and
  the H1 fallback moved in v0.400.0 — source gives `Strategy details` for
  `/strategies/<id>` and `Watch details` for the new `/alerts/<id>` — and driven
  at v0.400.0 the 404 branch rendered little beyond the shell, inconsistently
  between two reads. Do not pin a heading here; assert the `Back to Strategies`
  link. **The page does not settle: it flickers.** Driven at `ee8e3a7ab` and
  read every 3 s, `main` showed `No strategy named does-not-exist. Back to
  Strategies.` at 3, 6 and 9 s, `Loading…` at 12 s, the 404 text at 15 to 21 s,
  and `Loading…` again at 25 s. The ~12 s cadence looks like a refetch
  clearing the error state, but the cause is not isolated. The README's product-gap entry has a source hypothesis: a 3 s poll plus `retry: 1` resetting a no-data query to pending. `POST
  /rpc/v1/money/show` answers 404 `money_not_found` every time. The cycle
  explains 2026-10-23's slow `Loading…`, but not 2026-10-22's `Unavailable.`
  (a third branch, not seen since), with `apps/dashboard/src` unchanged across
  all three trees. Sample the text several times over 30 s and assert
  that the 404 text appears. A single read proves nothing. The flicker is a
  product gap (README). The populated page (signal state, fills, chart,
  transitions timeline, per-strategy digest) is `verified-unreachable` from a
  guest lane: it needs a strategy, which needs a signal and a paired venue.
  Report it that way rather than as empty.
- **Walk the other workspace routes.** `/news` (headings `Daily brief`, `Recent fires`, and
  `Watches`), `/strategies` (heading `Strategy digest`), `/channels`, `/venues`,
  and `/receipts`. Each renders its heading and guest-lane empty state. When
  populated, Receipts also shows `OID`, `Notional`, and `Status` alongside
  `Time`, `Alert`, and `Venue`. Driven at `42d044b02`: `/news` Recent fires has
  columns `AGE`, `HEADLINE`, `WATCH`, `OUTCOME` and its Watches table `WATCH`,
  `GOAL`, `STATE`, `LAST ACCEPTED`; `/channels` offers `Connect webhook`;
  `/receipts` reads `No receipts in the last 24 hours.`
- **Connections.** `/connections` (H1 `Connections`) has `heading "AI model"`,
  reading `not connected` on a guest, with a `Connect your first AI provider`
  disclosure, and `heading "Coding agents"` ("Optional. Connect an installed app
  to give it OpenMarket tools and skills."). Each agent row (Claude Code, Codex,
  Cursor, Claude Desktop, OpenClaw) reads `Installed, not connected` with a
  `Connect` button, or `Not detected on this machine` with a disabled one.
  **Never press `Connect` from a lane.** The rows reflect the REAL machine's
  installed apps. `POST /rpc/v1/integrations/connect` runs the CLI's own
  wiring path for that client (`runner/http/integrations-api.ts`), so a press
  from a lane would rewire the operator's real Claude Code or Codex to the
  lane, and that change outlives it. Driven read-only at `42d044b02`.
- **Prove a cross-surface change.** Create or fire something through the CLI,
  then reload the page and assert the row. The dashboard polls every 3s, so a
  reload is not required, but a reload makes the evidence unambiguous.
- **Proof.** Capture the pair per page you are claiming:
  `agent-browser snapshot -c` into `<page>.aria.txt` and
  `agent-browser screenshot <page>.png`. Both must show the nav and the page
  heading so the frame identifies itself.

### Channels: connect, test, edit and remove a webhook (added 2026-11-10)

The dialog cannot save a loopback or LAN URL: it never sends
`allowPrivateNetwork`, and the network guard refuses the target. Prove that
refusal, then seed a loopback channel from the CLI so the rest stays local.
Run a listener on a second assigned port that logs each POST's path, whether
an `Authorization` header came, and the body.

```bash
agent-browser open "$(control-om url /channels)"        # heading "Channels", button "Connect webhook"
agent-browser find role button click --name "Connect webhook"   # dialog "Connect a webhook"
agent-browser find role textbox fill 'vom-hook' --name "Channel name"
agent-browser find role textbox fill 'http://127.0.0.1:<hook-port>/hook' --name "Webhook URL"
agent-browser find role button click --name "Connect channel"
#   alert: "Webhook URL target is blocked by OpenMarket's network guard. Use a public http(s)
#   endpoint, or re-run setup with --allow-private-network …"
control-om om -- setup webhook --name vom-hook \
  --webhook-url http://127.0.0.1:<hook-port>/hook --allow-private-network --format json
#   {"ok":true,"channel":{"name":"vom-hook","adapter_id":"webhook"},…}; setup itself POSTs one test
```

Reload `/channels`. The card reads `vom-hook`, `webhook`, `default` and `no
deliveries yet`, with **send test**, **Edit channel** and **Remove channel**.

- **send test** POSTs `{"event":"test","title":"OpenMarket test",…}` to the
  listener, and the card reads `sent` / `delivering`.
- **Edit channel** opens **Edit webhook**. The name is disabled, **Replace
  webhook URL** is blank ("Leave blank to keep the saved URL"), and **Bearer
  token** sits under the **Authentication (optional)** disclosure. Fill the token
  and press **Save changes**. `control-om om -- setup list --format json` then
  shows `bearer_token` beside the kept `allow_private_network`, and the next test
  carries `Authorization`. The URL is masked (`***hook`).
- **Remove channel** opens **Remove vom-hook?** (**Cancel**, **Remove
  channel**). With no watch routed to it, one press removes it and the page
  reads "No channels yet."; `setup list` is `[]`.
- With a watch routed (`watch create vom-routed --inbound --notify-channel
  vom-hook`), the first press keeps the dialog open: "These watches currently
  use this channel: vom-routed", and the button becomes **Remove and
  disconnect watches**. Pressing it removes the channel. `watch show
  vom-routed` then reads `the channel 1 is not set up → om setup` and
  `Notify: … → 1 (missing)`. It names the channel's store id, not `vom-hook`.

The dialog's **Connect channel** path with a public URL, and a real watch
delivery to the channel, were not driven.

## Gotchas

- **Do not click `restart` unless restarting the lane is the point.** It
  restarts whatever daemon the page is pointed at.
- The header pill reports daemon/check state (the fresh lane read `Live · Last
  checked 39s ago`). Fire count is the Overview's separate `Watch fires`
  metric, not part of the pill.
- The header can read `Needs attention` when strategy health reports unmanaged
  exits; it is an additional status branch, not a generic watch status.
- A plan-usage pill can appear beside daemon status when a signed-in plan nears
  its hold threshold. A fresh guest lane has no plan pressure, so the pill stays
  absent.
- The SPA is bundled into the daemon at module load from
  `apps/dashboard/dist/assets/app.js`. Editing `apps/dashboard/src` changes
  nothing a lane serves until `bun run build:dashboard` runs — and
  `bun run dashboard:stubs` writes *stub* assets, which boot the daemon and
  render nothing useful. Check which of the two you have before reporting a
  blank page.
- For UI iteration the dashboard has its own Vite dev server
  (`cd apps/dashboard && bun run dev`) that proxies `/rpc/*`, `/healthz` and
  `/events/v1` to `127.0.0.1:31337` — the **operator's** daemon, by default. It
  is not a lane and this skill does not drive it.
- The strategy OSS-export swap was renamed in v0.400.0: the empty variant is now
  plain `apps/dashboard/src/strategy-plane.ts` and the real one
  `strategy-plane-full.tsx`, so the old `strategy-plane-absent.ts` no longer
  exists under that name. It and its server-side siblings
  (`openapi-strategy-absent.ts`, `rpc/registry-strategy-absent.ts`) are a
  BUILD-TIME swap for the separate Apache-2.0 OSS export, performed by
  `release/export-manifest.ts`, mirroring the existing `rooms-gui`/`-absent`
  pattern. No lane `control-om` drives ever uses them: Strategies stays an
  unconditional nav item and route pair. Do not read those filenames as a
  runtime toggle.
- **`/paper` is not a route in any lane build, and a link points at it anyway.**
  The standalone Paper page, its nav entry and its route live in
  `apps/dashboard/src/paper-plane.tsx` and mount only when
  `strategyRoutes === null` — the OSS export, where the strategy plane is
  swapped for its empty twin. This build imports `strategy-plane-full`, so the
  condition is never true. Driven: `/paper?account=<id>` renders the shell with
  an EMPTY `main` — no content, no 404 message. The "paper book" link on a
  strategy detail page points there unconditionally
  (`pages/strategy-detail.tsx`), so it dead-ends on a blank page. Reported to
  the operator as a product gap; reach Paper through the `/strategies` tab.
- Nav items are `link` role, not `button`. `find role button --name "Watches"`
  finds nothing — and neither does `find role link --name "Alerts"`, which is
  the failure a stale recipe hits first.
- The whole shell reports as one `generic ... clickable [onclick]` node whose
  accessible name is every nav label run together. Scope snapshots or read the
  children; do not assert on that blob.
