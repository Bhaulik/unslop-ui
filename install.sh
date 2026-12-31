#!/usr/bin/env bash
# Install the unslop skills for local coding agents. Works with the bash that ships with macOS.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")" && pwd)"
SKILLS=(unslop-web unslop-mobile unslop-video)
OLD="unslop-ui"

usage() {
  cat <<'EOF'
Install the unslop skills: unslop-web, unslop-mobile and unslop-video.

Usage:
  ./install.sh                 All three, for Claude Code, Codex, Cursor and ~/.agents
  ./install.sh --only video    Just one of them: web, mobile or video (repeat for two)
  ./install.sh --claude        Only Claude Code. Also --codex, --cursor, --agents
  ./install.sh --project DIR   Into one project instead of your home folder
  ./install.sh --copy          Copy the files instead of linking to this folder
  ./install.sh --uninstall     Remove what this script installed

If the older unslop-ui skill is linked to this folder, installing replaces it.
A folder this script did not create is left alone.
EOF
}

MODE="link"; ACTION="install"; PROJECT=""; TARGETS=(); ONLY=()
MARK=".installed-by-unslop"

while [[ $# -gt 0 ]]; do
  case "$1" in
    -h|--help) usage; exit 0 ;;
    --all) TARGETS=(claude codex cursor agents) ;;
    --claude|--codex|--cursor|--agents) TARGETS+=("${1#--}") ;;
    --copy) MODE="copy" ;;
    --uninstall) ACTION="uninstall" ;;
    --only)
      case "${2:-}" in
        web|mobile|video) ONLY+=("unslop-$2") ;;
        *) echo "error: --only needs web, mobile or video" >&2; exit 1 ;;
      esac
      shift ;;
    --project)
      PROJECT="${2:-}"
      [[ -d "$PROJECT" ]] || { echo "error: --project needs an existing folder" >&2; exit 1; }
      shift ;;
    *) echo "error: unknown option $1" >&2; usage >&2; exit 1 ;;
  esac
  shift
done

if [[ ${#ONLY[@]} -gt 0 ]]; then SKILLS=("${ONLY[@]}"); fi
if [[ ${#TARGETS[@]} -eq 0 ]]; then
  if [[ -n "$PROJECT" ]]; then TARGETS=(claude cursor agents); else TARGETS=(claude codex cursor agents); fi
fi

BASE="${PROJECT:-$HOME}"
folder_for() {
  if [[ -n "$PROJECT" && "$1" == "codex" ]]; then echo "$BASE/.agents/skills"; else echo "$BASE/.$1/skills"; fi
}

# True when we made it: a link into this repo, or a copy with our marker file.
ours() {
  if [[ -L "$1" ]]; then
    case "$(readlink "$1")" in "$ROOT"/*) return 0 ;; *) return 1 ;; esac
  fi
  [[ -f "$1/$MARK" ]]
}

remove() {
  if [[ -L "$1" ]]; then rm "$1"; else rm -rf "$1"; fi
}

skipped=0
for agent in "${TARGETS[@]}"; do
  dir="$(folder_for "$agent")"
  names=("${SKILLS[@]}")
  if [[ ${#ONLY[@]} -eq 0 ]]; then names+=("$OLD"); fi
  for name in "${names[@]}"; do
    dest="$dir/$name"
    if [[ -e "$dest" || -L "$dest" ]]; then
      if ours "$dest"; then
        remove "$dest"
        if [[ "$ACTION" == "uninstall" || "$name" == "$OLD" ]]; then echo "removed    $dest"; fi
      else
        echo "left alone $dest (not installed by this script)"
        if [[ "$name" != "$OLD" && "$ACTION" == "install" ]]; then skipped=1; fi
        continue
      fi
    fi
    if [[ "$ACTION" == "uninstall" || "$name" == "$OLD" ]]; then continue; fi
    mkdir -p "$dir"
    if [[ "$MODE" == "copy" ]]; then
      cp -R "$ROOT/skills/$name" "$dest"
      touch "$dest/$MARK"
    else
      ln -s "$ROOT/skills/$name" "$dest"
    fi
    echo "installed  $dest"
  done
done

if [[ "$ACTION" == "install" ]]; then
  echo
  if [[ $skipped -eq 1 ]]; then echo "Some skills were skipped. Move the folders listed above, then run this again."; fi
  echo 'Open a new session and try: "unslop this screen", "unslop this app" or "unslop this video".'
fi
exit $skipped
