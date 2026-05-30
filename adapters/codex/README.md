# Adapter: Codex
`scripts/compile-agents.sh --targets codex` sinh:
- `AGENTS.md` ở root — Codex tự đọc làm chỉ dẫn dự án.
- `.codex/prompts/<stage>.md` — prompt đầy đủ cho từng stage (đã nhúng constitution+skills+gate).

## Luồng dùng
Chạy lần lượt từng prompt trong sandbox; Codex hợp với stage cần chạy test thật/lặp tới Green
(implement-tdd, review).
