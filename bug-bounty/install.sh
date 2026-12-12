#!/bin/sh
set -eu

SCRIPT_DIR="$(CDPATH= cd -- "$(dirname "$0")" && pwd)"
SRC_DIR="$SCRIPT_DIR/skills"
TARGET="user"
FORCE=0

usage() {
  cat <<'EOF'
Usage: ./install.sh [--user | --project [DIR]] [--force]

Options:
  --user           Install into ~/.config/nib/skills/ (default)
  --project [DIR]  Install into DIR/.nib/skills/ (defaults to current directory)
  --force          Overwrite existing skill directories
  -h, --help       Show this help
EOF
}

DEST=""
while [ $# -gt 0 ]; do
  case "$1" in
    --user)
      TARGET="user"
      shift
      ;;
    --project)
      TARGET="project"
      if [ $# -gt 1 ] && [ "${2#-}" = "$2" ]; then
        DEST="$2/.nib/skills"
        shift 2
      else
        DEST=".nib/skills"
        shift
      fi
      ;;
    --force)
      FORCE=1
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "unknown option: $1" >&2
      usage >&2
      exit 1
      ;;
  esac
done

if [ "$TARGET" = "user" ]; then
  HOME_DIR="${HOME:-${USERPROFILE:-}}"
  if [ -z "$HOME_DIR" ]; then
    echo "install.sh: HOME is not set" >&2
    exit 1
  fi
  DEST="$HOME_DIR/.config/nib/skills"
fi

mkdir -p "$DEST"

installed=0
skipped=0
for skill_dir in "$SRC_DIR"/*/; do
  [ -d "$skill_dir" ] || continue
  name="$(basename "$skill_dir")"
  dst="$DEST/$name"
  if [ -e "$dst" ] && [ "$FORCE" -ne 1 ]; then
    echo "kept existing: $dst (pass --force to overwrite)"
    skipped=$((skipped + 1))
    continue
  fi
  rm -rf "$dst"
  cp -R "$skill_dir" "$dst"
  echo "installed: $dst"
  installed=$((installed + 1))
done

echo "done: $installed installed, $skipped kept in $DEST"
if command -v nib >/dev/null 2>&1; then
  nib skills || true
fi
