#!/usr/bin/env python3
"""
compile-agents.py — Biên dịch pipeline (agentics.yaml) thành file đặc thù cho từng tool.

Sinh ra:
  .claude/commands/<stage>.md     (slash command)
  .claude/agents/<stage>.md        (subagent có frontmatter)
  .claude/skills/<skill>/SKILL.md  (copy từ skills/)
  CLAUDE.md                        (memory: trỏ về constitution + pipeline)
  AGENTS.md                        (memory cho Codex)
  .codex/prompts/<stage>.md        (prompt cho Codex)
  .cursor/rules/<stage>.mdc        (rule cho Cursor)
  .cursor/commands/<stage>.md      (command cho Cursor)

Áp dụng resolution_order: profiles/<PROFILE>/overrides > packs > core.
Dùng: python3 scripts/compile-agents.py [--profile NAME] [--targets claude,codex,cursor]
"""
import os, sys, shutil, argparse, yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load_cfg():
    with open(os.path.join(ROOT, "agentics.yaml")) as f:
        return yaml.safe_load(f)
    return None


def resolve(profile, relpath):
    """Tìm file theo thứ tự ưu tiên: overrides > packs > core."""
    candidates = [
        os.path.join(ROOT, "profiles", profile, "overrides", relpath),
        os.path.join(ROOT, "profiles", profile, "packs", relpath),
        os.path.join(ROOT, relpath),
    ]
    for c in candidates:
        if os.path.exists(c):
            return c
    return os.path.join(ROOT, relpath)

def read(path):
    with open(path) as f:
        return f.read()

def write(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(content)

def stage_body(cfg, profile, stage):
    """Lắp ráp nội dung agent: constitution + role + agent.md + skills + gate + I/O."""
    const = read(resolve(profile, cfg["memory"]["constitution"]))
    agent = read(resolve(profile, os.path.join(stage["dir"], "agent.md")))
    gate = read(resolve(profile, stage["gate"]))
    skills = stage.get("skills", [])
    skills_txt = ""
    for s in skills:
        sp = resolve(profile, os.path.join("skills", s, "SKILL.md"))
        if os.path.exists(sp):
            skills_txt += f"\n\n<skill id=\"{s}\">\n{read(sp)}\n</skill>"
    io = (f"\n## Inputs\n- " + "\n- ".join(stage.get("inputs", [])) +
          f"\n\n## Outputs\n- " + "\n- ".join(stage.get("outputs", [])))
    nxt = stage.get("next") or "—(kết thúc pipeline)"
    return f"""# {stage['title']}
Stage id: `{stage['id']}` | Role: **{stage['role']}** | Next: `{nxt}`
{io}

---
{agent}

---
## GATE (phải PASS trước khi sang stage kế)
{gate}

---
<constitution>
{const}
</constitution>
{skills_txt}
"""

def compile_claude(cfg, profile):
    out = []
    t = cfg["targets"]["claude"]
    # memory
    write(os.path.join(ROOT, t["memory_file"]),
          f"# CLAUDE.md\nDự án dùng Agentics Harness. Tuân thủ `memory/constitution.md`.\n"
          f"Pipeline: " + " -> ".join(s["id"] for s in cfg["pipeline"]) +
          "\nMỗi stage có slash command trong .claude/commands/ và subagent trong .claude/agents/.\n")
    # skills (copy)
    for s in sorted({sk for st in cfg["pipeline"] for sk in st.get("skills", [])}):
        src = resolve(profile, os.path.join("skills", s, "SKILL.md"))
        if os.path.exists(src):
            write(os.path.join(ROOT, t["skills_dir"], s, "SKILL.md"), read(src))
    # commands + subagents
    for st in cfg["pipeline"]:
        body = stage_body(cfg, profile, st)
        write(os.path.join(ROOT, t["commands_dir"], f"{st['id']}.md"), body)
        sub = (f"---\nname: {st['id']}\ndescription: {st['title']}\n"
               f"tools: Read, Write, Edit, Bash, Grep, Glob\n---\n{body}")
        write(os.path.join(ROOT, t["subagents_dir"], f"{st['id']}.md"), sub)
        out.append(st["id"])
    return f"claude: commands+agents cho {len(out)} stage, skills copied"

def compile_codex(cfg, profile):
    t = cfg["targets"]["codex"]
    lines = ["# AGENTS.md", "", "Dự án dùng Agentics Harness (Spec-Driven, đa-agent).",
             "Tuân thủ `memory/constitution.md`. Test-first là NON-NEGOTIABLE (Article IV).",
             "", "## Pipeline", ""]
    for st in cfg["pipeline"]:
        lines.append(f"- **{st['id']}** ({st['role']}): {st['title']} -> prompt `.codex/prompts/{st['id']}.md`")
    lines += ["", "## Cách dùng", "Chạy từng prompt theo thứ tự; chỉ sang stage sau khi gate PASS."]
    write(os.path.join(ROOT, t["memory_file"]), "\n".join(lines) + "\n")
    for st in cfg["pipeline"]:
        write(os.path.join(ROOT, t["prompts_dir"], f"{st['id']}.md"), stage_body(cfg, profile, st))
    return f"codex: AGENTS.md + {len(cfg['pipeline'])} prompts"

def compile_cursor(cfg, profile):
    t = cfg["targets"]["cursor"]
    for st in cfg["pipeline"]:
        body = stage_body(cfg, profile, st)
        mdc = (f"---\ndescription: {st['title']}\nglobs: \nalwaysApply: false\n---\n{body}")
        write(os.path.join(ROOT, t["rules_dir"], f"{st['id']}.mdc"), mdc)
        write(os.path.join(ROOT, t["commands_dir"], f"{st['id']}.md"), body)
    return f"cursor: {len(cfg['pipeline'])} rules + commands"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--profile", default=os.environ.get("PROFILE", "_default"))
    ap.add_argument("--targets", default="claude,codex,cursor")
    args = ap.parse_args()
    cfg = load_cfg()
    targets = [x.strip() for x in args.targets.split(",") if x.strip()]
    fns = {"claude": compile_claude, "codex": compile_codex, "cursor": compile_cursor}
    print(f"Profile: {args.profile} | Targets: {targets}")
    for tg in targets:
        if tg in fns:
            print("  ✓", fns[tg](cfg, args.profile))
        else:
            print("  ! bỏ qua target lạ:", tg)
    print("Done. Commit các thư mục .claude/ .codex/ .cursor/ nếu muốn versioning.")

if __name__ == "__main__":
    main()
