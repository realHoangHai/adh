# Plan — [Tên tính năng]

> Nguồn: spec.md + memory/constitution.md | Đây là nơi nói HOW.

## Kiến trúc tổng quan

[Sơ đồ/diễn giải ngắn, high-level]

## Cấu trúc dự án (chọn 1, <=3 module — Article VI)

```text
src/        tests/
 ├ models/   ├ contract/
 ├ services/ ├ integration/
 └ ...       └ unit/
```

## Mapping Requirement -> Quyết định kỹ thuật (Article V)

| Req ID | Quyết định | Lý do | Nguồn (research.md) |
|--------|------------|-------|---------------------|
| FR-1   |            |       |                     |

## Pre-Implementation Gates

### Simplicity Gate (Article VI)

- [ ] <=3 module?  - [ ] Không future-proofing?

### Anti-Abstraction Gate (Article VI)

- [ ] Dùng framework trực tiếp?  - [ ] Một biểu diễn model duy nhất?

### Integration-First Gate (Article VIII)

- [ ] Contracts đã định nghĩa?  - [ ] Contract test đã liệt kê?

## Complexity Tracking (ngoại lệ vượt gate)

| Vi phạm | Vì sao cần | Tại sao phương án đơn giản hơn không đủ |
|---------|------------|-----------------------------------------|

## Phụ thuộc artifacts

- research.md, data-model.md, contracts/, quickstart.md
