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

第355–356页写定义与面积解释，第357–358页写负函数、Riemann/Lebesgue 对比及细杆质量模型。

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

## 450　可积函数性质（已写部分）

[第 360 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-360)

笔记开始讨论 Riemann 可积的必要条件、充分条件与充要条件，并写出积分值的 $\varepsilon$-$\delta$ 表述：

$$
\int_a^b f(x)dx=A\iff \forall\varepsilon>0,\exists\delta>0,\lambda(T)<\delta\Rightarrow\left|\sum_{i=1}^n f(\xi_i)\Delta x_i-A\right|<\varepsilon.
$$

同页写出必要条件：若 $f$ 在 $[a,b]$ 上 Riemann 可积，则 $f$ 在 $[a,b]$ 上有界。

> 需核对后续：第360页只写到“可积 $\Rightarrow$ 有界”，证明及其后的充分条件、充要条件尚未写入；本次不补写未出现的内容。

[返回题库目录](README.md)
