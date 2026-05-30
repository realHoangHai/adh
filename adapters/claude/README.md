# Adapter: Claude

Sau khi `scripts/compile-agents.sh --targets claude`, harness sinh:

- `.claude/commands/<stage>.md` — gọi như slash command (vd `/intake`, `/plan`).
- `.claude/agents/<stage>.md` — subagent có frontmatter (name/description/tools) để Claude tự uỷ thác.
- `.claude/skills/<skill>/SKILL.md` — skills Claude tự kích hoạt khi liên quan.
- `CLAUDE.md` — memory trỏ về constitution + thứ tự pipeline.

## Luồng dùng

1. Mở repo engagement bằng Claude Code / Claude app.
2. Gọi command theo thứ tự pipeline; mỗi command đã nhúng constitution + skills + gate.
3. Hết stage -> `scripts/check-gate.sh <stage>` để tự soát trước khi sang stage kế.
