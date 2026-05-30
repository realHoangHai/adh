# AGENTS.md

Dự án dùng Agentics Harness (Spec-Driven, đa-agent).
Tuân thủ `memory/constitution.md`. Test-first là NON-NEGOTIABLE (Article IV).

## Pipeline

- **intake** (Business Analyst): Intake — chuẩn hoá brief khách hàng -> prompt `.codex/prompts/intake.md`
- **specify** (Product Spec Writer): Specify — sinh đặc tả WHAT/WHY -> prompt `.codex/prompts/specify.md`
- **clarify** (Requirements Clarifier): Clarify — giải quyết [NEEDS CLARIFICATION] -> prompt `.codex/prompts/clarify.md`
- **plan** (Tech Lead / Architect): Plan — kiến trúc & HOW -> prompt `.codex/prompts/plan.md`
- **tasks** (Delivery Planner): Tasks — phân rã công việc thực thi -> prompt `.codex/prompts/tasks.md`
- **implement-tdd** (Implementer): Implement — vòng lặp TDD red/green/refactor -> prompt `.codex/prompts/implement-tdd.md`
- **review** (Reviewer): Review — chất lượng, bảo mật, tuân thủ constitution -> prompt `.codex/prompts/review.md`
- **deliver** (Delivery Manager): Deliver — đóng gói & bàn giao -> prompt `.codex/prompts/deliver.md`

## Cách dùng

Chạy từng prompt theo thứ tự; chỉ sang stage sau khi gate PASS.
