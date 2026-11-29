#!/bin/bash
# Set this Mac up to keep this clone current, once per Mac (safe to run again):
#   - a LaunchAgent runs scripts/auto-update.sh hourly and at login (log: ~/Library/Logs/charles-skills/update.log);
#   - Claude Code's SessionStart hook runs `scripts/auto-update.sh --status`, so every session warns while the pull
#     is stuck. Pass more settings.json paths for other Claude config folders (a Relay profile's, say).
#
#   scripts/install-auto-update.sh [extra settings.json ...]
set -euo pipefail
repo="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
label=com.charles.update-charles-skills
plist="$HOME/Library/LaunchAgents/$label.plist"
log="$HOME/Library/Logs/charles-skills/update.log"
mkdir -p "$(dirname "$plist")" "$(dirname "$log")"

cat > "$plist" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>Label</key><string>$label</string>
  <key>ProgramArguments</key><array><string>/bin/bash</string><string>$repo/scripts/auto-update.sh</string></array>
  <key>RunAtLoad</key><true/>
  <key>StartInterval</key><integer>3600</integer>
  <key>StandardOutPath</key><string>$log</string>
  <key>StandardErrorPath</key><string>$log</string>
</dict></plist>
EOF
launchctl bootout "gui/$(id -u)/$label" 2>/dev/null || true
launchctl bootstrap "gui/$(id -u)" "$plist"
echo "launch agent: $plist (hourly and at login; log $log)"

for settings in "$HOME/.claude/settings.json" "$@"; do
  /usr/bin/python3 - "$settings" "$repo/scripts/auto-update.sh --status" <<'PY'
import json, os, sys
path, command = sys.argv[1], sys.argv[2]
settings = json.load(open(path)) if os.path.exists(path) else {}
starts = settings.setdefault("hooks", {}).setdefault("SessionStart", [])
if any(h.get("command", "").endswith("auto-update.sh --status") for e in starts for h in e.get("hooks", [])):
    print("hook: already in", path)
else:
    starts.append({"hooks": [{"type": "command", "command": command, "timeout": 5}]})
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path + ".tmp", "w") as f:
        json.dump(settings, f, indent=2)
        f.write("\n")
    os.replace(path + ".tmp", path)
    print("hook: added to", path)
PY
done
