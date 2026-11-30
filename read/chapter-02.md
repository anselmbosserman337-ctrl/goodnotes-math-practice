# 集合

[返回题库目录](README.md)

## 003　例1

[第 8 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-8)

设 $A_n=[2+\frac1n,\,4+\frac1n]$，$n\in\mathbb N^*$。求


$$
\bigcup_{n=1}^{\infty}A_n,\qquad \bigcap_{n=1}^{\infty}A_n.
$$



## 004　例2

[第 8 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-8)

设 $A_n=(0,\frac1n)$，$n\in\mathbb N^*$。求 $\displaystyle\bigcap_{n=1}^{\infty}A_n$。

## 005　例3

[第 8 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-8)

设 $A_n=[1-\frac1n,\,2+\frac1n]$，$n\in\mathbb N^*$。求


$$
\bigcup_{n=1}^{\infty}A_n,\qquad \bigcap_{n=1}^{\infty}A_n.
$$



## 006　例4

[第 8 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-8)

设 $A_n=[1,\,2+\frac1n)$，$n\in\mathbb N^*$。求


$$
\bigcup_{n=1}^{\infty}A_n,\qquad \bigcap_{n=1}^{\infty}A_n.
$$



## 007　例1：德摩根公式

[第 10 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-10)、[第 11 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-11)、[第 12 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-12)、[第 13 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-13)

设 $\Omega$ 为全集，补集均相对于 $\Omega$ 而言。证明：


$$
(A\cup B)^c=A^c\cap B^c,\qquad (A\cap B)^c=A^c\cup B^c;
$$




$$
\left(\bigcup_{n=1}^{\infty}A_n\right)^c=\bigcap_{n=1}^{\infty}A_n^c,\qquad
\left(\bigcap_{n=1}^{\infty}A_n\right)^c=\bigcup_{n=1}^{\infty}A_n^c.
$$



<details>
<summary>展开证明</summary>

对任意 $x$，


$$
x\in(A\cup B)^c\iff x\notin A\text{ 且 }x\notin B\iff x\in A^c\cap B^c.
$$


同理，$x\notin A\cap B$ 等价于 $x\notin A$ 或 $x\notin B$，得到第二式。可数版本仅将量词替换为：


$$
x\notin\bigcup_nA_n\iff\forall n,\ x\notin A_n;\qquad x\notin\bigcap_nA_n\iff\exists n,\ x\notin A_n.
$$


逐点等价即证明了四个集合恒等式。

</details>

证明按原笔记思路整理并补齐步骤；可展开原页核对。

## 008　例2

[第 13 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-13)、[第 14 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-14)

设


$$
A_n=\left\{(x,y,z)\in\mathbb R^3:\ |3x|^n+|8y|^n+|z|^n<1\right\},\qquad n\in\mathbb N^*,
$$




$$
A=\bigcup_{n=1}^{\infty}A_n.
$$


求集合 $A$ 及其所表示的空间区域的体积。

[返回题库目录](README.md)
