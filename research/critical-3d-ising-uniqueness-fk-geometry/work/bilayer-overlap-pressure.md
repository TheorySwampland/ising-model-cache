# 三维 Ising 双层的重叠压强

在两份三维最近邻零场 Ising 态上加同站铁磁键，Gibbs 权乘 $\exp(h\sum_x\sigma_x\tau_x)$。记每个原格点的无限体积无量纲压强为 $p_\beta(h)$，$F_\beta(h)=p_\beta(h)-p_\beta(0)$。在未加层间键的态中写 $G_\beta(x)=\langle\sigma_0\sigma_x\rangle_\beta^{\mathrm f}$，$B_R(\beta)=\sum_{|x|_\infty\le R}G_\beta(x)^2$。泡图恰是独立两层中两个原点 FK 簇在盒内交集的期望体积，也是 $\sigma_x\tau_x$ 的盒磁化率。

1. 对 $\beta<\beta_c$，置 $\chi=\sum_xG_\beta(x)$、$B=B_\infty(\beta)$、$z=h\chi$。有
\[
  \frac{B}{\chi^2}(z-1+e^{-z})\le F_\beta(h)
                  \le\frac{h^2 B}{2(1-z^2)}\quad (0\le z<1).                \tag{1}
\]
左界适用于全部 $h\ge0$。因而沿每一条 $h>0$、$h\chi\to0$ 的路径，$F_\beta(h)\sim h^2 B/2$，左右层间重叠密度 $p'_{\beta,\pm}(h)\sim hB$。在临界温度趋近过程中，梯度与二次压强使用的系数都是该温度的完整泡图。

2. 写 $F=F_{\beta_c}$。取[原格逐尺度振幅定理](../../critical-3d-ising-uniqueness-source-flow/work/all-scale-marginal-amplitude.md)中的 $\sigma>0$，则
\[
 \lim_{h\downarrow0} \frac{F(h)}
 {h^2\log(1/h)\,[\log\log(1/h)]^{2\sigma}}=\infty .                        \tag{2}
\]
同一结论适用于用 $p'_{\beta_c,-}(h)$ 取代分子并把分母的 $h^2$ 改为 $h$。此推论继承[平面删键推出的滑动增长与轴向两点比较](../../critical-3d-ising-uniqueness-source-flow/work/separator-scale-rigidity.md)及逐尺度振幅定理中加权四点树图和有限强度清除估计的仓内证明状态。仅用已发表的反射输入也有 $F(h)\ge c h^2\log(1/h)$，其亚临界推广见末节。

3. 设 $D,u$ 分别是 $\log\chi_R(\beta_c)/\log R$ 的上、下极限，则
\[
 \liminf_{h\downarrow0}\frac{\log F(h)}{\log h}\le\frac3D,\qquad
 \limsup_{h\downarrow0}\frac{\log F(h)}{\log h}\le\frac3u .                 \tag{3}
\]
这里不要求压强指数、磁化率指数或原格距全序列的场极限存在。

## 亚临界压强的两侧估计

先在有限自由盒 $V$ 中写 $g_{ij}=\langle\sigma_i\sigma_j\rangle_{\beta,V}^{\mathrm f}$、$T_i=\sigma_i\tau_i$、$m_i=\langle T_i\rangle_h$、$B_V=|V|^{-1}\sum_{ij}g_{ij}^2$。在具有层间键的真实 Gibbs 态，第二 GKS 不等式给 $\operatorname{Cov}_h(T_i,T_j)\ge0$，且 $\langle T_iT_j\rangle_h\ge\langle T_iT_j\rangle_0=g_{ij}^2$。于是
\[
 \operatorname{Cov}_h(T_i,T_j)\ge[g_{ij}^2-m_i m_j]_+
                         \ge g_{ij}^2-g_{ij}\sqrt{m_i m_j}.
\]
由 $m_i\ge0$、$\sqrt{m_i m_j}\le(m_i+m_j)/2$ 及 $\sum_jg_{ij}\le\chi$，每格点压强满足 $p_V''(h)\ge B_V-\chi p_V'(h)$，且 $p_V'(0)=0$。解此微分不等式再积分即得 (1) 的有限盒下界，且 $p_V'(h)\ge (B_V/\chi)(1-e^{-z})$。沿增长立方体，$B_V\to B$ 由自由盒单调收敛和盒内部位移计数得到。

上界在未加层间键的两份独立有限盒中求指数矩。把 $\mathbb E(\sum_i T_i)^{2k}$ 逐项写成一层偶相关的平方，零场 Wick 配对上界使之至多为两独立中心高斯向量（各自协方差矩阵 $g$）内积的同阶矩。奇数阶均为零。因 $\|g\|_{\rm op}\le\chi$，两高斯向量的指数矩为 $\det(I-h^2g^2)^{-1/2}$；逐特征值用 $-\log(1-s)\le s/(1-z^2)$，再除以体积，得到 (1) 的上界。两端在 $z\to0$ 时均为 $(1+o(1))h^2B/2$。对任意固定 $0<\varepsilon<1$ 在 $(1\pm\varepsilon)h$ 同时使用该估计，以凸割线夹住两侧导数，再令 $\varepsilon\downarrow0$。

同一窗口还保持双层模型的自发磁化为零。更精确地，以一层中的一站为起点，对两层全部终点求和的实际双层磁化率，以及每站的层间重叠，分别满足
\[
 \chi_{\mathrm{双层}}(\beta,h)\le\frac{\chi}{1-h\chi},\qquad
 \frac{B}{\chi}(1-e^{-h\chi})\le p'_{\beta,-}(h)
      \le p'_{\beta,+}(h)\le\frac{hB}{1-h^2\chi^2},\quad 0<h\chi<1.          \tag{1a}
\]
在有限自由双层图令 $Q(h)$ 为完整自旋二点矩阵、$Q(0)=\operatorname{diag}(g,g)$，$J$ 为交换同站两层的置换矩阵。对每条层间边求导并用零磁场四点 Lebowitz 上界，逐个矩阵元有 $Q'\le QJQ$。所有矩阵元非负，这个二次常微分方程的右边按各元递增。因此直到 $h\chi<1$，
\[
 Q(h)\le (I-h Q(0)J)^{-1}Q(0)
       =\sum_{n\ge0}h^n (Q(0)J)^nQ(0)
\]
逐元成立。可对有限维常微分方程用比较定理，或将右边的等式解从稍大的正初值开始再让增量趋零。用行和即得 (1a) 第一式。在不同层的同站，只剩奇数 $n$，两个层间对角块的平均对角线均至多 $|V|^{-1}\operatorname{tr}[h g^2(I-h^2 g^2)^{-1}]\le h B_V/(1-z^2)$。结合前面的导数下界，在任一紧子区间积分后穷尽自由盒，再取左右差商，就得到 (1a) 的压强导数界。

亚临界单层的 $G_\beta$ 指数衰减。对每个 $h\chi<1$ 可选 $a>0$ 使 $h\sum_x e^{a|x|}G_\beta(x)<1$；用此加权行和估计同一几何级数，双层自由态两点亦指数衰减。对自发磁化，在有限自由图施加统一的正磁场 $H$，GHS 给每站磁化至多 $H\chi/(1-h\chi)$。先取无限体积，再令 $H\downarrow0$；正磁场 Ising 态唯一，所得正态磁化为零。这样所述窗口中的磁化率及双层压强都有直接的热力学解释。

## 由原临界盒转入正层间耦合

在两份原独立无限体积自由态中，对边长 $R$ 的格点块 $A$ 写 $S_A=\sum_{x\in A}\sigma_x\tau_x$。对各不交块，
$\mathbb E\prod_A e^{hS_A}\ge\prod_A\mathbb E e^{hS_A}$。事实上各指数按站点展开均是自旋单项式的非负线性组合，两份独立态本身就是层间耦合为零的铁磁双层模型，可逐次用第二 GKS 不等式。单块的 $S_A$ 对称，$\mathbb E e^{hS_A}\ge1+h^2\mathbb E S_A^2/2$，且
$cR^3 B_{\lfloor R/4\rfloor}(\beta)\le \mathbb E S_A^2\le R^3 B_R(\beta)$。以这些块平铺大盒，取每格点对数极限，就得到
\[
 F_\beta(h)\ge R^{-3}\log\!\left(1+c h^2 R^3 B_{\lfloor R/4\rfloor}(\beta)\right).
                                                                            \tag{4}
\]
左边等于在未耦合态中取层间键指数矩的压强增量：给定盒外配置后删除跨界最近邻边，误差至多为大盒的表面积乘常数。在任一 $h^2R^3 B_R(\beta)\le C_0$ 的尺度上 (4) 给 $F_\beta(h)\ge c(C_0)h^2 B_{\lfloor R/4\rfloor}(\beta)$。

临界时普通红外界给 $B_R\le CR$。取 $R\asymp h^{-1/2}$ 即得 $F(h)\ge c h^2B_{\lfloor R/4\rfloor}$。逐尺度振幅定理给每个固定形状环带内 $R^{3/2}G(x)/(\log\log R)^\sigma\to\infty$ 一致成立。在 $[\sqrt R,R/4]$ 的互不相交二幂环带内把两点函数平方求和，带数为 $\Theta(\log R)$，其最小有效振幅也趋于无穷，故 $B_{\lfloor R/4\rfloor}/[\log R(\log\log R)^{2\sigma}]\to\infty$。这证明 (2)。由凸性 $p'_{\beta_c,-}(h)\ge F(h)/h$。

为得 (3)，取 $h_R=(R^3B_R)^{-1/2}$。固定倍数半径上的泡图可比：MMS 在 $r<|x|_\infty\le4r$ 上给 $G(x)\le g_r$，且内盒 $\Lambda_{\lfloor r/3\rfloor}$ 上 $G(x)\ge g_r=G(re_1)$，因而 $B_{4r}-B_r\le C r^3g_r^2\le C'B_r$。故 $F(h_R)\ge cR^{-3}$。盒 Cauchy–Schwarz 给 $B_R\ge c R^{-3}\chi_R^2$，于是
\[
 \frac{\log F(h_R)}{\log h_R}
       \le\frac{6\log R+O(1)}{3\log R+\log B_R}
       \le\frac{3\log R+O(1)}{\log\chi_R+O(1)} .
\]
先沿选出 $D$ 的一列取极限。对于第二式，可只取二幂 $R$：相邻 $h_{2R},h_R$ 之比有统一正下界，由 $F$ 单调性，夹在其间的 $h$ 令分子上面的 $6\log R$ 至多多出 $O(1)$，而 $\log\chi_R/\log R\ge u-o(1)$。同理，两式左边若用 $p'_{\beta_c,-}(h)$ 取代 $F(h)$，相应右边分别减一。由于 $h>0$ 的层间键期望不超过一，所有这些压强有限。

## 已发表反射输入给出的温度一致下界

本节单独说明 $B_R(\beta)\ge c\log R$ 在 $4R\le L(\beta)$、$\beta$ 接近 $\beta_c$ 时的一致版本。$L(\beta)$ 是 Duminil-Copin–Panis 的 sharp length，$L(\beta_c)=\infty$。该文注 1.9 直接陈述临界 $B_{16R}^2\ge c\log R$。仓内已有更强的临界[累计泡图结论](../../critical-3d-ising-lorentzian/work/iterated-bubble-growth.md)，此处的温度一致推导只用其原反射不等式与 MMS。[Duminil-Copin–Panis，定理 1.2、1.3 及式 (1.11)、(1.19)](https://arxiv.org/abs/2404.05700)

令 $H_n=1+\sum_{k=1}^n k g_k$、$g_k=G_\beta(ke_1)$。将反射式用在 $4n$ 得 $1\le Cg_n[\chi_{4n}(\beta)+nH_{4n}]$。MMS 给 $\chi_{4n}(\beta)\le CnH_{4n}$，而轴向单调性给 $H_{4n}\le H_n+Cn^2g_n\le C'H_n$。故 $d_nH_n\ge c$，$d_n=H_n-H_{n-1}=n g_n$。只要 $n_0\le r\le R$ 且 $4R\le L(\beta)$，便有
\[
 H_R^2-H_r^2\ge c(R-r),\qquad
 \sum_{r<k\le R} k^2g_k^2
       \ge c\sum_{r<k\le R} d_k/H_k
       \ge c'\log(H_R/H_r)
       \ge c''\log\!\left(1+\frac{c(R-r)}{H_r^2}\right).
\]
第三步利用 $d_k/H_k\le C/k$。由 MMS，$|x|_\infty=\lfloor k/3\rfloor$ 的每个点均有 $G_\beta(x)\ge g_k$，故该轴平方和至多为 $C[B_R(\beta)-B_{\lfloor r/4\rfloor}(\beta)]$。固定 $r$ 即得所述对数界。(4) 随之给
\[
 F_\beta(h)\ge c h^2\log\big(\min\{L(\beta),h^{-1/2}\}\big)
\]
对充分小 $h>0$、充分大的 $L(\beta)$ 一致成立。另由文献式 (1.11) 的指数截尾红外上界 $\chi(\beta)\le C L(\beta)^2$，以及四点 Lebowitz 不等式给出的 $\chi'(\beta)\le C\chi(\beta)^2$，可得 $L(\beta)^2\ge c\chi(\beta)\ge c'/(\beta_c-\beta)$。所以 (1) 的真实二次系数至少以 $c\log(1/(\beta_c-\beta))$ 发散。临界处更强的 (2) 需要上文注明的全尺度输入。
