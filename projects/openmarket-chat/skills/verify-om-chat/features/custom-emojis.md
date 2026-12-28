# Custom server emojis

A server's own emojis. Owners and admins add, rename and delete them in Server
Settings. Everyone draws them in messages and reactions, picks them in the emoji
picker and types them with `:` in the composer and the edit box. Landed in
`cfe624b6`, `4b6a4124`, `c635bf10`, `ebd25624` and `84f91cfb`; extended by
`b9c02fc3` (where an emoji is from), `bc1b21f8`, `d957b125` and `8ef86e6b` (drawn
in the message box, copy and paste), `b34c9e8e` (Manage Emojis), `6cc50b22`,
`f72bacbc` (reaction size and hover), and `68ab788f`, `f854440d` (compress and
convert). Since `84f91cfb`
both gates are on (`CUSTOM_EMOJI_REACTIONS`, `CUSTOM_EMOJI_COMPOSER`,
`packages/chat-ui/src/lib/custom-emoji/gates.ts:7`, `:12`), so nothing is hidden
behind a flag. Drawing them in messages and reactions was never gated.

## Sub-features

- **The Emojis page** (`components/settings/EmojisPage.tsx`). It is a Server
  Settings nav item between Invites and Integrations
  (`settings/ServerSettings.tsx:301`, page gate `:1114`). It shows to a holder
  of `manage-server`, or of the **Manage Emojis** permission (`manage-emojis`,
  `b34c9e8e`) on a store at permissions version 8 or higher (`mayManageEmojis`,
  `lib/space-actions.ts:163-171`; `ServerSettings.tsx:224`). Owners and admins
  have it; a member granted only Manage Emojis sees **Emojis** beside the
  member pages and no **Integrations**; at version 7 the grant does nothing.
  The settings read grants from the roles last read, so a page opened through
  a role survives the 60 s refresh (`ServerSettings.tsx:84-102`).
  - The subtitle reads "Emojis everyone in <server> shares. They are usable in
    messages and reactions." (`lib/custom-emoji/use-copy.ts:4-10` builds the
    second sentence from the gates).
  - **Add emojis**: a **Choose pictures** button over a hidden
    `input[aria-label="Choose emoji pictures"]`, and the note "PNG, GIF or WebP,
    up to 512 KB, each side 16 to 512 pixels. Larger ones can be compressed,
    and JPG, AVIF, BMP, ICO and SVG are converted. Animations are kept." The
    input accepts `image/png,image/gif,image/webp,image/jpeg,image/avif,image/bmp,image/svg+xml,.ico`
    (`EmojisPage.tsx:62-63`). HEIC is read (`lib/custom-emoji/foreign.ts`) but
    left out of the picker, so an iPhone hands over a JPG.
  - The list is titled "Emojis (N of 100)". It is a `ul[aria-label=Emojis]` of
    `li[data-emoji-row=<id>]`, sorted by name. Each row has `:name:`, an
    **Animated** mark when animated, "Added by …", and **Rename :name:** and
    **Delete :name:**.
- **Upload.** Each picked file becomes a draft, `li[data-emoji-draft=ready|making|uploading|refused]`.
  A draft has a name field prefilled from the file name, an "In a message like
  this" preview and "N KB, W × H" (size first since `68ab788f`, `sizeNote`, `EmojisPage.tsx:134`). The send button reads **Upload emoji** or
  **Upload N emojis**. Name and file checks live in `lib/custom-emoji/limits.ts`
  ("Use at least 2 characters", "This picture is W × H. Each side must be at
  least 16 pixels.", "This file is N KB. Emojis can be up to 512 KB.", "This
  picture is W × H. Each side can be up to 512 pixels.", more than 300 frames).
  A JPG, AVIF, BMP, ICO or SVG converts as soon as it is picked ("Converting
  N%", then "Converted from ICO, 2 KB, 144 × 144"; `EmojisPage.tsx:202-207`).
  A file over a size limit is a refused draft with **Compress** (`aria-label
  "Compress <file>"`, `:466-478`) and **Dismiss**; **Compress** shows
  "Compressing N%" with a cancel, then a ready draft whose note reads "<old>
  KB to <new> KB, W × H" (`:262-304`). It steps the long side down from 144 to
  48 px and gives up with "It can't be made small enough: it is still over 512
  KB at 48 pixels." (`lib/custom-emoji/compress.ts:41-44`, `:551`); input is
  capped at 20 MB. Animated pictures keep their frames and timing
  (`animation.ts`, `animation-write.ts`). At 100 emojis the button is disabled
  with "This server already has 100 emojis. Delete one to add another." Store
  refusals are worded in `lib/custom-emoji/manage.ts:138-170`; the permission
  one reads "You don't have permission to change this server's emojis."
  The upload is an `XMLHttpRequest` POST of a `FormData` (`name`, `file`) to
  `/spaces/<id>/emojis`, so it can report progress (`manage.ts:38-93`).
- **Rename** opens a dialog titled **Rename emoji** with a **Name** field, the
  hint "Messages that already use it show the new name." and **Cancel** and
  **Save**. **Save** is disabled while the name is unchanged or invalid. The
  change is applied at once and sent as a `PATCH` (`manage.ts:95-114`).
- **Delete** asks "Delete :name:?" ("It leaves <server>'s emojis. Messages and
  reactions that already use it keep showing it.") with **Delete emoji**. The
  row goes at once and a `DELETE` follows (`manage.ts:116-130`).
- **Page states**: "This server doesn't support custom emojis yet." when the
  list read 404s (`lib/custom-emoji/sync.ts:147`); "The emojis didn't load."
  with **Retry** for any other failure; a skeleton while reading.
- **Drawing.** A markdown link `[:name:](om://emoji/<24 hex>)` draws as
  `<om-emoji data-emoji=<id>>` with its `aria-label` set to the emoji's
  current name (`Markdown.tsx`, `lib/custom-emoji/element.ts`). In a message's
  own text it is `role=button`, `aria-haspopup=dialog`, `tabindex=-1`, with no
  `title` (`element.ts:96`); in chips and pickers it is `role=img` and quiet
  (`data-quiet`, `EmojiGlyph.tsx:18-26`). An id the list does not hold is labelled
  `:emoji:`. A picture that fails to load shows the label as text and sets
  `data-failed`. Reduced motion shows the first frame. A bare token and a code
  span stay text. A link counts as one emoji for jumbo
  (`lib/jumbo-emoji.ts:31`, `:37`).
- **Where an emoji is from** (`b9c02fc3`; `lib/custom-emoji/inspect.ts`,
  `components/CustomEmojiCard.tsx`). Resting on a message's custom emoji for
  500 ms shows a tooltip with the picture and `:name:`. A click, Enter or Space
  opens a popover, `.custom-emoji-card` (label "Emoji"), with the server's icon
  and name, or a lock and "Private server", then the picture and `:name:`.
  Other states: "This emoji no longer exists.", "Couldn't load where this emoji
  is from." with **Try again**, and "This emoji was deleted." The answer is
  `GET /users/emojis/lookup?ids=…` (`lib/custom-emoji/source.ts:142-149`), kept
  60 s; an emoji of one of your own servers answers from your list. Only
  emojis in a row's own text answer, not chips, pickers or the composer. The
  emoji is no tab stop: the focused row lends one to its first emoji, and Left
  and Right walk the rest. The Who-reacted dialog shows the same line
  (`CustomEmojiOrigin.tsx`, `ReactorsDialog.tsx:123`).
- **Reactions** are the token `om://emoji/<id>`. A chip is named
  ":name: N, you reacted" or ":name: N, not reacted" (`ReactionRow.tsx`).
  Hovering a custom chip shows the reactors card alone, with no `:name:` title
  tooltip (`6cc50b22`). Since `d89aa5a2` and `82f04a65` the card's heading for
  a server emoji is a column (`CustomReactionHeading`, `ReactionRow.tsx:364-378`;
  `custom-emoji-card.css:139-183`): the picture in a reserved 128×64 box
  (`object-fit: scale-down`, left-aligned, so a small picture keeps its own
  size), then the `:name:` as a quiet caption (muted colour, 12 px, weight 400,
  16 px line), then the bold "N reactions" line, then the people. The box is
  held before the picture arrives and the name is asked for as the pointer
  comes to rest (`ReactionRow.tsx:381-384`, `:721`, `:752`, `:761`), so an open
  card does not resize. A picture that fails hides the box and leaves the name
  and count. The **Who reacted with :name:** dialog, opened from the card's
  "and N others" (`[data-reaction-more]`, `ReactionRow.tsx:938-948`; only when
  the count is above the four preview names), carries the same heading. A
  Unicode chip's card keeps its one-line "👍 N reactions" heading. A server emoji draws bigger in a chip, at `--reaction-picture`
  (`max(20px, 1.15em)`; 16 px on your own chip; `styles.css:5410`, `:19184`,
  `f72bacbc`). Custom
  reactions play no scene (`lib/reaction-scenes.ts:286-287`).
- **Picker** (`EmojiPicker.tsx`, `CustomEmojiSections.tsx`). Each server with
  emojis gets a section, `div[data-emoji-server=<spaceId>]`, headed by its icon
  or initial and its name. Sections sit after **Frequently used** and before
  the Unicode categories. Cells are `button.emoji-cell[aria-label=":name:"]`.
  **Search emoji** puts an exact Unicode match first, then customs, then the
  rest (`lib/custom-emoji/search.ts:62-76`). A pick on a reaction surface reacts
  with the token; a pick in the composer inserts the link. The quick-reaction
  strip (`RecentEmojiStrip.tsx`) drops a custom recent once its server loses it.
- **Composer and edit box.** Typing `:` and a query lists customs after an
  exact Unicode match, each with its server name as a hint
  (`lib/emoji-search.ts:139-160`, `lib/composer-complete.ts`). A pick is drawn
  in the box, not spelled (`bc1b21f8`): the textarea holds one private-use
  stand-in character (U+10F000 and up, `lib/custom-emoji/draft.ts`) with a
  blank font of the picture's width (`draft-font.ts`), and
  `om-emoji[data-draft]` paints the picture over it (`DraftEmoji.tsx`), with an
  sr-only span naming it. A picture that fails to load shows `:name:` at the
  name's width. Send, save and park write the link back, and no door lets the
  stand-in out: sends, edits, parked drafts, sealed text and socket frames are
  all wrapped (`outbound.ts`, `8ef86e6b`). A typed closed `:name:` binds only
  when no Unicode shortcode has that name, so `:fire:` is always 🔥. Copying
  from the box puts `:name:` in `text/plain` and the links in
  `application/x-openmarket-draft`; pasting that payload binds the emojis again
  (`lib/custom-emoji/copy.ts`, `lib/composer-clipboard.ts:10`; `d957b125`). The
  edit box uses the same candidates and drawing (`InlineMessageEditor.tsx:861`).
  In a long edit the `:` list opens beside the caret's line, not off the box's
  edge (`bf35e635`; [message-editing.md](message-editing.md), "The completion
  list beside the caret").
- The list is read after connect: `GET /users/emojis` (`sync.ts:144`), started
  from `lib/session.ts` through `bindCustomEmojis`.

## How to get to it (user POV)

- Server menu → **Server Settings** → **Emojis** (owners and admins).
- In a message, the emoji button in the composer, or **Add reaction** on a
  message, then scroll to the server's section or search.
- Type `:` and part of a name in the composer or the edit box.

## Driving it with control-om-chat

All of this runs on `/rooms/` only. The `/chat/` fixtures seed no custom
emojis: neither `tape=custom-emoji` nor `serverEmojis` nor `?emojis` exists in
`apps/cloud/tools/visual/`.

### The Emojis page (settings fixture)

```bash
agent-browser --init-script "$SCRATCH/custom-emoji-api.js" open about:blank
agent-browser open "$(control-om-chat url 'tools/visual/settings-fixture.html?host=server&page=emojis&perms=owner&emojis')"
```

`?emojis` binds the real sync and a working confirm and toast
(`tools/visual/settings-fixture.tsx:686-715`), but it passes `/users/emojis`
and `/spaces/<id>/emojis…` to the real network (`:510-511`), so the page needs
an answer. `agent-browser network route --body` does not work here: the API is
`https://api.openmarket.xyz`, cross-origin, and the routed answer has no CORS
header, so the page reads "The emojis didn't load." Use this init script
(kept as `run-artifacts/vomc-tools/init/custom-emoji-api.js`) instead. It replaces
`window.fetch` before the fixture captures it (`realFetch`, `:488`), answers
the list with `party-blob` (animated) and `wave`, answers `PATCH` and `DELETE`
with `{}`, and fakes the upload `XMLHttpRequest`. It records every call in
`window.__emojiCalls`.

```js
(() => {
  const inner = window.fetch.bind(window);
  const list = [
    { id: "aaaaaaaaaaaaaaaaaaaaaaa1", spaceId: "sp-market-desk", name: "party-blob", animated: true, createdBy: "u1" },
    { id: "aaaaaaaaaaaaaaaaaaaaaaa2", spaceId: "sp-market-desk", name: "wave", animated: false, createdBy: "u1" },
  ];
  window.__emojiCalls = [];
  const ok = (body) => Promise.resolve(new Response(JSON.stringify(body), { status: 200, headers: { "content-type": "application/json" } }));
  window.fetch = (input, init) => {
    const url = String((input && input.url) || input);
    const method = ((init && init.method) || (input && input.method) || "GET").toUpperCase();
    if (/\/users\/emojis/.test(url)) {
      window.__emojiCalls.push("GET list");
      return ok({ version: "v1", imageUrl: "https://assets.openmarket.xyz/space-emoji/{id}.webp", emojis: list });
    }
    const m = /\/spaces\/[^/]+\/emojis(?:\/([0-9a-f]{24}))?/.exec(url);
    if (m) {
      window.__emojiCalls.push(method + " " + (m[1] || "") + " " + ((init && init.body) || ""));
      return ok({});
    }
    return inner(input, init);
  };
})();
(() => {
  const X = XMLHttpRequest.prototype;
  const open = X.open, send = X.send;
  X.open = function (method, url, ...rest) {
    this.__emojiPost = method === "POST" && /\/spaces\/[^/]+\/emojis$/.test(String(url));
    return open.call(this, method, url, ...rest);
  };
  X.send = function (body) {
    if (!this.__emojiPost) return send.call(this, body);
    const name = body && body.get ? body.get("name") : "";
    const file = body && body.get ? body.get("file") : null;
    (window.__emojiCalls = window.__emojiCalls || []).push("POST upload " + name + " " + (file ? file.type + ":" + file.size : ""));
    const emoji = { id: "aaaaaaaaaaaaaaaaaaaaaaa9", spaceId: "sp-market-desk", name, animated: false, createdBy: "u1" };
    Object.defineProperty(this, "status", { value: 201 });
    Object.defineProperty(this, "responseText", { value: JSON.stringify({ emoji }) });
    setTimeout(() => {
      if (this.upload && this.upload.onprogress) this.upload.onprogress({ lengthComputable: true, loaded: 1, total: 1 });
      setTimeout(() => { if (this.onload) this.onload(); if (this.onloadend) this.onloadend(); }, 300);
    }, 300);
  };
})();
```

Driven 2026-12-01:

- **List**: title **Emojis**, the subtitle above, **Add emojis**, "Emojis (2 of
  100)", rows `:party-blob:` (Animated) and `:wave:`, **Rename** and **Delete**
  for each.
- **Rename**: **Rename :wave:** opens **Rename emoji** with the name `wave`.
  `agent-browser fill '.emoji-rename input' wave-2`, then
  `click 'form:has(.emoji-rename) button[type=submit]'`: the row reads
  `:wave-2:` and the call is `PATCH …a2 {"name":"wave-2"}`. Find the dialog
  as `.ui-confirm-dialog`: the settings page itself is a `[role=dialog]`.
- **Delete**: **Delete :wave-2:** asks "Delete :wave-2:?It leaves Market Desk's
  emojis. …" with **Delete emoji**; confirming leaves `:party-blob:` and "Emojis
  (1 of 100)" and records `DELETE …a2`.
- **Upload**: `agent-browser upload 'input[aria-label="Choose emoji pictures"]' <png>`
  with a 192 × 192 PNG (`public/icons/icon-192.png`, copied out of the tree)
  gives a ready draft named after the file, "2 KB, 192 × 192" (it read "192 ×
  192, 1 KB" before `68ab788f`; the 1138-byte file is unchanged) and **Upload
  emoji**. Pressing it records `POST upload desk-logo image/png:1138`, clears
  the draft and lists `:desk-logo:` with "Emojis (3 of 100)".
- **Members**: `page=roles&perms=member&emojis` lists only Overview, Roles,
  Members and Invites: no **Emojis**.

**Limits and failures on the page (driven 2026-12-17, `/rooms/`,
`init/emoji-states.js` with `est=full|near|two|absent|failed`, blocks
`n1217-emoji-*`):**

- At 100 emojis **Choose pictures** is off with "This server already has 100
  emojis. Delete one to add another." With one place left and two pictures
  chosen: "Only 1 more fits. Remove some pictures first."
- Twenty pictures at a time: choosing 22 keeps the first 20 and toasts "Add up to
  20 pictures at a time." (`EmojisPage.tsx:65`, `:183-200`).
- While a picture uploads its row has **Cancel uploading :one:**; it stops the
  request and the picture goes back to ready.
- A server without the feature reads "This server doesn't support custom emojis
  yet."; a failed read shows "The emojis didn't load." with **Retry**, which loads
  the list. On `/chat/` the settings fixture never asks for the list, so only the
  failed line shows there.

### Messages, reactions, picker and `:` (shell fixture)

```bash
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=room&alerts=quiet&tape=custom-emoji&serverEmojis=4')"
```

`tape=custom-emoji` (`tools/visual/shell-fixture.tsx:1361`) seeds rows that
mix custom emojis, Unicode, an unknown id, a raw token, a code span and a
spoiler, plus four reaction chips. `serverEmojis=<n>` (`:2862`) fills the
directory with ids `aaaaaaaaaaaaaaaaaaaaaaa1`… named `party-blob`, `wave`,
`smile-blob`, `fire`, then `emoji-N`. Ids 5 and 6 are deliberately not in the
list. With `tape=custom-emoji` the fixture also answers `fetchReactors`. Since
`f72bacbc` more seeds exist, all `/rooms/` only: `tape=emoji-text` (`:1410`,
emoji beside text in the channel and every DM), `tape=emoji-reactions`
(`:1467`, server emoji chips beside Unicode; needs `serverEmojis=16`),
`tape=dm-emoji` (`:2248`, emoji-only DM rows), and `emojiRelay` (`:2916`), which
binds the real `bindCustomEmojis` against `${origin}/emoji-relay`.

**Pictures and the origin card** need `emojiRelay` plus the init script
`run-artifacts/vomc-tools/init/custom-emoji-relay.js`, which answers
`/emoji-relay/users/emojis` with an `imageUrl` on the lane's own origin
(`/rooms/icons/icon-192.png?e={id}`) and `/users/emojis/lookup` with a server
source, or a private one for ids ending in 2:

```bash
agent-browser --init-script vomc-tools/init/custom-emoji-relay.js open about:blank
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=room&alerts=quiet&tape=custom-emoji&serverEmojis=16&emojiRelay')"
```

Driven 2026-12-01 with the session-capture shim:

- **Drawing**: 11 `om-emoji` elements, named `:party-blob:`, `:wave:`,
  `:smile-blob:`, and `:gone:` and `:elsewhere:` from their authored labels.
  The reply's unknown id is labelled `:emoji:`. dax's emoji-only row is
  `.jumbo-emoji` and holds three `om-emoji`. The plain token text stays text.
- **Chips**: ":party-blob: 3, not reacted", ":smile-blob: 1, not reacted",
  ":emoji: 2, not reacted".
- **Picker**: the composer's **Choose emoji or GIF** opens **Choose an emoji**.
  It has one server section, `s1` **Thanefield Capital**, holding `:fire:`,
  `:party-blob:`, `:smile-blob:` and `:wave:`, ahead of the Unicode
  categories. Searching `wave` gives `:wave:` (Unicode) first, then the custom
  `:wave:`, then `:ocean:`. Result cells carry `title`, not `aria-label`.
- **`:` list**: typing `:party` in `textarea.composer-field` lists
  ":party-blob: Thanefield Capital" first, then 🥳 and the other Unicode
  matches. Type `:party-b` so Tab cannot pick 🥳 (with `emojiRelay` the
  order changed and `:party` + Tab inserted 🥳).
- **React**: the "ship it" row's `button[title='Add reaction']`, then
  `button[aria-label=":smile-blob:"]` in **Choose an emoji**, sets
  `html[data-fixture-reaction="ops:116:om://emoji/aaaaaaaaaaaaaaaaaaaaaaa3"]`.
  The chip reads ":smile-blob: 1, you reacted", `aria-pressed="true"`.
- **Reactors**: hovering the `:party-blob:` chip opens the reactors card. Its
  text is ":party-blob:", then "3 reactions", then "ana (ops), dax, mira", on
  separate lines under the picture box (since `d89aa5a2`).

Driven 2026-12-02 (step blocks `n1202-emoji-*`):

- **Pictures**: with `emojiRelay` and the relay script, 11 `om-emoji` draw a
  `<canvas>` and none is `data-failed`; without them all 11 fall back to their
  labels.
- **Origin card**: a message's `:smile-blob:` is `role=button`,
  `aria-haspopup=dialog`, no `title`. Clicking it opens `.custom-emoji-card`
  reading "TC Thanefield Capital :smile-blob:" with `aria-expanded=true` on the
  emoji; Escape closes it. Resting on `:wave:` shows the tooltip `:wave:`. The
  id ending in 2 reads "Private server :wave:".
- **Chip hover**: a custom chip's `om-emoji` has `data-quiet`, no `title`, no
  `aria-haspopup`; hovering the `:party-blob:` chip shows only the reactors
  popover. Its `textContent` read ":party-blob: 3 reactions ana (ops), dax,
  mira" on 2026-12-02; since `d89aa5a2` it reads ":party-blob: :party-blob: 3
  reactions ana (ops), dax, mira" (the picture's label, then the name caption;
  `n1202-emoji-pictures-relay` step 07, 2026-12-15).
- **Chip size**: on `tape=emoji-reactions` every chip is 24 px tall and a
  server emoji's picture is 20 px, beside 24 px Unicode-only chips.
- **Drawn in the box**: `:party-b`, Tab: the box holds `U+10FC2E` and a space,
  no `:party-blob:` and no `om://emoji`; one `om-emoji[data-draft]` labelled
  `:party-blob:` and an sr-only name. A copy event gives `text/plain`
  ":party-blob: " and `application/x-openmarket-draft`
  "[:party-blob:](om://emoji/aaaaaaaaaaaaaaaaaaaaaaa1) " (default prevented).
  Typing " hello" and Enter echoes a row with one `om-emoji` `:party-blob:` and
  "hello"; no private-use character anywhere on the page, and the box empties.
- **Typed name**: `hi :smile-blob: and :fire:` holds one stand-in (painted
  `:smile-blob:`) and 🔥.
- **Paste**: pasting `text/plain` ":wave:" with the draft payload
  "[:wave:](om://emoji/…a2)" into the box adds a stand-in and paints it.
- **Convert and compress**: `desktop/build-resources/icon.ico` becomes a ready
  draft, "Converted from ICO, 2 KB, 144 × 144". A 1441 × 8911, 792 KB PNG is
  refused, "This file is 792 KB. Emojis can be up to 512 KB.", with
  **Compress** and **Dismiss**; **Compress** gives "792 KB to 5 KB, 23 × 144".
- **Manage Emojis**: `settings-fixture.html?host=server&page=roles&perms=member&grants=manage-emojis&emojis`
  (default `permsVersion=8`) lists Overview, Roles, Members, Invites and
  **Emojis**, no **Integrations**; the Emojis page opens with 2 rows and the
  picker. `&permsVersion=7`, or `grants=create-invite`, shows no **Emojis**;
  `grants=manage-server&permsVersion=7` shows **Emojis** and **Integrations**.
  The Roles editor's **Permissions** tab lists **Manage Emojis** after **Manage
  Server** with its hint (27 rows), and 26 rows without it at version 7.

The recipes are `run-artifacts/vomc-tools/steps-n1201.txt` (the
`custom-emoji-*` blocks), `steps-n1202.txt` (the `n1202-emoji-*` blocks),
`init/custom-emoji-api.js` and `init/custom-emoji-relay.js`.

Driven 2026-12-15 (step blocks `n1215-reactors-*`, `/rooms/` only):

- **Card heading**: wait for `button[data-emoji="om://emoji/aaaaaaaaaaaaaaaaaaaaaaa1"]`
  inside the "server beside unicode" row (the fixture can take 10 s or more
  to boot under load), tag it, then hover it. `[aria-label="Reaction preview
  for :party-blob:"]` holds `.reaction-card-emoji`: `.reaction-card-picture`
  128×64, its canvas `object-fit: scale-down`, `object-position: 0% 50%`; the
  `.reaction-card-emoji-name` ":party-blob:" at 12px, weight 400, line height
  16px, `rgb(154, 161, 168)` against the count's `rgb(194, 201, 209)` at
  weight 600; box, name and "2 reactions" stack top to bottom with their left
  edges aligned. The card measured 154×157 at open and 1.5 s later.
- **Unicode card**: the 👍 chip in the same row opens "Reaction preview for
  👍" with the one-line heading "👍 3 reactions" (14px) and no
  `.reaction-card-emoji`.
- **Failed picture**: without `emojiRelay` and the relay script, the card's
  `om-emoji` has `data-failed`, `.reaction-card-picture` is `display: none`,
  and ":party-blob:" and "2 reactions" stay.
- **Dialog heading**: the fixture names at most three reactors, so a chip never
  shows "and N others" by itself. Wrap `__om.fetchReactors` through the shim to
  return `min(count, 12)` users per emoji, bump `__om.version`, call
  `closeConfirm()`, then hover the `:wave:` chip (count 12, id ending `2`) in
  the "twelve, with high counts" row. The card reads ":wave: 12 reactions ana
  (ops), dax, mira, rho, and 8 others"; clicking `[data-reaction-more]` opens
  `[role=dialog]` "Who reacted with :wave:", with the same 128×64 box
  (`scale-down`), a 12px/400/16px ":wave:" caption and "12 reactions". Its
  people list reads "Reactor details unavailable." because the stub does not
  answer the full-roster read.

## Gotchas

- **Pictures load only through the relay.** `serverEmojis` alone points at
  `https://assets.openmarket.xyz/space-emoji/<id>.webp`, where the fixture ids
  do not exist, so every `om-emoji` falls back to its label with `data-failed`.
  The lane's own `/emoji-relay/...` answers vite's HTML, which the sync treats
  as a failed read; `init/custom-emoji-relay.js` answers it instead. The
  animated frame and the reduced-motion still are still not proved.
- The settings page is not proved with a route stub (see above); use the init
  script.
- The `:party` list and the picker both list Unicode matches too; assert the
  custom row by its `om-emoji` child or its server hint, not by position alone.
- Not driven: a taken name, cancelling a compress, the give-up sentence, JPG,
  AVIF, BMP, SVG and animated input (no small sample file on disk), the edit box's `:` list and drawn emoji,
  the quick-reaction strip's custom recents, the **Who reacted with :name:**
  dialog's people list and origin line (the fixture's full-roster read answers
  "Reactor details unavailable."; only its heading is driven, see 2026-12-15),
  the origin card's deleted and failed states, keyboard walking between
  emojis, a real OS clipboard, spoilered emojis and a custom emoji in a reply
  preview. These are unit-tested in `packages/chat-ui/test/settings/custom-emojis-page.test.tsx`,
  `test/message/custom-emoji*.test.ts(x)` and
  `packages/chat-ui/test/composer/custom-emoji-typed.test.tsx`.
- `/chat/` cannot reach any of this on its fixtures.

### Verification record

**Last verified:** 2026-12-29 (nightly maintenance). **Product commit:** `d311d7da` (GitLab origin/main; rooms-client 0.131.0, built from its release commit; seven commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-28 apart from random values, dates, timing and the changes this guide now describes. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261229/r1/`.

**Previous record:** 2026-12-28 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-27 apart from random values, dates and timing. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261228/r1/`.

**Previous record:** 2026-12-27 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-26 apart from random values, dates and timing. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261227/r1/`.

**Previous record:** 2026-12-26 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; no commits past the previous record). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-25 apart from random values, dates and timing. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261226/r1/`.

**Previous record:** 2026-12-25 (nightly maintenance). **Product commit:** `cf5cf18f` (GitLab origin/main; rooms-client 0.127.0; three commits past `3e0ac28e`). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195): this guide's blocks matched 2026-12-24 apart from random values, timing and the differences named in the README pass note. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261225/r1/`.

**Previous record:** 2026-12-24 (nightly maintenance). **Product commit:** `3e0ac28e` (GitLab origin/main; rooms-client 0.127.0; one Helm commit past `24f28b9b`). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 and 18192, `/chat/` 18193 and 18194, openscape 18195, run-owned lanes), because the Aside CLI could not connect to its local daemon: 835 block runs, every block of this guide included. Against 2026-12-23 no step failed; the nine readings that differed are random stand-in values, sampled panel-exit frames and other timings. Two blocks that first misread while three streams ran together matched when re-run alone. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261224/r1/`.

**Previous record:** 2026-12-23 (nightly maintenance). **Product commit:** `24f28b9b` (GitLab origin/main; rooms-client 0.127.0; 11 commits past `6abe757d`). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18191 to 18193, `/chat/` 18194 and 18195, openscape 18196, run-owned lanes), because the Aside CLI could not reach its local daemon: 786 block runs, every block of this guide included. Against 2026-12-21 and 2026-12-22 no step failed for a product reason; blocks whose readings differed under load, or that the Chat Wrapped banner covered, matched when re-run alone without the banner, or differed only in random ids, sampled exit frames and timings. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261223/r1/`.

**Previous record:** 2026-12-21 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-20 pass). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes), because `aside guide` reported a newer CLI, which only the operator updates: 732 block runs, every block of this guide included. Against 2026-12-20 no step failed for a product reason; blocks whose readings differed under load matched when re-run alone. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261221/r1/`.

**Previous record:** 2026-12-20 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-19 pass). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes), because `aside guide` reported a newer CLI, which only the operator updates: 720 block runs, every block of this guide included. Against 2026-12-19 no step failed for a product reason. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261220/r1/`.

**Previous record:** 2026-12-19 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-18 pass). **Scope:** The full scripted re-drive on agent-browser (`run-artifacts/vomc-tools/run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes), because Aside could not inspect its windows all night: 706 block runs, every block of this guide included. Blocks whose page did not boot under load were re-run alone. Against 2026-12-18 and 2026-12-17 no step newly failed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261219/r1/`.

**Previous record:** 2026-12-18 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-17 pass). **Scope:** The full scripted re-drive, driven in Aside for the first time (`aside repl` through the step translator `vomc-tools/aside/aside-run.py`; `/rooms/` 18183 and 18186, `/chat/` 18184, openscape 18185, run-owned lanes, storage cleared per block). Every block ran, including those of this guide; the 13 blocks that need a network route or a file upload ran on agent-browser. Against 2026-12-17 no step newly failed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261218/r1/`.

**Previous record:** 2026-12-17 (nightly maintenance). **Product commit:** `6abe757d` (GitLab origin/main; rooms-client 0.127.0; one commit past `3d43e5a7`, which adds `/compact`). **Scope:** New: the 100 cap, 20 pictures at a time, **Cancel uploading**, the unsupported server and the failed read with **Retry** (`/rooms/`). Also the full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186, `/chat/` 18187, openscape 18188, run-owned lanes): all 546 block runs finished, including every block that belongs to this guide, with no new failing step against 2026-12-16. **Limitations:** the new proofs use stub sessions, stores and fetch answers, so they cover what the app shows and sends, not the wire. The others are unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261217/r1/`.

**Previous record:** 2026-12-16 (nightly maintenance). **Product commit:** `3d43e5a7` (GitLab origin/main; rooms-client 0.127.0; one commit past `fc7e2301`, a Docker base-image digest with no source change). **Scope:** The full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18186, `/chat/` 18187, openscape 18188, run-owned lanes): all 459 block runs finished, including every block of this guide, and matched the 2026-12-15 logs step by step apart from last night's load failures, random stand-in values and sampled panel states. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261216/r1/`.

**Previous record:** 2026-12-15 (nightly maintenance). **Product commit:** `fc7e2301` (GitLab origin/main; rooms-client 0.127.0; three commits past `5549214b`: a server emoji drawn large in the who-reacted card (`d89aa5a2`), its name as a quiet caption (`82f04a65`), and whole-role picks in Create Topic (`fc7e2301`)). **Scope:** the new reactors-card heading, by the kept step runner (agent-browser; `/rooms/` 18186, run-owned lane; `/chat/` has no custom-emoji seeds): blocks `n1215-reactors-hover-custom`, `-hover-unicode`, `-failed-picture` and `-dialog` (see "Driven 2026-12-15"). The 128×64 box, `scale-down` fit, 12px/400/16px muted caption, stable card size, the Unicode one-line heading, the failed-picture hide, and the dialog heading reached through a widened `fetchReactors` stub. The rest of the guide is carried by the full re-drive recorded in the README pass note. **Limitations:** the dialog's people list and origin line read "Reactor details unavailable." under the stub; the name prefetch was shown only as a card that does not resize. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261215/r1/`.

**Previous record:** 2026-12-14 (nightly maintenance). **Product commit:** `5549214b` (GitLab origin/main; rooms-client 0.127.0; no commits since the 2026-12-13 pass). **Scope:** The full scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18189 in two streams, `/chat/` 18190, openscape 18191, run-owned lanes). All 446 block runs finished, so every block of this guide ran tonight, including the per-night sub-feature blocks that the 2026-12-13 pass did not reach. Each step was compared with the 2026-12-11 logs, and the `n1212` blocks with the 2026-12-13 logs: 3146 steps identical, 531 numbers only, and nine other differences. Those were random custom-emoji stand-in code points and a UUID, three sampled sheet and panel-exit states, and two load races (`sealed-copy-approve` step 09 and `nav-core` step 45) that matched when re-run alone. The same 25 known steps failed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261214/r1/`.

**Previous record:** 2026-12-13 (nightly maintenance). **Product commit:** `5549214b` (GitLab origin/main; rooms-client 0.127.0; one commit past `d1f4be88`: dompurify 3.4.17 → 3.5.0, no source change). **Scope:** A time-boxed scripted re-drive by the kept step runner (agent-browser; `/rooms/` 18189 in two streams, `/chat/` 18190, run-owned lanes), compared step by step with the 2026-12-11 logs. This guide's own blocks all ran. Over the 274 blocks that finished (440 ran on 2026-12-11), 1997 steps were identical and 338 differed only in numbers. The 20 other differences, in six blocks, came from pages that had not booted under load or from sampled panel-exit animation states. Re-running those six blocks alone matched 2026-12-11 apart from the samples. Every other failing step is a known one. **Limitations:** unchanged from the previous record. The older per-night sub-feature blocks that did not finish tonight keep their 2026-12-11 proof. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261213/r1/`.

**Previous record:** 2026-12-11 (nightly maintenance). **Product commit:** `d1f4be88` (GitLab origin/main; rooms-client 0.127.0; three commits past `00128c25`: who may create, move and delete roles (`05bc9354`), the pair scripts signing in through `/auth-v2` (`d1f4be88`), and a CI switch). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), then the `n1207`, `n1208`, `n1209`, `n1210`, motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-10 logs: apart from ids, sampled animation states and the random stand-in characters of custom emojis, nothing changed (streams 3011 steps identical, 16 numbers only, the same 24 known failing steps). **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261211/r1/`.

**Previous record:** 2026-12-10 (nightly maintenance). **Product commit:** `00128c25` (GitLab origin/main; rooms-client 0.127.0; three commits past `57781089`: the composer's cross-tab draft lease and ZKP-only password sign-in). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), then the `n1207`, `n1208`, `n1209`, motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-09 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261210/r1/`.

**Previous record:** 2026-12-09 (nightly maintenance). **Product commit:** `57781089` (GitLab origin/main; rooms-client 0.127.0; six commits past `86a37374`). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-08 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. Added: a pointer to the edit box's completion list, proved in message-editing.md. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261209/r1/`.

**Previous record:** 2026-12-08 (nightly maintenance). **Product commit:** `86a37374` (GitLab origin/main; rooms-client 0.127.0). Its tree equals `d7dab2cd`, because `86a37374` reverts the 2026-12-07 redesign and its follow-ups. **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-07 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261208/r1/`.

**Previous record:** 2026-12-07 (nightly maintenance). **Product commit:** `d7dab2cd` (GitLab origin/main; rooms-client 0.127.0; unchanged since the 2026-12-05 pass). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-06 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261207/r1/`.

**Previous record:** 2026-12-06 (nightly maintenance). **Product commit:** `d7dab2cd` (GitLab origin/main; rooms-client 0.127.0; unchanged since the 2026-12-05 pass). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (agent-browser; `/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-05 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261206/r1/`.

**Previous record:** 2026-12-05 (nightly maintenance). **Product commit:** `d7dab2cd` (GitLab origin/main; rooms-client 0.127.0; six commits past `5cf93422`: `/resolve`, resolve-prompt and Add People focus from the topic menu, and badge posting with the auto-send switch removed). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186 in two streams, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-04 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261205/r1/`.

**Previous record:** 2026-12-04 (nightly maintenance). **Product commit:** `5cf93422` (GitLab origin/main; rooms-client 0.127.0; two commits past `811bbe49`: the category Notification Settings flyout and Create Topic opening from every entrance). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-03 logs: apart from ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261204/r1/`.

**Previous record:** 2026-12-03 (nightly maintenance). **Product commit:** `811bbe49` (GitLab origin/main; rooms-client 0.127.0; one commit past `f72bacbc`: the watch Send switch). **Scope:** The scripted re-drive of this guide's recipes by the kept step runner (`/rooms/` 18186, `/chat/` 18187 where the guide covers it, openscape 18188 for the world), motion and daemon-door blocks one session at a time, compared step by step with the 2026-12-02 logs: apart from timing samples, ids, numbers and the random stand-in characters of custom emojis, nothing changed. **Limitations:** unchanged from the previous record. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261203/r1/`.

**Previous record:** 2026-12-02 (nightly maintenance). **Product commit:** `f72bacbc` (GitLab origin/main; 34 commits past `84f91cfb`: the channel topic in the header replacing alert Notes, custom emoji pictures, origin card, drawing in the box, compress and convert, Manage Emojis, DM message links, the stale lazy-surface copy). **Scope:** New tonight on `/rooms/`: pictures through `emojiRelay` and `init/custom-emoji-relay.js`, the origin card (server and private), the quiet chip hover and chip size, the emoji drawn in the composer, its copy payload, send and a pasted payload, a typed closed name, ICO conversion, the over-size refusal and **Compress**, and the Manage Emojis nav gate at versions 8 and 7. The rest by the re-drive. **Limitations:** `/chat/` has no seeds; the Who-reacted dialog's origin line, the edit box, JPG/AVIF/BMP/SVG/animated input and the cancel and give-up paths were not driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261202/r1/`.

**Previous record:** 2026-12-01 (nightly maintenance). **Product commit:** `84f91cfb` (GitLab origin/main; 13 commits past `49bc8c00`). **Scope:** new guide. `/rooms/` (18186): the settings fixture's Emojis page through `init/custom-emoji-api.js` (list, rename, delete, upload, member nav without Emojis), and the shell fixture's `tape=custom-emoji&serverEmojis=4` (drawing, chips, picker section and search, the `:` list and its pill, a custom reaction, the reactors card), driven by the kept step runner. **Limitations:** `/rooms/` only, because `/chat/` has no seeds. No picture loads. Refusal states, cancel, the edit box and the reactors dialog tabs are not driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261201/r1/`.
