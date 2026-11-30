# 柯西收敛准则

[返回题库目录](README.md)

## 088　数列的 Cauchy 收敛准则

[第 101 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-101)、[第 102 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-102)

证明实数列 $\{a_n\}$ 收敛，当且仅当


$$
\forall\varepsilon>0,\ \exists N,\ \forall n,m>N,\ |a_n-a_m|<\varepsilon.
$$



<details>
<summary>展开证明</summary>

必要性：设 $a_n\to A$。充分大的 $n,m$ 使 $|a_n-A|<\varepsilon/2$、$|a_m-A|<\varepsilon/2$，从而 $|a_n-a_m|<\varepsilon$。
充分性：先取 $\varepsilon=1$，固定某个 $m>N$，得 $n>N$ 时 $|a_n|\le1+|a_m|$。再将有限个前项并入，知 $\{a_n\}$ 有界。由 B–W 定理可取收敛子列 $a_{n_k}\to A$。
给定 $\varepsilon>0$，选 $N$ 使 $n,m>N$ 时 $|a_n-a_m|<\varepsilon/2$，再选 $k$ 使 $n_k>N$ 且 $|a_{n_k}-A|<\varepsilon/2$。则每个 $n>N$ 都满足


$$
|a_n-A|\le|a_n-a_{n_k}|+|a_{n_k}-A|<\varepsilon.
$$


因此原数列收敛于 $A$。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

## 089　例1

[第 103 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-103)

用柯西收敛准则证明数列


$$
a_n=1+\frac1{2^2}+\frac1{3^2}+\cdots+\frac1{n^2}
$$


收敛。

## 090　例2

[第 104 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-104)

证明数列


$$
a_n=1-\frac12+\frac13-\frac14+\cdots+\frac{(-1)^{n-1}}n
$$


收敛。

## 091　例3

[第 104 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-104)、[第 105 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-105)

设 $q\in(0,1)$，数列 $\{a_n\}$ 满足


$$
|a_{n+1}-a_n|\le q|a_n-a_{n-1}|.
$$


证明 $\{a_n\}$ 收敛。

## 092　例4

[第 106 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-106)

用柯西收敛准则证明数列


$$
a_n=1+\frac12+\cdots+\frac1n
$$


发散。

## 093　例5：量词次序

[第 106 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-106)、[第 107 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-107)

下列两种说法是否等价？请证明或举出反例。
（1）$\forall\varepsilon>0,\ \exists N\in\mathbb N^*,\ \forall n>N,\ \forall p\in\mathbb N^*,\ |a_{n+p}-a_n|<\varepsilon$。
（2）$\forall p\in\mathbb N^*,\ \lim_{n\to\infty}(a_{n+p}-a_n)=0$。

## 094　由 Cauchy 准则证明确界存在

[第 107 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-107)、[第 108 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-108)

利用 Cauchy 收敛准则证明：非空且有上界的实数集 $E$ 存在上确界。

<details>
<summary>展开证明</summary>

取 $b_1$ 为 $E$ 的上界，$a_1$ 不是上界，且 $a_1<b_1$。将 $[a_1,b_1]$ 二分；中点若是上界就用它替换右端点，否则替换左端点。由此得嵌套区间 $[a_n,b_n]$，其中 $a_n$ 始终不是上界、$b_n$ 始终是上界，且


$$
b_n-a_n=\frac{b_1-a_1}{2^{n-1}}\to0.
$$


对 $p\ge1$，$|b_{n+p}-b_n|\le b_n-a_n$，故 $\{b_n\}$ 是 Cauchy 列，设 $b_n\to\xi$。由长度趋零也有 $a_n\to\xi$。
对一切 $x\in E$，$x\le b_n$，令 $n\to\infty$ 得 $x\le\xi$，故 $\xi$ 是上界。给定 $\varepsilon>0$，选 $n$ 使 $a_n>\xi-\varepsilon$。由于 $a_n$ 不是上界，存在 $x\in E$ 使 $x>a_n>\xi-\varepsilon$。因此任何小于 $\xi$ 的数都不是上界，$\xi=\sup E$。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

[返回题库目录](README.md)
