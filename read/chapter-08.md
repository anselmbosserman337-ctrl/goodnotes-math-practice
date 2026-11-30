# 实数系基本定理

[返回题库目录](README.md)

## 082　闭区间套定理

[第 95 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-95)、[第 96 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-96)

设闭区间列 $I_n=[a_n,b_n]$ 满足 $I_{n+1}\subseteq I_n$，且 $b_n-a_n\to0$。证明存在唯一 $\xi$ 属于所有 $I_n$。

<details>
<summary>展开证明</summary>

由区间嵌套，$a_n$ 单调递增且被 $b_1$ 控制，$b_n$ 单调递减且被 $a_1$ 控制。因此存在 $a_n\to A$、$b_n\to B$。由区间长度趋零，$B-A=0$，记共同极限为 $\xi$。
固定 $n$，对 $m\ge n$ 有 $a_n\le a_m\le b_m\le b_n$。令 $m\to\infty$，得 $a_n\le\xi\le b_n$，故 $\xi\in\bigcap_n I_n$。
若 $\eta$ 也属于全部区间，则 $|\xi-\eta|\le b_n-a_n$ 对每个 $n$ 成立，令 $n\to\infty$ 得 $\eta=\xi$。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

## 083　例1：单调函数的不动点

[第 97 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-97)、[第 98 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-98)

设 $f$ 在 $[a,b]$ 上单调递增，且 $f(a)>a$、$f(b)<b$。证明存在 $\xi\in(a,b)$，使得 $f(\xi)=\xi$。

<details>
<summary>展开证明</summary>

从 $[a_1,b_1]=[a,b]$ 开始二分。若中点 $m$ 满足 $f(m)=m$，结论已得；若 $f(m)>m$，用 $m$ 替换左端点；若 $f(m)<m$，用 $m$ 替换右端点。
若始终未得到等号，便有嵌套区间 $[a_n,b_n]$，满足 $f(a_n)>a_n$、$f(b_n)<b_n$，长度趋零。由闭区间套定理，它们有公共点 $\xi$。单调性给出


$$
a_n<f(a_n)\le f(\xi)\le f(b_n)<b_n.
$$


令 $n\to\infty$，夹逼得 $f(\xi)=\xi$。原端点不满足等号，故 $\xi\in(a,b)$。这不需要假设函数连续。

</details>

证明按原笔记思路整理并补齐步骤；可展开原页核对。

## 084　Bolzano–Weierstrass 定理

[第 98 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-98)、[第 99 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-99)

证明：每个有界实数列都有收敛子数列。

<details>
<summary>展开证明</summary>

设所有数列项均在 $[c_1,d_1]$ 中。将区间二等分，其中至少一个闭半区间含有无穷多个数列项，取为 $[c_2,d_2]$。反复二分，得到嵌套闭区间 $[c_k,d_k]$，每个都含无穷多项，长度为 $(d_1-c_1)/2^{k-1}$。
由闭区间套定理，它们有唯一公共点 $\xi$。在第 $k$ 个区间内选取 $a_{n_k}$，且令 $n_k>n_{k-1}$；无穷多项的条件保证此选择总能完成。于是


$$
|a_{n_k}-\xi|\le d_k-c_k\to0,
$$


故 $a_{n_k}\to\xi$。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

## 085　例1：共同子列

[第 99 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-99)、[第 100 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-100)

设 $\{a_n\}$、$\{b_n\}$ 都是有界数列。证明存在同一个严格递增的正整数指标序列 $\{n_k\}$，使得


$$
\lim_{k\to\infty}a_{n_k}\quad\text{与}\quad\lim_{k\to\infty}b_{n_k}
$$


都存在。

## 086　例2

[第 100 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-100)

设 $\{a_n\}$ 有界且发散。证明它存在两个收敛子数列，且两者的极限不同。

## 087　作业

[第 100 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-100)、[第 101 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-101)

设 $\{a_n\}$ 无界，但 $|a_n|$ 不趋于 $+\infty$。证明它有两个子数列，其中一个收敛，另一个是无穷大量。

[返回题库目录](README.md)
