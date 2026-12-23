#!/usr/bin/env bash
set -euo pipefail

# Reviewer-Grade AI Research Agent Kit v1.0.1 — Installer
# Copies skills, rubrics, scripts, and tool adapters into a target research project
# for Claude Code, Cursor, and/or OpenAI Codex.

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGET_DIR=""
TOOLS="all"
DRY_RUN=0

usage() {
  cat <<'EOF'
Usage: ./install.sh --target <project_dir> [--tool claude|cursor|codex|all] [--dry-run]

Options:
  --target <dir>   Target research repository directory (required)
  --tool <name>    Tool adapter to install: claude, cursor, codex, or all (default: all)
  --dry-run        Print planned actions without writing any files
  -h, --help       Show this help message
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --target) TARGET_DIR="${2:-}"; shift 2 ;;
    --tool)   TOOLS="${2:-all}"; shift 2 ;;
    --dry-run) DRY_RUN=1; shift ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Unknown option: $1" >&2; usage; exit 1 ;;
  esac
done

if [[ -z "$TARGET_DIR" ]]; then
  echo "Error: --target <project_dir> is required." >&2
  usage
  exit 1
fi

case "$TOOLS" in
  all|claude|cursor|codex) ;;
  *) echo "Error: --tool must be one of: claude, cursor, codex, all" >&2; exit 1 ;;
esac

run_cmd() {
  if [[ "$DRY_RUN" -eq 1 ]]; then
    echo "[DRY-RUN] $*"
  else
    eval "$@"
  fi
}

echo "=== Reviewer-Grade AI Research Agent Kit v1.0.1 Installer ==="
echo "Source : $SCRIPT_DIR"
echo "Target : $TARGET_DIR"
echo "Tools  : $TOOLS"
echo "Mode   : $([[ "$DRY_RUN" -eq 1 ]] && echo DRY-RUN || echo INSTALL)"
echo ""

run_cmd "mkdir -p \"$TARGET_DIR\""
run_cmd "mkdir -p \"$TARGET_DIR/research-kit/scripts\" \"$TARGET_DIR/research-kit/rubrics\""
run_cmd "cp -r \"$SCRIPT_DIR/scripts/\"* \"$TARGET_DIR/research-kit/scripts/\""
run_cmd "cp -r \"$SCRIPT_DIR/rubrics/\"* \"$TARGET_DIR/research-kit/rubrics/\""

if [[ "$TOOLS" == "all" || "$TOOLS" == "claude" ]]; then
  run_cmd "mkdir -p \"$TARGET_DIR/.claude/skills\""
  run_cmd "cp -r \"$SCRIPT_DIR/skills/\"* \"$TARGET_DIR/.claude/skills/\""
  run_cmd "cp \"$SCRIPT_DIR/CLAUDE.md\" \"$TARGET_DIR/CLAUDE.md\""
fi

if [[ "$TOOLS" == "all" || "$TOOLS" == "cursor" ]]; then
  run_cmd "mkdir -p \"$TARGET_DIR/.cursor/rules\""
  run_cmd "cp -r \"$SCRIPT_DIR/.cursor/rules/\"* \"$TARGET_DIR/.cursor/rules/\""
  run_cmd "mkdir -p \"$TARGET_DIR/research-kit/skills\""
  run_cmd "cp -r \"$SCRIPT_DIR/skills/\"* \"$TARGET_DIR/research-kit/skills/\""
fi

if [[ "$TOOLS" == "all" || "$TOOLS" == "codex" ]]; then
  run_cmd "mkdir -p \"$TARGET_DIR/.codex/skills\""
  run_cmd "cp -r \"$SCRIPT_DIR/skills/\"* \"$TARGET_DIR/.codex/skills/\""
  run_cmd "cp \"$SCRIPT_DIR/AGENTS.md\" \"$TARGET_DIR/AGENTS.md\""
fi

echo ""
echo "Done. Next steps:"
echo "  1. Open $TARGET_DIR in Claude Code, Cursor, or Codex."
echo "  2. Run a quick preflight: python3 research-kit/scripts/check_latex_preflight.py --help"
