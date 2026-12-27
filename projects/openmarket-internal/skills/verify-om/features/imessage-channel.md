# Text om over iMessage (Mac only)

*Source check 2026-12-28 (nightly): still not on main; the branch `daryl/imessage-channel` is at `e0a6f7b1a`, rewritten since the commit driven below. Not re-driven.*

*Verified in part: 2026-12-22, branch `daryl/imessage-channel` commit `9d645e7db` (not on main), bare lane on 18120 with a stand-in imsg and a fake model on 18121. The real imsg 0.22.1 was driven as far as its missing Full Disk Access. Pending: a real grant, the Automation prompt and a phone round trip.*

`om setup imessage` installs imsg, waits for Full Disk Access, pairs with a code the user texts to themselves, then delivers watch updates and answers in that chat.

## Sub-features

- `setup-ssh`: over SSH the real command installs imsg, says to run it on the Mac's own screen and exits 1 with `stopped_at: "access"`.
- `setup-screen`: opens Finder at imsg and the Full Disk Access pane, waits, then shows the code. A second run keeps the pairing.
- `turn`: a text to yourself gets one reply starting `[om]`; the reply's own copies start no turn.
- `ignored`: a text with no sent copy (a faked SMS) and a text in any other chat reach no model.
- `alert`: a fire from a watch set to `--send each` lands in the chat.
- `approve`: `/confirm <code>` runs a card; a wrong code is refused.
- `money`: an order card names the terminal and carries only `/deny <code>`; `/confirm` with its code is refused and the row stays pending.
- `access-lost`: `om status` reads `disconnected` with the Full Disk Access fix; a text sent meanwhile is answered on return.
- `restart`: a text sent while the daemon is down is answered after boot.
- `reset`: `om setup imessage --reset` removes the launchd job, its plist and the files.

## How to get to it (user POV)

On a Mac, run `om setup imessage` or pick iMessage in `/setup`.

## Driving it with control-om

1. Keep `OM_LANE_STATE` short: a socket path of 104 bytes or more moves to `~/.om-imsg-<hash>`.
2. Start the stand-in on the lane's socket: `packages/cli/test/fixtures/fake-imsg.ts` (`FakeImsg`), with a control door and a fake model beside it.
3. Pair by calling `connectImessage` with a stand-in `machine`, then drive `selfText`, `fakedText` and `granted`. The rig is in `dev-notes/om-imessage-channel/run-artifacts/rig/`.
4. For `setup-ssh`, run the real command on a fresh scratch root with `SSH_CONNECTION=x`, then `--reset`, then check `launchctl list | grep imsg`.

## Gotchas

- Never read `~/Library/Messages` or grant access from a session. Only the user can.
- A routine fire is held for the daily summary, so it does not show in the chat without `--send each`.
