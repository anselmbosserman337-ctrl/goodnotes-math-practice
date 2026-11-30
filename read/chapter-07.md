# 极限存在的充分条件

[返回题库目录](README.md)

## 066　夹逼原理

[第 79 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-79)

若充分大的 $n$ 满足 $a_n\le b_n\le c_n$，且 $a_n\to A$、$c_n\to A$，证明 $b_n\to A$。

<details>
<summary>展开证明</summary>

给定 $\varepsilon>0$，由两端数列收敛，充分大的 $n$ 同时满足


$$
A-\varepsilon<a_n\le b_n\le c_n<A+\varepsilon.
$$


故 $|b_n-A|<\varepsilon$，即 $b_n\to A$。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

## 067　例1：夹逼原理

[第 79 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-79)

用夹逼原理求极限


$$
\lim_{n\to\infty}\frac{\sin n}{n}.
$$



## 068　例2

[第 79 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-79)、[第 80 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-80)

设 $a>1$。求


$$
\lim_{n\to\infty}\frac{a^n}{n!}.
$$



## 069　例3

[第 80 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-80)

求极限


$$
\lim_{n\to\infty}\left(\frac1{n^2+1}+\frac2{n^2+2}+\cdots+\frac n{n^2+n}\right).
$$



## 070　单调有界定理

[第 81 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-81)

证明：单调递增且有上界的实数列收敛，其极限等于全体数列项的上确界；说明递减情形。

<details>
<summary>展开证明</summary>

令 $A=\sup\{a_n:n\in\mathbb N^*\}$。对任意 $\varepsilon>0$，由上确界定义，存在某项 $a_N>A-\varepsilon$。由单调性，$n\ge N$ 时


$$
A-\varepsilon<a_N\le a_n\le A<A+\varepsilon,
$$


因此 $a_n\to A$。若数列递减且有下界，对 $-a_n$ 使用已证结论，即得原数列收敛于其下确界。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

## 071　例1：单调有界原理

[第 81 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-81)、[第 82 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-82)

设 $a>0$。证明


$$
\lim_{n\to\infty}\frac{a^n}{n!}=0.
$$



## 072　例2

[第 82 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-82)、[第 83 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-83)、[第 84 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-84)、[第 85 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-85)

证明数列 $\left\{(1+\frac1n)^n\right\}$ 的极限存在。

<details>
<summary>展开证明</summary>

记 $a_n=(1+1/n)^n$。将 $n$ 个 $1+1/n$ 与一个 $1$ 代入算术—几何平均不等式，因各数不全相等，得


$$
a_n^{1/(n+1)}<\frac{n(1+1/n)+1}{n+1}=1+\frac1{n+1}.
$$


所以 $a_n<a_{n+1}$。又由二项式展开，


$$
a_n=\sum_{k=0}^n\binom nk n^{-k}\le\sum_{k=0}^n\frac1{k!}<2+\sum_{k=2}^{\infty}\frac1{2^{k-1}}=3.
$$


于是 $a_n$ 单调有界，极限存在，记为 $e$。
补充笔记第84–85页的另一侧逼近：令 $b_n=(1+1/n)^{n+1}$。将 $n+1$ 个 $n/(n+1)$ 与一个 $1$ 使用同一不等式，得到


$$
\left(\frac n{n+1}\right)^{n+1}<\left(\frac{n+1}{n+2}\right)^{n+2},
$$


取倒数即 $b_n>b_{n+1}$。同时 $b_n=a_n(1+1/n)\to e$。因此对所有 $n$，


$$
a_n<e<b_n,\qquad e=\sup_n a_n=\inf_n b_n.
$$


前后两个严格不等号也可由两列的严格单调性及其共同极限得到。

</details>

证明按原笔记思路整理并补齐步骤；可展开原页核对。

## 073　旁证：算术—几何平均不等式

[第 83 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-83)

设 $b_1,b_2,\ldots,b_n>0$。证明


$$
\sqrt[n]{b_1b_2\cdots b_n}\le\frac{b_1+b_2+\cdots+b_n}{n}.
$$



## 074　例3

[第 86 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-86)、[第 87 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-87)

设


$$
a_n=1+\frac12+\cdots+\frac1n-\ln n.
$$


证明 $\lim_{n\to\infty}a_n$ 存在。

## 075　例4

[第 87 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-87)

证明数列


$$
a_n=1+\frac1{2^2}+\frac1{3^2}+\cdots+\frac1{n^2}
$$


收敛。

## 076　例5

[第 88 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-88)

设 $\{a_n\}$ 单调递增且无上界。证明 $\lim_{n\to\infty}a_n=+\infty$。

## 077　补充：单调数列与算术平均

[第 88 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-88)、[第 89 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-89)

设 $\{a_n\}$ 单调，且


$$
\lim_{n\to\infty}\frac{a_1+a_2+\cdots+a_n}{n}=A\in\mathbb R.
$$


证明 $\lim_{n\to\infty}a_n=A$。

## 078　例6

[第 89 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-89)

证明调和和数列


$$
a_n=1+\frac12+\cdots+\frac1n
$$


发散，并证明 $a_n\to+\infty$。

## 079　例7

[第 89 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-89)、[第 90 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-90)、[第 91 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-91)

设 $p\in\mathbb R$，


$$
a_n=\frac1{1^p}+\frac1{2^p}+\cdots+\frac1{n^p}.
$$


证明 $\{a_n\}$ 收敛当且仅当 $p>1$。

## 080　例8

[第 91 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-91)、[第 92 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-92)

设 $a_1=2$，$a_{n+1}=2+\frac1{a_n}$。证明 $\lim_{n\to\infty}a_n$ 存在，并求其值。

## 081　例9

[第 93 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-93)、[第 94 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-94)

设 $a_1>0$、$a>0$，且


$$
a_{n+1}=\frac12\left(a_n+\frac a{a_n}\right).
$$


证明 $\lim_{n\to\infty}a_n$ 存在，并求其值。

[返回题库目录](README.md)
