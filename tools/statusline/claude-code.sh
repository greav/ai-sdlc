#!/bin/bash
# Claude Code status line
# Shows: model + effort/thinking | context usage | 5h session usage % + reset | 7d weekly usage % | cwd | git branch | session lines +added/-removed | session cost + duration/api duration | session name | session id

input=$(cat)

# Parse the whole JSON payload in a single jq call: one value per output
# line, read back below with a `while read` loop into an array. NOTE: do not
# switch this to @tsv + `IFS=$'\t' read`. Tab is IFS-whitespace, so `read`
# collapses consecutive tabs, and any empty field (missing
# effort/thinking/rate_limits, which is the common case) shifts every later
# field out of alignment. One value per line has no such collapsing
# behavior, so empty fields stay in place. Also do not switch the loop below
# to `mapfile`: it was added in bash 4.0, but macOS ships bash 3.2, and this
# script runs under `bash` per settings.json.
fields=$(printf '%s' "$input" | jq -r '
  [
    (.model.display_name // "unknown"),
    (.effort.level // ""),
    (.thinking.enabled // false | tostring),
    (.workspace.current_dir // .cwd // "."),
    (.context_window.total_input_tokens // 0 | tostring),
    (.context_window.context_window_size // 0 | tostring),
    (.context_window.used_percentage // "" | tostring),
    (.rate_limits.five_hour.used_percentage // "" | tostring),
    (.rate_limits.five_hour.resets_at // "" | tostring),
    (.rate_limits.seven_day.used_percentage // "" | tostring),
    (.cost.total_lines_added // 0 | tostring),
    (.cost.total_lines_removed // 0 | tostring),
    (.cost.total_cost_usd // "" | tostring),
    (.cost.total_duration_ms // "" | tostring),
    (.cost.total_api_duration_ms // "" | tostring),
    (.session_name // ""),
    (.session_id // "")
  ] | .[]
' 2>/dev/null)

if [ $? -ne 0 ] || [ -z "$fields" ]; then
  exit 0
fi

vals=()
while IFS= read -r line; do
  vals+=("$line")
done <<EOF
$fields
EOF

model="${vals[0]}"
effort="${vals[1]}"
thinking="${vals[2]}"
cwd="${vals[3]}"
used_tokens="${vals[4]}"
ctx_size="${vals[5]}"
used_pct="${vals[6]}"
five_hour_used_pct="${vals[7]}"
five_hour_resets_at="${vals[8]}"
seven_day_used_pct="${vals[9]}"
lines_added="${vals[10]:-0}"
lines_removed="${vals[11]:-0}"
total_cost_usd="${vals[12]}"
total_duration_ms="${vals[13]}"
total_api_duration_ms="${vals[14]}"
session_name="${vals[15]}"
session_id="${vals[16]}"

dir_name=$(basename "$cwd")

# Git branch and location (skip optional locks so we never block on a
# concurrent git op). Location is the main clone's folder name, plus
# ":<worktree>" inside a linked worktree: --git-common-dir points at the main
# clone's .git even from a worktree, wherever the worktree lives. Outside git
# it stays the cwd's folder name.
branch=""
sub_path=""
if git -C "$cwd" --no-optional-locks rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  branch=$(git -C "$cwd" --no-optional-locks branch --show-current 2>/dev/null)
  git_info=$(git -C "$cwd" --no-optional-locks rev-parse --path-format=absolute --git-common-dir --show-toplevel 2>/dev/null)
  # Path of the cwd inside the work tree ("src/pkg/", empty at the root).
  prefix=$(git -C "$cwd" --no-optional-locks rev-parse --show-prefix 2>/dev/null)
  common_dir=$(printf '%s\n' "$git_info" | sed -n 1p)
  toplevel=$(printf '%s\n' "$git_info" | sed -n 2p)
  if [ -n "$common_dir" ] && [ -n "$toplevel" ]; then
    main_root=$(dirname "$common_dir")
    dir_name=$(basename "$main_root")
    if [ "$main_root" != "$toplevel" ]; then
      dir_name="${dir_name}:$(basename "$toplevel")"
    fi
    # Subfolder shown after the name only off the root; deeper than two
    # levels it keeps the last two: "/…/fixtures/pages".
    prefix="${prefix%/}"
    if [ -n "$prefix" ]; then
      sub_path=$(printf '%s' "$prefix" | awk -F/ '{
        if (NF > 2) { printf "/\xe2\x80\xa6/%s/%s", $(NF-1), $NF }
        else { printf "/%s", $0 }
      }')
    fi
  fi
fi

format_tokens() {
  awk -v n="$1" 'BEGIN { if (n >= 1000) { printf "%.1fk", n/1000 } else { printf "%d", n } }'
}

used_fmt=$(format_tokens "$used_tokens")
total_fmt=$(format_tokens "$ctx_size")

# Human-readable duration from milliseconds, e.g. "45m" or "1h5m" (hours
# omitted once under an hour).
format_duration() {
  awk -v ms="$1" 'BEGIN {
    sec = int(ms / 1000)
    h = int(sec / 3600)
    m = int((sec % 3600) / 60)
    if (h > 0) { printf "%dh%dm", h, m } else { printf "%dm", m }
  }'
}

cost_str=""
if [ -n "$total_cost_usd" ]; then
  cost_str=$(awk -v c="$total_cost_usd" 'BEGIN { printf "$%.2f", c }')
fi

duration_str=""
if [ -n "$total_duration_ms" ]; then
  duration_str=$(format_duration "$total_duration_ms")
fi

api_duration_str=""
if [ -n "$total_api_duration_ms" ]; then
  api_duration_str=$(format_duration "$total_api_duration_ms")
fi

# Countdown until the 5-hour rate limit window resets, e.g. "2h14m" or "47m"
# (hours omitted once under an hour; clamped to "0m" once the window has
# already reset).
five_hour_str=""
if [ -n "$five_hour_resets_at" ]; then
  now_epoch=$(date +%s)
  diff=$(( ${five_hour_resets_at%.*} - now_epoch ))
  if [ "$diff" -lt 0 ]; then diff=0; fi
  hrs=$(( diff / 3600 ))
  mins=$(( (diff % 3600) / 60 ))
  if [ "$hrs" -gt 0 ]; then
    five_hour_str="${hrs}h${mins}m"
  else
    five_hour_str="${mins}m"
  fi
fi

effort_str=""
if [ -n "$effort" ]; then
  effort_str="/${effort}"
elif [ "$thinking" = "true" ]; then
  effort_str="/thinking"
fi

DIM='\033[2m'
RESET='\033[0m'
CYAN='\033[2;36m'
BLUE='\033[2;34m'
GREEN='\033[2;32m'
YELLOW='\033[2;33m'
MAGENTA='\033[2;35m'
RED='\033[2;31m'
WHITE='\033[2;37m'

printf "${CYAN}%s%s${RESET}" "$model" "$effort_str"

if [ -n "$used_pct" ]; then
  printf " ${DIM}|${RESET} ${YELLOW}%s/%s (%.0f%%)${RESET}" "$used_fmt" "$total_fmt" "$used_pct"
fi

if [ -n "$five_hour_used_pct" ] || [ -n "$five_hour_str" ]; then
  printf " ${DIM}|${RESET} ${MAGENTA}5h"
  if [ -n "$five_hour_used_pct" ]; then
    printf " %.0f%%" "$five_hour_used_pct"
  fi
  if [ -n "$five_hour_str" ]; then
    printf ' '
    printf '\xe2\x86\xbb'
    printf "%s" "$five_hour_str"
  fi
  printf "${RESET}"
fi

if [ -n "$seven_day_used_pct" ]; then
  printf " ${DIM}|${RESET} ${MAGENTA}7d %.0f%%${RESET}" "$seven_day_used_pct"
fi

printf "\n"

printf "${BLUE}%s${RESET}" "$dir_name"
if [ -n "$sub_path" ]; then
  printf "${DIM}%s${RESET}" "$sub_path"
fi

if [ -n "$branch" ]; then
  printf " ${DIM}|${RESET} ${GREEN}%s${RESET}" "$branch"
fi

# Compact session diff stat, e.g. " +42/-7" (omitted when nothing changed yet)
if [ "$lines_added" != "0" ] || [ "$lines_removed" != "0" ]; then
  printf " ${DIM}|${RESET} ${GREEN}+%s${RESET}${DIM}/${RESET}${RED}-%s${RESET}" "$lines_added" "$lines_removed"
fi

# Compact session cost + wall/api duration, e.g. " $0.42 12m (api 5m)"
if [ -n "$cost_str" ] || [ -n "$duration_str" ]; then
  printf " ${DIM}|${RESET} ${WHITE}%s" "$cost_str"
  if [ -n "$duration_str" ]; then
    printf " %s" "$duration_str"
  fi
  if [ -n "$api_duration_str" ]; then
    printf " (api %s)" "$api_duration_str"
  fi
  printf "${RESET}"
fi

# Last line: session name (custom via --name/--rename, or an AI-generated
# title) and session id (e.g. for `claude --resume <id>`); each is omitted
# when absent, the line too when both are.
if [ -n "$session_name" ] || [ -n "$session_id" ]; then
  printf "\n"
  if [ -n "$session_name" ]; then
    printf "${WHITE}%s${RESET}" "$session_name"
  fi
  if [ -n "$session_name" ] && [ -n "$session_id" ]; then
    printf " ${DIM}|${RESET} "
  fi
  if [ -n "$session_id" ]; then
    printf "${DIM}%s${RESET}" "$session_id"
  fi
fi

printf "\n"
