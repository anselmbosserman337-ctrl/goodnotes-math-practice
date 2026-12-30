import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
d = json.loads((ROOT / "renderer" / "题目数据.json").read_text(encoding="utf-8"))
out = ["# 工科数学分析：题目摘抄", "", f"> 来源：{d['metadata']['source_url']}；已整理至第 {d['metadata']['last_content_page']} 页。", ""]
last = None
for q in d["questions"]:
    if q["section"] != last:
        out += [f"## {q['section']}", ""]
        last = q["section"]
    out += [f"### {int(q['id']):03d}　{q['original_label']}", "", "笔记页码：" + ", ".join(map(str, q["pages"])), "", q["text"], ""]
    if q.get("proof"):
        out += ["**证明**", "", q["proof"], ""]
    if q.get("answer"):
        out += ["**解答**", "", q["answer"], ""]
    if q.get("note"):
        out += ["> " + q["note"], ""]
(ROOT / "renderer" / "工科数学分析_题目摘抄.md").write_text("\n".join(out), encoding="utf-8")
print(f"wrote {len(d['questions'])} groups")
