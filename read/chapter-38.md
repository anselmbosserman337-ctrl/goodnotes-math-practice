# 有理函数积分

[返回题库目录](README.md)

## 431　四类简单有理函数积分（原页小项 i–iv）

[第 344 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-344)、[第 345 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-345)

归纳四类简单有理函数的积分法：$\int\frac{A}{ax+b}\,dx$、$\int\frac{A}{(ax+b)^k}\,dx$、$\int\frac{Bx+C_0}{Q(x)}\,dx$、$\int\frac{Bx+C_0}{Q(x)^n}\,dx$。其中 $a\ne0$，第二类取 $k\ne1$，$Q(x)=px^2+qx+r$、$p\ne0$；后二类先讨论不可约二次因子，第四类取整数 $n\ge2$。

<details>
<summary>展开手写答案与核对</summary>

前两类令 $u=ax+b$，分别得 $\frac Aa\ln|ax+b|+K$ 和 $\frac{A}{a(1-k)}(ax+b)^{1-k}+K$。后二类令 $D=4pr-q^2>0$，分子拆作 $Bx+C_0=\lambda Q^\prime+\mu$，其中 $\lambda=B/(2p)$、$\mu=C_0-\lambda q$。第三类得 $\lambda\ln|Q|+\mu J_1+K$，其中 $J_1=\frac2{\sqrt D}\arctan\frac{2px+q}{\sqrt D}$。第四类得 $\frac{\lambda}{1-n}Q^{1-n}+\mu J_n+K$，其中 $J_n=\int Q^{-n}\,dx$。把 $Q=\frac{(2px+q)^2+D}{4p}$ 配方后，$J_n$ 化为常数倍的 $\int(t^2+D)^{-n}\,dt$，可用分部积分递推。各式在相应被积函数的连续区间内成立。

</details>

第344页以 i–iv 列出四类，第345页上方给出第四类的具体例子并指向例15的递推。第四类旁原稿写判别式大于零，与第三类的不可约二次因子条件相冲突；这里按不可约分类取小于零。若照原稿取大于零，分母可在实数内分解，再拆成前两类。通式计算是根据原页步骤补全。

## 432　e.g.

[第 344 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-344)

求不定积分

$$
\int\frac{x+1}{x^2-x+1}\,dx.
$$



<details>
<summary>展开手写答案与核对</summary>

分母配方为 $(x-\tfrac12)^2+\tfrac34$，分子拆为 $(x-\tfrac12)+\tfrac32$。分别积分得

$$
\frac12\ln(x^2-x+1)+\sqrt3\arctan\frac{2x-1}{\sqrt3}+C.
$$



</details>

## 433　例

[第 345 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-345)

求不定积分

$$
I_n=\int\frac{x+1}{(x^2+x+1)^n}\,dx,\qquad n\in\mathbb N^*.
$$



<details>
<summary>展开手写答案与核对</summary>

令 $Q=x^2+x+1$。由 $x+1=\tfrac12(2x+1)+\tfrac12$，当 $n>1$ 时，

$$
I_n=\frac{Q^{1-n}}{2(1-n)}+\frac12 J_n,\qquad J_n=\int\frac{dx}{[(x+\tfrac12)^2+\tfrac34]^n}.
$$

令 $t=x+\tfrac12$，则 $J_1=\tfrac2{\sqrt3}\arctan\tfrac{2t}{\sqrt3}$，$J_n=\tfrac{2t}{3(n-1)Q^{n-1}}+\tfrac{2(2n-3)}{3(n-1)}J_{n-1}$（略去积分常数）。当 $n=1$ 时，$I_1=\tfrac12\ln Q+\tfrac12 J_1+C$。

</details>

原页将剩余积分标为“同例15”。递推式及 n＝1 的情形为誊写时补全。

## 434　例1

[第 345 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-345)、[第 346 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-346)

求不定积分

$$
\int\frac{x^3+x^2+x+1}{x^2+2x+3}\,dx.
$$



<details>
<summary>展开手写答案与核对</summary>

多项式相除得商 $x-1$、余数 $4$。用 $x^2+2x+3=(x+1)^2+2$，积分得

$$
\frac{x^2}{2}-x+2\sqrt2\arctan\frac{x+1}{\sqrt2}+C.
$$



</details>

## 435　定理

[第 346 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-346)、[第 347 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-347)

设 $Q(x)$ 为非常数实系数多项式。证明：在实数范围内，$Q(x)$ 可分解为首项系数与若干一次因式、判别式 $\Delta<0$ 的实二次因式之积。

<details>
<summary>展开证明</summary>

由代数学基本定理，若 $Q$ 的次数为 $n$，则在复数域中可写成 $Q(x)=a_n\prod_{j=1}^{n}(x-z_j)$，重根按重数计。实根给出实一次因式。实系数多项式的非实根成共轭对且重数相同。对每一对非实根 $z=u+iv$ 和 $\bar z=u-iv$，有

$$
(x-z)(x-\bar z)=x^2-2u x+u^2+v^2.
$$

其判别式为 $-4v^2<0$。逐对合并非实根对应的因式，即得所证分解。

</details>

原页的“引理1（代数学基本定理）”作为已知结论引用：$n$ 次多项式在复数域中有 $n$ 个根，重根按重数计算。第347页共轭因式乘积的一次项误写为正号，此处按乘法展开订正。

## 436　引理2

[第 346 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-346)、[第 347 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-347)

实系数一元 $n$ 次方程 $Q(x)=0$ 的非实根共轭成对。证明：若 $z$ 是一个非实根，则 $\bar z$ 也是根。

<details>
<summary>展开证明</summary>

设 $Q(x)=a_n x^n+\cdots+a_1 x+a_0$，各系数均为实数。对 $Q(z)=0$ 两边取共轭，得到

$$
0=\overline{Q(z)}=a_n\bar z^{\,n}+\cdots+a_1\bar z+a_0=Q(\bar z).
$$

因 $z$ 非实，$z\ne\bar z$，故二者构成一对不同的根。

</details>

## 437　例1

[第 348 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-348)

将 $x^4+1$ 在 $\mathbb R$ 内分解因式。

<details>
<summary>展开手写答案与核对</summary>

令 $x^4=-1$。四个根的模均为 1，辐角为 $\theta_k=\tfrac\pi4+k\tfrac\pi2$（$k=0,1,2,3$）。将共轭根对应的因式两两合并，得到

$$
x^4+1=(x^2-\sqrt2 x+1)(x^2+\sqrt2 x+1).
$$



</details>

## 438　棣莫弗公式（原页右栏，无编号）

[第 348 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-348)

设 $z=r(\cos\theta+i\sin\theta)$。从复数三角形式的乘法推出正整数 $n$ 次幂的棣莫弗公式。

<details>
<summary>展开证明</summary>

两复数的三角形式相乘，按正弦、余弦和角公式合并，可得 $z_1z_2=r_1r_2[\cos(\theta_1+\theta_2)+i\sin(\theta_1+\theta_2)]$。因而 $n=1$ 时公式成立；若 $z^n=r^n[\cos(n\theta)+i\sin(n\theta)]$，再乘 $z$ 即将模乘以 $r$、辐角增加 $\theta$，得到 $z^{n+1}=r^{n+1}[\cos((n+1)\theta)+i\sin((n+1)\theta)]$。归纳可得结论。

</details>

第348页右栏独立列出三角形式、两数乘法与棣莫弗公式，为左侧分解多项式的工具。归纳步骤按右栏乘法公式补全。

## 439　例1

[第 349 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-349)、[第 350 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-350)

求不定积分 $I=\displaystyle\int\frac{x^3+1}{x^3-5x^2+6x}\,dx$。

<details>
<summary>展开手写答案与核对</summary>

分母分解为 $x(x-2)(x-3)$。分子比分母多出 $5x^2-6x+1$，先用多项式除法，再将真分式拆成部分分式，令

$$
\frac{5x^2-6x+1}{x(x-2)(x-3)}=\frac{A}{x}+\frac{B}{x-2}+\frac{D}{x-3}.
$$

 通分后分别代入 $x=0,2,3$，得 $6A=1,-2B=9,3D=28$。逐项积分得

$$
I=x+\frac16\ln|x|-\frac92\ln|x-2|+\frac{28}{3}\ln|x-3|+C.
$$



</details>

第 349 页给出题面与分式分解，第 350 页上方写出积分结果。原页用 A、B、C 表示三个待定系数，此处将第三个系数记作 D，并在原页末式补上积分常数。在不含 0、2、3 的各区间内成立。

## 440　例2

[第 350 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-350)、[第 351 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-351)

求不定积分 $I=\displaystyle\int\frac{5x^2-6x+1}{x(x-2)(x-3)^2}\,dx$。

<details>
<summary>展开手写答案与核对</summary>

作部分分式分解

$$
\frac{5x^2-6x+1}{x(x-2)(x-3)^2}=\frac{A}{x}+\frac{B}{x-2}+\frac{C}{x-3}+\frac{D}{(x-3)^2}.
$$

代入 $x=0,2,3$ 得 $A=-\tfrac1{18},B=\tfrac92,D=\tfrac{28}{3}$，再比较系数得 $C=-\tfrac{40}{9}$。逐项积分：

$$
I=-\frac1{18}\ln|x|+\frac92\ln|x-2|-\frac{40}{9}\ln|x-3|-\frac{28}{3(x-3)}+C.
$$

</details>

第350页写出题面、分解与前三个待定系数，第351页比较系数并完成积分。在不含 0、2、3 的各区间内成立。

## 441　例3

[第 351 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-351)、[第 352 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-352)

求不定积分 $I=\displaystyle\int\frac{1}{x^2(x-3)^2}\,dx$。

<details>
<summary>展开手写答案与核对</summary>

$$
\frac1{x^2(x-3)^2}=-\frac{2}{27x}+\frac1{9x^2}+\frac{2}{27(x-3)}+\frac1{9(x-3)^2},
$$

因而

$$
I=-\frac{2}{27}\ln|x|-\frac1{9x}+\frac{2}{27}\ln|x-3|-\frac1{9(x-3)}+C.
$$

</details>

原页标签形似“例3”；结合前页例2和后页例4，按同页书写顺序记为例3。

## 442　例4

[第 352 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-352)

求不定积分 $I=\displaystyle\int\frac{x+1}{(x^2-x+1)(x-2)^2}\,dx$。

<details>
<summary>展开手写答案与核对</summary>

原页求得部分分式系数 $A=-\tfrac23,B=1,C=\tfrac23,D=-\tfrac13$，故

$$
I=-\frac23\ln|x-2|-\frac1{x-2}+\frac13\ln(x^2-x+1)+C.
$$

</details>

分母二次因式的判别式为 $-3$，恒为正，故其对数不需绝对值。

## 443　例5

[第 353 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-353)

设 $n\in\mathbb N^*$，求 $I=\displaystyle\int\frac1{x(x^n+1)}\,dx$。

<details>
<summary>展开手写答案与核对</summary>

方法一在分子、分母同乘 $x^{n-1}$，令 $u=x^n$：

$$
I=\frac1n\int\frac1{u(u+1)}\,du=\frac1n\ln\left|\frac{x^n}{x^n+1}\right|+C.
$$

方法二令 $t=1/x$，也得到同一结果。

</details>

## 444　例6

[第 353 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-353)、[第 354 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-354)

求不定积分 $I=\displaystyle\int\frac{x^2}{(x+1)^8}\,dx$。

<details>
<summary>展开手写答案与核对</summary>

令 $t=x+1$，则 $x=t-1$，

$$
I=\int\left(t^{-6}-2t^{-7}+t^{-8}\right)dt=-\frac1{5(x+1)^5}+\frac1{3(x+1)^6}-\frac1{7(x+1)^7}+C.
$$

</details>

第354页同时指出：多数初等函数的不定积分不能用初等函数表示，例如 $\int e^{-x^2}dx$ 与 $\int(\sin x)/x\,dx$；但 $\int_{-\infty}^{+\infty}e^{-x^2}dx=\sqrt\pi$。

[返回题库目录](README.md)
