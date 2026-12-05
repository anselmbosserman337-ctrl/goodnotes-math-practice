# 渐近线

[返回题库目录](README.md)

## 366　例1：水平渐近线

[第 309 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-309)

求曲线 $y=\arctan x$ 的水平渐近线，分别讨论 $x\to+\infty$ 和 $x\to-\infty$。

## 367　例2：含绝对值的水平渐近线

[第 309 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-309)

求曲线 $y=\dfrac{|x|(x-1)}{2x^2+4x+5}$ 的水平渐近线。

## 368　例1：铅直渐近线

[第 309 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-309)

求曲线 $y=\dfrac{x^2}{x+1}$ 的铅直渐近线。

## 369　斜渐近线的系数

[第 310 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-310)

若 $y=kx+b$ 是 $y=f(x)$ 在 $x\to+\infty$ 时的斜渐近线，如何确定 $k,b$？在 $x\to-\infty$ 时应怎样处理？

<details>
<summary>展开证明</summary>

由定义，$f(x)-(kx+b)\to0$。两边除以 $x$ 并用 $b/x\to0$，得 $k=\lim f(x)/x$。斜率确定后，$b=\lim(f(x)-kx)$。反过来，若两个极限有限且 $k\ne0$，定义即成立。正负无穷要分别取极限；若 $k=0$ 且 $b$ 有限，则得到水平渐近线。

</details>

## 370　例1：有理函数的渐近线

[第 311 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-311)

求曲线 $y=\dfrac{(x-1)^3}{(x+1)^2}$ 的渐近线。

## 371　例2：对数函数的渐近线

[第 311 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-311)

求曲线 $y=\dfrac1x+\ln(e^x+1)$ 的渐近线。

## 372　例3：反正切函数的渐近线

[第 312 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-312)

求曲线 $y=\dfrac{x^2\arctan x}{x-1}$ 的渐近线。

## 373　例（无编号）

[第 313 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-313)、[第 314 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-314)

设 $f\in C^2(\mathbb R)$ 为下凸函数，且曲线 $y=f(x)$ 在 $x\to+\infty$ 时有斜渐近线 $y=kx+b$。证明：对任意 $x\in\mathbb R$，有 $f(x)\ge kx+b$。

<details>
<summary>展开证明</summary>

令 $g(x)=f(x)-(kx+b)$。由斜渐近线的定义，$\lim_{x\to+\infty}g(x)=0$；由下凸性，$g^{\prime\prime}=f^{\prime\prime}\ge0$。若有 $x_0$ 使 $g^\prime(x_0)>0$，则对所有 $x>x_0$，由泰勒公式得 $g(x)\ge g(x_0)+g^\prime(x_0)(x-x_0)$，从而 $g(x)\to+\infty$，与上述极限矛盾。因此 $g^\prime\le0$。任取 $x$，有 $g(x)\ge\lim_{t\to+\infty}g(t)=0$。

</details>

第313页黑字题干写 $x\to x_0$，同页蓝字证明多处写 $x\to+\infty$，此处按蓝字整理。原页红字反证写 $g^\prime(x)\to+\infty$；由正斜率的线性下界实际推出 $g(x)\to+\infty$，整理证明已更正。第314页首为结论。

[返回题库目录](README.md)
