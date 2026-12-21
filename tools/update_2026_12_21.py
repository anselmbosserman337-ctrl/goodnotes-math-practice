#!/usr/bin/env python3
"""Apply the 2026-12-21 stable-page remap and handwritten additions."""

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "renderer" / "题目数据.json"
OLD = ROOT / "monitor" / "reviewed.json"
NEW = ROOT / "monitor" / "latest.json"


def item(pages, section, kind, label, text, answer="", proof="", note=""):
    def latex(value):
        # This update file intentionally stays readable with ordinary quoted
        # strings. Restore the few Python control escapes that begin LaTeX
        # commands (\frac, \alpha, \beta, \theta, \varepsilon, \rm).
        return value.translate(str.maketrans({
            "\a": r"\a", "\b": r"\b", "\f": r"\f", "\r": r"\r",
            "\t": r"\t", "\v": r"\v",
        }))
    return {
        "pages": pages, "section": section, "kind": kind,
        "original_label": label, "text": latex(text), "answer": latex(answer),
        "proof": latex(proof), "note": latex(note),
    }


ADDITIONS = [
    item([416], "定积分的应用", "exercise", "例4　星形线在指定点的曲率",
         "设星形线 \(x=a\cos^3t,\ y=a\sin^3t\)。求 \(t=\pi/4\) 处的曲率。",
         "由参数曲线曲率公式，代入 \(t=\pi/4\) 处的一、二阶导数，得 \[k=\frac{2}{3a}.\]"),
    item([417], "定积分的应用", "exercise", "例1　直线的曲率",
         "求直线 \(y=kx+b\) 的曲率。",
         "因 \(y''=0\)，故 \(k_M=0\)。"),
    item([417], "定积分的应用", "exercise", "例2　圆的曲率",
         "求圆 \(x^2+y^2=R^2\)（\(R>0\)）各点的曲率，并写出曲率半径。",
         "取参数方程 \(x=R\cos\theta,\ y=R\sin\theta\)，得 \(k_M=1/R\)，故曲率半径 \(\rho=1/k_M=R\)。"),
    item([417], "定积分的应用", "exercise", "例3　对数曲线的曲率圆",
         "求曲线 \(y=\ln x\) 在点 \((1,0)\) 处的曲率圆方程。",
         "\(y'(1)=1\)、\(y''(1)=-1\)，故 \(k=1/(2\sqrt2)\)、\(\rho=2\sqrt2\)。按凹向取法线方向，圆心为 \((3,-2)\)，曲率圆为 \[(x-3)^2+(y+2)^2=8.\]"),
    item([417, 418], "定积分的应用", "theorem", "旋转体体积的截面微元法",
         "已知垂直于 \(x\) 轴的截面面积为 \(A(x)\)，写出立体体积；并说明由平面区域绕轴旋转所得旋转体的体积公式。",
         "\[dV=A(x)\,dx,\qquad V=\int_a^bA(x)\,dx.\]若 \(0\le y\le f(x)\) 绕 \(x\) 轴旋转，则 \[dV=\pi f^2(x)\,dx,\qquad V=\pi\int_a^bf^2(x)\,dx.\]"),
    item([417], "定积分的应用", "exercise", "例1　球的体积",
         "用截面法求半径为 \(R\) 的球的体积。",
         "截面为半径 \(\sqrt{R^2-x^2}\) 的圆，故 \[V=\int_{-R}^{R}\pi(R^2-x^2)\,dx=\frac43\pi R^3.\]"),
    item([418], "定积分的应用", "theorem", "圆台体积与侧面积公式",
         "由圆锥相似关系推导上、下底半径分别为 \(r,R\)、高为 \(h\)、母线长为 \(l\) 的圆台公式。",
         "\[V=\frac{\pi h}{3}(R^2+Rr+r^2),\qquad S_{\rm 侧}=\pi l(R+r).\]"),
    item([419], "定积分的应用", "theorem", "旋转曲面的侧面积公式",
         "推导曲线 \(y=f(x)\ge0\) 绕 \(x\) 轴旋转所得曲面的侧面积微元。",
         "由圆台侧面积取极限，\[dS=2\pi f(x)\sqrt{1+[f'(x)]^2}\,dx=2\pi f(x)\,ds,\]所以 \[S=2\pi\int_a^bf(x)\sqrt{1+[f'(x)]^2}\,dx.\]"),
    item([420], "定积分的应用", "exercise", "例1　正弦曲线旋转体的体积",
         "求曲线 \(y=\sin x\)（\(0\le x\le\pi\)）与 \(x\) 轴所围区域绕 \(x\) 轴旋转所得立体体积。",
         "\[V=\pi\int_0^\pi\sin^2x\,dx=\frac{\pi^2}{2}.\]"),
    item([420], "定积分的应用", "exercise", "例2　椭圆面积与旋转体体积",
         "求椭圆 \(x^2/a^2+y^2/b^2\le1\) 的面积，并求椭圆绕 \(x\) 轴旋转一周所得旋转体体积。",
         "\[S=4\int_0^ab\sqrt{1-x^2/a^2}\,dx=\pi ab,\]且 \[V=\pi\int_{-a}^{a}b^2\left(1-\frac{x^2}{a^2}\right)dx=\frac43\pi ab^2.\]"),
    item([420], "定积分的应用", "exercise", "例5　心脏线旋转曲面的侧面积",
         "求心脏线 \(r=a(1+\cos\theta)\) 绕 \(x\) 轴旋转一周所得曲面的侧面积。",
         "按原页以 \(dS=2\pi y\,ds\) 计算，\[S=\int_0^\pi2\pi r\sin\theta\sqrt{r^2+(r')^2}\,d\theta=\frac{32\sqrt2}{5}\pi a^2.\]"),
    item([421], "定积分的应用", "exercise", "例3　圆锥的体积与侧面积",
         "直线 \(y=kx\)（\(0\le x\le1\)）绕 \(x\) 轴旋转一周，求所得圆锥的体积与侧面积。",
         "\[V=\pi\int_0^1k^2x^2dx=\frac{\pi k^2}{3},\qquad S_{\rm 侧}=2\pi\int_0^1kx\sqrt{1+k^2}\,dx=\pi k\sqrt{1+k^2}.\]"),
    item([421], "定积分的应用", "exercise", "例4　旋轮线旋转体的体积",
         "求旋轮线 \(x=a(t-\sin t),\ y=a(1-\cos t)\)（\(0\le t\le2\pi\)）的一拱绕 \(x\) 轴旋转所得体积。",
         "\[V=\pi a^3\int_0^{2\pi}(1-\cos t)^3dt=5\pi^2a^3.\]"),
    item([421], "定积分的应用", "theorem", "极坐标区域绕轴旋转的体积公式",
         "极坐标区域 \(\alpha\le\theta\le\beta\)、\(0\le r\le r(\theta)\) 绕 \(x\) 轴旋转，写出体积公式。",
         "以 \(dV=2\pi y\,dS\)、\(dS=r\,dr\,d\theta\) 积分，得 \[V=\frac{2\pi}{3}\int_\alpha^\beta r^3(\theta)\sin\theta\,d\theta.\]"),
    item([421], "定积分的应用", "exercise", "例6　星形线旋转曲面的侧面积",
         "求星形线 \(x=a\cos^3t,\ y=a\sin^3t\)（\(0\le t\le2\pi\)）绕 \(x\) 轴旋转所得曲面的侧面积。",
         "利用对称性，\[S=4\int_0^{\pi/2}2\pi a\sin^3t\cdot3a\sin t\cos t\,dt=\frac{24}{5}\pi a^2.\]"),
    item([446], "广义积分", "exercise", "例6　含反正切的参数广义积分",
         "讨论 \[\int_0^{+\infty}\frac{x^p\arctan x}{2+x^q}\,dx\] 的敛散性。",
         "分别在 \(0\) 与 \(+\infty\) 比较。若 \(q>0\)，收敛当且仅当 \(-2<p<q-1\)；若 \(q\le0\)，收敛当且仅当 \(-2<p<-1\)。"),
    item([451, 452], "广义积分", "exercise", "例1　分部积分计算对数广义积分",
         "计算 \(\displaystyle\int_0^{+\infty}\frac{x\ln x}{(1+x^2)^2}\,dx\)。",
         "在 \([\varepsilon,B]\) 上分部积分并分别取极限，或作换元 \(x=1/t\) 配对，可得 \[\int_0^{+\infty}\frac{x\ln x}{(1+x^2)^2}\,dx=0.\]"),
    item([452], "广义积分", "theorem", "Newton–Leibniz 公式用于广义积分",
         "若 \(F'(x)=f(x)\) 且有限极限 \(F(+\infty)=\lim_{x\to+\infty}F(x)\) 存在，说明如何计算 \(\int_a^{+\infty}f(x)\,dx\)。",
         "\[\int_a^{+\infty}f(x)\,dx=F(+\infty)-F(a).\]原页强调：须先判定广义积分收敛，不能仅写不定积分形式。"),
    item([452], "广义积分", "exercise", "例4　对数奇异积分",
         "计算 \(\displaystyle\int_0^1\ln x\,dx\)。",
         "\[\int_0^1\ln x\,dx=[x\ln x-x]_0^1=-1.\]"),
    item([454], "广义积分", "theorem", "Gamma 函数与 Beta 函数",
         "记录 Gamma 函数的定义与递推，以及 Beta 函数和二者的关系。",
         "\[\Gamma(p)=\int_0^{+\infty}x^{p-1}e^{-x}dx\quad(p>0),\qquad \Gamma(n+1)=n\Gamma(n)=n!.\]\[B(p,q)=\int_0^1x^{p-1}(1-x)^{q-1}dx=\frac{\Gamma(p)\Gamma(q)}{\Gamma(p+q)}.\]"),
    item([453], "广义积分", "theorem", "广义积分的分部积分公式",
         "设 \(u,v\) 在每个有限区间上适当光滑，写出无穷区间分部积分成立的条件与公式。",
         "若 \(\int_a^{+\infty}v\,du\) 收敛且 \(\lim_{x\to\infty}u(x)v(x)\) 存在，则 \(\int_a^{+\infty}u\,dv\) 收敛，并且 \[\int_a^{+\infty}u\,dv=[uv]_a^{+\infty}-\int_a^{+\infty}v\,du.\]"),
    item([453], "广义积分", "exercise", "例1　指数型广义积分",
         "计算 \(\displaystyle\int_0^{+\infty}x^3e^{-x^2}dx\)。",
         "令 \(d(e^{-x^2})=-2xe^{-x^2}dx\)，分部积分得 \[\int_0^{+\infty}x^3e^{-x^2}dx=\frac12.\]"),
    item([453], "广义积分", "exercise", "例2　反正切广义积分",
         "计算 \(\displaystyle\int_1^{+\infty}\frac{\arctan x}{x^2}dx\)。",
         "分部积分得 \[\int_1^{+\infty}\frac{\arctan x}{x^2}dx=\frac\pi4+\int_1^{+\infty}\frac{dx}{x(1+x^2)}=\frac\pi4+\frac12\ln2.\]"),
    item([453], "广义积分", "exercise", "例3　指数对称型广义积分",
         "计算 \(\displaystyle\int_1^{+\infty}\frac{dx}{e^x+e^{2-x}}\)。",
         "化为 \(e^{x-1}/[e((e^{x-1})^2+1)]\)，令 \(t=e^{x-1}\)，得 \[\frac1e\int_1^{+\infty}\frac{dt}{1+t^2}=\frac{\pi}{4e}.\]"),
]


def main():
    data = json.loads(DATA.read_text())
    questions = data["questions"]
    if len(questions) == 596:
        definition = next(q for q in questions if q["anchor_id"] == 526)
        definition["pages"] = [429, 430]
        definition["text"] = (
            "区分无穷区间上的反常积分、有限区间上无界函数的瑕积分，以及二者兼有的混合情形；"
            "并给出 \\(\\int_a^{+\\infty}f(x)\\,dx\\) 的收敛定义和双侧积分的拆分原则。"
        )
        definition["answer"] = (
            "\\(\\int_a^{+\\infty}f(x)\\,dx\\) 与 \\(\\int_{-\\infty}^af(x)\\,dx\\)"
            "是无穷区间上的反常积分；有限区间 \\([a,b]\\) 上若 \\(f\\) 无界，则为瑕积分；"
            "若积分区间无穷且被积函数又有无界点，则须分别处理两种反常性。"
            "\\[\\int_a^{+\\infty}f(x)\\,dx=\\lim_{A\\to+\\infty}\\int_a^Af(x)\\,dx.\\]"
            "双侧积分须左右两部分分别收敛，不能用对称主值代替。"
        )
        motion = next(q for q in questions if q["anchor_id"] == 528)
        motion["note"] = (
            "第431页补写：更好的处理方式是“做微分方程”；"
            "本站解答已按 \(m\,dv/dt=-kv\) 展开。"
        )
        split = next(q for q in questions if q["anchor_id"] == 530)
        split["answer"] = (
            "通常收敛要求 \(\int_{-\infty}^af\) 与 \(\int_a^{+\infty}f\) 都收敛。"
            "截点 \(A\to+\infty\) 与 \(B\to-\infty\) 应独立取极限，二者不必互为相反数；"
            "只取 \(B=-A\) 的对称极限只能说明 Cauchy 主值存在。"
        )
        p_integral = next(q for q in questions if q["anchor_id"] == 532)
        p_integral["text"] = (
            r"判断 \(\int_1^{+\infty}x^{-p}\,dx\) 以及（\(a>1\)）"
            r"\(\int_a^{+\infty}\frac{dx}{x(\ln x)^p}\) 的敛散性。"
        )
        p_integral["answer"] = (
            r"\[\int_1^{+\infty}\frac{dx}{x^p}"
            r"\begin{cases}\text{收敛},&p>1,\\\text{发散},&p\le1.\end{cases}\]"
            r"对后一积分令 \(u=\ln x\)，则"
            r"\[\int_a^{+\infty}\frac{dx}{x(\ln x)^p}"
            r"=\int_{\ln a}^{+\infty}\frac{du}{u^p},\]"
            r"故同样当且仅当 \(p>1\) 时收敛。"
        )
        p_integral["note"] = (
            r"第434页补写：该换元后的判别等同于研究 p 级数"
            r" \(\sum_{n=1}^{\infty}1/n^p\)；其收敛当且仅当 \(p>1\)。"
        )
        cauchy = next(q for q in questions if q["anchor_id"] == 533)
        cauchy["note"] = (
            "第434页补写：Cauchy 判别准则可判断收敛，但并不直接给出积分值，"
            "实际计算仍可能有难度。"
        )
        sine_volume = next(q for q in questions if q["anchor_id"] == 576)
        sine_volume["answer"] = (
            r"由 Wallis 公式 \(\int_0^{\pi/2}\sin^2x\,dx=\pi/4\)，"
            r"\[V=\pi\int_0^\pi\sin^2x\,dx"
            r"=2\pi\int_0^{\pi/2}\sin^2x\,dx"
            r"=2\pi\cdot\frac{\pi}{4}=\frac{\pi^2}{2}.\]"
        )
        sine_volume["note"] = "第422页红字补写：本题积分用到 Wallis 公式。"
        questions.sort(key=lambda q: min(q["pages"]))
        for number, q in enumerate(questions, 1):
            q["id"] = number
        DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
        print("merged late page-429 classification and page-431/432 notes")
        return
    if len(questions) == 594:
        # A second live insertion followed page 428. Preserve stable references
        # for every pre-existing page after that position.
        for q in questions:
            q["pages"] = [page + 1 if page >= 429 else page for page in q["pages"]]
        next(q for q in questions if q["anchor_id"] == 595)["note"] = ""
        latest = json.loads(NEW.read_text())
        page_ids = {p["page"]: p["id"] for p in latest["pages"]}
        additions = [
            item(
                [428, 429], "定积分的应用", "exercise", "例1　均匀细棒对质点的万有引力",
                "长度为 \\(l\\)、质量为 \\(m\\) 的均匀细棒置于 \\([-l/2,l/2]\\) 的 \\(x\\) 轴上；"
                "点 \\((0,a)\\) 处有质量为 \\(M\\) 的质点 \\(P\\)。求细棒对质点的万有引力。",
                "线密度为 \\(m/l\\)。对位置 \\(x\\) 的质量元，"
                "\\[dF=\\frac{GM(m/l)\\,dx}{a^2+x^2}.\\]"
                "水平方向分量因对称相消，竖直方向为"
                "\\[F_y=\\int_{-l/2}^{l/2}\\frac{aGMm}{l(a^2+x^2)^{3/2}}\\,dx"
                "=\\frac{GMm}{a\\sqrt{a^2+l^2/4}}.\\]",
            ),
            item(
                [429], "定积分的应用", "exercise", "例2　非均匀细棒的质心坐标",
                "细棒置于区间 \\([1,2]\\)，线密度为 \\(\\rho(x)=x^2\\)。求质心的横坐标。",
                "\\[\\bar x=\\frac{\\int_1^2x\\rho(x)\\,dx}{\\int_1^2\\rho(x)\\,dx}"
                "=\\frac{\\int_1^2x^3\\,dx}{\\int_1^2x^2\\,dx}"
                "=\\frac{15/4}{7/3}=\\frac{45}{28}.\\]",
            ),
        ]
        for anchor, addition in enumerate(additions, 596):
            addition.update(
                anchor_id=anchor,
                review_key=hashlib.sha256(
                    f"{page_ids[addition['pages'][0]]}|{addition['original_label']}".encode()
                ).hexdigest()[:24],
                is_new=True,
            )
            questions.append(addition)
        questions.sort(key=lambda q: min(q["pages"]))
        for number, q in enumerate(questions, 1):
            q["id"] = number
        data["metadata"].update(
            source_page_count=458,
            last_content_page=456,
            exercise_count=sum(q["kind"] == "exercise" for q in questions),
            theorem_proof_count=sum(q["kind"] == "theorem" for q in questions),
        )
        DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
        print(f"remapped second inserted page and added physical examples; {len(questions)} groups")
        return
    if len(questions) == 593:
        # A new page was inserted at 428. Keep every existing source reference
        # attached to its stable page by shifting the former 428+ pages.
        for q in questions:
            q["pages"] = [page + 1 if page >= 428 else page for page in q["pages"]]
        second = next(q for q in questions if q["anchor_id"] == 594)
        second["answer"] = (
            "用柱壳法，\\[V_y=2\\pi\\int_0^{\\pi/2}x\\sin x\\,dx"
            "=2\\pi\\left[-x\\cos x+\\sin x\\right]_0^{\\pi/2}=2\\pi.\\]"
            "也可令 \\(x=\\arcsin y\\)，用垫片法复核："
            "\\[V_y=\\pi\\int_0^1(\\pi^2/4-\\arcsin^2y)\\,dy=2\\pi.\\]"
        )
        latest = json.loads(NEW.read_text())
        page_id = next(p["id"] for p in latest["pages"] if p["page"] == 428)
        exercise = item(
            [428], "定积分的应用", "exercise", "例3　圆盘绕 y 轴旋转的体积",
            "圆盘 \\(D=\\{(x,y):(x-2)^2+y^2\\le1\\}\\) 绕 \\(y\\) 轴旋转一周，求旋转体体积。",
            "用柱壳法，\\[V_y=2\\int_1^3 2\\pi x\\sqrt{1-(x-2)^2}\\,dx.\\]"
            "把 \\(x=(x-2)+2\\) 代入，奇函数部分在 \\([1,3]\\) 上积分为零，故"
            "\\[V_y=8\\pi\\int_1^3\\sqrt{1-(x-2)^2}\\,dx"
            "=8\\pi\\cdot\\frac{\\pi}{2}=4\\pi^2.\\]",
            note="原页写到半圆面积的数值代入；末值按该行等式化简为 \\(4\\pi^2\\)。",
        )
        exercise.update(
            anchor_id=595,
            review_key=hashlib.sha256(f"{page_id}|{exercise['original_label']}".encode()).hexdigest()[:24],
            is_new=True,
        )
        questions.append(exercise)
        questions.sort(key=lambda q: min(q["pages"]))
        for number, q in enumerate(questions, 1):
            q["id"] = number
        data["metadata"].update(
            source_page_count=457,
            last_content_page=455,
            exercise_count=sum(q["kind"] == "exercise" for q in questions),
            theorem_proof_count=sum(q["kind"] == "theorem" for q in questions),
        )
        DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
        print(f"remapped inserted page and added page-428 exercise; {len(questions)} groups")
        return
    if len(questions) == 592:
        first = next(q for q in questions if q["anchor_id"] == 593)
        first["answer"] = (
            "用柱壳法，\\[V_y=2\\pi\\int_0^1x\\cdot x^2\\,dx"
            "=2\\pi\\left[\\frac{x^4}{4}\\right]_0^1=\\frac{\\pi}{2}.\\]"
            "也可按 \\(y\\) 截面写成 \\(\\sqrt y\\le x\\le1\\)，用垫片法复核："
            "\\[V_y=\\pi\\int_0^1(1-y)\\,dy=\\frac{\\pi}{2}.\\]"
        )
        latest = json.loads(NEW.read_text())
        page_id = next(p["id"] for p in latest["pages"] if p["page"] == 427)
        exercise = item(
            [427], "定积分的应用", "exercise", "例2　正弦曲线下区域绕 y 轴旋转的体积",
            "设 \\(D=\\{(x,y):0\\le y\\le\\sin x,\\ 0\\le x\\le\\pi/2\\}\\)。"
            "求 \\(D\\) 绕 \\(y\\) 轴旋转所得旋转体的体积。",
            "用柱壳法，\\[V_y=2\\pi\\int_0^{\\pi/2}x\\sin x\\,dx"
            "=2\\pi\\left[-x\\cos x+\\sin x\\right]_0^{\\pi/2}=2\\pi.\\]",
        )
        exercise.update(
            anchor_id=594,
            review_key=hashlib.sha256(f"{page_id}|{exercise['original_label']}".encode()).hexdigest()[:24],
            is_new=True,
        )
        questions.append(exercise)
        questions.sort(key=lambda q: min(q["pages"]))
        for number, q in enumerate(questions, 1):
            q["id"] = number
        data["metadata"].update(
            exercise_count=sum(q["kind"] == "exercise" for q in questions),
            theorem_proof_count=sum(q["kind"] == "theorem" for q in questions),
        )
        DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
        print(f"added stable page-427 exercise; {len(questions)} groups")
        return
    if len(questions) == 591:
        latest = json.loads(NEW.read_text())
        page_id = next(p["id"] for p in latest["pages"] if p["page"] == 426)
        exercise = item(
            [426], "定积分的应用", "exercise", "例1　抛物线下区域绕 y 轴旋转的体积",
            "设 \\(D=\\{(x,y):0\\le y\\le x^2,\\ 0\\le x\\le1\\}\\)。求 \\(D\\) 绕 \\(y\\) 轴旋转所得旋转体的体积。",
            "用柱壳法，\\[V_y=2\\pi\\int_0^1x\\cdot x^2\\,dx=2\\pi\\left[\\frac{x^4}{4}\\right]_0^1=\\frac{\\pi}{2}.\\]",
            note="原页先写 \\(\\pi/4\\) 后已划去，并补写更正为 \\(\\pi/2\\)。",
        )
        exercise.update(
            anchor_id=593,
            review_key=hashlib.sha256(f"{page_id}|{exercise['original_label']}".encode()).hexdigest()[:24],
            is_new=True,
        )
        questions.append(exercise)
        questions.sort(key=lambda q: min(q["pages"]))
        for number, q in enumerate(questions, 1):
            q["id"] = number
        data["metadata"].update(
            exercise_count=sum(q["kind"] == "exercise" for q in questions),
            theorem_proof_count=sum(q["kind"] == "theorem" for q in questions),
        )
        DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
        print(f"added late page-426 exercise; {len(questions)} groups")
        return
    if len(questions) == 591:
        # Repair an early draft that put the Gamma/Beta note on page 452 and
        # duplicated the preceding x ln(x) example on page 454.
        questions[:] = [q for q in questions if q["anchor_id"] != 592]
        gamma = next(q for q in questions if q["anchor_id"] == 587)
        gamma["pages"] = [454]
        questions.sort(key=lambda q: min(q["pages"]))
        for number, q in enumerate(questions, 1):
            q["id"] = number
        data["metadata"].update(
            exercise_count=sum(q["kind"] == "exercise" for q in questions),
            theorem_proof_count=sum(q["kind"] == "theorem" for q in questions),
        )
        DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
        print(f"repaired {len(questions)} groups; metadata={data['metadata']}")
        return
    if len(questions) == 590:
        repair = str.maketrans({
            "\a": r"\a", "\b": r"\b", "\f": r"\f", "\r": r"\r",
            "\t": r"\t", "\v": r"\v",
        })
        for q in questions:
            if q["anchor_id"] >= 568:
                for key in ("text", "answer", "proof", "note"):
                    q[key] = q[key].translate(repair)
        corrected_pages = {
            568: [418], 569: [417], 570: [417], 571: [417],
            572: [419, 421], 573: [419], 574: [420], 575: [421, 422],
            576: [422], 577: [422, 423], 578: [424], 579: [423],
            580: [423, 424], 581: [425], 582: [425],
        }
        for q in questions:
            if q["anchor_id"] in corrected_pages:
                q["pages"] = corrected_pages[q["anchor_id"]]
        astroid_surface = next(q for q in questions if q["anchor_id"] == 582)
        astroid_surface["answer"] = (
            "利用关于 \\(x\\) 轴的对称性，"
            "\\[S=2\\int_0^{\\pi/2}2\\pi a\\sin^3t\\cdot3a\\sin t\\cos t\\,dt"
            "=\\frac{12}{5}\\pi a^2.\\]"
        )
        latest = json.loads(NEW.read_text())
        page_id = next(p["id"] for p in latest["pages"] if p["page"] == 425)
        shell = item(
            [425, 426], "定积分的应用", "theorem", "曲边梯形绕 y 轴旋转的柱壳法",
            "曲边梯形 \\(D=\\{(x,y):a\\le x\\le b,\\ 0\\le y\\le f(x)\\}\\) 绕 \\(y\\) 轴旋转，推导旋转体体积公式。",
            "取半径为 \\(x\\)、高为 \\(f(x)\\)、厚度为 \\(dx\\) 的薄圆柱壳，"
            "\\[dV=2\\pi x f(x)\\,dx,\\qquad V=2\\pi\\int_a^bxf(x)\\,dx.\\]",
        )
        shell.update(
            anchor_id=592,
            review_key=hashlib.sha256(f"{page_id}|{shell['original_label']}".encode()).hexdigest()[:24],
            is_new=True,
        )
        questions.append(shell)
        questions.sort(key=lambda q: min(q["pages"]))
        for number, q in enumerate(questions, 1):
            q["id"] = number
        data["metadata"].update(
            exercise_count=sum(q["kind"] == "exercise" for q in questions),
            theorem_proof_count=sum(q["kind"] == "theorem" for q in questions),
        )
        DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
        print(f"repaired page order and late handwriting in {len(questions)} groups")
        return
    if len(questions) != 566:
        raise SystemExit("unexpected source question count; refusing to apply twice")

    old_pages = {p["page"]: p["id"] for p in json.loads(OLD.read_text())["pages"]}
    new_number = {p["id"]: p["page"] for p in json.loads(NEW.read_text())["pages"]}
    for q in questions:
        q["is_new"] = False
        q["pages"] = [new_number.get(old_pages.get(page), page) for page in q["pages"]]

    # The geometric definition gained the analytic formulas on the following page.
    curvature = next(q for q in questions if q["anchor_id"] == 566)
    curvature["pages"] = [415, 416]
    curvature["text"] = "记录平面曲线曲率的几何定义，并推导直角坐标与参数方程下的曲率公式。"
    curvature["answer"] = (
        "相邻点切线方向角变化量为 \\(\\Delta\\theta\\)，弧长为 \\(\\Delta s\\)，则 "
        "\\[k_M=\\lim_{M'\\to M}\\left|\\frac{\\Delta\\theta}{\\Delta s}\\right|.\\]"
        "若 \\(y=f(x)\\)，则 \\[k=\\frac{|y''|}{[1+(y')^2]^{3/2}}.\\]"
        "若 \\(x=x(t),y=y(t)\\)，则 \\[k=\\frac{|x'y''-x''y'|}{[(x')^2+(y')^2]^{3/2}}.\\]"
    )

    latest_by_page = {p["page"]: p["id"] for p in json.loads(NEW.read_text())["pages"]}
    next_anchor = max(q["anchor_id"] for q in questions) + 1
    for addition in ADDITIONS:
        addition["anchor_id"] = next_anchor
        next_anchor += 1
        addition["review_key"] = hashlib.sha256(
            f"{latest_by_page[addition['pages'][0]]}|{addition['original_label']}".encode()
        ).hexdigest()[:24]
        addition["is_new"] = True
        questions.append(addition)

    # Stable sort keeps prior page-internal order and the handwritten order above.
    questions.sort(key=lambda q: min(q["pages"]))
    for number, q in enumerate(questions, 1):
        q["id"] = number
        ordered = ("id", "anchor_id", "is_new", "review_key", "pages", "section",
                   "kind", "original_label", "text", "answer", "proof", "note")
        replacement = {key: q.get(key, "") for key in ordered}
        q.clear()
        q.update(replacement)

    metadata = data["metadata"]
    metadata.update(
        snapshot_date="2026-12-21", source_page_count=456,
        last_content_page=454,
        exercise_count=sum(q["kind"] == "exercise" for q in questions),
        theorem_proof_count=sum(q["kind"] == "theorem" for q in questions),
    )
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print(f"updated {len(questions)} groups; metadata={metadata}")


if __name__ == "__main__":
    main()
