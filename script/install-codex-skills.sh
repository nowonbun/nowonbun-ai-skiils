#!/usr/bin/env bash
set -euo pipefail
# Python 3.11+ 필요. 기존 환경 변수 인터페이스를 유지합니다.
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGET_DIR="${TARGET_DIR:-$HOME/workspace-target}"
SOURCE_ROOT="${SOURCE_ROOT:-$(cd "$SCRIPT_DIR/.." && pwd)}"
SKILL_SOURCE_DIR="${SKILL_SOURCE_DIR:-codex-skills}"
PYTHON="${PYTHON:-python3}"
exec "$PYTHON" -X utf8 "$SCRIPT_DIR/install_codex_skills.py" --source-root "$SOURCE_ROOT" --target-dir "$TARGET_DIR" --skill-source-dir "$SKILL_SOURCE_DIR"
