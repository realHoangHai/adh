# Agentics Harness

> Harness đa-agent **Spec-Driven** để tự động hoá toàn bộ vòng đời engagement:
> **nhận brief khách → spec → clarify → plan → tasks → TDD → review → bàn giao.**
> Lấy mô hình từ GitHub Spec Kit (SDD: constitution + /specify /plan /tasks) và mở rộng thành
> pipeline 8 stage có gate, skills tái dùng, và biên dịch ra Claude / Codex / Cursor.

## Ý tưởng cốt lõi (mượn từ Spec Kit + harness phổ biến)

1. **Spec là nguồn chân lý** — code phục vụ spec, không ngược lại.
2. **Constitution bất biến** — bộ nguyên tắc enforce qua *gate* giữa các stage.
3. **Template ràng buộc LLM** — buộc tách WHAT/HOW, đánh dấu `[NEEDS CLARIFICATION]`, test-first.
4. **Một nguồn → nhiều tool** — `agentics.yaml` biên dịch ra format riêng cho từng agent/tool.
5. **Lớp override** — `profiles/<khách>/overrides > packs > core` để custom mà không sửa core.

## Cây thư mục

```text
agentics.yaml            # SINGLE SOURCE OF TRUTH: pipeline, targets, resolution_order
memory/                  # constitution.md (bất biến) + glossary
pipeline/<NN-stage>/     # mỗi stage: agent.md (prompt) + gate.md (checklist exit)
skills/<skill>/SKILL.md  # kỹ năng tái dùng cho nhiều agent & tool
templates/               # artifact scaffolds: intake/spec/plan/tasks/review/handover...
profiles/<name>/         # override theo khách hàng (constitution/skills/templates)
adapters/{claude,codex,cursor}/  # tài liệu cách map sang từng tool
scripts/                 # new-engagement, run-stage, check-gate, compile-agents
engagements/<name>/      # OUTPUT: mỗi bài toán khách hàng 1 thư mục
```

## Pipeline (8 stage)

| # | Stage         | Role             | Vào → Ra                                             | Article enforce |
|---|---------------|------------------|------------------------------------------------------|-----------------|
| 0 | intake        | Business Analyst | brief.md → intake.md                                 | II, III         |
| 1 | specify       | Spec Writer      | intake → spec.md                                     | II, III, V      |
| 2 | clarify       | Clarifier        | spec → spec(+Clarifications)                         | III             |
| 3 | plan          | Tech Lead        | spec → plan/research/data-model/contracts/quickstart | V–IX            |
| 4 | tasks         | Delivery Planner | plan → tasks.md + task-instructions                  | IV, V           |
| 5 | implement-tdd | Implementer      | tasks → src/ tests/ (red→green→refactor)             | IV, VI, VIII    |
| 6 | review        | Reviewer         | code → review.md                                     | I, IV, V, VII   |
| 7 | deliver       | Delivery Manager | → handover/CHANGELOG/demo-script                     | I, IX           |

Mỗi stage **dừng ở gate**; chỉ sang stage kế khi gate PASS.

## Bắt đầu nhanh

```bash
# 1) Biên dịch agent cho các tool (sinh .claude/ .codex/ .cursor/)
scripts/compile-agents.sh --profile _default --targets claude,codex,cursor

# 2) Tạo engagement mới cho 1 khách hàng
scripts/new-engagement.sh acme-app

# 3) Dán brief khách vào engagements/acme-app/brief.md, rồi chạy từng stage:
scripts/run-stage.sh acme-app intake     # in constitution+prompt+skills+gate cho agent
#   ... đưa output cho Claude/Codex/Cursor, lưu intake.md ...
scripts/check-gate.sh intake             # tự soát gate
scripts/run-stage.sh acme-app specify
scripts/run-stage.sh acme-app clarify
scripts/run-stage.sh acme-app plan
scripts/run-stage.sh acme-app tasks
scripts/run-stage.sh acme-app implement-tdd
scripts/run-stage.sh acme-app review
scripts/run-stage.sh acme-app deliver
```

## Tuỳ biến cho từng đề bài

- **Khách mới, siết quy tắc**: tạo `profiles/<khách>/overrides/...` (vd siết security, thêm
  ràng buộc constitution). Resolution_order đảm bảo override thắng core. Xem
  `profiles/example-fintech-sme/` làm mẫu (chỉ siết, không nới — Article X).
- **Đổi pipeline**: sửa `agentics.yaml` (thêm/bớt stage, đổi skills, đổi tool ưu tiên) rồi
  `compile-agents.sh` lại.
- **Đổi giọng artifact**: sửa `templates/` hoặc override theo profile.

## Vì sao dùng được cho nhiều bài toán

Core (constitution + pipeline + skills + templates) là chung. Phần đặc thù khách nằm trọn trong
`profiles/<khách>/` và `engagements/<khách>/`. Một harness, nhiều khách, không đụng core.

## Phụ thuộc

- bash, python3 (+ PyYAML cho compiler). Không cần dịch vụ ngoài để chạy harness.
