#!/bin/bash
# save_session.sh
# Save open apps for Hyprland as commands

SESSION_FILE="$HOME/.config/hypr/scripts/persist_session/session_apps.txt"
LOG_FILE="/tmp/hyprland_session_save.log"
mkdir -p "$(dirname "$SESSION_FILE")"

# Map window classes to commands
declare -A CLASS_TO_CMD=(
    ["firefox"]="firefox"
    ["code-oss"]="code"   # VSCode
    ["kitty"]="kitty"
)

# Apps to ignore
IGNORE_CLASSES=("Hyprland" "Waybar" "PolkitAuthenticationAgent" "kitty")

> "$SESSION_FILE"
> "$LOG_FILE"

echo "[DEBUG] Saving session..." | tee -a "$LOG_FILE"

# Iterate all hyprland windows
hyprctl clients | awk '/class: / {print $2}' | while read -r win_class; do
    # Skip ignored classes
    skip=false
    for ignore in "${IGNORE_CLASSES[@]}"; do
        [[ "$win_class" == "$ignore" ]] && skip=true && break
    done
    [[ "$skip" == true ]] && continue

    # Get launch command from mapping
    cmd="${CLASS_TO_CMD[$win_class]}"
    if [[ -n "$cmd" ]]; then
        echo "$cmd" >> "$SESSION_FILE"
        echo "[DEBUG] Saved $cmd for class $win_class" >> "$LOG_FILE"
    else
        echo "[DEBUG] No command mapping for class $win_class, skipping" >> "$LOG_FILE"
    fi
done

echo "[DEBUG] Session saved to $SESSION_FILE" | tee -a "$LOG_FILE"
