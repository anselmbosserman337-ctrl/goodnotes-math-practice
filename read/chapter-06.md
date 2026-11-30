# 子数列与无穷大量

[返回题库目录](README.md)

## 058　例1

[第 73 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-73)

证明：数列 $\{a_n\}$ 收敛于 $A$，当且仅当它的任意子数列均收敛于 $A$。

<details>
<summary>展开证明</summary>

若 $a_n\to A$，任给 $\varepsilon>0$ 可取 $N$，使 $n>N$ 时 $|a_n-A|<\varepsilon$。子列的严格递增正整数指标满足 $n_k\ge k$，故 $k>N$ 时 $|a_{n_k}-A|<\varepsilon$。所以任意子列收敛于 $A$。反过来，原数列本身就是它的一个子列，必要条件立即恢复原数列收敛。

</details>

证明按原笔记思路整理并补齐步骤；可展开原页核对。

## 059　反例：利用子列判定不收敛

[第 74 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-74)

利用子数列证明以下数列的极限不存在：


$$
\{(-1)^n\},\qquad \left\{\sin\frac{n\pi}{4}\right\}.
$$



## 060　例2及推广

[第 74 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-74)、[第 75 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-75)

证明


$$
\lim_{n\to\infty}a_n=A\iff
\lim_{n\to\infty}a_{2n}=A\ \text{且}\ \lim_{n\to\infty}a_{2n-1}=A.
$$


进一步证明：$a_n\to A$ 当且仅当 $a_{3n}$、$a_{3n+1}$、$a_{3n+2}$ 都趋于 $A$。

## 061　例3

[第 75 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-75)

设 $\{a_n\}$ 单调，$\{a_{n_k}\}$ 是其子数列，且 $\lim_{k\to\infty}a_{n_k}=A$。证明 $\lim_{n\to\infty}a_n=A$。

## 062　例1：无穷大量与无界数列

[第 76 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-76)

证明无穷大量数列必无界，并举例说明无界数列未必是无穷大量。

## 063　例2

[第 76 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-76)、[第 77 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-77)

设 $a_n\ne0$。证明


$$
\lim_{n\to\infty}\frac1{a_n}=0\iff
\lim_{n\to\infty}|a_n|=+\infty.
$$



## 064　例3

[第 77 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-77)

证明：无界数列存在一个子数列，该子数列是无穷大量。

## 065　例4

[第 77 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-77)、[第 78 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-78)

若 $\lim_{n\to\infty}a_n=+\infty$，证明


$$
\lim_{n\to\infty}\frac{a_1+a_2+\cdots+a_n}{n}=+\infty.
$$



[返回题库目录](README.md)
