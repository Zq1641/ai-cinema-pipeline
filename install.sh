#!/usr/bin/env bash
set -euo pipefail

# PONY ATELIER · AI Cinema Pipeline v3.2 — One-Line Installer
# Supports local execution (./install.sh) or piped curl execution:
#   curl -fsSL https://raw.githubusercontent.com/Zq1641/ai-cinema-pipeline/main/install.sh | bash
#   curl -fsSL https://raw.githubusercontent.com/Zq1641/ai-cinema-pipeline/main/install.sh | bash -s -- --lang zh --target cursor --with-deps

REPO_URL="${AI_CINEMA_REPO_URL:-https://github.com/Zq1641/ai-cinema-pipeline.git}"
BRANCH="${AI_CINEMA_BRANCH:-main}"

LANG_PACK="en"
TARGET="claude"
WITH_DEPS=0
DRY_RUN=0

usage() {
  cat <<'EOF'
PONY ATELIER · AI Cinema Pipeline v3.2 Installer

Usage:
  ./install.sh [options]
  curl -fsSL https://raw.githubusercontent.com/Zq1641/ai-cinema-pipeline/main/install.sh | bash -s -- [options]

Options:
  --lang <en|zh>         Skill language pack to install (default: en)
  --target <target>      Destination agent skills directory (default: claude):
                           claude       -> ~/.claude/skills
                           cursor       -> ~/.cursor/skills
                           antigravity  -> ~/.gemini/antigravity/skills
                           codex        -> ~/.codex/skills
                           project      -> ./.claude/skills (current working directory)
                           all          -> claude + cursor + antigravity + codex
  --with-deps            Install Python dependencies (python-docx openpyxl pillow)
  --dry-run              Preview install actions without copying files or running pip
  -h, --help             Show this help message

Examples:
  ./install.sh --lang en --target claude --with-deps
  ./install.sh --lang zh --target cursor
  ./install.sh --lang en --target all --dry-run
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --lang)
      [[ $# -ge 2 ]] || { echo "Error: --lang requires an argument (en|zh)" >&2; exit 1; }
      LANG_PACK="$2"
      shift 2
      ;;
    --target)
      [[ $# -ge 2 ]] || { echo "Error: --target requires an argument" >&2; exit 1; }
      TARGET="$2"
      shift 2
      ;;
    --with-deps)
      WITH_DEPS=1
      shift
      ;;
    --dry-run)
      DRY_RUN=1
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Unknown option: $1" >&2
      usage >&2
      exit 1
      ;;
  esac
done

if [[ "$LANG_PACK" != "en" && "$LANG_PACK" != "zh" ]]; then
  echo "Error: --lang must be 'en' or 'zh' (got '$LANG_PACK')." >&2
  exit 1
fi

resolve_target_dirs() {
  case "$1" in
    claude)      printf '%s\n' "${HOME}/.claude/skills" ;;
    cursor)      printf '%s\n' "${HOME}/.cursor/skills" ;;
    antigravity) printf '%s\n' "${HOME}/.gemini/antigravity/skills" ;;
    codex)       printf '%s\n' "${HOME}/.codex/skills" ;;
    project)     printf '%s\n' "$(pwd)/.claude/skills" ;;
    all)
      printf '%s\n' "${HOME}/.claude/skills"
      printf '%s\n' "${HOME}/.cursor/skills"
      printf '%s\n' "${HOME}/.gemini/antigravity/skills"
      printf '%s\n' "${HOME}/.codex/skills"
      ;;
    *)
      echo "Error: invalid --target '$1'. Use claude|cursor|antigravity|codex|project|all." >&2
      exit 1
      ;;
  esac
}

TARGET_DIRS=()
while IFS= read -r line; do
  TARGET_DIRS+=("$line")
done < <(resolve_target_dirs "$TARGET")

# Locate repo root if run locally; otherwise shallow-clone into a temporary directory
SCRIPT_DIR=""
if [[ -n "${BASH_SOURCE[0]:-}" && -f "${BASH_SOURCE[0]}" ]]; then
  SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
fi

CLEANUP_TMP=""
cleanup() {
  if [[ -n "$CLEANUP_TMP" && -d "$CLEANUP_TMP" ]]; then
    rm -rf "$CLEANUP_TMP"
  fi
}
trap cleanup EXIT

if [[ -n "$SCRIPT_DIR" && -d "$SCRIPT_DIR/$LANG_PACK/skills" ]]; then
  SOURCE_SKILLS_DIR="$SCRIPT_DIR/$LANG_PACK/skills"
else
  if [[ "$DRY_RUN" -eq 1 && -d "./$LANG_PACK/skills" ]]; then
    SOURCE_SKILLS_DIR="$(pwd)/$LANG_PACK/skills"
  else
    command -v git >/dev/null 2>&1 || { echo "Error: git is required for remote installation." >&2; exit 1; }
    CLEANUP_TMP="$(mktemp -d)"
    echo "Cloning Zq1641/ai-cinema-pipeline ($BRANCH) into temporary directory..."
    git clone --depth 1 --branch "$BRANCH" "$REPO_URL" "$CLEANUP_TMP/repo" >/dev/null 2>&1
    SOURCE_SKILLS_DIR="$CLEANUP_TMP/repo/$LANG_PACK/skills"
  fi
fi

if [[ ! -d "$SOURCE_SKILLS_DIR" ]]; then
  echo "Error: skills directory not found at $SOURCE_SKILLS_DIR" >&2
  exit 1
fi

SKILL_PATHS=()
for d in "$SOURCE_SKILLS_DIR"/*; do
  [[ -d "$d" ]] && SKILL_PATHS+=("$d")
done

if [[ "${#SKILL_PATHS[@]}" -eq 0 ]]; then
  echo "Error: no skill folders found in $SOURCE_SKILLS_DIR" >&2
  exit 1
fi

echo "=== PONY ATELIER · AI Cinema Pipeline v3.2 ==="
echo "Language pack : $LANG_PACK (${#SKILL_PATHS[@]} skills)"
echo "Source        : $SOURCE_SKILLS_DIR"

for dest_root in "${TARGET_DIRS[@]}"; do
  echo ""
  echo "Target        : $dest_root"
  if [[ "$DRY_RUN" -eq 1 ]]; then
    for sp in "${SKILL_PATHS[@]}"; do
      echo "  [dry-run] copy $(basename "$sp") -> $dest_root/$(basename "$sp")"
    done
  else
    mkdir -p "$dest_root"
    for sp in "${SKILL_PATHS[@]}"; do
      name="$(basename "$sp")"
      rm -rf "${dest_root:?}/$name"
      cp -R "$sp" "$dest_root/$name"
      find "$dest_root/$name" -name ".DS_Store" -delete 2>/dev/null || true
      echo "  + Installed $name"
    done
  fi
done

echo ""
if command -v python3 >/dev/null 2>&1; then
  if [[ "$WITH_DEPS" -eq 1 ]]; then
    if [[ "$DRY_RUN" -eq 1 ]]; then
      echo "[dry-run] python3 -m pip install python-docx openpyxl pillow"
    else
      echo "Installing Python dependencies (python-docx openpyxl pillow)..."
      python3 -m pip install --quiet python-docx openpyxl pillow
      echo "  + Python dependencies installed."
    fi
  else
    if python3 -c "import docx, openpyxl, PIL" >/dev/null 2>&1; then
      echo "Python check  : OK (python-docx, openpyxl, pillow available)"
    else
      echo "Python check  : Optional deps missing. Run with --with-deps or:"
      echo "                python3 -m pip install python-docx openpyxl pillow"
    fi
  fi
else
  echo "Python check  : python3 not found (needed only when running the 17 validator/export scripts)."
fi

echo ""
echo "Ready! Open your AI coding agent and start directing with:"
if [[ "$LANG_PACK" == "zh" ]]; then
  echo '  "呼叫 chief-director：我想拍一条 45 秒的赛博雨夜短片，主题是快递员在暴雨地铁站守护一枚玻璃药剂。我们先对齐 G0 并出剧本。"'
else
  echo '  "Call chief-director: I want to direct a 45-second noir sci-fi short about a courier guarding an amber glass vial in a rain-swept metro station. Let us align G0 and draft the screenplay."'
fi
