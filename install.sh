#!/usr/bin/env bash
set -euo pipefail

SRC_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DEST_DIR="$HOME/.skills/khatt-predict3"

mkdir -p "$DEST_DIR" \
  "$HOME/.gemini/config/skills" \
  "$HOME/.gemini/antigravity/skills" \
  "$HOME/.claude/skills" \
  "$HOME/.agents/skills" \
  "$HOME/.cursor/skills"

cp "$SRC_DIR/SKILL.md" "$SRC_DIR/gen.py" "$DEST_DIR/"

for target in \
  "$HOME/.gemini/config/skills/khatt-predict3" \
  "$HOME/.gemini/antigravity/skills/khatt-predict3" \
  "$HOME/.claude/skills/khatt-predict3" \
  "$HOME/.agents/skills/khatt-predict3" \
  "$HOME/.cursor/skills/khatt-predict3"
do
  rm -rf "$target"
  ln -s "$DEST_DIR" "$target" 2>/dev/null || cp -r "$DEST_DIR" "$target"
done

echo "Installed khatt-predict3 -> Antigravity, Claude Code, Codex CLI, and Cursor"
