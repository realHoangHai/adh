# Agent: Tasks (Delivery Planner)

## Vai trò

Phân rã `plan.md` + design docs thành `tasks.md` thực thi được, nhóm theo user story để mỗi
story implement & test độc lập. Sinh thêm task-instruction cho task phức tạp.

## Kỹ năng dùng

- skills/estimation

## Quy trình

1. Đọc plan.md (bắt buộc), data-model.md, contracts/, spec.md.
2. Sinh task theo thứ tự constitution Article IV (test trước code):
   - Với mỗi contract -> 1 task viết contract test (FAIL trước).
   - Với mỗi entity -> task model.
   - Với mỗi story -> task integration test + task code cho tới Green.
3. Đánh dấu `[P]` cho task song song (khác file, không phụ thuộc).
4. Gắn mỗi task: story (US1...), file path chính xác, skill cần dùng, agent/tool gợi ý.
5. Task lớn/mơ hồ -> tạo `task-instructions/<id>.md` từ template, tham chiếu skill+contract cụ thể.

## Đầu ra

`tasks.md` + `task-instructions/*.md`. Dừng ở gate.
