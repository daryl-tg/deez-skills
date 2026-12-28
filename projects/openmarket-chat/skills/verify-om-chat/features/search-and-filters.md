# Search and filters

Finding a message. A combobox in the channel header takes a query in Discord's
filter grammar (`from:`, `in:`, `mentions:`, `has:`, `is:`), completes each
filter's operand from a typeahead, and puts the hits in a right-slot results
panel. Landed in #703; `packages/chat-ui/src/components/SearchPanel.tsx` is the panel.

The header and results panel share the search seam. The default fixture uses
canned results. `#971` added `?search=live`, which runs the real seam against
deterministic fixture responses, to **both** fixtures —
`tools/visual/shell-fixture.tsx` for `/rooms/` and
`apps/cloud/tools/visual/shell-fixture.tsx` for `/chat/`. With it, pressing
Enter in the combobox really runs a search: the panel opens and
`document.documentElement.dataset.fixtureSearchRequest` records
`<room>:<topic>:<query>`. The earlier dual-host proof was run at GitHub
`41a57adc`, which reached this repo through sync commit `8b0ff076`. Since then,
the `/rooms/` fixture has changed; current `/rooms/` and `/chat/` fixture files
are not byte-identical. Source confirms both still implement `?search=live` with
deterministic fixture responses, but only `/rooms/` was re-driven in this pass.
Do not infer byte parity or current live behavior on `/chat/` from the older
proof.

## Sub-features

- The header search combobox, whose accessible name carries the current scope
  and retargets with navigation (`Search #ops` → `Search this topic: CPI print
  — Aug` → `Search @ana`).
- The filter dropdown: a `listbox` named **"Search filters"** (while you pick a
  value it takes the value's header as its name, such as **IN CHANNEL**,
  `SearchBar.tsx:580`) offering the six
  grammar entries, each labelled with its purpose *and* its token.
- Operand typeahead — choosing `from:` replaces the option list with the
  roster, and choosing a person composes the token (`from:@ana `).
- The results panel: a result count and the hit rows.
- The results-scope picker. On room searches it offers **This thread** when
  inside a topic, **This channel**, **This server** and **Library** (both only
  for a channel in a server), and **Everywhere**; on a DM it offers **This DM**, **All DMs**, and
  **Everywhere** (options `SearchPanel.tsx:75-102`, the picker with trigger
  `Search in: <label>` and menu `Search in` at `:459-501`).
- Date filters from **More filters**: `before:`, `after:`, and `during:`
  (`search-query.ts:8-43`).
- The search-unavailable error state.
- The two other header search affordances, "Open search in #ops" and
  "Open search panel" / "Close search panel" (`SearchBar.tsx:561`). The toggle
  name follows the scope: `Open search in topic <name>` in a topic, and
  `Open search with @ana` (not "in") in a DM.
- Result counts read `${count}${partial ? "+" : ""} results`, so a partial
  window shows `1+ results` (`SearchPanel.tsx:1288`, `:1296`). Empty states:
  "No results in #ops." (`:1778`) and "No results in your conversation with
  @x." (`:2353`). Plus `Clear search`, `Clear search history` and the `Sort
  search results` menu.
- **Cmd+F** focuses **Search #<channel>**.

## How to get to it (user POV)

You are in `#ops` and you want the message where someone explained the dedupe
window. You click the search box in the channel header. A menu drops down
offering the ways to narrow — from a person, in a channel, mentioning someone,
by attachment type. The results panel also lets you scope that search to this
thread, channel, server, the Library, or everywhere. In a DM, choose this
conversation or all DMs. You pick **From a specific user**, the box fills in `from:`
and now lists your people; you pick `@ana` and it reads `from:@ana `. You add a
word and the results appear in a panel down the right.

## Driving it with control-om-chat

The grammar drives entirely by role and name:

```bash
agent-browser open "$(control-om-chat url \
  'tools/visual/shell-fixture.html?view=room&alerts=quiet')"

agent-browser find role combobox click --name "Search #ops"
agent-browser find role option   click --name "From a specific user from: user"
agent-browser find role option   click --name "@ana ana (ops)"
agent-browser eval '(()=>document.querySelector("input[placeholder*=\"Search\"]").value)()'
#   "from:@ana "
```

The six filter options, by their full accessible names:

| Option name | Token |
|---|---|
| `From a specific user from: user` | `from:` |
| `Sent in a specific channel in: channel` | `in:` |
| `Mentions a specific user mentions: user` | `mentions:` |
| `Includes a specific type of data has: image, file, attachment or link` | `has:` |
| `Sent by a person or an agent is: agent or human` | `is:` |
| `More filters dates, author type, and more` | — |

The results panel also has a seeded route. `?panel=search` seeds a canned run
with the query `dedupe`, scoped to `#ops`:

| Route | State |
|---|---|
| `shell-fixture.html?view=room&alerts=quiet&panel=search` | Results panel, one hit, heading `1 results` |
| `shell-fixture.html?view=room&alerts=quiet&panel=search&searchState=error` | The same run, plus *"The search service is unavailable"* |

Open **Search in: This channel** from that result panel to inspect the
room-scope choices. The equivalent DM scope picker is available after opening
search on `?view=dm&dm=ana&alerts=quiet`; it offers **This DM**, **All DMs**,
and **Everywhere**. **More filters** includes `before:`, `after:`, and
`during:` date operators.

Scope retargeting is the cheap second observation, and it is the one worth
capturing — it proves the search box followed the navigation, not just the
pane:

```bash
agent-browser snapshot -c | grep -i combobox
#   "Search #ops"  ->  "Search this topic: CPI print — Aug"  ->  "Search @ana"
```

To reproduce the thread-navigation case on the candidate:

1. Open `tools/visual/shell-fixture.html?view=topic&topic=cpi-print-aug&alerts=quiet&search=live`
   under `/rooms/`. For `/chat/`, start the cloud host on its own agent port
   (see "The /chat/ host" in SKILL.md) and use a fresh browser session.
2. Fill and click the combobox `Search this topic: CPI print — Aug`, then press
   Enter with `primary`. There are no matching messages in that topic.
3. Snapshot, then click the `ETF flows, week of the 28th, 1 mention, 2 unread`
   treeitem beneath **ops**. The same accessible name exists under other rooms,
   so use the current snapshot ref for the ops row.
4. The visible message begins `primary market`. The panel must now show that
   result and the ETF topic breadcrumb without closing or reopening search.
5. Check `document.documentElement.dataset.fixtureSearchRequest`. It must be
   `ops:etf-flows-week:primary`. Change the panel query to `secondary` and click
   the exact `Search` button. Expect the same message and the new query in that
   request marker.

The fixture runs real search UI, query parsing and request construction. Its
transport searches seeded text by case-insensitive substring. It does not prove
production full-text ranking, permissions or backend coverage. The existing
partial-window warning remains visible.

### Sort menu (added 2026-10-31)

On `shell-fixture.html?view=room&alerts=quiet&panel=search`, the results header
carries a **Sort** button. Clicking it opens a `menu` named **Sort search
results** (`SearchPanel.tsx:557`) with **Newest**, **Oldest** and, because the
seeded run has query text, **Most relevant** (`SearchPanel.tsx:521-557`, the
third option is gated on `ranked`). The scope picker (**Search in: This
channel**) listed **This channel**, **This server**, **Library** and
**Everywhere** on both hosts; **This thread** appears only inside a topic.
Driven 2026-10-31 on `/rooms/` (18135); the scope picker also on `/chat/`
(18136).

Re-driven 2026-12-26 on both hosts (`n1226-search-sort`), from a fresh page:
**Newest** is chosen at first, and picking **Oldest** closes the menu and sets
the button's `value` to `oldest`. With the scope picker's menu open, one Escape
closes the whole search panel, not only the menu, so a recipe that presses
Escape there finds no **Sort** button afterwards (product gap, reported
2026-12-26).

### Cmd+F opens channel search (added 2026-11-09)

From the page body, `press Meta+f` focuses the combobox **Search #<channel>**
(`Shell.tsx:820`). Escape closes it.

Since `9db9ac06` and `a5354f9d` (source and unit tests only, `lib/search-query.ts`,
`lib/search-seam.ts`; `packages/chat-ui/test/search/query.test.ts`):
`mentions:@handle` also matches a message carrying an `om://user/` link to
that handle's account, and `has:link` no longer counts a user or role link as
a link. Live verification is pending: the fixture search has no seam for the
handle-to-account lookup.

Since `ca24a4b2` (source and unit tests only, read 2026-11-21) the link is the
only match for a person. When the handle names an account, `mentions:@handle`
matches a message that links that account and no longer one that only types
`@handle`. `mentions:@everyone`, `mentions:@here` and a handle that names no
account, such as an agent's, still match the typed word
(`lib/search-query.ts:400-404`).

### The Filters panel (added 2026-12-25)

**Filters** in the results panel (`SearchPanel.tsx:1424-1545`) opens **Sender
type** (Anyone, Human, Agent) and **Has** (Image, File, Attachment, Link) beside
the person and date fields. Each choice writes into the query and adds to the
button's count; **Clear filters** strips them all.

Driven 2026-12-25 on both hosts (`n1225-search-filters`), `&panel=search`: Agent
and Link make the box read "dedupe is:agent has:link" with the count at 2, and
**Clear filters** returns it to "dedupe". On `/rooms/` the fixture mounts the
panel already open, so read `aria-expanded` on `[data-search-more-filters]`
before you click it, or you close it. The canned results do not change.

### A message link in the quick switcher (added 2026-12-26)

`QuickSwitcher.tsx:639-674`, `n1226-switcher-message-link`, `/rooms/`, with
`?view=room&switcher=open`. Pasting `om://msg/ops/3` offers "Jump to message 3 in …",
and Enter opens `ops` and then jumps to 3. If the room cannot open, the toast is
"That channel isn't available, or couldn't be opened." and nothing jumps.

### A result's link that cannot be copied (added 2026-12-27)

`SearchPanel.tsx:2053-2062`, `n1227c-search-copy-link-refused`, both hosts. The result's
copy button toasts "Couldn't copy the message link" when the browser refuses, and
"Clipboard is unavailable" where there is no clipboard.

## Gotchas

- Default fixture results are canned. Use `?search=live` to prove query and
  thread scoping. A canned hit is not evidence that text search matched.
- Before `#971`, `fixtureSearchSeam.run` referenced `sessionState` and `emit`
  outside their scope, so Enter threw a ReferenceError. `#971` moved the seam
  inside the fixture session. On an older checkout, Enter rendering nothing is
  that bug, not the product.
- The cloud fixture stubs less than the root one — alert, Composer and
  closed-dialog state were thin before `#971`. If the page crashes or a search
  control is covered, read the console and look for the missing stub: a truthy
  `INERT` predicate can hold a dialog open over the thing you meant to click.
  (It cannot pose as a Promise: both fixtures' `INERT` answers `then` with
  `undefined`, and has since each entered this repo.)
- **The sidebar's "Search or jump to…" is a different control** and is also
  inert (see [channel-and-topic-navigation.md](channel-and-topic-navigation.md)).
  Do not confuse the two: the header combobox is the one that works.
- The filter options' accessible names are the label **and** the token run
  together (`From a specific user from: user`). An `--exact` match on either
  half alone finds nothing.
- The result count is not pluralised — a single hit reads **`1 results`**
  (`SearchPanel.tsx:1288`, `:1296`). That is the product string, not a fixture
  artefact; caption a screenshot around it rather than quietly "fixing" it in
  the caption.
- **The query survives navigation, and a filled combobox shows no filter
  listbox.** After searching `primary` in a topic and going **Back to #ops**,
  the channel's **Search #ops** combobox still holds `primary`. Clicking it
  then lists no `From a specific user` option, and the filter step looks broken.
  Drive the filter grammar from a fresh load, or clear the field first.

### Verification record

**Last verified:** 2026-12-29 (nightly maintenance). **Product commit:** `d311d7da` (GitLab origin/main; rooms-client 0.131.0, built from its release commit; seven commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-28 apart from random values, dates, timing and the changes this guide now describes. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261229/r1/`.

**Previous record:** 2026-12-28 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-27 apart from random values, dates and timing. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261228/r1/`.

**Previous record:** 2026-12-27 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** New on both hosts: a result link that cannot be copied, and Cmd+F on `/chat/` (`n1227c-search-copy-link-refused`, `n1227h-channel-keys`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-26 apart from random values, dates and timing. **Limitations:** the new steps ran on recorded stubs, not a store or daemon. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261227/r1/`.

**Previous record:** 2026-12-26 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** New: a message link in the quick switcher on `/rooms/`; the Sort menu, with an option picked, on both hosts (`n1226-switcher-message-link`, `n1226-search-sort`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-25 apart from random values, dates and timing. **Limitations:** the new steps ran on recorded stubs, not a store or daemon. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261226/r1/`.

**Previous record:** 2026-12-25 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; three commits past `3e0ac28e`). **Scope:** New on both hosts: the Filters panel (`n1225-search-filters`). The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-24 apart from random values, timing and the differences named in the README pass note. **Limitations:** the new steps ran on recorded stubs, not a store or daemon. Otherwise unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261225/r1/`.

**Previous record:** 2026-12-24 (nightly maintenance). **Product commit:** `3e0ac28e` (GitLab origin/main; rooms-client 0.127.0; one Helm commit past `24f28b9b`). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195, run-owned lanes), because the Aside CLI could not connect to its local daemon: 835 block runs, every block of this guide included. Against 2026-12-23 no step failed; the nine readings that differed are random stand-in values, sampled panel-exit frames and other timings. Two blocks that first misread while three streams ran together matched when re-run alone. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261224/r1/`.

**Previous record:** 2026-12-23 (nightly maintenance). **Product commit:** `24f28b9b` (GitLab origin/main; rooms-client 0.127.0; 11 commits past `6abe757d`). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 to 18193, `/chat/` 18194 and 18195, openscape 18196, run-owned lanes), because the Aside CLI could not reach its local daemon: 786 block runs, every block of this guide included. Against 2026-12-21 and 2026-12-22 no step failed for a product reason; blocks whose readings differed under load, or that the Chat Wrapped banner covered, matched when re-run alone without the banner, or differed only in random ids, sampled exit frames and timings. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261223/r1/`.

**Previous record:** 2026-12-21 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-20 pass). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes), because `aside guide` reported a newer CLI, which only the operator updates: 732 block runs, every block of this guide included. Against 2026-12-20 no step failed for a product reason; blocks whose readings differed under load matched when re-run alone. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261221/r1/`.

**Previous record:** 2026-12-20 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-19 pass). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes), because `aside guide` reported a newer CLI, which only the operator updates: 720 block runs, every block of this guide included. Against 2026-12-19 no step failed for a product reason. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261220/r1/`.

**Previous record:** 2026-12-19 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-18 pass). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes), because Aside could not inspect its windows all night: 706 block runs, every block of this guide included. Blocks whose page did not boot under load were re-run alone. Against 2026-12-18 and 2026-12-17 no step newly failed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261219/r1/`.

**Previous record:** 2026-12-18 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-17 pass). **Scope:** The full scripted re-drive, driven in Aside for the first time (`aside repl` through the step translator `vomc-tools/aside/aside-run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes, storage cleared per block). Every block ran, including those of this guide; the 13 blocks that need a network route or a file upload ran on agent-browser. Against 2026-12-17 no step newly failed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261218/r1/`.

**Previous record:** 2026-12-17 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; one commit past `3d43e5a7`, which adds `/compact`). **Scope:** The full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186, `/chat/` 18187, openscape 18188, run-owned lanes): all 546 block runs finished, including every block that belongs to this guide, with no new failing step against 2026-12-16. **Limitations:** The others are unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261217/r1/`.

**Previous record:** 2026-12-16 (nightly maintenance). **Product commit:** `3d43e5a7` (GitLab origin/main; rooms-client 0.127.0; one commit past `fc7e2301`, a Docker base-image digest with no source change). **Scope:** The list's changing name and when **This server** and **Library** show are corrected from source. Also the full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186, `/chat/` 18187, openscape 18188, run-owned lanes): all 459 block runs finished, including every block of this guide, and matched the 2026-12-15 logs step by step apart from last night's load failures, random stand-in values and sampled panel states. **Limitations:** Unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261216/r1/`.

**Previous record:** 2026-12-15 (nightly maintenance). **Product commit:** `fc7e2301` (GitLab origin/main; rooms-client 0.127.0; three commits past `5549214b`: the server-emoji who-reacted card heading (`d89aa5a2`, `82f04a65`) and whole-role picks in Create Topic (`fc7e2301`)). **Scope:** The full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187, openscape 18188, run-owned lanes). The machine ran at load 15–53, so pages that stayed unbooted were re-run alone (four passes, the later ones waiting for boot) until all 446 block runs had finished on this tree, including every block of this guide. Compared step by step with the 2026-12-14 logs: the same 25 known steps failed; the remaining differences were random stand-in values, sampled sheet and panel states, load races that matched when re-run alone, and the delta changes recorded in the README pass note. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261215/r1/`.

**Previous record:** 2026-12-14 (nightly maintenance). **Product commit:** `5549214b` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-13 pass). **Scope:** The full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18189 in two streams, `/chat/` 18190, openscape 18191, run-owned lanes). All 446 block runs finished, so every block of this guide ran tonight, including the per-night sub-feature blocks that the 2026-12-13 pass did not reach. Each step was compared with the 2026-12-11 logs, and the `n1212` blocks with the 2026-12-13 logs: 3146 steps identical, 531 numbers only, and nine other differences. Those were random custom-emoji stand-in code points and a UUID, three sampled sheet and panel-exit states, and two load races (`sealed-copy-approve` step 09 and `nav-core` step 45) that matched when re-run alone. The same 25 known steps failed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261214/r1/`.

**Previous record:** 2026-12-13 (nightly maintenance). **Product commit:** `5549214b` (GitLab origin/main; rooms-client 0.127.0; one commit past `d1f4be88`: dompurify 3.4.17 → 3.5.0, no source change). **Scope:** A time-boxed scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18189 in two streams, `/chat/` 18190, run-owned lanes), compared step by step with the 2026-12-11 logs. This guide's own blocks all ran. Over the 274 blocks that finished (440 ran on 2026-12-11), 1997 steps were identical and 338 differed only in numbers. The 20 other differences, in six blocks, came from pages that had not booted under load or from sampled panel-exit animation states. Re-running those six blocks alone matched 2026-12-11 apart from the samples. Every other failing step is a known one. **Limitations:** unchanged from the previous record. The older per-night sub-feature blocks that did not finish tonight keep their 2026-12-11 proof. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261213/r1/`.

**Previous record:** 2026-12-11 (nightly maintenance). **Product commit:** `d1f4be88` (GitLab origin/main; rooms-client 0.127.0; three commits past `00128c25`: who may create, move and delete roles (`05bc9354`), the pair scripts signing in through `/auth-v2` (`d1f4be88`), and a CI switch). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), then the `n1207`, `n1208`, `n1209`, `n1210`, motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-10 logs: apart from ids, sampled animation states and the random stand-in characters of custom emojis, nothing changed (streams 3011 steps identical, 16 numbers only, the same 24 known failing steps). **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261211/r1/`.

**Previous record:** 2026-12-10 (nightly maintenance). **Product commit:** `00128c25` (GitLab origin/main; rooms-client 0.127.0; three commits past `57781089`: the composer's cross-tab draft lease and ZKP-only password sign-in). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), then the `n1207`, `n1208`, `n1209`, motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-09 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261210/r1/`.

**Previous record:** 2026-12-09 (nightly maintenance). **Product commit:** `57781089` (GitLab origin/main; rooms-client 0.127.0; six commits past `86a37374`). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-08 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261209/r1/`.

**Previous record:** 2026-12-08 (nightly maintenance). **Product commit:** `86a37374` (GitLab origin/main; rooms-client 0.127.0). Its tree equals `d7dab2cd`, because `86a37374` reverts the 2026-12-07 redesign and its follow-ups. **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-07 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261208/r1/`.

**Previous record:** 2026-12-07 (nightly maintenance). **Product commit:** `d7dab2cd` (GitLab origin/main; rooms-client 0.127.0; unchanged since the 2026-12-05 pass). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-06 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261207/r1/`.

**Previous record:** 2026-12-06 (nightly maintenance). **Product commit:** `d7dab2cd` (GitLab origin/main; rooms-client 0.127.0; unchanged since the 2026-12-05 pass). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-05 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261206/r1/`.

**Previous record:** 2026-12-05 (nightly maintenance). **Product commit:** `d7dab2cd` (GitLab origin/main; rooms-client 0.127.0; six commits past `5cf93422`: `/resolve`, resolve-prompt and Add People focus from the topic menu, and badge posting with the auto-send switch removed). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-04 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261205/r1/`.

**Previous record:** 2026-12-04 (nightly maintenance). **Product commit:** `5cf93422` (GitLab origin/main; rooms-client 0.127.0; two commits past `811bbe49`: the category Notification Settings flyout and Create Topic opening from every entrance). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-03 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261204/r1/`.

**Previous record:** 2026-12-03 (nightly maintenance). **Product commit:** `811bbe49` (GitLab origin/main; rooms-client 0.127.0; one commit past `f72bacbc`: the watch Send switch). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-02 logs: apart from timing samples, ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261203/r1/`.

**Previous record:** 2026-12-02 (nightly maintenance). **Product commit:** `f72bacbc` (GitLab origin/main; 34 commits past `84f91cfb`: the channel topic in the header replacing alert Notes, custom emoji pictures, origin card, drawing in the box, compress and convert, Manage Emojis, DM message links, the stale lazy-surface copy). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-12-01 logs: apart from timing samples, ids and numbers, and steps known to flip on both trees, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261202/r1/`.

**Previous record:** 2026-12-01 (nightly maintenance). **Product commit:** `84f91cfb` (GitLab origin/main; 13 commits past `49bc8c00`: custom server emojis, alert header Notes in both header kinds, the topic list's Resolved view, the Board article card). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-30 logs: apart from timing samples, date drift and flaky steps that also flip on a `49bc8c00` baseline, no step that passed then fails now. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261201/r1/`.

**Previous record:** 2026-11-30 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; no commits past the 2026-11-29 pass). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-29 logs at the same tree: apart from timing samples and date drift, no step that passed then fails now. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261130/r1/`.

**Previous record:** 2026-11-29 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; no commits past the 2026-11-28 pass). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, compared step by step with the 2026-11-28 logs at the same tree: apart from timing samples, date drift and last night's fixed steps, every step gave the same result. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261129/r1/`.

**Previous record:** 2026-11-28 (nightly maintenance). **Product commit:** `49bc8c00` (GitLab origin/main; rooms-client 0.126.0; 12 commits past `5acbd605`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, with the `notesForRoom` init script on every session. Every step was compared mechanically with the 2026-11-27 logs at `5acbd605`; apart from timing, dates and the blocks that crashed then on the `notesForRoom` fixture bug, every step gave the same result, so no regression came from the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261128/r1/`.

**Previous record:** 2026-11-27 (nightly maintenance). **Product commit:** `5acbd605` (GitLab origin/main; rooms-client 0.125.0; 27 commits past `0f3fd22c`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time, with a `notesForRoom` init script on every session (see alerts.md, Gotchas). Every block a judge flagged was re-run alone on this tree and on a baseline worktree at `0f3fd22c` (18189/18190); the results matched, so no regression came from the delta. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261127/r1/`.

**Previous record:** 2026-11-26 (nightly maintenance). **Product commit:** `0f3fd22c` (GitLab origin/main; rooms-client 0.125.0; 7 commits past `557ee9ed`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time; two read-only judges compared every result with its expectation and each flagged block was re-run alone. This guide's source did not change in the delta. **Limitations:** the **Sort** menu step is carried (Escape on Search in closes the panel, a known product gap). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261126/r1/`.

**Previous record:** 2026-11-25 (nightly maintenance). **Product commit:** `557ee9ed` (GitLab origin/main; rooms-client 0.125.0; 11 commits past `9c697d6e`). **Scope:** the scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion blocks one session at a time; every failing step was re-run alone and compared with this guide. This guide's source did not change in the delta. **Limitations:** the **Sort** menu step read no `menuitemradio` rows and was not re-proved; Escape on that menu still closes the panel (carried gap). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261125/r1/`.

**Previous record:** 2026-11-24 (nightly maintenance). **Product commit:** `9c697d6e` (GitLab origin/main; rooms-client 0.125.0; 22 commits past `4b6f42b4`). **Scope:** the scripted core-path re-drive of this guide's recipes (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world); every failed or disagreeing step was re-run alone. This guide's source did not change in the delta. The **Sort** menu (Newest, Oldest, Most relevant) was re-proved from `panel=search` on both hosts. **Limitations:** Escape on the open **Sort** or **Search in** menu closed the whole search panel on both hosts (reported as a product gap; the guide does not claim otherwise). Evidence: `http://127.0.0.1:8098/vomc-nightly-20261124/r1/`.

**Previous record:** 2026-11-22 (nightly maintenance). **Product commit:** `4b6f42b4` (GitLab origin/main; rooms-client 0.124.0; one commit past `84e88e56`). **Scope:** `/rooms/` (18186) `search=live`: the six filter suggestions; **From a specific user** → `@ana` → `from:@ana `; a `dedupe` search (`fixtureSearchRequest` `ops:channel:dedupe`); the seeded panel's "1 results"; the scope menu (This channel, This server, Library, Everywhere) and the sort menu (Newest, Oldest, Most relevant); `searchState=error`; the topic scope (`ops:cpi-print-aug:primary`) following a topic switch to `ops:etf-flows-week:primary`; the DM scope label **Search @ana**; Cmd+F focusing the search input. **Limitations:** date filters, `mentions:` and `/chat/` were not driven tonight. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261122/r1/`.

**Previous record:** 2026-11-20 (nightly maintenance). **Product commit:** `7e3f0cde` (GitLab origin/main; rooms-client 0.122.0; 16 commits past `12f1ea24`). **Scope:** `/rooms/` (18193), `?view=room&alerts=quiet`: **Search #ops** → **From a specific user** → **@ana ana (ops)** leaves `from:@ana ` in the box. **Limitations:** the run, the results panel and the topic and DM scopes were not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261120/r1/` (frame 23).

**Previous record:** 2026-11-09 (scheduled maintenance). **Product commit:** `16da8ecf` (GitLab origin/main; one CI-only commit past `82390825`). `/rooms/` (18141), with the people stub: `panel=search` reads "1 results"; Meta+f focuses **Search #signals**. `/chat/` (18142): the route smoke only. **Limitations:** filter chips by route smoke only. Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261109/r1/`.

**Previous record:** 2026-11-09 (nightly maintenance). **Product commit:** `82390825` (GitLab origin/main; rooms-client 0.114.0; 49 commits past `08fe407b`). **Scope:** `/rooms/` and `/chat/` `panel=search`, with the people stub: "1 results". **Limitations:** filter chips by route smoke only. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261109/r1/`.

**Previous record:** 2026-11-08 (nightly maintenance). **Product commit:** `08fe407b` (GitLab origin/main; rooms-client 0.112.0; unchanged since the 2026-11-07 pass). **Scope:** `/rooms/` (18183) and `/chat/` (18184) `panel=search`: "1 results". **Limitations:** the filter chips only by the route smoke. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261108/r1/`.

**Previous record:** 2026-11-07 (nightly maintenance). **Product commit:** `08fe407b` (GitLab origin/main; rooms-client 0.112.0; 89 commits past `ea399e62`). **Scope:** `/rooms/` (18180) and `/chat/` (18181) `panel=search`: "1 results". **Limitations:** filters and sort not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261107/r1/`.

**Previous record:** 2026-11-06 (nightly maintenance). **Product commit:** `ea399e62` (GitLab origin/main; rooms-client 0.111.0; 74 commits past `873a57ce`). **Scope:** `/rooms/` (18180) and `/chat/` (18181) `panel=search`: "1 results". **Limitations:** filters and sort not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261106/r1/`.

**Previous record:** 2026-11-05 (nightly maintenance). **Product commit:** `873a57ce` (GitLab origin/main; rooms-client 0.109.1; 17 commits past `ce14d4ba`). **Scope:** `/rooms/` (18170) `panel=search` reads **1 results**; `searchState=error` mounts on both hosts (route smoke). **Limitations:** the `from:@ana` grammar was not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261105/r1/` (`37`, `smoke/`).

**Previous record:** 2026-11-04 (nightly maintenance). **Product commit:** `ce14d4ba` (GitLab origin/main; rooms-client 0.109.1; 16 commits past `ba4389e7`). **Scope:** `/rooms/` (18160): **Search #ops** → **From a specific user from: user** → **@ana ana (ops)** gives `from:@ana `. **Limitations:** results, **Sort** and the error state were not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261104/r1/` (`search-01`).

**Previous record:** 2026-11-03 (nightly maintenance). **Product commit:** `ba4389e7` (GitLab origin/main; rooms-client 0.108.0; one CI-only commit past `3f8f24bc`). **Scope:** `/rooms/` (18143) and `/chat/` (18144): **Search #ops** lists the six filter options; **from:** lists @kyle, @ana (ops), @dax, @mira, @rho, @system; `panel=search` reads **1 results** and **Sort** lists **Newest**, **Oldest** and **Most relevant**; `searchState=error` reads **The search service is unavailable**. **Limitations:** unchanged. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261103/r1/` (`srch-*`).

**Previous record:** 2026-11-02 (nightly maintenance). **Product commit:** `3f8f24bc` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18137): `panel=search` + "alert" → **1 results**, **Search in: This channel**, **Sort** → **Newest / Oldest / Most relevant**; `searchState=error` on load → **The search service is unavailable.**; `/chat/` (18138): the **Search in** scope picker → **This channel / This server / Library / Everywhere**. **Limitations:** typing a new query on the `searchState=error` route replaces the error with a fresh run. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261102/r1/`.

**Previous record:** 2026-11-01 (nightly maintenance). **Product commit:** `936f5b64` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18137): `panel=search` heading **1 results**, **Sort** → menu **Sort search results** (Newest / Oldest / Most relevant), `searchState=error` ("The search service is unavailable"), and the **Search #ops** combobox's six filter options (from:, in:, mentions:, has:, is:, More filters). `/chat/` (18138): **1 results**, **Sort**, and **Search in: This channel** → This channel / This server / Library / Everywhere. **Limitations:** the `from:` user option, the topic search box and date filters were not re-driven; backend ranking stays pending. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261101/r1/` (`search-01`, `search-02`, `chat-08`).

**Previous record:** 2026-10-31 (nightly maintenance). **Product commit:** `936f5b64` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/` (18135): combobox **Search #ops** → **From a specific user** → **@ana** gave `from:@ana `; `panel=search` **1 results**; the scope picker; the **Sort** menu. `/chat/` (18136): `panel=search` **1 results** and the scope picker. **Limitations:** Date filters, backend ranking, the topic live-search request (2026-10-29 stands), and `/chat/` grammar. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261031/r1/`.

**Previous record:** 2026-10-30 (scheduled maintenance). **Product commit:** `47cb13bf` (GitLab origin/main; rooms-client 0.108.0). **Scope:** `/rooms/`: `panel=search` **1 results**; `searchState=error` reads "The search service is unavailable"; **Search this topic: CPI print — Aug** on `search=live`; **Search #ops** with `from:` lists @kyle, @ana, @dax, @mira. `/chat/`: `panel=search` **1 results** and the topic search box. **Limitations:** Date filters and backend ranking. Evidence: `http://127.0.0.1:8098/verify-om-chat-maint-20261030/r1/` (frame 22).

**Previous record:** 2026-10-29 (nightly maintenance). **Product commit:** `cdfb1b0f` (origin/main; rooms-client 0.108.0). **Scope:** `?view=topic&topic=cpi-print-aug&alerts=quiet&search=live` showed the **Search this topic: CPI print — Aug** box. **Limitations:** Scoped requests, the user filter, date filters and `/chat/` were not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261029/r1/` (frames 15, 49).

**Previous record:** 2026-10-28 (nightly maintenance). **Product commit:** `2dd7aad1` (origin/main). **Scope:** `?view=topic&topic=cpi-print-aug&alerts=quiet&search=live` showed the **Search this topic: CPI print — Aug** box. **Limitations:** The scoped request ids, **From a specific user**, `?panel=search`, `searchState=error`, date filters, ranking and `/chat/` were not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261028/r1/` (frame 19).

**Previous record:** 2026-10-27. **Product commit:** `6c15b0fb286e9dc1b6cb130c9c97cd7e0afa9254` (origin/main). **Scope:** `?view=topic&topic=cpi-print-aug&search=live` showed the **Search this topic: CPI print — Aug** box. **Limitations:** The scoped request ids, the **From a specific user** filter, `?panel=search`, `searchState=error`, date filters, ranking and `/chat/` were not re-driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261027/r01/` (frame 23). Previous record: 2026-10-26 at `5820fbea`.
