#!/usr/bin/env bash
# In gate checklist của 1 stage để tự kiểm trước khi sang stage kế.
source "$(dirname "$0")/common.sh"
STAGE="${1:?stage_id}"
cat "$HARNESS_ROOT/$(stage_field "$STAGE" gate)"
