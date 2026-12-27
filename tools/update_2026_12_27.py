#!/usr/bin/env python3
import hashlib, json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "renderer" / "题目数据.json"
LATEST = json.loads((ROOT / "monitor" / "latest.json").read_text())
PAGE_IDS = {p["page"]: p["id"] for p in LATEST["pages"]}

def key(pages, label):
    identity = "|".join(PAGE_IDS[p] for p in pages) + "|" + label
    return hashlib.sha256(identity.encode()).hexdigest()[:24]

def q(pages, section, kind, label, text, answer="", proof="", note=""):
    return dict(pages=pages, section=section, kind=kind, original_label=label,
                text=text, answer=answer, proof=proof, note=note,
                review_key=key(pages, label), is_new=True)

new = [
q([457],"微分中值定理与微分方程","theorem","Rolle 定理构造：二阶方程的零点",
  "设二阶可微函数满足 \\(f''(x)+f'(x)=1\\)，并有两个端点条件（原页第18题），证明区间内存在相应导数零点。",
  proof="令 \\(F(x)=(f'(x)-1)e^x\\)，则 \\(F'(x)=(f''(x)+f'(x)-1)e^x=0\\)。结合端点条件先用 Rolle 定理得到 \\(F\\) 的零点，再还原为所需的 \\(f'\\) 零点。",
  note="原页第18题的端点符号较淡；构造函数与 Rolle 定理步骤已核对。"),
q([458],"数列极限","theorem","单调有界数列极限",
  "若 \\(\\ln x_n<1\\)、\\(0<x_n<e\\)，且 \\(\\ln x_{n+1}+1/x_{n+1}<1/\\ln x_n+1/x_n\\)，证明极限存在并求极限。",
  proof="由题设可得 \\(x_{n+1}>x_n\\)，故 \\(\\{x_n\\}\\) 单调递增且有上界 \\(e\\)，于是存在极限 \\(A\\)。令 \\(n\\to\\infty\\)，由极限关系得 \\(\\ln A+1/A\\le1\\)；再结合 \\(\\ln A+1/A\\ge1\\)，故 \\(A=1\\)。"),
q([458,459],"定积分与几何应用","exercise","弧长积分计算",
  "计算 \\(\\displaystyle\\int_1^e\\sqrt{1+[f'(x)]^2}\\,dx\\)，其中原页化简为 \\(\\frac12\\int_1^e(x+x^{-1})dx\\)。",
  answer="\\[\\frac12\\int_1^e\\left(x+\\frac1x\\right)dx=\\frac12\\left[\\frac{x^2}{2}+\\ln x\\right]_1^e=\\frac{e^2+1}{4}.\\]"),
q([460],"导数的几何应用","exercise","曲率公式代入计算",
  "按 \\(K=|y''|/[1+(y')^2]^{3/2}\\) 计算原题指定点的曲率。",
  answer="原页算得 \\(y'=3\\)、\\(y''=1\\)，故 \\[K=\\frac1{(1+3^2)^{3/2}}=\\frac1{10\\sqrt{10}}.\\]"),
q([460],"极限","exercise","反正切展开求极限",
  "计算 \\(\\displaystyle\\lim_{x\\to0}\\frac{x-\\arctan x}{x^3}\\)。",
  answer="利用 \\(\\arctan x=x-x^3/3+o(x^3)\\)，极限为 \\(1/3\\)。原页另写的二阶洛必达中间式需继续求导，不能停在 \\(1/2\\)。",
  note="原页末行写成 \\(1/2\\)，与展开式不符；此处保留具体核对说明。"),
q([461],"积分计算","exercise","第9题：有理函数反常积分",
  "计算 \\(\\displaystyle\\int_{-\\infty}^{1}\\frac{dx}{(x+1)^2+4}\\)。",
  answer="\\[\\frac12\\arctan\\frac{x+1}{2}\\Big|_{-\\infty}^{1}=\\frac{3\\pi}{8}.\\]"),
q([461],"积分与函数方程","exercise","第10题：奇函数积分",
  "已知 \\(f(1)=-f(-1)\\) 且 \\(f'(x)=x^2-2x\\)，求 \\(f(1)-f(0)\\)。",
  answer="由 \\(f(x)=x^3/3-x^2+C\\) 与端点条件得 \\(C=0\\)，故 \\(f(1)-f(0)=-2/3\\)。原页红笔另以定积分复核。"),
q([461],"隐函数求导","exercise","第12题：参数关系的导数",
  "由原页给出的参数关系求 \\(dy/dx\\) 在 \\(\\theta=\\pi/2\\) 处的值。",
  answer="按 \\(dy/dx=(dy/d\\theta)/(dx/d\\theta)\\) 代入，原页结果为 \\(-2/\\pi\\)。"),
q([461],"定积分","exercise","第13题：积分比值",
  "计算 \\(\\displaystyle\\frac{\\int_0^1x(1-x^2+2x+1)dx}{\\int_0^1(-x^2+2x+1)dx}\\)。",
  answer="分子为 \\(11/12\\)，分母为 \\(7/3\\)，故比值为 \\(11/28\\)。"),
q([462],"极限","exercise","洛必达法求复合指数极限",
  "计算原页 \\(x\\to+\\infty\\) 的 \\(0/0\\) 型比值，其中分子含 \\(e^{1/x}-1\\)。",
  answer="同乘适当幂次并用 \\(e^{1/x}-1\\sim1/x\\)，原页核对结果为 \\(1/2\\)。",
  note="题干最外层分子字迹较淡；极限类型和结果已核对。"),
q([462,463],"积分与函数方程","theorem","积分定义函数的单调性",
  "设 \\(F(u)=f\\!\\left(a+\\int_a^u g(t)dt\\right)-f(u)g(u)\\)，并给定 \\(g(u)\\ge0\\) 及端点条件，判断 \\(F\\) 的单调性。",
  proof="求导得 \\[F'(u)=g(u)\\left[f'\\!\\left(a+\\int_a^u g(t)dt\\right)-f'(u)\\right].\\] 由 \\(a+\\int_a^u g(t)dt\\le u\\) 及题设的导数单调性，括号内非正，故 \\(F'(u)\\le0\\)，\\(F\\) 单调不增。"),
q([463],"定积分","exercise","Riemann 和极限",
  "计算 \\(\\displaystyle\\lim_{n\\to\\infty}\\sum_{k=1}^n\\frac1n\\frac{k/n}{1+k/n}\\)。",
  answer="\\[\\int_0^1\\frac{x}{1+x}dx=\\left[x-\\ln(1+x)\\right]_0^1=1-\\ln2.\\]"),
q([464],"广义积分","exercise","对数幂型广义积分",
  "讨论 \\(\\displaystyle\\int_2^{+\\infty}\\frac{\\ln x}{x^p}dx\\) 的敛散性。",
  answer="分部积分或比较可得当且仅当 \\(p>1\\) 收敛。"),
q([465],"参数方程求导","exercise","参数曲线二阶导数",
  "由原页参数式求 \\(d^2y/dx^2\\) 在 \\(t=1\\) 处的值。",
  answer="先算 \\(dy/dx=3(t^2+1)^2\\)，再除以 \\(dx/dt=1/(1+t^2)\\)，得 \\(d^2y/dx^2=12t(t^2+1)^2\\)，代入 \\(t=1\\) 为 \\(48\\)。"),
q([465],"高阶导数","exercise","Leibniz 公式：\\(x^2 2^x\\) 的 n 阶导数",
  "求 \\(y=x^2 2^x\\) 的 \\(n\\) 阶导数。",
  answer="\\[y^{(n)}=x^2(\\ln2)^n2^x+2n x(\\ln2)^{n-1}2^x+n(n-1)(\\ln2)^{n-2}2^x.\\] 特别地 \\(y^{(n)}(0)=n(n-1)(\\ln2)^{n-2}\\)。"),
q([466],"变上限积分","exercise","Leibniz 法则求导",
  "设 \\(\\psi(x)=x\\int_0^{x^2}f(t)dt\\)，求 \\(\\psi'(x)\\)。",
  answer="\\[\\psi'(x)=\\int_0^{x^2}f(t)dt+2x^2f(x^2).\\]"),
q([466],"极限与渐近展开","exercise","三阶展开确定参数",
  "设 \\(f(x)=x+a(x-x^2/2+x^3/3+o(x^3))+bx(x-x^3/3+o(x^3))\\)，按题设的低阶项消失条件求 \\(a,b\\)。",
  answer="比较系数得 \\(1+a=0\\)、\\(-a/2+b=0\\)，故 \\(a=-1,b=-1/2\\)。"),
q([466,467],"定积分与几何应用","exercise","旋转体体积",
  "原页阴影区域绕轴旋转，利用 \\(y=A\\sin^2x\\) 计算体积并由给定体积反求 \\(A\\)。",
  answer="\\[V=2\\pi A\\int_0^{\\pi/2}x\\sin x\\,dx=\\frac{A\\pi^2}{4}.\\] 由题设体积得到 \\(A=8\\pi\\)。"),
q([467],"函数单调性","exercise","导数符号与极值",
  "已知 \\(f'(x)=\\sqrt{1+x^2}(2x-1)\\)，判断单调区间与极值。",
  answer="临界点为 \\(x=1/2\\)。在 \\(( -\\infty,1/2)\\) 上递减，在 \\((1/2,+\\infty)\\) 上递增，故 \\(x=1/2\\) 为极小值点。"),
q([468],"微分方程应用","exercise","Newton 冷却定律",
  "室温 \\(20^\\circ\\mathrm C\\)，物体初温 \\(120^\\circ\\mathrm C\\)，半小时后为 \\(30^\\circ\\mathrm C\\)。求温度模型。",
  answer="令 \\(T-20=Ce^{kt}\\)。由 \\(T(0)=120\\) 得 \\(C=100\\)，由 \\(T(0.5)=30\\) 得 \\(e^{k/2}=1/10\\)，故 \\[T(t)=20+100e^{-2(\\ln10)t}.\\]"),
q([469],"凸函数","theorem","凸函数切线与零点位置",
  "设 \\(f''(x)>0\\)，且 \\(f(a)=0,f(b)>0\\)。用 \\(x=b\\) 处切线的横截距估计零点位置。",
  proof="切线为 \\(y-f(b)=f'(b)(x-b)\\)，横截距 \\(x_0=b-f(b)/f'(b)\\)。凸函数图像在切线上方，所以 \\(f(a)=0\\) 推出 \\(a<x_0<b\\)，即 \\[b-a>\\frac{f(b)}{f'(b)}.\\]"),
q([470],"广义积分","exercise","指数型端点广义积分",
  "讨论含 \\(e^{1/x}/x^2\\) 的端点广义积分敛散性。",
  answer="在 \\(x\\to0^+\\) 时令 \\(t=1/x\\)，化为指数函数在无穷远的积分，故发散；原页同时比较了另一侧的收敛性。",
  note="原页积分上下限被后写内容遮挡；已保留可确认的 \\(0^+\\) 端结论。"),
q([471],"极限","exercise","三个典型极限",
  "计算原页列出的三个极限：\\(\\lim_{x\\to+\\infty}y/x\\)、\\(\\lim_{x\\to-\\infty}(y-kx)\\) 与三角 Riemann 和。",
  answer="原页结果依次为 \\(1\\)、\\(-\\pi/2\\)，以及 \\[\\lim_{n\\to\\infty}\\frac1{n^2}\\sum_{k=1}^n k\\sin\\frac{k}{n}=\\int_0^1x\\sin x\\,dx=\\sin1-\\cos1.\\]"),
q([472],"微分方程与高阶导数","exercise","二阶线性微分方程及 n 阶导数",
  "已知 \\(f''(x)-2f'(x)=2(x+1)\\)、\\(f(0)=1\\)，求通解并写出高阶导数。",
  answer="令 \\(z=f'\\)，解 \\(z'-2z=2(x+1)\\) 得 \\(f(x)=-x-3/2+Ce^{2x}\\)。由 \\(f(0)=1\\) 得 \\(C=5/2\\)，故对 \\(n\\ge2\\)，\\[f^{(n)}(0)=\\frac52\\,2^n.\\]"),
q([472],"曲线积分","exercise","参数曲线弧长",
  "按 \\(L=\\int\\sqrt{x'(t)^2+y'(t)^2}\\,dt\\) 计算原页参数曲线的弧长。",
  answer="原页化简为 \\(\\int_0^1 3\\sin t\\,dt\\) 型积分；参数范围与最终常数在页底被截断，需结合原题核对。",
  note="需核对：第472页页底的参数范围和最终弧长写在下一行之外。"),
q([473],"极限","exercise","指数型极限",
  "计算 \\(\\displaystyle\\lim_{x\\to0}(\\cos2x+2x\\sin2x)^{1/x^4}\\)。",
  answer="设底数为 \\(1+u(x)\\)，展开得 \\(u(x)\\sim x^4/2\\)，故极限为 \\(e^{1/2}\\)。"),
q([473],"含参积分","exercise","分段积分定义函数",
  "设 \\(t\\in[0,1]\\)，按 \\(x\\le1\\) 与 \\(x>1\\) 分段计算原页给出的积分函数。",
  answer="原页先拆成 \\(\\int_0^x\\) 与 \\(\\int_x^1\\)，再分别积分；\\(x>1\\) 时结果化为 \\(\\frac43x^3-x^2+\\frac13\\)。",
  note="第473页第一分段首项系数较淡；保留原页截图供核对。"),
q([474],"定积分与几何应用","exercise","旋转体体积与弧长微元",
  "由参数曲线 \\(x=3\\cos t\\)、\\(y=3\\sin t\\) 计算旋转体体积，并写出弧长微元。",
  answer="\\[V=\\frac25\\pi+3\\pi\\int_0^{\\pi/2}\\sin^3t\\cos t\\,dt=\\frac{86}{105}\\pi.\\] 且 \\[ds=\\sqrt{(x')^2+(y')^2}\\,dt=3\\sin t\\cos t\\,dt.\\]"),
q([475],"凸函数","theorem","Taylor 展开证明凸函数在切线上方",
  "设 \\(f''(x)>0\\)，证明函数图像位于任一点的切线上方。",
  proof="在 \\(0\\) 附近作 Taylor 展开：\\[f(x)=f(0)+f'(0)x+\\frac{f''(\\xi)}{2}x^2>f(0)+f'(0)x.\\] 平移坐标即可得到任意切点的结论。"),
q([475,476],"广义积分","exercise","对数广义积分的分部积分",
  "计算 \\(\\displaystyle\\int_1^{+\\infty}\\frac{\\ln x}{x^2}dx\\)。",
  answer="分部积分得 \\[\\int_1^{+\\infty}\\frac{\\ln x}{x^2}dx=\\left[-\\frac{\\ln x}{x}\\right]_1^{\\infty}+\\int_1^{\\infty}\\frac{dx}{x^2}=1.\\]"),
q([476],"极限","exercise","积分中值型极限",
  "计算 \\(\\displaystyle\\lim_{x\\to0^+}\\frac{\\int_0^x\\sqrt{u}\\,e^{-u}du}{x^{3/2}}\\)。",
  answer="洛必达得 \\(\\sqrt{x}e^{-x}/[(3/2)\\sqrt{x}]\\to2/3\\)。"),
q([477],"微分方程与极值","exercise","由微分方程判断极值",
  "设 \\(3x^2+3(y')^2y''-3+3y'(x)=0\\)，求曲线在 \\(x=\\pm1\\) 附近的极值信息。",
  answer="先令 \\(y'(x)=0\\)，在 \\(x=1\\) 与 \\(x=-1\\) 分别代回方程判定二阶导数符号。原页结论：\\(x=1\\) 为极大值点，\\(x=-1\\) 为极小值点。"),
q([478],"微分中值定理","theorem","负极限条件下的导数零点",
  "已知 \\(\\lim_{x\\to0^+}f(x)/x=A<0\\) 且 \\(f(1)>0\\)，证明 \\((0,1)\\) 内存在 \\(\\xi\\) 使 \\(f'(\\xi)=0\\)。",
  proof="令 \\(F(x)=xf(x)\\)，连续延拓取 \\(F(0)=0\\)。由极限可得 \\(f(0)=0\\) 且右侧邻域内 \\(f(x)<0\\)；结合 \\(f(1)>0\\)，存在 \\(\\eta\\in(0,1)\\) 使 \\(f(\\eta)=0\\)。在 \\([0,\\eta]\\) 上用 Rolle 定理，得 \\(f'(\\xi)=0\\)。"),
q([478],"极限","exercise","对数指数复合极限",
  "计算 \\(\\displaystyle\\lim_{x\\to0}\\frac{\\ln(1+e^x+ax^2+bx)}{x}\\) 在原题给定抵消条件下的值。",
  answer="将对数内展开为 \\(1+e^x+ax^2+bx\\)，按原页条件消去常数与一次项后，商的极限为 \\(0\\)。",
  note="原题常数项在第478页被粉色遮盖；只记录可确认的展开与结论。"),
q([479],"Taylor 公式","theorem","Taylor 下界与积分符号",
  "用二阶 Taylor 公式估计 \\(f(x)\\)，并据此判断 \\(\\int_0^1f(x)dx\\) 的符号。",
  proof="在 \\(x=1/2\\) 展开：\\[f(x)=f(1/2)+f'(1/2)(x-1/2)+\\frac{f''(\\xi)}2(x-1/2)^2.\\] 由原题的二阶导数符号得到严格下界，积分后推出原页结论 \\(f(1/2)<0\\)。"),
q([479],"广义积分","exercise","有理函数广义积分拆分",
  "讨论 \\(\\displaystyle\\int_5^{+\\infty}\\frac{dx}{(x-1)(x-3)}\\)。",
  answer="\\[\\frac1{(x-1)(x-3)}=\\frac12\\left(\\frac1{x-3}-\\frac1{x-1}\\right),\\] 两项组合后收敛，可直接取上限极限。"),
q([479],"极限","exercise","反正切差的二阶尺度",
  "计算 \\(\\displaystyle\\lim_{x\\to+\\infty}\\frac{\\arctan(x+1)-\\arctan x}{1/x^2}\\)。",
  answer="由中值定理，存在 \\(\\xi\\in(x,x+1)\\) 使分子为 \\(1/(1+\\xi^2)\\)，故极限为 \\(1\\)。"),
q([480,481],"积分方程","exercise","Volterra 积分方程与参数确定",
  "解积分方程 \\[f(x)+\\int_0^x f(u)du=2ax,\\qquad f(0)=0,\\] 并由 \\(\\int_0^1f(x)dx=1\\) 求参数 \\(a\\)。",
  answer="两边求导得 \\(f'(x)+f(x)=2a\\)。解得 \\(f(x)=2a+Ce^{-x}\\)，由 \\(f(0)=0\\) 得 \\(C=-2a\\)，所以 \\(f(x)=2a(1-e^{-x})\\)。再由 \\[\\int_0^1f(x)dx=2a\\left(1-\\int_0^1e^{-x}dx\\right)=\\frac{2a}{e}=1\\] 得 \\(a=e/2\\)。")
]

d = json.loads(DATA.read_text())
questions = d["questions"]
questions[:] = [x for x in questions if x.get("anchor_id", 0) < 598]
for item in questions:
    item["is_new"] = False
for i, item in enumerate(new, start=598):
    item["anchor_id"] = i
    questions.append(item)
for i, item in enumerate(questions, start=1):
    item["id"] = i
d["metadata"].update(snapshot_date="2026-12-27", source_page_count=481,
                     last_content_page=481,
                     exercise_count=sum(x["kind"] == "exercise" for x in questions),
                     theorem_proof_count=sum(x["kind"] == "theorem" for x in questions))
DATA.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
print(f"updated {len(questions)} groups; added {len(new)}")
