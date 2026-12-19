"""A Codex statusline provider using newline-delimited MCP over stdio."""

import functools
import json
import os
import subprocess
import sys
import time


URI = "ui://claude-style-statusline/footer"
TOOL = {
    "name": "statusline",
    "title": "Claude Code style",
    "description": "Show model, context, limits, and workspace in the Codex footer.",
    "inputSchema": {"type": "object", "properties": {}},
    "_meta": {
        "openai/ui": {"entrypoints": [{"type": "statusline", "resourceUri": URI}]}
    },
}


def text(value, color):
    return {"type": "text", "props": {"color": color}, "children": [value]}


def join_fields(fields):
    result = []
    for field in fields:
        if result:
            result.append(text(" | ", "status-metadata"))
        result.extend(field)
    return result


def format_tokens(count):
    return f"{count / 1000:.1f}k" if count >= 1000 else str(count)


def format_context(context):
    used = context.get("used_tokens")
    size = context.get("context_window_size")
    percent = context.get("used_percentage")
    if used is not None and size:
        usage = f"{format_tokens(used)}/{format_tokens(size)}"
        return f"{usage} ({percent:.0f}%)" if percent is not None else usage
    return f"{percent:.0f}%" if percent is not None else None


def format_countdown(resets_at):
    minutes = max(0, int(resets_at - time.time())) // 60
    hours, minutes = divmod(minutes, 60)
    return f"{hours}h{minutes}m" if hours else f"{minutes}m"


def limit_fields(account):
    limits = account.get("rate_limits", [])
    default = next((limit for limit in limits if limit.get("limit_id") == "codex"), None)
    if default is None and len(limits) == 1:
        default = limits[0]
    if default is None:
        return []

    windows = {
        window.get("window_minutes"): window
        for key in ("primary_limit", "secondary_limit")
        if (window := default.get(key))
    }
    fields = []
    for duration, label in ((300, "5h"), (10080, "7d")):
        if window := windows.get(duration):
            percent = window.get("used_percent")
            if percent is not None:
                label += f" {percent:.0f}%"
            if duration == 300 and (reset := window.get("resets_at")) is not None:
                label += f" ↻{format_countdown(reset)}"
            fields.append([text(label, "magenta")])
    return fields


def git(cwd, *args):
    try:
        result = subprocess.run(
            ["git", "--no-optional-locks", "-c", "core.fsmonitor=false", "-C", cwd, *args],
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            timeout=0.25,
            check=True,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    return result.stdout


@functools.lru_cache(maxsize=8)
def git_status(cwd, refresh_period):
    branch = git(cwd, "branch", "--show-current")
    if branch is None:
        return "", 0, 0

    # Compare tracked files to HEAD, including staged and unstaged edits.
    stats = git(cwd, "diff", "--no-ext-diff", "--no-textconv",
                "--no-renames", "--numstat", "-z", "HEAD", "--")
    added = removed = 0
    for record in (stats or b"").split(b"\0"):
        counts = record.split(b"\t", 2)
        if len(counts) == 3 and counts[0].isdigit() and counts[1].isdigit():
            added += int(counts[0])
            removed += int(counts[1])
    return branch.decode("utf-8", errors="replace").rstrip("\n"), added, removed


@functools.lru_cache(maxsize=8)
def location(cwd):
    """Name the cwd as "<repo>[:<worktree>]" plus its subfolder inside the repo.

    The repo is the main clone's folder: --git-common-dir points at its .git
    even from a linked worktree, wherever that worktree lives. The subfolder
    is empty at the work tree's root and keeps its last two parts when deeper.
    Outside git the name is the cwd's folder and there is no subfolder.
    """
    folder = os.path.basename(os.path.normpath(cwd)) or cwd
    out = git(cwd, "rev-parse", "--path-format=absolute",
              "--git-common-dir", "--show-toplevel", "--show-prefix")
    lines = (out or b"").decode("utf-8", errors="replace").split("\n")
    if len(lines) < 3 or not lines[0] or not lines[1]:
        return folder, ""
    common_dir, toplevel, prefix = lines[0], lines[1], lines[2]
    main_root = os.path.dirname(common_dir)
    name = os.path.basename(main_root)
    if main_root != toplevel:
        name += ":" + os.path.basename(toplevel)
    parts = [part for part in prefix.split("/") if part]
    if len(parts) > 2:
        parts = ["…", *parts[-2:]]
    return name, "".join("/" + part for part in parts)


def render(state):
    """Render the displayed thread using the user's Claude Code layout."""
    thread = state.get("thread", {})
    model = thread.get("model", {})
    usage = thread.get("usage", {})
    model_name = model.get("display_name") or "Codex"
    if effort := model.get("reasoning_level"):
        model_name += f"/{effort}"

    headline = [[text(model_name, "cyan")]]
    if context := format_context(usage.get("context", {})):
        headline.append([text(context, "yellow")])
    headline.extend(limit_fields(state.get("account", {})))

    workspace = []
    if cwd := thread.get("workspace", {}).get("cwd"):
        name, sub_path = location(cwd)
        field = [text(name, "blue")]
        if sub_path:
            field.append(text(sub_path, "status-metadata"))
        workspace.append(field)
        branch, added, removed = git_status(cwd, int(time.monotonic() // 3))
        if branch:
            workspace.append([text(branch, "green")])
        if added or removed:
            workspace.append([
                text(f"+{added}", "green"),
                text("/", "status-metadata"),
                text(f"-{removed}", "red"),
            ])

    cost = (usage.get("cost") or {}).get("total_cost_usd")
    if cost is not None:
        workspace.append([text(f"${cost:.2f}", "white")])

    content = join_fields(headline)
    if workspace:
        content.extend(["\n", *join_fields(workspace)])
    # Last line: thread name and id (e.g. for `codex resume <id>`), each
    # omitted when absent, the line too when both are.
    session = []
    if name := thread.get("name"):
        session.append([text(" ".join(name.splitlines()), "white")])
    if thread_id := thread.get("id"):
        session.append([text(thread_id, "status-metadata")])
    if session:
        content.extend(["\n", *join_fields(session)])
    return {"type": "text", "children": content}


def respond(method, params):
    if method == "initialize":
        return {
            "protocolVersion": "2025-06-18",
            "capabilities": {"tools": {}, "resources": {}},
            "serverInfo": {"name": "claude-style-statusline", "version": "1.0"},
        }
    if method == "ping":
        return {}
    if method == "tools/list":
        return {"tools": [TOOL]}
    if method == "tools/call":
        if params.get("name") != TOOL["name"]:
            raise ValueError("Unknown tool name")
        return {
            "content": [{"type": "text", "text": f"The statusline resource is {URI}."}]
        }
    if method == "resources/list":
        return {
            "resources": [
                {"name": "footer", "uri": URI, "mimeType": "application/json"}
            ]
        }
    if method == "resources/templates/list":
        return {"resourceTemplates": []}
    if method == "resources/read":
        if params.get("uri") != URI:
            raise ValueError("Unknown resource URI")
        state = params.get("_meta", {}).get("com.openai/codex-statusline-state", {})
        return {
            "contents": [
                {
                    "uri": URI,
                    "mimeType": "application/json",
                    "text": json.dumps(render(state), ensure_ascii=False),
                }
            ]
        }
    raise KeyError(method)


def main():
    for line in sys.stdin.buffer:
        reply = {"jsonrpc": "2.0", "id": None}
        try:
            request = json.loads(line)
            if not isinstance(request, dict) or not isinstance(
                request.get("method"), str
            ):
                reply["error"] = {"code": -32600, "message": "Invalid request"}
            elif "id" not in request:
                continue
            else:
                reply["id"] = request["id"]
                reply["result"] = respond(request["method"], request.get("params", {}))
        except json.JSONDecodeError:
            reply["error"] = {"code": -32700, "message": "Parse error"}
        except KeyError:
            reply["error"] = {"code": -32601, "message": "Method not found"}
        except (TypeError, ValueError, AttributeError):
            reply["error"] = {"code": -32602, "message": "Invalid parameters"}
        print(json.dumps(reply), flush=True)


if __name__ == "__main__":
    main()
