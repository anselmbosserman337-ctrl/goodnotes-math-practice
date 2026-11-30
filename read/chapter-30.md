# 凸凹性与拐点

[返回题库目录](README.md)

## 350　下凸性的弦线判别

[第 297 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-297)、[第 298 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-298)

证明函数图像在任意两点之间不高于弦，等价于对 $t\in[0,1]$ 有 $f((1-t)x_1+tx_2)\le(1-t)f(x_1)+tf(x_2)$。

<details>
<summary>展开证明</summary>

取 $x_1<x_2$。弦在 $x$ 处的纵坐标为 $f(x_1)+(f(x_2)-f(x_1))(x-x_1)/(x_2-x_1)$。令 $t=(x-x_1)/(x_2-x_1)$，则 $x=(1-t)x_1+tx_2$，弦的纵坐标即 $(1-t)f(x_1)+tf(x_2)$。当 $x$ 遍历该区间时，$t$ 遍历 $[0,1]$，两种表述等价。

</details>

## 351　定理：有限个点的 Jensen 不等式

[第 298 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-298)、[第 299 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-299)

设 $f$ 是区间 $I$ 上的下凸函数，$x_i\in I$，$\lambda_i\ge0$ 且 $\sum_{i=1}^n\lambda_i=1$。证明 $f(\sum_{i=1}^n\lambda_i x_i)\le\sum_{i=1}^n\lambda_i f(x_i)$。

<details>
<summary>展开证明</summary>

两点情形就是下凸的定义。三点时，若 $\lambda_1=1$ 则取等号；否则令 $u=(\lambda_2 x_2+\lambda_3 x_3)/(1-\lambda_1)$。先对 $x_1,u$ 用两点式，再对 $u$ 中的两点用一次，即得三点式。对一般的 $n$，将后 $n-1$ 个点的权重除以 $1-\lambda_1$，合并成一点，再对它们使用归纳假设即可。反过来，有限点式取 $n=2$ 就得到下凸性。

</details>

## 352　定理1：凸函数的三点斜率判别

[第 299 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-299)、[第 300 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-300)

设 $f$ 定义在区间 $I$ 上。证明 $f$ 下凸当且仅当对任意 $x_1<x_2<x_3$（三点均在 $I$），有 $\displaystyle\frac{f(x_2)-f(x_1)}{x_2-x_1}\le\frac{f(x_3)-f(x_1)}{x_3-x_1}\le\frac{f(x_3)-f(x_2)}{x_3-x_2}$。

<details>
<summary>展开证明</summary>

连接 $(x_1,f(x_1))$ 与 $(x_3,f(x_3))$，记弦的方程为 $g(t)=f(x_1)+m(t-x_1)=f(x_3)+m(t-x_3)$，其中 $m=(f(x_3)-f(x_1))/(x_3-x_1)$。下凸给出 $f(x_2)\le g(x_2)$；分别用两种写法整理，便得两个斜率不等式。反之，取 $0<\lambda<1$，令 $x_2=(1-\lambda)x_1+\lambda x_3$。第一个斜率不等式给出 $f(x_2)\le f(x_1)+m(x_2-x_1)=(1-\lambda)f(x_1)+\lambda f(x_3)$。端点权重取等号，故 $f$ 下凸。

</details>

## 353　定理：用一阶导数判别下凸

[第 300 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-300)、[第 301 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-301)

设 $f\in C[a,b]$ 且在 $(a,b)$ 内可导。证明 $f$ 下凸当且仅当 $f^\prime$ 在 $(a,b)$ 单调不减。

<details>
<summary>展开证明</summary>

若 $f$ 下凸，对 $x_1<x<x_2$ 用三点斜率不等式，再分别令 $x\to x_1^+$、$x\to x_2^-$，得到 $f^\prime(x_1)\le(f(x_2)-f(x_1))/(x_2-x_1)\le f^\prime(x_2)$。反之，取 $u<v$ 和 $t=\lambda u+(1-\lambda)v$，$0<\lambda<1$。在 $[u,t]$ 和 $[t,v]$ 分别用中值定理，两段割线斜率依次为 $f^\prime(\xi),f^\prime(\eta)$，其中 $\xi<\eta$。前者不超过后者，整理得 $f(t)\le\lambda f(u)+(1-\lambda)f(v)$。

</details>

## 354　定理：用二阶导数判别下凸

[第 301 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-301)

设 $f\in C[a,b]$ 且在 $(a,b)$ 内二阶可导。证明 $f$ 下凸当且仅当对任意 $x\in(a,b)$，$f^{\prime\prime}(x)\ge0$。

<details>
<summary>展开证明</summary>

由一阶导数判别法，下凸等价于 $f^\prime$ 单调不减。若 $f^\prime$ 单调不减，其差商非负，极限 $f^{\prime\prime}(x)$ 非负。反之若 $f^{\prime\prime}\ge0$，对 $f^\prime$ 在任意两个内点之间用中值定理，即知 $f^\prime$ 单调不减。

</details>

原页列出定理，证明按前一条一阶导数判别法补全。

## 355　性质：拐点处的二阶导数

[第 301 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-301)、[第 302 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-302)

若 $(x_0,f(x_0))$ 是曲线 $y=f(x)$ 的拐点，且 $f^{\prime\prime}(x_0)$ 存在，证明 $f^{\prime\prime}(x_0)=0$。

<details>
<summary>展开证明</summary>

拐点两侧凸性相反，故 $f^\prime$ 的单调方向在两侧相反。由于 $f^{\prime\prime}(x_0)$ 存在，$f^\prime$ 在 $x_0$ 连续，因而 $f^\prime$ 在 $x_0$ 取局部极值。对 $f^\prime$ 用 Fermat 原理，得到 $f^{\prime\prime}(x_0)=0$。

</details>

## 356　例1：读导函数图像

[第 302 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-302)

函数 $f$ 的定义域为 $\mathbb R$，$f^\prime$ 的图像见图。问 $f$ 有几个极值点？曲线 $y=f(x)$ 有几个拐点？

![题目所给的图](figures/derivative-302.png)

## 357　例2：单调性、极值与拐点

[第 302 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-302)、[第 303 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-303)

设 $y=\dfrac{2x}{1+x^2}$，求函数的单调性与极值，并求曲线的凸凹性与拐点。

## 358　例3：摆线的凸凹性

[第 303 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-303)、[第 304 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-304)

讨论摆线 $x=a(t-\sin t),\ y=a(1-\cos t)$（$a>0,\ 0\le t\le2\pi$）的凸凹性。

## 359　例4：由拐点确定系数

[第 304 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-304)

点 $(1,3)$ 为曲线 $y=ax^3+bx^2$ 的拐点，求 $a,b$。

## 360　例5：由二阶导数的极限判别

[第 304 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-304)、[第 305 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-305)

设 $f\in C^2[-1,1]$，$f^\prime(0)=0$，且 $\displaystyle\lim_{x\to0}\frac{|x|}{1-\cos x}f^{\prime\prime}(x)=1$。问 $x=0$ 是否为极值点？$(0,f(0))$ 是否为曲线的拐点？

## 361　例6：用三阶导数判断拐点

[第 305 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-305)

设 $f^\prime(0)=f^{\prime\prime}(0)=0$，$f^{(3)}(0)>0$。证明 $(0,f(0))$ 是 $y=f(x)$ 的拐点。

## 362　定理：高阶导数与拐点

[第 306 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-306)、[第 307 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-307)

设 $n\ge2$，$f^\prime(x_0)=\cdots=f^{(n-1)}(x_0)=0$，$f^{(n)}(x_0)\ne0$。证明偶数阶时可由符号判定极值，奇数阶时 $(x_0,f(x_0))$ 是拐点。

<details>
<summary>展开证明</summary>

若 $n$ 为偶数，按前述极值判别，$f^{(n)}(x_0)<0$ 时取极大值，$f^{(n)}(x_0)>0$ 时取极小值。若 $n$ 为奇数，则 $n\ge3$。在 $x_0$ 对 $f^{\prime\prime}$ 作 Peano 型展开，得 $f^{\prime\prime}(x)=\frac{f^{(n)}(x_0)}{(n-2)!}(x-x_0)^{n-2}+o((x-x_0)^{n-2})$。因为 $n-2$ 是奇数且系数非零，二阶导数在 $x_0$ 左右异号，故两侧凸性相反，所给点为拐点。

</details>

## 363　例（2018 全国三）

[第 307 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-307)

已知 $x=0$ 是 $f(x)=(2+x+ax^2)\ln(1+x)-2x$ 的极值点，求 $a$。

## 364　加权算术平均与几何平均不等式

[第 307 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-307)、[第 308 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-308)

用对数函数的凸凹性证明：若 $x_i>0$，$\lambda_i\ge0$，$\sum_i\lambda_i=1$，则 $\sum_i\lambda_i x_i\ge\prod_i x_i^{\lambda_i}$。写出等权情形。

<details>
<summary>展开证明</summary>

由于 $(\ln x)^{\prime\prime}=-1/x^2<0$，对数函数上凸。由 Jensen 不等式，$\ln(\sum_i\lambda_i x_i)\ge\sum_i\lambda_i\ln x_i=\ln(\prod_i x_i^{\lambda_i})$。两边取指数即得结论。取 $\lambda_i=1/n$，有 $(x_1+\cdots+x_n)/n\ge\sqrt[n]{x_1\cdots x_n}$。

</details>

## 365　例：Young 不等式

[第 308 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-308)

设 $a,b>0$，$p,q>0$，且 $1/p+1/q=1$。证明 $ab\le a^p/p+b^q/q$。

<details>
<summary>展开证明</summary>

对下凸函数 $e^x$ 应用两点 Jensen 不等式，权重取 $1/p,1/q$，两点取 $\ln(a^p),\ln(b^q)$。于是 $ab=\exp\!\left(\frac1p\ln(a^p)+\frac1q\ln(b^q)\right)\le\frac1p a^p+\frac1q b^q$。

</details>

[返回题库目录](README.md)
