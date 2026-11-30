# 函数极限

[返回题库目录](README.md)

## 095　例1

[第 111 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-111)

用函数极限的定义证明


$$
\lim_{x\to0}x\sin\frac1x=0.
$$



## 096　例2

[第 111 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-111)

用函数极限的定义证明


$$
\lim_{x\to2}x^3=8.
$$



## 097　例3

[第 111 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-111)、[第 112 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-112)

用函数极限的定义证明


$$
\lim_{x\to2}\sqrt[4]{x}=\sqrt[4]{2}.
$$



## 098　例4

[第 112 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-112)

证明


$$
\lim_{x\to\pi/4}\sin x=\frac{\sqrt2}{2}.
$$



## 099　作业1

[第 113 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-113)

证明：对任意 $x_0\in\mathbb R$，


$$
\lim_{x\to x_0}\sin x=\sin x_0.
$$



## 100　作业2

[第 113 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-113)

证明：对任意 $x_0\in\mathbb R$，


$$
\lim_{x\to x_0}\cos x=\cos x_0.
$$



## 101　作业3

[第 113 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-113)

设 $x_0>0$。证明


$$
\lim_{x\to x_0}\ln x=\ln x_0.
$$



## 102　作业4

[第 113 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-113)

证明：对任意 $x_0\in\mathbb R$，


$$
\lim_{x\to x_0}e^x=e^{x_0}.
$$



## 103　作业5／定理证明

[第 113 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-113)、[第 114 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-114)

证明


$$
\lim_{x\to x_0}f(x)=A\iff
\lim_{x\to x_0^-}f(x)=A\ \text{且}\ \lim_{x\to x_0^+}f(x)=A.
$$



<details>
<summary>展开证明</summary>

必要性：若双侧极限为 $A$，则给定 $\varepsilon>0$，取 $\delta>0$ 使 $0<|x-x_0|<\delta$ 时 $|f(x)-A|<\varepsilon$。限制为 $x<x_0$ 或 $x>x_0$，便分别得到两个单侧极限均为 $A$。
充分性：由左极限、右极限，分别取 $\delta_1,\delta_2>0$，保证相应单侧邻域内 $|f(x)-A|<\varepsilon$。令 $\delta=\min(\delta_1,\delta_2)$。若 $0<|x-x_0|<\delta$，则 $x$ 必在左侧或右侧，使用相应估计即可。因此双侧极限为 $A$。

</details>

证明按原笔记思路整理并补齐步骤；可展开原页核对。

## 104　补充证明：根式

[第 113 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-113)

设 $x_0>0$、$n\in\mathbb N^*$。证明


$$
\lim_{x\to x_0}x^{1/n}=x_0^{1/n}.
$$



## 105　作业：Dirichlet 函数

[第 113 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-113)

设


$$
D(x)=\begin{cases}1,&x\in\mathbb Q,\\0,&x\notin\mathbb Q.\end{cases}
$$


证明：对任意 $x_0\in\mathbb R$，$\lim_{x\to x_0}D(x)$ 不存在。

## 106　例1：左右极限

[第 115 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-115)

证明 $\displaystyle\lim_{x\to0}\arctan\frac1x$ 不存在。

## 107　例2：左右极限

[第 115 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-115)

证明 $\displaystyle\lim_{x\to0}e^{1/x}$ 不存在。

## 108　例：无穷远处的极限

[第 116 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-116)

讨论极限


$$
\lim_{x\to\infty}\frac{x}{|x|+1}.
$$



原笔记此处的 x→∞ 同时考察正、负两个无穷远方向。

## 109　函数极限的唯一性与局部有界性

[第 116 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-116)

证明：（1）一点处的有限函数极限唯一；（2）若 $f(x)\to A\in\mathbb R$，则 $f$ 在极限点的某个去心邻域内有界。

<details>
<summary>展开证明</summary>

（1）若极限同时为 $A\ne B$，取 $\varepsilon=|A-B|/3$。在两个极限条件给出的公共去心邻域内，有


$$
|A-B|\le|A-f(x)|+|f(x)-B|<2|A-B|/3,
$$


矛盾。（2）在定义中取 $\varepsilon=1$，则某个去心邻域内 $|f(x)-A|<1$，从而 $|f(x)|<|A|+1$。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

## 110　例：局部条件与全局有界性

[第 117 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-117)

设 $f$ 在 $[a,+\infty)$ 上有定义，且对每个 $A>a$，$f$ 在 $[a,A]$ 上有界。若 $\lim_{x\to+\infty}f(x)$ 存在且有限，证明 $f$ 在 $[a,+\infty)$ 上有界。

## 111　函数极限的保号性与保序性

[第 117 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-117)

若 $f(x)\to A>B$，证明充分接近极限点时有 $f(x)>B$。若去心邻域内 $f(x)\ge B$，且 $f(x)\to A$，证明 $A\ge B$。

<details>
<summary>展开证明</summary>

取 $\varepsilon=(A-B)/2$，在充分小的去心邻域内，$|f(x)-A|<\varepsilon$，故 $f(x)>(A+B)/2>B$。第二个命题用反证：若 $A<B$，同样的估计给出邻域内 $f(x)<B$，与条件矛盾。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

## 112　函数极限的四则运算

[第 118 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-118)

设 $f(x)\to A$、$g(x)\to B$、$c\in\mathbb R$。证明常数倍、和、乘积的极限分别为 $cA$、$A+B$、$AB$；若 $B\ne0$，则商的极限为 $A/B$。

<details>
<summary>展开证明</summary>

常数倍与和使用 $|cf-cA|=|c||f-A|$ 及 $|f+g-A-B|\le|f-A|+|g-B|$。由局部有界性，某个去心邻域内可取 $|g|\le M$，从而


$$
|fg-AB|\le|g||f-A|+|A||g-B|\le M|f-A|+|A||g-B|\to0.
$$


若 $B\ne0$，进一步缩小邻域使 $|g|>|B|/2$，于是


$$
\left|\frac1g-\frac1B\right|\le\frac2{B^2}|g-B|\to0.
$$


再对 $f(1/g)$ 应用乘法结论。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

## 113　例1

[第 118 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-118)

讨论极限


$$
\lim_{x\to\infty}\frac{x+2}{2x+\sqrt{x^2+4}}.
$$



按原笔记，同时比较 x→+∞ 与 x→−∞。

## 114　例2

[第 118 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-118)

求极限


$$
\lim_{x\to0}\frac{\sqrt{1+x}-\sqrt{1-x}}x.
$$



## 115　例3

[第 119 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-119)

设 $n\in\mathbb N^*$。求极限


$$
\lim_{x\to0}\frac{(1+x)^n-1}{x}.
$$



## 116　例4

[第 119 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-119)

设 $m,n\in\mathbb N^*$。求极限


$$
\lim_{x\to0}\frac{(1+mx)^n-(1+nx)^m}{x^2}.
$$



## 117　例5

[第 119 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-119)

求极限


$$
\lim_{x\to0}\frac{\sqrt[4]{1+x}-1}{x}.
$$



## 118　思考

[第 119 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-119)

求极限


$$
\lim_{x\to0}\frac{\sqrt[4]{1+x}-\sqrt[3]{1+x}}{x}.
$$



## 119　例6

[第 120 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-120)

设 $x_0>0$。证明


$$
\lim_{x\to x_0}\arctan x=\arctan x_0.
$$



## 120　海涅定理（归结原则）

[第 121 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-121)、[第 122 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-122)

证明 $\lim_{x\to x_0}f(x)=A$，当且仅当任意定义域内的数列 $x_n\to x_0$、$x_n\ne x_0$ 都满足 $f(x_n)\to A$。

<details>
<summary>展开证明</summary>

必要性：给定 $\varepsilon>0$，由函数极限定义取 $\delta>0$，使 $0<|x-x_0|<\delta$ 时 $|f(x)-A|<\varepsilon$。充分大的 $n$ 满足此前提，所以 $f(x_n)\to A$。
充分性：若函数极限不是 $A$，存在 $\varepsilon_0>0$，使每个去心邻域内都有 $|f(x)-A|\ge\varepsilon_0$ 的点。依次取邻域半径 $1/n$，得到


$$
0<|x_n-x_0|<1/n,\qquad|f(x_n)-A|\ge\varepsilon_0.
$$


这与条件 $f(x_n)\to A$ 矛盾。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

## 121　例1：海涅定理

[第 122 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-122)

利用数列与函数极限的关系，证明


$$
\lim_{x\to0}\cos\frac1x
$$


不存在。

## 122　例2：Riemann 函数

[第 123 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-123)、[第 124 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-124)

定义 Riemann 函数


$$
R(x)=\begin{cases}\dfrac1q,&x=\dfrac pq,\ p\in\mathbb Z,\ q\in\mathbb N^*,\ \gcd(p,q)=1,\\0,&x\notin\mathbb Q.\end{cases}
$$


证明：对任意 $x_0\in\mathbb R$，$\displaystyle\lim_{x\to x_0}R(x)=0$。

## 123　复合函数的极限

[第 125 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-125)、[第 126 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-126)

设 $g(x)\to u_0$、$f(u)\to A$。若极限点的某个去心邻域内恒有 $g(x)\ne u_0$，证明 $f(g(x))\to A$。说明当 $f$ 在 $u_0$ 连续时可去掉不等条件。

<details>
<summary>展开证明</summary>

给定 $\varepsilon>0$，取 $\eta>0$ 使 $0<|u-u_0|<\eta$ 时 $|f(u)-A|<\varepsilon$。再由 $g(x)\to u_0$ 取 $\delta>0$，使 $0<|x-x_0|<\delta$ 时 $|g(x)-u_0|<\eta$。与不等条件的邻域取交集后，便有


$$
0<|g(x)-u_0|<\eta,\qquad |f(g(x))-A|<\varepsilon.
$$


若 $f$ 在 $u_0$ 连续，则 $|u-u_0|<\eta$ 已能保证 $|f(u)-f(u_0)|<\varepsilon$，允许 $u=u_0$，所以不等条件可去掉。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

## 124　例1：指数函数

[第 126 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-126)

设 $a>0$、$a\ne1$。求


$$
\lim_{x\to x_0}a^x.
$$



## 125　幂指函数的极限法则

[第 127 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-127)

设 $f(x)\to A>0$、$g(x)\to B\in\mathbb R$。证明


$$
\lim_{x\to x_0}f(x)^{g(x)}=A^B.
$$



<details>
<summary>展开证明</summary>

由 $A>0$ 与保号性，$f(x)$ 在充分小的去心邻域内为正，可写成


$$
f(x)^{g(x)}=\exp\bigl(g(x)\ln f(x)\bigr).
$$


利用对数函数连续性、乘积极限法则和指数函数连续性，得到


$$
\ln f(x)\to\ln A,\quad g(x)\ln f(x)\to B\ln A,\quad f(x)^{g(x)}\to e^{B\ln A}=A^B.
$$


这里底数的极限必须严格为正、指数的极限必须有限；不定式须另外分析。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

## 154　单调函数的单侧极限

[第 149 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-149)

证明单调函数在区间内每点都有单侧极限；若在有限端点附近有相应的界，则端点单侧极限有限。

<details>
<summary>展开证明</summary>

以递增函数在 $x_0$ 的左极限为例，令


$$
A=\sup\{f(x):a<x<x_0\}.
$$


该集合被 $f(x_0)$ 控制。给定 $\varepsilon>0$，由确界定义可取 $x_1<x_0$，使 $f(x_1)>A-\varepsilon$。当 $x_1<x<x_0$ 时，$A-\varepsilon<f(x_1)\le f(x)\le A$，故左极限为 $A$。右极限用右侧值集的下确界证明。递减情形考虑 $-f$。端点处同理，若缺少相应的界，对应极限可为无穷大。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

## 155　函数极限的 Cauchy 准则

[第 149 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-149)、[第 150 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-150)、[第 151 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-151)

证明有限极限 $\lim_{x\to x_0}f(x)$ 存在，当且仅当


$$
\forall\varepsilon>0,\ \exists\delta>0,\quad 0<|x-x_0|,|y-x_0|<\delta\ \Longrightarrow\ |f(x)-f(y)|<\varepsilon.
$$



<details>
<summary>展开证明</summary>

必要性由 $|f(x)-f(y)|\le|f(x)-A|+|f(y)-A|$ 得到，将两项分别控制在 $\varepsilon/2$ 内。
充分性：任取 $x_n\to x_0$、$x_n\ne x_0$。由条件，充分大的 $n,m$ 有 $|f(x_n)-f(x_m)|<\varepsilon$。所以 $\{f(x_n)\}$ 为 Cauchy 列，必收敛。
若另一数列 $y_n\to x_0$ 给出不同的像列极限，交错组成 $z_{2n}=x_n$、$z_{2n-1}=y_n$。上述论证保证 $f(z_n)$ 收敛，因此它的两个子列极限必须相同，矛盾。故所有趋近数列给出同一极限，由海涅定理得函数极限存在。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

[返回题库目录](README.md)
