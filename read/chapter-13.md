# 等价无穷小与极限计算

[返回题库目录](README.md)

## 140　等价无穷小替换定理

[第 143 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-143)

设 $f\sim f_1$、$g\sim g_1$，相关函数在充分小去心邻域内非零。证明若 $\lim f_1/g_1$ 存在，则 $\lim f/g$ 与之相等。

<details>
<summary>展开证明</summary>

利用恒等式


$$
\frac fg=\frac f{f_1}\cdot\frac{f_1}{g_1}\cdot\frac{g_1}g.
$$


首尾两个因子均趋于 $1$，故当中间商有有限极限时，结论来自乘法法则。若中间商趋于正或负无穷大，首尾因子最终为正且与 $1$ 任意接近，也不改变无穷大的方向。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

## 141　例1

[第 144 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-144)

设 $ab\ne0$。求极限


$$
\lim_{x\to0}\frac{\sin ax}{\sin bx}.
$$



## 142　例2

[第 144 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-144)

求极限


$$
\lim_{x\to0}\frac{\sin(\sin x)}{\arctan(\arcsin x)}.
$$



## 143　例3

[第 144 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-144)

求极限


$$
\lim_{x\to0}\frac{\sin(2x^2)}{\arcsin(x^2)}.
$$



## 144　例4

[第 144 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-144)

求极限


$$
\lim_{x\to0}\frac{e^{1-\cos x}-1}{x^2}.
$$



## 145　例5

[第 144 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-144)

求极限


$$
\lim_{x\to0}\frac{1-\cos(x^2)}{\ln(1+x^4)}.
$$



## 146　例6

[第 145 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-145)

求极限


$$
\lim_{x\to0}\frac{\sqrt[3]{1+\sin^4x}-1}{1-\cos(x^2)}.
$$



## 147　例7

[第 145 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-145)

设 $0<k<1$。求极限


$$
\lim_{n\to\infty}\bigl((n+1)^k-n^k\bigr).
$$



## 148　例8

[第 145 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-145)

设 $m>0$。讨论极限


$$
\lim_{x\to0}\frac{\ln(1+ax^m)}{1-\cos(1-\cos x)}.
$$



保留原笔记的 x→0 与 m>0；若 m 为任意实数，需在实幂有定义的范围内考察，可取 x→0⁺。

## 149　Note：振荡因子

[第 146 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-146)

求极限


$$
\lim_{x\to0}\frac{\sin\bigl(x^2\sin\frac1x\bigr)}x.
$$



## 150　例1

[第 146 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-146)

求极限


$$
\lim_{x\to0}(1+\sin x)^{1/x}.
$$



## 151　例2

[第 147 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-147)

求极限


$$
\lim_{x\to0}(\cos x)^{1/\sin^2x}.
$$



## 152　例3

[第 147 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-147)

求极限


$$
\lim_{x\to0}\frac{\tan x-\sin x}{x^3}.
$$



## 153　例4

[第 148 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-148)

求极限


$$
\lim_{x\to0}\frac{e^x-e^{-x}}x.
$$



[返回题库目录](README.md)
