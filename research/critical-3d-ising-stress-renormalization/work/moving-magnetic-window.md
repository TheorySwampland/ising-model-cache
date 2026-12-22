# 移动有限组内磁窗时真实条件律的平方根导数

固定原临界磁切线、立方 $D$ 和其闭包外的全部磁观测 $\mathcal A$。取一条实参数光滑曲线 $f_j(s)\in C_c^\infty(D)$，$j=1,\dots,d$。在一个固定紧参数区间上，所有窗和导数有共同紧支撑，且每一 $s$ 的这组窗都线性无关。令 $P_s$ 为外部观测连同 $Z_s=(X(f_1(s)),\ldots,X(f_d(s)))$ 的**实际联合律**。这包括由任意支在 $D$ 中的光滑位移场的流真实搬动各个内窗。固定区间内点 $s_0$，则 $P_s\sim P_{s_0}$，且在 $L^2(P_{s_0})$ 中有
$$
 {2\over s-s_0}\left(\sqrt{dP_s/dP_{s_0}}-1\right)
                  \longrightarrow S_{s_0}, \qquad
 S_{s_0}=\frac{\partial_s p_{s_0}(z|\mathcal A)}{p_{s_0}(z|\mathcal A)}. \tag{1}
$$
这里 $p_s$ 是给定 $\mathcal A$ 的内窗密度。相同的平方根差商在几乎每个固定外部条件律中也强收敛；条件二范数误差的每个固定外部 $L^q$ 都趋零。证明用到[原格 Fourier 条件估计](conditional-block-moment.md)及[原切线的有号磁窗在给定外场后的严格正性](https://github.com/TheorySwampland/ising-model-cache/blob/d991c6ef76f3c8e3cf3bcaf44b466373d17a20db/research/critical-3d-ising-uniqueness-scale-path/work/positive-smooth-projection.md)。正性原稿允许所有窗支撑重合，只要求它们限制到未揭示开集后线性无关。这里的平方根导数跟踪整条随 $s$ 形变的有限维磁律，内窗的微分一般可离开其原线性张成。

## 参数导数的条件 Fourier 衰减

写 $\Psi(s,\xi)=\mathbb E[e^{i\xi\cdot Z_s}|\mathcal A]$。可对外部联合律使用场的条件概率核，或只对可数稠密参数处的窗及其全部导数的读数取条件核。任一紧子区间上，$X$ 对这些测试的参数导数具有连续样本，且各导数的上确界有全部固定磁矩。后者只需在一个点取值、再沿区间积分下一阶导数，应用磁矩上界。于是可选择几乎处处随参数光滑的条件特征函数。对任意 $m$ 和有限 $q$，
$$
 \sup_s\|\partial_s^m\Psi(s,\xi)\|_{L^q(\mathcal A)}
                     \le C_{m,q}\exp(-c_{m,q}|\xi|^{2/5}).             \tag{2}
$$
对 $m=0$ 是条件磁窗估计。对 $m>0$，设 $|\xi|=\lambda\ge1$、$e=\xi/\lambda$。微分产生的项是至多 $\lambda^m$ 乘以
$$
 \mathbb E\left[e^{i\lambda X(e\cdot f(s))}
                   \prod_{\ell=1}^k X(g_\ell(s,e))\,\middle|\,\mathcal A\right],
 \qquad k\le m,
$$
各 $g_\ell$ 是 $e\cdot f$ 的若干参数导数。从辅助特征函数
$\psi(a)=\mathbb E[\exp(i\lambda X(e\cdot f)+i\sum a_\ell X(g_\ell))|\mathcal A]$
在 $a=0$ 对每个变量各微分一次即可读出此项。对 $|a|\le1$、$\lambda$ 足够大，这里合成源除以 $\lambda$ 后在一个固定大小的内盒上仍有一致下界且同号。理由是参数和方向的紧性、每个 $s$ 的线性无关以及 $g_\ell$ 的统一上界。故 $\sup_{|a|\le1}\|\psi(a)\|_q\le C e^{-c_q\lambda^{2/5}}$，即使导数窗间线性相关也成立。用共同步长 $u$ 的前向混合差商取上述导数，误差外部 $L^q$ 至多 $C_{k,q}u$，因 $k+1$ 阶辅助导数由原磁矩统一控制。差商本身至多 $C_k u^{-k} e^{-c_q\lambda^{2/5}}$。取 $u=\exp[-c_q\lambda^{2/5}/(2k+2)]$，并吸收 $\lambda^m$，给 (2)。小频率直接用磁矩。

在 (2) 中再多取一阶参数导数，沿 $s$ 积分便得在外部 $L^q$ 之前对 $s$ 取上确界的对应估计。乘任意频率幂作 Fourier 反演，得到联合光滑密度版本 $p(s,z)$，其各混合导数在 $(s,z)$ 上的上确界有所有有限外部矩。密度非负，参数有共同的条件质量矩上盖 $\mathbb E[(1+\sup_s|Z_s|)^N|\mathcal A]$。如[带权密度估计](conditional-magnetic-density.md)的局部平均证明，$\sup_s p(s,z)$ 也有任意多项式尾上盖（随机系数有所有有限矩）。在更小的紧参数区间上，以缩短步长的高阶差分作用于 $s$ 或 $z$，用上一步的任意高阶导数上界控制余项，即把同一结论传给所有固定混合导数。具体对一个 $k$ 阶导数可取步长 $(1+|z|)^{-M}$，差商的分子用 $O((1+|z|)^{-(k+1)M})$ 的密度界，误差用 $k+1$ 阶导数界乘该步长。因而其尾至少有 $(1+|z|)^{-M}$，其中 $M$ 可任定。

## 平方根路径和可读出的信息

相对于固定参考 $\mathcal L(\mathcal A)\,dz$，各 $P_s$ 的密度即 $p(s,z)$。每个固定 $s$ 由所引有号窗的正性定理，几乎每个外部条件下 $p(s,z)>0$ 对所有 $z$ 成立，给等价性。在 $s_0$ 邻域内，非负函数的一维 Taylor 界如[条件 Fisher 积分](conditional-magnetic-density.md)给
$$
 \frac{|\partial_s p(s,z)|^2}{p(s,z)}
    \le C\big(p(s,z)+\sup_{|r-s_0|\le a}|\partial_r^2 p(r,z)|\big)
                \quad(|s-s_0|<a/2,\ p(s,z)>0).
$$
这里 $a>0$ 固定在参数区间内，常数允许依赖 $a$。右边按上一节可取任意可积空间权尾，系数有全部有限外部矩。用 $p+\epsilon$ 的平方根再令 $\epsilon\downarrow0$，即在整段（包括可能为零的参数点）得共同的平方根 Lipschitz 上盖。固定 $s_0$ 的严格正性给几乎处处逐点导数。支配收敛遂得平方根在参考测度 $L^2$、以及条件 $L^2(dz)$ 中的强导数，条件误差的高阶外矩同理。换回 $P_{s_0}$ 就是 (1)。

对任一内磁多项式 $P$、有界外部变量 $H$，微分实际联合律给
$$
 \mathbb E[H S_{s_0}P(Z_{s_0})]
  = \sum_j\mathbb E[H(\partial_j P)(Z_{s_0})X(\dot f_j(s_0))].
$$
这里也可用刚证的密度导数尾直接微分积分。$S_{s_0}$ 正是[有限槽条件分部积分](conditional-magnetic-density.md)给出的最小投影。若对固定 $s$ 扩大观测窗族，较小族的得分就是较大族得分的条件期望。因为测试多项式在实际联合律的条件柱测试中稠密：对内变量以多项式乘任一有界外函数，正窗次高斯上盖给矩确定性，也给带任一平方可积权的指数矩唯一性。因此 Fisher 信息随纳入更多磁窗单调增加。

在局部膨胀的真实流上，可选择一列递增的有限内窗族，使这些有限 Fisher 信息趋于无穷。直接取[膨胀的两磁实验](local-deformation-singularity.md)中实验用到的所有窗，逐级保留以前的窗、删去线性冗余即可。该文的中心化磁平方平均 $A_n$ 有 $\|A_n\|_2\to0$ 而膨胀响应的绝对值至少一，故第 $n$ 族的 $\|S_{0,n}\|_2\ge1/\|A_n\|_2$。由此每个固定族的实际平方根导数和整场局部形变所需的无界普通信息在同一磁律中同时得到。
