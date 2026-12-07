# 从条件磁压强读取排序簇的渐近常数

固定原正窗，取任一原 FK 几何与场的联合切线。记 $u_1\ge u_2\ge\cdots\ge0$ 为留下的簇质量，$D$ 为确定的零质量尘方差。对实强源 $s\ge0$，定义
\[
 G_\omega(s)=\log\mathbb E_{\rm col}(e^{sX}\mid\omega)-Ds^2/2
                  =\sum_i\log\cosh(su_i),\qquad P(s)=\mathbb E_{\rm FK}G_\omega(s).
\]
这里是给定几何后对颜色取矩母函数，再对几何平均其对数。对任意 $1<p<2$，若**有正概率**在单个几何上 $j^{1/p}u_j$ 收敛到有限正值，则存在确定的 $b>0$，使几乎处处及在确定压强上都有
\[
 j^{1/p}u_j\longrightarrow b^{1/p},\qquad
 t^p\#\{i:u_i>t\}\longrightarrow b\quad(t\downarrow0),\qquad
 \frac{G_\omega(s)}{s^p},\ \frac{P(s)}{s^p}\longrightarrow b C_p\quad(s\to\infty),
 \quad C_p=\int_0^\infty z^{-p}\tanh z\,dz .                                     \tag{1}
\]
反之，只要 $P(s)/s^p$ 有有限正极限，就推出所有这些极限。给定 $p$ 时，能否取得确定渐近常数是这条联合切线的性质。适用范围包括 (但不限于) [排序上下界已由单臂推出](one-arm-rank.md) 的切线；该上下界本身不推出常数存在。

## 排除样本间的强源漂移

[原格点的条件压强集中 (6)](quenched-window-tail.md)传递到每条联合切线：对每个 $s>0$ 有
\[
      \mathbb P(|G_\omega(s)-P(s)|>x s)\le C e^{-cx}.
\]
事实上有限秩的簇质量、全窗 $Q$ 及每个固定 $s$ 的条件压强可一同取极限。尾部的 $\log\cosh(su)$ 与 $s^2u^2/2$ 之差绝对值之和至多 $C s^4 Q^2/(J+1)$；$Q$ 矩一致有界，故期望也传递。减去的 $Ds^2/2$ 是确定量。在整数 $s$ 取 $x=K\log(2+s)$ 用 Borel–Cantelli。由 $0\le G_\omega'(s)\le s\sum_i u_i^2$、$P'(s)\le s\mathbb EQ$ 插值可得
\[
           G_\omega(s)-P(s)=O_\omega(s\log(2+s))\quad\text{几乎处处}.            \tag{2}
\]
所以一个正概率事件上的 $G_\omega(s)/s^p$ 若收敛，确定的 $P(s)/s^p$ 必收敛到同一极限；再由 (2)，几乎每个样本均如此。

## Mellin 核识别计数函数

以下为逐几何的计算。写 $N(t)=\#\{u_i>t\}$。逐簇积分给精确式
\[
                  G(s)=\int_0^\infty N(z/s)\tanh z\,dz .                        \tag{3}
\]
若 $t^pN(t)\to b$，它在整个正半轴有界（$u_1$ 有限）；由控制收敛，$G(s)/s^p\to b C_p$。排序和计数的两个极限由单调广义逆互推，包括并列质量。

若 $G(s)/s^p\to a>0$，$N(t)\log\cosh1\le G(1/t)$ 给函数 $n(x)=e^{-px}N(e^{-x})$ 有界。在 $s=e^x$，(3) 除以 $s^p$ 成为卷积 $(k*n)(x)$，$k(y)=e^{(1-p)y}\tanh(e^y)\in L^1(\mathbb R)$。其 Fourier 变换没有实零点。具体地取 $w=2-p-i\xi$，由分部积分及 Mellin 变换得到
\[
 \widehat k(\xi)=
 \frac{2^{2-w}\Gamma(w)\,(1-2^{2-w})\zeta(w-1)}{p-1+i\xi}.
\]
这里 $\int_0^\infty z^{w-1}\operatorname{sech}^2 z\,dz$ 先在 $\Re w>2$ 将 $\operatorname{sech}^2z$ 展为指数级数计算，再在 $\Re w>0$ 解析延拓，$w=2$ 处乘积的奇点可去。所用直线上 $-1<\Re(w-1)<0$，由 zeta 函数的函数方程及右半面 Euler 乘积没有零点；其它因子也不为零。[DLMF 的函数方程](https://dlmf.nist.gov/25.4) · [零点范围](https://dlmf.nist.gov/25.10)

据 [Wiener Tauberian 定理](https://encyclopediaofmath.org/wiki/Wiener_Tauberian_theorem)，用任一积分为一的 $L^1$ 核替换 $k/C_p$，与 $n$ 的卷积都趋于 $a/C_p$。分别对 $[x,x+h]$ 和 $[x-h,x]$ 取平均，利用 $e^{px}n(x)$ 非减，前向均值至少为 $e^{-ph}n(x)$，后向均值至多为 $e^{ph}n(x)$。令 $h\downarrow0$ 得 $n(x)\to a/C_p$。结合 (2) 即证 (1)。

## 固定几何的尾振幅

记 $Y=\sum_i\varepsilon_i u_i$ 为保留簇的颜色和。若 (1) 成立，置 $a=b C_p$，则几乎处处
\[
 \lim_{x\to\infty}\frac{-\log\mathbb P_{\rm col}(Y>x\mid\omega)}{x^{p/(p-1)}}
    =(p-1)p^{-p/(p-1)}a^{-1/(p-1)} .                                         \tag{4}
\]
当 $D=0$ 时这直接适用于原切线磁化。Chernoff 上盖取 $t=(x/(pa))^{1/(p-1)}$。下盖在固定几何用 $e^{sY-G(s)}$ 倾斜：对任何 $\eta>0$，倾斜律使 $|Y/(a s^{p-1})-p|\le\eta$ 的概率趋一，因为 $G((1\pm\lambda)s)-G(s)=a s^p[(1\pm\lambda)^p-1+o(1)]$，取充分小的固定 $\lambda>0$ 再用 Chernoff 即可。令 $x=(p-2\eta)a s^{p-1}$，在该区间用原权重 $e^{-sY+G(s)}$ 的下界，最后令 $\eta\downarrow0$，得 (4)。该振幅只读取排序质量的小质量端；固定头部及跨格距的联合几何仍须另外选择。
