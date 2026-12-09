# Publish a watch, then install or follow it from another daemon

*Verified: 2026-12-09, om `bec52bac16` (origin/main, v0.510.0, public edition lanes), relay `e9f3566`, registry `1e43a6fc`. Driven on the loopback rig from `shared-watch-series.md` (scripts copied to dev-notes `watch-install-follow-gaps/run-artifacts/rig`, `rig.env` names the trees), publisher person1 on 18124 and follower person2 on 18125, made-up accounts, nothing off loopback. No collab, no chart, no model, no channel. Evidence: dev-notes `watch-install-follow-gaps/run-artifacts/ev/`; findings in `watch-install-follow-gaps/findings.md`.*

A person publishes a watch with `om watch share`. Another person's daemon either follows it (the author's signed fires arrive over a relay topic) or installs it (a paused copy of the recipe that runs locally), or both.

## Outcomes

- `share-default-fires-only`: a new share with no mode flag is fires only (`Free | live fires only, recipe hidden`). `om install` and `om watch fork` of it exit 2 `this pack shares fires only; there is no recipe to install` with the follow command. `--with-recipe` ships both, `--recipe-only` the recipe alone.
- `follow-public`: `om watch follow @scope/name --yes` lands `<scope>-<name>-follow`; an `om event push` on the author reaches the follower's `watch history` within seconds.
- `author-pause`: `om watch pause` on the author reads `live · author paused it` in the follower's `om follows` within a minute.
- `offline-catchup`: fires pushed while the follower lane is down arrive on restart with `received_via: catchup`.
- `knock`: a knock-door follow answers `pending_knock: true`; the author's `om watch knocks` lists the request.
- `delete-follow`: `om packages delete` closes the topic; the follower reads `ended <time>` with `reason deleted by the author` about a minute later.
- `install-folder`: a folder pack whose member is the author's live signal installs that member as a live follow and the fan-in paused.
- `install-and-follow`: installing a `--with-recipe` share you already follow keeps the follow (`Kept: your follow of …`).
- `update-card`: `om packages update <pkg>` at a terminal shows the Approve card (what changed, Keeps, Undo); off a terminal it needs `--yes`.
- `republish-follow`: a republished recipe is adopted by a standing follow with no review and fires keep arriving.

## Known defects driven here (2026-12-09)

- A folder share with an inbound member fails `follow_not_live` on first publish although the card says the member stream is included (`share.ts` probes the registry before minting the member). Share the member alone first.
- An update that drops a folder member deletes the installer's own watch that read it; the card said `Keeps`.
- `om packages update` turns any plan-read failure into `approval_targets_required`.
- Update of an author-deleted package says `the registry has not answered yet`.
- Recovery hints name `om unfollow` / `om follow X`, which do not exist.
- `om watch fork` lands a script-condition pack that `om install` refuses, and `om watch resume` resumes it without a warning.
- A pending knock on a deleted package still reads `waiting` minutes later.

## Recipe

Bring the rig up per its README with `rig.env` sourced first (sourcing `env.sh` after it, never before, or `RIG_CA` points at a stale path and every registry call fails TLS). Then:

1. `lane pub watch create "Desk signal" --slug desk-signal --inbound`, `lane pub watch edit desk-signal --classifier-mode accept_all`, `lane pub watch share desk-signal --door public --yes --accept-terms`.
2. `lane fol watch follow @person1/desk-signal --yes`; `lane pub event push desk-signal --text … --id fire-1`; poll `lane fol watch history person1-desk-signal-follow`.
3. Terminal cards: drive `control-om om -- packages update <pkg> --format text` through `tty-drive.py` and snap at `Yes`.

## Limitations

Lanes ran the public edition (`control-om` starts `bootstrap.ts`); share and follow work there. No model, so ai steps were not run (an ai step also needs a channel: `watching_action_destination_unresolved`). Private and priced doors, chat cards, the registry page and money chains were not driven.
