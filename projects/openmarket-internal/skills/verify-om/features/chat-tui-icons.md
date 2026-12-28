# Chat TUI icon modes (`chat.icons`)

*Re-driven 2026-12-29 (nightly), tree `ce58e6482` (origin/main, v0.515.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`). The icon refusal, all 64 card entries to `Nerd Font icons`, its button by ctrl+x `w`, `chat.icons = nerd`, and one Nerd Font glyph (U+F0208) on the watch page's title. **Drift fixed:** the button's words, the entry count, and the date the entry goes away. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261229/r1/` (`tui/07-*` to `tui/10-*`).*

*Re-driven in part 2026-12-24 (nightly), tree `a7b07b678` (origin/main, v0.513.0+internal), guest lane on 18120 through `bootstrap.internal.ts` (PR #24's wrapper, a decoy `HOME`). `OM_TUI_ICONS=ascii` only: the running spinner is `|` and a job line starts `..`. No drift. Not re-driven: nerd mode, the What's new button, the watch page. Evidence: `~/dev-notes-artifacts/maintain-verification-skill/run-artifacts/verify-om-nightly-20261224/r1/` (not published to 8098) (`cli/f1-*` to `cli/f3-*`).*

*Re-driven 2026-12-16 (nightly), tree `780b8a62f` (origin/main, v0.511.0+internal), one bare lane on 18140 through `bootstrap.internal.ts` (dummy data key, stand-in model on 18143). First drive of `ascii`, the `OM_TUI_ICONS` override and the glyphs since the pages were rebuilt. The watch page's title drew U+1F440, `oo` and U+F0208 for emoji, ascii and nerd, by the override and by the stored setting; `chat.icons maybe` exits 2. **Drift fixed:** the `/watches` list draws no icon on its rows in any mode. Not driven: the What's new button, an override that disagrees with a stored value on the watch page. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261216/r1/` (`tui/40-*` to `tui/46-*`).*

*Re-driven 2026-11-21 (nightly), tree `3c4839c59d` (origin/main, v0.496.0+internal), guest lane on 18188 through `bootstrap.internal.ts`, `om chat` on a fake model in a private tmux at 170x45. `config get chat.icons` `emoji`; `config set chat.icons maybe` exits 2 `chat.icons must be one of: emoji, nerd, ascii.`; the card `Nerd Font icons` is `23 of 23`, reached with ctrl+x `.` 22 times; ctrl+x `w` stored `nerd` (`stored_as: tui.icons`), and `config set chat.icons emoji` put it back. Drift fixed: the ordinal. Not re-driven: the glyphs on screen in each mode, `ascii`, `OM_TUI_ICONS`. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261121/r1/` (`cli/58`, `cli/59`).*

*Re-driven 2026-11-10 (nightly), tree `c9bc93a355` (origin/main, v0.493.1), guest lane on 18143 with a fake model on 18144, tmux 140x40: ctrl+x `.` paged from `1 of 16` to `Nerd Font icons` at `16 of 16`. The `[ Turn it on ]` press was not re-driven. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261110/r1/` (`tui/tui-04-whatsnew-16.txt`).*

*Re-driven 2026-11-09 (scheduled maintenance), tree `0d3d29cd27` (origin/main, v0.493.0), bare lane on 18145 (dummy `OM_API_KEY`, dead service URLs) with a scripted fake model on 18144. `config get chat.icons` (default `emoji`, `stored as tui.icons`, rule `emoji or nerd or ascii`) only. Evidence: `http://127.0.0.1:8098/verify-om-maint-20261109/r1/`.*

*Re-driven 2026-11-09 (nightly), tree `5bfa0ccf6` (origin/main, v0.492.0), guest lane on 18143, booted with no guest 429. the `Nerd Font icons` card at `15 of 15`, ctrl+x `w`, `config get chat.icons` `nerd`; the card then leaves `14 of 14`. Evidence: `http://127.0.0.1:8098/verify-om-nightly-20261109/r1/` (`tui/03-04`).*

*Re-driven 2026-11-06 (nightly), count only, tree `50fcc594b` (origin/main, v0.492.0), bare lane on 18165 with a scripted fake model on 18164: the card read `What's new · 1 of 14` and `2 of 14` on a fresh home, so `Nerd Font icons` sits at `14 of 14` by the source's order (not paged to tonight). The switch was not pressed. Evidence: `http://127.0.0.1:8098/vom-nightly-20261106/r1/` (`tui/01-open.txt`, `tui/02-whatsnew-2.txt`).*

*Re-driven 2026-11-05 (nightly), ordinal only, tree `3a0ea623e` (origin/main, v0.492.0), bare lane on 18165 (dummy `OM_API_KEY`, dead service URLs) with a scripted fake model on 18164: `Nerd Font icons` is entry `11 of 11` on a fresh home. The switch itself was not pressed tonight. Evidence: `http://127.0.0.1:8098/vom-nightly-20261105/r1/` (`tui/11-whats-new-titles.txt`).*

*Re-driven 2026-11-04 (nightly), tree `9acb5fb56` (origin/main, v0.491.0), guest lane 18163, fake model on 18164, tmux 140x40: the workspace card's `Nerd Font icons` entry is now `8 of 8` (`Watch and source icons as Nerd Font glyphs.` / `Boxes? Set chat.icons emoji to go back.` / `[ Turn it on ]`), reached with seven ctrl+x `.`. `Turn it on` was not pressed and the glyphs were not re-driven. Evidence: `http://127.0.0.1:8098/vom-nightly-20261104/r1/` (`tui/03-wn-8.txt`).*

*Re-driven 2026-11-03 (nightly), tree `777ee7f21` (origin/main, v0.488.0), lane home 18163 with its daemon down (a guest sign-in 429), fake model on 18164, private tmux server at 140x40. Since #2254 plain `om chat` opens the workspace and the card shows there: `What's new · 1 of 2` led with `Workspace is now the default`; ctrl+x then `.` paged to `2 of 2`, **Nerd Font icons** / `[ Turn it on ]`, and ctrl+x then listed `w What's new: turn it on` (the `w` row follows the entry on screen). `w` stored `chat.icons = nerd` (`source: config (stored as tui.icons)`) and the card dropped to one entry with no pager. Not driven: the `/watches` glyphs after the switch, `ascii`, the `OM_TUI_ICONS` override. Evidence: `http://127.0.0.1:8098/vom-nightly-20261103/r1/` (`tui/03-whats-new-2-of-2.txt`, `tui/04-ctrlx-menu-page2.txt`, `tui/05-after-w-icons.txt`).*

*Re-driven 2026-11-02 (scheduled maintenance), tree `587ce2d0b` (origin/main, v0.480.3), lane on 18168 (`OM_FEED_ALLOW_LOOPBACK=1`, `OM_FEED_POLL_INTERVAL_MS=60000`), host load average about 5. First drive on main. Fake model on 18170 (the chat-workspace-tui `server.ts`), private tmux server, plain `om chat` with `OM_TUI_ICONS=` empty: the card read **Nerd Font icons** / **Watch and source icons as Nerd Font glyphs.** / `[ Turn it on ]`; `/watches` drew its header glyph as U+1F440; Esc, ctrl+x then `w` stored `chat.icons = nerd` (`config get` `source: config`); the next `/watches` in the same session drew U+F0208. `config set chat.icons maybe` exits 2 (`must be one of: emoji, nerd, ascii`); restored with `config set chat.icons emoji`. Not driven: `ascii`, the `OM_TUI_ICONS` override, per-row source glyphs.*

*Verified: 2026-11-02, branch `daryl/tui-nerd-icons` at `2be28d04d` (PR #2247, off origin/main `5cf89fe95`). Source CLI on lane 18131 with a fake model on 18132, in a herdr pane, with no `OM_TUI_ICONS` set. Plain `om chat` showed the What's new card `Nerd Font icons` with `[ Turn it on ]`. ctrl+x listed `w What's new: turn it on`. `w` stored `chat.icons = nerd` (`stored as tui.icons`) and closed the card. `/watches` in the same session drew the title eye as U+F0208, and the inbound, filings and X rows as U+F01C, U+F19C and U+F099. Before the press the same rows were 👀 📥 📄 🐦. On main since `587ce2d0b` (#2247). Not driven: `ascii` mode, `OM_TUI_ICONS` outranking a stored value, the page tabs' source icons.*

`om chat` draws its icons in one of three modes: `emoji` (the default), `nerd` (Nerd Font glyphs) or `ascii` (two letters, such as `oo` for a watch, `cli/src/shared/tui-icons.ts`). Look at a watch page's title line: `👀 <label>`, `oo <label>` or the nerd eye. The rows of the `/watches` list carry no icon (2026-12-16; the pages were rebuilt in #2309). The `chat.icons` setting picks the mode, and `OM_TUI_ICONS` overrides it for one session. `om chat` offers `nerd` on its What's new card, as the entry after `Workspace is now the default` (#2254, v0.487.0), and the icons switch in the open session without a restart.

## Sub-features

- `whats-new-try`: the card `Nerd Font icons` and its `[ Click to turn it on ]` button (ctrl+x `w` while that entry is on screen) store `chat.icons = nerd`. It is the last entry in the workspace (`64 of 64` on a home with two `Needs you` cards at `ce58e6482`, live 2026-12-29; `23 of 23` at `3c4839c59d`, live 2026-11-21; `16 of 16` at `c9bc93a355`, live; `15 of 15` at `05f450fc5`; `14 of 14` at `50fcc594b`; one fewer in plain chat). An entry shows for 60 days after its release (`shared/whats-new.ts`), so from 2027-01-01 this one is gone and `om config set chat.icons nerd` is the way in. Page to it with ctrl+x `.` (or the card's `›`), and back with ctrl+x `,`.
- `live-switch`: the next watch page opened in the same session uses the new mode (last driven 2026-11-03; on 2026-12-16 chat was restarted between modes).
- `config-key`: `om config get chat.icons` names the key, the `emoji or nerd or ascii` rule and the `tui.icons` row.
- `env-override`: `OM_TUI_ICONS=nerd|ascii|emoji` outranks the stored setting; an unknown value falls back to the setting.

## How to get to it (user POV)

Run `om chat` (the workspace by default; `--no-workspace` shows no card), wide enough for the card (49 columns or more). Press ctrl+x then `.` to reach `Nerd Font icons`, then its button, or run `om config set chat.icons nerd` and restart chat. Open `/watches`.

## Driving it with control-om

1. Seed a few watches with different source kinds (`watch create … --source feed:…`, `--source x:@…`, an inbound watch).
2. Start chat with no override: `OM_TUI_ICONS= OM_LANE_PORT=<port> control-om om -- chat`, in a terminal multiplexer pane that can be read back.
3. Read the card, open `/watches`, press `2` for ALL and Enter on a watch, and capture its title line. Esc.
4. Press ctrl+x then `.` until the card reads `Nerd Font icons` (each step needs its own ctrl+x; it is the last entry, and the count moves with releases), then ctrl+x and `w`. Check `control-om om -- config get chat.icons` reads `nerd`.
5. Open the same watch page again and read the code point of the glyph before its name (private-use code points U+E000 to U+F8FF and U+F0000 and up mean nerd mode).

## Gotchas

- A terminal reader shows the Nerd Font glyphs as blanks or boxes when its font has none. Compare code points, not the rendered text.
- ctrl+x `w` acts on the entry on screen. On a fresh home the first entry is `Workspace is now the default`, so `w` there turns the workspace off and reopens plain chat, with no card.
- The card shows only while `chat.icons` is not already `nerd`. A lane that ran this once needs `config set chat.icons emoji` to show it again.
- Typing into the composer before the chord fires sends the text to the model as a message. Send ctrl+x as one key press (`ctrl+x` in herdr, `C-x` in tmux).
