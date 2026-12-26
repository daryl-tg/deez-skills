# Feeds

A feed is a package of kind `live-series`: a series of readings that lives on the relay, with the
registry holding its listing. Its page shows a FEED table that says how far to trust the numbers
(when the provider last checked in, the date of the newest reading and the relay's state word), the
cadence, units and value columns, the provider's check-in record, and a RECORD table with uptime,
lag and, when the relay knows them, the on-time shares and the worst delays. Under the description
it names the publisher's stated source and says the data was published by the scope, not checked
by OpenMarket. Publishing one asks the relay whether the publisher owns the feed. Feed search can
order by on-time share, by the week's reads share or by newest. Since `805cf4a2` neither the page nor
the search row carries an install count.

A signed-out visitor also meets a feed on a creator's own site (the embed), on the publisher's scope
page ([Public scope page](./public-scope.md) `scope-provider`) and on its share card. Each reads the
relay as a stranger, so a sold feed shows the reading of a day ago and says "a day late". An owner
can keep a feed unlisted, and showing it to everyone waits for the relay's checks. Staff decide held
feeds in [Admin moderation](./admin-moderation.md) `held-checks`; the relay reports holds through
[Service doors](./service-doors.md) `feed-events`.

Re-driven 2026-12-27 on openmarket-registry `579e9af6` (the same tree as 2026-12-26; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside reported a newer CLI; lanes 18194 and 18120 on a
Mongo store): proved for the first time, `feed-manifest-limits`, and a feed on sale that cannot go
private. Every feed check behaves on Mongo as in memory. Limitations: only stub relays.
Re-driven 2026-12-26 on openmarket-registry `579e9af6` (one commit since `364d63cd`; fresh detached
worktree, Bun 1.3.14; HTTP only, because Aside could not connect and also reported a newer CLI; lane
18194): proved for the first time, `sold-feed-page`.
Re-driven 2026-12-25 on openmarket-registry `364d63cd` (14 commits since `3c5d19fc`; fresh detached
worktree, Bun 1.3.14; HTTP on lane 18194 against one stub on 18196 for the relay, orange, auth and
tharamine, and `agent-browser` for the pages, because Aside could not connect to its browser):
proved for the first time, `feed-readers`, `relay-token` and a feed's title on its page and share
card. The 18120 lane ran again with the same results. Limitations: only stub relays.
Re-driven 2026-12-24 on openmarket-registry `3c5d19fc` (the same tree as 2026-12-23; fresh detached
worktree, Bun 1.3.14; because Aside could not connect to its browser, the browser steps ran on
`agent-browser`; lane 18120): proved for the first time, a dormant feed, an empty one and one whose
head says nothing.
Re-driven 2026-12-23 on openmarket-registry `3c5d19fc` (no feed change since `afd2964e`; fresh
detached worktree, Bun 1.3.14; because Aside's daemon listened but answered nothing, the browser
steps ran on `agent-browser`): the 2026-12-22 HTTP scope again on lanes 18120 and 18156, and for the
first time in a browser the embed, framed four ways in a page on another port, and the feed page at
1280 and 390 px (no sideways scroll). Limitations: only stub relays; the frame was on another port
of the same host, not another site.
Re-driven 2026-12-22 on openmarket-registry `afd2964e` (fresh detached worktree, Bun 1.3.14; HTTP
only, because Aside still reported a newer CLI, 2.26.1220.1820 over the installed 2.26.1215.1717;
lane 18120 against one stub on 18122 for the relay, orange and the staff webhook): the embed at both
paths, its headers, themes, HEAD and misses; the feed card, free, sold and held; the search row's
`reading`, `prev_day`, `spark` and `reads_share_7d`; `rank=popular`, `rank=new` and `paid=1`; a held
feed left out of every list; an unlisted feed's publish, page and summary; the show gate's three
refusals and one pass. The 2026-12-21 lane ran again too (45 of 45 checks). Limitations: only stub
relays; the embed and card were read as markup and a JPEG, never framed in a browser; a hold
landing between two search pages is from source.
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

- `feed-publish`: `POST /v1/publish` with a `live-series` manifest answers 200 when the relay's `GET
  /api/v2/feeds/{scope}/{name}` answers 200 with `{"owner":"<publisher account>"}`; the registry
  sends `x-om-service-key` (the `ALERT_TOPICS_SERVICE_KEY`) and `x-om-account-id`. Another owner is
  422 `feed_missing` ("the relay does not name this account as the owner of @acme/kl-aqi; …"), and
  so is a feed the relay does not hold. A title that poses as the platform is 422
  `display_name_reserved`. A relay that fails during a publish answers 422 `feed_missing` too, and
  the message says what it answered ("(it answered 500)").
- `feed-manifest-limits`: a feed's manifest is refused with 422 `invalid_manifest` outside these
  limits: `cadence_s` one of 0, 60, 300, 900, 1800, 3600, 14400, 86400 or 604800 seconds; a title of
  80 characters; units of 16; 8 markets; 8 values, each with a lower-case key; no `permissions`.
  `visibility` is `public`, `unlisted` or `private`; `members` is refused.
- `feed-state`: the FEED table's State row reads `checked 2 hours ago · data as of 29 Nov · source
  lagging` from the head's `received_at`, `last_ts` and `clock_state`; `provider_silent` reads
  `checked 20 days ago · … · provider silent` (`feedTrustWords` in `src/pages.ts`). A feed whose
  newest reading is 91 days old ends in `dormant`, on its page and in a row; one with no reading
  reads `no readings yet · offline`, and a head with every field null `state unknown`. From source,
  a head without `clock_state` prints its `state`.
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
  `{"uptime_30d":0.99,"median_lag_s":12,"on_time_30d":0.8,"reads_share_7d":0.5,"installs":null,"read_by":0}`:
  `installs` is always null and `on_time_30d` null when unknown (`src/feeds/search-projection.ts`).
- `feed-on-time`: `GET /v1/search?kind=live-series&rank=on_time` orders the feeds by the record's
  30-day on-time share, highest first, with an unknown share last; `cursor` pages keep the order
  (`rankFeedSearchByOnTime`). Without `rank` the feeds keep the state order. Any other search reads
  `rank=on_time` as `rank=popular` (`parseSearchStoreRank` in `src/server/rank-order.ts`): on a
  nine-row lane with no `kind` the two orders were equal and differed from no `rank`. No page
  offers this order; it is the API's.
- `feed-reading`: since `1fa0eae3` each search row's `feed` carries what a stranger may read:
  `reading` and `prev_day` (`{"ts","values":{"value":87}}`), and `spark`
  (`{"from","to","values":[1,null,3,4]}`). A sold feed's row holds the late reading. A sold feed
  whose relay answers live, without `"access":"late"`, has all three null: the registry treats that
  answer as a 402 (`feedStrangerFetch` in `src/server.ts`).
- `feed-orders`: on `kind=live-series`, `rank=popular` orders by the record's `reads.share_7d`,
  highest first, unknown last, ties in the state order; `rank=new` keeps the newest first; `paid=1`
  keeps only feeds with a live, priced sale (without the kind it filters nothing). Every order
  leaves out a feed whose head says `"shown":false`, and `total` drops with it.
- `feed-unlisted`: a manifest may say `"visibility":"unlisted"`. The feed publishes, opens by its
  address and is in no list; `…/summary` of a feed carries `visibility`. A feed with a live sale may
  be unlisted but not private: 409 `sale_live` ("… a private package cannot be bought; pause its
  listing in OpenMarket Charts first, then make it private (unlisted keeps it on sale)").
- `feed-show-gate`: making a feed public, by `PATCH /v1/packages/:scope/:name` or by a publish,
  reads the owner's head first (`feedShowGate` in `src/feeds/unlisted-gate.ts`). `check.state`
  `held` answers 409 `feed_check_held`, and from source so does `refused`; `queued` answers the same
  409 on a priced feed and passes on a free one; a relay that does not answer is 503
  `feed_check_unavailable` for a priced feed and, from source, passes for a free one. Nothing is
  written on a refusal.
- `feed-embed`: `GET /embed/@scope/name` and `GET /@scope/name/embed` answer one HTML document with
  no script: the title, "87 AQI", "+7 since yesterday · live · every 15 min", the line, "Runs on
  OpenMarket" and "Open the live chart". `?theme=light` is light and anything else dark;
  `?range=1D|1W|1M|3M|1Y|All`. It refreshes itself every cadence, at least each minute
  (`content="900"`). Its policy has `frame-ancestors *`, where every other page keeps `'none'`, and
  a 200 is `public, max-age=60`. HEAD answers with no body. A sold feed shows the late reading, "a
  day late" and no price. A held, private, unknown or locked feed is a 404 "This feed is not
  available.", and a relay that does not answer a 503 "This feed cannot be read right now.", both
  `no-store` (`src/feeds/embed.ts`). In a 480x260 frame the title, reading, line and footer fit with
  no scroll, a sold feed's line and "a day late" included, and an every-minute feed's frame reloaded
  itself once inside 65 seconds. At 260 px wide the footer's two labels overlap (README product
  gaps). A normal registry page in the same host page is blocked.
- `feed-card`: a feed page's `og:image` names `/v1/packages/<scope>/<name>/card.jpg`, a 1200x630
  JPEG of the feed alone: "LIVE · EVERY 15 MIN", the reading and its unit, the change, the line, the
  handle and "Open the live chart". A sold feed's card says "A DAY LATE", and a free feed
  that is then sold has its card redrawn on the next request, never served with the live reading. A held feed's page names
  the brand image and its card answers 404 (`respondFeed` in `src/share-card/serve.ts`).
- `feed-title`: since `23b3abcc` a feed's page heads with its manifest `title` ("Feed kl-air"), and
  so do its `og:title`, its share card and its rows on the home, the scope page and search. A
  display name set in the listing editor wins. `…/summary` of a feed carries no `display_name`.
- `sold-feed-page`: a feed with a live sale (`PUT /v1/commerce/package-sale` takes a feed as well as
  an Indicator) shows the button "Subscribe in OpenMarket Charts", linked to `<chart
  app>/?feedRef=<@scope/name>`, and, from source, "Read in OpenMarket Charts" beside it. A
  stranger's install receipt answers 402 `payment_required` ("… is a paid feed ($5 once): subscribe
  in OpenMarket Charts"). A free feed has no such link.
- `feed-readers`: `GET /v1/me/feed-readers` under the owner's bearer answers
  `{"as_of","feeds":{"@feedco/kl":{"public":2,"private":3,"new_7d":5}}}` with `cache-control:
  private, no-store`: how many Indicators pin each feed. A feed nobody reads is absent, and an
  account with no scope reads `"feeds":{}`. `GET /v1/me/feed-readers/<scope>/<name>` adds `address`
  and `indicators`, the listed ones only (`name`, `title`, `publisher`): a private, unlisted or
  paused-sale Indicator counts in `private` and is never named. An address in the owner's scope that
  nobody pins, or that was never published, answers 200 with zeros; another account's scope and a
  malformed name answer the same 404. The page's "Read by" can be higher than `public`: it counts a
  paused sale too (3 against 2 here) (`src/server/routes/feed-readers.ts`).
- `relay-token`: on the direct topology with `OM_REGISTRY_SERVICE_AUTH_URL`, every relay call, a
  publish's owner lookup and a page's anonymous read alike, carries `x-service-token` beside
  `x-om-service-key`. When the token cannot be minted the call goes with the key alone, the log says
  once "relay calls ride the shared key alone for now (service token mint failed: …)", and the mint
  is tried again after 30 seconds (`src/relay-service-token.ts`).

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
- **The stranger's surfaces.** Let the stub's head carry `shown`, `reading` and `prev_day`, its
  record `reads.share_7d`, `reading`, `prev_day` and `spark`, and its head add `check` when
  `x-om-account-id` is sent. Publish a free feed, one the stub holds (`"shown":false`, 403 to
  `as=anonymous`), one unlisted and two priced ones. Price a feed with
  `PUT $O/v1/commerce/package-sale` under the `orange` key and
  `{"package","seller_account_id":"acct-dev","provider":"stripe","listing_id","status":"live","pricing":{"model":"one-time","one_time_usd":5}}`.
  Then `curl -si $O/embed/@acme/<feed>` for each, `GET $O/v1/search?kind=live-series` with
  `&rank=popular`, `&rank=new` and `&paid=1`, and the `og:image` address of `$O/@acme/<feed>`.
- **Embed in a frame.** Serve a page from another port with `<iframe width="480" height="260"
  src="$O/embed/@acme/<feed>">` and a `load` counter per frame, open it and save the pair.
  `agent-browser frame` does not reach a frame of another origin: measure by opening the embed
  itself with the viewport at the frame's size.
- **Show gate.** With the stub's `check` at `held`, `PATCH $O/v1/packages/@acme/<unlisted>` with
  `{"visibility":"public"}` answers 409 `feed_check_held`; at `queued` a free feed answers 200.
  Second view: `…/summary` reads `"visibility":"public"`.
- **Source and notice.** `curl -sS $O/@acme/<feed>` holds `<p class="feed-source">Source: …</p>`
  for a feed whose lookup states a source, and `class="feed-notice muted"` on every feed.
- **Readers.** Publish a feed, then Indicators from a second account whose sheets pin it in
  `dependencies`; make one private, one unlisted and pause the sale of a hosted one
  (`"status":"paused"` on `/v1/commerce/package-sale`). `curl -sS $O/v1/me/feed-readers` and
  `…/<scope>/<name>` with the feed owner's bearer; second view: "Read by N indicators" on the feed's
  page.

## Gotchas

- Relay paths carry no `@`: `/api/v2/feeds/acme/q1`, not `/@acme/q1`. A stub keyed by the package
  name answers 404 and every publish is 422 `feed_missing`.
- The stranger's calls carry `?as=anonymous` beside the service key. A stub that ignores it cannot
  tell a stranger from the service, so give a sold feed two values and answer the late one with
  `"access":"late","late_s":86400,"late_through":<ts>`.
- Use one feed per state instead of flipping a stub and waiting: heads are held 10 seconds, records,
  bars and the scope's provider facts 60.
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
