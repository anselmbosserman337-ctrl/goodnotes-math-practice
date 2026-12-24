#!/usr/bin/env python3
"""Apply the 2026-12-24 handwritten-note revisions to a rendered bank."""

from pathlib import Path
import sys


NOTES = {
    "q-480": "第378页还指出可取内点，并补写“这个简化版本也常用”；第379页将内点取值的证明留作阅读。",
    "q-481": "第380页补写：积分中值定理在后续题目中会经常使用。",
    "q-516": "第399页补写：这类题一般会有很巧妙的变换；本题以分部积分把积分函数转化为可直接计算的积分。",
    "q-595": "第428页补写：作以 2 为中心的平移后，奇函数部分在关于 2 对称的区间上积分为零；原页指出这种处理更简便。",
    "q-597": "第429页补写：质心公式可看作按密度加权的平均值。",
}


def revise_article(html: str, anchor: str, note: str) -> str:
    marker = f'id="{anchor}"'
    start = html.index('<article', html.index(marker) - 300)
    end = html.index('</article>', start) + len('</article>')
    article = html[start:end]
    aside_start = article.find('<aside class="note">')
    if aside_start >= 0:
        aside_end = article.index('</aside>', aside_start) + len('</aside>')
        article = article[:aside_start] + f'<aside class="note">{note}</aside>' + article[aside_end:]
    else:
        source = article.index('<details class="source">')
        article = article[:source] + f'<aside class="note">{note}</aside>' + article[source:]
    return html[:start] + article + html[end:]


def main() -> None:
    path = Path(sys.argv[1])
    html = path.read_text(encoding="utf-8")
    if html.count("2026-12-21") < 1:
        raise SystemExit("expected 2026-12-21 snapshot markers")
    html = html.replace("2026-12-21", "2026-12-24")
    for anchor, note in NOTES.items():
        html = revise_article(html, anchor, note)
        if html.count(note) != 1:
            raise SystemExit(f"note update failed for {anchor}")
    path.write_text(html, encoding="utf-8")
    print(f"updated {len(NOTES)} stable anchors in {path}")


if __name__ == "__main__":
    main()
