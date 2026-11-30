# 导数应用与中值定理

[返回题库目录](README.md)

## 239　Fermat 定理

[第 218 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-218)、[第 219 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-219)

设 $f$ 在内点 $x_0$ 可导，且 $x_0$ 是局部极值点。证明 $f'(x_0)=0$。

<details>
<summary>展开证明</summary>

不妨设 $x_0$ 为局部极小值点。在某邻域内，$f(x)-f(x_0)\ge0$。故右侧差商非负，左侧差商非正。由可导性，两个单侧差商的极限等于同一个 $f'(x_0)$，从而 $f'(x_0)\ge0$ 且 $f'(x_0)\le0$，即为零。极大值情形可对 $-f$ 应用同一论证。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

## 240　Darboux 定理及导数介值性质

[第 219 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-219)、[第 220 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-220)

设 $f$ 在 $[a,b]$ 连续、在 $(a,b)$ 可导，并有有限的端点单侧导数。证明：若 $f'_+(a)f'_-(b)<0$，则存在 $\xi\in(a,b)$ 使 $f'(\xi)=0$。进而证明导数能取遍两端导数之间的所有值。

<details>
<summary>展开证明</summary>

先设 $f'_+(a)>0>f'_-(b)$。由导数的定义，存在 $x_1>a$ 使 $f(x_1)>f(a)$，又存在 $x_2<b$ 使 $f(x_2)>f(b)$。连续函数在闭区间取得最大值，而最大值不能在任一端点取得，因此在某个内点 $\xi$ 取得。由 Fermat 定理，$f'(\xi)=0$。另一种异号次序对 $-f$ 处理。
若 $\mu$ 严格位于两端导数之间，令 $F(x)=f(x)-\mu x$，则两端单侧导数 $f'_+(a)-\mu$、$f'_-(b)-\mu$ 异号。由刚证结论，某内点有 $F'(\xi)=0$，即 $f'(\xi)=\mu$。这不要求导函数连续。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

## 241　Rolle 中值定理

[第 220 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-220)、[第 221 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-221)

设 $f\in C[a,b]\cap D(a,b)$，且 $f(a)=f(b)$。证明存在 $\xi\in(a,b)$，使 $f'(\xi)=0$。

<details>
<summary>展开证明</summary>

由最值定理，$f$ 在闭区间取得最大值 $M$、最小值 $m$。若 $M=m$，则为常函数，任何内点导数都为零。若 $M>m$，由于两端函数值相等，最大值或最小值至少有一个在内点取得。该内点是局部极值点，且 $f$ 可导，由 Fermat 定理其导数为零。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

## 242　例1：方程实根

[第 222 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-222)

证明方程 $x^5+x-1=0$ 有且仅有一个实根。

## 243　例2：两次 Rolle 定理

[第 222 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-222)

设 $f$ 在 $[a,b]$ 上二阶可导，$a<c<b$，且 $f(a)=f(c)=f(b)$。证明存在 $\xi\in(a,b)$，使 $f''(\xi)=0$。

## 244　例3：多项式的根

[第 223 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-223)

设实数 $a_1,\ldots,a_n$ 满足


$$
a_1+\frac{a_2}{2}+\cdots+\frac{a_n}{n}=0.
$$


证明多项式方程 $a_1+a_2x+\cdots+a_nx^{n-1}=0$ 在 $(0,1)$ 内至少有一个实根。

## 245　例4：构造辅助函数

[第 223 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-223)

设 $f\in C[a,b]\cap D(a,b)$，$f(a)=f(b)=0$。证明存在 $\xi\in(a,b)$，使


$$
f'(\xi)+f(\xi)=0.
$$



## 246　例5：含任意参数

[第 224 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-224)

设 $f\in C[a,b]\cap D(a,b)$，$f(a)=f(b)=0$。证明对任意 $\alpha\in\mathbb R$，都存在 $\xi\in(a,b)$，使 $f'(\xi)=\alpha f(\xi)$。

## 247　例6：二阶导数

[第 225 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-225)

设 $f$ 在 $[0,1]$ 上二阶可导，$f(0)=f(1)=0$。证明存在 $\xi\in(0,1)$，使


$$
f''(\xi)=\frac{2f'(\xi)}{1-\xi}.
$$



## 248　例7：乘以指数辅助因子

[第 225 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-225)、[第 226 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-226)

设 $f,g\in C[a,b]\cap D(a,b)$，$f(a)=f(b)=0$。证明存在 $\xi\in(a,b)$，使


$$
f'(\xi)+g'(\xi)f(\xi)=0.
$$



## 249　例8：幂函数辅助因子

[第 226 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-226)

设 $f\in C[a,b]\cap D(a,b)$，$\alpha>0$，$f(a)=0$。证明存在 $\xi\in(a,b)$，使


$$
f(\xi)=\frac{b-\xi}{\alpha}f'(\xi).
$$



## 250　例9：行列式形式

[第 227 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-227)

设 $f,g,h\in C[a,b]\cap D(a,b)$。证明存在 $\xi\in(a,b)$，使


$$
\begin{vmatrix}f(a)&g(a)&h(a)\\f(b)&g(b)&h(b)\\f'(\xi)&g'(\xi)&h'(\xi)\end{vmatrix}=0.
$$



## 251　例10：二阶导数综合

[第 227 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-227)、[第 228 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-228)、[第 229 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-229)

设 $f$ 在 $[a,b]$ 上二阶可导，满足 $f(a)=f(b)=0$、$f'(a)f'(b)>0$。
（1）证明存在 $c\in(a,b)$，使 $f(c)=0$。
（2）证明存在 $\xi\in(a,b)$，使 $f''(\xi)+f(\xi)=0$。
（3）证明存在 $\eta\in(a,b)$，使 $f''(\eta)=f(\eta)$。

## 252　广义 Rolle 定理

[第 229 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-229)、[第 230 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-230)

设 $f\in D(a,b)$，且两端单侧极限存在并相等：


$$
\lim_{x\to a^+}f(x)=\lim_{x\to b^-}f(x)=A\in\mathbb R.
$$


证明存在 $\xi\in(a,b)$ 使 $f'(\xi)=0$。

<details>
<summary>展开证明</summary>

方法一：定义 $F=f$ 于 $(a,b)$，并令 $F(a)=F(b)=A$。端点极限条件保证 $F\in C[a,b]$，而它在内点可导。由 Rolle 定理，有 $F'(\xi)=f'(\xi)=0$。
方法二：若 $f\equiv A$，结论显然。否则不妨存在 $x_0\in(a,b)$ 使 $f(x_0)>A$。取 $\mu=(A+f(x_0))/2$。由两端极限，能选 $x_1<x_0<x_2$，使 $f(x_1),f(x_2)<\mu$。在 $[x_1,x_0]$、$[x_0,x_2]$ 各用介值定理，得到 $\xi_1<\xi_2$ 且 $f(\xi_1)=f(\xi_2)=\mu$。再在 $[\xi_1,\xi_2]$ 上使用 Rolle 定理。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

[返回题库目录](README.md)
