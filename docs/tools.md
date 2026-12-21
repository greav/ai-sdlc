# Local tools

[Back to ai-sdlc](../README.md#reference)

Run the commands below from the repository root.

The [tools](../tools/) directory contains optional utilities for your local setup.

- [Status lines](../tools/statusline/) for Claude Code and Codex CLI show context usage, limits, Git status
  (the repository, the worktree and the folder inside it) and the session name and id.
- [Claude Code profiles](../tools/setup-claude-profiles.sh) let you use separate logins while sharing history,
  skills and plugins. Run `./tools/setup-claude-profiles.sh --help` from the repository root for options.

## Claude Code hooks

The optional scripts in `tools/hooks/` run on session events. Each machine has its own hook settings.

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
