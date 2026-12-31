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

Keep one session through design and planning. Use fresh context for a new plan ticket,
a coordinated build or a manual review. Switching worktrees alone needs no reset.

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

For manual `/code-review`, use the verified PR target (for example, `origin/develop`)
or the last reviewed ancestor for a focused follow-up. After a rebase or squash,
verify equivalent changes before reusing coverage. A new SHA alone needs no new review.

### 2. The Short route

If needed, run `/grill-with-docs <what you want>`, then `/implement` in the same session.
For the project build rules use the following prompt. For an existing branch replace
the creation line with `Reuse <branch>. Target <target-branch>.`

```
/implement <agreed change>
Read and follow @docs/agents/build.md in full before work. Stop if unavailable.
Project rules override conflicting skill defaults.
Create <type>/<slug> from <target-branch>. Do not reset or publish.
```

After the commit, follow Stage 3 for review and Stage 5 to finish.

### 3. The Full route

**Stage 1 — Shape.** Stay in the same session until the tickets and plan are written.
Optionally ask `/what-next` for a tailored prompt before `/clear`. Save any missing
decisions first. Skip clearing if the session is already fresh.

```
/grill-with-docs <what you want, not how to build it>
/to-spec
/to-tickets Follow docs/agents/issue-tracker.md. Propose models and test boundaries with the split.
After approval, write local tickets only and update PLAN.md. Preserve existing progress and decisions.
```

- Review the split, dependencies and test boundaries together. Each ticket that needs tests
  records the approved public interface and coverage under **Verification**. For example,
  an export API test can check document text while leaving visual layout untested.
  Approve missing or changed test boundaries before starting the affected ticket.
- The plan suggests Sonnet for ordinary workers and Opus for difficult ones, even when
  planning in another CLI. Manual work stays on your current model.
- You get `GLOSSARY.md` and ADRs — in git, unless the flow is personal in this project — and three kinds
  of file in `.scratch/<slug>/`:

```
spec.md              what is being built, as a whole — changed only after a new interview
issues/NN-<slug>.md  the pieces it was cut into — one ticket per file
PLAN.md              which pieces are done and which is next — updated after every ticket
```

**Stage 2 — Build.** Check the branch and target in `PLAN.md`. For a new branch replace
the reuse line with the creation instruction above. For a prepared worktree add
`First verify initial root <absolute-path> and branch <branch>. Stop on mismatch before switching, editing or delegating.`
immediately after the command. Leave occupied checkouts alone.

**One ticket at a time.** Prefer this for critical or overlapping changes. Start each
new ticket with fresh context. Keep the session for fixes or interrupted work.

```
/implement @.scratch/<slug>/issues/<ticket>.md
Read and follow @docs/agents/build.md in full before work. Stop if unavailable.
Project rules override conflicting skill defaults.
Reuse <branch>. Target <target>. Update @.scratch/<slug>/PLAN.md. Do not reset or publish.
```

**Building every ticket in one run.** Prefer this for independent ready tickets with
isolated workers. Prefer Opus for coordination where available. Workers use assigned
models when available and leave merges to the coordinator. After successful review,
the coordinator removes safe temporary workers created in this run. The task checkout
stays available for feedback.

```
/implement-spec @.scratch/<slug>/spec.md
Read and follow @docs/agents/build.md in full before work. Stop if unavailable.
Project rules override conflicting skill defaults.
Reuse <branch> for integration. Target <target>. Do not reset, push or open a PR.
```

When implementation finishes or hits a blocker, the agent summarizes what changed,
whether the whole task is ready to ship and what to do next. Use `/task-status`
for a fresh read-only assessment later.

For an interrupted build, use `/what-next` to inspect progress or `/start <slug>` to resume.
Preserve worker branches, local edits and evidence until reconciled. A ticket is done
when integrated on the feature branch and verified. Complete outstanding manual checks
before shipping.

**Stage 3 — Review.** By default, `/start` and builds using `docs/agents/build.md`
run one independent review after the standalone commit or the last integration.
Trivial edits can skip it if project rules allow. For direct calls, check that setup installed the
Implementation rule for your CLI. Otherwise use the full prompt above. Without
the guide, `/implement` can review before committing and miss the implementation.

If required review is incomplete, use a fresh session. Include any agreed deviations.

```
/code-review <target-branch> spec: @.scratch/<slug>/spec.md, already decided: the Notes in @.scratch/<slug>/PLAN.md
```

During implementation the agent fixes confirmed defects, mandatory violations and
material test gaps within scope. It checks the corrections and reports remaining risks.
Another round needs your decision unless project rules require it. Consider `/retro`
for recurring problems or significant defects missed during implementation.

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
- For a focused review use the last reviewed ancestor or its verified equivalent.
  If neither exists, use the verified target and specify which changes to inspect.

```
/code-review <last-reviewed-commit> spec: @.scratch/<slug>/spec.md
```

**Stage 5 — Finish.**

1. Run `/ship` on the feature branch to check the change, push and create or update the PR.
   New PRs default to Draft unless you or the project specify otherwise. After an interruption,
   repeat `/ship` to finish the remaining steps.
2. Merge the PR yourself according to project policy.
3. Run `/cleanup` on the feature branch or `/cleanup <slug>` from the default branch.
   A permitted direct merge without a PR also qualifies if Git proves ancestry.
   Check the preview for unique findings and remote branch deletion. After confirmation, a manual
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

1. After the commit, follow Stage 3. For a manual fix without review, run `/code-review <target-branch>` if required.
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
- **Before clearing context**, check that the next session can recover the decisions, evidence
  and work in progress. Keep the current session for unfinished fixes.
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

For a bug, choose how far the agent should go.

| Request | What happens after diagnosis |
| --- | --- |
| `/start B287 diagnosis only` | Save useful findings, recommend a next step and stop. |
| `/start B287` | Clarify open decisions and propose a fix. Reply “Fix it” to proceed. |
| `/start B287 auto` | Fix a confirmed standalone defect when the solution and checks are clear. Run the regression test, commit and review under project rules. |

The agent can read evidence across repositories. It asks simple questions directly
and starts `grilling` for interdependent decisions. Even with `auto`, scope changes
need approval, manual skills stay manual and publication stays separate.

### Move to the prepared checkout

Project rules determine the worktree location. Otherwise `/start` uses `.claude/worktrees/<slug>/`
across CLIs. Claude Code asks for permission to enter a worktree outside `.claude/worktrees/`.

Start in the main checkout if that's where the skills are installed. If the session cannot
switch automatically, use the suggested `/cd <absolute-worktree>` where supported. If the
switch fails or skills are missing, launch the CLI in the prepared tree with
`codex -C '<absolute-worktree>'` or `cd '<absolute-worktree>' && claude`.

For Short, use the supplied prompt in the same session if already in the prepared worktree.
For Full, keep planning here and start Build with fresh context.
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
reuse the findings with `/start B287 auto` to request a fix.
If the task branch is already open in the main checkout, choose whether to continue
there or move the branch to a separate worktree. For interrupted work, identify the
edits you want to resume and make sure the previous session has stopped.

The agent checks the existing branch, worktree and PR. Claims and plans live in shared `.scratch/` with a stable folder
per task. One task covers one repository. External issues use the project's integration.
An issue alone creates no backlog item. If lookup fails, gated work waits for verification.

### Review, ship and clean up

1. Check the review outcome and verification of any corrections as in Stage 3.
2. Run `/ship` from the feature worktree to check and push the change and create or update its PR.
   New PRs default to Draft. Merge it yourself according to project rules.
3. Run `/cleanup` in the feature worktree or `/cleanup B287` from the main checkout.
   Leave the worktree before removal. Check the preview and confirm the intended actions.
   Removing a separate worktree leaves the main checkout on its current branch without a pull.

Customize routes and short prompts in `docs/agents/routing.md` and execution rules
in `docs/agents/build.md`. Decline an installer diff to retain your edits.
