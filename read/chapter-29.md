# 极值与最值

[返回题库目录](README.md)

## 343　例：用一阶导数求极值点

[第 292 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-292)、[第 293 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-293)

已知 $f^\prime(x)=x^2(x-1)(x-2)$，根据导数的符号变化求 $f$ 的极值点。

第 292 页题干的导数撇号不清，原页解答按 f′(x) 的符号求极值，此处按解答排版。

## 344　定理：二阶导数判别极值

[第 293 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-293)

设 $f^\prime(x_0)=0$。证明当 $f^{\prime\prime}(x_0)<0$ 时，$x_0$ 是严格极大值点；当 $f^{\prime\prime}(x_0)>0$ 时，是严格极小值点。

<details>
<summary>展开证明</summary>

设 $f^{\prime\prime}(x_0)<0$。由定义，当 $x$ 充分接近且异于 $x_0$ 时，差商 $(f^\prime(x)-f^\prime(x_0))/(x-x_0)<0$。因 $f^\prime(x_0)=0$，得左侧 $f^\prime(x)>0$、右侧 $f^\prime(x)<0$。函数先增后减，在 $x_0$ 取严格极大值。二阶导数为正时两侧符号相反，得严格极小值。

</details>

## 345　定理：首个非零高阶导数与极值

[第 293 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-293)、[第 294 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-294)

设 $n\ge2$，$f$ 在 $x_0$ 处有 $n$ 阶导数，且 $f^\prime(x_0)=\cdots=f^{(n-1)}(x_0)=0$，$f^{(n)}(x_0)\ne0$。按 $n$ 的奇偶和首个非零导数的符号判定极值。

<details>
<summary>展开证明</summary>

Peano 余项的 Taylor 公式给出 $\displaystyle\lim_{x\to x_0}\frac{f(x)-f(x_0)}{(x-x_0)^n}=\frac{f^{(n)}(x_0)}{n!}\ne0$。所以去心邻域内商与这个常数同号。若 $n$ 为偶数，分母两侧均为正；常数为正时取严格极小值，为负时取严格极大值。若 $n$ 为奇数，分母左右异号，函数值一侧高于、一侧低于 $f(x_0)$，该点不取极值。

</details>

## 346　例1：用高阶导数判定极值

[第 294 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-294)、[第 295 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-295)

设 $f^\prime(x)=x^2(x-1)(x-2)$，用高阶导数判别法求 $f$ 的极值点。

## 347　例2：边值为零的微分方程

[第 295 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-295)、[第 296 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-296)

设 $f\in C[a,b]$，在 $(a,b)$ 内二阶可导，满足 $f^{\prime\prime}(x)+(1-x^2)f^\prime(x)-f(x)=0$，且 $f(a)=f(b)=0$。证明 $f$ 在 $[a,b]$ 上恒为零。

## 348　例：不可导点与极值

[第 296 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-296)

求 $f(x)=x^{2/3}(x-1)$ 的极值点。

## 349　例：闭区间上的最值

[第 297 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-297)

求 $f(x)=x^4-4x^3+4x^2$ 在 $[-1,3]$ 上的最大值与最小值。

[返回题库目录](README.md)
