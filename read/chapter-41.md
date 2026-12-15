# 定积分的换元法与分部积分法

[返回题库目录](README.md)

## 504　定积分换元公式

[第 392 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-392)、[第 393 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-393)

设 $f\in C[a,b]$，$h\in C^1[\alpha,\beta]$，$h'(t)\ne0$，且 $h(\alpha)=a$、$h(\beta)=b$。证明 $\int_a^b f(x)\,dx=\int_\alpha^\beta f(h(t))h'(t)\,dt$。

**证明与说明**

因 $h'$ 连续且不为零，$h$ 严格单调。对 $[\alpha,\beta]$ 作分割并令 $x_i=h(t_i)$。由 Lagrange 中值定理，$\Delta x_i=h'(\eta_i)\Delta t_i$。相应积分和满足 

$$
\sum f(\xi_i)\Delta x_i=\sum f(h(\eta_i))h'(\eta_i)\Delta t_i.
$$

令分割细度趋于零即得换元公式；$h'<0$ 时上下限方向随之反转，公式仍成立。

## 505　例1　半圆面积型积分

[第 393 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-393)

设 $a>0$，计算 $\displaystyle\int_0^a\sqrt{a^2-x^2}\,dx$。

**手写答案与核对**

令 $x=a\cos t$，则 

$$
\int_0^a\sqrt{a^2-x^2}\,dx=a^2\int_0^{\pi/2}\sin^2t\,dt=\frac{\pi a^2}{4}.
$$

## 506　例2　三角换元的定积分

[第 393 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-393)、[第 394 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-394)

设 $a>0$，计算 $\displaystyle I=\int_a^{2a}\frac{\sqrt{x^2-a^2}}{x^4}\,dx$。

**手写答案与核对**

令 $x=a\sec t$，当 $x:a\to2a$ 时 $t:0\to\pi/3$。于是 

$$
I=\frac1{a^2}\int_0^{\pi/3}\sin^2t\cos t\,dt=\frac1{3a^2}\sin^3t\Big|_0^{\pi/3}=\frac{\sqrt3}{8a^2}.
$$

## 507　例3　含参数积分的导数

[第 394 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-394)、[第 395 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-395)

设 $f\in C(\mathbb R)$，$F(x)=\int_0^x f(xt)\,dt$（$x>0$），$G(x)=\int_0^{\arctan x}f(x-t)\,dt$。求 $F'(x)$、$G'(x)$。

**手写答案与核对**

换元得 

$$
F(x)=\frac1x\int_0^{x^2}f(u)\,du,\qquad F'(x)=-\frac1{x^2}\int_0^{x^2}f(u)\,du+2f(x^2).
$$

又 

$$
G(x)=\int_{x-\arctan x}^{x}f(u)\,du,
$$

故 

$$
G'(x)=f(x)-\frac{x^2}{1+x^2}f(x-\arctan x).
$$

## 508　例4　根式换元

[第 395 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-395)

设 $f\in C[1,2]$，且 $\int_1^2f(x)\,dx=1$。求 $\displaystyle\int_1^4\frac{f(\sqrt x)}{\sqrt x}\,dx$。

**手写答案与核对**

令 $t=\sqrt x$，$dx=2t\,dt$，故所求积分为 $2\int_1^2f(t)\,dt=2$。

## 509　例5　由积分方程求定积分

[第 395 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-395)

若 $f(x)=\frac1{1+x^2}+\int_0^2f(x)\,dx$，求 $\int_0^3f(x)\,dx$。

**手写答案与核对**

记常数 $A=\int_0^2f(x)\,dx$。两端在 $[0,2]$ 积分得 $A=\arctan2+2A$，故 $A=-\arctan2$。于是 

$$
\int_0^3f(x)\,dx=\arctan3-3\arctan2.
$$

## 510　例6　对称换元恒等式

[第 395 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-395)、[第 396 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-396)

设 $f$ 连续。证明 $\int_0^{\pi/2}f(\sin x)\,dx=\int_0^{\pi/2}f(\cos x)\,dx$ 及 $\int_0^\pi xf(\sin x)\,dx=\frac\pi2\int_0^\pi f(\sin x)\,dx$，并计算 $\int_0^\pi\frac{x\sin x}{1+\cos^2x}\,dx$。

**手写答案与核对**

第一式令 $t=\pi/2-x$ 即得。第二式令 $t=\pi-x$，将所得等式与原式相加可得。取 $f(\sin x)=\frac{\sin x}{1+\cos^2x}$，则 

$$
I=\frac\pi2\int_0^\pi\frac{\sin x}{1+\cos^2x}\,dx=\frac{\pi^2}{4}.
$$

## 511　例7　正弦余弦对称积分

[第 397 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-397)

计算 $\displaystyle\int_0^{\pi/2}\frac{\sin x}{\sin x+\cos x}\,dx$。

**手写答案与核对**

令 $t=\pi/2-x$，原积分亦等于 $\int_0^{\pi/2}\frac{\cos x}{\sin x+\cos x}\,dx$。两式相加得 $2I=\pi/2$，故 $I=\pi/4$。

## 512　例8　由偶函数检验推出奇函数

[第 397 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-397)、[第 398 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-398)

设 $f\in C[-1,1]$。若对任意连续偶函数 $g$，都有 $\int_{-1}^1g(x)f(x)\,dx=0$，证明 $f$ 为奇函数。

**证明与说明**

利用 $g(-x)=g(x)$ 换元，条件化为 

$$
\int_0^1g(x)[f(x)+f(-x)]\,dx=0.
$$

取连续偶函数 $g(x)=f(x)+f(-x)$，得 

$$
\int_0^1[f(x)+f(-x)]^2\,dx=0.
$$

被积函数连续且非负，故恒为零，即 $f(-x)=-f(x)$。

## 513　定积分分部积分公式

[第 398 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-398)

设 $f\in C[a,b]$、$g\in C^1[a,b]$，且 $F'(x)=f(x)$。证明 $\int_a^bf(x)g(x)\,dx=[F(x)g(x)]_a^b-\int_a^bF(x)g'(x)\,dx$。

**证明与说明**

由乘积求导 $(Fg)'=F'g+Fg'=fg+Fg'$。两端在 $[a,b]$ 上积分并应用 Newton–Leibniz 公式，即得 

$$
\int_a^bfg\,dx=[Fg]_a^b-\int_a^bFg'\,dx.
$$

## 514　例1　已知函数积分求导数积分

[第 398 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-398)

设 $f\in C^1[0,1]$，$f(1)=2$，且 $\int_0^1f(x)\,dx=3$。求 $\int_0^1xf'(x)\,dx$。

**手写答案与核对**

分部积分得 

$$
\int_0^1xf'(x)\,dx=[xf(x)]_0^1-\int_0^1f(x)\,dx=2-3=-1.
$$

## 515　例2　积分函数的再积分

[第 398 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-398)、[第 399 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-399)

设 $f(x)=\int_1^xe^{t^2}\,dt$，求 $\int_0^1f(x)\,dx$。

**手写答案与核对**

因 $f'(x)=e^{x^2}$、$f(1)=0$，分部积分得 

$$
\int_0^1f(x)\,dx=[xf(x)]_0^1-\int_0^1xe^{x^2}\,dx=-\frac12(e-1)=\frac{1-e}{2}.
$$

## 516　例3　Wallis 公式

[第 399 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-399)、[第 400 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-400)

设 $I_n=\int_0^{\pi/2}\sin^nx\,dx$（$n\in\mathbb N^*$）。推导递推式与奇偶闭式，并计算 $\int_0^{\pi/2}\sin^{10}x\,dx$。

**手写答案与核对**

分部积分得 

$$
I_n=(n-1)(I_{n-2}-I_n),\qquad I_n=\frac{n-1}{n}I_{n-2}.
$$

由 $I_0=\pi/2$、$I_1=1$，

$$
I_{2m}=\frac{(2m-1)!!}{(2m)!!}\frac\pi2,\qquad I_{2m+1}=\frac{(2m)!!}{(2m+1)!!}.
$$

因此 

$$
\int_0^{\pi/2}\sin^{10}x\,dx=\frac9{10}\frac78\frac56\frac34\frac12\frac\pi2=\frac{63\pi}{512}.
$$
