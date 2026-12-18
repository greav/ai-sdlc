# ai-sdlc

How I build a feature with an AI agent, from "I want X" to a merged PR. Two parts:

- **The flow** — which commands to run, in which order, in which session.
- **The kit** — skills for a project, one of which installs the rest and writes the project's starting
  files, and practices to read before a decision.

The flow runs on [mattpocock/skills](https://github.com/mattpocock/skills) and adds what they leave out:

| Gap                                                  | What fills it          |
| ---------------------------------------------------- | ---------------------- |
| setting a project up with a checked set of skills    | `/setup-ai-sdlc`       |
| tracking progress from session to session            | `PLAN.md`              |
| keeping work and ideas for later                     | `.scratch/backlog/`    |
| making the reviewer check the project's rules        | `CODING_STANDARDS.md`  |
| finishing a feature                                  | `/ship` and `/cleanup` |
| knowing which command and prompt come next           | `/what-next`           |

Checked against mattpocock/skills as of 2026-10-10 (1.3.1 plus the changes queued after it). `/setup-ai-sdlc`
installs exactly that version.

[Set up a project](#setting-up-a-project) · [Choose a route](#1-choose-a-route) · [Reference](#reference)

## The flow

```
idea → Shape → Build → Review → [Follow-up] → Finish → merged PR
```

A stage in brackets runs only when needed.

One rule holds it together: **every stage runs in its own agent session, and a new session starts from
files, not from the previous chat.** A long session makes the agent worse; files keep what matters.

### 1. Choose a route

| The task is…                                                          | Route            | What you do                                                                   |
| --------------------------------------------------------------------- | ---------------- | ----------------------------------------------------------------------------- |
| a small fix: you can say what should happen in one sentence           | **Just ask**     | ask the agent; no skills, no files                                            |
| one piece of work with a design choice in it (a new table, a new API) | **Short**        | `/grill-with-docs` and `/implement` in one session, then a review and `/ship` |
| several pieces, each testable on its own                              | **Full**         | the five stages below                                                         |
| an idea `/grill-with-docs` could not settle in one session            | **Wayfinder**    | `/wayfinder` first, then the Full route                                       |
| a bug you cannot explain: something breaks, fails or is slow          | **Bug**          | `/diagnosing-bugs` on a branch, then a review and `/ship`                     |
| code that works but is hard to change                                 | **Architecture** | `/improve-codebase-architecture`, then the Short or the Full route            |

**Any other task bigger than a small fix starts with `/grill-with-docs`.** What happens in the interview
picks the route:

- The task is one piece of work → run `/implement`. This is the Short route.
- The task is several pieces → run `/to-spec`. This is the Full route.
- The interview does not fit in the session, or question after question needs reading or a prototype to
  answer → run `/handoff the next session charts a /wayfinder map`, then start the Wayfinder route from
  the file it writes. This is the Wayfinder route, and it is rare.

**When a fact is missing, find it out before the interview.** An interview settles what you want; it
cannot tell you what an API allows or whether an approach works.

- `/research <the question>` reads the sources and leaves a file with what it found, for the interview to
  use. It needs web access.
- `/prototype <the question>` builds something throwaway to try, when the question is how it should
  behave or look.
- To learn whether a system call or an API works at all, ask the agent for a throwaway script on a branch
  of its own. No skill is needed.

For `/code-review`, use the branch the PR will merge into as `<target-branch>`. For a smaller review,
you can give a commit or tag instead.

### 2. The Short route

1. `/grill-with-docs <what you want>`
1. `/implement on a new branch <type>/<slug>`
1. After the commit, run `/code-review <target-branch>` in a new session and address the findings.
   Skip this for a trivial change. The built-in review can miss uncommitted work.
1. `/ship`, merge the PR, `/cleanup` — the same as Stage 5 of the Full route.

### 3. The Full route

**Stage 1 — Shape.** Decide what to build. One session; do not `/clear` inside it.

```
/grill-with-docs <what you want, not how to build it>
/to-spec
/to-tickets and propose a model for each ticket, then write PLAN.md
/clear
```

- The agent stops three times for your approval: the shared understanding, where the tests will sit, the
  list of tickets. These are your only checkpoints, so read them carefully.
- The list of tickets comes with a model for each: Sonnet by default, Opus for a ticket that is hard to
  get right. Change it when you approve the list; it goes into `PLAN.md`.
- You get `GLOSSARY.md` and ADRs — in git, unless the flow is personal in this project — and three kinds
  of file in `.scratch/<slug>/`:

```
spec.md              what is being built, as a whole — changed only after a new interview
issues/NN-<slug>.md  the pieces it was cut into — one ticket per file
PLAN.md              which pieces are done and which is next — updated after every ticket
```

**Stage 2 — Build.** Write the code. A new session for every ticket.

```
/implement the next ticket from @.scratch/<slug>/PLAN.md on the branch named in it and update the plan; if that branch does not exist, create it from the branch the work will be merged into and commit GLOSSARY.md and docs/adr/ on it unless git ignores them
/clear
```

- Repeat the same prompt until `PLAN.md` shows every ticket as `done`.
- The first session creates the feature's branch; the later ones find it.
- Start each session on the ticket's model from `PLAN.md`: `/model sonnet` or `/model opus`.
- Each session commits its ticket to the branch.
- If a session went badly — the agent searched for a long time or lacked information — run `/retro`
  in it before `/clear`.
- If a test fails and the agent cannot say why after a try or two, type `/diagnosing-bugs` in the same
  session. It stops guessing and finds the cause first.

**Building every ticket in one run.** Start on Opus when tickets can run in parallel. For critical
work or tickets that touch the same code, build one at a time.

```
/implement-spec @.scratch/<slug>/spec.md
Use the branch and models in @.scratch/<slug>/PLAN.md and keep it updated.
Leave manual checks unticked and list them at the end.
Fix only clear defects in the final review. Leave decisions to me.
```

If another session uses the same checkout, start in a separate worktree.
Use `/what-next` for the full prompt tailored to your plan.

Customize stage choices, skill names and prompts in `docs/agents/routing.md`.
Run `/setup-ai-sdlc` to install it or review a proposed update. Decline the diff to keep local edits.

**Stage 3 — Review.** Check the whole feature. A new session.

```
/code-review <target-branch> spec: @.scratch/<slug>/spec.md, already decided: the Notes in @.scratch/<slug>/PLAN.md
<ask the agent to fix what the review found>
```

- Run it on Opus: `/model opus` first. A review is where saving on the model costs most.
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
/ship          checks everything, updates the glossary, ADRs and backlog, pushes, opens the PR
<merge the PR according to the project's merge policy>
/cleanup       deletes .scratch/<slug>/, the branch and the backlog items the work finished
```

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
- The handoff points at this feature's spec and plan instead of repeating them. `/cleanup` warns you
  before it deletes a folder that something in `.scratch/` still points at.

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
- **Save a prototype before `/cleanup`.** It sits in `prototypes/`, which git ignores, and goes with the
  folder. Commit it to a branch if you want to keep it.

### 6. The Bug route

1. Ask the agent to create a branch `fix/<slug>`.
1. `/diagnosing-bugs <what you did, what you expected, what happened>`
1. In the same session, once the original scenario passes, ask the agent to finish the fix.

   ```
   Run the project's required checks. If they pass, commit only the changes for this fix.
   Explain the root cause in the commit message.
   ```

1. After the commit, run `/code-review <target-branch>` in a new session and address the findings.
   Skip the review for a trivial fix.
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
1. Continue in the same session as after `/grill-with-docs`: `/implement on a new branch refactor/<slug>`
   for one piece of work, or `/to-spec` for several.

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
- **Keep the branch and the folder named alike**: `<type>/<slug>` and `.scratch/<slug>/`, for example
  `feat/collection-stats`. That is how `/ship` and `/cleanup` find the feature. The agent does this when
  it creates the branch; `CLAUDE.md` tells it to.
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
  from the top, then the first unmarked one. The agent never sets a priority itself.
- **Referring to an item.** By its number: "take B42". A number is never reused.
- **Similar items.** Before adding one, the agent looks for the same work and adds to it instead; items
  that are close get each other's number in `Related:`, and taking one on asks about the others.
- **Taking an item on.** Start its route from the file, for example
  `/grill-with-docs @.scratch/backlog/<slug>.md`. Once the work has its slug — after `/to-spec`, or
  with `/implement` on the Short route — ask the agent to mark the item as taken.
- **After the merge.** `/cleanup` asks whether the work finished each item it took on, and deletes the
  finished ones.

Like the rest of `.scratch/`, the backlog is ignored by git: it lives only on this machine.

## Setting up a project

### Once per machine

```
npx skills@latest add greav/ai-sdlc -g -a claude-code --skill setup-ai-sdlc
```

This installs one skill, `/setup-ai-sdlc`, for every project on the machine. It installs everything else
itself.

### In each project

If the team does not use this flow, choose [personal setup](docs/project-setup.md#keeping-the-flow-to-yourself)
to keep the files local.

1. `/setup-ai-sdlc`. It looks at the project, asks what it cannot tell, and after you confirm installs the
   flow's skills into the project. Then it stops and tells you the next step.
1. If the project had no `.claude/skills/` folder before, restart Claude Code: exit and run `claude -c`.
   A session does not see skills in a folder created after it started.
1. `/setup-matt-pocock-skills`. When it asks where issues live, choose **Local markdown**. It writes
   `docs/agents/` and adds an `## Agent skills` block to the project's instructions: `CLAUDE.md`, or
   `AGENTS.md` when `CLAUDE.md` only imports it.
1. `/setup-ai-sdlc` again. It shows what it would write into the project and writes after you confirm.
1. In a new project with no code yet, start with
   `/grill-with-docs <what the project is for, who uses it, what its first version must do>`. The
   interview records the stack and the architecture as ADRs. When the stack is still open and needs
   comparing, run `/research <which stack fits …>` first.

## Reference

- [Skills](docs/skills.md) — which skills require a manual start, which the agent can invoke and how they work together.
- [Project setup and updates](docs/project-setup.md) — generated files, [file lifetimes](docs/project-setup.md#file-lifetimes-in-a-shared-project), personal setup and updates.
- [Project instructions](docs/project-instructions.md) — when to split rules out of `CLAUDE.md` or `AGENTS.md`.
- [Local tools](docs/tools.md) — status lines, Claude Code profiles and hooks.
- [Maintaining ai-sdlc](docs/maintaining-ai-sdlc.md) — where to add skills and practices and how to update the pinned version.
