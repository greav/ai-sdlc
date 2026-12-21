# Fill missing tracker, domain or instruction prerequisites

Read the pinned `setup-matt-pocock-skills` directory as source material. Use the verified
installed copy or a temporary snapshot of the pinned revision before preview. Never
invoke that skill automatically or edit its files.

For standard local Markdown, prepare these changes in the same preview as installation.
Reuse equivalent rules. Fill only missing pieces.

1. Prefer local Markdown for internal specs and tickets. Preserve external issue flows,
   including Jira requirements and status rules. For a missing tracker seed
   `docs/agents/issue-tracker.md` from `issue-tracker-local.md` and integrate the local
   plan and backlog sections in the same write. Preserve existing working trackers.
2. Seed missing `docs/agents/domain.md` from `domain.md`. Respect existing context maps.
   Default to one root glossary and ADR directory unless repository evidence warrants
   asking about multiple contexts. Do not create empty glossary or ADR files.
3. Use the Agent skills block in upstream `SKILL.md` for pointers to actual tracker and
   domain rules in the chosen instructions file. In personal mode use the private
   destination directly. Omit triage labels and dangling references without triage.
   Never create external labels or change external state.

If custom tracker, triage or domain setup requires decisions beyond these templates,
explain the specific gap. For safe manual setup give the user the active CLI command
`/setup-matt-pocock-skills` or `$setup-matt-pocock-skills`, naming rules to preserve,
then the matching setup-ai-sdlc command to finish. Verify registration first.
If upstream would edit team files in personal mode, offer an isolated temporary setup
and review only the resulting personal additions. Do not send a user through this
fallback for a standard installation, a working integration or a missing pointer alone.
