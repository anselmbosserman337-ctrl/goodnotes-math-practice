# 连续函数的性质

[返回题库目录](README.md)

## 165　连续函数的运算、保号与复合

[第 158 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-158)

证明连续函数的常数倍、和、乘积及分母非零的商均连续；若 $f(x_0)>0$，则在某邻域内保持正号；连续函数的复合在相应点连续。

<details>
<summary>展开证明</summary>

若 $f,g$ 在 $x_0$ 连续，则它们的极限分别等于 $f(x_0),g(x_0)$。将函数极限四则法则用于这些极限，就得到相应运算的极限等于运算后在 $x_0$ 的函数值，因此连续。
若 $f(x_0)>0$，由连续性取 $\varepsilon=f(x_0)/2$，则某邻域内 $f(x)>f(x_0)/2>0$。
若 $g(x)\to g(x_0)=u_0$，且 $f$ 在 $u_0$ 连续，复合极限定理的连续版本给出


$$
\lim_{x\to x_0}f(g(x))=f(g(x_0)),
$$


即复合函数连续。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

## 166　零点存在定理

[第 159 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-159)、[第 160 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-160)

设 $f\in C[a,b]$，$f(a)f(b)<0$。证明存在 $\xi\in(a,b)$，使 $f(\xi)=0$。

<details>
<summary>展开证明</summary>

不妨设 $f(a)<0<f(b)$。不断二分区间：若中点函数值为零，已得结论；否则保留两端异号的闭半区间。若始终未找到零点，就得到嵌套区间 $[a_n,b_n]$，其两端值异号且长度趋零。
由闭区间套定理，有公共点 $\xi$，且 $a_n,b_n\to\xi$。连续性及保序性给出


$$
f(\xi)=\lim f(a_n)\le0,\qquad f(\xi)=\lim f(b_n)\ge0,
$$


所以 $f(\xi)=0$。原端点函数值不为零，故 $\xi\in(a,b)$。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

## 167　例1

[第 160 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-160)

证明方程 $2^x+x=0$ 在 $(-1,0)$ 内有且仅有一个实根。

## 168　例2：不动点定理

[第 160 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-160)、[第 161 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-161)

设 $f:[a,b]\to[a,b]$ 连续。证明存在 $\xi\in[a,b]$，使得 $f(\xi)=\xi$。

<details>
<summary>展开证明</summary>

令 $F(x)=f(x)-x$。由连续性，$F\in C[a,b]$。因 $f([a,b])\subseteq[a,b]$，有


$$
F(a)=f(a)-a\ge0,\qquad F(b)=f(b)-b\le0.
$$


若任一端点值为零，该端点就是不动点；否则两端严格异号，由零点存在定理得到内点 $\xi$ 使 $F(\xi)=0$，即 $f(\xi)=\xi$。

</details>

证明按原笔记思路整理并补齐步骤；可展开原页核对。

## 169　例3：赤道温度

[第 161 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-161)

从数学角度证明：地球赤道上一定存在两点，它们是地球某条直径的两个端点，且两点的温度相同。将同一时刻赤道上的温度视为位置的连续函数。

## 170　例4

[第 162 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-162)

证明：任何实系数奇数次多项式都至少有一个实零点。

## 171　介值定理

[第 162 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-162)

设 $f\in C[a,b]$，$\mu$ 位于 $f(a)$、$f(b)$ 之间。证明存在 $\xi\in[a,b]$，使 $f(\xi)=\mu$。

<details>
<summary>展开证明</summary>

若 $\mu$ 等于端点值，取该端点即可。否则令 $F(x)=f(x)-\mu$，则 $F$ 连续且 $F(a)F(b)<0$。由零点存在定理得到 $F(\xi)=0$，即 $f(\xi)=\mu$。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

## 172　例1：面积平分

[第 163 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-163)

证明：平面上沿任一给定方向的平行直线中，总存在一条直线，将一个给定三角形分为面积相等的两个部分。

## 173　Lipschitz 条件推出连续性

[第 163 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-163)

设存在 $L>0$，使区间 $I$ 内所有 $x,y$ 满足 $|f(x)-f(y)|\le L|x-y|$。证明 $f$ 连续。

<details>
<summary>展开证明</summary>

任取 $x_0\in I$、$\varepsilon>0$，令 $\delta=\varepsilon/L$。当 $x\in I$、$|x-x_0|<\delta$ 时，$|f(x)-f(x_0)|\le L|x-x_0|<\varepsilon$。所以在每点连续，端点按单侧邻域理解。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

## 174　例2：反函数与单调性

[第 164 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-164)

设 $f\in C[a,b]$。证明：$f$ 在 $[a,b]$ 上存在反函数，当且仅当 $f$ 在 $[a,b]$ 上严格单调。

<details>
<summary>展开证明</summary>

若 $f$ 严格单调，则不同点的像不同，所以在其值域上存在反函数。
反之，若连续且有反函数，则 $f$ 单射。若它不严格单调，就能选 $x_1<x_2<x_3$，使 $f(x_2)$ 严格高于或严格低于两端值。选择介于中间值与两端值之间的同一数 $y$，分别在 $[x_1,x_2]$、$[x_2,x_3]$ 上应用介值定理，得到两个不同的点都映为 $y$，与单射矛盾。因此必须严格单调。

</details>

证明按原笔记思路整理并补齐步骤；可展开原页核对。

## 175　例3：复合方程

[第 164 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-164)、[第 165 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-165)

是否存在连续函数 $f:\mathbb R\to\mathbb R$，使得对任意 $x\in\mathbb R$，


$$
f(f(x))=e^{-x}?
$$


请证明你的结论。

## 176　连续函数的区间像仍是区间

[第 165 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-165)

设 $f$ 在区间 $I$ 上连续。证明 $f(I)$ 是区间。

<details>
<summary>展开证明</summary>

任取 $y_1<y_2$ 属于 $f(I)$，找到 $x_1,x_2\in I$ 使 $f(x_i)=y_i$。由介值定理，$y_1,y_2$ 之间的每个数都是 $x_1,x_2$ 之间某点的函数值，因此 $[y_1,y_2]\subseteq f(I)$。这正说明像集是区间。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

## 177　单调函数连续性的区间判别

[第 166 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-166)

设 $f$ 在区间 $I$ 上单调。证明 $f$ 连续，当且仅当值域 $f(I)$ 是区间。

<details>
<summary>展开证明</summary>

必要性来自连续函数的区间像定理。充分性以递增函数为例。若某内点 $x_0$ 不连续，由单侧极限存在，有


$$
L=f(x_0-)\le f(x_0)\le R=f(x_0+),
$$


且至少一处严格不等。若 $f(x_0)<R$，取 $f(x_0)<y<R$，则左侧点函数值不超过 $f(x_0)$，右侧点函数值不小于 $R$，故 $y$ 不在值域；但值域却在 $y$ 两侧都有元素，与它是区间矛盾。若 $L<f(x_0)$，同理在两者之间选值得到矛盾。端点按单侧情形处理，递减函数考虑 $-f$。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

## 178　反函数连续性定理

[第 167 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-167)

设 $f$ 在区间 $I$ 上连续且严格单调。证明 $J=f(I)$ 为区间，反函数 $f^{-1}$ 在 $J$ 上连续且严格单调。

<details>
<summary>展开证明</summary>

由连续函数的区间像定理，$J$ 是区间。严格单调使 $f$ 一一对应于其值域，故反函数存在，且保持相应的严格单调性。反函数的像集恰为原区间 $I$，再由“单调函数的值域为区间则连续”的判别定理，得 $f^{-1}$ 在 $J$ 上连续。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

## 179　闭区间连续函数的有界性与最值定理

[第 167 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-167)、[第 168 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-168)、[第 169 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-169)

设 $f\in C[a,b]$。证明 $f$ 有界，并且能在 $[a,b]$ 上取得最大值和最小值。

<details>
<summary>展开证明</summary>

有界性用反证。若无界，则每个正整数 $n$ 都能选 $x_n\in[a,b]$，使 $|f(x_n)|>n$。由 B–W 定理取子列 $x_{n_k}\to\xi\in[a,b]$。连续性给出 $f(x_{n_k})\to f(\xi)\in\mathbb R$，与 $|f(x_{n_k})|>n_k\to\infty$ 矛盾。
令 $M=\sup f([a,b])$。由上确界定义，选 $x_n\in[a,b]$ 使 $M-1/n<f(x_n)\le M$。取收敛子列 $x_{n_k}\to\eta\in[a,b]$，则


$$
f(\eta)=\lim_k f(x_{n_k})=M,
$$


故最大值取得。对 $-f$ 使用同一结论即可得最小值取得。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

## 180　例1：平均值

[第 169 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-169)

设 $f\in C[a,b]$，$x_1,x_2,\ldots,x_n\in[a,b]$。证明存在 $\xi\in[a,b]$，使得


$$
f(\xi)=\frac{f(x_1)+f(x_2)+\cdots+f(x_n)}n.
$$



## 181　例2

[第 169 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-169)、[第 170 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-170)

设 $f\in C[a,b]$，且对任意 $x\in[a,b]$，都存在 $y\in[a,b]$，使得


$$
|f(y)|\le\frac12|f(x)|.
$$


证明存在 $\xi\in[a,b]$，使得 $f(\xi)=0$。

## 182　作业

[第 170 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-170)

设 $f\in C[a,b]$。证明 $|f|\in C[a,b]$。

## 183　例3：全局最小值

[第 171 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-171)

设 $f\in C(\mathbb R)$，且


$$
\lim_{|x|\to+\infty}f(x)=+\infty.
$$


证明 $f$ 在 $\mathbb R$ 上存在最小值。

## 184　例4

[第 171 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-171)

设 $f\in C(\mathbb R)$，且对任意 $x\in\mathbb Q$，均有 $f(x)=0$。证明 $f(x)\equiv0$。

## 185　例5：可加函数

[第 172 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-172)

设 $f$ 在 $\mathbb R$ 上有定义，且对任意 $x,y\in\mathbb R$，


$$
f(x+y)=f(x)+f(y).
$$


若 $f$ 在 $x=0$ 处连续，证明 $f$ 在整个 $\mathbb R$ 上连续。

[返回题库目录](README.md)
