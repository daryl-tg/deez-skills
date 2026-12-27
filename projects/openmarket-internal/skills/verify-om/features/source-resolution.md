# Source resolution: one resolver for any source

*Re-driven in part 2026-12-28 (nightly), tree `afc721de1` (origin/main, v0.513.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`) with `OM_FEED_ALLOW_LOOPBACK=1`: `om watch <page> --yes` found and took the page's feed (`feed_created`, with the page offered instead), and `research page` on a loopback address is `page_read_blocked`. No drift. Not re-driven: a page watch, `watch resolve`, `client-name`. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261228/r1/` (`cli/16-source.txt`).*

*Re-driven in part 2026-12-23 (nightly), `client-name` only (#3046), tree `442ad7834` (origin/main, v0.512.0+internal), guest lane on 18120 through `bootstrap.internal.ts` with `OM_FEED_ALLOW_LOOPBACK=1` and a header-logging stub. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261223/r1/` (`logs/stub2.log`, `cli/60-*` to `cli/63-*`)*

*Re-driven 2026-12-21 (nightly), tree `ae426e9ff` (origin/main, v0.511.0+internal), lane on 18120 through `bootstrap.internal.ts` with `OM_FEED_ALLOW_LOOPBACK=1` and an `openai-compatible` model variable on the lane and the CLI. One scratch `Bun.serve` on 18121 was both the origin (`/news`, `/feeds/news.xml`, a mode file for the wall) and a fake chat-completions server. Driven end to end with no drift: `url-default`, `url-dry-run` (the feed form, and for the first time the page form with a model: `mode`, `cost`, `cadence`), a `--diff-only` page watch, the wall (`GET /news challenge`), `resolve` and `resolve-json`, `apply`, both `refusals` and `pages.renderer`. Not driven: the site-rule, directory, API and connector rungs, the Chrome render rung. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261221/r1/` (`cli/01-*` to `cli/14-*`, `stub.log`, `stub.ts`; text only, no gallery).*

*Re-driven 2026-12-01 (nightly), tree `0cdd5aa108` (origin/main, v0.501.0+internal), guest lane on 18150 through `bootstrap.internal.ts` with `OM_FEED_ALLOW_LOOPBACK=1` on the lane and the CLI, the helper's origin stub on 18151. First live proof of `om watch <url> --dry-run` (`url-dry-run`): the feed form in JSON and text, nothing saved, and the page form's `llm_not_configured`. Not re-driven: `url-default`, `resolve`, the renderer and the fake-model recipes. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261201/r1/` (`cli/dry*.txt`, `cli/wl0.txt`, `cli/wl1.txt`).*

*Verified: 2026-11-24 (nightly), tree `26d502c689` (origin/main, v0.496.0+internal), guest lane on 18188 through `bootstrap.internal.ts`, a scratch fake model on 18191 and a loopback source stub on 18192 (`OM_FEED_ALLOW_LOOPBACK=1` on the lane and the CLI). First proof on main: f838c0d73b landed the resolver after 2026-11-22. Driven: `om watch <url>` taking the linked feed by default and the page with `--prefer page`; `om watch resolve` on a walled page in text and JSON; its `Apply:` edit moving the source and keeping its id; the `watch_source_not_resolvable` refusal on a healthy feed; an unknown source; `pages.renderer` in `config get`. Not driven: the site-rule and directory rungs, the API and connector rungs, the local Chrome render rung, the composer card's cost row, `watch source add` through the ladder. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261124/r1/` (`cli/10` to `cli/18`, `cli/breadth/33-config-renderer.out`).*

*Earlier: verified 2026-11-06 on branch `daryl/watch-source-resolution` (PR #2383, tree `e12ec7b94`), where a pasted Fed press-release page became `feeds/press_all.xml` (20 items), a Reddit share link became the post's `.rss` (53 items) and a script-built page rendered in local Chrome. Evidence: `~/Documents/dev-notes/om-source-resolution/evidence/`. Those real-site results were not re-driven on main.*

When a person pastes an address, om takes the best read it can prove: a feed, a site-rule feed or an API before the page itself. When a page source later stops (a bot wall, a login wall, an origin cooldown, a script shell or a feed address that answers a web page), `om watch resolve` looks for another way in and prints the command that switches to it.

## Sub-features

- `url-default` — `om watch <url>` with no `--prefer` takes the best proved read before the page. On the stub it printed `feed_created (feed)`, `feed: <origin>/feeds/news.xml`, `instead: watch the page (om watch --prefer page <url>)`, `reads: no source-read model request per poll` and `now: 5 items, newest <date>`, then `note: The feed is the free path: no source-read model request per poll (judging may still use the configured classifier).` (live 2026-12-21). `--prefer page` keeps the page (`created (page)`), and `--prefer feed` takes feeds only.
- `url-dry-run` (#2758, live 2026-12-01 at `0cdd5aa108`) — `om watch <url> --dry-run` reads the address once and saves nothing. On a loopback RSS stub it answered `{"status":"dry_run","dry_run":true,"notes":["Nothing was saved; run it again without --dry-run to watch it."],"mode":"feed","feed_url":"<url>"}`, and the text form printed `<url>: dry_run (feed)`, `  feed: <url>`, `note: Nothing was saved; …`. `watch list` was unchanged after it. A page with no feed on a home with no model is refused as without `--dry-run`: exit 2 `llm_not_configured` `No AI credential is configured on this home; a page watch needs one for its setup read and its reads on change.` With a model the page form answers `mode`, `cost` and `cadence` (live 2026-12-21 with `--prefer page` on an `openai-compatible` model: `"mode":"page","cost":"one model request on your self-hosted model server per change","cadence":"every 15 min"`), or `feed_candidates[]` (source). The same commit lets `om watch "<sentence>" --yes` create from a number sentence and names the failing field in a door refusal (`subjects.0: Too big: …`; source, needs a model).
- `resolve` — `om watch resolve <watch> <source>` takes exactly two positionals plus `--format text|json`. `<source>` is a source id (`src_…`) or the source's name. It runs no model. On a walled page whose last good read linked a feed, the text reads:
  - `Source: <name> · <reason>` (the stored verdict, for example `bot wall suspected` or `origin cooldown`);
  - `Found: the page linked this feed when om last read it · 5 items`;
  - `Reads: <feed url>`, `Cost: free`;
  - `Apply: om watch edit <watch> --source-id <src> --source 'feed:<url>'`.
  With nothing found it prints `Found: nothing else answered (its site rules, the feeds it links, the APIs om reads)` and no `Apply:` line.
- `resolve-json` — `--format json` returns `watch_id`, `watch_slug`, `source_id`, `source_name`, `reason`, `current {adapter, address, rung}`, `read` (`null`, or `{rung, address, adapter, cost, items, newest, why}`) and `apply` (`null`, or `{command, edit {id_or_slug, source_id, source {kind: "listener", stream_ref, latency_class}}}`). A linked feed reads `rung: "declared"`, `cost: "free"`. `apply` is `null` when nothing proved out, and when the best read is the page itself.
- `apply` — running the printed `om watch edit` prints `source moved: <page> → <feed>`. The source keeps its id, and its adapter becomes `feed`.
- `refusals` — a source that is not stopped answers `watch_source_not_resolvable`, exit 2: `Source "<name>" of <watch> is not stopped by a wall, a script shell or a page, so no other read is looked for.` A source name the watch does not have answers `watching_unknown_source` (`"<x>" is not a source on this watch; sources: "<names>"`).
- `renderer-setting` — `pages.renderer` (`auto` or `off`, default `auto`) decides whether a script-built page renders in this machine's Chrome; `OM_PAGES_RENDERER` overrides it. `auto` does nothing without a local Chrome or Chromium.
- `reach` — `watch_source_resolve` is a tier 1 read on the agent, MCP and CLI catalogues. A hosted assistant gets the terminal command, not a card. It is one of the 497 tools on the full stdio face.

- `client-name` (#3046, live 2026-12-23): the names om sends to outside sites carry no company name, address or URL.
  - A feed poll, page watch or `om research page` sends a browser name first and, on a plain 403, `om/<version>`. The name a host accepted is remembered and sent first next time. Live on `om research page` (both names, 4 ms apart) and then a feed on the same host (`om/0.512.0` at once).
  - An X source sends `om event-watch` (live, see [x-handle-watches.md](x-handle-watches.md)). SEC hosts get `om/<version> feed-watch`, link resolution `om/<version> link-resolve` and the GDELT backfill `om-backfill` (source: no loopback door).
  - A read sec.gov refuses is never handed to another reader or to om's browser (source). One real `om research page` of a sec.gov page answered normally on 2026-12-23.

## How to get to it (user POV)

- Paste an address: `om watch <url>`, or ask om chat to watch a page.
- When a watch's status names a wall or a cooldown on a page source, run `om watch show <watch>` for the source id, then `om watch resolve <watch> <source>`. Run the printed `Apply:` command to switch.

## Driving it with control-om

Needs a lane, a loopback stub and a model variable for the page source (a page watch refuses with no model credential, even `--diff-only`). No real model is called.

1. Write a scratch `Bun.serve` on an agent port (18192 here) that serves `/news` as readable HTML with an `<a href="/feeds/news.xml">` **in the body**, `/feeds/news.xml` as RSS with 5 items, and a mode file that turns `/news` into `403` with `cf-mitigated: challenge`.
2. `control-om up --port <p> --env OM_FEED_ALLOW_LOOPBACK=1 --env OPENMARKET_LLM_PROVIDER=openai-compatible --env OPENMARKET_LLM_BASE_URL=http://127.0.0.1:<fake>/v1 --env OPENMARKET_LLM_MODEL=fake`. Export `OM_LANE_PORT=<p>` and the same four variables for every CLI call.
3. `control-om om -- watch http://127.0.0.1:<stub>/news --yes` takes the feed (`url-default`).
4. `control-om om -- watch http://127.0.0.1:<stub>/news --prefer page --diff-only --every 60s --yes` adds a page watch. Note its watch id and, from `watch show <w> --format json`, its source id. It prints `created (page)`, `reads: diff only, no model reads …`, `checked: every 1 min` and `now: 0 items, 0 stored as opening items`.
5. Flip the mode file to the wall and wait for the next 60 s check. The stub log shows `GET /news challenge`.
6. `control-om om -- watch resolve <w> <src>`, then the same with `--format json` (`resolve`, `resolve-json`).
7. Flip the stub back, run the printed `om watch edit …` and read `source moved:`. `watch show <w> --format json` keeps the source id with `adapter: "feed"`.
8. `control-om om -- watch resolve <feed watch> <its src>` exits 2 with `watch_source_not_resolvable`.

### The names om sends (added 2026-12-23)

1. Run a loopback stub that logs each request's `User-Agent` and answers `403`, with no `cf-mitigated` header, to any name starting `Mozilla/`.
2. `OM_PAGE_READ_ALLOW_ORIGIN=http://127.0.0.1:<port> control-om om -- research page http://127.0.0.1:<port>/doc --format json`: the log shows the browser name, then `om/<version>`. Without the variable the call exits 2 `page_read_blocked`.
3. `watch create "x" --source feed:http://127.0.0.1:<port>/news.xml` on the same host: the log shows `om/<version>` only. Use a fresh home to see both names again.

## Gotchas

- The `declared` rung reads the links in the page's stored readable text, not its `<head>`. A stub that only declares `<link rel="alternate" type="application/rss+xml">` gets `Found: nothing else answered` once walled, though `om watch <url>` still found that feed while the page was readable. Put a visible body link to the feed in the stub (2026-11-24).
- Every watch on one origin shares the origin's cooldown. After one walled check, a second page watch on the same stub read `origin cooldown`, not `bot wall suspected`; resolve treats both as stopped.
- The resolver does not re-fetch a walled page. It does fetch the feeds and APIs it tries, so the stub must keep the feed readable.
- `om watch run-now` is not a verb; `om watch run-now <w>` is read as compose text. Use `om watch run now <w>`.
- The status row for a walled page shows the Firecrawl offer, not resolve, when Firecrawl can be set up (deliberate precedence).
- Reddit 429s this machine on and off (the operator's daemon polls several Reddit feeds from the same IP); a site-rule feed then lands with `now: not read yet: <host> is rate limiting this machine`.
- A script-built page's render is best-effort on a slow network: on 2026-11-06 `app.uniswap.org` refused with `Already rendered in this machine's Chrome and still unreadable.`
- No production connector ships (PandaScore was removed 2026-11-06 as too operator-specific); the `connector` rung is tested with a neutral fake only.
- `control-om down --port <p>` ignores `--port` without `OM_LANE_PORT` exported.
- One `Bun.serve` can be both the origin and the fake model: answer `/v1/models` and `/v1/chat/completions` beside `/news`. A fake that answers every completion with `ok` leaves the feed watch at `the judge answered badly: its answers could not be read after 7 calls`. That does not touch resolve, which runs no model (2026-12-21).
