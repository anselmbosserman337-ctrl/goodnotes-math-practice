# Taylor 公式与高阶近似

[返回题库目录](README.md)

## 291　带 Peano 余项的 Taylor 公式

[第 254 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-254)、[第 255 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-255)

设 $f$ 在 $x_0$ 附近有直到 $n-1$ 阶的导数，并在 $x_0$ 处存在第 $n$ 阶导数。证明当 $x\to x_0$ 时，


$$
f(x)=\sum_{k=0}^n\frac{f^{(k)}(x_0)}{k!}(x-x_0)^k+o\bigl((x-x_0)^n\bigr).
$$



<details>
<summary>展开证明</summary>

记右侧多项式为 $P_n(x)$，令 $R(x)=f(x)-P_n(x)$。由系数的选取，$R^{(k)}(x_0)=0$ 对 $0\le k\le n$ 成立。需证 $R(x)/(x-x_0)^n\to0$。
只将洛必达法则使用 $n-1$ 次，最后一步回到导数定义：


$$
\lim_{x\to x_0}\frac{R^{(n-1)}(x)}{n!(x-x_0)}
=\frac1{n!}\lim_{x\to x_0}\frac{R^{(n-1)}(x)-R^{(n-1)}(x_0)}{x-x_0}
=\frac{R^{(n)}(x_0)}{n!}=0.
$$


从这个已经存在的极限向前逐次应用 $0/0$ 型法则，即得到最初所需的极限。$n=1$ 时直接使用上面的差商即可。
关键是只要求第 $n$ 阶导数在 $x_0$ 存在，不能在最后一步未经说明再对邻域内的第 $n-1$ 阶导数求导。

</details>

## 292　例1：多项式在任意点的 Taylor 公式

[第 255 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-255)

设 $f(x)=a_0+a_1x+\cdots+a_nx^n$。求它在任意 $x_0$ 处带 Peano 余项的 $n$ 阶 Taylor 公式。

## 293　例2：指数函数的 Maclaurin 公式

[第 255 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-255)、[第 256 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-256)

写出 $e^x$ 在 $x=0$ 处带 Peano 余项的 $n$ 阶 Taylor 公式。说明由此怎样得到 $e^x-1-x=o(x)$ 等结论。

## 294　例3：正弦函数的 Maclaurin 公式

[第 256 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-256)

写出 $\sin x$ 在 $x=0$ 处带 Peano 余项的 $(2n-1)$ 阶 Taylor 公式，并由此得到 $\sin x-x=o(x^2)$。

## 295　例4：余弦函数的 Maclaurin 公式

[第 257 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-257)

写出 $\cos x$ 在 $x=0$ 处带 Peano 余项的 $2n$ 阶 Taylor 公式，并说明


$$
1-\cos x-\frac{x^2}{2}=o(x^3)\qquad(x\to0).
$$



## 296　例5：二项式的 Maclaurin 公式

[第 257 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-257)、[第 258 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-258)

设 $\alpha\in\mathbb R$。写出 $(1+x)^\alpha$ 在 $0$ 处带 Peano 余项的 $n$ 阶 Maclaurin 公式。

## 297　特别值：几何型与平方根型展开

[第 258 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-258)

分别取二项式公式中的适当参数，写出


$$
\frac1{1+x},\qquad\sqrt{1+x}
$$


在 $0$ 处带 Peano 余项的 $n$ 阶 Maclaurin 公式。

## 298　例：正切函数的三阶展开

[第 258 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-258)、[第 259 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-259)

求 $\tan x$ 在 $0$ 处带 Peano 余项的三阶 Maclaurin 公式。

## 299　Taylor 多项式的唯一性

[第 259 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-259)

若


$$
\begin{aligned}f(x)&=\sum_{k=0}^n a_k(x-x_0)^k+o\bigl((x-x_0)^n\bigr)\\
&=\sum_{k=0}^n b_k(x-x_0)^k+o\bigl((x-x_0)^n\bigr),\end{aligned}
$$


证明 $a_k=b_k$（$0\le k\le n$）。

<details>
<summary>展开证明</summary>

两式相减，得到


$$
\sum_{k=0}^n(a_k-b_k)(x-x_0)^k=o\bigl((x-x_0)^n\bigr).
$$


若有系数不同，设 $j$ 是最小的不同指标。除以 $(x-x_0)^j$ 后令 $x\to x_0$，左侧趋于非零常数 $a_j-b_j$，右侧为 $o((x-x_0)^{n-j})$，极限为零，矛盾。故全部系数相同。

</details>

## 300　例1：用展开求高阶导数

[第 260 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-260)

设 $f(x)=e^{x^2}$。求 $f^{(100)}(0)$。

## 301　例2：同一有理函数在两点展开

[第 260 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-260)、[第 261 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-261)

设 $f(x)=\dfrac{x^2}{2+x}$。
（1）写出它在 $x=0$ 处带 Peano 余项的五阶 Taylor 公式，并求 $f^{(5)}(0)$；
（2）写出它在 $x=1$ 处带 Peano 余项的三阶 Taylor 公式，并求 $f^{(3)}(1)$。

## 302　例3：指数函数在非零点展开

[第 261 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-261)

写出 $e^x$ 在 $x=2$ 处带 Peano 余项的 $n$ 阶 Taylor 公式。

## 303　例4：正弦函数在非零点展开

[第 261 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-261)

写出 $\sin x$ 在 $x=2$ 处带 Peano 余项的五阶 Taylor 公式，并分别考虑直接展开和间接展开的方法。

## 304　例：三角函数的幂的展开

[第 262 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-262)

分别求 $\cos^2x$、$\cos^3x$ 在 $0$ 处带 Peano 余项的 $2n$ 阶 Maclaurin 公式。

## 305　例6：部分分式与高阶导数

[第 262 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-262)、[第 263 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-263)

设 $f(x)=\dfrac1{x^2+3x+2}$。利用在 $x=1$ 处的展开，求 $f^{(n)}(1)$。

## 306　例7：有理函数的高阶导数

[第 263 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-263)

设 $f(x)=\dfrac{2x+1}{x^2+3x+2}$。求 $f^{(n)}(1)$。

## 307　间接展开：四种基本函数

[第 263 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-263)、[第 264 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-264)、[第 265 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-265)

用复合、代换或对有限展开积分等方法，求下列函数在 $0$ 处带 Peano 余项的 Maclaurin 公式：
（1）$a^x$（$a>0$）的 $n$ 阶公式；
（2）$\ln(1+x)$ 的 $n$ 阶公式；
（3）$\arctan x$ 的 $(2n+1)$ 阶公式；
（4）$\arcsin x$ 的 $(2n+1)$ 阶公式。

第 264–265 页续写反正切和反正弦的展开，第 265 页还补入了正切函数。

## 308　间接展开（5）

[第 265 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-265)

由 $\tan x=\sin x/\cos x$，求 $\tan x$ 在零点带 Peano 余项的五阶 Maclaurin 公式。

[返回题库目录](README.md)
