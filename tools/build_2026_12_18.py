#!/usr/bin/env python3
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "_site"
BASE = Path("/tmp/site-base")
NEW_PAGES = Path("/tmp/goodnotes-pages")
sys.path.insert(0, str(ROOT / "renderer" / "design"))
from layout import apply_design


def markdown(data):
    out = ["# 工科数学分析：例题与定理证明", "",
           f"整理日期：{data['metadata']['snapshot_date']}  ",
           f"原笔记：{data['metadata']['source_url']}  ",
           f"共 {len(data['questions'])} 组；原笔记 {data['metadata']['source_page_count']} 页。", ""]
    section = None
    for item in data["questions"]:
        if item["section"] != section:
            section = item["section"]
            out += [f"## {section}", ""]
        out += [f"### {item['id']:03d}　{item['original_label']}", "",
                f"笔记页码：{', '.join(map(str, item['pages']))}", "", item["text"], ""]
        if item.get("proof"):
            out += ["**证明**", "", item["proof"], ""]
        if item.get("answer"):
            out += ["**解答**", "", item["answer"], ""]
        if item.get("note"):
            out += [f"> {item['note']}", ""]
    return "\n".join(out) + "\n"


def main():
    data = json.loads((ROOT / "renderer" / "题目数据.json").read_text())
    if SITE.exists():
        shutil.rmtree(SITE)
    shutil.copytree(BASE, SITE)
    for image in NEW_PAGES.glob("page-*.png"):
        shutil.copy2(image, SITE / "pages" / image.name)
    raw = (ROOT / "renderer" / "工科数学分析_练习版.html").read_text()
    designed = apply_design(raw, SITE)
    (SITE / "index.html").write_text(designed)
    (SITE / "full.html").write_text(designed)
    text = markdown(data)
    (SITE / "工科数学分析_题目摘抄.md").write_text(text)
    (ROOT / "renderer" / "工科数学分析_题目摘抄.md").write_text(text)
    print(f"built {SITE} with {len(data['questions'])} groups")


if __name__ == "__main__":
    main()
