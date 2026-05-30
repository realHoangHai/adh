# Adapter: Cursor
`scripts/compile-agents.sh --targets cursor` sinh:
- `.cursor/rules/<stage>.mdc` — rule (alwaysApply=false, bật theo ngữ cảnh).
- `.cursor/commands/<stage>.md` — command gọi trong Cursor.

## Luồng dùng
Cursor hợp với vòng lặp TDD trong IDE (implement-tdd): sửa-chạy-test nhanh ngay trên file.
