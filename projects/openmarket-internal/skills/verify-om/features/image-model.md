# Image model: which sign-in draws pictures

*Re-driven 2026-12-27 (nightly), tree `5a3056f21` (origin/main, v0.513.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`), a stand-in `openai-compatible` model. The verb and every refusal, no drift. First live proof of `setup-row`. Not driven: a pick that lands, which needs a sign-in that draws. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261227/r1/` (`cli/13`, `tui/22`, `tui/26`, `tui/27`).*

*Re-driven 2026-12-21 (nightly), tree `ae426e9ff` (origin/main, v0.511.0+internal), lane on 18120 through `bootstrap.internal.ts` with an `openai-compatible` model variable set (a loopback fake on 18121, never asked to draw). No drift in the guest cases: `auto`, `xai/…` and `openai/gpt-image-1` with no sign-in, `bogus`, and `--clear --format json`. First live proof of `image_model_cannot_draw`: `openai-compatible/fake` is refused, and `auto` names that provider as the reason none draws. `config get agent.image_model` is still `unsupported config key`. Not driven: a pick that lands, the `/setup` `image` row, a drawn picture or cover. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261221/r1/cli/20-*` to `27-*` (text only, no gallery).*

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
  - No value on a home whose only model is an `openai-compatible` server prints `image model: auto (none draws: openai-compatible offers no image API here)`, and `--clear --format json` carries the same `model` (live 2026-12-21).
  - A provider that cannot draw: exit 2 `image_model_cannot_draw`. Live 2026-12-21, `openai-compatible/fake` printed `openai-compatible cannot draw: openai-compatible offers no image API here.` with the hint ``Pick a sign-in that draws: ChatGPT, SuperGrok, or an OpenAI, Google or xAI key.``; `--format json` carries `error`, `message` and `hint`.
  - `openai/gpt-image-1` with no OpenAI sign-in is `No openai sign-in on this home.` (live 2026-12-21).
  - A model om does not list is saved with `; <model> is not in om's list for <provider>; saved anyway` (source).
- `setting` (live): the value lives only behind this verb and `/setup`. `om config get agent.image_model` is exit 2 `unsupported config key`.
- `setup-row` (live 2026-12-27): `/setup` MODELS ends with an `image` row, for example `image   none draws: openai-compatible offers no image API here`. Enter opens `Image model (draws pictures in chat and package covers):` with `auto` and `custom` (and each sign-in that draws, source). Picking `auto` returns to the panel at once with `Image model: auto (…).` MODELS shows only for a stored connection; the two calls that store one are in [decision-model.md](decision-model.md), step 2.
- `covers` (source): `make_image` and the package cover tools take `made_image`, so a picture drawn in chat becomes a cover; a scheduled run keeps drawing on the pick.

## How to get to it (user POV)

- `om setup image-model` prints the current pick; `om setup image-model xai/grok-imagine-image` sets one; `--clear` goes back to `auto`.
- In `om chat`, `/setup`, then the MODELS `image` row.

## Driving it with control-om

1. A guest lane (`control-om up`) is enough for the verb and its refusals.
2. `control-om om -- setup image-model`, then `setup image-model xai/grok-imagine-image`, `setup image-model bogus` and `setup image-model --clear --format json`. Record each exit code.
3. For `image_model_cannot_draw`, boot the lane with `--env OPENMARKET_LLM_PROVIDER=openai-compatible --env OPENMARKET_LLM_BASE_URL=http://127.0.0.1:<port>/v1 --env OPENMARKET_LLM_MODEL=fake` and export the same three on the CLI call. Then `setup image-model openai-compatible/fake`. The verb sent no request to that server (stub log, 2026-12-21).
4. A pick that lands needs a sign-in that draws (for example an xAI key stored through `om init`); without one, stop at the refusals and say so.

## Gotchas

- The verb prints a lowercase `image model:` label, while the decision verb prints `Decision:`.
- `--clear` reports `changed: true` even when the value was already `auto`.
