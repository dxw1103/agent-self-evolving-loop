"""Build the single-file edition on stdout from the canonical skill."""
from pathlib import Path

root = Path(__file__).resolve().parents[1] / "skills" / "agent-self-evolving-loop"
body = (root / "SKILL.md").read_text(encoding="utf-8")
for link, label in [
    ("[assets](assets/)", "附录「空白模板」"),
    ("[虚构案例](references/example.md)", "附录「模拟案例」"),
    ("[进阶模式](references/review.md)", "附录「进阶模式」"),
]:
    assert link in body
    body = body.replace(link, label)
print(body)
for title, file in [("模拟案例", "example.md"), ("进阶模式", "review.md")]:
    print("## 附录 · " + title)
    print((root / "references" / file).read_text(encoding="utf-8"))
print("## 附录 · 空白模板\n\n仅复制对应代码块内的正文到缺失文件。")
for file in ["README.md", "lessons.md", "rules-changelog.md", "archive.md"]:
    print(f"\n### {file}\n\n```markdown")
    print((root / "assets" / file).read_text(encoding="utf-8"), end="")
    print("```")
print("\n## MIT License\n")
print((root.parents[1] / "LICENSE").read_text(encoding="utf-8").split("\n", 1)[1].strip())
