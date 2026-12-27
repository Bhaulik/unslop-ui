#!/usr/bin/env bash
# Install the unslop-ui skill for local coding agents.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")" && pwd)"
SRC="$ROOT/skills/unslop-ui"
NAME="unslop-ui"

usage() {
  cat <<'EOF'
Install unslop-ui for coding agents.

Usage:
  ./install.sh                 Install for every agent found on this machine
  ./install.sh --all           Same as default
  ./install.sh --claude        Claude Code (personal)
  ./install.sh --codex         Codex (personal)
  ./install.sh --cursor        Cursor (personal)
  ./install.sh --agents        ~/.agents/skills (shared)
  ./install.sh --project DIR   Install into a project (Claude, Cursor, Codex/agents)
  ./install.sh --copy          Copy files instead of symlinking
  ./install.sh --uninstall     Remove personal installs created by this script

Personal destinations:
  Claude Code   ~/.claude/skills/unslop-ui
  Codex         ~/.codex/skills/unslop-ui
  Cursor        ~/.cursor/skills/unslop-ui
  Shared        ~/.agents/skills/unslop-ui
EOF
}

MODE="link"
ACTION="install"
SCOPE="personal"
PROJECT=""
TARGETS=()

while [[ $# -gt 0 ]]; do
  case "$1" in
    -h|--help) usage; exit 0 ;;
    --all) TARGETS=(claude codex cursor agents) ;;
    --claude) TARGETS+=(claude) ;;
    --codex) TARGETS+=(codex) ;;
    --cursor) TARGETS+=(cursor) ;;
    --agents) TARGETS+=(agents) ;;
    --copy) MODE="copy" ;;
    --uninstall) ACTION="uninstall" ;;
    --project)
      SCOPE="project"
      PROJECT="${2:-}"
      if [[ -z "$PROJECT" ]]; then
        echo "error: --project needs a directory" >&2
        exit 1
      fi
      shift
      ;;
    *)
      echo "error: unknown argument $1" >&2
      usage
      exit 1
      ;;
  esac
  shift
done

if [[ ${#TARGETS[@]} -eq 0 ]]; then
  TARGETS=(claude codex cursor agents)
fi

dest_for() {
  local agent="$1"
  if [[ "$SCOPE" == "project" ]]; then
    case "$agent" in
      claude) echo "$PROJECT/.claude/skills/$NAME" ;;
      cursor) echo "$PROJECT/.cursor/skills/$NAME" ;;
      codex|agents) echo "$PROJECT/.agents/skills/$NAME" ;;
    esac
  else
    case "$agent" in
      claude) echo "$HOME/.claude/skills/$NAME" ;;
      codex) echo "$HOME/.codex/skills/$NAME" ;;
      cursor) echo "$HOME/.cursor/skills/$NAME" ;;
      agents) echo "$HOME/.agents/skills/$NAME" ;;
    esac
  fi
}

install_one() {
  local dest="$1"
  mkdir -p "$(dirname "$dest")"
  rm -rf "$dest"
  if [[ "$MODE" == "copy" ]]; then
    cp -R "$SRC" "$dest"
    # Keep extensions next to the skill so extra rules travel with it.
    mkdir -p "$dest/extensions"
    cp -R "$ROOT/extensions/." "$dest/extensions/"
  else
    ln -s "$SRC" "$dest"
  fi
  echo "installed  $dest"
}

uninstall_one() {
  local dest="$1"
  if [[ -e "$dest" || -L "$dest" ]]; then
    rm -rf "$dest"
    echo "removed    $dest"
  fi
}

if [[ ! -f "$SRC/SKILL.md" ]]; then
  echo "error: missing $SRC/SKILL.md" >&2
  exit 1
fi

for agent in "${TARGETS[@]}"; do
  dest="$(dest_for "$agent")"
  if [[ "$ACTION" == "uninstall" ]]; then
    uninstall_one "$dest"
  else
    install_one "$dest"
  fi
done

if [[ "$ACTION" == "install" ]]; then
  cat <<EOF

Done. Try: "unslop this screen" or "this looks AI-generated, clean it up".

Project extras: add markdown files under extensions/ in this repo,
or drop .unslop-ui/rules.md into a consuming project.
EOF
fi
