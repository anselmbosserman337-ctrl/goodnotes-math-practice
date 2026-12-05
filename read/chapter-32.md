# 不定积分与原函数

[返回题库目录](README.md)

## 375　例：跳跃间断点与原函数

[第 316 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-316)、[第 317 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-317)

设 $f(x)=\sin x$（$x>0$），$f(x)=2x+1$（$x<0$）。求两侧区间上的原函数，并证明无论在零点怎样赋值，都不存在定义在跨过零点的区间上的原函数。

<details>
<summary>展开证明</summary>

在 $x>0$ 上，原函数为 $-\cos x+C_1$；在 $x<0$ 上为 $x^2+x+C_2$。若跨过零点有原函数 $F$，对 $0$ 与 $x$ 之间使用中值定理，得到差商 $[F(x)-F(0)]/x=f(\xi)$，其中 $\xi$ 介于 $0$ 与 $x$ 之间。从右边趋零得到 $F^\prime_+(0)=0$，从左边趋零得到 $F^\prime_-(0)=1$，与 $F$ 在零点可导矛盾。

</details>

## 376　例：分段函数的不定积分

[第 318 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-318)

设 $f(x)=\sin x$（$x\ge0$），$f(x)=x$（$x<0$）。求整个实数轴上的 $\int f(x)\,dx$，确定两侧积分常数的关系。

## 377　性质：同一区间上的原函数相差常数

[第 318 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-318)

若 $F,G$ 都是 $f$ 在区间 $I$ 上的原函数，证明存在常数 $C$ 使 $F(x)=G(x)+C$。

<details>
<summary>展开证明</summary>

由原函数的定义，$(F-G)^\prime=F^\prime-G^\prime=f-f=0$。在 $I$ 中任选两点，在它们之间对 $F-G$ 用中值定理，得这两点的函数值相同。因此 $F-G$ 在整个区间上为同一常数。

</details>

[返回题库目录](README.md)
