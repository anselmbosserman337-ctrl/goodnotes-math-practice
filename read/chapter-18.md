# 微分与求导运算

[返回题库目录](README.md)

## 210　一元函数可微与可导等价

[第 193 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-193)、[第 194 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-194)

证明 $f$ 在 $x_0$ 可微，当且仅当可导，并且 $df(x_0)=f'(x_0)\,dx$。

<details>
<summary>展开证明</summary>

若可微，则存在常数 $A$ 使


$$
f(x_0+h)-f(x_0)=Ah+o(h).
$$


除以 $h\ne0$ 并取极限，得 $f'(x_0)=A$。反之，若可导，令


$$
r(h)=f(x_0+h)-f(x_0)-f'(x_0)h.
$$


则 $r(h)/h\to0$，故 $r(h)=o(h)$，从而函数增量具有所需的线性主部 $f'(x_0)h$，微分即 $f'(x_0)dx$。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

## 211　例：近似计算

[第 194 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-194)

用微分作近似计算：$\sqrt{9.01}$，结果保留三位小数。

## 212　导数的四则运算法则

[第 195 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-195)、[第 196 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-196)

设 $f,g$ 在 $x_0$ 可导。证明常数倍、和、乘积及商的求导法则（商要求 $g(x_0)\ne0$）。

<details>
<summary>展开证明</summary>

常数倍与和可将差商拆开，直接使用极限的线性法则。
乘积的增量恒等式为


$$
f(x)g(x)-f(x_0)g(x_0)=g(x)[f(x)-f(x_0)]+f(x_0)[g(x)-g(x_0)].
$$


除以 $x-x_0$，利用可导推出连续，得到


$$
(fg)'(x_0)=f'(x_0)g(x_0)+f(x_0)g'(x_0).
$$


倒数的差商满足


$$
\frac{1/g(x)-1/g(x_0)}{x-x_0}=-\frac{g(x)-g(x_0)}{(x-x_0)g(x)g(x_0)}\to-\frac{g'(x_0)}{g(x_0)^2}.
$$


再对 $f\cdot(1/g)$ 用乘积法则，得


$$
\left(\frac fg\right)'(x_0)=\frac{f'(x_0)g(x_0)-f(x_0)g'(x_0)}{g(x_0)^2}.
$$



</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

## 213　例1—例2：三角函数求导

[第 196 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-196)、[第 197 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-197)

求下列函数的导数：


$$
\tan x,\qquad\cot x,\qquad\sec x,\qquad\csc x.
$$



## 214　例3

[第 197 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-197)

设 $n\in\mathbb N^*$，


$$
f(x)=x(x+1)(x+2)\cdots(x+n).
$$


求 $f'(0)$。

## 215　例4：行列式求导

[第 197 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-197)、[第 198 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-198)

设 $a_{ij}(x)$ 均可导，令


$$
f(x)=\det\bigl(a_{ij}(x)\bigr)_{n\times n}.
$$


证明 $f'(x)$ 等于 $n$ 个行列式之和：第 $k$ 个行列式仅将第 $k$ 行各元素求导，其余各行保持原值。

<details>
<summary>展开证明</summary>

按排列展开行列式：


$$
f(x)=\sum_{\sigma\in S_n}\operatorname{sgn}(\sigma)\prod_{i=1}^n a_{i,\sigma(i)}(x).
$$


有限和逐项求导，再对每个乘积用乘积求导法则：


$$
f'(x)=\sum_{k=1}^n\sum_{\sigma\in S_n}\operatorname{sgn}(\sigma)\,a'_{k,\sigma(k)}(x)\prod_{i\ne k}a_{i,\sigma(i)}(x).
$$


固定 $k$ 后，内层求和正是“仅第 $k$ 行元素求导”的行列式展开式。将 $k=1,\ldots,n$ 的行列式相加，即为所求。

</details>

证明按原笔记思路整理并补齐步骤；可展开原页核对。

## 216　例5

[第 198 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-198)、[第 199 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-199)

设


$$
f(x)=\begin{vmatrix}\sin x&\cos x&\tan x\\\cot x&\sec x&\csc x\\e^x&\ln x&x^\alpha\end{vmatrix}.
$$


求 $f'(x)$（在各函数均有定义处）。

## 217　例2：行列式常数

[第 199 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-199)

设


$$
f(x)=\begin{vmatrix}2x^2+2x+1&\frac92x^2+3x+1&8x^2+4x+1\\4x+2&9x+3&16x+4\\4&9&16\end{vmatrix}.
$$


证明 $f(x)\equiv2$。

[返回题库目录](README.md)
