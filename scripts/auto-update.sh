#!/bin/bash
# Keep this clone on origin/main and its design, editing and qol skills linked into ~/.claude/skills and
# ~/.agents/skills (drops stay uninstalled: Charles, 20 Nov 2026). launchd runs it hourly and at login on each of
# Charles' Macs; scripts/install-auto-update.sh sets that up.
#
#   scripts/auto-update.sh            pull, relink, and alert once the pull has been stuck for 3 hours
#   scripts/auto-update.sh --status   for Claude Code's SessionStart hook: a warning while it's stuck, else nothing
#
# The pull gets stuck when the clone can't fast-forward: it's on another branch, it has commits GitHub doesn't, or
# uncommitted edits touch files the new commits change. Nothing here commits, stashes or discards anyone's work: it
# names what's in the way, in a notification on this Mac and at the start of every Claude Code session, because a
# pull that failed quietly once left this Mac's skills five days behind (46 skipped pulls, 24-29 Nov 2026).
export PATH="/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin"
repo="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
state="${XDG_STATE_HOME:-$HOME/.local/state}/charles-skills"
STUCK_AFTER=$((3 * 3600))      # three hourly runs in a row
OFFLINE_AFTER=$((24 * 3600))   # a Mac that can't reach GitHub for a day
REMIND_EVERY=$((12 * 3600))    # the notification repeats at most this often; the session warning shows every time

if [ "${1:-}" = "--status" ]; then
  [ -f "$state/stuck" ] || exit 0
  msg="$(sed 's/\\/\\\\/g; s/"/\\"/g' "$state/stuck")"
  hint="If those are your edits or commits, commit and push them from that clone; if not, tell Charles."
  printf '{"systemMessage": "%s", "hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": "%s %s"}}\n' \
    "$msg" "$msg" "$hint"
  exit 0
fi

mkdir -p "$state"
cd "$repo" || exit 0
echo "== $(date '+%F %T')"
now=$(date +%s)
reason=""
branch="$(git symbolic-ref --short -q HEAD)"
if ! git fetch --quiet origin; then
  reason="it can't reach GitHub"
elif [ "$branch" != "main" ]; then
  reason="the clone is on ${branch:-a detached HEAD}, not main"
else
  behind=$(git rev-list --count HEAD..origin/main)
  ahead=$(git rev-list --count origin/main..HEAD)
  if [ "$behind" -gt 0 ]; then
    if out="$(git merge --ff-only --quiet origin/main 2>&1)"; then
      echo "pulled $behind commit(s)"
    elif [ "$ahead" -gt 0 ]; then
      reason="it has $ahead commit(s) GitHub doesn't, so it can't fast-forward"
    else
      # git lists the files in the way, each on a line that starts with a tab
      files="$(printf '%s\n' "$out" | awk '/^\t/ { sub(/^\t/, ""); n++; if (n <= 3) l = l (n > 1 ? ", " : "") $0 }
                                             END { if (n > 3) l = l " and " n - 3 " more"; print l }')"
      reason="uncommitted edits to ${files:-files} clash with new commits"
    fi
  fi
fi
"$repo/scripts/link-skills.sh" design editing qol   # every shelf but drops

if [ -z "$reason" ]; then
  [ -f "$state/since" ] && echo "back in sync"
  rm -f "$state/since" "$state/stuck" "$state/alerted"
  exit 0
fi
echo "pull skipped: $reason"
[ -f "$state/since" ] || echo "$now" > "$state/since"
since=$(cat "$state/since")
limit=$STUCK_AFTER
[ "$reason" = "it can't reach GitHub" ] && limit=$OFFLINE_AFTER
if [ $((now - since)) -lt $limit ]; then
  rm -f "$state/stuck"
  exit 0
fi
mac="$(scutil --get ComputerName 2>/dev/null || hostname -s)"
hours=$(( (now - since) / 3600 ))
echo "charles-skills on $mac hasn't updated for ${hours}h: $reason ($repo)." > "$state/stuck"
last=$(cat "$state/alerted" 2>/dev/null || echo 0)
if [ $((now - last)) -ge $REMIND_EVERY ]; then
  osascript -e 'on run argv' -e 'display notification (item 1 of argv) with title (item 2 of argv)' -e 'end run' \
    "$reason" "charles-skills hasn't updated for ${hours}h" >/dev/null 2>&1
  echo "$now" > "$state/alerted"
  echo "alerted"
fi
exit 0
