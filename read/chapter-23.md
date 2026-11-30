# 导函数的极限与间断点

[返回题库目录](README.md)

## 264　例1—3：导函数极限与该点导数

[第 236 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-236)

分别讨论下列函数在 $0$ 处的导数、$x\to0$ 时导函数的极限，以及二者的关系：
（1）$f(x)=x^3\sin(1/x)$，仅在 $x\ne0$ 定义；
（2）$f(x)=x^2\sin(1/x)$（$x\ne0$），$f(0)=0$；
（3）$f(x)=|x|$。

## 265　Note：分段函数在连接点可导

[第 236 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-236)

设


$$
f(x)=\begin{cases}x^2\sin\dfrac1x,&x>0,\\ax+b,&x\le0.\end{cases}
$$


求使 $f$ 在 $x=0$ 处可导的实数 $a,b$。

## 266　导函数有单侧极限时的端点导数

[第 237 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-237)

设 $f$ 在 $[x_0,x_0+\delta]$ 连续，在 $(x_0,x_0+\delta)$ 可导，且 $\lim_{x\to x_0^+}f'(x)=A\in\mathbb R$。证明右导数存在且 $f'_+(x_0)=A$。说明左侧的对应结论。

<details>
<summary>展开证明</summary>

对 $x>x_0$ 用 Lagrange 定理，存在 $\xi_x\in(x_0,x)$，使


$$
\frac{f(x)-f(x_0)}{x-x_0}=f'(\xi_x).
$$


当 $x\to x_0^+$ 时，由夹逼 $\xi_x\to x_0^+$，右侧趋于 $A$，故差商极限为 $A$。左侧完全同理。端点处的连续性是必要条件，不能只凭导函数极限代入。

</details>

## 267　导数不能有第一类间断点

[第 237 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-237)、[第 238 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-238)

设 $f$ 在开区间 $I$ 上处处可导。证明若 $f'$ 在 $x_0\in I$ 不连续，该间断点必为第二类。由此说明函数


$$
h(x)=\begin{cases}\sin x,&x\ge0,\\x+1,&x<0\end{cases}
$$


在包含 $0$ 的开区间上能否有原函数。

<details>
<summary>展开证明</summary>

若 $f'$ 在 $x_0$ 的两个单侧极限都存在且有限，由前一条单侧导数结论，它们分别等于 $f'_-(x_0)$、$f'_+(x_0)$。而 $f$ 在 $x_0$ 可导，二者都等于 $f'(x_0)$。因此 $f'$ 在该点连续，与假设矛盾。故可去间断点和跳跃间断点均不可能出现在导函数中。
例中 $h(0-)=1$、$h(0+)=0$，是跳跃间断点。若它有原函数 $H$，便有 $H'=h$，与上述结论矛盾，故不存在这样的原函数。

</details>

[返回题库目录](README.md)
