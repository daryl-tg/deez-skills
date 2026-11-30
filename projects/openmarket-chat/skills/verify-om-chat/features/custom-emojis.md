# Custom server emojis

A server's own emojis. Owners and admins add, rename and delete them in Server
Settings. Everyone draws them in messages and reactions, picks them in the emoji
picker and types them with `:` in the composer and the edit box. Landed in
`cfe624b6`, `4b6a4124`, `c635bf10`, `ebd25624` and `84f91cfb`. Since `84f91cfb`
both gates are on (`CUSTOM_EMOJI_REACTIONS`, `CUSTOM_EMOJI_COMPOSER`,
`packages/chat-ui/src/lib/custom-emoji/gates.ts:7`, `:12`), so nothing is hidden
behind a flag. Drawing them in messages and reactions was never gated.

## Sub-features

- **The Emojis page** (`components/settings/EmojisPage.tsx`). It is a Server
  Settings nav item between Invites and Integrations
  (`settings/ServerSettings.tsx:273`). It shows only with `manage-server`
  (`:196`), so owners and admins see it and members do not.
  - The subtitle reads "Emojis everyone in <server> shares. They are usable in
    messages and reactions." (`lib/custom-emoji/use-copy.ts:4-10` builds the
    second sentence from the gates).
  - **Add emojis**: a **Choose pictures** button over a hidden
    `input[aria-label="Choose emoji pictures"]`, and the note "PNG, GIF or WebP,
    up to 512 KB, each side 16 to 512 pixels. Animations are kept."
  - The list is titled "Emojis (N of 100)". It is a `ul[aria-label=Emojis]` of
    `li[data-emoji-row=<id>]`, sorted by name. Each row has `:name:`, an
    **Animated** mark when animated, "Added by …", and **Rename :name:** and
    **Delete :name:**.
- **Upload.** Each picked file becomes a draft, `li[data-emoji-draft=ready|uploading|refused]`.
  A draft has a name field prefilled from the file name, an "In a message like
  this" preview and "W × H, N KB". The send button reads **Upload emoji** or
  **Upload N emojis**. Name and file checks live in `lib/custom-emoji/limits.ts`
  ("Use at least 2 characters", "This picture is W × H. Each side must be at
  least 16 pixels.", the 512 KB cap, PNG/GIF/WebP only). At 100 emojis the
  button is disabled with "This server already has 100 emojis. Delete one to
  add another." Store refusals are worded in `lib/custom-emoji/manage.ts:142-165`.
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
  `<om-emoji data-emoji=<id>>` with `role=img`, and its `aria-label` and
  `title` set to the emoji's current name (`Markdown.tsx`,
  `lib/custom-emoji/element.ts:77-91`). An id the list does not hold is labelled
  `:emoji:`. A picture that fails to load shows the label as text and sets
  `data-failed`. Reduced motion shows the first frame. A bare token and a code
  span stay text. A link counts as one emoji for jumbo
  (`lib/jumbo-emoji.ts:31`, `:37`).
- **Reactions** are the token `om://emoji/<id>`. A chip is named
  ":name: N, you reacted" or ":name: N, not reacted" (`ReactionRow.tsx`), and
  the reactors card reads ":name: N reactions" with the people. Custom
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
  (`lib/emoji-search.ts:139-160`, `lib/composer-complete.ts`). A pick binds a
  pill that shows `:name:` and sends the link. A typed closed `:name:` binds
  only when no Unicode shortcode has that name, so `:fire:` is always 🔥. The
  edit box uses the same candidates (`InlineMessageEditor.tsx`).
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
(`tools/visual/settings-fixture.tsx:676-705`), but it passes `/users/emojis`
and `/spaces/<id>/emojis…` to the real network (`:505-506`), so the page needs
an answer. `agent-browser network route --body` does not work here: the API is
`https://api.openmarket.xyz`, cross-origin, and the routed answer has no CORS
header, so the page reads "The emojis didn't load." Use this init script
(kept as `run-artifacts/vomc-tools/init/custom-emoji-api.js`) instead. It replaces
`window.fetch` before the fixture captures it (`realFetch`, `:483`), answers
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
  gives a ready draft named after the file, "192 × 192, 1 KB" and **Upload
  emoji**. Pressing it records `POST upload desk-logo image/png:1138`, clears
  the draft and lists `:desk-logo:` with "Emojis (3 of 100)".
- **Members**: `page=roles&perms=member&emojis` lists only Overview, Roles,
  Members and Invites: no **Emojis**.

### Messages, reactions, picker and `:` (shell fixture)

```bash
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=room&alerts=quiet&tape=custom-emoji&serverEmojis=4')"
```

`tape=custom-emoji` (`tools/visual/shell-fixture.tsx:1342-1378`) seeds rows that
mix custom emojis, Unicode, an unknown id, a raw token, a code span and a
spoiler, plus four reaction chips. `serverEmojis=<n>` (`:2659`) fills the
directory with ids `aaaaaaaaaaaaaaaaaaaaaaa1`… named `party-blob`, `wave`,
`smile-blob`, `fire`, then `emoji-N`. Ids 5 and 6 are deliberately not in the
list. With `tape=custom-emoji` the fixture also answers `fetchReactors`. The
fixture comment at `:2661` still says the gates ship off; they are on.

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
  matches. Tab picks it, and the box reads `:party-blob: ` with no raw link (a
  pill).
- **React**: the "ship it" row's `button[title='Add reaction']`, then
  `button[aria-label=":smile-blob:"]` in **Choose an emoji**, sets
  `html[data-fixture-reaction="ops:116:om://emoji/aaaaaaaaaaaaaaaaaaaaaaa3"]`.
  The chip reads ":smile-blob: 1, you reacted", `aria-pressed="true"`.
- **Reactors**: hovering the `:party-blob:` chip opens the reactors card,
  ":party-blob: 3 reactions ana (ops), dax, mira".

The recipes are `run-artifacts/vomc-tools/steps-n1201.txt` (the
`custom-emoji-*` blocks) and `init/custom-emoji-api.js`.

## Gotchas

- **Pictures never load on the lane.** Picture URLs point at
  `https://assets.openmarket.xyz/space-emoji/<id>.webp`, and the fixture ids do
  not exist there, so every `om-emoji` falls back to its label with
  `data-failed`. Names, labels, chips and the list are provable; the drawn
  picture, the animated frame and the reduced-motion still are not.
- The settings page is not proved with a route stub (see above); use the init
  script.
- The `:party` list and the picker both list Unicode matches too; assert the
  custom row by its `om-emoji` child or its server hint, not by position alone.
- Not driven: the refusal states (a bad file, a taken name, the 100 cap),
  **Cancel uploading**, the "doesn't support custom emojis yet" page, the edit
  box's `:` list, the quick-reaction strip's custom recents, the **Who reacted
  with :name:** dialog tabs, spoilered emojis and a custom emoji in a reply
  preview. These are unit-tested in `packages/chat-ui/test/settings/custom-emojis-page.test.tsx`,
  `test/message/custom-emoji*.test.ts(x)` and
  `test/composer/custom-emoji-typed.test.tsx`.
- `/chat/` cannot reach any of this on its fixtures.

### Verification record

**Last verified:** 2026-12-01 (nightly maintenance). **Product commit:** `84f91cfb` (GitLab origin/main; 13 commits past `49bc8c00`). **Scope:** new guide. `/rooms/` (18186): the settings fixture's Emojis page through `init/custom-emoji-api.js` (list, rename, delete, upload, member nav without Emojis), and the shell fixture's `tape=custom-emoji&serverEmojis=4` (drawing, chips, picker section and search, the `:` list and its pill, a custom reaction, the reactors card), driven by the kept step runner. **Limitations:** `/rooms/` only, because `/chat/` has no seeds. No picture loads. Refusal states, cancel, the edit box and the reactors dialog tabs are not driven. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261201/r1/`.
