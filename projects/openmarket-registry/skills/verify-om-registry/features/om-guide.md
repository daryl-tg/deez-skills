# The om guide

A visitor reads the om guide at `/guide`: an index with a hero, a cookbook of recipes ("What do you
want om to do?"), a "Connect om to your AI" block of copy buttons, the chapters and a glossary; one
page per chapter with its video, its sections, its recipes and a pager to the next chapter; and a
cookbook at `/guide/cookbook` with one page per recipe: steps to copy, screenshots of the result and
links to real watches built the same way; a list of every feature at `/guide/watch-features`;
and the releases at `/guide/whats-new`, with the launch write-up "From watching to doing" under it
at `/guide/whats-new/from-watching-to-doing`. The guide exists only where `OM_REGISTRY_GUIDE` is on;
elsewhere every `/guide` path answers 404 and the header has no Guide link.

Re-driven 2026-12-28 on openmarket-registry `0547318a` (three commits since `579e9af6`; fresh
detached worktree, Bun 1.3.14; HTTP only, because Aside reported a newer CLI; lanes 18104 and 18172
with the guide, 18118 without): the 2026-12-27 scope again. It corrected what a browser reads at a
guide address that does not exist, now a page and no longer JSON.
Re-driven 2026-12-23 on openmarket-registry `3c5d19fc` (the same guide as `f06ed00d`; fresh detached
worktree, Bun 1.3.14; lane 18172; because Aside's daemon listened but answered nothing, the browser
steps ran on `agent-browser`): the index's "New" link to the releases, "Read the post" to the moved
write-up (three videos, "What's new" current), `for-your-agent` with its feature list at 1280 and
390 px, chapter 2's `#events-on-the-chart`, 25 feature entries and 52 release entries over 20 dates.
No sideways scroll.
Driven 2026-12-22 on the tree merged as openmarket-registry `f06ed00d` (lane 18120, headless
Chromium through `playwright-core`, because Aside reported a newer CLI): `guide-features` and
`guide-releases` at 1440 and 390px dark and 1280px light; Copy put the command on a stubbed
clipboard, no sideways scroll, and "On this page" marked the date in view.
Driven 2026-12-22 on the tree merged as openmarket-registry `1b82e0f9` (Bun 1.3.14, lane 18120, HTTP
only, because Aside reported a newer CLI, 2.26.1220.1820 over the installed 2.26.1215.1717): the
index, `guide-features`, `guide-releases`, the moved write-up, `for-your-agent` and chapter 2, all
200, and every link on them but one landed (`/indicators` needs the community flag, off on that
lane).
Re-driven 2026-12-17 on openmarket-registry `25a32e59` (the same product tree as 2026-12-16; fresh
detached worktree, Bun 1.3.14; HTTP only, because Aside still reported a newer CLI,
2.26.1215.1717 over the installed 1.26.1126.1735; lane 18172 with the 2026-12-12 scope again):
proved for the first time, a suffix range and an `If-Range` on the media route.
Re-driven 2026-12-12 on openmarket-registry `4da4467b` (one CI-only commit since `fc9fa4bf`; `src/`
unchanged; fresh detached worktree, Bun 1.3.14; HTTP only, with Bun `fetch` scripts, because Aside
still reported a newer CLI, 2.26.1210.2014 over the installed 1.26.1126.1735; lane 18160 with the
guide on): `/guide`, `/guide/cookbook`, `/guide/for-your-agent`, `/guide/reference` and the header's
Guide link.
Re-driven 2026-12-11 on openmarket-registry `fc9fa4bf` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts, because Aside still reported a newer CLI; lane 18160 with
`OM_REGISTRY_GUIDE=1`): `/guide`, `/guide/cookbook`, `/guide/for-your-agent`, `/guide/reference` and
the header link on `/`.
Re-driven 2026-12-10 on openmarket-registry `f87db906` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts; no browser, since Aside still reported a newer CLI). Lane 18160:
`/guide`, `/guide/01-what-om-is`, `/guide/whats-new`, `/guide/cookbook`,
`/guide/cookbook/ships-through-hormuz`, and, fetched for the first time since 2026-12-08,
`/guide/for-your-agent` and `/guide/reference` (all 200); a media range (206). No copy control or
playback.
Re-driven 2026-12-09 on openmarket-registry `caeca839` (fresh detached worktree, Bun 1.3.14; HTTP
only, with Bun `fetch` scripts and no browser, because Aside reported a newer CLI and the update is
the operator's call; lane 18160): the header link, the CSP, the hero's links, the connect rows'
markup, the six numbered chapters, the write-up with its three videos, the cookbook and its 16
recipes (all 200), three 404s, every media URL the pages name, the font, the 206 and 416 ranges, the
six metric families and "Keep going" linking a seeded watch. Not driven: `for-your-agent` and
`reference`, the copy controls, playback and anything rendered.
Re-driven 2026-12-08 on openmarket-registry `3859a2f2` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lane 18160): the header link, the connect rows (Claude, ChatGPT and Grok as "Copy
prompt" buttons with `data-copy-value` and no address; Claude Code, Codex and Cursor as "Copy"
beside a code block), "Copy the prompt for Claude" turning to "Copied" (`is-done`), seven visible
copy buttons on the index, the cookbook's 16 recipes and a recipe page, `/guide/whats-new` ("From
watching to doing"), the light theme, the CSP (`font-src 'self'` and a closing `media-src 'self'`)
and `/guide/media/fonts/inter-latin.woff2`. Not re-driven: the chapter pages' video and pager and
the media ranges.
Re-driven 2026-12-07 on openmarket-registry `52176278` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lane 18130): the header link, the hero, "Copied" on "Copy the prompt", "Copy for
Codex" and the agent link, the write-up (3 videos, "What's new" current), the cookbook (both fonts
loaded, the sidebar's 120px bottom padding), a recipe's copy button, the "Keep going" link, a
chapter's navigations and video playback, the pager, the light theme, 10 chapter links, the cookbook
and 16 recipes (200), three 404s, 67 media files with the font (200 each), ranges 206 and 416, the
CSP and the metric families.
Re-driven 2026-12-06 on openmarket-registry `5c7fcfd1` (fresh detached worktree, Bun 1.3.14, curl
and Aside's REPL; lane 18130 with `OM_REGISTRY_GUIDE=1`): the header link, the hero ("Start with
chapter 1 · 1:28", "Discover the cookbook", "+3Copy the guide for your agent" and "New From watching
to doing"), the copy buttons "Copy the prompt" and "Copy for Codex" reading "Copied" (`is-done`),
the agent link's "+3Copied, paste it to your agent", `/guide/whats-new`, `/guide/cookbook` with both
fonts loaded and the sidebar's 120px bottom space, a recipe's "Copy the prompt", "Copy for Claude
Code", the "Keep going" link to `@dboon333/weather-kit`, chapter 1's video playing (`readyState` 4),
the pager, the light theme, the 10 pages and 16 recipes (200), the three 404s, the CSP, 66 media
files and a font, the 206 and 416 ranges and the six request-metric families. The rest of the scope
below was last driven on the date it names.
Last verified 2026-12-03 on openmarket-registry `83624184` (fresh detached worktree, Bun 1.3.14,
lane 18150 with `OM_REGISTRY_GUIDE=1`, and lane 18152 without it). Scope: the off state, the header
link, the hero with "Discover the cookbook" and the agent stack, all eight page slugs, the cookbook
and all 16 recipe slugs, the 404s, the CSP, all 66 `/guide/media` files plus a font, the featured
recipe, a "Keep going" link to a seeded `@dboon333/weather-kit`, chapter 1 with its video playing,
the pager to chapter 2, the light theme, the media route's ranged and unsatisfiable answers, the
request metrics, and the sidebar's last link scrolled above the fold at 1280 by 800 on
`/guide/cookbook` and `/guide/reference`. Limitations: no copy control showed "Copied" this pass:
the harness browser refused the clipboard write itself (`NotAllowedError: Write permission denied`),
and the page shows the feedback only after a write succeeds, so `guide-copy` rests on the 2026-12-02
pass on `afb1b7c4`. The "+3" circle's hover title was read from the DOM, not seen as a tooltip.
Driven 2026-12-04 on branch `daryl/guide-copy-prompt` `88b7ea37` (merged 2026-12-07 as !341, `6c3c4d9a` on main; lane 18120,
base lane 18122 on `13fdcdf5`, Aside REPL, Bun 1.4.3). Scope: the connect rows on `/guide` and on
the connect recipe, the "Copy prompt" buttons, "Copy for Codex" and "Copy for Claude Code", each
proved by the button's "Copied" and by `pbpaste` on the same machine.

## Sub-features

- `guide-off`: without the flag, every `/guide` path answers 404: a browser reads the HTML page
  "Page not found", and a caller that does not ask for HTML the JSON body
  `{"error":{"code":"not_found",…}}`. The home page holds no `/guide` link.
- `guide-link`: with the flag, the header gains the link "Guide". With the community off it sits
  in the header's actions after the "Search packages" box (the page's own "Search packages" form
  follows in snapshot order; re-read 2026-12-15 on `7ddf6303`). With the community on there is no
  header searchbox since `cd9229c0`, and from source "Guide" is the last link of the "Registry"
  navigation, after Indicators (`communityHeader` in `src/pages.ts`). The boot log prints
  `registry: the om guide ENABLED (OM_REGISTRY_GUIDE=1)`.
- `guide-index`: `/guide` answers 200 HTML with `cache-control: no-store`, and its CSP ends
  `media-src 'self'`, after the `font-src 'self'` every page carries (the guide's Inter and
  JetBrains Mono load from `/guide/media/fonts/`; the rest of the site loads its own Inter from
  `/static/woff2-<hash>.woff2`). Above the label and the h1 sits the link "New What's new in
  om <newest synced version>" (`a.guide-new`, to `/guide/whats-new`; 0.512.0 on 2026-12-22). It shows h1
  "Watches that keep going when you don't.", then three hero links (`.guide-action`) in order: "Start with chapter 1 · 1:28" (to `/guide/01-what-om-is`), "Discover the
  cookbook" (to `/guide/cookbook`, with the om mascot in a chef's hat,
  `/guide/media/icons/om-chef.svg`, as a decorative image) and the agent link (to
  `/guide/for-your-agent`). The agent link leads with four overlapping circles: the Claude, OpenAI
  and Grok Bot marks, and a "+3" circle (`aria-hidden`, title "Also Claude Code, Codex and
  Cursor"). The marks' names join the link's accessible name, which reads "Claude OpenAI Grok Bot
  Copy the guide for your agent". Then the list "What om does, step by step", then h2 "What do you
  want om to do?" ("Pick a recipe. Each one has the steps to copy and
  the real result it gave.") with h3 groups FEATURED BUILDS, WATCH THINGS, YOUR OWN NUMBERS, LET AI
  ACT, TRADE ON PAPER, WORK WITH YOUR AI and SHARE, each recipe a link named by its title and setup
  time ("Bet on who holds the top AI model 5 min"), and the link "Every recipe, with its result";
  then h2 "Connect om to your AI" with the button "Copy the prompt" and "Copy for Claude", "Copy
  for ChatGPT", "Copy for Grok", "Copy for Claude Code", "Copy for Codex", "Copy for Cursor" (from
  !341 the first three are "Copy the prompt for Claude", "Copy the prompt for
  ChatGPT" and "Copy the prompt for Grok", shown as "Copy prompt" with no address beside them), h2
  "Chapters" (h3 "What om is", "Bring your own data", "Watches and AI steps", "om, Claude and your
  agents", "Share it", "Grok's computer"), h2 "Glossary" and h2 "How to use this guide". Most
  links in "What om does, step by step" now open a recipe (`/guide/cookbook/<slug>`); a few open a
  chapter section, and "Events and dates on a chart" and "Everything a watch can do" open
  `/guide/watch-features`.
- `guide-sidebar`: the sidebar (`.guide-sidebar`, sticky, at most the screen's height, scrolling
  on its own) ends with 120 px of space, so scrolled to its end its last link sits above the fold:
  at 1280 by 800 the last link's bottom is 747 px with the page at the top and 680 px scrolled
  600 px down (`src/guide/style.ts`).
- `guide-chapter`: the chapters `/guide/01-what-om-is`, `02-bring-your-own-data`,
  `03-watches-and-ai-steps`, `04-om-and-ai`, `05-share-it` and `06-groks-computer`, plus
  `/guide/reference` and `/guide/for-your-agent`, answer 200; `/guide/nope` and `/guide/a/b` answer
  404 (a page to a browser, JSON to plain `curl`). A chapter page has h1 with its title, h2 sections
  ("How it works", "What you'll see in the video", "Do it yourself", "Commands" in chapter 1, then
  "Recipes from this chapter"), and the navigations "Guide chapters", "On this page" and "More of
  the guide". Chapters 1 to 6 carry a `<video controls>` with a poster; `reference` and
  `for-your-agent` carry none.
- `guide-features`: `/guide/watch-features`, h1 "What watches can do", one `li.guide-entry` per
  entry of `GUIDE_FEATURES` under h2 "Bring data in", "On the chart", "Act on it", "Hear about it"
  and "Share it". `#chart-events` shows `om watch events <watch> on`, "Updated <date>" linking to
  its release, an example watch and chapter 2.
  Both this page and `guide-releases` draw each group as `section.guide-dated`, which carries the
  `id`; its `h2` sits in a sticky left column (`.guide-dated-rail`), and above the entries at 760px
  and below.
- `guide-releases`: `/guide/whats-new`, h1 "What's new", one h2 per date, newest first, labelled
  with the om versions and "Registry" (4 December 2026, which holds only the write-up, has no
  label). Each entry is an `li.guide-entry` with the release id as its `id`; the write-up is the
  entry `from-watching-to-doing` on 4 December 2026. The data is `src/guide/releases.json`, written
  by `bun run releases:sync`.
- `guide-post`: `/guide/whats-new/from-watching-to-doing` answers 200 where the guide is on (it is not a chapter slug:
  `guidePageOf` does not know it; `GUIDE_POST` and `renderGuidePostPage` in `src/guide/`). It
  shows "What's new · 4 December 2026", h1 "From watching to doing", a video, then h2 "Bring in any
  data", "AI that makes the call", "A record you can check", "Your AI drives om", "Share and
  install", "All of it in one watch" and "Get started" (three `<video>` in all, plus screenshots),
  the navigations "On this page" and "Guide chapters", and no pager. The sidebar lists "What's new"
  right after "om, the guide", then "What watches can do"; "What's new"
  has `aria-current="true"` on the post and `"page"` on the release list. "Get started" is an ordered
  list: run `om upgrade` (with a copy button), then paste the agent prompt (`agentGuidePrompt`).
  From source, the post links watches under `/@dboon333/…`, which answer 404 on a lane until
  published.
- `guide-cookbook`: `/guide/cookbook` (and `/guide/cookbook/`) answers 200: label "Cookbook", h1
  "Recipes", the navigations "Guide chapters" (with a Cookbook group: "All recipes" and a link per
  group) and "On this page", then h2 "Featured builds", "Watch things", "Your own numbers", "Let AI
  act", "Trade on paper", "Work with your AI" and "Share". Each row is a link named by title,
  one-line result and setup time ("Watch a website for new posts om finds the site's feed, … 1
  min"), with a screenshot that loads lazily.
- `guide-recipe`: the 16 recipes are `bet-on-the-top-ai-model` and `ships-through-hormuz`
  (featured), `morning-sunscreen-call`, `watch-a-website`, `follow-an-x-account`,
  `chart-your-macs-memory`, `warn-when-a-number-crosses-a-line`, `long-short-or-flat-on-a-move`,
  `make-your-own-agent`, `paper-trade-an-idea`, `see-every-trade-and-its-pnl`,
  `ask-claude-what-fired`, `connect-om-in-your-ai`, `let-grok-fetch-a-feed`,
  `install-a-kit-for-your-city` and `share-a-watch`. A recipe page has h1 with its title, "Setup: N
  min", the button "Copy the prompt", then h2 "What you need", "How it connects", "Steps", "What
  you'll get", "Variations", "Why it works" (with a chapter link such as "Chapter 3: A step can
  paper trade"), "Related recipes" and "Keep going"; Variations and Related are optional. Code
  blocks carry "Copy" buttons. The two featured recipes draw "How it connects" as the figure "How
  it runs, top to bottom". `connect-om-in-your-ai` adds h3 "In each app" with the six "Copy for
  <AI>" buttons (since !341, three "Copy the prompt for <AI>" and three "Copy
  for <AI>"). "Copy the prompt" turns to "Copied" with the class `is-done`, as on the index.
- `guide-watches`: "Keep going" lists real watches as links to `/@dboon333/<name>` with the name,
  the address, one line and brand chips ("Weather kit @dboon333/weather-kit UV, rain, …"). The list
  is fixed in `src/guide/watches.ts` (`GUIDE_WATCHES`); the page reads no store, so on a lane each
  link answers the HTML page "Page not found" (404) until a package of that name is published, and
  then lands on its package page.
- `guide-pager`: "More of the guide" links the next chapter. On chapter 1 the snapshot names the
  link "NEXT Bring your own data" (the label is uppercase on screen), to
  `/guide/02-bring-your-own-data`.
- `guide-copy`: a click on "Copy the prompt" turns the button's text to "Copied" and adds the class
  `is-done`; the accessible name stays "Copy the prompt". Each "Copy for <AI>" button does the
  same. Since !341, a "Copy the prompt for <AI>" button (Claude, ChatGPT,
  Grok) copies the connect prompt, the text of the "Copy for your agent" box on `/guide`, which it
  carries in `data-copy-value`; it copies the same text on the connect recipe. The agent link (to `/guide/for-your-agent`) copies instead of navigating: the URL stays
  `/guide` and its label reads "Copied, paste it to your agent" (the link's `textContent` reads
  "+3Copied, paste it to your agent", the "+3" circle first).
- `guide-theme`: the header's "Theme: auto. Switch to light" turns to "Theme: light. Switch to
  dark", sets `data-theme="light"` on the root and stores `om-theme` in `localStorage`.
- `guide-media`: `/guide/media/<file>` and `/guide/media/<folder>/<file>` serve only the listed
  files: the chapter videos (`video/mp4`) and posters (`image/jpeg`), and the folders `fonts`
  (`font/woff2`), `icons` (`image/svg+xml`), `logos` (`image/png`), `recipes` and `steps`
  (`image/jpeg`).
  `/guide/media/icons/om-chef.svg` answers `image/svg+xml`.
  `/guide/media/om-v1-what-om-is.mp4` answers `accept-ranges: bytes`, a quoted `etag` and
  `cache-control: public, max-age=86400, must-revalidate`; a `Range: bytes=0-99` answers 206 with
  `content-range: bytes 0-99/<size>`, `bytes=-100` the last 100 bytes; a range past the end answers
  416 with `content-range: bytes */<size>`. An `If-Range` that names an old `etag` still answers 206
  (a known gap: see the [README](./README.md)). A name outside the list,
  or a path with three segments after `media`, answers 404.
- `guide-metrics`: the request series count `path="/guide"`, `"/guide/:page"`,
  `"/guide/whats-new/:post"` (from source, `src/server/request-metrics.ts`),
  `"/guide/cookbook"`, `"/guide/cookbook/:recipe"`, `"/guide/media/:file"` and
  `"/guide/media/:folder/:file"`.

## How to get to it (user POV)

- On a registry with the guide on, select "Guide" in the header, or open `/guide`.
- From the index, select a chapter or "Start with chapter 1"; from a chapter, follow "Next".
- From the index, pick a recipe under "What do you want om to do?", or "Every recipe, with its
  result" for the cookbook; a chapter lists its own under "Recipes from this chapter".

## Driving it with control-om-registry

Preconditions:

- A lane started with `OM_REGISTRY_GUIDE=1` (also `true` or `on`; any other value leaves it off),
  for example `REGISTRY_WRUN_KINDS=on OM_REGISTRY_GUIDE=1 OM_REGISTRY_STATIC_TOKENS='…' $CR up`.
  No package is needed. For the off state, any lane without the flag.
- `$CR doctor` passes.

- **Off.** On a lane without the flag, `curl -sS -w ' %{http_code}' $O/guide` reads the JSON 404,
  and `curl -s $O/ | grep -c /guide` reads 0.
- **Header link.** `$CR browser open $O/`, then `$CR browser find role link click --name "Guide" --exact`;
  `$CR browser get url` reads `/guide`. Save `snapshot -c` and a screenshot.
- **Hero.** Read the hero with
  `$CR browser eval 'JSON.stringify({hero:[...document.querySelectorAll(".guide-action")].map(a=>[a.textContent.trim(),a.getAttribute("href")]),more:document.querySelector(".guide-agent-more")?.title})'`,
  then `$CR browser find role link click --name "Discover the cookbook" --exact`; the URL is
  `/guide/cookbook`.
- **Sidebar.** Set the viewport with `$CR browser set viewport 1280 800`, open
  `/guide/cookbook`, and run
  `$CR browser eval "(()=>{window.scrollTo(0,600); const s=document.querySelector('.guide-sidebar'); s.scrollTop=s.scrollHeight; const l=[...s.querySelectorAll('a')].at(-1).getBoundingClientRect(); return JSON.stringify({pad:getComputedStyle(s).paddingBottom,bottom:l.bottom,inner:innerHeight})})()"`:
  `pad` reads `120px` and `bottom` is below `inner`. Wrap the code in a function: a second bare
  `const s` on the same page fails with "Identifier 's' has already been declared".
- **The write-up.** On `/guide`, click the "New" link, then "Read the post" under 4 December 2026;
  the URL is `/guide/whats-new/from-watching-to-doing`. Read h1, the `main h2` texts, `document.querySelectorAll("video").length`
  (3) and the sidebar's `a[aria-current="true"]` ("What's new"). Save the pair.
- **Pages.** Loop the eight slugs, `watch-features`, `whats-new` and
  `whats-new/from-watching-to-doing` with `curl -s -o /dev/null -w '%{http_code}' $O/guide/<slug>`,
  then `/guide/cookbook` and `/guide/cookbook/<recipe>` for the 16 recipes (200 each), then
  `/guide/nope`, `/guide/cookbook/nope` and `/guide/cookbook/a/b` (404). Check the CSP with
  `curl -s -D - -o /dev/null $O/guide | grep -i content-security-policy` (holds `font-src 'self'`
  and ends `media-src 'self'`).
- **Cookbook.** On `/guide`, `$CR browser find role link click --name "Every recipe, with its result" --exact`;
  the URL is `/guide/cookbook`. Save `snapshot -c` and a screenshot. Prove the fonts with
  `$CR browser eval 'JSON.stringify([...document.fonts].map(f=>f.family+":"+f.status))'`
  ("Inter:loaded", "JetBrains Mono:loaded").
- **Recipe.** `$CR browser open $O/guide/cookbook/ships-through-hormuz`, save `snapshot -c` and a
  `screenshot --full`, then `$CR browser find role button click --name "Copy the prompt" --exact`
  and read the button's `textContent` and `className` ("Copied", `is-done`). On
  `/guide/cookbook/connect-om-in-your-ai` press "Copy for Claude Code" the same way.
- **Keep going.** Publish a watch pack named `@dboon333/weather-kit` with the seed token (the
  first publish claims the scope), open `/guide/cookbook/morning-sunscreen-call`, and click the
  link that starts "Weather kit @dboon333/weather-kit"; the URL is `/@dboon333/weather-kit`.
- **Media files.** Collect every `/guide/media/…` reference from the index, the cookbook, the 16
  recipes and a chapter with `grep -oE '/guide/media/[^"'"'"' )]+'`, then fetch each: 200 with
  `video/mp4`, `image/jpeg`, `image/png` or `image/svg+xml` (66 files on `afb1b7c4`). Fetch
  `/guide/media/fonts/inter-latin.woff2` too
  (`font/woff2`); the fonts are named only in the stylesheet.
- **Chapter and video.** `$CR browser open $O/guide/01-what-om-is`, snapshot and screenshot. Read
  the navigations and the video with
  `$CR browser eval 'JSON.stringify({navs:[...document.querySelectorAll("nav")].map(n=>n.getAttribute("aria-label")),video:[...document.querySelectorAll("video")].map(v=>({src:v.currentSrc,poster:v.poster,controls:v.controls}))})'`.
  Prove playback with an `eval` that sets `muted`, awaits `play()`, waits a second and returns
  `readyState` (4) and a non-zero `currentTime`.
- **Pager.** Click "NEXT Bring your own data" by its ref; the URL is
  `/guide/02-bring-your-own-data`.
- **Copy.** On `/guide`, `$CR browser find role button click --name "Copy the prompt" --exact`, then
  read `document.querySelector('button[aria-label="Copy the prompt"]').textContent` within 1.6 s:
  "Copied". Repeat with "Copy for Codex". Then
  `$CR browser find role link click --name "Copy the guide for your agent"` (without `--exact`:
  the name starts with the marks' names) and read the `.is-done` link's text: "+3Copied, paste it
  to your agent".
- **Light theme.** `$CR browser find role button click --name "Theme: auto. Switch to light" --exact`,
  then read `document.documentElement.dataset.theme` ("light") and save a screenshot.
- **Media.** `curl -sS -D - -o /dev/null -H 'Range: bytes=0-99' $O/guide/media/om-v1-what-om-is.mp4`
  reads 206; `-H 'Range: bytes=999999999-'` reads 416.
- **Metrics.** `curl -fsS http://127.0.0.1:<port+1>/metrics | grep -E '^http_requests_total.*path="/guide'`
  lists the seven families.

## Gotchas

- A synthetic `element.click()` from `eval` does not copy: the clipboard refuses the write, and the
  button keeps "Copy". Use `find role button click`, which sends a real click.
- The copy feedback changes the text, not the accessible name, so a snapshot still reads "Copy the
  prompt". Read `textContent`, and read it quickly: it reverts after 1.6 s.
- The feedback waits for the clipboard write. On the connect recipe an `eval` sent straight after
  the click once read "Copy" without `is-done`; a read a moment later read "Copied". Wait about
  300 ms before you read, and well inside the 1.6 s.
- A recipe's screenshots load lazily, so `naturalWidth` reads 0 for images below the fold. Prove
  them with `curl`, not with `document.images`.
- The "Keep going" links point at the `@dboon333` scope on every registry. Seeding one claims that
  scope on the lane; publish it with its own watch slug, because a watch already published in
  another package of the account is refused (see
  [Watch pack page and trading record](./watch-pack-and-trading-record.md)).
- The off state answers a browser with a page and plain `curl` with JSON, like every other unknown
  path. To read the page with `curl`, send `-H 'accept: text/html'`.
- The harness browser denies clipboard reads, so prove a copy by the button's feedback, not by
  reading the clipboard back. On 2026-12-03 it denied writes too: an `eval` of
  `navigator.clipboard.writeText("x")` rejected with `NotAllowedError`, and every copy control
  kept "Copy". Run that `eval` first; when it rejects, the copy feedback cannot be proved in that
  browser and stays pending.
- When the browser runs on the machine you drive from, `pbpaste` after a real click reads what the
  button wrote, which is stronger proof than the feedback. Aside's REPL allowed the write on
  2026-12-04 (`getByRole('button', { name: 'Copy for Codex', exact: true }).click()`, then
  `pbpaste` read the `codex mcp add` command); `navigator.clipboard.readText()` there never
  answers, so bound it with a timeout or skip it. The click replaces the operator's clipboard.
  On 2026-12-06 Aside's no-account (incognito) REPL allowed every write too: "Copy the prompt",
  "Copy for Codex", the agent link and the recipes' buttons all showed "Copied".
- In Aside, `setViewportSize` after a scroll moves the page: scroll the target into view after the
  resize, then take the screenshot.
- Guessed chapter slugs fail: chapter 4 is `04-om-and-ai`, not its title.
- The videos are served from the checkout's `guide-media/` folder, not from another service, so the
  lane needs no media env.
