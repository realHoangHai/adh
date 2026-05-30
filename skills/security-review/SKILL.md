---
name: security-review
description: Threat model nhẹ + checklist bảo mật. Dùng ở plan (sơ bộ) và review (đầy đủ).
---
# Skill: Security Review
## Threat model nhanh (STRIDE rút gọn)
Spoofing, Tampering, Repudiation, Info disclosure, DoS, Elevation.
## Checklist
- [ ] Secrets không hardcode; dùng env/secret manager.
- [ ] Input validation & output encoding.
- [ ] AuthN/AuthZ đúng cho từng endpoint (least privilege).
- [ ] Dữ liệu nhạy cảm: mã hoá khi lưu/truyền.
- [ ] Dependency: không lib có CVE nghiêm trọng.
- [ ] Log không lộ PII/secret.
## Đầu ra
Finding theo mức blocker/major/minor ghi vào review.md.
