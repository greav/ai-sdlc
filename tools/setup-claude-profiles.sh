#!/usr/bin/env bash
# setup-claude-profiles.sh
#
# Main profile   : ~/.claude         (personal, as is; all history stays here)
# Extra profiles : ~/.claude-<name>  (own login, shared history/skills/agents/plugins)
#
# Usage:
#   ./tools/setup-claude-profiles.sh [name]                   set up a profile (default name: work)
#                                                              and the alias claude-<name>
#   ./tools/setup-claude-profiles.sh [name] --share-settings  share settings.json with the main profile
#                                                              (first setup only; later it stays a separate copy)
#   ./tools/setup-claude-profiles.sh [name] --no-backup       skip the backup of ~/.claude
#   ./tools/setup-claude-profiles.sh check [name]             check one profile, or all of them without a name
#                                                              (run after Claude Code updates)
#
# The script is idempotent: running it again breaks nothing, only adds missing links and refreshes aliases.
# The backup is made only on the first setup of a profile, while ~/.claude-<name> does not exist yet.

set -euo pipefail

MAIN="$HOME/.claude"
MAIN_JSON="$HOME/.claude.json"
ZSHRC="$HOME/.zshrc"
MARK_BEGIN="# >>> claude profiles >>>"
MARK_END="# <<< claude profiles <<<"

# What the profiles share through symlinks
SHARED=(CLAUDE.md keybindings.json agents commands skills plugins hooks output-styles projects file-history todos plans)

info() { printf '\033[1;34m▸\033[0m %s\n' "$*"; }
ok()   { printf '\033[1;32m✓\033[0m %s\n' "$*"; }
warn() { printf '\033[1;33m!\033[0m %s\n' "$*"; }
die()  { printf '\033[1;31m✗\033[0m %s\n' "$*" >&2; exit 1; }

problems=0

# Names of the existing extra profiles: ~/.claude-<name> folders with their own .claude.json
list_profiles() {
  local d
  for d in "$HOME"/.claude-*/; do
    d="${d%/}"
    if [ ! -L "$d" ] && [ -f "$d/.claude.json" ]; then echo "${d##*/.claude-}"; fi
  done
}

# Creates a missing shared item in the main profile so the link to it exists from the start:
# otherwise Claude Code in the extra profile creates a plain folder and the profiles drift apart
ensure_item() {
  local item="$1"
  [ -e "$MAIN/$item" ] && return 0
  case "$item" in
    CLAUDE.md) : > "$MAIN/$item" ;;
    *.json) return 0 ;;  # an empty file is invalid JSON; the link appears on a rerun once the file exists
    *) mkdir -p "$MAIN/$item" ;;
  esac
  ok "$item — created empty in $MAIN"
}

link_item() {
  local dir="$1" item="$2"
  [ -e "$MAIN/$item" ] || return 0
  if [ -L "$dir/$item" ]; then
    ok "$item — already a link"
  elif [ -e "$dir/$item" ]; then
    warn "$item — exists in $dir as a plain file/folder, skipping (sort it out by hand)"
  else
    ln -s "$MAIN/$item" "$dir/$item"
    ok "$item — link created"
  fi
}

# Rewrites the alias block in .zshrc from the profiles that exist now, so it never goes stale
update_aliases() {
  local name block tmp
  block="$MARK_BEGIN"
  for name in $(list_profiles); do
    block="$block
alias claude-$name='CLAUDE_CONFIG_DIR=\$HOME/.claude-$name claude'"
  done
  block="$block
$MARK_END"

  info "Aliases in $ZSHRC"
  if ! grep -qxF "$MARK_BEGIN" "$ZSHRC" 2>/dev/null; then
    printf '\n%s\n' "$block" >> "$ZSHRC"
    ok "added"
    return 0
  fi
  grep -qxF "$MARK_END" "$ZSHRC" || die "$ZSHRC has \"$MARK_BEGIN\" without \"$MARK_END\" — fix the block by hand"

  tmp=$(mktemp)
  BLOCK="$block" awk -v b="$MARK_BEGIN" -v e="$MARK_END" '
    $0 == b { print ENVIRON["BLOCK"]; skip = 1; next }
    skip    { if ($0 == e) skip = 0; next }
            { print }' "$ZSHRC" > "$tmp"
  if cmp -s "$tmp" "$ZSHRC"; then
    ok "up to date"
  else
    cat "$tmp" > "$ZSHRC"  # writes through a symlinked .zshrc and keeps its permissions
    ok "updated"
  fi
  rm -f "$tmp"
}

check_links() {
  local name="$1" dir="$HOME/.claude-$1" item
  [ -d "$dir" ] && [ ! -L "$dir" ] || die "$dir not found or is a symlink"

  info "Profile $name: shared items"
  for item in "${SHARED[@]}"; do
    [ -e "$MAIN/$item" ] || continue
    if [ -L "$dir/$item" ]; then
      [ -e "$dir/$item" ] || { warn "$item — broken link"; problems=1; }
    elif [ -e "$dir/$item" ]; then
      warn "$item — no longer a link (overwritten?)"; problems=1
    else
      warn "$item — link missing (rerun the setup script)"; problems=1
    fi
  done

  if [ -L "$dir/settings.json" ]; then
    ok "settings.json — shared (link)"
  elif [ -f "$dir/settings.json" ]; then
    ok "settings.json — separate file (expected unless you used --share-settings)"
  fi

  [ -f "$dir/.claude.json" ] && ok ".claude.json of the profile is in place" \
    || { warn ".claude.json missing in $dir — the next start will run onboarding again"; problems=1; }
}

# Shows which account each profile is logged in to; warns about a missing login and about two
# profiles on the same account (e.g. /login picked up the browser's session of the other account)
check_accounts() {
  local name file cmd email org dup seen=""
  info "Accounts"
  for name in personal "$@"; do
    if [ "$name" = personal ]; then
      file="$MAIN_JSON" cmd=claude
    else
      file="$HOME/.claude-$name/.claude.json" cmd="claude-$name"
    fi
    email=$(jq -r '.oauthAccount.emailAddress // empty' "$file" 2>/dev/null || true)
    if [ -z "$email" ]; then
      warn "$name — not logged in yet (run $cmd, then /login)"; problems=1
      continue
    fi
    org=$(jq -r '.oauthAccount.organizationName // empty' "$file")
    dup=$(printf '%s' "$seen" | awk -F '\t' -v e="$email" '$1 == e { print $2; exit }')
    if [ -n "$dup" ]; then
      warn "$name — $email, the same account as $dup"; problems=1
    else
      ok "$name — $email${org:+ ($org)}"
    fi
    seen="$seen$email"$'\t'"$name"$'\n'
  done
}

check() {
  local names="${1:-}" name
  [ -n "$names" ] || names=$(list_profiles)
  [ -n "$names" ] || die "No profiles found in $HOME/.claude-*, run the setup first"
  for name in $names; do check_links "$name"; done
  # shellcheck disable=SC2086  # names are validated: no spaces
  check_accounts $names
  [ "$problems" -eq 0 ] && ok "All good" || warn "There are issues, see above"
}

setup() {
  local name="$1" share_settings="$2" backup="$3" dir="$HOME/.claude-$1" item

  info "Preflight checks"
  [ -d "$MAIN" ] && [ ! -L "$MAIN" ] || die "$MAIN not found or is a symlink"
  [ -f "$MAIN_JSON" ] || die "$MAIN_JSON not found — run claude at least once"
  command -v jq >/dev/null || die "jq is required: brew install jq"
  command -v claude >/dev/null || warn "claude not found in PATH — the aliases will work once it is installed"
  [ -L "$dir" ] && die "$dir is a symlink. Remove the link (rm \"$dir\", no trailing slash) and run again"
  ok "ok"

  if [ "$backup" = 1 ] && [ ! -d "$dir" ]; then
    local ts; ts=$(date +%Y%m%d-%H%M%S)
    info "Backing up to $HOME/.claude.bak-$ts"
    cp -Rp "$MAIN" "$HOME/.claude.bak-$ts"
    cp -p "$MAIN_JSON" "$HOME/.claude.json.bak-$ts"
    ok "done"
  fi

  info "Profile $name: $dir"
  mkdir -p "$dir"
  for item in "${SHARED[@]}"; do ensure_item "$item"; link_item "$dir" "$item"; done

  if [ "$share_settings" = 1 ]; then
    if [ -f "$dir/settings.json" ] && [ ! -L "$dir/settings.json" ]; then
      warn "settings.json — already a separate copy; --share-settings works only on the first setup"
    else
      link_item "$dir" settings.json
    fi
  elif [ ! -e "$dir/settings.json" ] && [ -f "$MAIN/settings.json" ]; then
    cp -p "$MAIN/settings.json" "$dir/settings.json"
    ok "settings.json — copied (separate)"
  fi

  if [ -e "$dir/.claude.json" ]; then
    ok ".claude.json already exists — leaving it alone (it holds the profile's login)"
  else
    # Carry over only what is not tied to the account: folder trust and project settings,
    # onboarding, install, terminal, theme, MCP. Claude Code fetches models, limits and consents after login
    jq '{projects, hasCompletedOnboarding, lastOnboardingVersion, installMethod,
         autoUpdates, autoUpdatesProtectedForNative, githubRepoPaths, mcpServers, theme,
         shiftEnterKeyBindingInstalled, optionAsMetaKeyInstalled, hasIdeOnboardingBeenShown}
        | with_entries(select(.value != null))' "$MAIN_JSON" > "$dir/.claude.json"
    chmod 600 "$dir/.claude.json"
    ok ".claude.json — settings carried over without account data"
  fi

  update_aliases

  echo
  check "$name"
  cat <<EOF

Next steps, by hand:
  1. source ~/.zshrc
  2. claude → /status  (should show the personal account; if not — /logout, /login)
  3. claude-$name → /login with the account for this profile → /status
  4. Optional: /config → a different theme in claude-$name so the profiles are easy to tell apart
EOF
}

mode=setup
name=""
share_settings=0
backup=1
for arg in "$@"; do
  case "$arg" in
    check) mode=check ;;
    --share-settings) share_settings=1 ;;
    --no-backup) backup=0 ;;
    -h|--help) awk 'NR > 1 && /^#/ { sub(/^# ?/, ""); print; next } NR > 1 { exit }' "$0"; exit 0 ;;
    -*) die "Unknown option: $arg (see --help)" ;;
    *) [ -z "$name" ] || die "Only one profile name is allowed (see --help)"; name="$arg" ;;
  esac
done

if [ -n "$name" ]; then
  [[ "$name" =~ ^[a-z0-9][a-z0-9_-]*$ ]] || die "Profile name: lowercase letters, digits, - and _ only"
  [ "$name" != personal ] || die "personal is the main profile ($MAIN), pick another name"
fi

if [ "$mode" = check ]; then check "$name"; else setup "${name:-work}" "$share_settings" "$backup"; fi
