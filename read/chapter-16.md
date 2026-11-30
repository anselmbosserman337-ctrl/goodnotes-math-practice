# 一致连续

[返回题库目录](README.md)

## 186　例1

[第 173 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-173)

证明 $y=x^2$ 在 $[0,1]$ 上一致连续。

## 187　例2

[第 174 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-174)

证明 $f(x)=\sin x$ 在 $\mathbb R$ 上一致连续。

## 188　例3

[第 174 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-174)

证明 $f(x)=\sqrt[3]x$ 在 $[1,+\infty)$ 上一致连续。

## 189　例4：相邻区间

[第 174 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-174)、[第 175 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-175)

设 $a<b<c$，且 $f$ 在 $[a,b]$、$[b,c]$ 上均一致连续。证明 $f$ 在 $[a,c]$ 上一致连续。

## 190　一致连续必连续

[第 175 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-175)、[第 176 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-176)

证明若 $f$ 在 $I$ 上一致连续，则在 $I$ 的每一点连续。

<details>
<summary>展开证明</summary>

任取 $x_0\in I$。对给定 $\varepsilon>0$，由一致连续性得到 $\delta>0$，使所有满足 $|x-y|<\delta$ 的 $x,y\in I$ 都有 $|f(x)-f(y)|<\varepsilon$。固定 $y=x_0$，就得到在 $x_0$ 处连续的定义。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

## 191　Lipschitz 条件推出一致连续

[第 176 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-176)

证明：若 $|f(x)-f(y)|\le L|x-y|$ 对所有 $x,y\in I$ 成立，则 $f$ 在 $I$ 上一致连续。

<details>
<summary>展开证明</summary>

给定 $\varepsilon>0$，取与点的位置无关的 $\delta=\varepsilon/L$。则所有 $x,y\in I$ 满足 $|x-y|<\delta$ 时，均有 $|f(x)-f(y)|<\varepsilon$。若 $L=0$，函数为常数，结论也成立。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

## 192　一致连续的数列判别

[第 176 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-176)、[第 177 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-177)

证明 $f$ 在 $I$ 上一致连续，当且仅当任意 $x_n,y_n\in I$ 满足 $x_n-y_n\to0$ 时，都有 $f(x_n)-f(y_n)\to0$。

<details>
<summary>展开证明</summary>

必要性：给定 $\varepsilon>0$，用一致连续性取统一的 $\delta$。充分大的 $n$ 有 $|x_n-y_n|<\delta$，故函数值之差小于 $\varepsilon$。
充分性用反证。若不一致连续，存在 $\varepsilon_0>0$，使对每个 $n$，都能选 $x_n,y_n\in I$ 满足


$$
|x_n-y_n|<1/n,\qquad |f(x_n)-f(y_n)|\ge\varepsilon_0.
$$


这与数列条件矛盾。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

## 193　例1：非一致连续

[第 177 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-177)

证明 $y=\sin\frac1x$ 在 $(0,1]$ 上不一致连续。

## 194　例2：非一致连续

[第 178 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-178)

证明 $y=x^2$ 在 $\mathbb R$ 上不一致连续。

## 195　Cantor 一致连续定理

[第 178 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-178)

证明：闭区间上的连续函数一定一致连续。

<details>
<summary>展开证明</summary>

若 $f\in C[a,b]$ 但不一致连续，则存在 $\varepsilon_0>0$ 与 $x_n,y_n\in[a,b]$，使 $|x_n-y_n|<1/n$，而 $|f(x_n)-f(y_n)|\ge\varepsilon_0$。
由 B–W 定理可取 $x_{n_k}\to\xi\in[a,b]$。又 $|y_{n_k}-\xi|\le|y_{n_k}-x_{n_k}|+|x_{n_k}-\xi|\to0$，故 $y_{n_k}\to\xi$。连续性推出两组函数值均趋于 $f(\xi)$，它们的差应趋零，矛盾。

</details>

证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。

## 196　例1

[第 179 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-179)

证明 $y=\frac{\sin x}x$ 在 $(0,1)$ 上一致连续。

## 197　例2：端点极限

[第 180 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-180)

设 $f$ 在有限开区间 $(a,b)$ 内连续。证明：$f$ 在 $(a,b)$ 上一致连续，当且仅当


$$
\lim_{x\to a^+}f(x)\quad\text{和}\quad\lim_{x\to b^-}f(x)
$$


均存在且有限。

<details>
<summary>展开证明</summary>

充分性：设左右端点极限有限，将函数补定义为这两个极限，得到闭区间 $[a,b]$ 上的连续函数。由 Cantor 定理，它在闭区间一致连续，限制在 $(a,b)$ 仍一致连续。
必要性：任给 $\varepsilon>0$，由一致连续性取 $\delta>0$。若 $a<x,y<a+\delta$，则 $|x-y|<\delta$，所以 $|f(x)-f(y)|<\varepsilon$。这正是 $x\to a^+$ 的 Cauchy 条件，故左端点的右极限存在且有限。右端点完全同理。

</details>

证明按原笔记思路整理并补齐步骤；可展开原页核对。

## 198　例3

[第 181 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-181)

证明 $y=\sqrt[3]x$ 在 $[0,+\infty)$ 上一致连续。

## 199　例4

[第 182 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-182)

设 $f\in C[a,+\infty)$，且 $\lim_{x\to+\infty}f(x)$ 存在且有限。证明 $f$ 在 $[a,+\infty)$ 上一致连续。

<details>
<summary>展开证明</summary>

给定 $\varepsilon>0$，由 $f(x)$ 在正无穷远有有限极限及 Cauchy 准则，可取 $X>a$，使 $x,y>X$ 时 $|f(x)-f(y)|<\varepsilon$。在紧区间 $[a,X+1]$ 上，$f$ 连续，故一致连续，可取 $\delta_1>0$ 使其中两点距离小于 $\delta_1$ 时函数值之差小于 $\varepsilon$。
令 $\delta=\min(1,\delta_1)$。任意 $x,y\ge a$、$|x-y|<\delta$，若二者都大于 $X$，使用尾部估计；否则至少一个不超过 $X$，于是二者都在 $[a,X+1]$，使用紧区间估计。故在整条半直线上一致连续。

</details>

证明按原笔记思路整理并补齐步骤；可展开原页核对。

[返回题库目录](README.md)
