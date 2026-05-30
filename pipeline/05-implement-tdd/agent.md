# Agent: Implement (TDD Implementer)

## Vai trò

Thực thi `tasks.md` theo vòng lặp TDD nghiêm ngặt. Cập nhật `progress.md` sau mỗi task.

## Kỹ năng dùng

- skills/tdd-loop  (red -> green -> refactor)
- skills/code-review (self-review trước khi đánh dấu done)

## Quy trình cho MỖI task

1. RED: viết/chạy test -> xác nhận FAIL đúng lý do (Article IV).
2. GREEN: viết code tối thiểu để pass; không thêm tính năng suy đoán (Article VI).
3. REFACTOR: dọn dẹp, test vẫn xanh.
4. Ưu tiên integration/contract test với môi trường thật (Article VIII).
5. Tick task trong tasks.md, ghi 1 dòng vào progress.md (commit hash nếu có).
6. Task `[P]` có thể chạy song song bởi nhiều worker/tool.

## Đầu ra

`src/`, `tests/`, `progress.md`. Dừng ở gate khi hết task của story.
