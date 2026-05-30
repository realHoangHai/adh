---
name: code-review
description: Soát chất lượng code và đối chiếu constitution. Dùng ở implement (self) và review.
---
# Skill: Code Review
## Trục soát
- Đúng spec & truy vết (Article I, V): mọi requirement có code+test.
- Test-first & coverage hợp lý (Article IV).
- Đơn giản: phát hiện over-engineering, abstraction thừa (Article VI).
- Đọc hiểu: tên rõ, hàm nhỏ, lỗi xử lý tường minh.
- Không panic/crash ngầm ở biên service (trả lỗi tường minh).
## Đầu ra
Bảng finding (mức + file + đề xuất). Blocker chặn deliver.
