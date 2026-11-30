# 带 Lagrange 余项的 Taylor 公式

[返回题库目录](README.md)

## 320　定理：带 Lagrange 余项的 Taylor 公式

[第 273 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-273)、[第 274 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-274)

设 $f$ 在 $(a,b)$ 内有 $n+1$ 阶导数。对其中两个不同的点 $x_0,x$，证明存在介于两点之间的 $\xi$ 使 $\displaystyle f(x)=\sum_{k=0}^n\frac{f^{(k)}(x_0)}{k!}(x-x_0)^k+\frac{f^{(n+1)}(\xi)}{(n+1)!}(x-x_0)^{n+1}$。

<details>
<summary>展开证明</summary>

令 $F(t)=f(t)-\sum_{k=0}^n f^{(k)}(x_0)(t-x_0)^k/k!$，$G(t)=(t-x_0)^{n+1}$。两者从零阶到第 $n$ 阶导数在 $x_0$ 均为零。对 $F,G$ 在 $x_0,x$ 之间使用 Cauchy 中值定理，得 $F(x)/G(x)=F^\prime(\xi_1)/G^\prime(\xi_1)$。再将右端写成与 $x_0$ 处导数之差的比，在 $x_0,\xi_1$ 之间重复此步。共用 $n+1$ 次后得 $\displaystyle\frac{F(x)}{G(x)}=\frac{F^{(n+1)}(\xi)}{G^{(n+1)}(\xi)}=\frac{f^{(n+1)}(\xi)}{(n+1)!}$。两边乘以 $G(x)$ 即得。

</details>

## 321　例1：证明 e 是无理数

[第 275 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-275)、[第 276 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-276)

用带 Lagrange 余项的 Taylor 公式证明 $e$ 是无理数。

<details>
<summary>展开证明</summary>

在零点展开指数函数并取 $x=1$，有 $e=\sum_{k=0}^n 1/k!+e^\xi/(n+1)!$，其中 $0<\xi<1$。若 $e=p/q$，取整数 $n\ge\max(q,3)$，则 $n!e$ 与 $\sum_{k=0}^n n!/k!$ 都是整数。其差 $e^\xi/(n+1)$ 也应是整数，但 $0<e^\xi/(n+1)<3/(n+1)<1$，矛盾。

</details>

## 322　例2

[第 276 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-276)、[第 277 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-277)

设 $f\in C^3[0,1]$，$f(0)=1$，$f(1)=2$，$f^\prime(1/2)=0$。证明存在 $\xi\in(0,1)$ 使 $|f^{(3)}(\xi)|\ge24$。

## 323　例3

[第 277 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-277)

设 $f$ 在 $[a,b]$ 上二阶可导（端点取单侧导数），$f^\prime_+(a)=f^\prime_-(b)=0$。证明存在 $\xi\in(a,b)$ 使 $\displaystyle |f^{\prime\prime}(\xi)|\ge\frac{4|f(b)-f(a)|}{(b-a)^2}$。

## 324　例4

[第 277 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-277)、[第 278 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-278)

设 $f\in C^3[-1,1]$，$f(-1)=0$，$f(1)=1$，$f^\prime(0)=0$。证明存在 $\xi\in(-1,1)$ 使 $f^{(3)}(\xi)=3$。

## 325　例5

[第 278 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-278)

设 $f$ 在 $[0,1]$ 上二阶可导，$f(0)=f(1)$ 且 $|f^{\prime\prime}(x)|\le2$。证明 $\forall x\in[0,1]$，$|f^\prime(x)|\le1$。

## 326　例1

[第 279 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-279)

设 $f\in C^2[0,2]$，且 $|f(x)|\le1$、$|f^{\prime\prime}(x)|\le1$。证明对每个 $x\in[0,2]$ 都有 $|f^\prime(x)|\le2$。

## 327　补充1：对称展开

[第 280 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-280)、[第 281 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-281)

设 $f$ 二阶可导，$|f(x)|\le M_1$，$|f^{\prime\prime}(x)|\le M_2$。证明 $|f^\prime(x)|\le\sqrt{2M_1M_2}$。

原页未写定义域。按原证明，取函数定义在实数轴上，以保证两侧对称点都在定义域内。

## 328　例3

[第 282 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-282)

设 $f$ 在 $\mathbb R$ 上三阶可导，$|f^{(3)}(x)|\le M$。记 $f(a+h)=f(a)+hf^\prime(a+h/2)+E(h)$。估计误差，证明 $|E(h)|\le M|h|^3/24$。

原页右端写作 Mh³/24，对正步长成立；此处用绝对值兼容负步长。

## 329　例4

[第 282 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-282)、[第 283 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-283)

设 $f$ 在 $(a,b)$ 内二阶可导，$x_0\in(a,b)$，$f^{\prime\prime}(x_0)\ne0$，$\theta=\theta(h)\in(0,1)$ 满足 $f(x_0+h)-f(x_0)=hf^\prime(x_0+\theta h)$。证明 $\lim_{h\to0}\theta(h)=1/2$。

## 330　例5

[第 284 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-284)

设 $f$ 在 $(-1,1)$ 可导，$f^\prime(0)=0$，$f^{\prime\prime}(0)$ 存在。证明 $\displaystyle\lim_{x\to0}\frac{f(x)-f(\ln(1+x))}{x^3}=\frac12 f^{\prime\prime}(0)$。

## 331　例6

[第 284 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-284)、[第 285 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-285)

设 $f$ 在 $[a,b]$ 上二阶可导，$f(a)=f(b)$，$f^\prime_+(a)>0$。证明存在 $\xi\in(a,b)$ 使 $f^{\prime\prime}(\xi)<0$。

## 332　例：乘积的 Lagrange 余项

[第 285 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-285)

写出 $xe^x$ 带 Lagrange 余项的三阶 Maclaurin 公式。

## 333　展开公式汇总

[第 286 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-286)

分别写出 $\sin x$、$\cos x$、$e^x$、$(1+x)^\alpha$ 在零点带 Lagrange 余项的 Maclaurin 公式。正弦保留到 $x^{2n-1}$，余项取 $2n+1$ 阶；余弦保留到 $x^{2n}$，余项取 $2n+2$ 阶。对幂函数取 $x>-1$。

## 334　性质：奇偶性与 Maclaurin 多项式

[第 286 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-286)

证明光滑奇函数在零点的 Taylor 多项式没有偶次项，并说明光滑偶函数的对应结论。

<details>
<summary>展开证明</summary>

奇函数满足 $f(-x)=-f(x)$。逐次求导，奇数阶导函数为偶函数，偶数阶导函数为奇函数。因此 $f^{(2k)}(0)=0$，所有偶次项系数为零。同理，偶函数的奇数阶导函数为奇函数，在零点取值为零，故其 Maclaurin 多项式没有奇次项。

</details>

## 335　例：估算 e 的误差

[第 287 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-287)、[第 288 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-288)

用 $e\approx\sum_{k=0}^n1/k!$ 计算 $e$。要求误差小于 $10^{-5}$，用 Lagrange 余项估计应取多大的 $n$？

## 336　例：Taylor 多项式恒为零的光滑函数

[第 288 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-288)

设 $f(0)=0$，当 $x\ne0$ 时 $f(x)=e^{-1/x^2}$。已知 $f\in C^\infty(\mathbb R)$ 且 $f^{(n)}(0)=0$（$n\ge1$）。写出在零点的 Taylor 多项式及余项，并与 $f(x)$ 比较。

## 337　第19题：线性插值与积分误差

[第 289 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-289)

设 $f$ 在 $[0,1]$ 上二阶可导，$f^\prime(0)=f^\prime(1)$ 且 $|f^{\prime\prime}(x)|\le1$。证明（1）$\displaystyle |f(x)-(1-x)f(0)-xf(1)|\le\frac{x(1-x)}2$（$0\le x\le1$）；（2）$\displaystyle\left|\int_0^1 f(x)\,dx-\frac{f(0)+f(1)}2\right|\le\frac1{12}$。

原页截图有两问，手写解答写到第（1）问。

[返回题库目录](README.md)
