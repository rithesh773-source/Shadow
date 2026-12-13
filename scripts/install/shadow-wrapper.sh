#!/usr/bin/env bash
# shadow-wrapper.sh — symlinked to ~/.local/bin/shadow.
# Activates the managed venv and execs the real shadow CLI.

SHADOW_HOME="${SHADOW_HOME:-$HOME/.shadow}"
VENV="$SHADOW_HOME/.venv"

if [[ ! -d "$VENV" ]]; then
    echo "shadow: venv not found at $VENV" >&2
    echo "Re-run the installer: curl -fsSL https://rithesh773.github.io/Shadow/install.sh | bash" >&2
    exit 1
fi

exec "$VENV/bin/shadow" "$@"
