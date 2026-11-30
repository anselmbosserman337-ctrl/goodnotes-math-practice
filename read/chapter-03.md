# 有界性与确界

[返回题库目录](README.md)

## 009　例：有界性的等价表述

[第 15 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-15)

设 $\varnothing\ne A\subseteq\mathbb R$。证明下列两种说法等价：
（1）存在 $a,b\in\mathbb R$，使得对一切 $x\in A$，均有 $a\le x\le b$；
（2）存在 $M>0$，使得对一切 $x\in A$，均有 $|x|\le M$。

<details>
<summary>展开证明</summary>

（1）推出（2）：取 $M=\max(|a|,|b|)+1>0$，则 $a\le x\le b$ 保证 $|x|\le M$。
（2）推出（1）：由 $|x|\le M$ 得 $-M\le x\le M$，取 $a=-M,b=M$ 即可。

</details>

证明按原笔记思路整理并补齐步骤；可展开原页核对。

## 010　例：无界性

[第 15 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-15)、[第 16 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-16)

证明数集


$$
\left\{n\sin\frac{n\pi}{2}:n\in\mathbb N^*\right\}
$$


无界。

## 011　例1

[第 17 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-17)

证明


$$
\inf\left\{\frac1n:n\in\mathbb N^*\right\}=0.
$$



## 012　例2

[第 17 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-17)、[第 18 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-18)

设 $f$ 是定义在 $D$ 上的有界实函数。证明


$$
\sup_{x\in D}\{-f(x)\}=-\inf_{x\in D}\{f(x)\}.
$$



<details>
<summary>展开证明</summary>

记 $\alpha=\inf_{x\in D}f(x)$。对任意 $x\in D$，$f(x)\ge\alpha$，所以 $-f(x)\le-\alpha$，即 $-\alpha$ 是 $-f(D)$ 的上界。
任给 $\varepsilon>0$，由下确界性质存在 $x_\varepsilon\in D$，使 $f(x_\varepsilon)<\alpha+\varepsilon$，于是 $-f(x_\varepsilon)>-\alpha-\varepsilon$。故该上界不能再减小，所以上确界等于 $-\alpha$。

</details>

证明按原笔记思路整理并补齐步骤；可展开原页核对。

## 013　例3

[第 18 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-18)、[第 19 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-19)

设非空数集 $A,B\subseteq\mathbb R$ 均有界，并定义


$$
A+B=\{x+y:x\in A,\ y\in B\}.
$$


证明：


$$
\sup(A+B)=\sup A+\sup B;\qquad \inf(A+B)=\inf A+\inf B.
$$



<details>
<summary>展开证明</summary>

设 $\alpha=\sup A,\beta=\sup B$。任意 $x\in A,y\in B$ 有 $x+y\le\alpha+\beta$，故 $\alpha+\beta$ 是和集上界。
给定 $\varepsilon>0$，由确界性质分别取 $x>\alpha-\varepsilon/2$、$y>\beta-\varepsilon/2$，则 $x+y>\alpha+\beta-\varepsilon$，所以 $\sup(A+B)=\alpha+\beta$。
下确界同理：令 $u=\inf A,v=\inf B$，每个和都不小于 $u+v$，而可取 $x<u+\varepsilon/2,y<v+\varepsilon/2$，使和小于 $u+v+\varepsilon$，从而 $\inf(A+B)=u+v$。

</details>

证明按原笔记思路整理并补齐步骤；可展开原页核对。

## 014　例4

[第 19 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-19)、[第 20 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-20)

讨论下列三个命题的等价性：
（1）$\forall\varepsilon>0,\ \exists x\in A,\ x>a-\varepsilon$；
（2）$\forall\varepsilon>0,\ \exists x\in A,\ x>a-2\varepsilon$；
（3）$\forall\varepsilon\in(0,1),\ \exists x\in A,\ x>a-\varepsilon$。

## 015　例5

[第 20 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-20)

设 $A=(0,1)$。证明 $\sup A=1$。

## 016　确界与最值的关系

[第 20 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-20)、[第 21 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-21)

设 $A\subseteq\mathbb R$ 非空且有上界。证明：$A$ 存在最大值，当且仅当 $\sup A\in A$，此时 $\max A=\sup A$。给出下确界与最小值的对应结论。

<details>
<summary>展开证明</summary>

若 $m=\max A$，则一切 $x\in A$ 有 $x\le m$，故 $m$ 是上界；又任何上界必须不小于集合中的元素 $m$，所以 $m$ 是最小上界，即 $m=\sup A$。
反之，若 $\alpha=\sup A\in A$，由上界性质，$x\le\alpha$ 对所有 $x\in A$ 成立，因而 $\alpha$ 就是集合内的最大元素。
同理，非空有下界集合存在最小值当且仅当下确界属于集合，此时 $\min A=\inf A$。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

[返回题库目录](README.md)
