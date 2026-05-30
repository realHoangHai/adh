# Tasks — [Tên tính năng]

> Nguồn: plan.md, data-model.md, contracts/, spec.md
> Quy ước: [P]=song song được | (US#)=thuộc story nào | đường dẫn file chính xác bắt buộc.
> Thứ tự constitution: TEST trước CODE (Article IV).

## Phase 1 — Setup

- [ ] T001 Khởi tạo cấu trúc dự án — `./` — tool: any

## Phase 2 — Foundational (chặn các story)

- [ ] T010 [P] Contract test cho `contracts/xxx` (FAIL trước) — `tests/contract/xxx_test` — skill: api-contract-design — tool: claude
- [ ] T011 [P] Model [Entity] — `src/models/...` — (US1)

## Phase 3 — User Story 1 (P1)

- [ ] T020 Integration test US1 (FAIL trước) — `tests/integration/...` — skill: tdd-loop
- [ ] T021 Code tới Green cho US1 — `src/services/...` — skill: tdd-loop — depends: T020

## Phase 4 — User Story 2 (P2)

- [ ] T030 ...

## Nhóm song song an toàn

- Group A: T010, T011  (khác file, không phụ thuộc)
