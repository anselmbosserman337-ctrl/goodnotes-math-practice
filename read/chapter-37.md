# 分部积分法

[返回题库目录](README.md)

## 412　分部积分（原页无编号）

[第 334 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-334)

设函数 $f,g$ 在同一区间上有连续导数，从乘积求导公式推出 $\displaystyle\int g\,df=fg-\int f\,dg$。

<details>
<summary>展开证明</summary>

由 $(fg)^\prime=f^\prime g+fg^\prime$ 得 $f^\prime g=(fg)^\prime-fg^\prime$。两边积分，得到 $\int f^\prime(x)g(x)\,dx=f(x)g(x)-\int f(x)g^\prime(x)\,dx$。两边原函数按相差常数理解。

</details>

原页标题“分部积分”，未编定理号。开头黑字乘积求导式中的符号按下行推导校正。

## 413　例1

[第 334 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-334)、[第 335 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-335)、[第 342 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-342)

求不定积分 $\displaystyle\int x^2e^x\,dx$。

<details>
<summary>展开手写答案与核对</summary>

先算 $\int x^2\,d(e^x)=x^2e^x-2\int xe^x\,dx$，再用 $\int xe^x\,dx=xe^x-e^x+C$，得 $(x^2-2x+2)e^x+C$。第342页的表格法把 $x^2$ 连续求导为 $2x,2,0$，把 $e^x$ 连续积分仍得 $e^x$，将斜向乘积以正、负、正相加，得到同一结果。

</details>

第335页页首续解。第342页下半写“再求例1”，为本题的表格法。

## 414　例2

[第 335 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-335)

求不定积分 $\displaystyle\int\ln x\,dx$。

<details>
<summary>展开手写答案与核对</summary>

在 $x>0$ 上，把 $1$ 积分、$\ln x$ 求导，得到 $x\ln x-\int x\cdot\frac1x\,dx=x\ln x-x+C$。

</details>

## 415　例3

[第 335 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-335)

求不定积分 $\displaystyle\int\arcsin x\,dx$。

<details>
<summary>展开手写答案与核对</summary>

分部积分得 $x\arcsin x-\int\frac{x}{\sqrt{1-x^2}}\,dx$。令 $t=1-x^2$，后一积分为 $-\sqrt{1-x^2}+C$。故原式为 $x\arcsin x+\sqrt{1-x^2}+C$。

</details>

本题正文末式正确。页右“小模型”处若写成正根号，求导可见应取负号。

## 416　例4

[第 335 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-335)

求不定积分 $\displaystyle\int\arctan x\,dx$。

<details>
<summary>展开手写答案与核对</summary>

分部积分得 $x\arctan x-\int\frac{x}{1+x^2}\,dx=x\arctan x-\frac12\ln(1+x^2)+C$。

</details>

## 417　例5

[第 335 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-335)、[第 336 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-336)

求不定积分 $\displaystyle\int x\arctan x\,dx$。

<details>
<summary>展开手写答案与核对</summary>

令 $dv=x\,dx$，则 $v=x^2/2$。原式为 $\frac{x^2}{2}\arctan x-\frac12\int\frac{x^2}{1+x^2}\,dx$。因 $\frac{x^2}{1+x^2}=1-\frac1{1+x^2}$，结果为 $\frac{x^2+1}{2}\arctan x-\frac{x}{2}+C$。

</details>

原页标“例5”，最后一行在第336页页首。该页紧接着另有一道同号例题。

## 418　例5

[第 336 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-336)

求不定积分 $\displaystyle\int\sec^3x\,dx$。

<details>
<summary>展开手写答案与核对</summary>

记所求积分为 $I$。把 $\sec^2x\,dx$ 写成 $d(\tan x)$，分部积分得 $I=\sec x\tan x-\int\sec x\tan^2x\,dx$。利用 $\tan^2x=\sec^2x-1$，得 $2I=\sec x\tan x+\int\sec x\,dx$，故 $I=\tfrac12\sec x\tan x+\tfrac12\ln|\sec x+\tan x|+C$。

</details>

第336页带星号的原题号也是“例5”，与第335页末的反正切积分区分。 在各个余弦非零的区间上计算。

## 419　例6

[第 336 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-336)、[第 337 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-337)

求不定积分 $\displaystyle I=\int e^x\sin x\,dx$。

<details>
<summary>展开手写答案与核对</summary>

取 $\sin x\,dx=-d(\cos x)$，得到 $I=-e^x\cos x+\int e^x\cos x\,dx$。再分部积分，后一项为 $e^x\sin x-I$，所以 $I=\frac{e^x}{2}(\sin x-\cos x)+C$。另一做法先取 $e^x\,dx=d(e^x)$，两次分部积分后得到同一等式。

</details>

第336页以星号标记，第二种解法续至第337页页首。

## 420　例7

[第 337 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-337)

求不定积分 $\displaystyle I=\int\sin(\ln x)\,dx$。

<details>
<summary>展开手写答案与核对</summary>

设 $J=\int\cos(\ln x)\,dx$。分部积分分别给出 $I=x\sin(\ln x)-J$ 及 $J=x\cos(\ln x)+I$。整理得 $I=\tfrac{x}{2}[\sin(\ln x)-\cos(\ln x)]+C$，其中 $x>0$。也可令 $t=\ln x$，将题目化为 $\int e^t\sin t\,dt$ 后代回。

</details>

## 421　例8

[第 338 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-338)

求不定积分 $\displaystyle I=\int\frac{xe^x}{(1+x)^2}\,dx$。

<details>
<summary>展开手写答案与核对</summary>

因 $\frac{dx}{(1+x)^2}=-d\!\left(\frac1{1+x}\right)$，分部积分得 $I=-\frac{xe^x}{1+x}+\int\frac{(x+1)e^x}{1+x}\,dx=\frac{e^x}{1+x}+C$，其中 $x\ne-1$。

</details>

原页倒数第二行写有积分常数，最后一行化简时省略；此处补齐。

## 422　例9

[第 338 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-338)

求不定积分 $\displaystyle I=\int\frac{x^2e^x}{(2+x)^2}\,dx$。

<details>
<summary>展开手写答案与核对</summary>

由 $\frac{dx}{(2+x)^2}=-d\!\left(\frac1{2+x}\right)$ 得 $I=-\frac{x^2e^x}{2+x}+\int\frac{(x^2+2x)e^x}{2+x}\,dx=-\frac{x^2e^x}{2+x}+xe^x-e^x+C$，其中 $x\ne-2$。

</details>

## 423　例10

[第 338 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-338)、[第 339 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-339)

求不定积分 $\displaystyle I=\int\frac{xe^x}{\sqrt{1+e^x}}\,dx$。

<details>
<summary>展开手写答案与核对</summary>

设 $t=\sqrt{1+e^x}>1$。先分部积分，得 $I=2xt-2\int t\,dx$。又 $e^x=t^2-1$，故 $\int t\,dx=\int\frac{2t^2}{t^2-1}\,dt=2t+\ln\left|\frac{t-1}{t+1}\right|+C$。代回得 $2(x-2)\sqrt{1+e^x}-2\ln\left|\frac{\sqrt{1+e^x}-1}{\sqrt{1+e^x}+1}\right|+C$。

</details>

第338页末起题，第339页上半续解。第339页红字中间一行写成 $2t-\ln|(t-1)/(t+1)|+C$，其中对数前应为加号；下一行代回变量时已写成加号，原页最后的总答案正确。

## 424　例11

[第 339 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-339)

设 $a>0$，求不定积分 $\displaystyle I=\int\ln\!\left(x+\sqrt{x^2+a^2}\right)\,dx$。

<details>
<summary>展开手写答案与核对</summary>

对数的导数为 $1/\sqrt{x^2+a^2}$。分部积分得 $\displaystyle I=x\ln\!\left(x+\sqrt{x^2+a^2}\right)-\int\frac{x}{\sqrt{x^2+a^2}}\,dx=x\ln\!\left(x+\sqrt{x^2+a^2}\right)-\sqrt{x^2+a^2}+C$。

</details>

## 425　例12

[第 339 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-339)、[第 340 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-340)

设 $a>0$，求不定积分 $\displaystyle I=\int\sqrt{x^2+a^2}\,dx$。

<details>
<summary>展开手写答案与核对</summary>

法一：令 $x=a\tan\theta$，$-\pi/2<\theta<\pi/2$，得到 $I=a^2\int\sec^3\theta\,d\theta$，代回即可。法二：分部积分得 $I=x\sqrt{x^2+a^2}-\int x^2/\sqrt{x^2+a^2}\,dx$。以 $x^2=(x^2+a^2)-a^2$ 拆分并移项，得 $\displaystyle I=\frac{x}{2}\sqrt{x^2+a^2}+\frac{a^2}{2}\ln\left(x+\sqrt{x^2+a^2}\right)+C$。

</details>

## 426　例13

[第 340 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-340)、[第 341 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-341)

设 $\displaystyle I_n=\int\sin^n x\,dx$，推导 $I_n$ 与 $I_{n-2}$ 的关系。

<details>
<summary>展开手写答案与核对</summary>

对整数 $n\ge2$，将 $I_n$ 写成 $-\int\sin^{n-1}x\,d(\cos x)$。分部积分并用 $\cos^2x=1-\sin^2x$，得 $I_n=-\sin^{n-1}x\cos x+(n-1)(I_{n-2}-I_n)$。所以 $\displaystyle I_n=-\frac{\sin^{n-1}x\cos x}{n}+\frac{n-1}{n}I_{n-2}$（相差积分常数）。初值为 $I_1=-\cos x+C$，$\displaystyle I_2=\frac{x}{2}-\frac{\sin(2x)}4+C$。

</details>

## 427　例14

[第 341 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-341)

设 $\displaystyle I_n=\int\tan^n x\,dx$，推导 $I_n$ 与 $I_{n-2}$ 的关系。

<details>
<summary>展开手写答案与核对</summary>

对整数 $n\ge2$，在 $\cos x\ne0$ 的区间上有 $\tan^2x=\sec^2x-1$。于是 $\displaystyle I_n=\int\tan^{n-2}x\,d(\tan x)-I_{n-2}=\frac{\tan^{n-1}x}{n-1}-I_{n-2}$（相差积分常数）。初值：$I_1=-\ln|\cos x|+C$，$I_2=\tan x-x+C$。

</details>

## 428　例15

[第 341 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-341)、[第 342 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-342)

设 $a>0$，$\displaystyle I_n=\int\frac{dx}{(x^2+a^2)^n}$，推导 $I_n$ 与 $I_{n+1}$ 的关系。

<details>
<summary>展开手写答案与核对</summary>

分部积分，$\displaystyle I_n=\frac{x}{(x^2+a^2)^n}+2n\int\frac{x^2}{(x^2+a^2)^{n+1}}\,dx$。把 $x^2$ 写成 $(x^2+a^2)-a^2$，最后一项变为 $2n(I_n-a^2I_{n+1})$。故 $\displaystyle I_{n+1}=\frac{(2n-1)I_n+x/(x^2+a^2)^n}{2na^2}$（$n\ge1$，相差积分常数）。初值为 $\displaystyle I_1=\frac1a\arctan\frac xa+C$。

</details>

原页分部积分后的乘积项 $x/(x^2+a^2)^n$ 后多写了 $dx$，整理时删去该微分符号。

## 429　例16

[第 343 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-343)

求不定积分 $\displaystyle I=\int x^4e^{2x}\,dx$。

<details>
<summary>展开手写答案与核对</summary>

对 $x^4$ 逐次求导，对 $e^{2x}$ 逐次积分，按交错符号合并，得 $\displaystyle I=e^{2x}\left(\frac{x^4}{2}-x^3+\frac{3x^2}{2}-\frac{3x}{2}+\frac34\right)+C$。

</details>

## 430　例17

[第 343 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-343)

求不定积分 $\displaystyle I=\int e^{2x}\sin(3x)\,dx$。

<details>
<summary>展开手写答案与核对</summary>

原页两次分部积分，得到 $\displaystyle I=\tfrac12e^{2x}\sin(3x)-\tfrac34e^{2x}\cos(3x)-\tfrac94 I$（略去积分常数）。整理得 $\displaystyle I=\frac{e^{2x}}{13}\bigl(2\sin(3x)-3\cos(3x)\bigr)+C$。

</details>

原页止于含 I 的等式，最后一步为移项整理。

[返回题库目录](README.md)
