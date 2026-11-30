# 映射与函数

[返回题库目录](README.md)

## 017　例：反正弦

[第 25 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-25)

已知 $\sin\alpha=\frac35$，且 $\alpha\in(\frac\pi2,\pi)$，求 $\alpha$（用反三角函数表示）。

## 018　例：反余弦

[第 25 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-25)

已知 $\sin\alpha=\frac35$，且 $\alpha\in(\frac\pi2,\pi)$，用反余弦函数表示 $\alpha$。

## 019　例：证明

[第 25 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-25)、[第 26 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-26)

证明：对 $x\in[-1,1]$，


$$
\arccos(-x)=\pi-\arccos x.
$$



## 020　作业

[第 26 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-26)

证明：对 $x\in[-1,1]$，


$$
\arcsin x+\arccos x=\frac\pi2.
$$



## 021　例：反正切

[第 27 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-27)

已知 $\sin\alpha=\frac35$，且 $\alpha\in(\frac\pi2,\pi)$，用反正切函数表示 $\alpha$。

## 022　例：证明

[第 27 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-27)、[第 28 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-28)

证明 $y=\arcsin x$ 是奇函数，且在定义域上严格递增。

## 023　例：反函数

[第 28 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-28)

求函数


$$
y=\frac12(e^x-e^{-x})
$$


的反函数。

## 024　双曲函数处的作业

[第 29 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-29)

证明：


$$
\sinh(x+y)=\sinh x\cosh y+\cosh x\sinh y;
$$




$$
\sinh^2x-\cosh^2x=-1.
$$



## 025　例1：复合函数

[第 30 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-30)、[第 31 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-31)

设


$$
f(x)=\begin{cases}4-x^2,&|x|\le2,\\0,&|x|>2,\end{cases}\qquad
g(x)=\begin{cases}1,&|x|\ge1,\\0,&|x|<1.\end{cases}
$$


求 $f\circ f$、$f\circ g$、$g\circ f$、$g\circ g$。

## 026　例（1）

[第 33 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-33)、[第 34 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-34)

设 $f,g$ 均为 $\mathbb R$ 到 $\mathbb R$ 的一一映射。证明


$$
(f\circ g)^{-1}=g^{-1}\circ f^{-1}.
$$



## 027　例（2）

[第 33 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-33)、[第 34 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-34)

设 $f$ 为 $\mathbb R$ 到 $\mathbb R$ 的一一映射，令


$$
F(x)=f(-x),\qquad G(x)=f^{-1}(-x).
$$


若 $F,G$ 互为反函数，证明 $f$ 是奇函数。

## 028　例：结合律

[第 34 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-34)

在有关复合函数均有定义的条件下，证明


$$
f\circ(g\circ h)=(f\circ g)\circ h.
$$



<details>
<summary>展开证明</summary>

任取共同定义域中的 $x$，由复合函数定义，


$$
(f\circ(g\circ h))(x)=f((g\circ h)(x))=f(g(h(x)))=((f\circ g)\circ h)(x).
$$


两边定义域同为能依次经过 $h,g,f$ 的所有输入，且每点函数值相同，故两函数相等。

</details>

证明按原笔记思路整理并补齐步骤；可展开原页核对。

## 029　例：奇偶分解

[第 34 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-34)

证明：定义域关于原点对称的任意函数，都可唯一地写成一个奇函数与一个偶函数之和。

## 030　凸函数与 Jensen 不等式

[第 35 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-35)、[第 36 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-36)

设 $f$ 在区间 $[a,b]$ 上为凸函数。证明：对 $x_i\in[a,b]$、$\lambda_i\ge0$、$\sum_{i=1}^n\lambda_i=1$，


$$
f\left(\sum_{i=1}^n\lambda_ix_i\right)\le\sum_{i=1}^n\lambda_if(x_i).
$$


说明两点凸性与上述有限点不等式等价。

<details>
<summary>展开证明</summary>

两点情形正是凸函数的定义。对点数归纳：假设对 $n-1$ 个点成立。若 $\lambda_1=1$，其余权重为零，结论显然；否则令


$$
z=\sum_{i=2}^n\frac{\lambda_i}{1-\lambda_1}x_i\in[a,b].
$$


先用两点凸性，再用归纳假设，得到


$$
f\left(\lambda_1x_1+(1-\lambda_1)z\right)\le\lambda_1f(x_1)+(1-\lambda_1)f(z)\le\sum_{i=1}^n\lambda_if(x_i).
$$


反过来，取 $n=2$ 即得到两点凸性，所以两者等价。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

## 031　双曲函数：编号（1）—（9）的推导

[第 43 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-43)、[第 44 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-44)、[第 45 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-45)

用双曲函数的定义证明下列恒等式（各式在有定义处成立）：


$$
\cosh^2x-\sinh^2x=1;
$$




$$
\sinh^2x+\cosh^2x=\cosh 2x;
$$




$$
\sinh(x+y)=\sinh x\cosh y+\sinh y\cosh x;
$$




$$
\cosh(x+y)=\cosh x\cosh y+\sinh x\sinh y;
$$




$$
\cosh x+\cosh y=2\cosh\frac{x+y}{2}\cosh\frac{x-y}{2};
$$




$$
\cosh x-\cosh y=2\sinh\frac{x+y}{2}\sinh\frac{x-y}{2};
$$




$$
\sinh x+\sinh y=2\sinh\frac{x+y}{2}\cosh\frac{x-y}{2};
$$




$$
\tanh(x+y)=\frac{\tanh x+\tanh y}{1+\tanh x\tanh y};
$$




$$
\coth(x+y)=\frac{1+\coth x\coth y}{\coth x+\coth y}.
$$



[返回题库目录](README.md)
