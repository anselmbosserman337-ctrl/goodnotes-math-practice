# 无穷小与无穷大

[返回题库目录](README.md)

## 137　例1

[第 137 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-137)

设 $f(x)=\frac1{x-1}$。分别讨论 $x\to\infty$、$x\to1$ 与 $x\to1^+$ 时，$f(x)$ 是否为无穷小或无穷大量。

## 138　例2：局部无界与无穷大量

[第 137 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-137)、[第 138 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-138)

证明：若 $f(x)$ 在 $x\to x_0$ 时是无穷大量，则它在 $x_0$ 的每个去心邻域内均无界。逆命题是否成立？请结合


$$
f(x)=\frac1x\sin\frac1x
$$


在 $x\to0$ 时的情形加以说明。

## 139　无穷小比较的邻域估计

[第 140 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-140)、[第 141 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-141)

设 $f,g\to0$，相关商有定义。证明：（1）若 $f/g\to0$，则充分接近极限点时 $|f|<|g|$；（2）若 $f/g\to c\ne0$，则二者的绝对值在邻域内互相被常数倍控制；（3）$f\sim g\iff f=g+o(g)$。

<details>
<summary>展开证明</summary>

（1）在 $f/g\to0$ 中取误差 $1$，得到 $|f/g|<1$。
（2）由 $|f/g|\to|c|$，充分接近时


$$
\frac{|c|}{2}<\left|\frac fg\right|<\frac{3|c|}{2}.
$$


两端乘 $|g|$ 即为所求。（3）$f/g\to1\iff(f-g)/g\to0$，即 $f-g=o(g)$。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

[返回题库目录](README.md)
