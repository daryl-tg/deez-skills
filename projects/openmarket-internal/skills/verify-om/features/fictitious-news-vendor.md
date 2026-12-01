# Fictitious news: generated test posts on a dev home

*Re-driven 2026-12-02 (nightly), tree `3d72c81c6f` (origin/main, v0.501.0+internal; #2826), guest lane on 18152 through `bootstrap.internal.ts` with `OM_DEV=1`. First live proofs over MCP stdio: `news_add` (created, then `exists` with `not_applied`, then `not_found` naming the streams), `news_packages` empty, `news_package_streams` `not_found`, `news_catalog` with `feed` and `fires`, and the overview's status line without the config path. Refused for a guest: `news_preview` over MCP, and `om news add` and `om news preview` on the CLI. Re-observed: the `a absolute path` refusal. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261202/r1/` (`cli/16*`, `cli/170-*`, `cli/171-*`).*

*Verified: 2026-12-01 (nightly), tree `0cdd5aa108` (origin/main, v0.501.0+internal; #2803, #2812, #2814, #2795, #2800), guest lane on 18150 through `bootstrap.internal.ts`, restarted with `OM_DEV=1` and `OM_FEED_ALLOW_LOOPBACK=1`. Driven: the four settings and their refusals; the CLI's guest refusal on `om news catalog --provider synoptic`; over MCP `news_catalog` listing the generated stream; a watch on `synoptic://stream/vom-daily` backfilled with 12 marked posts; a paper `book` step accepted on that watch and a live `order` step refused `watching_dev_gated_money`. Not driven: `timing` (`leads`, `lags`, `min_move_pct`, `miss_share`, #2814), `direction`, `stamp_delay`, `news.history.vendors fictitious` in a backfill, the refusal on a home without `OM_DEV=1`. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261201/r1/` (`cli/fc*`, `cli/sb*`, `cli/cat*`, `cli/mcp-fict*`, `cli/wfic*`, `cli/wbf.txt`, `cli/ejl.txt`, `cli/book1.txt`, `cli/ord4.txt` to `cli/ord6.txt`).*

A developer can point a home's Synoptic streams at generated posts instead of
the Synoptic API. A config file names the streams and their schedules. Every
post is marked: its text starts with `[fictitious]`, it carries `test_post:
true`, and its link is on `fictitious.invalid`. It works only on a dev home,
which is a daemon started with `OM_DEV=1`. Live money never runs on a watch that
reads it, but a paper book step does.

## Sub-features

- `fictitious-settings` (live): four settings, all `om config set <key> <value>`.
  `config set` takes no `--format` (`unknown option '--format'`).
  - `news.fictitious.config`: an absolute path to a JSON or YAML file. A relative
    path is refused `news.fictitious.config must be a absolute path.` (sic).
  - `news.synoptic.backend`: `api` (the default) or `fictitious`. Another value is
    refused `news.synoptic.backend must be one of: api, fictitious.`
  - `news.fictitious.seed`: free text, default `fictitious`. The CLI accepts it on
    a home without `OM_DEV=1`; the gate applies when the vendor is used.
  - `news.history.vendors` can name `fictitious` (see
    [watch-lifecycle-cli.md](watch-lifecycle-cli.md) `backfill-action`).
- `fictitious-config` (live for the minimum file): `streams[]`, each with `id`
  (lowercase letters, digits and `-`), `name`, `from` (a date) and `schedule`
  (`{dates}`, `{every}`, `{per_day}` or `{slots_utc}`). Optional: `until`,
  `description`, `text.templates` and `vars`, `timing`, `stamp_delay`,
  `direction`, `match.query`. The schema is strict. Keys beside `streams` are
  ignored. `timing` is `"random"`, `{leads}` or `{lags}` (a series pick with,
  since #2814, `min_move_pct` and `miss_share`), `{shifted_from, seed}` or
  `{copy_of}`; a stream sets at most one of `keep_misses_every` and `miss_share`
  (source).
- `fictitious-catalog` (live over MCP): `news_catalog {provider: "synoptic"}`
  lists each stream as `{id, label: <name>, description: "Fictitious test posts:
  <name>."}`. `watching_overview` reads `news synoptic: ready, fictitious: 1
  generated streams` (since #2826 it no longer names the config file; a
  catalog entry still reads `Fictitious test posts: <name>.` and names no
  timing or source series). `news_catalog {"provider":"synoptic","feed":"<id>","fires":3}`
  adds `detail` `{entry, owned: null, held: false, entitled: false, fires: null}`
  on a guest: no recent posts there, although #2826's note says a stream's
  detail lists them (README, Known product gaps). `news_packages {}` answers
  `entries: []`, and `news_package_streams {"package":"x"}` `not_found`
  `Synoptic stream package not found: x`. `news_preview {"feed":"<id>"}`
  refuses a guest over MCP too: `guest_not_allowed`. The CLI `om news` group refuses a guest
  first, whatever the backend: `om news catalog --provider synoptic` exits 2
  `guest_not_allowed`, on a dev home too.
- `news-add` (#2826, live over MCP 2026-12-02): `news_add {"feed":"vom-daily","classifier":"accept_all"}` follows the stream, records it as a feed and creates the watch that delivers it: `feed {kind: "managed"}`, `stream_ref {adapter: "synoptic", channel: "posts", extra: {stream_id}}`, `watch {status: "created", watch_slug: "news-synoptic-vom-daily-<date>", classifier_mode: "accept_all", brief_auto_scheduled: true, brief_time_label: "08:00"}`. A second call with `goal` answers `status: "exists"` and `not_applied: ["goal"]` (the watch keeps its own). An unknown stream is `not_found` `fictitious stream not found: nope-stream`, hint `Streams: vom-daily.` It works for a guest over MCP; the CLI `om news add <feed> [--goal] [--classifier accept_all|llm_every_event]` is refused by the group's guest gate. On the real API a paid stream is `purchase_required` and nothing is added (source).
- `fictitious-watch` (live): a watch on a stream is a listener source
  `{"adapter":"synoptic","channel":"posts","extra":{"stream_id":"<id>"}}`.
  `open` emits nothing, so a backfill is the read. `om watch backfill --watch
  <slug> --from <iso>` answered `events_received: 12`, `appended_count: 12`
  for `per_day: 3` from 2026-11-26, and the journal rows read `[fictitious] The
  panel released a short statement.`, `publisher: Fictitious`, `url:
  https://fictitious.invalid/<stream>/<id>`.
- `dev-gated-money` (#2795, #2800; live): a watch that reads a dev-only source
  refuses a live money step: `watching_dev_gated_money` `<watch> reads
  "synoptic" (synoptic, a dev-only source), and a live money step runs on it:
  live money never runs on dev-only data.`, hint `Book on a paper account,
  remove the dev-only source, or keep live money steps off every watch that
  reads this one.` A paper `book` step on the same kind of watch is accepted and
  waits for its arm. Source only: the check follows every watch that reads
  this one, and a backfill of a watch that reaches live money skips the
  `fictitious` history vendor and lists it as skipped.

## How to get to it (user POV)

- Start the daemon with `OM_DEV=1` (the dev rig maps `OM_DEV_COMPONENTS=1` onto
  it, and `om service install` keeps it).
- `om config set news.fictitious.config /abs/path/streams.yaml`, then `om config
  set news.synoptic.backend fictitious`.
- In om chat or over MCP, browse Synoptic: the generated streams are listed. Add
  one as a watch source and backfill it.

## Driving it with control-om

1. `control-om up --port <p> --env OM_DEV=1`. Export `OM_DEV=1` in the shell
   that runs `control-om om --` too, since the CLI reads it in its own process.
2. Write a scratch file:
   ```yaml
   streams:
     - id: vom-daily
       name: VOM daily <run id>
       from: <a date a few days back>
       schedule: {per_day: 3}
   ```
   Then `config set news.fictitious.config <abs path>` and `config set
   news.synoptic.backend fictitious`.
3. Over MCP stdio (`om mcp serve --stdio --face full`), call `news_catalog
   {"provider":"synoptic"}`. The CLI form is refused for a guest.
4. `watch create vom-fict --stream-ref
   '{"adapter":"synoptic","channel":"posts","extra":{"stream_id":"vom-daily"}}'`,
   `watch edit vom-fict --classifier-mode accept_all`, then `watch backfill
   --watch vom-fict --from <iso>` and `event-journal get vom-fict --file
   events.md`.
5. Money fence: on a second watch on the same stream, add an ai step with
   `"channels":[]` and `"output":{"type":"word","words":["buy","sell","none"]}`,
   then `watch action add <watch> --money order --after <ai step> --terms
   '{"venue":"hyperliquid","asset":"BTC","side":"buy","size_mode":"quote"}'`.
   Expect `watching_dev_gated_money`. A book step is `--action
   '{"id":"book","kind":"money","payload":{"mode":"book","account":"<paper
   account>"},"channels":[]}'`.

## Gotchas

- A guest cannot reach the vendor through `om news`: the group refuses guests
  before it reads the backend. Use MCP or a watch source.
- `--classifier-mode` cannot be combined with `--watch` on `watch backfill`;
  set it on the watch with `watch edit` first.
- Backfilled rows count in no "updates": the Watches page still reads `No
  updates yet` after the backfill.
- An order step whose only trigger is the feed is refused
  `watching_order_needs_condition` before the dev-gate check. Chain it after
  an ai step to reach the dev-gate refusal. A book step and an order step on
  one watch are refused `watching_paper_mixed_money` first.
- A book step's payload takes `account`; `account_id` is `Unrecognized key`
  on `watch action add`.
