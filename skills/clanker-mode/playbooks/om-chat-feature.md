### OM Chat feature

**Repo:** `openmarket-chat` on GitLab, checked out at `~/gitlab/openmarket-chat`,
with review requests as MRs through **glab**. One workspace holds both hosts
(`/rooms` at the root, `/chat/` in `apps/cloud`) over one shared
`packages/chat-ui`. Protocol comes from `@openmarket/rooms-client`. **This family
stops at `ready_for_review`.** It never merges, and landing on `main` publishes
the hosted app. The `~/github/openmarket-chat*` checkouts are deprecated history.
Never build or branch from them.

Read `references/om-chat-boundaries.md` before editing. The short version: UI
lives in `packages/chat-ui` and a change there hits both hosts at once, host
`src/` is re-export facades, and the parity/sync tooling is deleted.

1. **Resolve the candidate.** Confirm `git remote get-url origin` is
   `gitlab.com/openmarketxyz/frontend/openmarket-chat`, and put the worktree at
   `~/gitlab/openmarket-chat-<slug>` so `@cli/*` resolves. Any rig serving it
   sets `OM_DEV_CHAT_REPO` to that path. Read the root `AGENTS.md` and, for cloud work,
   `apps/cloud/AGENTS.md`. **Name the hosts the change touches** — shared
   (`packages/chat-ui`, both hosts) or host-local — and say so before editing.
   Route to the **explore** role, pointing it at `packages/chat-ui/src/`, never
   the facades under `src/`. Load **om-chat-design-system** before any user-visible
   UI decision, and **om-chat** only when task context is an OM Chat link.
2. **Failing check first**, then delegate implementation to the **executor**
   role with a specific scope. Review the diff yourself.
3. **Static checks**, scoped per **principle-scope-checks-to-the-change**, once
   against the final candidate. Typecheck the project that holds the change,
   lint the changed files, and run the test files you changed plus those that
   import the changed module. When `packages/chat-ui` changed, do it for both
   hosts, per **principle-prove-every-host**. The whole-repo gates are in
   `references/om-chat-boundaries.md`. They run only when the operator asks, and
   the reply names them as owed. Keep `test/chat-ui-workspace.test.ts` green
   rather than widening its exceptions. **Isolate baseline failures against the
   branch point; never call a partially failing suite green.**
4. **Inner loop while implementing:** `control-om-chat doctor`, then replay the
   feature map recipe for what changed. Cheap, deterministic, after every
   meaningful edit.
5. **Freeze and review.** Record the commit or tree hash and the exact diff
   range. Review that frozen diff against the acceptance criteria and
   non-goals. Fix substantive findings, rerun the checks those fixes touch,
   re-freeze. Store the review output with the run evidence.
   **A second, independent reviewer is off by default here.** When the
   operator asks for one, dispatch a fresh **code-reviewer** subagent on the
   same frozen diff.
6. **Terminal gate, once.** An `aside repl` journey per affected **host**,
   fresh session per run, host, and revision. A `/rooms` capture is
   never evidence for `/chat/`. Prove every changed
   control is visible, enabled, on-screen, clickable, and reaches its outcome.
   Save the accessibility output, the screenshot, and any console or network
   errors. Never open a visible browser on the operator's desktop; CDP is for
   diagnosing a failed gate only.
7. **Publish and wait for approval**, per
   **principle-visual-approval-gates-delivery**.
8. Run `playbooks/om-chat-completion.md`.

**Before handing off:** follow the project verification contract in
`docs/project-verification.md` at the hub root. Add any live-driven unmapped
surface to its project skill's `features/`, update the README and verification
provenance, and automatically commit and push only the changed map Markdown
with `bin/deez sync-feature-maps`. Per **principle-encode-lessons-in-structure**,
capture the recipe while its handles and proof are still in front of you.


**There is no cloud port.** Shared UI is imported, not copied — a
`packages/chat-ui` change is already in both hosts the moment it lands. What
that buys you is one edit; what it costs you is two sets of checks and two
evidence sets. Never look for a manifest to refresh or a twin to sync.

**Reply:** what changed per surface, the gate results, the evidence URL, what is
open.
