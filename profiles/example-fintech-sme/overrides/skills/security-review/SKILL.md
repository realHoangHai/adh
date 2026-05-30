---
name: security-review
description: (OVERRIDE fintech) Bảo mật + tuân thủ tài chính. Siết hơn bản core.
---
# Skill: Security Review (fintech SME override)
Kế thừa checklist core, BỔ SUNG bắt buộc:
- [ ] Mã hoá dữ liệu nhạy cảm at-rest và in-transit (không tuỳ chọn).
- [ ] Audit log mọi giao dịch tiền tệ, bất biến (append-only).
- [ ] Phân tách quyền theo vai trò + nguyên tắc 4-eyes cho lệnh tài chính.
- [ ] Kiểm tra yêu cầu lưu trữ/han chế dữ liệu theo quy định địa phương.
- [ ] Rate limit + chống replay cho API thanh toán.
Mức finding "thiếu mã hoá / thiếu audit log" = blocker mặc định.
