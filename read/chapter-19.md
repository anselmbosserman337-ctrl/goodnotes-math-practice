# 隐函数与参数方程求导

[返回题库目录](README.md)

## 218　复合函数求导法则

[第 200 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-200)、[第 201 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-201)

设 $g$ 在 $x_0$ 可导，$f$ 在 $u_0=g(x_0)$ 可导。证明 $(f\circ g)'(x_0)=f'(g(x_0))g'(x_0)$。

<details>
<summary>展开证明</summary>

由 $f$ 可导，可写成对 $u$ 邻近 $u_0$ 成立的恒等式


$$
f(u)-f(u_0)=[f'(u_0)+\alpha(u)](u-u_0),
$$


其中 $\alpha(u)\to0$，并定义 $\alpha(u_0)=0$，使它也适用于 $u=u_0$。又 $g$ 可导且连续，所以 $g(x)\to u_0$。代入并除以 $x-x_0$ 得


$$
\frac{f(g(x))-f(g(x_0))}{x-x_0}=[f'(u_0)+\alpha(g(x))]\frac{g(x)-g(x_0)}{x-x_0}.
$$


首因子趋于 $f'(u_0)$，后因子趋于 $g'(x_0)$，得到所求。这个写法允许邻域内 $g(x)=g(x_0)$，避免除以零。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

## 219　例1

[第 202 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-202)

方程


$$
y^3+x^2y+x=2
$$


确定隐函数 $y=y(x)$。求 $y'(x)$ 及 $y'(2)$。

## 220　例2：开普勒方程

[第 203 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-203)

设 $0<\varepsilon<1$，方程 $x=y+\varepsilon\sin y$ 确定隐函数 $y=y(x)$。求 $y'(x)$。

## 221　例3

[第 203 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-203)

方程


$$
e^{xy}+\tan(xy)=y
$$


确定隐函数 $y=y(x)$。求 $y'(x)$ 及 $y'(0)$。

## 222　例4：二次曲线切线

[第 203 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-203)、[第 204 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-204)

设二次曲线


$$
\Gamma:\ Ax^2+By^2+Cx+Dy+E=0
$$


经过点 $P(x_0,y_0)$。求曲线在 $P$ 处的切线方程（在切线存在的情形下）。

## 223　例1：心脏线

[第 205 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-205)

求心脏线 $r=1+\cos\theta$ 在 $\theta=\frac\pi4$ 对应点处的切线方程与法线方程。

## 224　例2

[第 205 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-205)

设


$$
x=\arctan t,\qquad y=\ln t,\qquad t>0.
$$


求 $\frac{dy}{dx}$。

## 225　例3

[第 205 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-205)、[第 206 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-206)

设


$$
x=2t+|t|,\qquad y=5t^2+3t|t|.
$$


求 $\displaystyle\left.\frac{dy}{dx}\right|_{x=0}$。

[返回题库目录](README.md)
