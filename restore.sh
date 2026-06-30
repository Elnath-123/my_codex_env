#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PAPER_DEST="${1:-$HOME/Documents/paper}"
CODEX_DEST="$HOME/.codex"

echo "Restoring paper workspace to: $PAPER_DEST"
mkdir -p "$PAPER_DEST"
rsync -a "$SCRIPT_DIR/paper_workspace/" "$PAPER_DEST/"

echo "Restoring Codex portable config to: $CODEX_DEST"
mkdir -p "$CODEX_DEST"
rsync -a "$SCRIPT_DIR/codex_home/" "$CODEX_DEST/"

echo
echo "Done."
echo "Next steps:"
echo "1. Log in to Codex again or configure your API key on this machine."
echo "2. Review $CODEX_DEST/config.toml for old absolute paths such as /Users/lirongqing.8."
echo "3. Restart Codex so skills and plugins are reloaded."
