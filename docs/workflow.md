# Working through a feature

[Back to ai-sdlc](../README.md) · [Start and resume](../README.md#start-or-resume-one-task)

These examples use Claude Code syntax. Use the active CLI's native prompts from
`docs/agents/routing.md`. You can call specialist skills directly. When using `/start`,
keep working in its verified checkout and follow the handoff for the next manual step.

## 1. Choose a route

| The task is…                                                          | Route            | What you do                                                                   |
| --------------------------------------------------------------------- | ---------------- | ----------------------------------------------------------------------------- |
| a small fix: you can say what should happen in one sentence           | **Direct**       | `/start` isolates, checks and commits an obvious low-risk change                                            |
| one piece of work with a design choice in it (a new table, a new API) | **Short**        | `/grill-with-docs`, then `/implement`, review and `/ship` |
| several pieces, each testable on its own                              | **Full**         | the five stages below                                                         |
| an idea `/grill-with-docs` could not settle in one session            | **Wayfinder**    | `/wayfinder` first, then the Full route                                       |
| a bug you cannot explain: something breaks, fails or is slow          | **Bug**          | `/diagnosing-bugs` on a branch, then a review and `/ship`                     |
| code that works but is hard to change                                 | **Architecture** | `/improve-codebase-architecture`, then the Short or the Full route            |

Use `/grill-with-docs` for design decisions that need documentation. After the interview, choose by scope.

- The task is one piece of work → run `/implement`. This is the Short route.
- The task is several pieces → run `/to-spec`. This is the Full route.
- The interview does not fit in the session, or question after question needs reading or a prototype to
  answer → run `/handoff the next session charts a /wayfinder map`, then start the Wayfinder route from
  the file it writes. This is the Wayfinder route, and it is rare.

**When a fact is missing, find it out before the interview.** An interview settles what you want; it
cannot tell you what an API allows or whether an approach works.

- `/research <the question>` reads the sources and leaves a file with what it found, for the interview to
  use. It needs web access.
- `/prototype <the question>` requires your consent and builds something throwaway to try, when the question is how it should
  behave or look.
- To learn whether a system call or an API works at all, ask the agent for a throwaway script on a branch
  of its own. No skill is needed.

For `/code-review`, use the branch the PR will merge into as `<target-branch>`. For a smaller review,
you can give a commit or tag instead.

## 2. The Short route

When invoking the specialist skills directly, you can keep the interview and implementation
in one session. With `/start`, take the implementation prompt to a fresh session in the verified
feature checkout.

1. `/grill-with-docs <what you want>`
1. `/implement <agreed change> on <prepared branch>`
1. After the commit, run `/code-review <target-branch>` in a new session and address the findings.
   Skip review only when project rules exempt this change. The built-in review can miss
   uncommitted work.
1. `/ship`, merge the PR, `/cleanup` — the same as Stage 5 of the Full route.

## 3. The Full route

**Stage 1 — Shape.** Decide what to build. One session; do not `/clear` inside it.

```
/grill-with-docs <what you want, not how to build it>
/to-spec
/to-tickets Propose models and test boundaries with the split. Follow docs/agents/issue-tracker.md for tickets and PLAN.md.
/clear
```

- Review the split, dependencies and test boundaries together. Each ticket that needs tests
  records the approved public interface and coverage under **Verification**. For example,
  an export API test can check document text while leaving visual layout untested.
  Workers reuse approved decisions and ask about missing or changed boundaries before testing.
- The list of tickets comes with a model for each: Sonnet by default, Opus for a ticket that is hard to
  get right. Change it when you approve the list; it goes into `PLAN.md`.
- You get `GLOSSARY.md` and ADRs — in git, unless the flow is personal in this project — and three kinds
  of file in `.scratch/<slug>/`:

```
spec.md              what is being built, as a whole — changed only after a new interview
issues/NN-<slug>.md  the pieces it was cut into — one ticket per file
PLAN.md              which pieces are done and which is next — updated after every ticket
```

**Stage 2 — Build.** If you planned outside a prepared worktree, use
`/start @.scratch/<slug>/PLAN.md` to prepare one. Otherwise open a fresh session there.
Use `/what-next` for the full prompt tailored to your plan. Verify the checkout and branch
after any restart or context reset.

- Run `/implement` for one ready ticket at a time, especially for critical or overlapping work.
  Use its assigned model if available. Update progress after integration and verification.
- For independent tickets, run `/implement-spec` with the full prompt only if the harness
  supports isolated workers. Reuse the integration tree. Only the coordinator updates the
  plan. Keep manual checks unticked and continue other eligible work.
  Approval of test coverage does not grant shell access. For unattended runs, verify
  workers can run the project checks in their assigned directories. If blocked, resume
  in the existing trees with the required permissions.
- Use Opus for coordination and review where configured and available. Fall back to the
  coordinator's model if a requested model is unavailable. Keep publication separate.

**Stage 3 — Review.** Check the whole feature. A new session.

```
/code-review <target-branch> spec: @.scratch/<slug>/spec.md, already decided: the Notes in @.scratch/<slug>/PLAN.md
<ask the agent to fix what the review found>
```

- Use `/model opus` first if available in Claude Code.
- Check `git status --short` for missing files before review. The pinned `/implement` calls `code-review`
  before committing. Its default `git diff <base>...HEAD` only shows committed changes. Even a nonempty
  diff can cover just the earlier tickets. Review the whole branch after the last ticket is committed.
- The Notes in `PLAN.md` hold the deviations already decided during Build. Naming them keeps the review
  from raising them again.
- The review will list findings that are yours to decide. Ask the agent to fix only the rest.
- If the review found real problems, run `/retro` after the fixes. Skip it when the review is clean.

`/retro` looks at one session and proposes changes around the code, not to it: a check, a rule for the
reviewer, a pointer to a file. It changes nothing until you pick a proposal. Drop any proposal you cannot
trace to a moment in that session.

Run it in the session where the problem happened. If you already ran `/clear`, start a new session and ask
`/retro` to look at the previous one: it reads that session's log.

**Stage 4 — Follow-up.** Only when you want something changed. A new session.

```
I just implemented @.scratch/<slug>/PLAN.md. One last change I need: … Note it in PLAN.md.
```

- A change that needs its own tests is a new ticket: add it to `PLAN.md` and build it as in Stage 2.
- If the change alters behaviour, review it in a new session. Give `/code-review` the commit before the
  change, and it checks only what came after:

```
/code-review <commit-before-the-change>, spec: @.scratch/<slug>/spec.md
```

**Stage 5 — Finish.**

```
/ship          run project checks, review durable decisions, push and create or update the PR
<merge the PR according to the project's merge policy>
/cleanup       inspect one merged task, preview removals and wait for confirmation
```

## 4. When the plan changes

**Changing the plan midway.** New ideas come up while tickets are being built. The plan is files, so
changing it is editing them; the next Build session picks the change up from `PLAN.md`.

| The idea is…                                   | Do this                                                                 |
| ---------------------------------------------- | ----------------------------------------------------------------------- |
| a detail of a ticket not started yet           | edit that ticket's file and add a line to the Notes in `PLAN.md`        |
| another piece of work for this feature         | add a ticket: a new file in `issues/` and a row in `PLAN.md`            |
| a change to a ticket already done              | add a new ticket that changes it; leave the done one as it is           |
| a different idea of what is being built        | a new session with `/grill-with-docs`, given the spec and the plan; then update the spec and the tickets not started |
| a better approach to something that works      | finish this one first; try the approach as an experiment, then make it the next feature |
| a separate feature                             | keep it out of this plan: hand it over (below) and finish this one      |

To add a ticket, ask in a new session:

```
Add a ticket to @.scratch/<slug>/PLAN.md: <the idea>. Write its file in issues/ like the others and add its row.
```

- **Change only tickets that are still `todo`.** A session may be building the others.
- **Write every change of intent down**: a small one in the Notes, a large one in the spec. The review
  compares the code with the spec and reports anything else as not asked for.
- **Decide behaviour in an interview, not by editing a ticket.** The interview asks about consequences
  you did not think of.
- **Answer the agent's questions in the session that asked them.** A build can end with questions for
  you. Only that session knows where each came from, so answer there and have it write the answers down:
  in the Notes, in the spec if behaviour changes, as a new ticket if there is work to do. Build those
  tickets in a new session.

**Trying another approach is an experiment, not a spec.** A spec records decisions already made. To learn
whether a new approach beats the one already built:

1. Name the question and the measure before you start.
2. Try it in throwaway code, in a new session, outside the feature's branch.
3. Have the numbers and the conclusion written into a file.
4. If the answer is worth building, go on to `/grill-with-docs` and a spec.

**Starting the next feature from this one.** In the session that knows the idea:

```
/handoff a new feature: <the idea>
```

- Move the file it writes into `.scratch/`.
- Start the new feature in a new session with that file and `/grill-with-docs`. It gets a folder and a
  branch of its own.
- The handoff points to this feature's spec and plan. `/cleanup` preserves referenced records
  and stops if removal would break a link.

## 5. The Wayfinder route

1. Start the map. With no interview yet, run `/wayfinder <the idea>`. From an interview that outgrew its
   session:

   ```
   /handoff the next session charts a /wayfinder map
   <move the file it writes into .scratch/>
   /clear
   /wayfinder @.scratch/<file>
   ```

   Either way it asks what the work should end in, then writes the **map**: a file listing the questions
   that must be answered before anything is built. `/clear`.
1. `/wayfinder @.scratch/<slug>/map.md` — it picks the next open question, works through it with you
   and writes the answer into the files. One question per session: `/clear`, then the same command again,
   until no question is left.
1. Run Stage 1 of the Full route, starting with `/to-spec @.scratch/<slug>/map.md` instead of
   `/grill-with-docs`.

The map and the feature share one folder. Stage 1 adds the spec, the build tickets and the plan to it:

```
.scratch/<slug>/
  map.md               the goal, the decisions made so far, what is still unclear
  issues/NN-<slug>.md  one question per file; build tickets come later, numbered after the questions
  prototypes/          what was built to answer a question
```

- **Keep the goal small.** When `/wayfinder` asks what the work should end in, name one piece that ends in
  a single merged PR ("users can create and delete decks"), not the whole product. Once it is merged, run
  `/wayfinder` again for the next piece: each piece gets its own map.
- **`/wayfinder` decides; it does not write product code.** A question that reads "build X" belongs to
  Build.
- **A question that needs reading is answered by a subagent**, as soon as the map is written. It needs web
  access. Its findings land on a branch `research/<name>`, in a separate worktree.
  The branch is pushed and never merged: keep it if you want the findings, and delete the working copy.
- **Save a prototype before `/cleanup`.** It sits in `prototypes/`, which git ignores, and goes with the
  folder. Commit it to a branch if you want to keep it.

## 6. The Bug route

For diagnosis only, use `/start B42 diagnosis only` and stop with the findings. For a full fix,
use `/start B42 fix the bug`. To run the specialist directly, follow these steps.

1. Prepare an isolated fix branch.
1. `/diagnosing-bugs <what you did, what you expected, what happened>`
1. In the same session, once the original scenario passes, ask the agent to finish the fix.

   ```
   Run the project's required checks. If they pass, commit only the changes for this fix.
   Explain the root cause in the commit message.
   ```

1. After the commit, run `/code-review <target-branch>` in a new session and address the findings.
   Skip review only when project rules exempt this fix.
1. `/ship`, merge the PR, `/cleanup`. Without a `.scratch/` folder they skip the plan's steps.

- **First it builds a command that shows the bug**: a test or a script that fails on it. It does not
  guess at the cause before that command fails. If it cannot build one, it stops and asks for what it
  needs: access to where the bug happens, a log, a recording. Give it that.
- **It shows three to five guesses before testing them.** Cross out the ones you know are wrong. If you
  are away, it goes on with its own order.
- **Verify the regression test fails before the fix and passes afterwards.** If no test can reproduce
  the real failure, record that limitation and how you verified the original scenario.
- **If the fix changes what the product does**, stop and start the Short route with `/grill-with-docs`:
  that is a decision, not a fix.
- **If it reports that no test can reach the bug where it happens**, the design is in the way. Run
  `/improve-codebase-architecture` on that area later.

## 7. Improving the architecture

Run it between features, not inside one: every few features, when `/diagnosing-bugs` found no place for
a test, or when `/retro` keeps pointing at the same part of the code.

1. `/improve-codebase-architecture <the area, if you know it>`
1. Read the report it opens in the browser, pick one candidate, and answer its interview.
1. For several pieces of work, use `/to-spec`. For one, use
   `/implement <agreed change> on <prepared refactor branch>`. Direct specialist use can continue
   in the same session. With `/start`, begin implementation in a fresh session in the verified
   refactor checkout.

- **Without an area, it looks at the code that changed most** in the recent commits.
- **The report is written to the temp folder**, not to the project. Each candidate has the files, the
  problem, the change, a before and after diagram and how strongly it recommends it.
- **The interview updates `GLOSSARY.md`.** A candidate you reject for a lasting reason can become an ADR,
  so the next run does not suggest it again.

## 8. Six habits

- **Not sure what comes next? Type `/what-next`**, or ask "what next?". It reads the session, the branch and
  `.scratch/`, and answers with the command and prompt to type and whether to start a new session first.
  It runs nothing itself.
- **A new session lacks something? Put it in a file.** Add it to the Notes in `PLAN.md`, to the glossary
  or to an ADR. Do not paste the old chat.
- **Start a new session early** when the agent forgets something already agreed, when you correct it
  twice on the same point, or when the context was compacted automatically.
- **Keep the scratch folder stable.** The plan identifies the repository and branch, so a
  branch rename or a later tracker link leaves its scratch folder and claims intact.
- **Use `/handoff` only when work has to move somewhere else**: to a prototype in another folder, to a
  second session for a side problem found mid-ticket, to a `/wayfinder` session when an interview outgrew
  its own, or to the next feature. Stages already hand over through files. It writes its file to the temp
  folder, so move it into `.scratch/` if the next session does not start right away.
- **An answer you cannot follow? Type `/wait-what`.** The agent says it again in simple words, with
  context and the glossary's terms. Do it before you answer a question you did not understand: an answer
  given on a guess becomes a decision.

## 9. Work for later

An idea, a bug or a task that comes up during a feature but is not in its plan goes to the backlog, not
into the current branch. So does an idea of your own that you are not taking on yet.

```
.scratch/backlog/BACKLOG.md    the list: number, priority, one line per item
.scratch/backlog/<slug>.md     one item: what, where it came from, what blocks it, when it is done
```

- **Adding an item.** Say "put it in the backlog". The agent also offers it itself when it finds such work:
  `CLAUDE.md` tells it to.
- **Adding an idea of your own.** Say "put it in the backlog: <the idea>". An idea not thought through
  yet needs only its title and what you want; `/grill-with-docs` settles the rest when you take it on.
- **Choosing what is next.** Say "B42 is high priority", or "low". The next item is the first `high`
  that is neither blocked nor claimed, then the first eligible unmarked one. The agent never sets a priority itself.
- **Referring to an item.** By its number: "take B42". A number is never reused.
- **Similar items.** Before adding one, the agent looks for the same work and adds to it instead; items
  that are close get each other's number in `Related:`, and taking one on asks about the others.
- **Taking an item on.** Use `/start B42`. Even for direct specialist commands, recheck
  `Taken by` and set it to the stable plan slug when adopting the first branch. A read-only
  investigation leaves it free. Keep the claim while paused.
- **After the merge.** `/cleanup` asks whether the work finished each item it took on, and deletes the
  finished ones.

Like the rest of `.scratch/`, the backlog is ignored by git: it lives only on this machine.
