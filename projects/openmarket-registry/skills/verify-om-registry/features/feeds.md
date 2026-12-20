# Feeds

A feed is a package of kind `live-series`: a series of readings that lives on the relay, with the
registry holding its listing. Its page shows a FEED table that says how far to trust the numbers
(when the provider last checked in, the date of the newest reading and the relay's state word), the
cadence, units and value columns, the provider's check-in record, and a RECORD table with uptime,
lag and, when the relay knows them, the on-time shares and the worst delays. Under the description
it names the publisher's stated source and says the data was published by the scope, not checked
by OpenMarket. Publishing one asks the relay whether the publisher owns the feed. Feed search can
order by on-time share. Since `805cf4a2` neither the page nor the search row carries an install
count.

Re-driven 2026-12-21 on openmarket-registry `fcfc763e` (the on-time order, the source and the
first reading; fresh detached worktree, Bun 1.3.14; HTTP only, because Aside still reported a newer
CLI, 2.26.1218.1125 over the installed 2.26.1215.1717; lane 18190 against a relay stub on 18192
holding four feeds): the "Source:" line, escaped and trimmed, on a feed that states one and none on
one that does not or states more than 280 characters; the "not by OpenMarket" notice on every feed
page; the six delivery rows in RECORD and none for a relay record without `on_time`;
`kind=live-series&rank=on_time` ordering by the 30-day share with the unknown last, across two
cursor pages; the search row's `source`, `first_ts` (the head's, else the record's) and
`record.on_time_30d`. The 2026-12-17 lane 18180 recipe ran again too (publish, page rows, search).
Re-driven 2026-12-18 on openmarket-registry `106a0dfb` (fresh detached worktree, Bun 1.3.14; the
2026-12-17 lanes again with `OM_REGISTRY_RANK_KEY`, HTTP, and Aside's REPL for the browser steps;
lane 18180 against the same stub): by HTTP, the page's RECORD without Installs ("Uptime 30 d 97%
Median lag 0 s Read by 0 indicators") and the `live-series` search row with no `downloads` key and
`feed.record.installs: null`. Not recorded tonight: the publish refusals, the State, Provider and
Text changes rows and the other clock (last proved 2026-12-17); no step of this map ran in Aside.
Re-driven 2026-12-17 on openmarket-registry `25a32e59` (the same product tree as 2026-12-16; fresh
detached worktree, Bun 1.3.14; HTTP only, because Aside still reported a newer CLI,
2.26.1215.1717 over the installed 1.26.1126.1735; lane 18180 against the same stub): the 2026-12-12
scope again, and for the first time the refusals for another owner and for a title that poses as the
platform.
Re-driven 2026-12-12 on openmarket-registry `4da4467b` (one CI-only commit since `fc9fa4bf`; `src/`
unchanged; fresh detached worktree, Bun 1.3.14; HTTP only, with Bun `fetch` scripts, because Aside
still reported a newer CLI, 2.26.1210.2014 over the installed 1.26.1126.1735; lane 18168 with the
relay stub on 18170): publish, the page's rows with "Text changes", and search by kind.
Re-driven 2026-12-11 on openmarket-registry `fc9fa4bf` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts, because Aside still reported a newer CLI; lane 18168 against a relay
stub on 18170): the publish, the page's feed rows with "Text changes", and `kind=live-series`
search. Not re-driven: the other clock.
Re-driven 2026-12-09 on openmarket-registry `caeca839` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts and no browser, because Aside reported a newer CLI and the update is
the operator's call; lane 18160 against the relay stub on 18162): a feed's publish, 422
`feed_missing` for a feed the relay does not hold (driven for the first time), the page's State row,
facts, Provider, Text changes and Record rows, the provider-silent clock after the stub's head
changed, and the search row.
Re-driven 2026-12-08 on openmarket-registry `3859a2f2` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lane 18160 with a relay stub on 18162): publish, the page's FEED rows ("source
lagging") and RECORD, the provider-silent clock ("checked 20 days ago · … · provider silent"), and
search by kind.
Re-driven 2026-12-07 on openmarket-registry `52176278` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lane 18130 against a relay stub on 18132): the publish, the page's FEED rows
(State, Provider, Text changes) and RECORD, the provider-silent clock ("checked 20 days ago · … ·
provider silent") after the stub's head changed, and `?kind=live-series` search.
Re-driven 2026-12-06 on openmarket-registry `5c7fcfd1` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lane 18130 with a relay stub on 18132): the publish (the stub logged the owner
lookup), the page's State ("checked 2 hours ago · data as of 2 Dec · source lagging"), Provider,
Text changes and RECORD rows, the other clock after the head moved ("checked 20 days ago · data as
of 2 Dec · provider silent"), and `kind=live-series` search. The rest of the scope below was last
driven on the date it names.
Last verified 2026-12-03 on openmarket-registry `83624184` (fresh detached worktree, Bun 1.3.14,
lane 18150 with seed tokens, `FEEDS_PUBLISH_ENABLED=on` and `FEEDS_RELAY_ORIGIN` at a local relay
stub on 18154 that answered the lookup, the head, the record and the bars from a JSON file). Scope:
the publish with the relay's owner check, the page with a `source_lagging` head, the Provider and
Text changes rows, the RECORD table, the same page after the head turned `provider_silent`, and the
`live-series` search row. Limitations: only a stub relay, never the real one; the publish refusal
`feed_missing`, a dormant feed, "no readings yet" and "state unknown" were not driven; the stub's
one bar drew no chart on the feed page.

## Sub-features

- `feed-publish`: `POST /v1/publish` with a `live-series` manifest answers 200 when the relay's
  `GET /api/v2/feeds/{scope}/{name}` answers 200 with `{"owner":"<publisher account>"}`; the
  registry sends `x-om-service-key` (the `ALERT_TOPICS_SERVICE_KEY`) and `x-om-account-id`. Another
  owner is 422 `feed_missing` ("the relay does not name this account as the owner of
  @acme/kl-aqi; …"), and so is a feed the relay does not hold. A title that poses as the platform is
  422 `display_name_reserved`.
- `feed-state`: the FEED table's State row reads `checked 2 hours ago · data as of 29 Nov · source
  lagging` from the head's `received_at`, `last_ts` and `clock_state`; `provider_silent` reads
  `checked 20 days ago · … · provider silent` (`feedTrustWords` in `src/pages.ts`). From source,
  a head without `clock_state` prints its `state`, a dormant feed prints `dormant`, a feed with no
  reading `no readings yet`, and an unread head `state unknown`.
- `feed-provider`: with a `provider` record in the head, "Provider" reads `28 check-ins in the last
  30 weeks · 2 late · longest silence 9 days` and "Text changes" `station: 2 changes`
  (`providerRecordRows`). The wire names are `appends`, `late_appends`, `longest_silence_s`,
  `window_s` and `text_changes`.
- `feed-facts`: Cadence ("every 15 m"), Grain and Exact interval ("not available" when nothing
  states them), Units, Values (`value (AQI): last`, `station: last`) and Reach.
- `feed-record`: RECORD reads "Uptime 30 d 97%", "Median lag 0 s" and "Read by 0 indicators" from
  the relay's `…/record`; the Installs row is gone since `805cf4a2`. Since `fcfc763e`, when the
  record carries them, rows sit between Median lag and Read by: "On time 30 d 50%", "On time 90 d
  95%", "On time, all 90%", "Worst lag 14 m, Sep 21, 2026", "Longest gap 2 h, Sep 10, 2026" and
  "Added later 4.1% of readings" (`feedRecordSection` in `src/pages.ts`). A record without
  `on_time`, `worst_lag`, `longest_gap` or `added_later_share` prints only the old three rows.
- `feed-source`: since `fcfc763e` the page reads the relay's declaration
  (`GET /api/v2/feeds/{scope}/{name}`, the owner lookup) for `feed.source` and shows "Source: ECB
  SDW" after the description, HTML-escaped and trimmed. A missing source, or one longer than 280
  characters, prints no line (`feedDeclarationFactsOf` in `src/feeds/relay-client.ts`). After it,
  every feed page reads "Published by @acme, not by OpenMarket. We did not check this data. It can
  be late or wrong. It is not investment advice." (`feedNoticeHtml`).
- `feed-search`: `GET /v1/search?kind=live-series` lists the feed. The row has no `downloads` key,
  and its `feed` carries `first_ts` (the head's, else the record's, else null), `source` (string or
  null) and `record`
  `{"uptime_30d":0.99,"median_lag_s":12,"on_time_30d":0.8,"installs":null,"read_by":0}`:
  `installs` is always null and `on_time_30d` null when unknown (`src/feeds/search-projection.ts`).
- `feed-on-time`: `GET /v1/search?kind=live-series&rank=on_time` orders the feeds by the record's
  30-day on-time share, highest first, with an unknown share last; `cursor` pages keep the order
  (`rankFeedSearchByOnTime`). Without `rank` the feeds keep the state order. Any other search reads
  `rank=on_time` as `rank=popular` (`parseSearchStoreRank` in `src/server/rank-order.ts`): on a
  nine-row lane with no `kind` the two orders were equal and differed from no `rank`. No page
  offers this order; it is the API's.

## How to get to it (user POV)

- Open `/@scope/name` for a feed, or follow it from search.
- A publisher runs `om publish` for a feed their om already streams to the relay.

## Driving it with control-om-registry

Preconditions:

- A relay stub on a free agent port that answers, for each `@scope/name` it holds,
  `GET /api/v2/feeds/{scope}/{name}` (`{"owner":"acct-dev","feed":{"source":"ECB SDW"}}`),
  `…/head`, `…/record` and `…/bars`.
  A head: `{"state":"lagging","clock_state":"source_lagging","received_at":<now-7200>,"last_ts":<now-3 days>,"first_ts":…,"cadence_s":900,"units":"AQI","values":[{"key":"value","unit":"AQI"},{"key":"station"}],"provider":{"window_s":18144000,"appends":28,"late_appends":2,"longest_silence_s":777600,"text_changes":{"station":2}}}`
  (epoch seconds). A record: `{"uptime_30d":0.97,"median_lag_s":0.4}`; for the delivery rows and
  the on-time order add
  `"on_time":{"d30":0.5,"d90":0.95,"all":0.9},"worst_lag":{"s":840,"ts":1789990000},"longest_gap":{"s":7200,"ts":1789000000},"added_later_share":0.041,"first_ts":1760000000`
  and give each feed its own `d30`. Bars:
  `{"interval_s":900,"bars":[[ts,o,h,l,c,vol,value],…]}`. A small Bun server that re-reads a JSON
  file on every request lets you change the head between loads; `test/series-fixture.ts` is the
  model.
- A lane started with `FEEDS_PUBLISH_ENABLED=on FEEDS_RELAY_ORIGIN=http://127.0.0.1:<stub port>`,
  `OM_REGISTRY_RANK_KEY` (`openssl rand -base64 32`; without it the lane refuses to boot) and the
  seed tokens. The boot log prints `live-series feed packages ENABLED (relay …)`. Add
  `ALERT_TOPICS_SERVICE_KEY` to have the key sent. `$CR doctor` passes.

- **Publish.** Manifest
  `{"spec_version":"1.3","name":"@acme/kl-aqi","version":"1.0.0","kind":"live-series","title":"KL air quality","cadence_s":900,"units":"AQI","markets":[],"states":[],"visibility":"public","description":"Kuala Lumpur US AQI, every 15 minutes","permissions":[]}`
  in a tarball holding only `om-package.json`; the publish `curl` from
  [Publish a package](./publish-a-package.md) answers 200, and the stub logs the lookup.
- **Page.** `$CR browser open $O/@acme/kl-aqi`; `get text main` shows FEED with the State,
  Provider and Text changes rows and RECORD. Save `snapshot -c` and a `screenshot --full`.
- **The other clock.** Set the head's `clock_state` to `provider_silent` and `received_at` twenty
  days back, wait more than ten seconds, reload: State reads `checked 20 days ago · … · provider
  silent`.
- **Search.** `curl -sS "$O/v1/search?kind=live-series"` names `@acme/kl-aqi`; its row has no
  `downloads` key and `feed.record.installs` is `null`.
- **On-time order.** Publish three or more feeds whose stub records carry different `d30` shares
  and one with no `on_time`. `curl -sS "$O/v1/search?kind=live-series&rank=on_time"` lists them by
  share, the unknown last; with `&limit=2`, the `next_cursor` page holds the rest in the same order.
- **Source and notice.** `curl -sS $O/@acme/<feed>` holds `<p class="feed-source">Source: …</p>`
  for a feed whose lookup states a source, and `class="feed-notice muted"` on every feed.

## Gotchas

- The registry caches a head for 10 seconds, a record, the declaration (the source) and bars for
  60, so a changed stub shows only after that.
- The source comes from the owner lookup's route, so a stub that answers it with only `{"owner"}`
  leaves the page with no "Source:" line; the notice still prints.
- A page read waits 1.5 seconds for the relay (`FEED_READ_BUDGET_MS`); a slower stub leaves the
  page at "state unknown" and caches that failure for 5 seconds.
- The stub owner must be the publishing account, or the publish answers 422 `feed_missing`.
- From source, not driven: without `FEEDS_PUBLISH_ENABLED` a `live-series` publish is refused,
  and with it but no `FEEDS_RELAY_ORIGIN` the lane refuses to boot (`feedsDepsFromEnv` in
  `src/feeds/config.ts`).
- The Median lag cell rounds: a stub `median_lag_s` of 0.4 reads "0 s".
