---
name: what-next
description: >-
  Tell the user which step of the ai-sdlc flow comes next: the command to type, the prompt to give it and
  whether to start a new session first, worked out from this conversation, the branch and the files in
  `.scratch/`. Use when the user asks what to do next, how to go on, which command or prompt follows the
  one just run, or seems unsure between stages of the flow.
---

# The next step of the flow

Recommend only. Never invoke start or another workflow, claim work, create a branch,
switch checkouts or change state. Use read-only inspection, including for Git and PR status.

Read the project's `docs/agents/routing.md`. Read `docs/agents/build-prompts.md` only for
Implementation or One run, in full. Adapt prompts to the actual checkout and task while preserving
project rules, required checks and approvals. If a required guide is missing or incomplete,
recommend restoring it via setup-ai-sdlc in the active CLI. Do not invent defaults.

Follow the routing guide's checkout choice. For a verified task elsewhere recommend
worktree enter with its exact path in the active CLI. In the right checkout give the next
substantive step directly. Never restart a prepared task just to switch.

## 1. Look

- **This conversation.** Which flow command ran here last and how it ended: an interview that settled one
  piece of work or several, a spec written, tickets approved, a ticket built, a review with findings left.
  Nothing ran yet: what the user wants to do.
- **The branch.** The current one and the default one. Match the repository and branch to the plan’s
  Implementation row or explicit links before falling back to legacy branch and slug conventions.
- **The work's folder.** Check `investigation.md` for evidence. Which of `map.md`, `spec.md`, `PLAN.md` exist. In `PLAN.md`: each ticket's
  status, any legacy `Branch:` line, and Notes marked `Open:`. In `map.md`: whether questions are still open.
- **Git.** Check the working tree and PR status. Use the matching PR base (the immediate base for a
  stacked PR). Before a PR exists, resolve `<target-branch>` from explicit intent, the matching
  Implementation row's `Target`, legacy plan Notes, project rules, then the remote default.
  Skip missing values and dashes. Ask about conflicts or uncertainty before comparing commits.
  Use the resolved branch for full reviews and the pre-change commit for scoped follow-ups.
- **The project.** `docs/agents/issue-tracker.md` missing means the flow is not set up. Whether there is
  any product code yet, beyond the files the setup wrote. In `.scratch/backlog/BACKLOG.md`, if there is
  one, the next piece of work is the first eligible row in priority order.
  Use the tracker document’s lookup and priority rules. Skip blocked or claimed items.

## 2. Answer

Mention uncommitted changes first. Check the original outcome against available evidence.
If findings conflict with the plan or a decision is open, apply the routing guide before
recommending a build, commit or publication. Identify affected work, pending binding and
the next independent step if available. Prioritize finishing eligible edits and checking
and committing a verified fix before review or a session change. Leave pending glossary and
ADR changes for the first build on the task branch. Preserve unrelated edits and suggest
isolation if needed. Ask about ownership only when it affects the next step.

State the route, stage and evidence. Explain whether to continue here,
reset context or open a fresh session and where. Give one paste-ready English prompt in a
code block, with the explanation in the user's language. Give two options only when a
specific condition distinguishes them. Leave placeholders only for facts the user must supply.
