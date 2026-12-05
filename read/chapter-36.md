# 第二类换元法

[返回题库目录](README.md)

## 404　第二类换元公式（原页无编号）

[第 327 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-327)

设 $f$ 连续，$u=g(x)$ 在所选区间上严格单调且有连续导数。从复合函数求导法则说明如何把 $\int f(u)\,du$ 转成关于 $x$ 的不定积分，再换回原变量。

<details>
<summary>展开证明</summary>

设 $F^\prime=f$。链式法则给出 $\frac{d}{dx}F(g(x))=f(g(x))g^\prime(x)$，所以 $\int f(g(x))g^\prime(x)\,dx=F(g(x))+C$。若右边的换元积分算得 $H(x)+C$，可用所选区间上的反函数得到 $\int f(u)\,du=H(g^{-1}(u))+C$。原页举 $a>0$：取 $u=a\cos\theta$、$0\le\theta\le\pi$ 时，$\sqrt{a^2-u^2}=a\sin\theta$；取 $u=a\sin t$、$-\pi/2\le t\le\pi/2$ 时，根式为 $a\cos t$。

</details>

原页“理论基础：复合函数求导”之后以箭头区分换元、凑微分，并标注“换元一一对应”。三角、倒数、整体、万能公式、双曲换元是方法清单，未拆作五道题。

## 405　例1

[第 328 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-328)

设 $a>0$，求不定积分 $\displaystyle\int\sqrt{a^2-x^2}\,dx$。

<details>
<summary>展开手写答案与核对</summary>

令 $x=a\cos\theta$，$0<\theta<\pi$，则积分为 $-a^2\int\sin^2\theta\,d\theta$。降幂积分，代回并把常数并入 $C$，得 $\displaystyle\frac{x}{2}\sqrt{a^2-x^2}+\frac{a^2}{2}\arcsin\frac{x}{a}+C$。

</details>

第327页下半页列换元公式，第328页上半页给出例题和解答。

## 406　例2

[第 328 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-328)、[第 329 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-329)

设 $a>0$，求不定积分 $\displaystyle\int\frac{dx}{\sqrt{a^2+x^2}}$。

<details>
<summary>展开手写答案与核对</summary>

第328页用 $x=a\tan\theta$，原式化为 $\int\sec\theta\,d\theta$。第329页改令 $x=a\sinh t$，原式化为 $\int dt=t+C$。两法都得 $\ln(x+\sqrt{x^2+a^2})+C$。

</details>

第329页“再求例2”是同一例题的第二种解法。

## 407　例3

[第 330 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-330)、[第 331 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-331)

求不定积分 $\displaystyle I=\int\frac{dx}{\sqrt{x^2-a^2}}$，其中 $a>0$。

<details>
<summary>展开手写答案与核对</summary>

在 $x>a$ 与 $x<-a$ 两个区间分别取 $x=a\sec t$，根式化为 $a|\tan t|$。当 $0<t<\pi/2$ 时积分化为 $\int\sec t\,dt$；当 $\pi/2<t<\pi$ 时化为 $-\int\sec t\,dt$。利用 $(x-\sqrt{x^2-a^2})(x+\sqrt{x^2-a^2})=a^2$ 吸收常数后，两支均可写成 $\ln|x+\sqrt{x^2-a^2}|+C$，积分常数可分别取值。

</details>

第330页分两支代换，第331页第一行接写第二支的统一结果。

## 408　例4

[第 331 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-331)、[第 332 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-332)

求不定积分 $\displaystyle I=\int\frac{dx}{x^2\sqrt{1+x^2}}$。

<details>
<summary>展开手写答案与核对</summary>

用 $x=\tan\theta$，其中 $-\pi/2<\theta<\pi/2$、$\theta\ne0$，积分化为 $\int(\cos\theta/\sin^2\theta)\,d\theta=-1/\sin\theta+C=-\sqrt{1+x^2}/x+C$。原页另一法令 $x=1/t$，所得 $-\int |t|/\sqrt{1+t^2}\,dt$ 按 $t$ 的正负分类后得到同一表达式。

</details>

第331页两种解法，第332页页首接写倒数换元法的负半轴结论。

## 409　例5

[第 332 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-332)

求不定积分 $\displaystyle\int\frac{dx}{\sqrt{e^x+1}}$。

<details>
<summary>展开手写答案与核对</summary>

令 $t=\sqrt{e^x+1}>1$，则 $dx=2t\,dt/(t^2-1)$，积分化为 $\int[1/(t-1)-1/(t+1)]\,dt=\ln|(t-1)/(t+1)|+C$。代回得 $\ln\left|\frac{\sqrt{e^x+1}-1}{\sqrt{e^x+1}+1}\right|+C$。原页第二法提出 $e^{-x/2}$ 并令 $u=e^{-x/2}$，得 $-2\ln(e^{-x/2}+\sqrt{e^{-x}+1})+C$。

</details>

## 410　例6

[第 332 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-332)、[第 333 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-333)

求不定积分 $\displaystyle\int\frac{dx}{e^x+e^{x/2}}$。

<details>
<summary>展开手写答案与核对</summary>

令 $t=e^{-x/2}$，用 $dt=-\tfrac12e^{-x/2}\,dx$ 化为 $-2\int \frac{t}{1+t}\,dt=-2[t-\ln(1+t)]+C$。代回得 $-2[e^{-x/2}-\ln(1+e^{-x/2})]+C$。

</details>

第332页底部起题，第333页顶部完成换元。

## 411　例7

[第 333 页](https://web.goodnotes.com/s/MJbDtYQRseZYpHrdMvT74z#page-333)

求不定积分 $\displaystyle\int\frac{dx}{5+4\sin x}$。

<details>
<summary>展开手写答案与核对</summary>

按原页用万能代换 $t=\tan(x/2)$，则 $\sin x=2t/(1+t^2)$，$dx=2\,dt/(1+t^2)$。积分化为 $2\int dt/(5t^2+8t+5)=\tfrac25\int dt/[(t+4/5)^2+9/25]$，得 $\tfrac23\arctan\!\left(\frac{5\tan(x/2)+4}{3}\right)+C$。该表达式在半角代换可用的各区间成立。

</details>

第333页例7旁有两枚红星及“万能公式”标注。

[返回题库目录](README.md)
