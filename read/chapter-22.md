# 中值定理及其应用

[返回题库目录](README.md)

## 253　Lagrange 中值定理

[第 231 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-231)

设 $f\in C[a,b]\cap D(a,b)$。证明存在 $\xi\in(a,b)$，使


$$
f'(\xi)=\frac{f(b)-f(a)}{b-a}.
$$



<details>
<summary>展开证明</summary>

从函数中减去连接两端点的弦所对应的一次函数，令


$$
F(x)=f(x)-f(a)-\frac{f(b)-f(a)}{b-a}(x-a).
$$


则 $F\in C[a,b]\cap D(a,b)$，且 $F(a)=F(b)=0$。由 Rolle 定理，存在 $\xi\in(a,b)$ 使 $F'(\xi)=0$。展开导数，即得所求。
等价地，$f(b)-f(a)=f'(\xi)(b-a)$。

</details>

## 254　零导数与常函数；导数符号与单调性

[第 231 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-231)

设 $f$ 在区间 $I$ 上可导。证明：
（1）若处处 $f'(x)=0$，则 $f$ 为常函数；
（2）若处处 $f'(x)>0$，则 $f$ 严格递增；若处处 $f'(x)<0$，则严格递减。

<details>
<summary>展开证明</summary>

任取 $x_1<x_2$ 属于 $I$。在 $[x_1,x_2]$ 上用 Lagrange 定理，有


$$
f(x_2)-f(x_1)=f'(\xi)(x_2-x_1),\qquad\xi\in(x_1,x_2).
$$


（1）右侧为零，故任意两点函数值相等。
（2）因 $x_2-x_1>0$，函数值差的符号由 $f'(\xi)$ 决定，分别得到严格递增、严格递减。

</details>

## 255　Note：一点导数为正与邻域单调性

[第 232 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-232)

设


$$
f(x)=\begin{cases}x^3\sin\dfrac1{x^2}+x,&x\ne0,\\0,&x=0.\end{cases}
$$


求 $f'(0)$，并说明：仅有 $f'(0)>0$，是否能推出 $f$ 在 $0$ 的某个邻域内单调递增？

## 256　参数方程的求导与反函数

[第 232 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-232)

设 $\varphi,\psi$ 在区间 $J$ 上可导，且 $\varphi'(t)\ne0$。证明参数方程


$$
x=\varphi(t),\qquad y=\psi(t)
$$


可通过 $\varphi$ 的反函数表示为 $y=y(x)$，并证明


$$
\frac{dy}{dx}=\frac{\psi'(t)}{\varphi'(t)}.
$$



<details>
<summary>展开证明</summary>

若 $t_1\ne t_2$，由 Lagrange 定理，存在两点之间的 $\eta$，使


$$
\varphi(t_2)-\varphi(t_1)=\varphi'(\eta)(t_2-t_1)\ne0.
$$


因此 $\varphi$ 单射；它连续，故在区间上严格单调，反函数 $t=t(x)$ 连续。固定 $x_0=\varphi(t_0)$，当 $x\to x_0$ 时 $t\to t_0$，且


$$
\frac{t(x)-t_0}{x-x_0}=\left(\frac{\varphi(t)-\varphi(t_0)}{t-t_0}\right)^{-1}\longrightarrow\frac1{\varphi'(t_0)}.
$$


再对 $y(x)=\psi(t(x))$ 用复合求导法则，即得结论。

</details>

## 257　例1：用中值定理证明不等式

[第 232 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-232)、[第 233 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-233)

证明：
（1）对所有实数 $x,y$，$|\sin x-\sin y|\le|x-y|$；
（2）对所有实数 $x,y$，$|\arctan x-\arctan y|\le|x-y|$；
（3）对 $n\in\mathbb N^*$，


$$
\frac1{n+1}<\ln\left(1+\frac1n\right)<\frac1n.
$$



## 258　导数有界推出一致连续

[第 233 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-233)

设 $f$ 在区间 $I$ 上可导，且存在 $L\ge0$，使 $|f'(x)|\le L$。证明 $f$ 为 Lipschitz 函数，从而在 $I$ 上一致连续。

<details>
<summary>展开证明</summary>

任取 $x,y\in I$，$x\ne y$。由 Lagrange 定理，存在两点之间的 $\xi$，使


$$
|f(x)-f(y)|=|f'(\xi)||x-y|\le L|x-y|.
$$


这就是 Lipschitz 条件。若 $L>0$，任给 $\varepsilon>0$，取统一的 $\delta=\varepsilon/L$；若 $L=0$，函数为常函数。故均一致连续。

</details>

## 259　例2：函数值与两点导数的乘积

[第 233 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-233)

设 $f\in C[0,1]\cap D(0,1)$，$f(0)=0$、$f(1)=1$。证明：
（1）存在 $c\in(0,1)$，使 $f(c)=1-c$；
（2）存在不同的 $\xi,\eta\in(0,1)$，使 $f'(\xi)f'(\eta)=1$。

## 260　例3：指数辅助函数

[第 234 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-234)

设 $f\in C[a,b]\cap D(a,b)$，且 $f(a)=f(b)=1$。证明存在 $\xi,\eta\in(a,b)$，使


$$
e^{\eta-\xi}\bigl(f(\eta)+f'(\eta)\bigr)=1.
$$



## 261　例4：导数与函数最大绝对值

[第 234 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-234)

设 $f\in C[0,1]\cap D(0,1)$，$f(0)=f(1)=0$。证明存在 $\xi\in(0,1)$，使


$$
|f'(\xi)|\ge2\max_{x\in[0,1]}|f(x)|.
$$



## 262　例5：用导数证明反三角恒等式

[第 235 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-235)

利用导数证明：对 $x\in[-1,1]$，


$$
\arcsin x+\arccos x=\frac\pi2.
$$



## 263　例6：由导数的极限判断原函数趋势

[第 235 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-235)

设 $f$ 在 $\mathbb R$ 上可导，且 $\lim_{x\to+\infty}f'(x)=A>0$。证明 $\lim_{x\to+\infty}f(x)=+\infty$。

## 268　Cauchy 中值定理

[第 239 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-239)

设 $f,g\in C[a,b]\cap D(a,b)$，且 $g'(x)\ne0$。证明 $g(b)\ne g(a)$，并存在 $\xi\in(a,b)$，使


$$
\frac{f(b)-f(a)}{g(b)-g(a)}=\frac{f'(\xi)}{g'(\xi)}.
$$



<details>
<summary>展开证明</summary>

若 $g(a)=g(b)$，由 Rolle 定理会有内点 $g'=0$，矛盾，故分母非零。令


$$
F(x)=f(x)-f(a)-\frac{f(b)-f(a)}{g(b)-g(a)}(g(x)-g(a)).
$$


则 $F\in C[a,b]\cap D(a,b)$，且两端值为零。由 Rolle 定理，有 $F'(\xi)=0$，即


$$
f'(\xi)-\frac{f(b)-f(a)}{g(b)-g(a)}g'(\xi)=0.
$$


除以非零的 $g'(\xi)$ 得所求。取 $g(x)=x$，便得到 Lagrange 定理。

</details>

## 269　例1：两种中值定理的配合

[第 239 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-239)、[第 240 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-240)

设 $f$ 在 $[a,b]$ 上可导，$0<a<b$。证明：
（1）存在 $\xi,\eta\in(a,b)$，使


$$
f'(\xi)=\frac{a+b}{2\eta}f'(\eta);
$$


（2）存在 $\xi_1,\xi_2,\eta\in(a,b)$，使


$$
f'(\xi_1)e^{\xi_2}=f'(\xi_2)e^\eta.
$$



[返回题库目录](README.md)
