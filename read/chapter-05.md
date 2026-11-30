# 数列极限

[返回题库目录](README.md)

## 032　例1

[第 48 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-48)

用数列极限的定义证明


$$
\lim_{n\to\infty}\frac1n=0.
$$



## 033　例2

[第 48 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-48)、[第 49 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-49)

设 $0<|q|<1$。用数列极限的定义证明


$$
\lim_{n\to\infty}q^n=0.
$$



## 034　例3

[第 49 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-49)、[第 50 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-50)

用数列极限的定义证明


$$
\lim_{n\to\infty}\frac{2n^2+1}{3n^2+1}=\frac23.
$$



## 035　例4

[第 50 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-50)

用数列极限的定义证明


$$
\lim_{n\to\infty}\frac{\sin n}{n}=0.
$$



## 036　例5

[第 51 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-51)、[第 52 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-52)

设 $a>1$。证明


$$
\lim_{n\to\infty}\sqrt[n]{a}=1.
$$



## 037　例6

[第 53 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-53)

证明


$$
\lim_{n\to\infty}\sqrt[n]{n}=1.
$$



## 038　例7

[第 53 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-53)、[第 54 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-54)

设 $a>1$。证明


$$
\lim_{n\to\infty}\frac{n^2}{a^n}=0.
$$



## 039　思考

[第 54 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-54)

设 $k>1$、$a>1$。证明


$$
\lim_{n\to\infty}\frac{n^k}{a^n}=0.
$$



## 040　例8：极限定义的等价性

[第 55 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-55)、[第 56 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-56)、[第 57 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-57)、[第 58 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-58)

下列说法中，哪些与 $\lim_{n\to\infty}a_n=A$ 等价？请证明或给出反例。下列未另行说明的 $n$ 均为正整数。
（1）$\forall\varepsilon>0,\ \exists N\in\mathbb N^*,\ \forall n\ge N,\ |a_n-A|<\varepsilon$。
（2）$\forall\varepsilon\in(0,1),\ \exists N\in\mathbb N^*,\ \forall n>N,\ |a_n-A|<\varepsilon$。
（3）$\forall\varepsilon>0,\ \exists N\in\mathbb N^*,\ \forall n>N,\ |a_n-A|<2\varepsilon$。
（4）$\forall\varepsilon>0,\ \exists N\in\mathbb N^*,\ \forall n>N,\ |a_n-A|\le\varepsilon^{2/3}$。
（5）$\forall\varepsilon>0,\ \exists N\in\mathbb N^*,\ \forall n>N,\ |a_n-A|\le\varepsilon$。
（6）对无穷多个 $\varepsilon>0$，存在 $N\in\mathbb N^*$，使得 $\forall n>N,\ |a_n-A|<\varepsilon$。
（7）$\forall\varepsilon>0,\ \exists N\in\mathbb N^*,\ \forall n>N,\ |a_n-A|<\frac\varepsilon n$。
（8）$\exists N\in\mathbb N^*,\ \forall n>N,\ |a_n-A|<\frac1n$。
（9）$\forall\varepsilon>0,\ \exists N\in\mathbb N^*,\ \forall n>N,\ |a_n-A|<\sqrt n\,\varepsilon$。
（10）$\forall k\in\mathbb N^*,\ \exists N\in\mathbb N^*,\ \forall n>N,\ |a_n-A|<\frac1{2^k}$。

## 041　数列极限的唯一性

[第 59 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-59)、[第 60 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-60)

若 $a_n\to A$、$a_n\to B$，证明 $A=B$。

<details>
<summary>展开证明</summary>

若 $A\ne B$，取 $\varepsilon=|A-B|/3>0$。由两次收敛定义，存在 $N_1,N_2$，使得 $n>\max(N_1,N_2)$ 时


$$
|a_n-A|<\varepsilon,\qquad|a_n-B|<\varepsilon.
$$


于是 $|A-B|\le|A-a_n|+|a_n-B|<2|A-B|/3$，矛盾。因此 $A=B$。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

## 042　收敛数列必有界

[第 60 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-60)

证明：若 $a_n\to A\in\mathbb R$，则 $\{a_n\}$ 有界。

<details>
<summary>展开证明</summary>

对 $\varepsilon=1$，存在正整数 $N$，使得 $n>N$ 时 $|a_n-A|<1$，从而 $|a_n|<|A|+1$。取


$$
M=\max\{|a_1|,\ldots,|a_N|,|A|+1\},
$$


便有对一切 $n$，$|a_n|\le M$。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

## 043　数列极限的保号性与保序性

[第 61 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-61)

证明：（1）若 $a_n\to A>B$，则充分大的 $n$ 满足 $a_n>B$；（2）若 $a_n\ge B$ 且 $a_n\to A$，则 $A\ge B$。

<details>
<summary>展开证明</summary>

（1）取 $\varepsilon=(A-B)/2$。充分大的 $n$ 满足 $|a_n-A|<\varepsilon$，于是


$$
a_n>A-\varepsilon=\frac{A+B}{2}>B.
$$


（2）若反而 $A<B$，由（1）的对应“小于”形式，充分大的 $n$ 满足 $a_n<B$，与条件矛盾。因此 $A\ge B$。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

## 044　例1

[第 61 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-61)、[第 62 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-62)

若 $\lim_{n\to\infty}a_n=A$，证明


$$
\lim_{n\to\infty}|a_n|=|A|.
$$



## 045　例2

[第 62 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-62)

若 $\lim_{n\to\infty}a_n=A$，证明


$$
\lim_{n\to\infty}a_n^2=A^2.
$$



## 046　例3

[第 63 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-63)

设 $\lim_{n\to\infty}a_n=A$，$a_n>0$、$A>0$。证明


$$
\lim_{n\to\infty}\sqrt{a_n}=\sqrt A.
$$



## 047　例4

[第 63 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-63)、[第 64 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-64)

若 $\lim_{n\to\infty}a_n=A$，证明


$$
\lim_{n\to\infty}e^{a_n}=e^A.
$$



## 048　例5

[第 64 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-64)

设 $\lim_{n\to\infty}a_n=A$，$a_n>0$、$A>0$。证明


$$
\lim_{n\to\infty}\ln a_n=\ln A.
$$



## 049　例6：算术平均

[第 65 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-65)

若 $\lim_{n\to\infty}a_n=A$，证明


$$
\lim_{n\to\infty}\frac{a_1+a_2+\cdots+a_n}{n}=A.
$$



## 050　算术平均的逆命题（笔记标注“反证”）

[第 66 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-66)

设 $\{a_n\}$ 单调，且


$$
\lim_{n\to\infty}\frac{a_1+a_2+\cdots+a_n}{n}=A.
$$


证明 $\lim_{n\to\infty}a_n=A$。

## 051　几何平均

[第 66 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-66)

设 $\lim_{n\to\infty}a_n=A$，$a_n>0$、$A>0$。证明


$$
\lim_{n\to\infty}\sqrt[n]{a_1a_2\cdots a_n}=A.
$$



## 052　数列极限的四则运算

[第 67 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-67)、[第 68 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-68)

设 $a_n\to A$、$b_n\to B$、$c\in\mathbb R$。证明


$$
ca_n\to cA,\quad a_n+b_n\to A+B,\quad a_nb_n\to AB,\quad \frac{a_n}{b_n}\to\frac AB\ (B\ne0).
$$



<details>
<summary>展开证明</summary>

常数倍由 $|ca_n-cA|=|c||a_n-A|$ 得到；$c=0$ 时显然。
加法由


$$
|(a_n+b_n)-(A+B)|\le|a_n-A|+|b_n-B|
$$


并分别把两项控制在 $\varepsilon/2$ 内得到。
乘法：由收敛数列有界，取 $M>0$ 使 $|b_n|\le M$。则


$$
|a_nb_n-AB|\le|b_n||a_n-A|+|A||b_n-B|\le M|a_n-A|+|A||b_n-B|\to0.
$$


除法：$B\ne0$ 时，由保号性，充分大的 $n$ 有 $|b_n|>|B|/2$。因此


$$
\left|\frac1{b_n}-\frac1B\right|=\frac{|b_n-B|}{|b_n||B|}\le\frac{2}{B^2}|b_n-B|\to0.
$$


再对 $a_n\cdot(1/b_n)$ 用乘法法则即得结论。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

## 053　例1

[第 69 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-69)

求极限


$$
\lim_{n\to\infty}\frac{2n^2+3n+1}{4n^2+5n-6}.
$$



## 054　例2

[第 69 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-69)

求极限


$$
\lim_{n\to\infty}\frac{5n^3+3n+1}{2n^2+4n+8}.
$$



## 055　例3

[第 69 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-69)

求极限


$$
\lim_{n\to\infty}\frac{2n^2+3n-1}{2\sqrt{n^4+n}+\sqrt{n^4-n}}.
$$



## 056　例4

[第 70 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-70)

设


$$
(1+\sqrt2)^n=A_n+B_n\sqrt2,\qquad A_n,B_n\in\mathbb N^*.
$$


证明上述表示的唯一性，并求 $\displaystyle\lim_{n\to\infty}\frac{A_n}{B_n}$。

## 057　有界量乘无穷小与无穷小的运算

[第 71 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-71)、[第 72 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-72)

证明：（1）若 $\{a_n\}$ 有界、$b_n\to0$，则 $a_nb_n\to0$；（2）两个无穷小的和、乘积仍为无穷小。

<details>
<summary>展开证明</summary>

（1）取 $M>0$ 使 $|a_n|\le M$，则 $|a_nb_n|\le M|b_n|\to0$。
（2）若 $a_n\to0$、$b_n\to0$，则 $|a_n+b_n|\le|a_n|+|b_n|\to0$。又收敛数列有界，故乘积结论可直接使用（1）。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

[返回题库目录](README.md)
