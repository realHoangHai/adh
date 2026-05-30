#!/usr/bin/env bash
# Tạo một engagement mới (1 bài toán khách hàng).
# Dùng: scripts/new-engagement.sh <ten-engagement> [profile]
source "$(dirname "$0")/common.sh"
NAME="${1:?Cần tên engagement}"; PROFILE="${2:-$PROFILE}"
DIR="$(eng_dir "$NAME")"
[ -d "$DIR" ] && { echo "Đã tồn tại: $DIR"; exit 1; }
mkdir -p "$DIR/specs" "$DIR/contracts"
cat > "$DIR/brief.md" <<BRIEF
# Brief khách hàng — $NAME
> Dán brief thô của khách vào đây, rồi chạy: scripts/run-stage.sh $NAME intake
BRIEF
cat > "$DIR/state.md" <<STATE
# State — $NAME
profile: $PROFILE
stage_hien_tai: (chưa bắt đầu)
lich_su:
STATE
log "Tạo engagement tại $DIR (profile=$PROFILE)"
log "Bước tiếp: điền brief.md rồi 'scripts/run-stage.sh $NAME intake'"
