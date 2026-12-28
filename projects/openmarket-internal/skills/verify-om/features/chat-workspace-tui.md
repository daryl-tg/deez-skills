# Chat workspace TUI (`om chat`)

*Re-driven in part 2026-12-29 (nightly), tree `ce58e6482` (origin/main, v0.515.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`). The opening page with its away list, the `WATCHES` and `FIRES` sidebar, `/watches`, the ctrl+x card pager and a watch page. No drift. Not re-driven: scrolling, the other tabs. Seen again: the watch page counts two kept but unsent items as filtered out (README known gaps). Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261229/r1/` (`tui/01-*`, `tui/04-*` to `tui/10-*`).*

*Re-driven in part 2026-12-27 (nightly), tree `5a3056f21` (origin/main, v0.513.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`): the first live proof of `away-story-click`, the `/setup` MODELS rows, and an order card in two windows at once ([approvals-ledger.md](approvals-ledger.md)). Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261227/r1/` (`tui/18` to `tui/27`).*

*Re-driven 2026-12-26 (nightly), tree `f0a3a766d` (origin/main, v0.513.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper), a scripted model on 18121, `om chat` in tmux: the start screen and away digest, `/watches`, a watch's page, `/agents`, a `!` shell line, and `/compact` with a model that writes no summary (`Couldn't compact: the model's summary failed. Nothing changed. Run /compact again.`). Drift fixed: the WATCHES header. Not driven: the mouse, the sidebar's folds, search. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261226/r1/` (`tui/`).*

*Re-driven 2026-12-16 (nightly), tree `780b8a62f` (origin/main, v0.511.0+internal), one bare lane on 18140 through `bootstrap.internal.ts` (dummy data key, stand-in model on 18143). First terminal proof of `compact` (#2997) and `resume-history-row` (#2996), tmux at 170x45. `/compact keep the publish digest` answered `Compacted 30 messages into 1 summary`, the next request's system text carried the summary, and a second `/compact` folded 2 more; before the stand-in could write a summary it answered `Couldn't compact: the model's summary failed. Nothing changed. Run /compact again.` Two unreadable rows gave `History: 2 earlier messages could not be read`. A fresh home's card reads `What's new · 1 of 53`. Not driven: `Nothing to compact yet.`, the running-reply and no-model refusals, the other damage kinds. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261216/r1/` (`tui/01-*`, `tui/24-*` to `tui/30-*`).*

*Re-checked 2026-12-15 (nightly, source only), tree `97744ed86` (origin/main, v0.511.0+internal): two sub-features added from source, `compact` (#2997) and `resume-history-row` (#2996). Their daemon halves were driven over `/chat/compact` and `/chat/turn` ([agent-panel.md](agent-panel.md)); the TUI was not opened.*

*Re-driven 2026-12-09 (nightly), the nudge box, the page hop and a page search only, tree `b05fdc7785` (origin/main, v0.509.0+internal), guest lane on 18150 through `bootstrap.internal.ts`, `om chat` on a scratch fake model on 18151 in a private tmux at 150x50, one inbound watch. The workspace opened on `What's new · 1 of 51`. First live proofs of #2958 and #2903. The ctrl+x menu row reads `x What's new: close`, and one ctrl+x `x` closed all 51 entries: the settings row `tui.whats_new.dismissed` then held 51 ids, and `/nudges` brought the box back at `1 of 51`. ctrl+x `]` lit `PAGES` in the tab bar where `ctrl+x` was, and each bare `]` or `[` then hopped (agents, watches, news, back to watches, agents, the chat); esc ended it, a second ctrl+x ended it, and `h` typed on the chat ended it and landed in the composer, where the next `[` was text (`❯ h[`). #2902, the field half only: on `/watches`, `/` then `!` read `search: !` with the page still open, and tab then `w` read `search: !w`. Found: the agents panel keeps its armed footer after the hop ends (Gotchas). Not driven: the ✕ click, a `Needs you` entry, `!` while om asks about a page (needs a model that raises a card with a page open). Not re-driven: everything else. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261209/r1/` (`tui/30` to `tui/43`, `tui/69`, `tui/72`, `tui/73`, `cli/60-nudge-dismissed-rows.txt`).*

*Re-driven 2026-12-04 (nightly), the nudge box, `/nudges` and the page hop only, tree `f72a2c13b9` (origin/main, v0.508.1+internal), bare lane on 18154 through `bootstrap.internal.ts` (dummy `OM_API_KEY`, dead service URLs), `om chat` on a scratch fake model on 18155 in a private tmux at 150x50, one inbound watch. The workspace opened on `What's new · 1 of 48` (`Workspace is now the default`, button `[ Click to turn it off ]  ctrl+x commands`). First live proofs of #2910 and #2873: ctrl+x `x` twice closed two entries (`1 of 47` was `One-click fixes above the composer` with `[ Click to show me ]`, then `1 of 46`); `/nudges` brought the box back at `1 of 48`; on `/watches` ctrl+x `]` hopped to the next page (`Fires`) and ctrl+x `[` back to `[1] ALL 1`. Source only: the `Needs you` fixes (#2904) and the image shrink (#2901). Not driven: everything else.*

*Re-driven 2026-11-24 (nightly), tree `26d502c689` (origin/main, v0.496.0+internal), guest lane on 18188 through `bootstrap.internal.ts`, a scratch fake model on 18191, private tmux at 150x50. First live proof of #2674: with the model only in `OPENMARKET_LLM_*`, `/setup` lists no MODELS section and SIGN-INS reads `connect ai provider  none connected · …`; after `om init` stored the server, MODELS reads `chat  openai-compatible  fake`, `review  …  fake  auto: same as chat`, `writing  …  fake  auto: same as chat`, and SIGN-INS reads `openai-compatible  fake @ 127.0.0.1:18191  chat, review, writing`, then `Jev  not connected` and `connect another`. Also seen: the `Turn on om's browser?` card opening at chat start while two watches were blocked (Gotchas). Not re-driven: everything else in this file. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261124/r1/` (`cli/44-chat-setup-panel.txt`, `cli/47-setup-models.txt`).*

*Re-driven 2026-11-21 (nightly), tree `3c4839c59d` (origin/main, v0.496.0+internal), guest lane on 18188 through `bootstrap.internal.ts`, `om chat` on a fake model on 18189 in a private tmux at 170x45. The workspace opened on `What's new · 1 of 23`; all 23 titles read in order with ctrl+x `.` (first `Workspace is now the default`, last `Nerd Font icons`); the five `whats-new` blocks merged since 2026-11-20 are unreleased and not in the card. The page tabs across the top (`chat agents watches news follows packages wallet notis usage`), the ctrl+x menu rows `[ previous page`, `] next page`, `1 agents` to `6 wallet`, the sidebar's `WATCHES … status` and `FIRES  2 today` panels, the agents overlay and a run view. Not re-driven: the panel picker, card scroll and open, mouse clicks, slash commands, history search. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261121/r1/` (`cli/50` to `cli/59`).*

*Re-driven 2026-11-18 (nightly), tree `db4ba5c6e2` (origin/main, v0.496.0+internal), guest lane on 18188 with a fake model on 18189 handed to `om chat` through `OPENMARKET_LLM_PROVIDER=openai-compatible`, `OPENMARKET_LLM_BASE_URL`, `OPENMARKET_LLM_MODEL` and `OPENMARKET_LLM_KEY`, private tmux at 170x45, two watches seeded. First live proofs of #2549, #2534 and #2535: the bar's hint reads `ctrl+x  [  prev  ]  next`; a bare `]` in the chat lands in the composer (`❯ ]`); ctrl+x then `]` hops (chat to agents, then to watches); the ctrl+x menu holds `s sort watches by newest`, `[ previous page` and `] next page`; the sidebar header reads `▾ WATCHES  status`, and ctrl+x `s` steps it to `newest` (rows show their age, `now`, `6 min`), `last fired` (`never`) and back to `status`, which `om sidebar --format json` then reads as stored (`sort: status`); the footer keeps `2 watches` with the sidebar showing them. The watches page key strip reads `[ctrl+x] [ ] page`. Not re-driven: search fields, the header click, the `‹`/`›` marks, everything else in this file. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261118/r1/` (`03-tui-ctrlx-hop.png`, `cli/02-ctrlx-menu.txt`, `cli/0*-*.ansi`).*

*Re-driven 2026-11-20 (nightly), What's new and the agents panel only, tree `ba18e48ef3` (origin/main, v0.496.0+internal), guest lane on 18188 with a fake model on 18189 handed to `om chat` through `OPENMARKET_LLM_*`, private tmux at 170x45. The workspace opened on `What's new · 1 of 23` (`Workspace is now the default`); ctrl+x `.` walked all 23 and wrapped to 1. Since #2596 the card holds released entries only: `Arm paper chains from chat` and `Walk an agent run's tree`, which a source build showed before their release, are gone. ctrl+x `1` opened the agents panel; `Tab` to RUNS and `enter` opened an engine run's view with `Steps (1)`. Not re-driven: everything else in this file. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261120/r1/` (`cli/60`, `cli/61`, `cli/77`).*

*Re-driven 2026-11-17 (nightly), tree `8e350d253a` (origin/main, v0.495.0+internal), guest lane on 18188 (guest sign-in 429) with a fake model on 18189 handed to `om chat` through `OPENMARKET_LLM_*`, private tmux at 170x45. First live proof of the four-row top bar (#2523): row 1 and row 3 filler, row 2 the tabs with `[  prev    ]  next` at the right, row 4 a `▀` shadow edge; the transcript starts on row 5. A mouse move over `watches` paints it `48;2;66;70;77` on the `48;2;53;57;64` band, and `chat` stays lit `48;2;227;233;239`. What's new is `1 of 22`, with `2 of 22` `om's browser, from chat` / `/computer shows it and turns it on.` (#2521). `/computer` prints the computer's status rows into the transcript (`Chrome: not checked` there). Not re-driven: the `‹`/`›` cut-tab marks on a narrow terminal, a watch page's folder row, everything else in this file. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261117/r1/` (`02-tui-topbar-hover.png`, `03-tui-slash-computer.png`, `cli/tui-*.ansi`, `cli/tui-whats-new.txt`).*

*Re-driven 2026-11-14 (nightly), tree `05300a3142` (origin/main, v0.495.0+internal), bare lane on 18187 with a fake model on 18186, private tmux at 170x45. The workspace opened on `What's new · 1 of 22` (`Workspace is now the default`); ctrl+x `.` showed `2 of 22` `Blocked sources read in om's browser` (`A source a site blocks reads in om's browser.`, `No model call, and no human check is passed.`), then `3 of 22` `Cap your monthly model spend`. `/version` read `revision  not embedded in this build` and `daemon  0.495.0, pid <lane pid>`. Not re-driven: page tabs, sidebar cards, `/watches`. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261114/r1/` (`cli/tui-0*.txt`).*

*Re-driven 2026-11-13 (nightly), tree `298c469dd7` (origin/main, v0.495.0+internal), bare lane on 18187 with a fake model on 18186, private tmux at 170x45. The workspace opened on `What's new · 1 of 21`; ctrl+x `.` showed `2 of 21` `Cap your monthly model spend` (`One dollar limit for chat, watches, agents.`, `[ Show me ]  set spend.monthly_usd`), then `3 of 21`. `/version` read `om 0.495.0`, `revision  not embedded in this build`, `daemon  0.495.0, pid <lane pid>`. Not re-driven: page tabs, sidebar cards, `/watches`. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261113/r1/` (`tui/`).*

*Re-driven 2026-11-12 (nightly), tree `82094c3a83` (origin/main, v0.495.0+11), bare lane on 18193 (dummy `OM_API_KEY`, dead service URLs) with a fake model on 18192, private tmux at 170x45. The workspace opened with the page tab bar on rows 1 to 3 and `What's new · 1 of 20` (`Workspace is now the default`); ctrl+x `.` paged all twenty: `Publish an agent you made` (2), `A morning brief, on by default` (3), `Tabs across the top of every page` (4), `Check your numbers on a schedule` (5), `See which om build you are on` (6), last `Nerd Font icons` (20). **Page tabs re-driven on the merged tree:** `/watches` lit `watches` (row 2, background 227,233,239) with `4 watches · as of 05:20` at the right; `]` seven times lit news, follows, packages, wallet, notis, usage, then chat; ctrl+x `1` lit `agents`. `/version` read `om 0.495.0`, `revision  not embedded in this build`, `daemon  0.495.0, pid <lane pid>`; a turn answered with the fake's text. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261112/r1/` (`tui/`).*

*Re-driven 2026-11-11 (nightly), tree `0ad4768f66` (origin/main, v0.494.0), bare lane on 18183 (dummy `OM_API_KEY`, dead service URLs) with a scripted fake model on 18182, tmux 140x40. The workspace opened on `What's new · 1 of 16` (`Workspace is now the default`); ctrl+x `.` reached `See which om build you are on` at `2 of 16`, `Agents show what they work on` at `3 of 16` and `Archive the watches you stopped using` at `4 of 16`: the v0.494.0 cut dated `/version`, so it moved ahead of the agent status entry. `/version` printed its rows (`daemon 0.494.0, pid <lane>`), a turn replied, and `/agents` listed seven agents with their brains. Not re-driven: the sidebar cards, the ctrl+x menu, `/watches` search, ctrl+r. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261111/r1/`.*

*Re-driven 2026-11-10 (scheduled maintenance), tree `c9bc93a355` (origin/main, v0.493.1), guest lane on 18161 with a fake model on 18163, private tmux at 140x40, plain chat (`--no-workspace`, `What's new · 1 of 15` on `Agents show what they work on`). First drives of `local-slash` and `history-search`: `/hints` (four forms), `/jobs`, `/jobs cancel`, `/effort` and `/effort bogus`, `/mute` and `/unmute` twice each on `vom-amend`, `/rename` before and after a turn, `/catchup`, and ctrl+r (filter, `no matches`, Enter picks). Evidence: `http://127.0.0.1:8098/verify-om-maint-20261110/r1/` (`tui/01`-`20`).*

*Re-driven 2026-11-10 (nightly), tree `c9bc93a355` (origin/main, v0.493.1), guest lane on 18143 with a fake model on 18144, tmux 140x40. The workspace opened on `What's new · 1 of 16`; ctrl+x `.` twice reached `See which om build you are on` (`3 of 16`), and the last page is `Nerd Font icons` (`16 of 16`); `/version` in the composer printed its rows in the transcript. Sidebar cards, `/watches` and fire cards were not re-driven. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261110/r1/` (`tui/`).*

*Re-driven 2026-11-09 (scheduled maintenance), tree `0d3d29cd27` (origin/main, v0.493.0), bare lane on 18145 (dummy `OM_API_KEY`, dead service URLs) with a scripted fake model on 18144. Workspace opens with `What's new · 1 of 15`, `▾ WATCHES 1 fired · 2 paused` and `▾ FIRES 2 today`, and `While you were away` lists both pushed stories. `/watches`: `[/] search` in the footer of all four views (#2423), and a no-match search on NEEDS YOU. `/setup` (#2400): the window's top row held through 15 Down presses, scrolled only as the cursor neared the bottom (`↑ 1 more ↓ 2 more`, then `↑ 4 more ↓ 1 more`), and wrapped to the top after the last row. Evidence: `http://127.0.0.1:8098/verify-om-maint-20261109/r1/`.*

*Re-driven 2026-11-09 (nightly), tree `5bfa0ccf6` (origin/main, v0.492.0), guest lane on 18143, booted with no guest 429. fake model in a private tmux: `What's new · 1 of 15` to `15 of 15` with ctrl+x `.`, `/watches` (`[1] NEEDS YOU 1  [2] ALL 2`), `/` search, the ctrl+x menu. Not re-driven: cards, `o` open, a click on a fire. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261109/r1/` (`tui/01-03`, `tui/12-15`).*

*Re-driven 2026-11-07 (nightly), `/watches` search and the What's new count only, tree `05f450fc5` (origin/main, v0.492.0; #2384), guest lane on 18141 with a scripted fake model on 18142, tmux 140x36. A fresh home opened the workspace with `What's new · 1 of 15`. `/watches` opened on `[1] NEEDS YOU 1` (a paper book waits for approval); on `[2] ALL 3` the key strip read `[/] search`; `/` showed `search: ▏  enter keeps · esc clears`, `quiet` narrowed to `lane-quiet`, Enter kept `search: "quiet" · / edits · esc clears`, `zzz` read `nothing matches the search`, Esc cleared it. On `lane-probe`'s page Settings' STATUS group read `› Fetch now … [f]` then `› Search watches` (no key); Enter on it opened the list with `search: ▏` already open, on the NEEDS YOU tab, so `probe` read `nothing matches the search` until `2` showed `lane-probe` (README, known product gaps). Not re-driven: everything else here. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261107/r1/` (`tui/01-15`).*

*Re-driven 2026-11-06 (nightly), tree `50fcc594b` (origin/main, v0.492.0), bare lane on 18165 (dummy `OM_API_KEY`, dead service URLs) with a scripted fake model on 18164, tmux 140x40, three accept_all fires on `ws-fired`. A fresh home opened the workspace with `What's new · 1 of 14` (`Workspace is now the default`) and ctrl+x `.` showed `2 of 14` `Agents show what they work on`; the `While you were away` band listed the three stories. A click on the FIRES row `Pool reopens` opened its card with the foot `esc close · enter open · l link · r read more` and `Source  example.com`; `r` grew it with the foot `… r less · [om watch history ws-fired]`, `r` shrank it, `l` left it open, and Enter opened the one-frame watch page (Latest on the left, Settings on the right, `nothing kept yet` / `[h] shows the 3 filtered-out items`). `h` listed the three fires as `filtered out … not sent: no notification channel`; `/` opened `search: ▏  enter keeps · esc clears`, `sauna` narrowed to one row, Enter kept `search: "sauna" · / edits · esc clears`, `zzz` read `nothing matches the search`, and Esc cleared it before Esc went back. `/watches` and `/usage` opened as list-and-panel frames. Not driven: the transcript card's `r`, the wheel in a grown card, a step's on/off switch, `/notis`, `/follows`, `/packages`, `/wallet`, the provider picker, the away-story click. Evidence: `http://127.0.0.1:8098/vom-nightly-20261106/r1/` (`tui/01-open.txt` to `tui/20-usage-page.txt`).*

*Re-driven 2026-11-05 (nightly), tree `3a0ea623e` (origin/main, v0.492.0), bare lane on 18165 (dummy `OM_API_KEY`, dead service URLs) with a scripted fake model on 18164, tmux 140x40. A fresh home opened the workspace with `What's new · 1 of 11` and ctrl+x `.` paged all eleven titles; ctrl+x `a` opened the agents overlay; `/setup` then one Esc repainted the chat and sidebar at once (#2326); `/provider` and `/provider 1` answered `No AI providers connected yet.` on the env-configured fake provider (#2311; the picker needs a stored credential). Not re-driven: the sidebar card clicks, the panel picker, `om sidebar set`, the away-band click (#2315). Evidence: `http://127.0.0.1:8098/vom-nightly-20261105/r1/` (`tui/10`…`tui/17`).*

*Re-driven 2026-11-04 (nightly), tree `9acb5fb56` (origin/main, v0.491.0), guest lane on 18163 with seeded watches and fires, fake model on 18164, private tmux server at 140x40. Plain `launch.sh` opened the workspace (`1 1`): no top bar, `▾ WATCHES  3 fired · 0 paused` with nine rows (`lane-agent`, `cond-probe`, `calendar-probe` and the feed `broken` on a keyless lane), `▾ FIRES  5 today`, the `While you were away · 5 events, 5 stories` banner and `catch-up  down 6m`, and the What's new card `1 of 8`. ctrl+x listed `b hide sidebar`, `p panels`, `a agents` (new, #2282), `w What's new: turn it off`, `x`, `.`, `,`; ctrl+x `.` paged through all eight entries (titles above). A fake-model turn streamed `reply 2 line 1…6`. The mode line `⏵⏵ auto-approve on` and the footer start at column 3, where the input's text starts after `❯ ` (#2285). `--no-workspace` opened plain chat (`1 0`), replayed the turn and showed `What's new · 1 of 7` on `Your agents draw themselves`. Not re-driven: the panel picker, card clicks and scroll, `om sidebar set`, the AGENTS sidebar module, Turn it off. Evidence: `http://127.0.0.1:8098/vom-nightly-20261104/r1/` (`tui/01-03`, `tui/14-15`, `tui/20`).*

*Re-driven 2026-11-03 (nightly), tree `777ee7f21` (origin/main, v0.488.0; #2254 made the workspace the default), lane home 18163, fake model on 18164, private tmux server at 140x40. Before the boot (daemon down): plain `./launch.sh` opened the workspace (`1 1`) with `What's new · 1 of 2` / `Workspace is now the default` / `[ Turn it off ]`; `config get chat.workspace` read `unset (default: on)`; ctrl+x listed `b hide sidebar`, `p panels`, `w What's new: turn it off`, `x … close this one`, `. … next`, `, … previous`; ctrl+x `.` paged to `Nerd Font icons` and the `w` row turned into `turn it on`; on the first entry ctrl+x `w` reopened the chat plain (`0 0`, no card) and stored `chat.workspace = off`. `--workspace` with the setting off opened a split (`1 1`); `--no-workspace` with it on opened plain (`0 0`, no card). After the boot, on the seeded lane: `▾ WATCHES 2 fired · 2 paused` with `○ … broken`, `●` fired, `◌` paused rows, `▾ FIRES 8 today`, and a `show my watches` tool turn in the transcript pane. Not driven: the watch-row and fire-card clicks, card scroll, the panel picker, `om sidebar set`, the 100-column fall-back. Evidence: `http://127.0.0.1:8098/vom-nightly-20261103/r1/` (`tui/01-08`, `tui/20-21`).*

*Re-driven 2026-11-02 (scheduled maintenance), tree `587ce2d0b` (origin/main, v0.480.3), lane on 18168 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 5. Fake model on 18170, tmux 140×36, `om chat --workspace`: the sidebar showed `▾ WATCHES` (fired count) and `▾ FIRES` (`5 today`) beside the resumed conversation. Not driven: the ctrl+x menu, panel picker, scroll checks.*

*Re-driven on main 2026-11-02 (nightly), tree `2567b7974` (origin/main, v0.480.3), lane on 18163 with a fake model on 18164, tmux at 140x40. Plain `om chat` on the fresh home: the `╭─ What's new ── ✕ ╮` card (`Workspace: chat with a live sidebar`, `[ Turn it on ]  ctrl+x for commands`) with `1 0`; `C-x` listed `w  What's new: turn it on` and `x  What's new: close this one`; `x` closed the card. `--workspace`: `1 1`, the `│` divider, the dotted rules, `▾ WATCHES  1 fired · 0 paused` over `○ calendar-probe broken`, `○ 127.0.0.1:18166/rss late`, `● lane-probe 7 min`, `○ demo`, then `▾ FIRES  2 today` with two `● filing · new story` rows naming `lane-probe`, and `ctrl+x for commands` as the last sidebar row. A click on the `● lane-probe` sidebar row (column 115, row 6) drew the card level with it (`State fired 7 min ago`, `Source inbound · lane-probe`, `Value filing · new story`, `Chain no steps`, `Recent fires`, `esc close · o open · [om watch show lane-probe]`) and Esc closed it. Not driven: the `w` press, the transcript fire-card click, the dot colours, `o`, the card scroll, the panel picker, `om sidebar`. Evidence: `http://127.0.0.1:8098/vom-nightly-20261102/r1/` (`tui/01-04`, `tui/10-12`).*

*Re-driven on main 2026-11-01 (nightly), tree `7ce379c45` (origin/main, v0.480.3), lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 2.9. Fake model on 18164, tmux 140x36. `--workspace` (flags `1 1`): the frame with `│` at column 104, dotted `┄` rules around `▾ WATCHES 3 fired · 1 paused` and `▾ FIRES N today`, rows `● ws-fired`, `○ demo`, `◌ ws-paused paused`, `○ calendar-probe broken`, and the `ctrl+x for commands` hint; it opened `resuming from 1 prior turn` after the plain-chat run. ctrl+x `p` read `panels · 2 of 3 on` with `● WATCHES`, `● FIRES`, four `○` rows and `enter toggle`. `fire-card-click` (#2225): a titled push (`Headline Beta 20261101`) landed in the transcript within 6 s; a click on its row (column 108, row 23) opened the card with `╭` on row 12 and `╰` ON the clicked row 23 (the card would overflow below), `╮` at column 102, two left of the divider at 104, reading `● Headline Beta 20261101`, `Watch ws-fired`, `When 03:44 · just now`, `Source ws-fired`, `Kind filing · new story`, the summary and the foot `esc close · o open · [om watch history ws-fired]`; Esc closed it; `o` opened `👀 ws-fired` (LATEST) and Esc came back with the sidebar; after ctrl+x `b` (no `│`, the rule hint) the same click put `╮` at column 138 of 140. `om sidebar --format json` read the default `watches` + `fires` layout. Exit history held the five shell lines and no chrome. Not driven: the dot colours (the ANSI read was not parsed), the 20-fire scroll, `om sidebar set`, collapse, the narrow resize, a live model turn. Evidence: `http://127.0.0.1:8098/vom-nightly-20261101/r1/` (`tui-B1`…`tui-B9`, `tui-B-history.txt`).*

*Re-driven on main 2026-10-31 (nightly), tree `dfefe0a21` (origin/main, v0.480.2), lane on 18163 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 1.6, fake model on 18164, tmux 140x36. `fire-card-click` (#2225, now on main): two titled pushes folded into `ws-fired · 2 updates since 04:23` with one story row each; a click on the `Headline Alpha` row (column 20) opened the card whose `╭` sits at column 51 and `╮` at column 102, two columns left of the divider at 104, with its bottom border `╰…╯` ON the clicked row (it ends on the row when the card would overflow the bottom); the card read `● Headline Alpha 20261031`, `Watch ws-fired`, `When 04:23 · just now`, `Source ws-fired`, `Kind filing · new story`, the summary, and the foot `esc close · o open · [om watch history ws-fired]`; Esc closed it; `o` opened `👀 ws-fired` (LATEST tab) and Esc came back to the chat with the sidebar. With the sidebar hidden (ctrl+x `b`) the same click put `╮` at column 138 of 140. After `watch remove ws-fired --yes` the same click drew the headline, a blank, `no longer stored`, and the foot `esc close · o open`. Dot colours (#2219): `●` green on the fired watches, `○` red on the broken `calendar-probe`, `○` green on `demo`, `◌` grey on `ws-paused`; no `late` row was reachable. ctrl+x `p` read `panels · 2 of 3 on` with `● WATCHES`, `● FIRES`, four `○` rows and `enter toggle`. Plain `om chat` showed the What's new card (`1 0`), the ctrl+x `w`/`x` rows, and `x` closed it (`0 0`). Not driven: the 20-fire scroll, `om sidebar set`, collapse, the narrow resize, a live model turn in the workspace. Evidence: `http://127.0.0.1:8098/vom-nightly-20261031/r1/` (`tui-B1`…`tui-B9`, `tui-A1`, `tui-A2`).*

*Verified: 2026-10-30, branch `daryl/tui-fire-card-open` at `94ccee12b` (PR #2225, off origin/main `0e7929feb`, v0.480.2), lane 18112, fake model 18108, tmux 140x36: `fire-card-click` only. Three `om event push` fires on an inbound `accept_all` watch; a click on the first card's headline row opened the fire card level with that row at the transcript pane's right edge (Watch, When, Source, Kind, `esc close · o open · [om watch history ws-fired]`), esc closed it, and a click on the sidebar FIRES row drew the same card lines. On the folded `2 updates since` card a click on the first story line opened that fire with its summary and a click on the title opened the newest; `o` opened the watch page; with the sidebar hidden the card sat two columns from the screen's edge. Not on main yet.*
*Re-driven 2026-10-30 (scheduled maintenance), tree `3cb50a821` (origin/main, v0.478.0), fresh lane on 18165, host load average about 140. Fake model on 18167, tmux 140x36. Plain `om chat` on the lane showed the What's new card with `1 0` mouse and alternate flags. Ctrl+X listed `w What's new: turn it on` and `x What's new: close this one`, and `x` removed the card (`0 0`). In `--workspace`, ctrl+x `p` opened `panels · 2 of 3 on`; turning CALENDAR on gave `3 of 3 on` with `enter toggle · turn one off to add`, and the sidebar showed `▾ CALENDAR nothing scheduled`. `om sidebar set watches calendar usage` gave `▾ USAGE $0 · 24h` with `no model calls in 24 h`, then `$0.00 · 24h` and an `○ openai-compatible/fake` row after one fake turn. `om sidebar reset` restored watches and fires. Evidence: `http://127.0.0.1:8098/verify-om-maint-20261030/r1/` (`cli/51-53`).*
*Re-driven 2026-10-30 (nightly), tree `3cb50a821` (origin/main, v0.478.0), lane on 18163 with a fake model on 18164, tmux at 140x36, under a host load average near 150. These ran on main for the first time on a lane: #2195, #2198 and #2207. The frame put a `┄` rule above and below each panel header (`▾ WATCHES 1 fired · 0 paused`, `▾ FIRES 2 today`). ctrl+x listed `b hide sidebar` and `p panels`. `p` opened `panels · 2 of 3 on` (`● WATCHES`, `● FIRES`, then `○ PAPER`, `○ POSITIONS`, `○ CALENDAR`, `○ USAGE`, foot `enter toggle`). Three Downs and Enter turned POSITIONS on: the box read `3 of 3 on`, POSITIONS moved up among the on rows, PAPER, CALENDAR and USAGE drew dim (SGR 2), and the foot read `enter toggle · turn one off to add`. The new panel read `▾ POSITIONS none open` and `○ no venue paired  om setup`. A click on `● probe-1030` opened its card with the foot `esc close · o open · [om watch show probe-1030]`. `o` opened `👀 probe-1030` on its LATEST tab, and one Esc returned to the workspace. `n` then `o` left `❯ no` with the card open. Exit history held the `shell-history-*` lines and the transcript. Not driven: the 20-fire card scroll and the containment wheel (the seed was two fires), the FIRES and USAGE cards' `o`, the one-panel floor, collapse, resize, go-to-recent and a model turn. Evidence is local only, because the `8098` renderer did not answer: `artifacts/vom-nightly-20261030/r1/tui-*.txt` in the run's product worktree.*

*Verified: 2026-10-29, branch `daryl/sidebar-card-scroll-open` at `7a16b5e0b` (off origin/main `d14955d8e`), lane 18103, fake model 18108, tmux 140x36: `card-scroll` and `card-open-page` only. A watch card with 20 fires scrolled to its end in five wheel-downs with the foot pinned; twelve wheel-ups over it left transcript columns 1-49 identical while the control wheel over the chat moved it two lines; `o` opened `👀 basis-blowout`, `o` on a FIRES card opened `👀 funding-flip`, and `n o` left `❯ no` with the card open. Not driven live: the USAGE card's `o` (unit-tested only). Evidence: `http://127.0.0.1:8098/vom-sbcard/r1/`.*

*Verified: 2026-10-29 (nightly), tree `32ca0d6c7` (origin/main, v0.467.0), lane on 18103 with a fake model on 18107, tmux at 140x36. Plain `om chat` on a fresh lane showed the What's new card (mode flags `1 0`); ctrl+x listed `w What's new: turn it on` and `x What's new: close this one` and no `b` row; `w` stored `chat.workspace = on` (`stored as tui.workspace`) and reopened the chat as a workspace (`1 1`). There: `▾ WATCHES 2 fired · 1 paused` on row 2, `▾ FIRES 3 today` and the `ctrl+x for commands` bottom row; ctrl+x listed only `b hide sidebar`; a click on `● ws-fired` (row 4) opened its card with its top on row 4; `om sidebar set watches paper` printed `Module 1: watches (show all)`, `Module 2: paper` and `Available: watches (show all|fired|attention), paper, fires`, and `▾ PAPER 2 accounts` appeared within 30 s; ctrl+x `b` left the rule reading `── ctrl+x for commands ─`; eight wheel-ups froze the stream at `reply 2 line 16` and the `Go to recent` pill jumped to `reply 2 line 40`; exit history held the `shell-history-*` lines and the transcript with no chrome; `om sidebar reset` restored `watches (show all)` then `fires`. Over MCP stdio `sidebar_layout` is not a tool (`Tool sidebar_layout not found`). Not re-driven: collapse, the 100-column resize, the live-row timing, the PAPER wheel containment, close-on-click, the near-bottom flip and a live model turn. Evidence: `http://127.0.0.1:8098/vom-nightly-20261029/r1/` (`tui-*.txt`).*

*Verified: 2026-10-29, on main since #2182 (`a521e2fc9`), #2187 (`705d67f2f`), #2189 (`7cf1f4d40`) and #2195 (`26c96a0f5`).*

For #2195, on a copy of a real home at 140x36 (branch tree `b8af912e7`):

- ctrl+x listed `p          panels`; `p` opened `panels · 2 of 3 on` with `● WATCHES`, `● FIRES`, then `○ PAPER`, `○ POSITIONS`, `○ CALENDAR`, `○ USAGE`.
- At `3 of 3 on` the off rows drew dim (SGR 2), the foot read `enter toggle · turn one off to add`, and Enter on a dim row changed nothing.
- With one panel on, the foot read `enter toggle · one panel stays on` and Enter on it changed nothing.
- Under 110 columns the picker drew nothing.
- `▾ POSITIONS none open` and CALENDAR's empty state matched `polymarket_account_positions` (`[]`) and `calendar_list` (no occurrences); `▾ USAGE $54.20 · 24h` rows matched `usage_llm {since: 24h, by: model}`.
- Evidence: `~/Documents/dev-notes/pi-tui-opencode-multipanel/run-artifacts/workspace-sidebar/more-panels/u9b-*`.

For #2189, on copies of a real home at 140x36:

- The foot hint read `ctrl+x for commands`, and ctrl+x opened a centered `ctrl+x commands` menu.
- `b` hid the sidebar, and a click on `show sidebar` brought it back. ctrl+x then `q` typed `q`, and a click outside closed the menu.
- With a card open, Esc closed the menu first.
- A card opened from row 3 had its top on row 3; one opened from row 26 flipped to end on row 26.
- A home with no stored layout showed `▾ FIRES` under WATCHES.

For #2198 (merged as `8ae942fe0`, driven on `567d13ad5` at 140x36 against a copy of a real home on a dead daemon port): every panel header sits between dotted `┄` rules. Open: rule, `▾ WATCHES 19 fired · 73 paused`, rule, the watch rows, rule, `▾ FIRES 26+ today`, rule. Folded: rule, `▸ WATCHES`, rule, `▾ FIRES`, rule. The first rule took the blank top row, so `▾ WATCHES` stayed on row 2. The rows below therefore supersede #2187's blank first row.

For #2187 (tree `96c6ef3bd`): the sidebar's first row was blank and `▾ WATCHES` sat on row 2; a click on a watch row opened its card, a click on the card and a drag across the chat left it open, and a click in the chat closed it. For #2182 (tree `4a1b3b1e3`): the frame fills the screen: no top bar, the divider starts on row 1, and a muted `ctrl+x b hide sidebar` is the sidebar's bottom row. `ctrl+x b` hid the sidebar, so the rule above the composer ended in `ctrl+x b show sidebar` and the footer regained `95 watches (22 armed)`. Pressing it again restored the sidebar, and `ctrl+x q` typed `q`. With `watches fires`, `▾ FIRES 28+ today` listed two-line rows, and a click opened the fire card (Watch, When, Source, Kind, summary). A click on `▾ WATCHES` folded it to `▸ WATCHES` and stored `collapsed true`. Those checks used a copy of a real home with its daemon port pointed at a dead port. Earlier, on 2026-10-27 (tree `4734c802a`, lane 18122 at 140x36, fake model), follow-at-end, the go-to-recent pill, the 100-column hide, exit history, the `1 1`/`0 0` mode flags, the WATCHES row and card, `om sidebar set` and the PAPER wheel containment were driven. A live `anthropic/claude-sonnet-5-5` turn, "only show fired watches in my sidebar", called `sidebar_layout {show: fired}` once, and the chat redrew at once.

Since #2254 (v0.487.0) `om chat` opens as a split view on the terminal's
alternate screen by default (`chat.workspace` defaults to `on`): transcript left, a sidebar of
modules right (WATCHES then FIRES by default, up to 3 of WATCHES, FIRES, PAPER,
POSITIONS, CALENDAR, USAGE), today's composer,
mode line and footer underneath. The person scrolls the transcript in the app,
clicks a watch for its card, and asks om or runs `om sidebar` to change what the
sidebar shows. `om config set chat.workspace off` keeps chat in the terminal's
scrollback; `om chat --no-workspace` does that for one session and
`om chat --workspace` opens one split session with the setting off. The workspace
announces the change on a **What's new** card that turns it off in one press.

## Sub-features

- `workspace-frame` — full screen (no top bar), a divider from row 1, a dotted `┄` rule above and below every panel header (the first panel's top rule is the sidebar's row 1; a folded panel keeps its top rule), the divider meets the composer's top rule at a `┴` junction (no separate closing rule since `daryl/tui-readability`), the spinner and queue as the transcript pane's last rows, the sidebar hidden under 110 columns.
- `follow-and-go-to-recent` — follow at the end; scrolled up, the last row is a `↓ Go to recent messages` pill that a click resolves.
- `running-tool-row` — (#3074) a `Running <tool>` row while a call is out; see [chat-transcript-layout.md](chat-transcript-layout.md).
- `watch-card-chart-keys` — (#3067) `c` and `v` on a creation card pick what its chart shows; see [watch-chart-events.md](watch-chart-events.md).
- `sunset-reads` — (#3066) a watch with an end date reads `closing`, then `ended`; see [watch-sunset.md](watch-sunset.md).
- `nudge-counter` — `1 of 60` on the box above the composer counts the box's own cards (asks and tips), not watches (`agent/channels/whats-new-card.ts:205`).
- `exit-history` — on quit the terminal history holds the transcript only.
- `watches-module` — the header names the sort: `status`, `newest` or `last fired`. The dot's colour is health (#2219): green ok, yellow `late` or `needs you`, red `broken`, no colour `◌` paused. Its fill is recency: `●` fired in 24 h with an ink age, `○` quiet. A watch whose only broken rows are late source clocks (`source_stale`, `source_never_checked`) reads `late` in yellow and shows under `show attention`; that state is unit-tested only (a lane cannot stage a source overdue while om runs). The FIRES `N today` header is ink. The footer keeps its `N watches` count beside the sidebar since #2535 (`ee998f9e2a`; live 2026-11-17: `… om running ✓ · 2 watches · /news` with WATCHES showing). Before it, the footer dropped the count while the sidebar showed.
- `watch-card` — a click opens State, Source, Value, Chain, Recent fires beside the clicked row (its top level with the row, or ending on it near the bottom); Esc or a click in the chat closes it, while a click on the card or a drag across the chat leaves it open.
- `card-scroll` — (on main since #2207) the card fits the body's rows; the wheel over it scrolls its body under a pinned foot with a `┃` thumb and never moves the chat. A watch card lists 20 recent fires.
- `card-open-page` — (#2207; Enter since #2328) the foot reads `esc close · enter open · [om …]` on watch, fire and usage cards; Enter on an empty composer closes the card and opens the watch page (a fire: its watch) or `/usage`; with a draft, Enter sends it and the card stays. `o` now always types. Paper, positions and calendar read `esc close · [om …]`.
- `read-more` (#2307): `r` on an empty composer grows a sidebar or transcript card in place to the transcript's size, the foot reads `r less`; PgUp, PgDn and the wheel scroll it, `r` shrinks it, Esc closes it. A fire shows its whole text, link, source and delivery.
- `fire-link` (#2363): `l` on an empty composer opens a fire card's link in the browser and leaves the card open; the foot reads `esc close · enter open · l link · r read more`. A fire with no link has no `l`.
- `latest-search` (#2363): `/` on a watch page opens `search: ▏  enter keeps · esc clears` under Latest and narrows it as you type; Enter keeps `search: "<text>" · / edits · esc clears`; no match reads `nothing matches the search`; Esc clears the search before it leaves the page.
- `list-search` (#2384): on the `/watches` list `/` is search; the key strip reads `[/] search` and the prompt is the same `search:` line as `latest-search`; a search that matches nothing reads `nothing matches the search`. It narrows the tab on screen only: the list opens on NEEDS YOU while anything needs you, else on ALL. Since #2423 every view where `/` searches says so: on a lane with one needs-you row and five watches, the footer of NEEDS YOU, ALL, SHARED (empty, `nothing shared yet`) and UNSHARED each carried `[/] search`, and `/` then `zzq` on NEEDS YOU read `nothing matches the search` (live 2026-11-09).
- `search-watches` (#2384): a watch page's Settings STATUS group has a key-less `› Search watches` row under `› Fetch now`; Enter on it leaves the page and opens the `/watches` list with `search:` already open. A watch whose file cannot be read, or whose package is gone, has no such row.
- `page-frame` (#2309): the watch page is one screen, Latest on the left and Settings on the right (rows you change in place, each with its `[key]`, except the key-less `Search watches`); `/watches`, `/news fires`, `/notis`, `/follows`, `/packages`, `/usage` and `/wallet` show a list with a detail panel that follows the cursor. `/watches` rows carry no icons.
- `fire-card-click` — (#2225, on main since `b85950bb7`, v0.480.2) a left click on a fire card in the transcript opens the sidebar's fire card (one `fireDetailCard` for both entry points) level with the clicked line at the transcript pane's right edge: beside the sidebar, or two columns from the screen's edge with the sidebar hidden; it needs 110 columns either way. On a folded card a story line opens that story; the title and the `+N earlier` line open the newest. Esc closes it, `o` opens the watch page, press-and-drag still selects text, and plain `om chat` (no mouse) is unchanged.
- `sidebar-layout` — `om sidebar` / `set <module...> [--watches-show all|fired|attention] [--watches-sort status|new|fired]` / `reset`; the agent tool `sidebar_layout` (terminal chat only).
- `watches-sort` (#2534, on main since `66eef8d4c5`): the WATCHES header's right side is the order in plain muted text, `status`, `newest` or `last fired` (no glyph, no fired/paused counts). A left click on it steps status → new → fired → status and stores `sort` in `tui.sidebar`; a click elsewhere on the header still folds. A pointer move over it paints ink on `48;2;66;70;77` (the tab bar's hover band); a move onto the title or a dotted rule clears it. ctrl+x `s` reads `sort watches by <next>` and steps it too. `new`: newest created on top, each aside the age since created (`3 d` from two days). `fired`: newest fire on top, aside its age or `never`. Live 2026-11-17 at `d40eba6936`, tmux 150x40, header on row 6, control at columns 141-148: SGR move `\e[<35;143;6M` lit it, a move to column 125 or onto row 7 cleared it, clicks at 143 stepped all three orders, a click at column 120 folded with the order kept. Re-driven at `a314bf0191` with the glyph dropped: hover lit `last fired`, a click went to `status`. Evidence: `http://127.0.0.1:8098/om-watches-sidebar-sort/r3/` (r2 has the glyph version). Earlier pass (r1, `2362eafe90`, header words then `newest first`/`last fired first`): Live 2026-11-17 at `2362eafe90` on a bare lane (18141, fake model 18142, tmux 150x40) with four watches created in order (`aa-oldest`, `bb-fired` with one push, `cc-paused` paused, `dd-newest`): status `bb, aa, dd, cc`; new `dd, cc, bb, aa`; fired `bb 1 min, aa/cc/dd never`; `om sidebar set watches fires --watches-sort new` redrew the open chat on the first poll, and a relaunch opened on `newest first`. Captures are `tmux capture-pane -p -e` rendered to PNG. Evidence: `http://127.0.0.1:8098/om-watches-sidebar-sort/r1/`.
- `paper-module` — one row per paper account (name, cash, realized P&L), `N accounts` header.
- `contain-scroll` — a wheel over a sidebar section, its header or the hint row never moves the transcript.
- `fires-module` — on by default under WATCHES: every watch's newest fires, two lines a fire (title and age, then the watch), `N today` header, a card per fire. A home with a stored layout keeps it; `om sidebar reset` takes the default.
- `collapse` — a click on `▾ NAME` folds a panel to `▸ NAME`, stored as `collapsed` in the layout.
- `command-menu` — ctrl+x opens a centered `ctrl+x commands` menu of the keys it takes next (`b` hides or shows the sidebar, `p` opens the panel picker). A listed key, enter or a click runs a row; esc, ctrl+x or a click outside closes it; any other key closes it and types. It scrolls past 8 rows.
- `whats-new-card` — a 49-column `What's new` card at the foot of the transcript pane (or above the composer in plain chat), one entry per recent CHANGELOG item, newest layout switch first. On a fresh home at `298c469dd7` it reads `What's new · 1 of 21`: `Workspace is now the default` / `Chat, sidebar and composer on one screen.` / `Prefer the scrollback chat? Turn it off.` / `[ Turn it off ]   ctrl+x for commands`; the twenty-one entries, in order (layout switch first, then newest date, ties in file order), are `Workspace is now the default`, `Cap your monthly model spend` (#2448, `Show me` runs `set spend.monthly_usd`), `Publish an agent you made` (#2458), `A morning brief, on by default` (#2467), `Tabs across the top of every page` (#2457), `Check your numbers on a schedule` (#2463), `See which om build you are on` (#2428, `Show me` runs `/version`; seventh since #2448), `Agents show what they work on`, `Archive the watches you stopped using`, `Search a watch's Latest list`, `Search your watches` (#2384, `Show me` runs `/watches`), `Your agents draw themselves`, `A page for each agent`, `Tune an agent with words`, `An agent is a folder`, `Portraits that move`, `Pick your AI provider`, `Give a watch's agent your ask`, `Pause Firecrawl offers`, `MCP clients write in your voice`, `Nerd Font icons` (see [chat icons](./chat-tui-icons.md)). Plain chat leaves out the workspace entry, so it reads one fewer and opens on `Agents show what they work on`. The count grows with each release that adds a `whats-new` block; assert on the entry titles, not the ordinal. The `‹ ›` arrows, ctrl+x `.` (next) and ctrl+x `,` (previous) page; ctrl+x `w` runs the entry on screen (`What's new: turn it off` on the first); ✕ or ctrl+x `x` closes the whole box since #2958 (every release entry's id goes into `tui.whats_new.dismissed`; before, it closed the entry on screen and paged to the next). `Turn it off` stores `chat.workspace off` and reopens the same conversation as plain chat with no card. An entry shows only within 60 days of its date, only while its setting is not already applied, and at 49 columns or wider; the workspace entry shows only in a workspace, and an entry that turns the workspace on only in plain chat at 110 columns or wider (`shared/whats-new.ts:69-80`).
- `nudges` (#2904, #2910; the box and `/nudges` live 2026-12-04): the What's new card is now the box above the composer for om's one-click fixes too. A check's entry heads `Needs you` (a drifted listing: `<label> · published steps are behind`, rows `Ships v<next> · …` and `Price: …`) with one button, `Republish`, `Retry`, `Retry lane`, `Check now` or `Resume` (the last four only on a watch that reaches no money); release entries head `What's new`. Every button says what a click does: `[ Click to turn it off ]`, `[ Click to show me ]`, `[ Click to republish ]`, `[ Click to check now ]`. Since #2958 one ✕ or ctrl+x `x` closes every entry the box holds (live 2026-12-09: 51 entries, one chord; it closed the shown entry only before), and the menu row reads `x What's new: close` (`close this one` before). A check closed this way comes back when its fact changes; a release entry comes back only with `/nudges`. `/nudges` (`Bring back the box above the composer: what needs you, what's new`) clears every close, reads the checks again and reopens the box; with nothing left it prints `Nothing needs you, and nothing is new.`, under 49 columns `The box needs a terminal 49 columns wide`, and on a surface with no terminal ``What needs you and what's new show in `om chat` on a terminal: run /nudges there.`` (source).
- `page-hop` (#2873, #2891, #2896, #2897; live 2026-12-04): ctrl+x `[` and `]` hop pages from the `/watches` list too (before, the list took the brackets as its own keys); a `[` typed into its search stays text (source). Pages, the agents panel and prompts route keys through one dispatcher (`key-dispatch.ts`, `page-keys.ts`); ctrl+c on a page is the page's decline and ctrl+d quits only from an empty, idle composer (source). `OM_TUI_KEY_ASSERT=1` logs key conflicts. Since #2903 the hop is sticky (live 2026-12-09): after ctrl+x, each `[` or `]` hops with no ctrl+x before it, the tab bar shows a lit ` PAGES ` chip where the muted `ctrl+x` was, and a page's footer reads `[ ] page` and `esc done` where it read `ctrl+x [ ] page`. esc or ctrl+x ends it, and any other key ends it and acts as itself; a mouse move does not end it (source). On the chat ctrl+x still opens the menu, and its `[` and `]` rows start the hop. Since #2902 a `!` or a tab typed into a page's search stays in the field while om asks about that page (the page shows `⚠ om is asking: <card title>` and a `! answer` keycap); with no field focused `!` still answers and closes the page (the field half live 2026-12-09 with no ask open; the ask is source only).
- `compact` (#2997, live 2026-12-16): `/compact` folds everything but the newest turn into one summary and answers `Compacted <n> messages into 1 summary`; `/compact <what to keep>` steers the summary (under 500 characters). It refuses with `Nothing to compact yet.`, `A reply is still running. Run /compact when it finishes.` or `No model is connected. Run /setup, then /compact.` The daemon's door is live ([agent-panel.md](agent-panel.md), `compact-door`).
- `resume-history-row` (#2996, live 2026-12-16): opening a chat whose stored history cannot all be read prints one warning row under the replayed turns, for example `History: 3 earlier messages could not be read`. The model's copy of that line is live ([agent-panel.md](agent-panel.md), `history-damage`).
- `image-shrink` (#2901, source only): a pasted picture over 3.8 MB is shrunk to fit (longest edge 2000, turned upright) and noted `[image 1] png · 1145×818 · 2.9 MB · shrunk to fit from 18.4 MB`; WebP and GIF over the limit are still refused.
- `setup-models` (#2674, live 2026-11-24): `/setup`'s CONNECTIONS page opens with ACCOUNT, then MODELS (`chat`, `review`, `writing`, each with its provider and model, `auto: same as chat` when unset) and SIGN-INS (each stored sign-in with the jobs it runs, or `unused`; a self-hosted one reads `<model> @ <host:port>`), then ADD A CHANNEL, NEWS VENDORS, X, READING, SITE KEYS, SEARCHES ON YOUR MODEL KEYS, TRADING VENUES, MANAGED STRATEGIES and DAEMON. MODELS appears only when a sign-in is stored: a model set by `OPENMARKET_LLM_*` alone shows SIGN-INS `connect ai provider  none connected`.
- `setup-esc` (#2326): `/setup` opens the CONNECTIONS page; one Esc repaints the split-view chat at once, transcript and sidebar, rather than leaving the pane blank.
- `provider-picker` (#2311): a bare `/provider` opens a picker titled `provider · esc keeps <current>` with `<provider> ← current` rows and `can't answer: <cause>` on a provider that cannot; `/provider <name|#>` answers `Provider switched to …`, `… is already active`, or `… can't answer: <cause>.` with the fallback that answers meanwhile. A provider given only by `OPENMARKET_LLM_*` env (the fake-model lane) is not a connected provider: `/provider` answers `No AI providers connected yet. \`/setup\` connects one.` and `/provider 1` adds `(or \`om init\` from a shell)`, while the footer reads `openai-compatible/fake`. The picker itself needs a stored provider credential (live verification pending).
- `away-story-click` (#2315, live 2026-12-27): in the `While you were away` band a click on a story row opens that fire's card (Esc closes it); the quiet, failing and `/news for the rest` rows open nothing (source). To drive it, push fires while no chat is open, open `om chat`, and send the click to the pane as an SGR mouse sequence (`printf '\033[<0;<col>;<row>M'`, then the same ending in `m`, through `tmux send-keys -l`).
- `panel-picker` — ctrl+x `p` swaps the menu box for `panels · N of 3 on`: every module, the on ones first (`●`, layout order) then the off ones (`○`, registry order). Enter or a click toggles a row and the box stays open; turning one on appends it with its defaults. At 3 on the off rows dim and wait (`turn one off to add`); the last panel on stays on (`one panel stays on`). Each toggle stores the layout like `om sidebar set`. Under 110 columns it lists nothing.
- `positions-module` — POSITIONS: open Polymarket then Hyperliquid positions, each by the size of its P&L; header the summed P&L or `none open`; a row's sub line `Polymarket · 120 sh @ 0.42` or `Hyperliquid · 0.5 @ 64,210 · 5x`. An unpaired venue is skipped (neither paired: `○ no venue paired  om setup`); a failing read is one red `Venue: cause` row. Polls every 60 s. Card: Venue, Size, Entry, Now or Value, P&L, Liq.
- `calendar-module` — CALENDAR: scheduled occurrences from now, earliest first, with an `in 5m` / `in 2h` / `now` countdown; header `next in …` or `nothing scheduled`. Polls every 300 s.
- `usage-module` — USAGE: model spend over the last 24 h, one row per provider/model by cost; header `$X · 24h`. Polls every 60 s.
- `sidebar-toggle` — `b` in the ctrl+x menu hides or shows the sidebar for the session. The muted `ctrl+x for commands` hint sits on the sidebar's bottom row, or on the composer's top rule while it is hidden.

- `scroll-window` (#2400): list rows hold still while the cursor moves down a page; the window scrolls only when the cursor reaches the third-last shown row (`scroll-window.ts`, `SCROLL_MARGIN_ROWS = 2`). `/setup` used to pin the cursor to the top edge. Live on `/setup` 2026-11-09; the news home and other list pages share the helper and were not driven.
- `local-slash` (`agent/slash.ts`, `agent/channels/mute-route.ts:195-253`, `cli-tui-core.ts`): `/hints [simple|verbose|off|help]`, `/jobs [show|cancel <id>]`, `/effort [<level>]`, `/mute <watch> [for <time>]`, `/unmute <watch>`, `/rename <name>`, `/catchup` and `/brief` answer in the transcript without a model call, except `/catchup`'s narration turn and `/brief`'s background write.
- `history-search` (`agent/channels/tui-history-search.ts:115-166`): ctrl+r opens a panel over the composer, `history · type to filter · ↑/↓ move · enter picks · esc back`, with the query row `/ <query>`, matching prompts newest first and `no matches` when none; Enter puts the pick in the composer.

## How to get to it (user POV)

- `om chat` in a terminal at least 110 columns wide (narrower, it falls back to
  plain). `om chat --workspace` forces it for one session when the setting is off.
- Back to the scrollback chat: the What's new card's `[ Turn it off ]` (ctrl+x
  then `w`), `om config set chat.workspace off`, or `om chat --no-workspace` for one
  session.
- `om sidebar set watches paper` (or `watches fires`) from any shell; the open chat redraws within 30 s.
- ctrl+x in the chat for the command menu, and a click on a panel header.
- In the chat: "only show fired watches in my sidebar".

## Driving it with control-om

Preconditions: a lane the run started, from the checkout under test; a private
tmux server; and a model, because `om chat` refuses to open without one (a
guest lane opens the setup walk instead). Use a local fake model: it costs
nothing, and it streams long replies, which the scroll checks need. The
model rides the CLI call's `OPENMARKET_LLM_*` variables (the launcher below), so
a plain guest lane works too, even while its guest sign-in is rate limited
(driven 2026-11-17); the header then reads `guest` and `fake · openai-compatible`.

- **Fake model.** Use a second assigned agent port beside the lane's
  (preflight it with `lsof -nP -iTCP:<port> -sTCP:LISTEN`), save this as
  `server.ts` in a scratch directory, and run
  `FAKE_PORT=<fake-port> bun server.ts & echo $! > server.pid`. `FAKE_PORT` is
  required: the script refuses to guess a port.

  ```ts
  // Fake OpenAI-compatible /v1/chat/completions: streams a long numbered reply.
  const port = Number(process.env.FAKE_PORT);
  if (!Number.isInteger(port) || port <= 0) throw new Error("set FAKE_PORT to your assigned port");
  let turn = 0;
  const enc = new TextEncoder();
  Bun.serve({
    hostname: "127.0.0.1",
    port,
    async fetch(req) {
      const url = new URL(req.url);
      if (url.pathname.endsWith("/models")) return Response.json({ data: [{ id: "fake" }] });
      if (!url.pathname.endsWith("/chat/completions")) return new Response("nope", { status: 404 });
      const t = ++turn;
      const lines = Number(process.env.FAKE_LINES ?? "80");
      const delay = Number(process.env.FAKE_DELAY_MS ?? "400");
      const stream = new ReadableStream({
        async start(c) {
          const send = (o: unknown) => c.enqueue(enc.encode(`data: ${JSON.stringify(o)}\n\n`));
          const base = { id: `x${t}`, object: "chat.completion.chunk", created: 0, model: "fake" };
          for (let i = 1; i <= lines; i++) {
            send({ ...base, choices: [{ index: 0, delta: { content: `reply ${t} line ${i}: funding basis open interest skew\n\n` }, finish_reason: null }] });
            await Bun.sleep(delay);
          }
          send({ ...base, choices: [{ index: 0, delta: {}, finish_reason: "stop" }] });
          c.enqueue(enc.encode("data: [DONE]\n\n"));
          c.close();
        },
      });
      return new Response(stream, { headers: { "content-type": "text/event-stream" } });
    },
  });
  ```

  The turn counter is per server, not per chat: title and other side calls
  consume numbers, so `reply 3` may be the first reply on screen.
- **Seed watches** (from [event-ingest-and-fire.md](event-ingest-and-fire.md),
  same commands):
  - `control-om om -- watch create ws-fired --inbound --format json`, then
    `control-om om -- watch edit ws-fired --classifier-mode accept_all --format json`,
    then `control-om om -- event push ws-fired --text "<any unique string> probe" --kind filing --format json`
    (expect `accepted:true`, `delivery:"daemon"`).
  - `control-om om -- watch create ws-armed --inbound --format json`.
  - `control-om om -- watch create ws-paused --inbound --format json`, then
    `control-om om -- watch pause ws-paused --format json`.
- **Seed paper** (optional): `control-om om -- paper create lane-paper-a --cash 5000 -y`
  and `control-om om -- paper create lane-paper-b --cash 1000 -y`; read them back with
  `control-om om -- paper ls --format json` (the verb is `ls`).
- **Launcher.** Write `launch.sh`:

  ```bash
  #!/usr/bin/env bash
  cd <checkout>
  printf '$ shell line before launch\n'; for i in 1 2 3 4 5; do echo "shell-history-$i"; done
  export OPENMARKET_LLM_PROVIDER=openai-compatible OPENMARKET_LLM_BASE_URL=http://127.0.0.1:<fake-port>/v1 OPENMARKET_LLM_MODEL=fake
  OM_LANE_PORT=<lane-port> control-om om -- chat "$@"
  echo "EXITED-$?"; sleep 3600
  ```

- **What's new card (fresh lane).** It needs a home with `chat.workspace` unset
  and no dismissals. Run `./launch.sh` with no flag and wait about 15 s. The
  workspace opens (`display -p '#{mouse_any_flag} #{alternate_on}'` reads `1 1`)
  with a `╭─ What's new · 1 of N ── ‹ › ✕ ╮` box (N was 23 on 2026-11-20; a source build shows released entries only since #2596) at the foot of the transcript pane:
  `Workspace is now the default` and `[ Turn it off ]   ctrl+x for commands`.
  `C-x` opens a menu with `b hide sidebar`, `p panels`, `a agents`
  (see [agents-cli-and-tui.md](agents-cli-and-tui.md)),
  `w What's new: turn it off`, `x What's new: close` (`close this one` before #2958), `. What's new: next`
  and `, What's new: previous`. `.` pages to the next entry (`Agents show what they work on`), and the `w` row then
  reads `turn it on` (it follows the entry on screen). On the first entry press
  `C-x` then `w`: the chat reopens plain (`0 0`), with no card, and
  `control-om om -- config get chat.workspace` reads `chat.workspace = off` /
  `source: config (stored as tui.workspace)`. The workspace checks below then need
  `./launch.sh --workspace` (or `config set chat.workspace on`).
- **Start.** `tmux -L ws -f /dev/null new-session -d -s ws -x 140 -y 36 "./launch.sh"`
  (add `--workspace` once the setting is `off`),
  wait about 15 s. Capture with `tmux -L ws -f /dev/null capture-pane -t ws -p`
  (add `-e` for colour, `-S -` for history).
  - Frame (before #2457; since it the top rows are the page tab bar, rows 1 to 3 until #2523 and rows 1 to 4 since, and the rows below shift by that much, see **Page tabs**): there was no top bar. Row 1 is transcript text with `│` at column
    104. The sidebar's row 1 is a dotted `┄┄┄` rule, row 2 reads `▾ WATCHES`
    with `1 fired · 1 paused` on the right, and row 3 is another rule. Under
    the watch rows, a rule, `▾ FIRES` and a rule, then the seeded fire.
    Folded (click the header), a panel is its top rule and `▸` header. The sidebar's last row (just above the `┴` rule)
    is a muted `ctrl+x for commands`.
  - Rows: `● ws-fired <age>`, `◌ ws-paused paused`.
  - The footer's last line has no `N watches` count but keeps the `⚠` badge.
  - The transcript opens with a `🗞 While you were away` banner naming the
    seeded fire, and the footer may carry `🗞 N new`. Both come from the
    seed push and are expected.
  - Launched within a minute of the seed push, `ws-fired` reads `now`.
- **Mouse.** Send SGR bytes as hex, with the escape written as bash ANSI-C
  quoting (`$'\e…'`); a literal `\e` inside plain quotes sends a backslash:

  ```bash
  raw() { tmux -L ws -f /dev/null send-keys -t ws -H $(printf '%s' "$1" | xxd -p -c1 | tr '\n' ' '); }
  raw $'\e[<64;40;15M'                        # one wheel-up over the transcript
  raw $'\e[<0;115;4M'; raw $'\e[<0;115;4m'    # click (press, release) on sidebar row 4
  ```

  - Wheel up: `\e[<64;<col>;<row>M`. Use column 40 for the transcript and 115
    to 120 for the sidebar.
  - Click: `\e[<0;<col>;<row>M`, then `\e[<0;<col>;<row>m`.
- **Follow and go-to-recent.** Type a message and press Enter. While it
  streams, send 8 wheel-ups at column 40 and capture twice, 2 s apart. The
  last `reply N line M` is the same in both, and `Go to recent messages` shows.
  Re-read the pill's row (`grep -n 'Go to recent'`), then click it. The pill is
  gone, and the newest line is on screen.
- **Live row.** First wait until `ws-fired` reads `1 min` (about 70 s after
  the seed push); otherwise the seed's own `now` hides the new one. Open
  `curl -sN --max-time 20 http://127.0.0.1:<lane-port>/events/v1 > events-<n>.sse &`
  (a fresh file per push; it exits after 20 s), push to `ws-fired` again, and
  capture at 1 s intervals. The row reads `now` within about 2 s, and the
  file carries `watch_fired`. Wait 70 s more: the row reads `1 min` with no
  further event.
- **Card.** Click the `● ws-fired` row at column 115, row 4 at 140x36
  (re-read it with `grep -n '● ws-fired'` if the layout differs). A bordered card shows
  the id once, `State fired just now`, `Source inbound · ws-fired`,
  `Value filing · new story`, `Chain no steps`, and `Recent fires` with
  `HH:MM filing · new story` rows. The row is inverse: `grep -cF $'\e[7m'` on the `-e` capture is at least 1.
  The card's top border (`╭` between columns 40 and 104) is on row 4, level
  with the clicked row. Press Escape: the card closes. The flip near the
  bottom needs more rows than the lane seeds; `tui-workspace-mode.test.ts`
  pins it at 140x28.
- **Card scroll and Enter (#2207; Enter replaced `o` in #2328).** Seed a
  second accept_all watch with 20 pushes (`event push … --text "<run> Story NN …"`
  from a script file; the worktree guard refuses a computed loop inline).
  Click its row: the card fills the body, shows a `┃` thumb in its right
  border and the pinned foot `esc close · enter open · r read more · [om watch show <slug>…`.
  - Scroll: `raw $'\e[<65;70;15M'` five times scrolls the body to its end
    (the 20th fire shows, the thumb sits low, the foot stays). Compare
    columns 1-49 of the captures before and after: identical.
  - Containment needs a scrollable transcript first: send one fake-model
    turn, reopen the card, wheel up (`64`) over it twelve times (columns
    1-49 unchanged), then the control at column 20, which moves the
    transcript (`reply 1 line 37` becomes `line 35`).
  - Enter on an empty composer opens the watch page (`👀 <slug>`, Latest beside Settings).
    From a FIRES card it opens the watch that fired.
  - Type `n` then Enter with the card open: the draft sends and the card
    stays. `o` types like any letter.
  - One Esc from the page Enter opened lands on the chat (since `fab6211db`;
    before it, on the `/watches` list). A typed `/watches <slug>` still
    steps back to the list on Esc, so after one, check where Esc landed
    before the next click, or the click lands in the list. Evidence:
    `http://127.0.0.1:8098/vom-sbcard/r2/`.
- **Click to close.** Reopen the card. Click a line inside it
  (`grep -n 'Recent fires'` for its row; the card sits over the chat): it
  stays open. Drag across the chat, which a click never reports:
  `raw $'\e[<0;5;3M'; raw $'\e[<32;12;3M'; raw $'\e[<0;12;3m'`; it stays open.
  Click the chat at column 5, row 2 (press, release): the card closes.
- **Layout from the shell.** Run
  `control-om om -- sidebar set watches --watches-show fired --format text`.
  It prints `Module 1: watches (show fired)` and an `Available: …` line.
  Within 30 s the running chat shows only `ws-fired`.
  `control-om om -- sidebar --format json` names `"show":"fired"`.
  `control-om om -- sidebar reset --format text` prints
  `Module 1: watches (show all)` and `Module 2: fires`, and restores both.
- **Two modules.** Run `control-om om -- sidebar set watches paper` and
  restart the chat. WATCHES sits above `PAPER  2 accounts`, with the rows
  `○ lane-paper-a $5,000.00`. Send 10 wheel-ups at the PAPER row: the
  transcript columns (1-103) and WATCHES are unchanged. The control is the
  same wheel at column 40, which moves the transcript and shows the pill.
- **Fires.** On by default (the lane home stores no layout). Under WATCHES,
  `▾ FIRES  N today` lists the seeded fires newest first,
  two lines each: the title and its age, then the watch's name. Click the
  first line of a fire for its card (Watch, When, Source, Kind, and the
  summary when there is one); Escape closes it.
- **Collapse.** Click the `▾ WATCHES` row (`grep -n '▾ WATCHES'`). It turns
  into `▸ WATCHES`, its rows go, and the panel below takes the space.
  `control-om om -- sidebar --format text` prints `watches (show all,
  collapsed true)`. Click it again to open it.
- **Menu.** `tmux … send-keys -t ws C-x`: a centered box titled
  `ctrl+x commands` with `esc close` on its title row, the row
  `b          hide sidebar` (inverse, selected) and `↑↓ move · enter run`.
  Escape closes it with nothing run. A click outside it closes it too.
- **Panels.** `C-x` then `p`: a box titled `panels · 2 of 3 on` (fresh lane: WATCHES and FIRES on). The selected row is inverse; locate it with `grep -oE $'\e\\[[0-9;]*7m ?[●○] [A-Z]+'` on the `-e` capture (tmux writes it as `\e[0;7m`) rather than counting Down presses. Enter on `○ PAPER`: the title reads `3 of 3 on`, the remaining `○` rows carry SGR 2, the foot reads `enter toggle · turn one off to add`, and `control-om om -- sidebar --format text` lists three modules. Enter on a dim row changes nothing. Turn panels off down to one: the foot reads `enter toggle · one panel stays on`. Escape closes the box.
- **Toggle.** `C-x` then `b`: no `│`, no `WATCHES`, and the rule above the
  composer ends in `── ctrl+x for commands ─`. The footer's last line has
  its `N watches` count back. `C-x` again shows `show sidebar`; click that
  row (`grep -n 'show sidebar'` for its row and column) and the sidebar
  returns. `C-x` then `q` closes the menu and puts `q` in the composer.
- **Narrow.** `tmux … resize-window -t ws -x 100 -y 36`: no `│` divider, no
  `┴`, and no `ctrl+x for commands` hint; ctrl+x goes to the composer there.
  Resize back to 140 and they return.
- **Exit.** Press `C-c` twice. In `capture-pane -p -S -`, history holds the
  `shell-history-*` lines and the whole transcript (`reply N line 80`). It
  holds no `Go to recent`, `┴`, `ctrl+x for commands` or `om running` rows.
- **Mode flags.** `tmux … display -p -t ws '#{mouse_any_flag} #{alternate_on}'`
  reads `1 1` in workspace mode, card or not. `./launch.sh --no-workspace` (or
  the setting `off`) reads `0 0` with no card up; a plain-chat card turns mouse
  reporting on (`1 0`).
- **Cleanup.** Press `C-c` twice in the chat, run
  `tmux -L ws -f /dev/null kill-server`, `kill $(cat server.pid)`, then
  `OM_LANE_PORT=<lane-port> control-om down`. Confirm both ports have stopped
  listening.
- **Fire card click (`fire-card-click`).** Seed `watch create ws-fired --inbound --format json` and
  `watch edit ws-fired --classifier-mode accept_all --format json` through the wrapper, then push with
  `event push ws-fired --text "<run-unique>" --title "<headline>" --summary "<one line>" --kind filing --format json`;
  the card lands in the transcript within 5 s (`capture-pane -p`, grep the headline for its row). Click it with
  `raw $'\e[<0;COL;ROWM'; raw $'\e[<0;COL;ROWm'` (1-based) and expect a `╭─╮` box whose foot reads
  `esc close · enter open · [om watch history ws-fired]` (plus `l link` when the fire has a URL and `r read more`), its top border on the clicked row and its right border at the
  divider. A push with no `--title` draws `filing · new story` as the fire's words, so title the pushes you need to
  tell apart. Two pushes a few seconds apart fold into `N updates since HH:MM` with one story row each (a `wake` or
  hint band between them starts a new card instead); click a story row for that fire, the title row for the newest.
  Enter opens the watch page (esc returns). ctrl+x then `b` hides the sidebar; the same click then puts the box at
  column 138 of 140. `capture-pane -e` keeps the colours for a PNG render.
  A fire whose watch was removed opens a card reading the headline, a blank
  row and `no longer stored`, with the foot `esc close · enter open` and no
  command (driven 2026-10-31). The card's right border sits two columns left
  of the divider, and its bottom border lands ON the clicked row when the card
  would otherwise run past the pane's bottom.

### Local slash commands and ctrl+r (added 2026-11-10)

Use the fake-model rig above in plain chat (`./launch.sh --no-workspace`,
`FAKE_LINES=3 FAKE_DELAY_MS=50`). The What's new card sits at the foot, so
close it (ctrl+x then `x`) or read the replies with `capture-pane -p -S -80`.
Send each line with `send-keys -l "<text>"` then `Enter`. With a seeded watch
`vom-amend`, driven 2026-11-10 on guest lane 18161:

| Typed | Reply |
|---|---|
| `/hints` | `hints: simple — /hints help for usage` |
| `/hints verbose` | `hints: verbose` |
| `/hints bogus` | `Unknown option "bogus" — /hints help for usage` |
| `/jobs` | `No background jobs yet. A tool call that runs past the yield window becomes one.` |
| `/jobs cancel` | `Usage: /jobs cancel <id>` |
| `/effort bogus` | `bogus is not an effort level. Use one of low, medium, high, xhigh, max, or auto.` |
| `/effort` | `fake has no effort setting.` (the fake model has no reasoning levels) |
| `/mute vom-amend` | `muted vom-amend · no pings, no card in chat; fires keep landing in /news · unmute vom-amend turns it back on` |
| `/mute vom-amend` again | `vom-amend was already muted` |
| `/unmute vom-amend` | `unmuted vom-amend · pings and the chat card resume` |
| `/unmute vom-amend` again | `vom-amend was not muted` |
| `/rename Maint probe` | `Renamed this conversation to "Maint probe".` (also before the first turn) |
| `/catchup` | `Catch-up · 1 event, 1 story · since you left`, then a fake-model turn |

ctrl+r opens `history · type to filter · ↑/↓ move · enter picks · esc back`
with `/ type to search`, listing the session's prompts newest first. Typing
`mute` left `/unmute vom-amend` and `/mute vom-amend`; `zzzq` more read `no
matches`. After Esc, ctrl+r, `rename` and Enter, the composer read `❯ /rename
Maint probe`. Not driven: `/hints help`, `/jobs show`, `/effort <level>` on a
reasoning model, `/mute … for 8h`, `/brief`, and ↑/↓ or a second ctrl+r in the
panel.

### Page tabs (#2457, merged 2026-11-11 as `4d3ab10d93`)

*Re-driven 2026-11-12 on main `82094c3a83` (see the header): the bar, `]` around the ring and ctrl+x `1`. First driven 2026-11-11 on the branch before its rebase and merge, over `21c4c32b3d`: bare lane on 18183 with a fake model on 18184, workspace at 170x45 and plain chat at 100x40. Evidence: `http://127.0.0.1:8098/om-tui-topbar-tabs/r1/`. The workspace's rows 1 to 3 are now the bar, so every workspace row number recorded elsewhere in this file before this date is 3 too small until its section is re-driven.*

- **The bar.** Workspace rows 1 to 4 are a raised slab since #2523 (rows 1 to 3 before it): rows 1 and 3 are filler, row 2 reads `chat agents watches news follows packages wallet notis usage` with the key hint `ctrl+x  [  prev  ]  next` at the right (`[  prev    ]  next` before #2549; the `ctrl+x` is muted and has no keycap), and row 4 is a `▀` shadow edge (`─` when the theme has no depth). On a narrow terminal the hint goes before any tab, and cut tabs read `‹` and `›`. A mouse move over a tab (SGR `\e[<35;<col>;2M`) lifts it to a ghost pill, `48;2;66;70;77` on the band's `48;2;53;57;64` (driven 2026-11-17); the open tab keeps its ink pill. The lit tab carries background `48;2;227;233;239` in a `capture-pane -e` read of row 2; grep that to name the active tab. Plain chat has no bar on the chat or over `/agents`; every frame page shows it.
- **Hop keys.** Since #2549 a hop is ctrl+x then `]` or `[`; a bare bracket is typed (in the chat it lands in the composer as `❯ ]`, driven 2026-11-18). Since #2903 the hop stays on after the first bracket (live 2026-12-09): more brackets hop with no ctrl+x, and the hint reads `PAGES   [  prev  ]  next` until esc, ctrl+x or another key ends it. The hops walk the ring and wrap: `/watches` then ctrl+x `]` seven times lights news, follows, packages, wallet, notis, usage, then lands on the chat. Since #2523 a page's facts (its count, `as of`, the wallet's cluster) are no longer in the bar, and a watch page names its folder and watch on the row under it (source only); the page name is not repeated.
- **Click.** Click a label on row 2 (`click <col> 2`). Find the column from the text capture of row 2; the last label has no trailing space once tmux trims the row, so search for ` usage`, not ` usage `.
- **ctrl+x.** The menu lists `1 agents` to `8 usage` after the sidebar and What's new rows, in plain chat too, and since #2549 `[ previous page` and `] next page`. There is no `a agents` row. With the sidebar showing, it also lists `s sort watches by <next order>` (#2534).
- **Plain hop stays on the alternate screen.** Sample `display -p '#{alternate_on}'` every 50 ms across a ctrl+x `]` (recorded before #2549 with a bare `]`): every sample reads `1`. After Esc it reads `0` with one `❯` prompt in `capture-pane -p -S -`.
- **Agents.** `ctrl+x` `1` opens today's bottom-anchored panel with `agents` lit; its hint row ends `ctrl+x [ ] page  esc` since #2549 (driven 2026-11-18: `enter open  p pause  s shadow  m draw  t tune  / filter  tab runs  ctrl+x [ ] page  esc`; it read `[ ] page  esc` before). ctrl+x `]` opens watches (driven 2026-11-18), a click on another tab closes the panel and opens that page, and ctrl+x `[` from an agent's own page lands on the chat.
- **Text fields keep the brackets.** `/watches`, `/`, `]`: the footer reads `search: ]` and `watches` stays lit (recorded before #2549); ctrl+x `]` from the field hops (source only).
- **Sticky hop (#2903, driven 2026-12-09).** From the chat: ctrl+x, `]` (agents lit, `PAGES` in the bar), `]` (watches), `]` (news), `[` twice (agents), `[` (the chat, `PAGES` still lit). Type `h`: the chip goes back to `ctrl+x` and the composer reads `❯ h`; a `[` after it is text. Start again and press esc, or ctrl+x, on a page: the chip goes back and the page stays. Name the lit tab from `capture-pane -e` as above; the plain capture shows only the chip.
- **Close the box (#2958, driven 2026-12-09).** On a fresh home: ctrl+x (the row reads `x What's new: close`), `x`. The box is gone, and `sqlite3 -readonly <home>/om.sqlite "select key, json_array_length(value) from settings where key like 'tui.%dismissed'"` reads `tui.whats_new.dismissed|51` (the count is the box's `of N`). `/nudges` brings it back at `1 of N` and deletes the row.
- **A page search keeps `!` (#2902, driven 2026-12-09, no ask open).** `/watches`, `/`, `!`: the footer reads `search: !▏  enter keeps · esc clears` and the page stays; tab then `w` reads `search: !w`.
- **Sidebar watch order (#2534).** The WATCHES header's right side names the order, `status` (the default), `newest` or `last fired`, where it read `N fired · M paused` before. ctrl+x `s` or a click on the order name steps it and stores it with the layout; under `newest` each row shows the watch's age and under `last fired` the last fire's age or `never` (ages from 2 days read `3 d`). The row exists only when the sidebar fits and is shown. CLI: `om sidebar set <modules...> --watches-sort status|new|fired`; without `watches` in the list it exits 2 `sidebar_flag_unused` (`--watches-sort needs the watches module in the list.`, hint `Add watches to the modules, or drop --watches-sort.`), and a bad value exits 2 `invalid_options` (`modules.0.sort: Invalid option: expected one of "status"|"new"|"fired"`). Driven 2026-11-18.
- **Footer watch count (#2535).** The footer's `N watches` stays when the sidebar shows WATCHES, at every width (`2 watches`, driven 2026-11-18).
- **Watch form.** `/watches` then `n` in the workspace draws the form under the bar; the bar there takes no click.
- **Capture.** Use `capture-pane -p -e -N` for a PNG render. Without `-N` tmux trims trailing cells and the band's filler rows lose their tint.

## Gotchas

- To prove a successful `/compact`, the stand-in model must answer the request that opens `Input shape: rung` with all five headings: `## Goals`, `## Decisions`, `## User facts`, `## Open threads`, `## Values and identifiers`. A missing heading is `Couldn't compact`.
- The `History:` row shows on one launch only. The next finished turn saves the chat without the unreadable rows (see [agent-panel.md](agent-panel.md) Gotchas), so capture it before sending anything.
- **The browser card can open with chat and catch the first Enter.** With watches blocked by a site and om's browser off, `om chat` opens on a `Turn on om's browser?` card (`BLOCKED  2 watches can't read <host>`, `DOWNLOADS  up to 314 MB once`) with `y yes` selected. On 2026-11-24 a typed `/setup` plus Enter answered it: `✓ approved computer_turn_on`, and the lane home grew by 205 MB (`accounts/guest/computer`). Capture the pane before the first key, answer `n` or `esc`, and `om computer off` if it was approved.

- Evidence JSON left under the worktree's `artifacts/` fails `bun run lint` (biome reads the tree and ignores
  `.git/info/exclude`; five `Formatter would have printed` errors on 2026-10-30). Copy the revision out and
  delete it from the tree before running the gates, or run them before capturing.
- **The panel picker re-sorts after every toggle.** Lit panels move to the
  top and the cursor stays on its row number, so a blind `Down … Enter`
  sequence toggles the wrong panel. On 2026-10-30, turning FIRES off from row
  3 relisted WATCHES, CALENDAR, PAPER, POSITIONS, FIRES, USAGE. Read the
  reverse-video row (`capture-pane -e`, `\e[0;7m`) before each Enter. To show
  a fixed set without the picker, use `om sidebar set <module…>` and
  `om sidebar reset` afterwards.

- Every CLI call in a seed step runs its own `om` from source. On a host near load average 150, each one took 1 to 3 minutes, and `/healthz` took 2 to 3 s to answer. Past its 1.2 s probe budget the chat reads the daemon as down: the footer said `om not running ✗` and the sidebar chip said `broken` while the dashboard and `watch show` read `working`. Check `uptime` before treating either as a product fault. Driven 2026-10-30.
- On a busy host the card can draw its border and foot a few seconds before its body. Capture again before reading the rows. Driven 2026-10-30.
- A row that opens no card, such as POSITIONS' `○ no venue paired`, CALENDAR's `nothing scheduled` or USAGE's `no model calls in 24 h`, has no foot. Only rows that open a card show one, and a card with neither a page nor a command reads just `esc close` (source, `sidebar/contract.ts:98-98`).
- The footer drops its `N watches` count in favour of attention chips while
  any watch is broken or needs you (`⚠ 1 broken · 2 need you · /watches`).
  The chips read the same with the sidebar shown or hidden. So on a lane with
  a `broken` `ws-armed` (see below), hiding the sidebar cannot prove the count
  returns. Driven 2026-10-29.
- The footer may also carry `data limit hit N ago · om usage` after a guest
  market read was refused by the plan within the hour. It is a recorded
  refusal, not a live limit (`om usage` showed 600 of 600 remaining).
- Closing the box writes every release entry's id to `tui.whats_new.dismissed`
  (and a check's id to `tui.nudges.dismissed`, at most 200, source). Both are raw
  settings rows: `om config get` refuses them, so read them from the home's
  `om.sqlite` (`settings` table). `/nudges` clears both and brings the box back,
  so a fresh lane home is no longer needed.
- After a sticky hop ends on the agents panel (esc or ctrl+x), the panel's footer
  keeps the armed words `[ ] page  esc done`, although the tab bar is back to
  `ctrl+x` and a bare `]` no longer hops (driven 2026-12-09). The watches page
  footer does go back to `[ctrl+x] [ ] page`. Read the bar's chip, not the
  panel footer, to know whether the hop is on.

- The footer reads `no LLM connected · /setup` with the fake model. The model
  comes only from environment variables, which the footer's stored-config
  read never sees. This is expected.
- The same split makes `ws-armed` differ between surfaces. The daemon has no
  model, so it marks `ws-armed` `broken`, and the footer says so. The chat
  process sees the environment model, so the sidebar lists `○ ws-armed`.
  This is a rig artifact. With a stored credential, both read the same home.
- Below 110 columns the footer's own width fitting drops the watch count in
  both modes, so a narrow workspace cannot prove the count comes back.
  `tui-workspace-mode.test.ts` pins that instead.
- Layout changes from another process land on the chat's 30 s clock tick. A
  `sidebar_layout` tool result in the same chat redraws at once.
- The pill's row moves when the chrome changes height (a queued message
  draining), so re-read its row right before clicking.
- Driving a copy of a real home instead of a lane: point `OM_HOME` at a root
  that holds `active` and `accounts/<name>/`, never at the account folder.
  Given an account folder, om moves it into `accounts/` and plain chat opens
  the setup walk. Copy `om.sqlite` with `sqlite3 -cmd ".timeout 15000" … ".backup …"`
  and check that the copy has a `settings` table. The live daemon holds the
  lock, and a failed backup leaves an empty file that reads as a fresh install.
- The first capture after a push can predate the fire by about 1 s, because
  the daemon commits the event about a second after `event push` returns.
- `curl` on the stream must open before the push; it is live, not a backlog.
