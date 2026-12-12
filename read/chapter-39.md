# 定积分（Riemann 积分）

[返回题库目录](README.md)

## 445　定义：Riemann 积分

[第 355 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-355)、[第 356 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-356)、[第 357 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-357)、[第 358 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-358)

对区间作分割 $T:a=x_0<x_1<\cdots<x_n=b$，记 $\Delta x_i=x_i-x_{i-1}$、$\lambda(T)=\max_i\Delta x_i$，并任取 $\xi_i\in[x_{i-1},x_i]$。若极限

$$
\lim_{\lambda(T)\to0}\sum_{i=1}^n f(\xi_i)\Delta x_i
$$

存在，且与分割及取点无关，则称 $f$ 在 $[a,b]$ 上 Riemann 可积，并记该极限为 $\int_a^b f(x)\,dx$。

<details>
<summary>展开定理／性质证明</summary>

笔记从曲边梯形面积出发，以“分割、取点、求和、取极限”得到定义。若函数有正有负，则 $\int_a^b f(x)dx$ 表示带符号面积，而几何面积为 $\int_a^b|f(x)|dx$。Riemann 积分按定义域分割；Lebesgue 积分按值域分割。质量密度为 $\rho(x)$ 的细杆总质量同样由 $\sum_i\rho(\xi_i)\Delta x_i$ 的极限给出：

$$
m=\int_a^b\rho(x)\,dx.
$$

</details>

第355–356页写定义与面积解释，第357–358页写负函数、Riemann/Lebesgue 对比及细杆质量模型。 第358页还指出，Riemann 可积与存在原函数不能互推。若两者兼有，可用 Newton–Leibniz 公式。

## 446　例1

[第 358 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-358)

设 $a>0$，求定积分 $\displaystyle\int_0^a\sqrt{a^2-x^2}\,dx$。

<details>
<summary>展开手写答案与核对</summary>

曲线 $y=\sqrt{a^2-x^2}$ 是圆 $x^2+y^2=a^2$ 的上半圆。积分表示第一象限四分之一圆的面积，因此

$$
\int_0^a\sqrt{a^2-x^2}\,dx=\frac{\pi a^2}{4}.
$$

</details>

## 447　例2：Dirichlet 函数不可积

[第 358 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-358)、[第 359 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-359)

证明 Dirichlet 函数

$$
D(x)=\begin{cases}1,&x\in\mathbb Q,\\0,&x\in\mathbb R\setminus\mathbb Q\end{cases}
$$

在任意非退化区间 $[a,b]$ 上不 Riemann 可积。

<details>
<summary>展开定理／性质证明</summary>

任给分割 $T:a=x_0<\cdots<x_n=b$。每个小区间都同时含有有理数与无理数。若各 $\xi_i$ 均取有理数，则 Riemann 和为 $\sum_i\Delta x_i=b-a$；若均取无理数，则和为 0。即使 $\lambda(T)\to0$，两种取点所得极限仍不同，因此极限依赖取点，$D\notin R[a,b]$。

</details>

## 448　例3

[第 359 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-359)

已知 $e^x\in R[0,1]$，用 Riemann 和计算 $\displaystyle\int_0^1 e^x\,dx$。

<details>
<summary>展开手写答案与核对</summary>

把 $[0,1]$ 等分为 $n$ 份并取右端点 $\xi_i=i/n$：

$$
\int_0^1e^x dx=\lim_{n\to\infty}\frac1n\sum_{i=1}^n e^{i/n}=\lim_{n\to\infty}\frac1n\frac{e^{1/n}(e-1)}{e^{1/n}-1}=e-1.
$$

</details>

## 449　例4

[第 359 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-359)、[第 360 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-360)

求极限

$$
\lim_{n\to\infty}\frac1{n^2}\left(\sqrt{n^2-1^2}+\sqrt{n^2-2^2}+\cdots+\sqrt{n^2-n^2}\right).
$$

<details>
<summary>展开手写答案与核对</summary>

改写为 Riemann 和：

$$
\lim_{n\to\infty}\frac1n\sum_{i=1}^n\sqrt{1-\left(\frac{i}{n}\right)^2}=\int_0^1\sqrt{1-x^2}\,dx=\frac\pi4.
$$

</details>

## 450　可积的必要条件

[第 360 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-360)、[第 361 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-361)、[第 362 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-362)

证明若 $f\in R[a,b]$，则 $f$ 在 $[a,b]$ 上有界。 

$$
\int_a^b f(x)dx=A\iff \forall\varepsilon>0,\exists\delta>0,\lambda(T)<\delta\Rightarrow\left|\sum_{i=1}^n f(\xi_i)\Delta x_i-A\right|<\varepsilon.
$$

**证明与说明**

记积分为 $I$。由定义取 $\varepsilon=1$，存在 $\delta>0$，只要分割满足 $\lambda(T)<\delta$，任意取点都有 

$$
\left|\sum_i f(\xi_i)\Delta x_i-I\right|<1,\qquad\left|\sum_i f(\xi_i)\Delta x_i\right|<|I|+1.
$$

 若无界，可取 $|f(x_n)|>n$，由 Bolzano–Weierstrass 定理抽出收敛子列，其极限附近无界。固定一个满足条件的分割，至少有一个小区间上无界，记为第一段。固定其他取点，令 $B=\sum_{i=2}^n f(\xi_i)\Delta x_i$。任给 $M>0$，选第一段内的 $x^*$ 使 $|f(x^*)|>(|B|+M)/\Delta x_1$，则 

$$
|f(x^*)\Delta x_1+B|\ge |f(x^*)|\Delta x_1-|B|>M,
$$

 与上界矛盾。

有界并不充分，反例见第447题。无界函数的瑕积分和无穷区间上的积分属于反常积分。

## 451　函数的平均值

[第 362 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-362)、[第 363 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-363)

如何把可积函数的平均值理解为加权平均的极限？

**手写答案与核对**

令 $\lambda_i=\Delta x_i/(b-a)>0$，则 $\sum_i\lambda_i=1$。因此 

$$
\bar f=\frac1{b-a}\int_a^b f(x)\,dx=\lim_{\lambda(T)\to0}\sum_i\lambda_i f(\xi_i).
$$

 以此平均值为高的矩形与曲线下方的代数面积相同。

积分是连续意义下的求和。

## 452　可积的充要条件与上下和

[第 363 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-363)、[第 364 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-364)

设 $f$ 有界，$I_i=[x_{i-1},x_i]$，$\omega_i=\sup_{I_i}f-\inf_{I_i}f$。写出振幅判据及其与上下积分的关系。

**证明与说明**

可积当且仅当 $\lim_{\lambda(T)\to0}\sum_i\omega_i\Delta x_i=0$。上和与下和分别为 

$$
S=\sum_i(\sup_{I_i} f)\Delta x_i,\qquad s=\sum_i(\inf_{I_i} f)\Delta x_i.
$$

 因 $S-s=\sum_i\omega_i\Delta x_i$，判据等价于 $\lim S=\lim s$，即上积分等于下积分。

第363页由两组取点的积分和之差引出判据，第364页推导等价形式。

## 453　定理1　连续函数可积

[第 364 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-364)、[第 365 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-365)

证明 $C[a,b]\subseteq R[a,b]$。

**证明与说明**

由 Cantor 定理，$f$ 一致连续。给定 $\varepsilon>0$，取相应的 $\delta>0$。若 $\lambda(T)<\delta$，同一小区间内任意两点 $u,v$ 都满足 $|f(u)-f(v)|<\varepsilon$。于是 

$$
0\le\sum_i\omega_i\Delta x_i\le(b-a)\varepsilon.
$$

 由振幅判据得证。

可导、连续、可积三类函数满足 $D[a,b]\subseteq C[a,b]\subseteq R[a,b]$。

## 454　定理2　单调函数可积

[第 365 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-365)、[第 366 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-366)

证明闭区间上的单调函数可积。

**证明与说明**

不妨设 $f$ 单调递增。由端点给出上下确界，故 

$$
\sum_i\omega_i\Delta x_i=\sum_i[f(x_i)-f(x_{i-1})]\Delta x_i\le\lambda(T)[f(b)-f(a)].
$$

 非常值时取 $\delta=\varepsilon/[f(b)-f(a)]$ 即可。常值时振幅恒为零。

## 455　定理3　有限个间断点

[第 366 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-366)

若 $f$ 在 $[a,b]$ 有界且仅有有限个间断点，证明 $f$ 可积。

**证明与说明**

原页以唯一间断点为 $b$ 的情形说明。设 $|f|\le M$，$M>0$。末段贡献 $\omega_n\Delta x_n\le2M\lambda(T)$，当 $\lambda(T)<\varepsilon/(4M)$ 时小于 $\varepsilon/2$。其余部分用连续性控制。严格地说，可先固定 $b$ 的一个足够短的邻域，将与它相交的小区间一并按 $2M$ 估计，补集上用一致连续性。有限多个间断点同理。

页末关于“至多可数个间断点”的双向箭头需更正。这是有界函数可积的充分条件，充要条件是间断点集的测度为零。

## 456　有限点改值

[第 366 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-366)、[第 367 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-367)

在有限个点改变函数值会影响 Riemann 可积性或积分值吗？

**证明与说明**

不会。原页给出结论，未另写证明。

## 457　定积分的线性性质

[第 367 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-367)

设 $f,g\in R[a,b]$，$\alpha,\beta\in\mathbb R$。证明 $\alpha f+\beta g$ 可积并写出积分公式。

**证明与说明**

对同一小区间内两点的函数值作差，用三角不等式得 $\omega_i^{\alpha f+\beta g}\le|\alpha|\omega_i^f+|\beta|\omega_i^g$。乘以 $\Delta x_i$ 求和取极限即得可积性。将积分和拆成两项再取极限，得 

$$
\int_a^b(\alpha f+\beta g)\,dx=\alpha\int_a^b f\,dx+\beta\int_a^b g\,dx.
$$

## 458　乘积的可积性

[第 368 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-368)

证明 $f,g\in R[a,b]\Rightarrow fg\in R[a,b]$。

**证明与说明**

取共同上界 $|f|,|g|\le M$。同一小区间内 

$$
|f(u)g(u)-f(v)g(v)|\le |f(u)||g(u)-g(v)|+|g(v)||f(u)-f(v)|.
$$

 故 $\omega_i^{fg}\le M(\omega_i^g+\omega_i^f)$，由振幅判据得证。

## 459　积分对区间的可加性

[第 368 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-368)

设 $f\in R[a,b]$，$a<c<b$。写出子区间上的可积性和积分关系。

**证明与说明**

$f\in R[a,c]$ 且 $f\in R[c,b]$，并且 

$$
\int_a^b f(x)\,dx=\int_a^c f(x)\,dx+\int_c^b f(x)\,dx.
$$

 原页将证明留作阅读。

定积分值与积分变量的名称无关，交换上下限时变号。

## 460　奇偶函数在对称区间的积分

[第 369 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-369)、[第 370 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-370)

设 $f\in R[-a,a]$。分别求奇函数和偶函数的对称区间积分。

**证明与说明**

在零点拆开积分，将 $[0,a]$ 上的分割及取点关于原点对称到 $[-a,0]$，对应小段等长。于是 

$$
\int_{-a}^a f(x)\,dx=\lim_{\lambda(T)\to0}\sum_i[f(-\xi_i)+f(\xi_i)]\Delta x_i.
$$

 奇函数两项抵消，积分为零。偶函数两项相等，积分为 $2\int_0^a f(x)\,dx$。

## 461　周期函数的积分

[第 370 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-370)

设可积函数 $f$ 的周期为 $T>0$。证明 $\int_a^{a+T}f(x)\,dx=\int_0^T f(x)\,dx$。

**证明与说明**

将 $[0,a]$ 上的分割及取点平移 $T$，由 $f(\xi_i+T)=f(\xi_i)$，得 $\int_T^{a+T}f=\int_0^a f$。用区间可加性，

$$
\int_a^{a+T}f=-\int_0^a f+\int_0^T f+\int_T^{a+T}f=\int_0^T f.
$$

## 462　例　一个周期上的正弦积分

[第 370 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-370)

求 $\int_0^{2\pi}\sin x\,dx$。

**手写答案与核对**

由周期性改为 $\int_{-\pi}^{\pi}\sin x\,dx$，再由奇性得零。

## 463　整周期积分

[第 371 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-371)

若 $f$ 可积且以 $T$ 为周期，求 $n$ 个周期的积分。

**证明与说明**

将区间分为 $n$ 段，每段长 $T$，得 $\int_0^{nT}f(x)\,dx=n\int_0^T f(x)\,dx$，其中 $n\in\mathbb N^*$。

## 464　比较定理

[第 371 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-371)

若 $a<b$，$f,g\in R[a,b]$，且 $f(x)\le g(x)$，证明 $\int_a^b f(x)\,dx\le\int_a^b g(x)\,dx$。

**证明与说明**

同一分割、相同取点下 $\sum_i f(\xi_i)\Delta x_i\le\sum_i g(\xi_i)\Delta x_i$。令 $\lambda(T)\to0$ 即得。

逆命题不成立。函数图像可以交叉。

## 465　例1　比较指数函数积分

[第 371 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-371)

比较原页所写的 $\int_0^1 e^x\,dx$ 与 $\int_0^1 e^x\,dx$。

**手写答案与核对**

原页标为 $\ge$，按所写两式相等。

需核对第371页例1右侧指数是否漏写了其他符号。两侧均可读作 $x$。

## 466　例2　比较对数与有理函数的积分

[第 371 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-371)

比较 $\int_0^1\ln(1+x)\,dx$ 与 $\int_0^1\frac{x}{x+1}\,dx$。

原页只列出两式。

## 467　例3　积分估值

[第 372 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-372)

设 $f\in R[a,b]$，且 $m\le f(x)\le M$。估计积分。

**手写答案与核对**

与常值函数比较，

$$
m(b-a)=\int_a^b m\,dx\le\int_a^b f(x)\,dx\le\int_a^b M\,dx=M(b-a).
$$

## 468　例4　三个定积分的大小

[第 372 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-372)

比较 

$$
I_1=\int_{-1/2}^{1/2}\frac{1+x}{e^x}\,dx,\quad I_2=\int_{-1/2}^{1/2}\frac{(1+x)^2}{1+x^2}\,dx,
$$



$$
I_3=\int_{-1/2}^{1/2}\frac{x^2}{\ln(1+x^2)}\,dx.
$$

**手写答案与核对**

由 $e^x\ge1+x$、$\ln(1+x^2)\le x^2$，第一式被积函数不超过 1，第三式不小于 1，非零处均为严格不等式。第二式中 $2x/(1+x^2)$ 是奇函数，故 $I_2=1$。于是 $I_3>I_2>I_1$。

第三式在 $x=0$ 处按极限补为 1。

## 469　例5　左矩形与梯形估计

[第 372 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-372)、[第 373 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-373)

设 $f$ 在 $[a,b]$ 二阶可导，$f'>0,\ f''>0$。证明 

$$
f(a)(b-a)\le\int_a^b f(x)\,dx\le\frac{f(a)+f(b)}2(b-a).
$$

**手写答案与核对**

递增性给出 $f(x)\ge f(a)$，积分即得左端。凸性说明图像在端点连线下方，即 

$$
f(x)\le f(a)+\frac{f(b)-f(a)}{b-a}(x-a).
$$

 两侧积分得右端。

## 470　矩形公式与复化梯形公式

[第 373 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-373)

写出左、右、中矩形公式和梯形公式，如何复化梯形公式？

**手写答案与核对**

令 $h=b-a$。三种矩形公式依次用 $hf(a),hf(b),hf((a+b)/2)$ 近似积分，梯形公式用 $h[f(a)+f(b)]/2$。令 $x_i=a+ih/n$，各段分别用梯形公式再相加，得到 

$$
\int_a^b f(x)\,dx\approx\frac h{2n}\sum_{i=1}^n[f(x_{i-1})+f(x_i)].
$$

## 471　Lagrange 插值与辛普森公式

[第 373 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-373)、[第 374 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-374)

用过两端点与中点的抛物线近似 $f$，写出相应求积公式。

**手写答案与核对**

设 $c=(a+b)/2$，插值多项式为 

$$
P(x)=\sum_{u\in\{a,c,b\}}f(u)\prod_{v\in\{a,c,b\},\,v\ne u}\frac{x-v}{u-v}.
$$

 用 $P$ 代替 $f$ 积分，得 

$$
\int_a^b f(x)\,dx\approx\frac{b-a}{6}[f(a)+4f(c)+f(b)].
$$

## 472　练习　编程近似计算

[第 374 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-374)

用 1000 等分近似计算 $\int_0^1 e^{x^2}\,dx$。

**手写答案与核对**

原页列出右端点和 $\frac1{1000}\sum_{i=1}^{1000}\exp((i/1000)^2)$。

有限和为近似值。

## 473　例5　Cauchy–Schwarz 不等式

[第 374 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-374)

设 $f,g\in R[a,b]$。证明 

$$
\left(\int_a^b fg\,dx\right)^2\le\int_a^b f^2\,dx\int_a^b g^2\,dx.
$$

**证明与说明**

对任意实数 $t$，$\int_a^b(f+tg)^2dx\ge0$。展开得 $A+2Bt+Ct^2\ge0$，其中 $A=\int_a^b f^2,\ B=\int_a^b fg,\ C=\int_a^b g^2$。若 $C>0$，则判别式 $4B^2-4AC\le0$。若 $C=0$，则 $B=0$。

同理对 $\sum_i(a_i+tb_i)^2$ 作判别式估计，可得 $(\sum_i a_ib_i)^2\le\sum_i a_i^2\sum_i b_i^2$。

## 474　绝对可积性

[第 375 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-375)

若 $f\in R[a,b]$，证明 $|f|$ 可积且 $\left|\int_a^b f(x)\,dx\right|\le\int_a^b|f(x)|\,dx$。逆命题是否成立？

**证明与说明**

由 $||f(u)|-|f(v)||\le|f(u)-f(v)|$，得 $\omega_i^{|f|}\le\omega_i^f$，故 $|f|$ 可积。在 $\left|\sum_i f(\xi_i)\Delta x_i\right|\le\sum_i |f(\xi_i)|\Delta x_i$ 中取极限即得结论。

逆命题不成立。取 $f$ 在有理点为 1，无理点为 $-1$，则 $|f|\equiv1$ 而 $f$ 不可积。

## 475　例1　含正弦幂的积分极限

[第 375 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-375)、[第 376 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-376)

证明 $\lim_{n\to\infty}\int_0^{\pi/4}\sin(nx)\sin^n x\,dx=0$。

**手写答案与核对**

区间内 $|\sin(nx)\sin^n x|\le(\sqrt2/2)^n$，故积分的绝对值不超过 $\frac\pi4(\sqrt2/2)^n\to0$。由夹逼原理即得。

极限号与积分号不能随意交换。

## 476　非负连续函数的严格正性

[第 376 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-376)

设 $f\in C[a,b]$，$f\ge0$ 且不恒为零，证明 $\int_a^b f(x)\,dx>0$。

**证明与说明**

取内点 $x_0$ 使 $f(x_0)>0$。由连续函数的保号性，可取 $0<\delta<\min\{b-x_0,x_0-a\}$，使邻域内 $f(x)>f(x_0)/2$。两侧积分非负，中间一段至少为 $2\delta f(x_0)/2>0$。

故非负连续函数积分为零则恒为零。特别地，连续函数满足 $\int_a^b(f(x)-C)^2dx=0$ 则 $f\equiv C$。

## 477　严格比较定理

[第 377 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-377)

若 $f,g\in C[a,b]$，$f\ge g$ 且不恒等，比较积分。

**证明与说明**

对非负且不恒为零的连续函数 $f-g$ 应用上页结论，得 $\int_a^b f(x)\,dx>\int_a^b g(x)\,dx$。

## 478　积分第一中值定理

[第 377 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-377)、[第 378 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-378)

设 $f\in C[a,b]$，$g\in R[a,b]$ 且不变号。证明存在 $\xi\in[a,b]$ 使 

$$
\int_a^b f(x)g(x)\,dx=f(\xi)\int_a^b g(x)\,dx.
$$

**证明与说明**

不妨设 $g\ge0$。设 $m,M$ 为 $f$ 的最小值和最大值。将 $m\le f\le M$ 乘 $g$ 再积分，记 $G=\int_a^b g$，得 $mG\le\int_a^b fg\le MG$。若 $G=0$，任取 $\xi$ 即可。若 $G>0$，比值 $\int_a^b fg/G$ 在 $m,M$ 之间，由介值定理可取到。

## 479　积分中值定理的简化形式

[第 378 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-378)、[第 379 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-379)

设 $f\in C[a,b]$，证明存在 $\xi\in[a,b]$ 使 $\int_a^b f(x)\,dx=f(\xi)(b-a)$。

**证明与说明**

在积分第一中值定理中取 $g\equiv1$ 即得。函数在 $\xi$ 处的值就是区间上的平均值。

第378页还指出可取 $\xi\in(a,b)$，第379页将这一步证明留作阅读。

## 480　例1　积分中值定理与 Rolle 定理

[第 380 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-380)

设 $f$ 在 $[0,1]$ 上可导，且 $\int_{2/3}^1 f(x)\,dx=\frac13 f(0)$。证明存在 $\xi\in(0,1)$ 使 $f'(\xi)=0$。

**手写答案与核对**

由积分中值定理，存在 $\eta\in[2/3,1]$ 使 $\int_{2/3}^1 f(x)\,dx=f(\eta)/3$。故 $f(\eta)=f(0)$。在 $[0,\eta]$ 上用 Rolle 定理即得。

## 481　例2　构造辅助函数

[第 380 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-380)

设 $f$ 在 $[0,\pi/2]$ 可导且 $\int_0^{\pi/2}f(x)\cos x\,dx=0$。证明存在 $\xi\in(0,\pi/2)$ 使 $f'(\xi)=f(\xi)\tan\xi$。

**手写答案与核对**

令 $F(x)=f(x)\cos x$。由积分中值定理的内点形式，存在 $\eta\in(0,\pi/2)$ 使 $F(\eta)=0=F(\pi/2)$。由 Rolle 定理，某 $\xi\in(\eta,\pi/2)$ 满足 $f'(\xi)\cos\xi-f(\xi)\sin\xi=0$，即得。

蓝笔中途写成 $\pi/4$，这里按题干的 $\pi/2$ 统一。旁注从 $f'=f\tan x$ 分离变量推得 $f(x)\cos x=C$，提示辅助函数的构造。

## 482　例3　移动区间上的积分极限

[第 381 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-381)

证明 $\lim_{n\to\infty}\int_n^{n+\pi}\frac{\sin x}{x}\,dx=0$。

**手写答案与核对**

由积分中值定理，存在 $n\le\xi\le n+\pi$，使 

$$
\left|\int_n^{n+\pi}\frac{\sin x}x\,dx\right|=\pi\left|\frac{\sin\xi}\xi\right|\le\frac\pi\xi\le\frac\pi n.
$$

 用夹逼原理即得。

## 483　例4　细杆的质心

[第 381 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-381)

细杆位于 $[a,b]$，线密度为 $\rho(x)$，求质心坐标 $\bar x$。

**手写答案与核对**

总质量 $m=\int_a^b\rho(x)\,dx>0$。分割细杆，各段质量近似为 $\rho(\xi_i)\Delta x_i$，对原点的静矩和为 $\sum_i\xi_i\rho(\xi_i)\Delta x_i$。令分割的模趋于零，得 

$$
m\bar x=\int_a^b x\rho(x)\,dx,\qquad\bar x=\frac{\int_a^b x\rho(x)\,dx}{\int_a^b\rho(x)\,dx}.
$$

[返回题库目录](README.md)
