# Publish a watch, then install or follow it from another daemon

*Re-driven 2026-12-27 (nightly), om `5a3056f21` (origin/main, v0.513.0+internal), relay `642d5e0`, registry `579e9af6`, collab `3817513`, on the loopback rig from [shared-watch-series.md](shared-watch-series.md) at 18130 to 18138, two made-up accounts, nothing off loopback. The first full drive since 2026-12-09: every sub-feature below, the update card in a terminal, and the deleted-package defect. Not driven: private and priced doors, chat cards, the registry page, money chains, ai steps. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261227/r1/` (`share/`).*

*Re-driven in part 2026-12-24 (nightly), tree `a7b07b678` (origin/main, v0.513.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`). The script refusal only: `watch fork` and `install` of a local pack exit 2 `install_script_condition`. No drift. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261224/r1/` (not published to 8098) (`cli/j0-*`, `cli/j1-*`).*

*Verified: 2026-12-09, om `bec52bac16` (origin/main, v0.510.0, public edition lanes), relay `e9f3566`, registry `1e43a6fc`. Driven on the loopback rig from `shared-watch-series.md` (scripts copied to dev-notes `watch-install-follow-gaps/run-artifacts/rig`, `rig.env` names the trees), publisher person1 on 18124 and follower person2 on 18125, made-up accounts, nothing off loopback. No collab, no chart, no model, no channel. Evidence: dev-notes `watch-install-follow-gaps/run-artifacts/ev/`; findings in `watch-install-follow-gaps/findings.md`.*

*Re-driven 2026-12-11 (nightly), the fork refusal only, om `db6b2c691d` (origin/main, v0.511.0+internal), guest lane on 18160 through `bootstrap.internal.ts`, a local pack directory, no registry or relay. The update and folder-share fixes were not re-driven (they need the rig).*

A person publishes a watch with `om watch share`. Another person's daemon either follows it (the author's signed fires arrive over a relay topic) or installs it (a paused copy of the recipe that runs locally), or both.

## Sub-features

- `share-default-fires-only`: a new share with no mode flag is fires only (`Free | live fires only, recipe hidden`). `om install` and `om watch fork` of it exit 2 `this pack shares fires only; there is no recipe to install` with the follow command. `--with-recipe` ships both, `--recipe-only` the recipe alone.
- `follow-public`: `om watch follow @scope/name --yes` lands `<scope>-<name>-follow`; an `om event push` on the author reaches the follower's `watch history` within seconds when the wake socket is up. The rig pins the rooms socket dead, so there the follower reads on a timer (4 to 58 s, 2026-12-27): `watch show` says `fires arrive late · the doorbell is not connected` and `om status` says `socket down`.
- `author-pause`: `om watch pause` on the author reads `live · author paused it` in the follower's `om follows` in about a minute (still `author's om running` after 45 s).
- `offline-catchup`: fires pushed while the follower lane is down arrive on restart with `received_via: catchup`. The text history marks them `catch-up (not real-time)`.
- `knock`: a knock-door follow answers `pending_knock: true`; the author's `om watch knocks` lists the request with its `user_id`, and `om watch knocks approve <watch> <user_id>` lets it in; the follow then completes by itself as `<scope>-<name>-follow` within about a minute.
- `delete-follow`: `om packages delete` closes the topic; the follower reads `ended <time>` with `reason deleted by the author` about a minute later.
- `install-folder`: a folder pack whose member is the author's live signal installs that member as a live follow and the fan-in paused.
- `install-and-follow`: installing a `--with-recipe` share you already follow keeps the follow (`Kept: your follow of …`).
- `update-card`: `om packages update <pkg>` at a terminal shows the Approve card (what changed, Keeps, Undo); off a terminal it needs `--yes`.
- `republish-follow`: a republished recipe is adopted by a standing follow with no review and fires keep arriving. Until its next read `om watch list` shows the follow as `held on <old version>`, up to a minute on the rig; nothing is waiting for you.

### Known defects driven here (2026-12-09; three re-driven fixed 2026-12-10 on `ec1e258317`, 10 of 10 via dev-notes `rig/scripts/fixes-verify.sh`)

- Fixed in #2985 (`7268bbd8db`): a folder share whose member streams the author's signal for the first time publishes; an install within ~5 s of it answers `stream_topic_opening` once (retry works).
- Fixed in #2985: an update that drops a member a watch of yours reads keeps it as your own (`Keeps: <member> as your own watch: <reader> reads it`, `read it` for several readers); an unread dropped member shows `Retires: <member>; its history stays`. A yes given after a reader appeared or went is refused `roster_changed` (`<pkg>@<to>: a watch of yours started or stopped reading a member this version drops`) with nothing changed (source, `actions/packages/_cards.ts`).
- `om packages update` turns any plan-read failure into `approval_targets_required`.
- Update of an author-deleted package says `the registry has not answered yet`, exit 0, while `om packages` says `deleted by the author` (still so 2026-12-27).
- Hints name `om unfollow`, `om follow <address>` and `om share <alert-id>`, which do not exist (still in source 2026-12-27, for example the empty `Sharing:` row, `cmd/status.ts:1672`). `om unfollow x` answers `unknown command 'unfollow'; did you mean 'follow'?`
- Following again after `om watch unfollow` prints that the old journal's `events, overview and metadata carry over`, but the unfollow dropped the stored events and `om watch history` is empty (2026-12-27).
- Fixed in #2985: `om watch fork` refuses a script-condition member with `install_script_condition`, exit 2. Re-driven on main `db6b2c691d` 2026-12-11 from a local pack directory with no registry; the words and the pack are in [watch-lifecycle-cli.md](watch-lifecycle-cli.md) (`fork-script-refusal`).
- A pending knock on a deleted package still reads `waiting` minutes later.

## How to get to it (user POV)

1. `om watch share <watch> --door public --yes --accept-terms` publishes a watch.
2. On another daemon, `om watch follow @<scope>/<name> --yes` follows its fires; for a share that shows its recipe, `om install @<scope>/<name>` installs a copy (a fires-only share refuses it).
3. `om packages update <pkg>` brings an installed copy up to the published version.

## Driving it with control-om

Bring the rig up per its README with `rig.env` sourced first (sourcing `env.sh` after it, never before, or `RIG_CA` points at a stale path and every registry call fails TLS). The current bring-up (trees, `OM_REGISTRY_RANK_KEY`, `pyte`, free ports) is in [shared-watch-series.md](shared-watch-series.md), "The rig". On 2026-12-27 it came up in 25 s, the whole list below took about 3 minutes, and `rig.env` needed only new tree and port values. Then:

1. `lane pub watch create "Desk signal" --slug desk-signal --inbound`, `lane pub watch edit desk-signal --classifier-mode accept_all`, `lane pub watch share desk-signal --door public --yes --accept-terms`.
2. `lane fol watch follow @person1/desk-signal --yes`; `lane pub event push desk-signal --text … --id fire-1`; poll `lane fol watch history person1-desk-signal-follow`.
3. Approval door: `lane pub watch share <watch> --door knock --yes --accept-terms`, follow it, read `user_id` from `lane pub watch knocks`, then `lane pub watch knocks approve <watch> <user_id>`.
4. Terminal cards: drive `control-om om -- packages update <pkg> --format text` through `tty-drive.py` and snap at `Yes`.

## Gotchas

The 2026-12-09 lanes ran the public edition, the 2026-12-27 ones the internal one (PR #24's `control-om` first on `PATH`); share and follow work on both. No model, so ai steps were not run (an ai step also needs a channel: `watching_action_destination_unresolved`). Private and priced doors, chat cards, the registry page and money chains were not driven.
