#!/bin/bash
SESSION_FILE="$HOME/.config/hypr/scripts/persist_session/session_apps.txt"
LOG_FILE="/tmp/hyprland_session_restore.log"

[[ ! -f "$SESSION_FILE" ]] && exit 0

> "$LOG_FILE"

while read -r cmd; do
    if [[ -n "$cmd" ]]; then
        $cmd &  # launch in background
        echo "[DEBUG] Launched $cmd" >> "$LOG_FILE"
    fi
done < "$SESSION_FILE"

# Delete session file after restoring
rm -f "$SESSION_FILE"
echo "[DEBUG] Deleted session file $SESSION_FILE" >> "$LOG_FILE"
