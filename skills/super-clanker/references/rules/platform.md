# Run one platform ticket when the daily tick asks
mode: observe

When `deez platform tick` asks on its own `platform` source (a new
`platform:<event>` thread per tick), the Router may dispatch `platform` with `--rule platform`. The ask names the friction reports and the
playbook. Only one ticket carrying this rule runs at a time.

The Router passes `--scope "openmarket-internal and openmarket-registry only;
no change a user would notice"`. The Worker follows
`skills/clanker-mode/playbooks/platform.md` to a review.

A tick's Worker whose newest report is `ready`, with evidence
`{"tier", "local_tests": "pass", "review", "head"}` naming a low or medium
review in openmarket-internal or openmarket-registry, may be merged with
`merge <ticket> --grant platform`. The merge pins `head`. The operator granted
that on 2026-11-30, and it holds only while this rule is `auto`. A `high`
ticket reports `waiting`, and only the operator merges it.

The rule stays in `observe` until the operator has reviewed the recorded
`would accept` decisions and runs
`deez super-clanker policy set platform --mode auto`.
