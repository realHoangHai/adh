#!/usr/bin/env bash
# Wrapper gọi compiler python sinh file cho Claude/Codex/Cursor.
source "$(dirname "$0")/common.sh"
python3 "$HARNESS_ROOT/scripts/compile-agents.py" "$@"
