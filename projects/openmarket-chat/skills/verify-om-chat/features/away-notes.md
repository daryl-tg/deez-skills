# Away notes

In an **Off-days** channel, a post such as "off until Friday" becomes an away
note. The app then shows who is away where it matters: under the post, in the
member list, on the profile card, in the `@` list and above the message box.

This is not the **Away** agent that answers your direct messages. That one is in
[om-and-agents.md](om-and-agents.md).

## Sub-features

- **A line under the post** (`AwayNoteLine.tsx`): "Away 29 Dec to 1 Jan, ok if
  urgent", "WFH today", or "Replaced by a later post".
- **A question when the post is unclear**: "Are you away on Fri 8 Jan?" with
  **Yes, away** and **No**, or "Are you away?" with **Set days**. Only the person
  and the managers see it. A manager may answer for someone else: "Is mira away
  10 to 11 Jan?".
- **Change** opens the **Away** editor (`AwayNoteEditor.tsx`): first day, last
  day, **Ok if urgent**, **Save**, **Remove**.
- **The away card** above the message box (`AwayTagCard.tsx`) when you tag someone
  who is away, or write to them in a DM. It never blocks sending.
- **Roles**: tagging a role says "1 of 2 in traders is away" and "Not away: dax".
  Pressing a name tags that person instead.
- **The `@` list**, in the message box and in an edit, says who is away.
- **The member list** has an **Away** section, soonest back first.
- **The profile card** shows this note and the next, with a link to the post.
- **Channel type: Off-days** in Channel Settings, offered only when the server
  can read away notes. Its text says the posts are read by Jev, an outside
  service, without names.

## How to get to it (user POV)

Say in the off-days channel when you are away. A line appears under your post. If
the app is not sure, it asks you. Press **Change** to fix the days.

Tag someone who is away and a card tells you when they are back. Press Escape or
**Dismiss** to close it. Press the card to open their profile.

## Driving it with control-om-chat

Both hosts, with no scene. `run-artifacts/vomc-tools/init/away-notes-seed.js`
builds the app's real `AwayNotesStore` over a scripted `/away-notes` answer:

```bash
control-om-chat doctor
# init scripts: people, shim, mount-helper, channel-kinds, away-notes-seed
agent-browser open "$(control-om-chat url 'tools/visual/shell-fixture.html?view=room&alerts=quiet')"
agent-browser eval '(()=>__seedAway())()'   # seven posts, 7001 to 7007
agent-browser eval '(()=>__boot())()'       # starts the store
#   __lines() lists each [data-away-note]; __calls lists the requests
```

- **Answers**: **Yes, away** sends `PATCH .../7002` with both days. **No** sends
  `DELETE .../7004`.
- **The editor** refuses a last day before the first ("The last day is before the
  first day"). Over a work-from-home note it says "Saving replaces WFH today."
- **A refused change** steps back and toasts: 403 "You cannot change this away
  note.", 404 "This away note is no longer there.", 500 "The away note was not
  saved. Try again."
- **A plain member** sees no question about someone else and no **Change** on
  other people's notes. A server without the route shows no lines at all.
- **The away card and the role line** need real user ids. Run `__realIds()` after
  the seed. A tag only becomes a link for a 24-digit id, and the fixture's
  `u-ana` is not one. The role line also needs `isAppAccount`, `roleByRefId` and
  `memberRoleIds` stubbed.
- **Dismiss** lasts for that draft. Emptying the box forgets it.
- **The member list** needs `&panel=members`.

Recipes: `run-artifacts/vomc-tools/steps-n1229e.txt`.

## Gotchas

- **Both fixtures fake away people.** They leave `session.awayNotes` as a truthy
  stand-in, so every member can land in **Away** and every profile can say "Away
  now". Set it to `null` (the `channel-kinds` init does) unless you seed a store.
- With the card showing, **Shift+Tab** goes into the card first, and Escape in
  the message box closes the card before it cancels a reply.
- `/chat/` cannot show the role line, the edit box's list or the profile card's
  note: its fixture has no role pick, no `beginEdit` and no `openProfileCard`.
- The store and its reader (Jev) were not reached. What a given post turns into is
  decided there and is not proved.

### Verification record

**Last verified:** 2026-12-29 (nightly maintenance, first pass). **Product commit:** `d311d7da` (GitLab origin/main; rooms-client 0.131.0, built from its release commit). **Scope:** Both hosts: the lines, the answers, the editor, refusals, the plain member and the old server, the tag card, the DM card, the `@` list, the member list and **Off-days** as a channel type. `/rooms/` only: the role line and its swap, the edit box's list and the profile card. **Limitations:** scripted `/away-notes` answers; no relay. Evidence: `http://127.0.0.1:8098/vomc-nightly-20261229/r1/`.
