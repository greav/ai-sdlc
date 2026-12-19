# Working through a feature

[Back to ai-sdlc](../README.md) · [Manual workflow](#manual-workflow) · [Isolated workflow with start](#isolated-workflow-with-start)

Examples use Claude Code syntax. In Codex CLI, invoke skills with `$` instead of `/`.

## Manual workflow

Call the skills directly in your current checkout. You choose the branch and when to
change sessions. No `/start` or separate integration worktree is required.

For isolation alone, run `/worktree create feat/payment-retry from develop` before
`/grill-with-docs` or `/implement`. Follow any switch instructions, then continue here.
Use `/worktree enter payment-retry` to resume and `/worktree exit` to leave it intact.
With no arguments, `/worktree` lists checkouts. See the [operations](../skills/core/worktree/SKILL.md).

```
idea → Shape → Build → Review → [Follow-up] → Finish → merged PR
```

For the Full route, start each stage in a fresh session using the files from the previous
stage. Follow-up is optional. For a single change, you can design and build in one session.

### 1. Choose a route

| The task is…                                                          | Route            | What you do                                                                   |
| --------------------------------------------------------------------- | ---------------- | ----------------------------------------------------------------------------- |
| a small fix: you can say what should happen in one sentence           | **Just ask**     | ask the agent directly without a skill or plan                                 |
| one coherent outcome you can implement in one pass                    | **Short**        | `/grill-with-docs` if needed, then `/implement`, review and `/ship`             |
| outcomes worth splitting or too much for one pass                      | **Full**         | the five stages below                                                         |
| an idea `/grill-with-docs` could not settle in one session            | **Wayfinder**    | `/wayfinder` first, then the Full route                                       |
| a bug you cannot explain: something breaks, fails or is slow          | **Bug**          | `/diagnosing-bugs` on a branch, then a review and `/ship`                     |
| code that works but is hard to change                                 | **Architecture** | `/improve-codebase-architecture`, then the Short or the Full route            |

Use `/grill-with-docs` for open design choices. Skip the interview when requirements are settled.

- The task is one piece of work → run `/implement`. This is the Short route.
- The task needs a split → run `/to-spec`. This is the Full route.
- The interview does not fit in the session, or question after question needs reading or a prototype to
  answer → run `/handoff the next session charts a /wayfinder map`, then start the Wayfinder route from
  the file it writes. This is the Wayfinder route, and it is rare.

**Check assumptions before choosing a solution.** Clarify the goal first if it determines what to test.

- `/research <the question>` reads the sources and leaves a file with what it found, for the interview to
  use. It needs web access.
- `/prototype <the question>` requires your consent and builds something throwaway to try, when the question is how it should
  behave or look.
- To learn whether a system call or an API works at all, ask the agent for a throwaway script on a branch
  of its own. No skill is needed.

For `/code-review`, use the branch the PR will merge into as `<target-branch>`. For a smaller review,
you can give a commit or tag instead.

### 2. The Short route

If design questions remain, run both commands in the same session. The second creates the
branch before editing. If you already have a feature branch, name it instead.

```
/grill-with-docs <what you want>
```

```
/implement on a new branch <type>/<slug> from <target-branch>. Run project checks. Do not publish.
```

After the commit, run `/code-review <target-branch>` in a new session and address the findings.
Skip review only when project rules exempt this change. Then follow Stage 5 below.

### 3. The Full route

**Stage 1 — Shape.** Stay in the same session until the tickets and plan are written.
Then run `/clear` to start Build with a fresh context.

```
/grill-with-docs <what you want, not how to build it>
/to-spec
/to-tickets Follow docs/agents/issue-tracker.md. Propose models and test boundaries with the split.
After approval, write local tickets only and update PLAN.md. Preserve existing progress and decisions.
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

**Stage 2 — Build.** Choose one of the two prompts below. Check the branch and target
in `PLAN.md`. If another session uses this checkout, use a separate worktree for the build.

**One ticket at a time.** Prefer this for critical work or overlapping edits. Start a fresh
session on the ticket's assigned model when available. Paste the same prompt for each ticket.

```
/implement the next ready ticket from @.scratch/<slug>/PLAN.md and update the plan.
Use the branch named in the plan. For a new branch, fetch the target if remote and branch from its latest verified tip.
On branch creation, commit relevant GLOSSARY.md and docs/adr/ changes unless private or ignored.
Follow docs/agents/issue-tracker.md and the ticket's approved test boundaries. Run project checks.
Leave outstanding manual checks unticked. Do not publish.
```

After each ticket, check progress in `PLAN.md` and run `/clear` before the next ready ticket.
If only manual checks remain, complete them before shipping.

- If the session went badly, run `/retro` before `/clear`.
- If a test fails and the agent cannot explain it after one or two attempts, run
  `/diagnosing-bugs` in the same session.

**Building every ticket in one run.** Use this when at least two ready tickets are independent,
the CLI can isolate workers and no workers are already active.
The coordinator can stay in your current checkout. Use Opus for coordination
and review where configured and available.

```
/implement-spec @.scratch/<slug>/spec.md
Use the branch and models in @.scratch/<slug>/PLAN.md.
Reuse the integration branch. For a new plan, create it from the latest verified target if needed.
On resume, verify prior work against Git. Pause disputed work. Stop dispatch if workers are active.
Dispatch only ready todo tickets. Preserve completed work and pending manual checks.
Pause work affected by open decisions or contrary evidence. Verify the original outcome before claiming success.
Run independent tickets in parallel. Pass each worker its approved test boundaries.
Use the worktree skill to prepare and check workers at the integration tip without switching the coordinator.
Verify worker branches and starting commits against the integration tip. Stop on mismatch. Never reset.
Only the coordinator updates PLAN.md, glossary and ADRs. Workers report proposed changes.
Verify merged work before marking tickets done.
Leave manual checks unticked and list them at the end.
Fix only clear defects in the final review. Leave decisions to me.
Run project checks. Do not push, create a PR, change PR state, close external issues or invoke ship.
```

If a model is unavailable, use the coordinator's model.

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
- Review any further changes. Consider `/retro` after fixing a recurring problem, a systemic
  issue or a major defect missed during implementation.

`/retro` looks at one session and proposes changes around the code, not to it: a check, a rule for the
reviewer, a pointer to a file. It changes nothing until you pick a proposal. Drop any proposal you cannot
trace to a moment in that session.

Run it in the session where the problem happened. If you already ran `/clear`, start a new session and ask
`/retro` to look at the previous one: it reads that session's log.

**Stage 4 — Follow-up.** Only when you want something changed. A new session.

```
Make <change> and update @.scratch/<slug>/PLAN.md.
```

- Without a plan, use `Make <change> on the current feature branch.`
- For a planned feature, add a new ticket for a change that needs its own tests and build it as in Stage 2.
- If the change alters behaviour, review it in a new session. Give `/code-review` the commit before the
  change, and it checks only what came after:

```
/code-review <commit-before-the-change> spec: @.scratch/<slug>/spec.md
```

**Stage 5 — Finish.**

1. Run `/ship` on the feature branch to check the change, push and create or update the PR.
2. Merge the PR yourself according to project policy.
3. Run `/cleanup` on the feature branch or `/cleanup <slug>` from the default branch.
   Check the preview, including any remote branch deletion. After confirmation, a manual
   build in the main checkout returns to the default branch and updates it when safe.

### 4. When the plan changes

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
- While the handoff references this feature’s spec or plan, `/cleanup` keeps the whole task
  folder. It can still remove the branch and a separate worktree if the folder stays safe.

### 5. The Wayfinder route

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
- **Save a prototype before `/cleanup`.** Git ignores `prototypes/`. Move unique files out
  of the worktree or commit them on a separate branch before removing it.

### 6. The Bug route

For diagnosis alone, ask the agent to investigate and stop before editing the product.
If the cause is confirmed, use Just ask for a low-risk edit or `/implement` for a larger fix.
Inside a ticket, stay on its branch and resume the ticket after diagnosis.

For a standalone bug with an unknown cause that you want fixed:

1. Create `fix/<slug>` from the intended target or reuse the existing fix branch.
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

### 7. Improving the architecture

Run it between features, not inside one: every few features, when `/diagnosing-bugs` found no place for
a test, or when `/retro` keeps pointing at the same part of the code.

1. `/improve-codebase-architecture <the area, if you know it>`
1. Read the report it opens in the browser, pick one candidate, and answer its interview.
1. Continue in the same session with `/implement` for one change or `/to-spec` for several.
   Reuse the task branch or create `refactor/<slug>` when implementation begins.

- **Without an area, it looks at the code that changed most** in the recent commits.
- **The report is written to the temp folder**, not to the project. Each candidate has the files, the
  problem, the change, a before and after diagram and how strongly it recommends it.
- **The interview updates `GLOSSARY.md`.** A candidate you reject for a lasting reason can become an ADR,
  so the next run does not suggest it again.

### 8. Six habits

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

### 9. Work for later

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
- **Taking an item on.** Start from its file, for example
  `/grill-with-docs @.scratch/backlog/<slug>.md`. When creating or adopting the first
  work branch, recheck `Taken by` and set it to the stable plan slug. A read-only
  investigation leaves it free. Keep the claim while paused.
- **After the merge.** `/cleanup` proposes deleting resolved items and releasing unfinished
  claims. It asks about unclear outcomes before showing the preview.

Like the rest of `.scratch/`, the backlog is ignored by git: it lives only on this machine.

## Isolated workflow with start

Use `/start` to work on one task per session while keeping the main checkout available.
The agent checks for existing work, chooses a route and prepares or reuses a worktree
when edits are needed. You can also plan manually and switch to this workflow at Build.

### Choose a task

See the [four example requests](../README.md#start-or-resume-one-task). For a small,
obvious edit, `/start` can check and commit the change directly. For a ready feature,
it prepares the checkout and gives you the next manual command.

`/start next` recommends the first eligible backlog item and stops. Use `/start B287` to
take the suggested item. Resume by an unambiguous task slug such as `/start export` for
`.scratch/export/`, or supply an issue key, URL, spec, ticket or investigation.

A bare reference to an unexplained bug stops after diagnosis. Say what should happen
after investigation. Manual commands, tracker approvals and publication still require your action.

After `/start B287 diagnosis only`, reply “Fix it” here or use `/start B287 fix` in a
later session. For a standalone fix completed during diagnosis or through Direct, the agent
checks and commits the fix unless you request otherwise or project rules prevent it.

### Move to the prepared checkout

Project rules determine the worktree location. Otherwise `/start` uses `.claude/worktrees/<slug>/`
across CLIs. Claude Code asks for permission to enter a worktree outside `.claude/worktrees/`.

Start in the main checkout if that's where the skills are installed. If the session cannot
switch automatically, use the suggested `/cd <absolute-worktree>` where supported. If the
switch fails or skills are missing, launch the CLI in the prepared tree with
`codex -C '<absolute-worktree>'` or `cd '<absolute-worktree>' && claude`.

For Short, use the supplied prompt in the same session if already in the prepared worktree.
For Full, start with fresh context there.
Verify the initial root and branch before editing or switching. Bind the issue immediately before the first
action that requires it under project rules. No second `/start` is needed.

### Build an approved plan

If you planned in the main checkout, hand over the existing plan.

```
/start @.scratch/export/PLAN.md
```

If you're already in the prepared worktree, ask `/what-next` for the tailored prompt.
Choose `/implement` for one ticket or `/implement-spec` for independent tickets.
The coordinator reuses the verified integration branch and worktree. Each worker checks
its own branch, base and access to the shared inputs before editing.

### Resume work

After a pause use `/start B287` or the same plan path. If the diagnosis still holds,
a bare ID shows the findings and offers a fix. Use `/start B287 fix` to request it.
If the task branch is already open in the main checkout, choose whether to continue
there or move the branch to a separate worktree. For interrupted work, identify the
edits you want to resume and make sure the previous session has stopped.

The agent checks the existing branch, worktree and PR. Claims and plans live in shared `.scratch/` with a stable folder
per task. One task covers one repository. External issues use the project's integration.
An issue alone creates no backlog item. If lookup fails, gated work waits for verification.

### Review, ship and clean up

1. Review the committed changes against the actual target in a fresh session when required.
   An earlier review may have missed uncommitted changes.
2. Run `/ship` from the feature worktree to check and push the change and create or update its PR.
   Merge it yourself according to project rules.
3. Run `/cleanup` in the feature worktree or `/cleanup B287` from the main checkout.
   Leave the worktree before removal. Check the preview and confirm the intended actions.
   Removing a separate worktree leaves the main checkout on its current branch without a pull.

Customize routes in `docs/agents/routing.md` and implementation prompts in
`docs/agents/build-prompts.md`. Decline an installer diff to retain your edits.
