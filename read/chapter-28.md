# 单调性与不等式

[返回题库目录](README.md)

## 338　定理：严格单调递增的导数判别

[第 290 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-290)

设 $f\in C[a,b]$ 且在 $(a,b)$ 可导。证明 $f$ 在 $[a,b]$ 上严格递增，当且仅当 $f^\prime(x)\ge0$ 且 $f^\prime$ 在任一非退化开子区间内都不恒为零。

<details>
<summary>展开证明</summary>

若 $f$ 严格递增，每个非零增量的差商都为正，取极限得 $f^\prime(x)\ge0$。若某开区间内导数恒为零，中值定理将使 $f$ 在其上为常数，产生矛盾。反之，对任意 $u<v$，中值定理给出 $f(v)-f(u)=f^\prime(\xi)(v-u)\ge0$，故 $f$ 单调不减。若有 $f(u)=f(v)$，它必在 $[u,v]$ 上取同一值，故在 $(u,v)$ 上导数恒为零，与假设矛盾。

</details>

## 339　例1

[第 290 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-290)

讨论 $f(x)=x^4-2x^2$ 的单调区间。

## 340　例2

[第 291 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-291)

设 $0<x<\pi/2$，证明 $\tan x+2\sin x>3x$。

## 341　例3

[第 291 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-291)

设 $x>-1$，证明 $\displaystyle\frac{x}{x+1}\le\ln(1+x)\le x$。

原页标注“证明略”。

## 342　例4

[第 291 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-291)、[第 292 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-292)

设 $a\ne b$，证明 $\displaystyle\frac{e^a-e^b}{a-b}<\frac{e^a+e^b}{2}$。

[返回题库目录](README.md)
