#!/usr/bin/env python3
import hashlib
import json
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "renderer" / "题目数据.json"
SHARE = "MJbDtYQRseZYpHrdMvT74z"


def q(pages, section, kind, label, text, answer="", proof="", note=""):
    return {"pages": pages, "section": section, "kind": kind,
            "original_label": label, "text": text, "answer": answer,
            "proof": proof, "note": note}


NEW = [
q([402], "定积分的换元法与分部积分法", "exercise", "例3　单调函数的积分不等式",
  "设 \\(f\\in C[a,b]\\) 且单调递增。证明 \\[\\int_a^bxf(x)\\,dx\\ge \\frac{a+b}{2}\\int_a^bf(x)\\,dx.\\]",
  "令 \\(F(x)=\\int_a^xtf(t)\\,dt-\\frac{a+x}{2}\\int_a^xf(t)\\,dt\\)。则 \\(F(a)=0\\)，且 \\[F'(x)=\\frac12\\int_a^x[f(x)-f(t)]\\,dt\\ge0.\\]故 \\(F(b)\\ge0\\)。"),
q([403], "定积分的换元法与分部积分法", "exercise", "例4　积分函数的无穷小阶",
  "设 \\(f(x)=\\int_0^{x^2}(e^{t^2}-1)\\,dt\\)。当 \\(x\\to0\\) 时，判断 \\(f(x)\\) 是几阶无穷小。",
  "由 \\(e^{t^2}-1=t^2+O(t^4)\\)，\\[f(x)=\\int_0^{x^2}(t^2+O(t^4))\\,dt=\\frac13x^6+O(x^{10}),\\]故为 \\(x^6\\) 的同阶无穷小。"),
q([404], "定积分的应用", "theorem", "平面图形面积的微元法",
  "整理直角坐标下平面区域面积公式：若 \\(f\\ge g\\)，则 \\(S=\\int_a^b[f(x)-g(x)]\\,dx\\)；交叉时取绝对值。按 \\(y\\) 积分同理。",
  "\\[S=\\int_a^b|f(x)-g(x)|\\,dx,\\qquad S=\\int_c^d|F(y)-G(y)|\\,dy.\\]"),
q([405], "定积分的应用", "theorem", "极坐标下的面积公式",
  "推导极坐标曲线 \\(r=r(\\theta)\\) 的扇形面积微元与面积公式。",
  "\\[dS=\\frac12r^2(\\theta)\\,d\\theta,\\qquad S=\\frac12\\int_\\alpha^\\beta r^2(\\theta)\\,d\\theta.\\]"),
q([405,406,407], "定积分的应用", "exercise", "例1　两曲线所围区域面积",
  "求曲线 \\(x=2y-y^2\\) 与直线 \\(x+y=0\\) 所围区域 \\(D\\) 的面积。",
  "交点对应 \\(y=-1,0,3\\)。按 \\(y\\) 分段积分或用极坐标计算，得 \\[S=\\int_{-3}^{0}[1+\\sqrt{1-x}+x]\\,dx+\\int_0^1[\\sqrt{1-x}-(1-\\sqrt{1-x})]\\,dx=\\frac92.\\]"),
q([407,408], "定积分的应用", "exercise", "例2　旋轮线与横轴所围面积",
  "求旋轮线 \\(x=a(t-\\sin t),\\ y=a(1-\\cos t)\\)（\\(0\\le t\\le2\\pi\\)）与 \\(x\\) 轴所围面积。",
  "\\[S=\\int_0^{2\\pi}y(t)x'(t)\\,dt=a^2\\int_0^{2\\pi}(1-\\cos t)^2\\,dt=3\\pi a^2.\\]"),
q([408], "定积分的应用", "exercise", "例3　心脏线面积",
  "求心脏线 \\(r=a(1+\\cos\\theta)\\) 所围面积。",
  "\\[S=\\frac12\\int_0^{2\\pi}a^2(1+\\cos\\theta)^2\\,d\\theta=\\frac{3\\pi a^2}{2}.\\]"),
q([409,410], "定积分的应用", "theorem", "曲线弧长公式",
  "由弧长微元推导直角坐标、参数方程和极坐标下的弧长公式。",
  "\\[ds=\\sqrt{(x'(t))^2+(y'(t))^2}\\,dt.\\]特别地，\\[ds=\\sqrt{1+[f'(x)]^2}\\,dx,\\qquad ds=\\sqrt{r^2(\\theta)+[r'(\\theta)]^2}\\,d\\theta.\\]"),
q([420], "广义积分", "theorem", "无穷区间广义积分的定义",
  "给出 \\(\\int_a^{+\\infty}f(x)\\,dx\\) 的收敛定义以及 \\(\\int_{-\\infty}^{+\\infty}f(x)\\,dx\\) 的拆分原则。",
  "\\[\\int_a^{+\\infty}f(x)\\,dx=\\lim_{A\\to+\\infty}\\int_a^Af(x)\\,dx.\\]双侧积分须左右两部分分别收敛，不能用对称主值代替。"),
q([420], "广义积分", "exercise", "例1　万有引力作功",
  "质量为 \\(m\\) 的物体从距地心 \\(R\\) 处移到 \\(kR\\) 处，求万有引力所作的功；并写出移至无穷远的结果。",
  "\\[W=GMm\\int_R^{kR}\\frac{dx}{x^2}=GMm\\left(\\frac1R-\\frac1{kR}\\right),\\qquad W_{\\infty}=\\frac{GMm}{R}.\\]"),
q([421], "广义积分", "exercise", "例2　阻力作用下的滑行距离",
  "运动物体质量为 \\(m\\)，阻力与速度成正比 \\(F=kv\\)。初速度为 \\(v_0\\)，求速度趋于零时的总路程。",
  "由 \\(m\\,dv/dt=-kv\\)，得 \\(v(t)=v_0e^{-kt/m}\\)，故 \\[S=\\int_0^{+\\infty}v(t)\\,dt=\\frac{mv_0}{k}.\\]"),
q([421], "广义积分", "exercise", "例3　无界区域的面积",
  "求区域 \\(D=\\{(x,y):0\\le y\\le1/x,\\ x\\ge1\\}\\) 的面积并判断是否有限。",
  "\\[S=\\int_1^{+\\infty}\\frac{dx}{x}=+\\infty,\\]故面积发散。"),
q([422], "广义积分", "theorem", "无穷区间积分的拆分与主值",
  "说明 \\(\\int_{-\\infty}^{+\\infty}f(x)\\,dx\\) 的通常收敛与 Cauchy 主值的区别。",
  "通常收敛要求 \\(\\int_{-\\infty}^af\\) 与 \\(\\int_a^{+\\infty}f\\) 都收敛；对称极限存在只能说明主值存在。"),
q([422,423], "广义积分", "exercise", "例1　主值存在但广义积分发散",
  "判断 \\(\\int_{-\\infty}^{+\\infty}\\frac{x}{1+x^2}\\,dx\\) 的收敛性。",
  "左右两部分分别对数发散，故广义积分发散；但被积函数为奇函数，对称 Cauchy 主值等于 \\(0\\)。"),
q([423,424], "广义积分", "theorem", "无穷区间的 p 积分判别",
  "判断 \\(\\int_1^{+\\infty}x^{-p}\\,dx\\) 的敛散性。",
  "\\[\\int_1^{+\\infty}\\frac{dx}{x^p}\\begin{cases}\\text{收敛},&p>1,\\\\\\text{发散},&p\\le1.\\end{cases}\\]"),
q([424], "广义积分", "theorem", "无穷区间积分的 Cauchy 判别准则",
  "写出 \\(\\int_a^{+\\infty}f(x)\\,dx\\) 收敛的 Cauchy 判别准则。",
  "对任意 \\(\\varepsilon>0\\)，存在 \\(X>a\\)，使任意 \\(A_2>A_1>X\\) 均有 \\(\\left|\\int_{A_1}^{A_2}f(x)\\,dx\\right|<\\varepsilon\\)。"),
q([424,425], "广义积分", "theorem", "无穷区间积分比较判别法",
  "设 \\(0\\le f(x)\\le g(x)\\)（\\(x\\) 充分大）。比较两广义积分的敛散性。",
  "若 \\(\\int_a^{+\\infty}g\\) 收敛，则 \\(\\int_a^{+\\infty}f\\) 收敛；若 \\(\\int_a^{+\\infty}f\\) 发散，则 \\(\\int_a^{+\\infty}g\\) 发散。"),
q([425,426], "广义积分", "theorem", "无穷区间积分极限比较法",
  "设 \\(f,g>0\\)，且 \\(\\lim_{x\\to\\infty}f(x)/g(x)=c\\)。给出极限比较结论。",
  "当 \\(0<c<\\infty\\) 时同敛散；\\(c=0\\) 时 \\(\\int g\\) 收敛推出 \\(\\int f\\) 收敛；\\(c=+\\infty\\) 时 \\(\\int g\\) 发散推出 \\(\\int f\\) 发散。"),
q([427], "广义积分", "exercise", "例1　有理函数广义积分",
  "判断 \\(\\int_1^{+\\infty}\\frac{x^3-1}{x^4+x^2+1}\\,dx\\) 的敛散性。",
  "被积函数与 \\(1/x\\) 同阶，故发散。"),
q([427], "广义积分", "exercise", "例2　含余弦的广义积分",
  "判断 \\(\\int_1^{+\\infty}(1-\\cos(1/x))\\,dx\\) 的敛散性。",
  "\\(1-\\cos(1/x)\\sim1/(2x^2)\\)，故收敛。"),
q([427], "广义积分", "exercise", "例3　反正切函数的广义积分",
  "判断 \\(\\int_1^{+\\infty}\\frac{\\arctan x}{(1+x^2)^{3/2}}\\,dx\\) 的敛散性。",
  "被积函数与 \\(1/x^2\\) 同阶，故收敛。"),
q([427,428], "广义积分", "exercise", "例4　高斯尾积分",
  "证明 \\(\\int_1^{+\\infty}e^{-x^2}\\,dx\\) 收敛。",
  "当 \\(x\\) 足够大时 \\(e^{-x^2}<1/x^2\\)，由比较判别法收敛。"),
q([428], "广义积分", "exercise", "例5　振荡组合的广义积分",
  "判断 \\(\\int_1^{+\\infty}[1-\\cos(1/\\sqrt{x})-\\sin(1/(2x))]\\,dx\\) 的敛散性。",
  "Taylor 展开后首项为 \\(1/(24x^2)+o(x^{-2})\\)，故与 \\(1/x^2\\) 同敛而收敛。"),
q([428,429], "广义积分", "exercise", "例6　对数幂广义积分",
  "判断 \\(\\int_1^{+\\infty}\\frac{\\ln x}{x^p}\\,dx\\) 的敛散性。",
  "\\(p>1\\) 时取 \\(1<c<p\\)，有 \\(\\ln x/x^p<1/x^c\\)；\\(p\\le1\\) 时发散。因此仅当 \\(p>1\\) 收敛。"),
q([429,430], "广义积分", "exercise", "例7　幂与迭代对数积分",
  "讨论 \\(\\int_3^{+\\infty}\\frac{dx}{x^p(\\ln x)^q(\\ln\\ln x)^r}\\) 的敛散性。",
  "逐级换元比较得：\\(p>1\\) 收敛，\\(p<1\\) 发散；\\(p=1,q>1\\) 收敛，\\(p=1,q<1\\) 发散；\\(p=q=1\\) 时当且仅当 \\(r>1\\) 收敛。"),
q([431], "广义积分", "theorem", "无界函数广义积分的定义",
  "若 \\(f\\) 在端点 \\(a\\) 无界，定义 \\(\\int_a^bf(x)\\,dx\\) 的收敛性。",
  "\\[\\int_a^bf(x)\\,dx=\\lim_{\\varepsilon\\downarrow0}\\int_{a+\\varepsilon}^bf(x)\\,dx.\\]若区间内有奇点，必须在每个奇点处分段。"),
q([431], "广义积分", "exercise", "例1　端点奇异积分",
  "计算 \\(\\int_0^1x^{-1/2}\\,dx\\)。",
  "\\[\\int_0^1\\frac{dx}{\\sqrt{x}}=\\lim_{\\varepsilon\\downarrow0}2(1-\\sqrt\\varepsilon)=2.\\]"),
q([431], "广义积分", "theorem", "绝对收敛推出收敛",
  "设 \\(f\\in C(a,b]\\)。若 \\(\\int_a^b|f(x)|\\,dx\\) 收敛，证明 \\(\\int_a^bf(x)\\,dx\\) 收敛。",
  "由 \\(f^+=(|f|+f)/2\\)、\\(f^-=(|f|-f)/2\\) 或 Cauchy 判别准则可得。"),
q([432], "广义积分", "theorem", "广义积分的区间可加性",
  "说明广义积分在分点处的可加性。",
  "当各段都收敛时，\\[\\int_a^cf+\\int_c^bf=\\int_a^bf.\\]若分点是奇点，必须分别取极限。"),
q([432], "广义积分", "theorem", "广义积分的线性性质",
  "设 \\(\\int_a^bf\\)、\\(\\int_a^bg\\) 都收敛，写出线性性质。",
  "\\[\\int_a^b(kf+lg)=k\\int_a^bf+l\\int_a^bg.\\]"),
q([432], "广义积分", "theorem", "有限端点的 p 积分判别",
  "判断 \\(\\int_0^1x^{-p}\\,dx\\) 的敛散性。",
  "\\[\\int_0^1\\frac{dx}{x^p}\\begin{cases}\\text{收敛},&p<1,\\\\\\text{发散},&p\\ge1.\\end{cases}\\]"),
q([433], "广义积分", "exercise", "例2　对数奇异积分",
  "计算 \\(\\int_0^1\\ln x\\,dx\\)。",
  "\\[\\int_0^1\\ln x\\,dx=[x\\ln x-x]_0^1=-1.\\]"),
q([433], "广义积分", "exercise", "例3　反三角函数型奇异积分",
  "计算 \\(\\int_0^1(1-x^2)^{-1/2}\\,dx\\)。",
  "\\[\\int_0^1\\frac{dx}{\\sqrt{1-x^2}}=[\\arcsin x]_0^1=\\frac\\pi2.\\]"),
q([434], "广义积分", "theorem", "无界函数积分的 Cauchy 判别准则",
  "给出端点 \\(a\\) 为奇点时的 Cauchy 判别准则。",
  "对任意 \\(\\varepsilon>0\\)，存在 \\(\\delta>0\\)，使 \\(a<x_1<x_2<a+\\delta\\) 时 \\(\\left|\\int_{x_1}^{x_2}f(x)\\,dx\\right|<\\varepsilon\\)。"),
q([434,435], "广义积分", "theorem", "无界函数积分比较判别法",
  "设奇点附近 \\(0\\le f(x)\\le g(x)\\)。比较两积分的敛散性。",
  "\\(\\int g\\) 收敛则 \\(\\int f\\) 收敛；\\(\\int f\\) 发散则 \\(\\int g\\) 发散。"),
q([435], "广义积分", "theorem", "无界函数积分极限比较法",
  "设奇点附近 \\(f,g>0\\)，且 \\(\\lim f/g=c\\)。写出极限比较结论。",
  "\\(0<c<\\infty\\) 时同敛散；\\(c=0\\) 时由 \\(g\\) 的收敛推出 \\(f\\) 收敛；\\(c=+\\infty\\) 时由 \\(g\\) 的发散推出 \\(f\\) 发散。"),
q([435,436], "广义积分", "exercise", "例1　端点处的幂与对数",
  "讨论 \\(\\int_0^{1/e}\\frac{dx}{x^p|\\ln x|^q}\\) 的敛散性。",
  "换元 \\(u=-\\ln x\\)。结论：\\(p<1\\) 收敛，\\(p>1\\) 发散；\\(p=1\\) 时当且仅当 \\(q>1\\) 收敛。"),
q([436], "广义积分", "exercise", "例2　同时含零点与无穷远奇性的积分",
  "讨论 \\(\\int_0^{+\\infty}\\frac{dx}{x^p(x+1)}\\) 的敛散性。",
  "在 \\(0\\) 附近要求 \\(p<1\\)，在无穷远要求 \\(p+1>1\\)，故当且仅当 \\(0<p<1\\) 收敛。"),
q([437], "广义积分", "exercise", "例3　对数与端点幂",
  "讨论 \\(\\int_0^1\\frac{\\ln x}{x^p}\\,dx\\) 的敛散性。",
  "当且仅当 \\(p<1\\) 收敛。"),
q([437], "广义积分", "exercise", "例4　多个奇点的积分",
  "讨论 \\(\\int_{-\\infty}^{+\\infty}\\prod_{i=1}^n|x-a_i|^{-p_i}\\,dx\\) 的局部收敛条件。",
  "每个有限奇点 \\(a_i\\) 附近必须有 \\(p_i<1\\)；无穷远还需单独比较总幂次。笔记本页给出的有限奇点条件为 \\(p_i<1\\)。"),
q([437], "广义积分", "theorem", "Dirichlet 积分与 Cauchy 主值提示",
  "记录 \\(\\int_{-\\infty}^{+\\infty}\\sin x/x\\,dx\\) 的处理要点，并区分通常广义积分与 Cauchy 主值。",
  "被积函数在 \\(0\\) 处为可去奇点；无穷远的振荡积分需用 Dirichlet 判别。主值存在不等于左右两端分别收敛。"),
q([437,438], "广义积分", "theorem", "绝对收敛与条件收敛",
  "定义广义积分的绝对收敛和条件收敛，并说明二者关系。",
  "若 \\(\\int|f(x)|\\,dx\\) 收敛，则 \\(\\int f(x)\\,dx\\) 绝对收敛；\\(\\int f\\) 收敛而 \\(\\int|f|\\) 发散称条件收敛。"),
]


def main():
    data = json.loads(DATA.read_text())
    doc = json.load(urllib.request.urlopen(
        f"https://api.goodnotes.com/v3/documents/{SHARE}"))["document"]
    questions = data["questions"]
    if questions[-1]["id"] != 516:
        raise SystemExit("unexpected source data; refusing to append twice")
    for item in questions:
        item["is_new"] = False
    for item in NEW:
        item["id"] = len(questions) + 1
        item["anchor_id"] = item["id"] + 1
        item["is_new"] = True
        page_id = doc["pageIds"][item["pages"][0] - 1]
        item["review_key"] = hashlib.sha256(
            f"{page_id}|{item['original_label']}".encode()).hexdigest()[:24]
        questions.append({key: item[key] for key in (
            "id", "anchor_id", "is_new", "review_key", "pages", "section",
            "kind", "original_label", "text", "answer", "proof", "note")})
    data["metadata"].update(
        snapshot_date="2026-12-18", source_page_count=438,
        last_content_page=438,
        exercise_count=sum(x["kind"] == "exercise" for x in questions),
        theorem_proof_count=sum(x["kind"] == "theorem" for x in questions),
    )
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print(data["metadata"], len(questions))


if __name__ == "__main__":
    main()
