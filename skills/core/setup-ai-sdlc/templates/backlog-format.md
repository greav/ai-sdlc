## Backlog

Work found along the way that no feature's plan covers — an idea, a bug, a task — waits in
`.scratch/backlog/` until the user takes it on: one file per item, plus the index
`.scratch/backlog/BACKLOG.md`. `.scratch/` is ignored by git, so the backlog lives only on this machine.

An item is `.scratch/backlog/<slug>.md`; look up its number, such as `B42`, in the index. The tickets a
feature cuts from it get numbers of their own. Write it so a session that never saw the work it came from
can act on it:

```markdown
# <What is wrong, or what should become possible, in the glossary's terms>

**What:** what happens now, what should happen, and the evidence: where it shows, how to reproduce it.

**From:** the feature, review or conversation it came from, and the date.

**Blocked by:** what must happen first, or None.

**Related:** the numbers of items close to this one, such as `B12, B40`; leave the line out when there are none.

- [ ] Acceptance criterion
```

The user's own idea, not yet thought through, needs only the title, **What:** — what they want and why,
in their words — and **From:** `idea, <date>`. Leave out **Blocked by:** and the criteria rather than
guess them: the interview that takes the idea on settles them.

The index lists every item. Skip blocked or claimed items. Choose the first eligible `high` row,
otherwise the first eligible `—` row. A `low` row waits until the user asks for it. The first item added
creates the index:

```markdown
# Backlog

Next number: B2

| #  | Item                | Priority | What                   | Taken by |
| -- | ------------------- | -------- | ---------------------- | -------- |
| B1 | [<slug>](<slug>.md) | —        | <one line: what it is> | —        |
```

### How to keep the backlog

- Add, take on or remove an item and its row in the same step: no file without a row, no row without a
  file. A new row goes at the bottom unless the user places it.
- A new item gets the number `Next number` names, and the line goes up by one. A number stays with its
  item and is never given again, even after the item is deleted.
- Priority is `high`, `low` or `—`. A new item gets `—`; set `high` or `low` only when the user says so,
  never on your own judgment. Within one priority, the order of the rows is the user's.
- Before adding an item, look for one about the same thing. The same work: add the finding under that
  item's `## Comments` instead. Close but different: add each one's number to the other's `Related:`.
- Detail lives in the item's file; the row holds only the number, the link, the priority and one line.
- Before taking an item, name its Related items and ask which to include, if any. Keep independent
  outcomes separate. When creating or adopting the first work branch, including for diagnosis,
  re-read the index and check for competing claims. Set `Taken by` on each agreed row to the
  stable plan slug and record its ID in that plan. This applies to direct skill use too.
  Verify the claim on resume. Never overwrite another claim. Keep it through pauses, branch
  renames and late issue binding. Reading and saved findings alone leave an item unclaimed.
  During confirmed cleanup remove resolved items with their rows and release unfinished ones to `—`.
- Record confirmed external IDs on existing items and plans using `External issue:` or the project's
  field. Never copy descriptions or create a backlog entry just because an issue exists.
- An item the user drops is deleted with its row.
- A new finding about an item goes under a `## Comments` heading at the bottom of its file, dated.
- An index without the `#` or `Priority` column, or with a `From` column, comes from an earlier version:
  bring it to the shape above in one step. Number the rows from the top and set `Next number`. Give every
  row `—`, except where its What says the user called it high or low priority: move that into the
  column. Drop the `From` column; each item's file keeps its own **From:**.
