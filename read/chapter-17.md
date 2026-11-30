# 导数的定义与单侧导数

[返回题库目录](README.md)

## 200　Note：对称差商

[第 184 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-184)、[第 187 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-187)、[第 188 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-188)

若


$$
\lim_{h\to0}\frac{f(x_0+h)-f(x_0-h)}h
$$


存在，能否推出 $f$ 在 $x_0$ 处可导？如果再加上 $f$ 在 $x_0$ 处连续，结论是否改变？请说明理由或举反例。

## 201　基本初等函数的导数

[第 184 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-184)、[第 185 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-185)、[第 186 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-186)

用导数的定义求下列函数的导数：
（1）$f(x)=c$；
（2）$f(x)=a^x$，$a>0,\ a\ne1$；
（3）$f(x)=\log_a x$，$a>0,\ a\ne1,\ x>0$；
（4）$f(x)=\sin x$；
（5）$f(x)=x^\alpha$，$x>0$。

## 202　可导必连续

[第 186 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-186)、[第 187 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-187)

证明：若 $f$ 在 $x_0$ 可导，则在 $x_0$ 连续。

<details>
<summary>展开证明</summary>

当 $x\ne x_0$ 时，


$$
f(x)-f(x_0)=\frac{f(x)-f(x_0)}{x-x_0}(x-x_0).
$$


令 $x\to x_0$，右侧两因子分别趋于 $f'(x_0)$ 与 $0$，故 $f(x)\to f(x_0)$，即连续。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

## 203　例1：可导与邻近点连续性

[第 187 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-187)

设 $D$ 为 Dirichlet 函数，令 $f(x)=x^2D(x)$。讨论 $f$ 在 $x=0$ 处的可导性及其在 $x\ne0$ 处的连续性。

## 204　左右导数判别可导

[第 188 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-188)

证明 $f$ 在 $x_0$ 可导，当且仅当左右导数均存在且相等。

<details>
<summary>展开证明</summary>

导数就是差商 $\phi(h)=[f(x_0+h)-f(x_0)]/h$ 在 $h\to0$ 时的极限。双侧极限存在当且仅当左右极限存在且相等，而这两个单侧极限正是左右导数。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

## 205　例1：左右导数

[第 188 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-188)、[第 189 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-189)

设


$$
f(x)=\begin{cases}\sqrt x,&x\in[0,1],\\x,&x\in(1,+\infty).\end{cases}
$$


讨论 $f$ 在 $x=1$ 处的可导性。

## 206　例2

[第 189 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-189)

设


$$
f(x)=\begin{cases}x^2\sin\dfrac1x,&x>0,\\0,&x\le0.\end{cases}
$$


讨论 $f$ 在 $x=0$ 处的可导性。

## 207　例3：等价条件选择

[第 189 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-189)、[第 190 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-190)

下列四个命题中，与“$f$ 在 $x=x_0$ 处可导”等价的是哪些？
A. $\displaystyle\lim_{h\to0}\frac{f(x_0+2h)-f(x_0)}h$ 存在。
B. $\displaystyle\lim_{n\to\infty}n\left[f(x_0+\frac1n)-f(x_0)\right]$ 存在。
C. $\displaystyle\lim_{h\to0}\frac{f(x_0+h^2)-f(x_0)}{h^2}$ 存在。
D. $\displaystyle\lim_{h\to0}\frac1h\left[f(x_0+e^h-1)-f(x_0)\right]$ 存在。

11 月 24 日更新的第 189 页已写明 D 项为减号，与第 190 页推导一致。

## 208　例1：切线与法线

[第 190 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-190)

求曲线 $y=\ln x$ 在点 $(1,0)$ 处的切线方程与法线方程。

## 209　例2：参数

[第 190 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-190)、[第 191 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-191)

设


$$
f(x)=\begin{cases}x^2,&x\ge0,\\ax+b,&x<0.\end{cases}
$$


若 $f$ 在 $x=0$ 处可导，求 $a,b$。

[返回题库目录](README.md)
