# Image model: which sign-in draws pictures

*Verified: 2026-12-02 (nightly), tree `3d72c81c6f` (origin/main, v0.501.0+internal; #2816), guest lane on 18152 through `bootstrap.internal.ts`, no model sign-in. Driven: `om setup image-model` with no value, a pick with no sign-in for it, a malformed value, `--clear --format json`, and `config get agent.image_model`. Not driven: a pick that lands (needs a sign-in that draws), the `/setup` MODELS `image` row, a chat picture and a package cover drawn on the pick, `image_model_cannot_draw`. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261202/r1/` (`cli/96-*` to `cli/99-*`, `cli/101-*`).*

`agent.image_model` names the model every picture on the home draws on: chat
pictures and package covers. `auto` (the default) uses the first sign-in that
can draw. A `<provider>/<model>` pick sends every picture to that sign-in and
model and no other. A picture drawn in chat can be set as a package cover, and
the cover card names it.

## Sub-features

- `setup-verb` (live): `om setup image-model [value] [--clear] [--format text|json]`.
  - No value on a home with no sign-in prints `image model: auto (none draws: no AI provider signed in)`, exit 0. With a sign-in that draws it reads `auto · <provider>/<model> (first sign-in that draws)` (source).
  - A pick with no sign-in for its provider: exit 2 `No xai sign-in on this home.`, hint ``Sign in with `om init`, or pick a provider this home is signed in to.`` (`image_model_no_sign_in`).
  - A malformed value: exit 2 `Not an image model: 'bogus'.`, hint ``Give `auto` or `<provider>/<model>`, for example `xai/grok-imagine-image`.`` (`invalid_image_model`).
  - `--clear --format json` answers `{"model":"auto (none draws: no AI provider signed in)","source":"auto","changed":true}`.
  - A provider that cannot draw is `image_model_cannot_draw` `<provider> cannot draw: <reason>.`; a model om does not list is saved with `; <model> is not in om's list for <provider>; saved anyway` (source).
- `setting` (live): the value lives only behind this verb and `/setup`. `om config get agent.image_model` is exit 2 `unsupported config key`.
- `setup-row` (source): `/setup` MODELS gains an `image` row beside `decision`.
- `covers` (source): `make_image` and the package cover tools take `made_image`, so a picture drawn in chat becomes a cover; a scheduled run keeps drawing on the pick.

## How to get to it (user POV)

- `om setup image-model` prints the current pick; `om setup image-model xai/grok-imagine-image` sets one; `--clear` goes back to `auto`.
- In `om chat`, `/setup`, then the MODELS `image` row.

## Driving it with control-om

1. A guest lane (`control-om up`) is enough for the verb and its refusals.
2. `control-om om -- setup image-model`, then `setup image-model xai/grok-imagine-image`, `setup image-model bogus` and `setup image-model --clear --format json`. Record each exit code.
3. A pick that lands needs a sign-in that draws (for example an xAI key stored through `om init`); without one, stop at the refusals and say so.

## Gotchas

- The verb prints a lowercase `image model:` label, while the decision verb prints `Decision:`.
- `--clear` reports `changed: true` even when the value was already `auto`.
