# 有限组带噪磁窗的非线性预测上界

固定一枚正的紧支光滑体磁窗，以自身标准差归一为 $X$，记 $d=3-E X^4$。令 $Y=(Y_1,\ldots,Y_m)$ 为按同一方差因子归一的固定光滑体窗，允许带号并位于不同位置。取 $Z=Y+\eta N$，$N$ 为独立标准高斯向量。写 $a=(\Sigma_Y+\eta^2I)^{-1}E[YX]$，以及
\[
  G(Y,\eta)=E\big(E[X\mid Z]-a^{\mathsf T} Z\big)^2 .
\]
以下常数可依赖形状、$m$ 和固定噪声，均与原宽 $R$ 无关。在三维临界原格上有

* 每个固定 $\eta>0$ 都有某个 $\alpha>0$ 使 $G(Y,\eta)\le C d^\alpha$。
* 当 $\eta^2>mV$ 时，$G(Y,\eta)\le C d^2$。这里 $V$ 是下文正包络的统一方差上界，可在选噪声前确定。
* 若 $Y_0=\theta X$ 且 $E[XY_0]\ge\delta>0$，那么任意两档不同的固定正噪声给 $\max_{i=1,2}G(Y_0,\eta_i)\asymp_\delta d^2$。故在这些宽上，上述大噪声范围内的任一固定多窗实验，其超出线性预测的方差至多为两档单镜像实验较大值的常数倍。

第一条把小噪声实验的正增益定量传回同一原宽上的单窗四阶缺口；小噪声多窗上界的指数未在此定为二。各报告乘以已知一致有界的系数仍适用，例如采用有双侧方差比较的窗自身规范。

## 正源控制混合系数

用 $D(f_1,f_2,f_3,f_4)$ 表负四阶累积量，$f$ 同时指格点磁源及其线性磁读数。取一枚系数非负的包络 $H$，逐站盖住各 $|Y_j|$ 和 $X$ 的**系数绝对值**。具体可在原宽用有限个 $X$ 的平移之和乘固定常数，利用正平台覆盖全部紧支撑，并将平移取整。因而 $E H^2\le V$，且对 $F=X,Y_1,\ldots,Y_m$，
\[
  D(|F|,H,H,H)\le C d .
\]
确实，四端电流测度为正，四个非负源的缺口至多为四个单源缺口的几何平均。展开有限平移并用平移不变性即得。同一 Hölder 不等式直接给 $0\le D(X,Y_0,Y_0,Y_0)\le d$；代入两档镜像公式即证第三条。[原模型四源 Hölder 界 (1)–(3)](../../critical-3d-ising-lorentzian/work/first-order-current-diagonal.md) · [镜像增益 (1)、(2)、(5)](mirror-regression.md)

置 $M(w)=Ee^{w\cdot Y}$ 及
\[
 S_F(w)=E[F(w\cdot Y)]M(w)-E[F e^{w\cdot Y}] .
\]
在 $n$ 个给定槽 $f_1,\ldots,f_n$ 上，此差的第 $n$ 阶导数为
\[
 \sum_{i=1}^n E[F f_i] E\!\prod_{j\ne i}f_j-E\!\left[F\prod_j f_j\right] .
\]
其逐站核非负。对 $n$ 为奇数和各槽为单站时，取全源电流与独立真空。含 $F$ 的分量必含另一枚标记，因为每个分量有偶数枚标记。对所有可选标记作并上界，再切换 $F$ 与该标记到第二色，即得上式非负。重复标记也按标记数计，切换源集按模二。偶数 $n$ 由翻号全为零。因此绝对值可逐槽以 $|F|,H,\ldots,H$ 控制。对这个单方向正源，[镜像回归 (4)](mirror-regression.md) 按方差还原后给 $S_{|F|}(zH)\preceq D(|F|,H,H,H)z^3 e^{V z^2/2}/6$，这里 $S_{|F|}(zH)$ 表示观测窗只取 $H$。应用于 $n=2k+3$ 和 $|\beta|=n$ 即得
\[
 |[w^\beta]S_F(w)|\le C d\,\frac{n!}{\beta!}\frac{(V/2)^k}{k!}.       \tag{1}
\]
同阶混合导数都受同一个纯方向导数控制，故各项系数带有多项式展开的组合因子 $n!/\beta!$。上述逐站非负性可先在零场有限自由盒证明，再耗尽到无限自由态。正源单方向系数界也按固定阶的矩传递。

## 从系数估计到实际回归

设 $p$ 为 $Z$ 的密度，$h(z)=p(z)(E[X\mid Z=z]-a^{\mathsf T}z)$。其 Laplace 变换为 $e^{\eta^2 w\cdot w/2}T(w)$，其中
\[
 T=-S_X+\sum_j a_j S_{Y_j}.
\]
此式由 $E[YX]=(\Sigma_Y+\eta^2I)a$ 消去全部线性项。$a$ 一致有界，故 (1) 同样控制 $T$。对噪声密度 $\gamma_\eta$，Jensen 给 $p/\gamma_\eta\ge\exp[-\operatorname{tr}\Sigma_Y/(2\eta^2)]$。于是
\[
 G=\int h^2/p\le C\int h^2/\gamma_\eta,\qquad
 \int h^2/\gamma_\eta=\sum_\beta \beta!\,\eta^{-2|\beta|}|[w^\beta]T|^2 .
\]
后式是以 $z/\eta$ 作变量的概率论 Hermite 展开。每个固定原宽的磁窗有界，$h/\gamma_\eta$ 的增长至多为线性因子乘 $e^{C_R|z|}$，故 Parseval 可先逐宽使用。由 $\sum_{|\beta|=n}1/\beta!=m^n/n!$，第 $2k+3$ 次的贡献至多
\[
 C d^2\,\eta^{-2n}m^n n!\,(V/2)^{2k}/(k!)^2 .
\]
相邻两项之比趋于 $(mV/\eta^2)^2$。求和得到大噪声上界。

在任意 $\eta>0$，由 (1) 和多项式定理，$|T(is)|\le Cd\,\|s\|_1^3 e^{mV|s|^2/2}$。直接用特征函数及一阶矩又给 $|T(is)|\le C(1+|s|)$。取 $0<\theta<\min(1,\eta^2/(mV))$，两上界分别取 $\theta$ 和 $1-\theta$ 次幂相乘。Fourier 反演中的 $e^{-\eta^2|s|^2/2}$ 使乘积可积，故 $\sup_z|h(z)|\le C d^\theta$。在 $|z|\le L$，由上面的 Jensen 密度下界，
\[
 \int_{|z|\le L}h^2/p\le C d^{2\theta}(1+L)^m e^{L^2/(2\eta^2)} .
\]
在补集，回归残差有统一四阶矩（条件 Jensen）；各带号 $Y_j$ 的偶次矩至多为包络 $H$ 的对应矩，Wick 上界使 $Z_j$ 次高斯，方差代理为 $V+\eta^2$。因此尾积分至多 $C\exp[-L^2/(4m(V+\eta^2))]$。取 $L^2=\theta\eta^2\log(1/d)$，对 $0<d<1/2$ 即可取 $\alpha=\theta\eta^2/[4m(V+\eta^2)]$。其余 $d$ 由 $G\le1$ 或 (1) 直接处理。
