# 洛必达法则

[返回题库目录](README.md)

## 270　L'Hospital 法则：有限点的 0/0 型

[第 240 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-240)、[第 241 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-241)

设 $f,g$ 在 $x_0$ 的某个单侧去心邻域内可导，$g'(x)\ne0$，且 $f(x)\to0$、$g(x)\to0$。若


$$
\lim_{x\to x_0}\frac{f'(x)}{g'(x)}=A\in\mathbb R\cup\{\pm\infty\},
$$


证明 $\lim_{x\to x_0}f(x)/g(x)=A$。

<details>
<summary>展开证明</summary>

补定义 $F(x_0)=G(x_0)=0$，其他点仍取原函数值。两函数在端点连续。对 $x,x_0$ 之间的闭区间用 Cauchy 中值定理，有


$$
\frac{f(x)}{g(x)}=\frac{F(x)-F(x_0)}{G(x)-G(x_0)}=\frac{f'(\xi_x)}{g'(\xi_x)},
$$


其中 $\xi_x$ 严格位于两点之间。由 Rolle 定理也知 $g(x)\ne0$。当 $x\to x_0$ 时，$\xi_x\to x_0$，故右侧趋于 $A$。这也适用于 $A=+\infty$ 或 $-\infty$。双侧情形对两侧分别应用即可。

</details>

## 271　例1—2：洛必达计算与等价替换

[第 241 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-241)

求下列极限，并核对使用洛必达法则的条件：


$$
\text{（1）}\lim_{x\to0}\frac{1-\cos x}{x-\sin x};\qquad
\text{（2）}\lim_{x\to0}\frac{\tan x-x}{1-\cos x}.
$$



## 272　例3：反复使用洛必达

[第 242 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-242)

求 $\displaystyle\lim_{x\to0}\frac{e^x-e^{-x}-2x}{x-\sin x}$。

## 273　例4：导数商没有极限时

[第 242 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-242)

求 $\displaystyle\lim_{x\to0}\frac{x^2\sin(1/x)}{\sin x}$，并说明为什么直接对分子、分母求导后不能继续套用洛必达法则。

## 274　例5：指数衰减与幂函数

[第 242 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-242)

求 $\displaystyle\lim_{x\to0^+}\frac{e^{-1/x^2}}x$。

## 275　例6：仅在一点可导的条件

[第 242 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-242)、[第 243 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-243)

设 $f$ 在 $0$ 处可导，$f(0)=f'(0)=1$。求


$$
\lim_{x\to0}\frac{f(\sin x)-1}{\ln f(x)}.
$$


解释为何不能未经检验就对函数表达式反复使用洛必达法则。

## 276　例7：二阶导数只在该点存在

[第 243 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-243)

设 $f(0)=0$、$f'(0)=1$、$f''(0)=2$。求


$$
\lim_{x\to0}\frac{f(x)-x}{x^2}.
$$


注意：$f''(0)$ 存在，并不表示附近每一点均存在二阶导数。

## 277　作业：复合增量的极限

[第 243 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-243)

设 $f$ 在 $0$ 处可导，$f(0)=0$。求


$$
\lim_{x\to0}\frac{f(1-\cos x)}{\sin^2x}.
$$



## 278　例8：二阶对称差商

[第 243 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-243)、[第 244 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-244)

设 $f$ 在 $a$ 处具有二阶导数。求


$$
\lim_{h\to0}\frac{f(a+h)-2f(a)+f(a-h)}{h^2}.
$$



## 279　例9：由等价无穷小确定系数

[第 244 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-244)

当 $x\to0$ 时，$e^x+ax^2+bx+c$ 与 $x-\sin x$ 是等价无穷小。求 $a,b,c$。

## 280　L'Hospital 法则：无穷远处的 0/0 型

[第 245 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-245)

设 $f,g$ 在充分大的 $x$ 处可导，$g'(x)\ne0$，且 $f(x),g(x)\to0$。若 $f'(x)/g'(x)\to A$（允许无穷大），证明 $f(x)/g(x)\to A$。

<details>
<summary>展开证明</summary>

令 $t=1/x$、$F(t)=f(1/t)$、$G(t)=g(1/t)$。当 $x\to+\infty$ 时 $t\to0^+$，且


$$
\frac{F'(t)}{G'(t)}=\frac{f'(1/t)(-1/t^2)}{g'(1/t)(-1/t^2)}=\frac{f'(1/t)}{g'(1/t)}\to A.
$$


对 $F,G$ 在 $t\to0^+$ 时使用有限点的 $0/0$ 型法则，即得结论。负无穷远对应 $t\to0^-$。

</details>

## 281　例1：无穷远的三角反函数

[第 245 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-245)、[第 246 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-246)

求 $\displaystyle\lim_{x\to+\infty}x\left(\frac\pi2-\arctan x\right)$，并用不同方法验证。

## 282　L'Hospital 法则：分母趋于无穷大的情形

[第 246 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-246)、[第 247 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-247)、[第 248 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-248)、[第 249 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-249)

设 $f,g$ 在有限点 $x_0$ 的单侧去心邻域内可导，$g'(x)\ne0$、$|g(x)|\to+\infty$，且


$$
\frac{f'(x)}{g'(x)}\to A\in\mathbb R\cup\{\pm\infty\}.
$$


证明 $f(x)/g(x)\to A$。说明这里不必另外假设 $f(x)$ 趋于无穷大，以及如何推广到 $x\to\pm\infty$。

<details>
<summary>展开证明</summary>

先设 $A$ 有限。给定误差 $\varepsilon>0$，取足够小的单侧邻域，使其中导数商与 $A$ 的差小于 $\varepsilon$。在这个邻域内固定一点 $y$，让 $x$ 继续趋向端点。由 Cauchy 中值定理，


$$
Q(x,y):=\frac{f(x)-f(y)}{g(x)-g(y)}=\frac{f'(\xi)}{g'(\xi)},\qquad |Q(x,y)-A|<\varepsilon.
$$


由于 $g'\ne0$，$g$ 单射，上式分母非零。使用恒等式


$$
\frac{f(x)}{g(x)}=Q(x,y)\left(1-\frac{g(y)}{g(x)}\right)+\frac{f(y)}{g(x)}.
$$


固定的 $f(y),g(y)$ 除以 $g(x)$ 均趋零，而 $|Q|\le|A|+\varepsilon$。故


$$
\limsup_{x\to x_0}\left|\frac{f(x)}{g(x)}-A\right|\le\varepsilon.
$$


由误差任意，极限为 $A$。这也可按笔记把恒等式展开、加减 $A$ 后逐项估计。
若 $A=+\infty$，给定 $M>0$，先缩小邻域，使导数商大于 $2M+2$。同样固定 $y$，则 $Q>2M+2$；当 $x$ 足够接近端点时，$1-g(y)/g(x)>1/2$、$f(y)/g(x)>-1$，故 $f(x)/g(x)>M$。负无穷大的情形对 $-f$ 应用此结论。
整个证明未使用 $f\to\infty$。无穷远的情形令 $t=1/x$，导数商中的换元因子抵消，便回到有限端点的结论。

</details>

## 283　例1：幂函数乘对数

[第 250 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-250)

求 $\displaystyle\lim_{x\to0^+}x\ln x$，并推广到 $\displaystyle\lim_{x\to0^+}x^\alpha\ln x$（$\alpha>0$）。

## 284　例2：幂函数与指数函数的增长比较

[第 250 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-250)

设 $a>1$，求 $\displaystyle\lim_{x\to+\infty}\frac{x^2}{a^x}$，并推广到分子为 $x^\alpha$（$\alpha>0$）的情况。

原页未明确写出底数范围；补入 a>1，以对应笔记中的增长比较。

## 285　例3：对数与幂函数的增长比较

[第 250 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-250)

设 $\alpha>0$，求 $\displaystyle\lim_{x\to+\infty}\frac{\ln x}{x^\alpha}$。

## 286　例4：洛必达条件不成立时仍可能有极限

[第 250 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-250)

求 $\displaystyle\lim_{x\to+\infty}\frac{x+\sin x}{x}$。能否根据分子、分母的导数商没有极限，断定原极限不存在？

## 287　例5：函数与导数的和有极限

[第 250 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-250)、[第 251 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-251)

设 $f\in D(0,+\infty)$，且


$$
\lim_{x\to+\infty}\bigl(f(x)+f'(x)\bigr)=a\in\mathbb R.
$$


证明 $\lim_{x\to+\infty}f(x)=a$、$\lim_{x\to+\infty}f'(x)=0$。

## 288　其他未定式：例1—3

[第 251 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-251)

通过转化为商的形式，求下列极限：


$$
\text{（1）}\lim_{x\to0^+}x\ln x;\qquad
\text{（2）}\lim_{x\to0}\left(\cot x-\frac1x\right);
$$




$$
\text{（3）}\lim_{x\to1}\left(\frac{x}{x-1}-\frac1{\ln x}\right).
$$



## 289　幂指型未定式：三个示例

[第 251 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-251)

求：


$$
\text{（1）}\lim_{x\to0^+}x^x;\qquad\text{（2）}\lim_{x\to0^+}x^{1/x};
$$




$$
\text{（3）}\lim_{x\to+\infty}\left(\frac2\pi\arctan x\right)^x.
$$



## 290　例：含未知函数的幂指极限

[第 251 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-251)、[第 252 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-252)

设 $f$ 在 $0$ 处可导，$f(0)=0$，且在充分小的去心邻域内 $f(x)\ne0$。求


$$
\lim_{x\to0}\bigl(1-2f(x)\bigr)^{1/\sin x}.
$$



[返回题库目录](README.md)
