#!/usr/bin/env bash
# Chuẩn bị & in prompt cho 1 stage của engagement; copy template artifact tương ứng.
# Dùng: scripts/run-stage.sh <engagement> <stage_id>
source "$(dirname "$0")/common.sh"
NAME="${1:?engagement}"; STAGE="${2:?stage_id}"
DIR="$(eng_dir "$NAME")"; [ -d "$DIR" ] || { echo "Không thấy engagement $NAME"; exit 1; }
DSTAGE_DIR="$(stage_field "$STAGE" dir)"
[ -n "$DSTAGE_DIR" ] || { echo "Stage lạ: $STAGE"; exit 1; }

# Copy template tương ứng vào engagement nếu chưa có
case "$STAGE" in
  intake)  cp -n "$HARNESS_ROOT/templates/intake-template.md" "$DIR/intake.md" 2>/dev/null || true;;
  specify) cp -n "$HARNESS_ROOT/templates/spec-template.md"   "$DIR/specs/spec.md" 2>/dev/null || true;;
  plan)    cp -n "$HARNESS_ROOT/templates/plan-template.md"   "$DIR/specs/plan.md" 2>/dev/null || true
           cp -n "$HARNESS_ROOT/templates/research-template.md" "$DIR/specs/research.md" 2>/dev/null || true
           cp -n "$HARNESS_ROOT/templates/data-model-template.md" "$DIR/specs/data-model.md" 2>/dev/null || true;;
  tasks)   cp -n "$HARNESS_ROOT/templates/tasks-template.md"  "$DIR/specs/tasks.md" 2>/dev/null || true;;
  review)  cp -n "$HARNESS_ROOT/templates/review-template.md" "$DIR/specs/review.md" 2>/dev/null || true;;
  deliver) cp -n "$HARNESS_ROOT/templates/handover-template.md" "$DIR/handover.md" 2>/dev/null || true;;
esac

echo "========================================================"
echo " STAGE: $STAGE  | engagement: $NAME  | profile: $PROFILE"
echo "========================================================"
echo "[Constitution] -------------------------------------------------"
cat "$HARNESS_ROOT/memory/constitution.md"
echo; echo "[Agent prompt] -------------------------------------------------"
cat "$HARNESS_ROOT/$DSTAGE_DIR/agent.md"
echo; echo "[Skills] -------------------------------------------------------"
for s in $(stage_field "$STAGE" skills | tr -d '[],'); do
  echo "----- skill: $s -----"; cat "$HARNESS_ROOT/skills/$s/SKILL.md" 2>/dev/null || echo "(thiếu)"
done
echo; echo "[Gate] ---------------------------------------------------------"
cat "$HARNESS_ROOT/$(stage_field "$STAGE" gate)"
echo "========================================================"
echo ">> Đưa toàn bộ output ở trên cho agent (Claude/Codex/Cursor) cùng artifact đầu vào trong $DIR"
echo ">> stage hiện tại: $STAGE" >> "$DIR/state.md"
