#!/usr/bin/env python3
import hashlib
import json
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "renderer" / "题目数据.json"

ITEMS = [
([410], "exercise", "例1　圆的周长", "求半径为 \\(R\\) 的圆的周长。", "由 \\(y=\\sqrt{R^2-x^2}\\)，\\[L=2\\int_{-R}^{R}\\sqrt{1+(y')^2}\\,dx=2\\pi R.\\]"),
([411], "exercise", "例2　星形线的周长", "求星形线 \\(x^{2/3}+y^{2/3}=a^{2/3}\\) 的周长。", "利用参数方程 \\(x=a\\cos^3t,\\ y=a\\sin^3t\\) 与对称性，\\[L=4\\int_0^{\\pi/2}3a\\sin t\\cos t\\,dt=6a.\\]"),
([412], "exercise", "例3　心脏线的周长", "求心脏线 \\(r=a(1+\\cos\\theta)\\) 的周长。", "\\[L=\\int_0^{2\\pi}\\sqrt{r^2+(r')^2}\\,d\\theta=a\\int_0^{2\\pi}\\sqrt{2+2\\cos\\theta}\\,d\\theta=8a.\\]"),
([412,413], "exercise", "例4　幂函数曲线弧长", "求曲线 \\(y=x^3\\)（\\(0\\le x\\le1\\)）的弧长。", "\\[L=\\int_0^1\\sqrt{1+9x^4}\\,dx.\\]笔记令 \\(2x^2=\\tan t\\) 化简，并给出 \\(\\int\\sqrt{1+4x^2}\\,dx\\) 的分部积分结果用于核对。"),
([413,414], "exercise", "例5　旋轮线的弧长", "求旋轮线 \\(x=a(t-\\sin t),\\ y=a(1-\\cos t)\\)（\\(0\\le t\\le2\\pi\\)）的一拱弧长。", "\\[L=\\int_0^{2\\pi}a\\sqrt{(1-\\cos t)^2+\\sin^2t}\\,dt=2a\\int_0^{2\\pi}|\\sin(t/2)|\\,dt=8a.\\]"),
([414], "exercise", "例6　正切函数曲线弧长", "求 \\(y=\\tan x\\)（\\(0\\le x\\le\\pi/4\\)）的弧长。", "\\[L=\\int_0^{\\pi/4}\\sqrt{1+\\sec^4x}\\,dx.\\]笔记同时提示不要把曲线弧长误当作纵坐标函数的简单积分。"),
([415], "theorem", "平面曲线的曲率", "记录平面曲线曲率的几何定义。", "相邻点切线方向角变化量为 \\(\\Delta\\theta\\)，弧长为 \\(\\Delta s\\)，则点 \\(M\\) 处曲率 \\[k_M=\\lim_{M'\\to M}\\left|\\frac{\\Delta\\theta}{\\Delta s}\\right|.\\]"),
([438,439,440], "exercise", "例　正弦振荡积分的收敛性", "讨论 \\(\\int_1^{+\\infty}\\frac{\\sin x}{x^p}\\,dx\\) 的绝对收敛与条件收敛。", "当 \\(p>1\\) 时由 \\( |\\sin x|/x^p\\le1/x^p\\) 知绝对收敛。对 \\(0<p\\le1\\)，分部积分说明原积分收敛，而 \\(\\int|\\sin x|/x^p\\,dx\\) 发散，故条件收敛；\\(p\\le0\\) 时原积分发散。"),
]

data = json.loads(PATH.read_text())
if data["questions"][-1]["id"] != 558:
    raise SystemExit("unexpected source data")
doc = json.load(urllib.request.urlopen(
    "https://api.goodnotes.com/v3/documents/MJbDtYQRseZYpHrdMvT74z"))["document"]
for pages, kind, label, text, answer in ITEMS:
    number = len(data["questions"]) + 1
    page_id = doc["pageIds"][pages[0] - 1]
    data["questions"].append({
        "id": number, "anchor_id": number + 1, "is_new": True,
        "review_key": hashlib.sha256(f"{page_id}|{label}".encode()).hexdigest()[:24],
        "pages": pages, "section": "定积分的应用" if pages[0] < 420 else "广义积分",
        "kind": kind, "original_label": label, "text": text,
        "answer": answer, "proof": "", "note": "",
    })
data["metadata"].update(snapshot_date="2026-12-18", source_page_count=441,
                        last_content_page=440,
                        exercise_count=sum(q["kind"] == "exercise" for q in data["questions"]),
                        theorem_proof_count=sum(q["kind"] == "theorem" for q in data["questions"]))
PATH.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
print(data["metadata"], len(data["questions"]))
