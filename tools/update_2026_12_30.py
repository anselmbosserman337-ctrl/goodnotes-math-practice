#!/usr/bin/env python3
import hashlib, json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "renderer" / "题目数据.json"
LATEST = json.loads((ROOT / "monitor" / "latest.json").read_text(encoding="utf-8"))
PAGE_IDS = {p["page"]: p["id"] for p in LATEST["pages"]}

def review_key(pages, label):
    return hashlib.sha256(("|".join(PAGE_IDS[p] for p in pages) + "|" + label).encode()).hexdigest()[:24]

def make(pages, section, kind, label, text, answer="", proof="", note=""):
    return {"pages": pages, "section": section, "kind": kind, "original_label": label,
            "text": text, "answer": answer, "proof": proof, "note": note,
            "review_key": review_key(pages, label), "is_new": True}

new = [
    make([481], "极限", "exercise", r"经典指数极限：\(x^{1+x}/(1+x)^x\)",
         r"计算 \(\displaystyle\lim_{x\to+\infty}\frac{x^{1+x}}{(1+x)^x}\cdot\frac1x\)。",
         r"\[\frac{x^{1+x}}{(1+x)^x}\cdot\frac1x=\left(\frac{x}{1+x}\right)^x=\left(1+\frac1x\right)^{-x}\to e^{-1}.\]"),
    make([482, 483], "极值与最值", "theorem", "闭区间极值与二阶导数判别（第14题）",
         r"笔记第482页列出 \(x>0\) 时 \(f(x)=x^2/(1+x)\)、\(x<0\) 时的对应讨论，并以 \(f(x)=e^{x^2}\) 展开说明极值判别；第483页继续用 Taylor 展开和均值定理处理端点差值。",
         proof=r"可确认的证明片段包括：在极值点附近用二阶 Taylor 展开，\(f(1)-f(x_0)=f'(x_0)(1-x_0)+\frac{f''(\xi)}{2}(1-x_0)^2\)，以及用均值定理写成 \(f(1)-f(x_0)=f'(\xi_1)(1-x_0)\)、\(f'(1)-f'(x_0)=f''(\xi_2)(1-x_0)\)，再由 \(|f'(0)|=|f'(\xi_1)|x_0\le x_0\)、\(|f'(1)|=|f''(\xi_2)|(1-x_0)\le1-x_0\) 得 \(|f'(0)|+|f'(1)|\le1\)。",
         note="第482页红笔题干及部分变量字迹无法完全确认，未补写被遮挡的原题；仅收录可辨识的函数、Taylor／均值定理片段和页码。"),
    make([484], "极限", "exercise", "含积分与指数的二阶极限",
         r"计算原页极限：\[\lim_{x\to0}\frac{\sin x\left(1+\int_0^x e^{t^2}\,dt\right)-(e^x-1)}{(e^x-1)\sin x}.\]",
         r"因 \((e^x-1)\sin x\sim x^2\)，可将分母换为 \(x^2\)。原页连续两次求导，分子一阶导为 \(\cos x(1+\int_0^x e^{t^2}dt)+\sin x e^{x^2}-e^x\)，二阶导为 \(-\sin x(1+\int_0^x e^{t^2}dt)+2\cos x e^{x^2}+2x\sin x e^{x^2}-e^x\)。",
         note="第484页未写出最终数值结论；保留原页截图和可确认的两次求导过程，不猜补结果。")
]

d = json.loads(DATA.read_text(encoding="utf-8"))
questions = d["questions"]
for item in questions:
    item["is_new"] = False
next_anchor = max(int(item.get("anchor_id", 0)) for item in questions) + 1
for offset, item in enumerate(new):
    item["anchor_id"] = next_anchor + offset
    item["id"] = max(int(q.get("id", 0)) for q in questions) + 1
    questions.append(item)
d["metadata"].update(snapshot_date="2026-12-30", source_page_count=486,
                     last_content_page=486,
                     exercise_count=sum(x["kind"] == "exercise" for x in questions),
                     theorem_proof_count=sum(x["kind"] == "theorem" for x in questions))
DATA.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"updated {len(questions)} groups; added {len(new)}")
