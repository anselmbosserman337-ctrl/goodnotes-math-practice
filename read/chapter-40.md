# 变限积分与 Newton–Leibniz 公式

[返回题库目录](README.md)

## 484　变上限积分的连续性

[第 382 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-382)

设 $f\in R[a,b]$，证明 $F(x)=\int_a^x f(t)\,dt$ 在 $[a,b]$ 连续。

**证明与说明**

由可积性，存在 $M>0$ 使 $|f(t)|\le M$。故 

$$
|F(x)-F(x_0)|=\left|\int_{x_0}^x f(t)\,dt\right|\le M|x-x_0|\to0.
$$

 因此 $F$ 在任一点连续。

## 485　变上限积分的导数

[第 382 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-382)、[第 383 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-383)

若 $f\in C[a,b]$，证明 $F(x)=\int_a^x f(t)\,dt$ 满足 $F'(x)=f(x)$。

**证明与说明**

由积分中值定理，

$$
\frac{F(x+\Delta x)-F(x)}{\Delta x}=\frac1{\Delta x}\int_x^{x+\Delta x}f(t)\,dt=f(\xi),
$$

 其中 $\xi$ 介于 $x$ 和 $x+\Delta x$ 之间。由连续性 $f(\xi)\to f(x)$。故 $F\in C^1[a,b]$。

$F$ 是 $f$ 的一个原函数，$\int f(x)\,dx=\int_a^x f(t)\,dt+C$。

## 486　反例　可积并不保证变上限积分可导

[第 383 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-383)、[第 384 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-384)

设 $f(t)=1$（$t<0$），$f(t)=2$（$t\ge0$）。考察 $F(x)=\int_{-1}^x f(t)\,dt$ 在原点的连续性与可导性。

**手写答案与核对**

分段积分得 

$$
F(x)=\begin{cases}x+1,&-1\le x\le0,\\2x+1,&x>0.\end{cases}
$$

 在零点连续，但左、右导数分别为 1 和 2，故不可导。

## 487　积分提高光滑性

[第 384 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-384)

若 $f\in C^k[a,b]$，则 $F(x)=\int_a^x f(t)\,dt$ 属于哪一类？

**证明与说明**

由 $F'=f$ 得 $F\in C^{k+1}[a,b]$。特别地，连续函数积分后为 $C^1$，$C^1$ 函数积分后为 $C^2$。

## 488　例1　正弦函数的变上限积分

[第 384 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-384)

求 $\frac{d}{dx}\int_a^x\sin t\,dt$。

**手写答案与核对**

由变上限积分求导公式，结果为 $\sin x$。

## 489　例2　含参数的变上限积分

[第 384 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-384)

设 $F(x)=\int_a^x xe^{t^2}\,dt$，求 $F'(x)$。

**手写答案与核对**

按黑笔题干，先提出 $x$，用乘积求导得 

$$
F'(x)=\int_a^x e^{t^2}\,dt+xe^{x^2}.
$$

 蓝笔原解按 $F(x)=x\int_a^x e^t\,dt$ 计算，写得 $F'(x)=\int_a^x e^t\,dt+xe^x$。

需核对第384页例2指数。黑笔题干为 $t^2$，蓝笔解答为 $t$。

## 490　例3　曲线凹凸性与极值点

[第 384 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-384)、[第 385 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-385)

设 $F(x)=\int_a^x(x-t)e^{t^2}\,dt$，判断曲线凹凸性并求极值点。

**手写答案与核对**

拆成 $x\int_a^x e^{t^2}\,dt-\int_a^x te^{t^2}\,dt$。求导时两项 $xe^{x^2}$ 抵消，故 

$$
F'(x)=\int_a^x e^{t^2}\,dt,\qquad F''(x)=e^{x^2}>0.
$$

 图像开口向上。$x<a$ 时一阶导数为负，$x>a$ 时为正，故 $x=a$ 为极小值点。

## 491　复合上限的求导公式

[第 386 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-386)

设 $f$ 连续、$g$ 可导，求 $\frac{d}{dx}\int_a^{g(x)} f(t)\,dt$。

**证明与说明**

设 $F(y)=\int_a^y f(t)\,dt$，则 $F'=f$。由链式法则，

$$
\frac{d}{dx}F(g(x))=F'(g(x))g'(x)=f(g(x))g'(x).
$$

## 492　例1　上限为正弦函数

[第 386 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-386)

求 $F(x)=\int_0^{\sin x}\cos(t^2)\,dt$ 的导数。

**手写答案与核对**

$F'(x)=\cos(\sin^2 x)\cos x$。

## 493　例2　参数因子与复合上限

[第 386 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-386)

设 $F(x)=\int_0^{x^2}(\sin x+1)\cos(t^2)\,dt$，求导。

**手写答案与核对**

将 $\sin x+1$ 提到积分号外，再用乘积求导，

$$
F'(x)=\cos x\int_0^{x^2}\cos(t^2)\,dt+2x(\sin x+1)\cos(x^4).
$$

## 494　例3　变下限积分

[第 386 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-386)

设 $F(x)=\int_x^a e^{t^2}\,dt$，求 $F'(x)$。

**手写答案与核对**

交换上下限得 $F(x)=-\int_a^x e^{t^2}\,dt$，故 $F'(x)=-e^{x^2}<0$。

## 495　例4　余弦变限积分的极限

[第 386 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-386)、[第 387 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-387)

求 $\displaystyle\lim_{x\to0}\frac{x^2-\int_0^{x^2}\cos(t^2)\,dt}{\sin^{10}x}$。

**手写答案与核对**

以 $x^{10}$ 替代等价无穷小 $\sin^{10}x$，用洛必达法则，

$$
\lim_{x\to0}\frac{2x-2x\cos(x^4)}{10x^9}=\lim_{x\to0}\frac{1-\cos(x^4)}{5x^8}=\frac1{10}.
$$

## 496　例5　两个指数积分的比值

[第 387 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-387)

求 $\displaystyle\lim_{x\to+\infty}\frac{\left(\int_0^x e^{t^2}\,dt\right)^2}{\int_0^x e^{2t^2}\,dt}$。

**手写答案与核对**

两次应用洛必达法则。第一次求导后约去 $e^{x^2}$，再求导得 

$$
\lim_{x\to+\infty}\frac{2\int_0^x e^{t^2}\,dt}{e^{x^2}}=\lim_{x\to+\infty}\frac{2e^{x^2}}{2xe^{x^2}}=0.
$$

## 497　例6　含两个变限的积分求导

[第 387 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-387)

设 $F(x)=\int_{\sin x}^{\ln x}\arctan t\,dt$，求 $F'(x)$。

**手写答案与核对**

由上、下限分别求导，

$$
F'(x)=\frac{\arctan(\ln x)}x-\arctan(\sin x)\cos x.
$$

## 498　例10　含绝对值导数的单调区间与极值

[第 387 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-387)、[第 388 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-388)

设 $f(x)=\int_0^{x^2}\sqrt t\,(t-1)\,dt$，求 $f(x)$ 的单调区间与极值。

**手写答案与核对**

$$
f'(x)=\sqrt{x^2}(x^2-1)\cdot2x=2x|x|(x^2-1).
$$

故递增区间为 $(-1,0)$、$(1,+\infty)$，递减区间为 $( -\infty,-1)$、$(0,1)$。$x=\pm1$ 处为极小值，

$$
f(\pm1)=\int_0^1\sqrt t(t-1)\,dt=-\frac4{15},
$$

 $x=0$ 处为极大值 $f(0)=0$。

## 499　Newton–Leibniz 公式

[第 388 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-388)、[第 389 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-389)

设 $f\in C[a,b]$，$F$ 是 $f$ 的一个原函数。证明 $\int_a^b f(x)\,dx=F(b)-F(a)$。

**证明与说明**

由变上限积分求导公式，$\int_a^x f(t)\,dt$ 与 $F(x)$ 都是 $f$ 的原函数，故两者相差常数。令 $x=a$ 得常数为 $-F(a)$，于是 $\int_a^x f(t)\,dt=F(x)-F(a)$，取 $x=b$ 即得结论。原页还给出按定义的证明：对分割 $a=x_0<\cdots<x_n=b$，由 Lagrange 中值定理 

$$
F(b)-F(a)=\sum_{k=1}^n[F(x_k)-F(x_{k-1})]=\sum_{k=1}^n f(\xi_k)\Delta x_k.
$$

令分割细度趋于零，右端趋于 $\int_a^b f(x)\,dx$。

## 500　例1　绝对值指数函数的定积分

[第 389 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-389)

计算 $\int_{-1}^{1}e^{|x|}\,dx$。

**手写答案与核对**

被积函数为偶函数，故 

$$
\int_{-1}^{1}e^{|x|}\,dx=2\int_0^1e^x\,dx=2(e-1).
$$

## 501　例2　调和和极限

[第 389 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-389)、[第 390 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-390)

求 $\displaystyle\lim_{n\to\infty}\sum_{k=1}^{n}\frac1{n+k}$。

**手写答案与核对**

写成 Riemann 和：

$$
\lim_{n\to\infty}\frac1n\sum_{k=1}^n\frac1{1+k/n}=\int_0^1\frac{dx}{1+x}=\ln2.
$$

原页还以调和数列 $a_n=1+\frac12+\cdots+\frac1n-\ln n$ 的收敛性核对同一极限。

## 502　例3　连乘积的极限

[第 390 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-390)、[第 391 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-391)

求 $\displaystyle\lim_{n\to\infty}\frac1n\sqrt[n]{n(n+1)\cdots(2n-1)}$。

**手写答案与核对**

令 $a_n$ 为题中表达式，则 

$$
\ln a_n=\frac1n\sum_{k=0}^{n-1}\ln\!\left(1+\frac{k}{n}\right)\to\int_1^2\ln x\,dx=2\ln2-1.
$$

所以 $\displaystyle\lim_{n\to\infty}a_n=e^{2\ln2-1}=\frac4e$。

## 503　例4　对数不等式

[第 391 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-391)

证明：对 $n\in\mathbb N^*$，$\displaystyle\frac1{n+1}<\ln\!\left(1+\frac1n\right)<\frac1n$。

**证明与说明**

原页列出单调性、Lagrange 中值定理、基本不等式及积分几何四种思路。由 $1/x$ 在 $[n,n+1]$ 上严格递减，

$$
\frac1{n+1}<\int_n^{n+1}\frac{dx}{x}<\frac1n.
$$

而中间的积分等于 $\ln\frac{n+1}{n}=\ln(1+1/n)$，故结论成立。
