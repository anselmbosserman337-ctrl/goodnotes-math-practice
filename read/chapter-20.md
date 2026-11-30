# 对数求导与高阶导数

[返回题库目录](README.md)

## 226　对数求导例子

[第 207 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-207)

设


$$
y=\frac{\sqrt{x-1}(x+2)^2}{(x-3)(x+4)}.
$$


求 $y'(x)$。

## 227　例1：一般幂指函数

[第 207 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-207)、[第 208 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-208)

设 $f(x)>0$，且 $f,g$ 均可导，$y=f(x)^{g(x)}$。求 $y'(x)$。

## 228　例2

[第 208 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-208)

设 $x>0$，$y=x^{x^x}$。求 $y'(x)$。

## 229　例1—例5：高阶导数

[第 209 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-209)、[第 210 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-210)、[第 211 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-211)

求下列函数的 $n$ 阶导数（$n\in\mathbb N^*$）：
（1）$a^x$，$a>0$；
（2）$\frac1{1+x}$；
（3）$\ln(1+x)$；
（4）$\frac1{(1+x)(2+3x)}$；
（5）$\sin x$ 与 $\cos x$。

## 230　例6：参数方程的二阶导数

[第 211 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-211)

设


$$
x=\arctan t,\qquad y=\ln t,\qquad t>0.
$$


求 $\frac{d^2y}{dx^2}$。

## 231　例7：反函数的二阶导数

[第 211 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-211)、[第 212 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-212)

设 $y=f(x)$ 的反函数为 $x=g(y)$，且 $f'(x)\ne0$、$f''(x)$ 存在。用 $f'(x)$、$f''(x)$ 表示 $g''(y)$。

<details>
<summary>展开证明</summary>

由反函数恒等式 $f(g(y))=y$，先求一次导数得 $f'(g(y))g'(y)=1$，所以 $g'=1/f'$。再求一次导数：


$$
f''(g(y))(g'(y))^2+f'(g(y))g''(y)=0.
$$


代入 $g'=1/f'$，便得


$$
g''(y)=-\frac{f''(x)}{(f'(x))^3},\qquad x=g(y).
$$



</details>

证明按原笔记思路整理并补齐步骤；可展开原页核对。

## 232　例：导函数不连续

[第 212 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-212)、[第 213 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-213)

设


$$
f(x)=\begin{cases}x^2\sin\dfrac1x,&x\ne0,\\0,&x=0.\end{cases}
$$


求 $f'(x)$，并讨论 $f'$ 在 $x=0$ 处的连续性。

## 233　例1

[第 214 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-214)

设


$$
f(x)=\begin{cases}x^4\sin\dfrac1x,&x\ne0,\\0,&x=0.\end{cases}
$$


求 $f''(0)$。

## 234　补充证明

[第 214 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-214)

设 $\alpha>0$。证明


$$
\lim_{x\to+\infty}\frac{x^\alpha}{e^x}=0.
$$



## 235　例

[第 215 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-215)

设


$$
f(x)=\begin{cases}e^{-1/x^2},&x\ne0,\\0,&x=0.\end{cases}
$$


证明 $f\in C^\infty(\mathbb R)$。

## 236　Leibniz 公式证明

[第 216 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-216)、[第 217 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-217)

设 $f,g$ 均有 $n$ 阶导数。证明


$$
(fg)^{(n)}(x)=\sum_{k=0}^{n}\binom nk f^{(k)}(x)g^{(n-k)}(x).
$$



<details>
<summary>展开证明</summary>

对阶数归纳。$n=1$ 就是乘积求导法则。若 $n=m$ 成立，则再求一次导数：


$$
(fg)^{(m+1)}=\sum_{k=0}^m\binom mk\left[f^{(k+1)}g^{(m-k)}+f^{(k)}g^{(m-k+1)}\right].
$$


合并同阶项，并用 $\binom m{k-1}+\binom mk=\binom{m+1}k$，得到


$$
(fg)^{(m+1)}=\sum_{k=0}^{m+1}\binom{m+1}k f^{(k)}g^{(m+1-k)}.
$$


故对所有正整数阶数成立。

</details>

证明按原笔记思路整理并补齐步骤；可展开原页核对。

## 237　例1

[第 217 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-217)

设 $y=x^2\sin x$。求 $y^{(n)}(x)$。

## 238　例2：递推关系

[第 217 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-217)

设 $y=\frac{x}{1+x^2}$。证明：对 $n\ge2$，


$$
(1+x^2)y^{(n)}+2nx\,y^{(n-1)}+n(n-1)y^{(n-2)}=0.
$$



[返回题库目录](README.md)
