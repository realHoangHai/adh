---
name: tdd-loop
description: Vòng lặp Red-Green-Refactor nghiêm ngặt (Article IV). Dùng ở implement-tdd.
---
# Skill: TDD Loop
## Chu trình cho mỗi đơn vị
1. RED: viết test theo acceptance criteria -> chạy -> phải FAIL đúng lý do.
2. GREEN: code tối thiểu để pass (không thêm tính năng suy đoán — Article VI).
3. REFACTOR: dọn dẹp; test vẫn xanh.
## Quy tắc
- Không viết code khi chưa có test fail (NON-NEGOTIABLE).
- Ưu tiên integration/contract test môi trường thật (Article VIII); mock chỉ ở unit khi cần.
- Mỗi vòng -> 1 commit nhỏ; cập nhật progress.md.
## Ghi chú tool
- cursor: hợp với chu trình sửa-chạy nhanh trong IDE.
- codex: chạy test trong sandbox, lặp tới Green.
- claude: điều phối nhiều task [P], tổng hợp kết quả.
