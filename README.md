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

### 2. The Short route

1. `/grill-with-docs <what you want>`
1. `/implement on a new branch <type>/<slug>`
1. In a new session: `/code-review <default-branch>`, then ask the agent to fix what it found. Skip this
   for a trivial change.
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
- Put only a space after a command's name. With a comma there, as in `/to-tickets, then…`, the command is
  not recognised and the skill does not load.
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

**Building every ticket in one run.** For work that is large but not critical, one session can build the
whole plan instead of you starting a session per ticket:

```
/implement-spec @.scratch/<slug>/spec.md
Work on the branch named in @.scratch/<slug>/PLAN.md, not a new one. If it does not exist, fetch, create it from the branch the work will be merged into and commit GLOSSARY.md and docs/adr/ on it unless git ignores them.
Keep the plan up to date yourself. Leave the criteria only I can check unticked and list them at the end; they do not block the next ticket.
Run each implementer on the model PLAN.md gives its ticket, or on your own model if it gives none; resolve merge conflicts and run the final review on Opus.
Do not put ticket numbers in commit messages.
Final review: fix plain defects only, and list the findings that need my decision.
```

- It hands each ticket to a subagent in a working copy of its own, runs at the same time the tickets that
  do not block each other, merges them into the branch and reviews the whole of it at the end.
- Start the run on Opus: the session itself orders the tickets, merges them and reviews the result. The
  implementers run on the models `PLAN.md` gives them.
- `/implement-spec` creates a branch of its own. The line about the branch makes it the one `PLAN.md`
  names, grown from a fresh copy of the branch the work will be merged into: usually the default branch,
  `develop` in a git-flow project.
- If another session works in this clone, add:
  `Create the branch in a new git worktree beside the repo; do not switch the main working tree.`
  `Copy into it the files listed in .worktreeinclude, CLAUDE.local.md and .claude/skills/, if they exist.`
  A worktree made by git holds only tracked files; the second line brings the rest. Afterwards, either
  run `/ship` in a session opened there, or remove the worktree, switch the main working tree to the
  branch and go on there. When the flow is personal, prefer the second: changes `/ship` makes to the
  glossary and ADRs in the worktree stay there.
- You do not see each ticket as it lands, only the result. Stage 3 is your first look at the code.
- A check only you can do — a real device, a permission — reaches you only through the list at the end
  of the run.
- Tickets built at the same time can clash when merged. If two of them touch the same file, make one
  block the other when you approve the list of tickets.
- The ticket files are deleted at the end, so a ticket number in a commit message would point at nothing.
- Commit the project's instructions before the run; the line about the branch commits the glossary and
  ADRs. A subagent's working copy holds only committed files and those `.worktreeinclude` lists, which
  is how the glossary and ADRs reach it when the flow is personal.
- Without the last line it fixes every review finding itself, including the ones that are yours to decide.

**Stage 3 — Review.** Check the whole feature. A new session.

```
/code-review <default-branch>, spec: @.scratch/<slug>/spec.md, already decided: the Notes in @.scratch/<slug>/PLAN.md
<ask the agent to fix what the review found>
```

- Run it on Opus: `/model opus` first. A review is where saving on the model costs most.
- `/implement` already reviews each ticket before committing it. This review covers the whole branch and
  catches what no single ticket shows: a file nobody committed, a requirement that fell between tickets.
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
<squash-merge the PR>
/cleanup       deletes .scratch/<slug>/, the branch and the backlog items the work finished
```

After `/implement-spec`, merge with a merge commit instead of a squash. The branch holds one merge per
ticket, and a squash would fold the whole feature into a single commit.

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
  access. Its findings land on a branch `research/<name>`, in a working copy under `.claude/worktrees/`.
  The branch is pushed and never merged: keep it if you want the findings, and delete the working copy.
- **Save a prototype before `/cleanup`.** It sits in `prototypes/`, which git ignores, and goes with the
  folder. Commit it to a branch if you want to keep it.

### 6. The Bug route

1. Ask the agent to create a branch `fix/<slug>`.
1. `/diagnosing-bugs <what you did, what you expected, what happened>`
1. In a new session: `/code-review <default-branch>`, then ask the agent to fix what it found. Skip this
   for a trivial fix.
1. `/ship`, merge the PR, `/cleanup`. Without a `.scratch/` folder they skip the plan's steps.

- **First it builds a command that shows the bug**: a test or a script that fails on it. It does not
  guess at the cause before that command fails. If it cannot build one, it stops and asks for what it
  needs: access to where the bug happens, a log, a recording. Give it that.
- **It shows three to five guesses before testing them.** Cross out the ones you know are wrong. If you
  are away, it goes on with its own order.
- **The fix comes with a test that fails without it.** Check that the commit message names the cause.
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

### 10. What lives where, and for how long

| Lives as long as | Files                                                                          | Where                               |
| ---------------- | ------------------------------------------------------------------------------ | ----------------------------------- |
| the feature      | `spec.md`, `PLAN.md`, tickets                                                  | `.scratch/<slug>/`, ignored by git  |
| until taken on   | backlog items, `BACKLOG.md`                                                    | `.scratch/backlog/`, ignored by git |
| the project      | `CLAUDE.md`, `CODING_STANDARDS.md`, `GLOSSARY.md`, `docs/adr/`, `docs/agents/` | the project's git                   |
| this repository  | skills, practices                                                              | here                                |

Before a feature's files are deleted, anything still worth knowing moves up a row: a new term goes to
`GLOSSARY.md`, a decision that must not be undone goes to an ADR, work left for later goes to the
backlog. `/ship` checks this for you.

An ADR is one short paragraph, written only for a decision that is hard to reverse, surprising without
context, and a real trade-off. The `domain-modeling` skill writes it, in its own format.

## Setting up a project

### Once per machine

```
npx skills@latest add greav/ai-sdlc -g -a claude-code --skill setup-ai-sdlc
```

This installs one skill, `/setup-ai-sdlc`, for every project on the machine. It installs everything else
itself.

### In each project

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

### The skills it installs

From mattpocock/skills, at the version the flow was checked against. The commit is in
`skills/core/setup-ai-sdlc/SKILL.md`, and `npx skills update` leaves these skills at it.

| Skill                           | Who runs it           | What it is for                                              |
| ------------------------------- | --------------------- | ----------------------------------------------------------- |
| `setup-matt-pocock-skills`      | you, once             | configures the project for the other skills                 |
| `wayfinder`                     | you, before Shape     | plans work too big for one session as a map of questions    |
| `grill-with-docs`               | you, in Shape         | the interview that settles what to build                    |
| `to-spec`                       | you, in Shape         | writes `spec.md` from the interview or from the map         |
| `to-tickets`                    | you, in Shape         | cuts the spec into tickets                                  |
| `implement`                     | you, in Build         | writes the code for one ticket                              |
| `implement-spec`                | you, in Build         | builds every ticket of a plan in one run                    |
| `code-review`                   | you, in Review        | checks the branch against the spec and the coding standards |
| `diagnosing-bugs`               | you, for a bug        | finds the cause of a bug before fixing it                   |
| `improve-codebase-architecture` | you, between features | finds where the code is hard to change, then interviews you |
| `retro`                         | you, after a bad run  | proposes checks and rules so a mistake is caught next time  |
| `handoff`                       | you, when work moves  | writes the conversation into a file for another session     |
| `wait-what`                     | you, any time         | makes the agent say its last message again, simply          |
| `grilling`                      | another skill         | the interview itself; `grill-with-docs` calls it            |
| `domain-modeling`               | another skill         | writes `GLOSSARY.md` and ADRs; `grill-with-docs` calls it   |
| `tdd`                           | another skill         | test first, then code; `implement` calls it                 |
| `codebase-design`               | another skill         | module-design vocabulary; `tdd` calls it                    |
| `research`                      | you, or `wayfinder`   | answers a question that needs reading the sources           |
| `prototype`                     | you, or `wayfinder`   | answers a question only running code can                    |
| `pr`                            | another skill         | shapes the PR description when `/ship` opens the PR         |
| `writing-for-agents`            | another skill         | writing style for agent instructions; `retro` calls it      |

From this repository:

| Skills                                | When                                                                         |
| ------------------------------------- | ---------------------------------------------------------------------------- |
| `ship`, `cleanup`, `what-next`        | always                                                                       |
| `sql-persistence`, `http-integration` | only in a project built as ports and adapters, and only the ones its code needs |

### What it writes into the project

| What it sets up                | In a new project                          | In a project that already has instructions                          |
| ------------------------------ | ----------------------------------------- | ------------------------------------------------------------------- |
| agent instructions             | creates `CLAUDE.md` from a template       | adds only the branch and backlog rules and the guidance-skill lines |
| `CODING_STANDARDS.md`          | creates it                                | creates it, pointing at the project's own rules                     |
| `docs/agents/issue-tracker.md` | appends the `PLAN.md` and backlog formats | the same                                                            |
| `.gitignore`                   | adds `.scratch/`                          | the same; when the flow is personal, `.git/info/exclude` instead    |

Afterwards it tells you what is left for you: placeholders to fill in a new `CLAUDE.md`, or instructions
that do not name the checks required before a change is done (`/ship` runs what they name).

Two things depend on the kind of project, and the skill asks when it cannot tell:

- **Python**: it adds a `## Tooling` section telling the agent to use `uv`, unless the project already
  uses another tool.
- **Python built as ports and adapters**: a new `CLAUDE.md` also gets the architecture sections — layers,
  ports, naming, errors. Any other new project gets a `## Structure` placeholder for you to fill in.

`CLAUDE.md` is for the agent writing code. `CODING_STANDARDS.md` is for the agent reviewing it: it points
at the same rules, so they are checked even if nobody invoked the skill while writing.

### What the project has afterwards

```
CLAUDE.md or AGENTS.md           rules for writing code, plus the Agent skills block
CODING_STANDARDS.md              pointers for the reviewer
.gitignore                       contains .scratch/
skills-lock.json                 written by the installer: which skills are installed, and from where
.claude/skills/                  the skills from mattpocock/skills and from here, your guidance skills
docs/agents/issue-tracker.md     how tickets are tracked, with the PLAN.md and backlog formats at the end
docs/agents/domain.md            how the skills use the glossary and ADRs
```

### Keeping the flow to yourself

In a project where you may not commit the flow's files — a team that does not use the flow, a repository
that is not yours — answer **personal** when `/setup-ai-sdlc` asks whether the flow is shared. Claude
Code reads skills and instructions from disk whether git tracks them or not, so the flow works the same;
git just never sees it.

- **Files are hidden through `.git/info/exclude`, not `.gitignore`.** It works the same way, but it is not
  committed, so nobody else sees it. The skills, `skills-lock.json`, `.scratch/`, `docs/agents/`,
  `CODING_STANDARDS.md`, `GLOSSARY.md` and `docs/adr/` go there. A file the team has already committed
  stays shared. Claude Code asks your permission before writing there: it treats every file in `.git/`
  as sensitive.
- **The rules go into `CLAUDE.local.md`**, which Claude Code loads next to `CLAUDE.md` and keeps out of
  git: the branch and backlog rules, the guidance-skill lines, and the `## Agent skills` block, which the
  setup moves out of the shared file after `/setup-matt-pocock-skills` writes it there. There is no
  `AGENTS.local.md`: with only `AGENTS.md`, `CLAUDE.local.md` starts with the line `@AGENTS.md`.
- **`.worktreeinclude` copies the glossary, the ADRs, `docs/agents/` and `CODING_STANDARDS.md`** into the
  working copy of each subagent `/implement-spec` starts. The rules and the skills reach a subagent
  without it.
- **`/ship` writes the glossary and ADRs but does not commit them.**

What this costs:

- No history of the glossary, the ADRs or the rules. A fresh clone or another machine needs the setup
  again, and `git clean -x` removes all of it.
- A change a subagent makes to the glossary or an ADR in its working copy is lost when its branch is
  merged.
- Re-running `/setup-matt-pocock-skills` writes the `## Agent skills` block into the shared file again.
  Run `/setup-ai-sdlc` after it to move the block back.

### Updating the skills later

```
npx skills update -g    # /setup-ai-sdlc itself, first
/setup-ai-sdlc          # then in each project
```

- In a project, `/setup-ai-sdlc` compares the skills from this repository with the repository and
  reinstalls the ones that changed. It also shows how each section it wrote earlier differs from the
  current template, as a diff per section, and replaces only the ones you accept. It cannot tell your own
  edit of a line from a change in the flow, so read each diff before you accept it.
- If `/setup-ai-sdlc` itself is older than this repository, it says so and stops: update it first.
- The skills from mattpocock/skills stay at their pinned commit; `update` does not move them.
- `npx skills update -g` does not update a skill installed from a local folder: run its `add` command
  again.
- Run `/setup-ai-sdlc` again also after re-running `/setup-matt-pocock-skills` or when the project needs
  another guidance skill.

### Moving to a new version of mattpocock/skills

1. Check that three things still hold in the new version: tickets live in `.scratch/<slug>/`,
   `/implement` neither creates a branch nor closes a ticket, and `/code-review` finds the spec in
   `.scratch/` and the standards in `CODING_STANDARDS.md`. Prefer a release tag to a commit.
1. Put the new tag or commit in `skills/core/setup-ai-sdlc/SKILL.md`, in both install commands and the
   heading above them, and update the date at the top of this file. Commit and push.
1. `npx skills update -g`.
1. In each project: `/setup-ai-sdlc`. It reinstalls the skills that are not at the new version. If the
   release notes ask to re-run `/setup-matt-pocock-skills`, do it, then run `/setup-ai-sdlc` once more:
   the re-run drops the `PLAN.md` and backlog formats, and this puts them back.

## Splitting a project's instructions

A project starts with all its rules in one file, `CLAUDE.md` or `AGENTS.md`, loaded into every session.
That is fine until the file gets long.

### When to split

- The file is past about 200 lines.
- A whole section matters only in one part of the code, such as testing rules.
- `/retro` reports lines that do not change what the agent does, or the agent keeps forgetting a rule
  that is written down.

Split one section at a time, the largest first.

### What stays in the root file

What the agent needs before it opens any file: what the project is, the layer map, naming, the commands
to run, and pointers to everything below.

### Where the rest goes

| The content is…                                     | Put it in                                         | It is loaded…                               | Other agents read it |
| --------------------------------------------------- | ------------------------------------------------- | ------------------------------------------- | -------------------- |
| rules needed only in some situations                | a file in `docs/agents/`, with a pointer to it in the root file | when the situation in the pointer comes up | yes |
| rules for one folder                                | `AGENTS.md` or `CLAUDE.md` inside that folder     | when the agent reads a file in the folder   | yes                  |
| rules for files matching a pattern, across folders  | `.claude/rules/<name>.md` with `paths:`           | when the agent reads or edits such a file   | no, Claude Code only |
| rules for a kind of code, the same in every project | a guidance skill                                  | when the agent sees the code fits           | yes                  |
| a procedure of several steps                        | a skill you invoke                                | when you type it                            | yes                  |
| rules only the reviewer needs                       | `CODING_STANDARDS.md`                             | at review                                   | yes                  |
| a fixed pattern a tool can catch                    | a linter rule or a test                           | on every commit, and it cannot be forgotten | yes                  |

The first row is the default: it works in every agent and needs nothing but a file and a line pointing at
it. This is how mattpocock/skills organises its own repository.

### Rules for splitting

- **Write each pointer as a condition.** "When you add or change a test, read `docs/agents/testing.md`"
  gets the file read; "see also `docs/agents/testing.md`" does not. If an important file is not being
  read, sharpen the pointer before moving the text back.
- **One home for each rule.** Everything else links to it.
- **Do not restate what the agent can look up**: commands in a Makefile, settings in a config file, the
  folder layout. Write down what it cannot find by looking: an unwritten convention, the reason behind a
  choice, a trap.
- **List every rule file in `CODING_STANDARDS.md`.** The reviewer gets a diff, so rules behind a pointer,
  a folder or a path may never load for it.
- **An `@import` saves nothing.** The imported file is loaded in full at the start, like the file that
  imports it.
- **A folder file is named for the agents you use.** For Claude Code alone, `CLAUDE.md`. With other agents
  too, put the text in `AGENTS.md` and add a one-line `CLAUDE.md` next to it containing `@AGENTS.md`.
- **With more than one agent, keep the text out of `.claude/rules/`.** Use it only for a short pointer to a
  rule that lives in `AGENTS.md`, a doc or a skill.

## This repository

How this repository is organised, for when you change it.

### Where a new file goes

To decide where a new file goes in this repository, ask **when the agent needs it**, not what it is about.

| When it is needed                              | Put it in                                  | Why                                                                           |
| ---------------------------------------------- | ------------------------------------------ | ----------------------------------------------------------------------------- |
| on every request                               | `CLAUDE.template.md` in `setup-ai-sdlc`    | it ends up in `CLAUDE.md`, which is always loaded: keep it short              |
| whenever a certain kind of work comes up       | `skills/<kind>/<name>/`                    | only its description is always loaded; the rest loads when the work comes up  |
| once per project, to be written into it        | `templates/` in `setup-ai-sdlc`            | `/setup-ai-sdlc` writes it into the project; the copy belongs to the project  |
| when a decision in its area has to be made     | `practices/`                               | options and trade-offs useful in more than one project; copied in when needed |
| never by the agent: it is for a person to read | the project's own `docs/`                  | it explains and records; nothing acts on it                                   |

If a document fits two rows, split it into two files, one for each row.

### Skill layout

Each skill is a directory:

- `SKILL.md` — required. The description that triggers the skill, then steps or rules in imperative form.
  It loads every time the skill fires, so keep it short.
- `reference.md` — optional. Why the rules hold: the reasoning, the trade-offs, the sources. Add it when
  that reasoning would bloat `SKILL.md`; it is read only when someone needs to know *why*. The guidance
  skills have one; `ship` and `cleanup` do not.
- Other files — optional. Whatever the skill reads or copies while it runs: `setup-ai-sdlc` carries a
  `templates/` folder with the files it writes into a project.

Skills come in two kinds, one folder each, split the way mattpocock/skills splits them:

- **Core skills** (`skills/core/`) are steps of the flow itself — `setup-ai-sdlc`, `ship`, `cleanup`,
  `what-next`. Each is a workflow the user starts; they carry `disable-model-invocation: true`, so only
  typing them runs them. `what-next` is the exception: it only answers, so it also fires on "what next?".
  Every project using the flow gets `ship`, `cleanup` and `what-next`; `setup-ai-sdlc` is installed once
  per machine. `what-next` holds a copy of the flow as tables of "state → command": when a route, a
  stage or a prompt changes in this README, change it in `skills/core/what-next/SKILL.md` too.
- **Guidance skills** (`skills/guidance/`) are rules for a kind of code — `sql-persistence`,
  `http-integration`. The agent loads them itself when the code fits; they hold no workflow, because the
  code they govern is written inside `/implement`'s. A project gets the ones its code needs. Both assume
  a project built as ports and adapters and use its port names — repository, reader, gateway.
  `/setup-ai-sdlc` writes those sections only into a new Python project built that way; any other project
  must define them in its own instructions.

A rule goes in `guidance/` even when every project would want it; `core/` holds only the flow's steps.
The folders exist only here: in a project, skills sit flat in `.claude/skills/`.

Write the description for the situation, not for the request. A core skill triggers on what the user
asks for; a guidance skill triggers on the shape of the code being written or reviewed ("a port whose
adapter makes network calls"). Guidance skills are the ones that get forgotten, so their descriptions name
the code, not the intent — and `CLAUDE.md` and `CODING_STANDARDS.md` point at them as well.

#### When to add a guidance skill

Add one when all three are true:

- **The rules are for a kind of code**, such as database access or calls to a remote API, not for one
  project.
- **You want the same rules in every project, kept in one place.** This is what a skill gives over a file
  in a project's `docs/agents/`: it installs and updates with one command.
- **A reviewer could point at a violation in a diff.** A choice between options that is made once is a
  practice, not a rule.

Rules that belong to one project stay in that project: see "Splitting a project's instructions".

#### How to add one

1. Create `skills/guidance/<name>/SKILL.md`. The description names the code the rules apply to. The body
   is the rules in imperative form, each with what goes wrong when it is broken.
1. Add `reference.md` if the rules need their reasoning written down.
1. Add a line for the skill to both templates in `skills/core/setup-ai-sdlc/templates/`: the Guidance
   skills section of `CLAUDE.template.md` and the pointer list of `CODING_STANDARDS.template.md`. The
   first is how the agent writing code finds the skill, the second is how the reviewer does.
1. Add it to the ai-sdlc list in `skills/core/setup-ai-sdlc/SKILL.md`, with the kind of project that
   needs it.
1. In each project that needs it: run `/setup-ai-sdlc` again. It installs the skill and adds its lines.

### Practices

`practices/` holds what is worth knowing before making a decision in some area — the options, what each
costs, the traps, what was measured — written so it can serve more than one project. A draft stays in the
project it came from; a document comes here once it has been generalised.

The folder is flat. A file's name starts with its area — `persistence-`, `http-`, `packaging-` — so
sorting groups an area together without a directory per area; add one only once an area outgrows a few
files.

What a project chose does not belong here: that is the project's ADR. When a decision comes up, copy the
practice into the project's `docs/`, adapt it, and let the ADR link to that copy.

### Tools

The [tools](tools/) directory contains optional utilities for your local setup.

- [Status lines](tools/statusline/) for Claude Code and Codex CLI show context usage, limits and Git status.
- [Claude Code profiles](tools/setup-claude-profiles.sh) let you use separate logins while sharing history,
  skills and plugins. Run `./tools/setup-claude-profiles.sh --help` from the repository root for options.

#### Claude Code hooks

`tools/hooks/` holds scripts that Claude Code runs on events of a session. They are not part of the flow: they
are personal tools for one machine, kept here so they have a history.

| Hook                  | What it does                                                                        |
| --------------------- | ----------------------------------------------------------------------------------- |
| `notify-when-away.sh` | plays a sound and shows a notification when a session needs you and you are not looking at it: it finished, it has a question, or it needs a permission. The notification names the project |

To install or update them:

```
tools/hooks/install.sh
```

It copies each hook to `~/.claude/hooks/`, and only if the script parses: a hook with a syntax error can
block the session it runs in. Edit a hook here, never the installed copy.

Which events run a hook is set once, in `~/.claude/settings.json`, so every project on the machine gets
it. `install.sh` does not touch the settings; on a new machine add this under `"hooks"`:

```json
"Stop": [
  { "hooks": [{ "type": "command", "command": "$HOME/.claude/hooks/notify-when-away.sh" }] }
],
"PreToolUse": [
  { "matcher": "AskUserQuestion",
    "hooks": [{ "type": "command", "command": "$HOME/.claude/hooks/notify-when-away.sh" }] }
],
"Notification": [
  { "matcher": "permission_prompt",
    "hooks": [{ "type": "command", "command": "$HOME/.claude/hooks/notify-when-away.sh" }] }
]
```

`/hooks` in a session shows what is configured.
