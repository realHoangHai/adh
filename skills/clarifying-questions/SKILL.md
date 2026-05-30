---
name: clarifying-questions
description: Đặt câu hỏi làm rõ đúng trọng tâm, theo độ phủ rủi ro, không hỏi thừa. Dùng ở intake, specify, clarify.
---
# Skill: Clarifying Questions

## Khi nào dùng
Khi brief/spec có vùng mờ, mâu thuẫn, hoặc giả định ngầm.

## Nguyên tắc
- Hỏi cái có rủi ro cao nhất / ảnh hưởng kiến trúc trước (auth, data ownership, scale, compliance).
- Ưu tiên câu hỏi đóng kèm options để khách trả lời nhanh.
- KHÔNG hỏi cái suy ra được từ context. KHÔNG đoán thay khách (Article III).
- Gom câu hỏi theo chủ đề, tối đa ~5 câu/lượt.

## Quy trình
1. Liệt kê mọi `[NEEDS CLARIFICATION]` + giả định ngầm.
2. Chấm điểm rủi ro (cao/trung/thấp).
3. Soạn câu hỏi đóng theo nhóm.
4. Ghi Q&A vào artifact (intake Open questions / spec Clarifications) kèm ngày.

## Ghi chú theo tool
- claude: dùng để sinh nội dung cho công cụ hỏi tương tác (mỗi câu 2-4 option).
- codex/cursor: in ra danh sách câu hỏi đánh số để người dùng trả lời trong chat.
