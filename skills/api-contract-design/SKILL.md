---
name: api-contract-design
description: Thiết kế hợp đồng API/endpoint/event (OpenAPI/JSON schema/proto) trước khi code. Dùng ở plan, tasks.
---
# Skill: API Contract Design
## Nguyên tắc (Article VII, VIII)
- Hợp đồng là text/JSON, verify được; 1 contract / 1 khả năng.
- Định nghĩa input, output, lỗi, status; ví dụ request/response.
- Contract test phải có TRƯỚC khi implement (Article VIII).
## Quy trình
1. Từ data-model + user story -> liệt kê khả năng (capabilities).
2. Mỗi capability -> file trong contracts/ (vd OpenAPI path / proto rpc / event schema).
3. Thêm ví dụ + mã lỗi.
4. Ghi danh sách contract test tương ứng để tasks sinh task test.
