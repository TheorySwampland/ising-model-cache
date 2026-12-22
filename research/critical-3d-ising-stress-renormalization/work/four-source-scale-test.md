# 四源树图、单窗尺度流与高斯平移分支

取[基础输入](../input/foundation.md)的同一三维临界自由态、光滑固定窗 $\psi$ 与全部实尺度 $R=1/a$。写
$$
 V_R=\mathbb E\Big(\sum_z\psi(z/R)\sigma_z\Big)^2,\qquad
 u_R=\sqrt{V_R}/R^3,\qquad P_R=R^3 u_R^4=V_R^2/R^9 .
$$
因此磁场是 $X_R(f)=(R^3u_R)^{-1}\sum_x f(x/R)\sigma_x$。$P_R\asymp\chi_R^2/R^3$，下面在传递极限系数时用确切的 $P_R$。原缓存的[定性树图改进](https://github.com/TheorySwampland/ising-model-cache/blob/252803bf0bd20b57914b48c40f4b0d4e9fcae0ae/research/critical-3d-ising-lorentzian/work/marginal-current-tree.md)已证明当 $P_R$ 在一条子列有界时，该子列的每个磁聚点都是高斯。本稿允许 $P_R$ 发散，将改进树图的原系数与实际单窗尺度流一并保留。当改进后的系数在子列或其尺度轨道一端趋零时，得到高斯原磁切线及[包含重叠磁源的谱滤波 Ward 插入](spectral-contact.md)。它用实际四点树图控制完整四阶累积量。

## 平滑后连同碰撞一起取极限

令 $C_R=(R^3u_R^2)^{-1}\sum_zG(z)\delta_{z/R}$。沿一条律收敛子列它作为局部正测度收敛到极限协方差的差坐标核 $C=c\delta_0+k(x)dx$。这可由两窗卷积测试、MMS 及盒磁化率比较的局部质量界推出，亦可先用一个质量一近似恒等卷积光滑化。对固定紧支光滑 $f$，$C_R*|f|$ 在紧集上一致收敛到 $C*|f|$；正测度的局部质量一致有界，平移的 $|f|$ 构成连续紧族。若 $|w|$ 超过支撑半径的两倍且充分大，则 $|(C_R*|f|)(w)|\le C_f/(1+|w|)$，对 $w\in R^{-1}\mathbb Z^3$ 一致。此用[滑动红外界和 MMS](microscopic-shear-spectrum.md) $G(z)\le C(\chi_R/R^2)/|z|_\infty$（$|z|_\infty\ge R$），再用 $R^3u_R^2\asymp\chi_R$。因此四个卷积的乘积在差坐标的无穷远有一致可积尾。

记 $U^R_4$ 为磁四阶累积量。原四源的普通树图界 $0\le-U_4^{\rm lat}(x_1,\ldots,x_4)\le 2\sum_w\prod_i G(x_i-w)$ 来自电流交换。在有限列正源下亦可直接使用重复格点的版本，例如两根重合时重复根那项已覆盖 $2G(x_1-x_3)G(x_1-x_4)$。将非负图和同各窗绝对值相乘，恰得
$$
 |U_4^R(f_1,\ldots,f_4)|\le 2P_R\, R^{-3}\sum_w
                 \prod_{i=1}^4 (C_R*|f_i|)(w/R).
$$
若 $p=\liminf P_R<\infty$（在给定收敛子列内），可取达到下极限的子子列，磁律不变。由上段和同一磁子列的全矩收敛，
$$
 |U^\mu_4(f_1,\ldots,f_4)|\le 2p \int_{\mathbb R^3}
                              \prod_{i=1}^4(C*|f_i|)(w)\,dw.      \tag{1}
$$
这里也允许二点原子。树图出处为 [Aizenman–Duminil-Copin，式 (1.20)](https://arxiv.org/abs/1912.07973)；仅使用任意维数的普通树图。

这里引入原格改进。取上面原缓存式 (1) 的单调正系数 $e_0(t)\downarrow0$，用于最小端距大于 $t$ 的四根，以此系数替代普通树图上的常数二。可在固定小尺度调整常数。对所有 $R\ge1$ 定义一个固定、趋零、对每一固定倍率慢变的上包络
$$
 e(R)=\sup_{s\ge1} e_0(s)\exp\{-|\sqrt{\log(e+R)}-\sqrt{\log(e+s)}|\},\qquad J_R=e(R)P_R .
$$
这里 $e$ 在对数内为自然常数。固定倍率对绝对值中第一项的改动趋零，统一取上下比即可得慢变；将 $s$ 分为固定紧区和远尾可证 $e(R)\to0$。在四测试格点中把任一对互距 $\le dR$ 的部分剪去。即使测试含重合点，这部分对归一化四次累积量的绝对贡献仍至多 $C_f(d+R^{-1})^3$：对每个近对选不含该近对的两对远配作上界，各自的另一个端点求和至多 $C_f\chi_R$。另一部分可用 $e_0(dR)\le e(dR)$ 的树图系数。先固定 $d>0$，慢变给 $e(dR)/e(R)\to1$。选到 $j=\liminf J_R<\infty$ 的子子列，再令 $d\downarrow0$，所以 (1) 中的 $2p$ 可直接换成 $j$。这条改进仍是完整测试分布上的估计。

若 $j=0$，四次缺口对所有测试都消失。零场铁磁 Ising 的四阶高斯检测定理（[修正版](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/gaussian-detection-repair.md)）及基础紧性给整个高斯磁律。所需的是标量非负窗上的四次缺口，向有符号联合窗传递时可用正的偶阶 Wick 缺口和矩确定性；没有对六次及以上的截断累积量采用逐项符号。由真实磁二点的正 Yukawa 混合加接触表示，[原格谱接触构造](spectral-contact.md)遂在同一磁子列给出完整一次 Ward。所有固定磁阶与相互重叠源都保留。局部应力以单应力 Schwinger 插入实现，二应力的反射范数可能发散。

## 尺度变换下的原图系数

用 $f_\lambda(x)=f(x/\lambda)$，$v_\mu(\lambda)=\operatorname{Var}_\mu X(\psi_\lambda)$，$\mu^\lambda=\mathcal R_\lambda\mu$。沿给定子列的精确关系是
$$
 V_{\lambda R}/V_R\to v_\mu(\lambda),\qquad
 P_{\lambda R}/P_R \to v_\mu(\lambda)^2/\lambda^9 .               \tag{2}
$$
这使用全部实格距及[单窗归一化尺度流](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/normalization-flow.md)，不以两种归一化的常数可比代替该比例。慢变保证 (2) 的第二项左边也可换成 $J_{\lambda R}/J_R$。若 $j$ 有限，且某列 $\lambda_j$ 上 $v_\mu(\lambda_j)^2/\lambda_j^9\to0$，则 $\mu^{\lambda_j}$ 的每个积聚律都是高斯。事实上可逐阶段取原 $R$ 使 $\lambda_jR\to\infty$、原场律逼近 $\mu^{\lambda_j}$ 且 $J_{\lambda_jR}\to0$；弱收敛强 $\mathcal S'$ 律的固定有界集度量或稠密有限窗对角法均可。这样得到实际的磁子列和相应 Ward。

若给定切线的全协方差恰为 $C_\sigma|x|^{-2\Delta}dx$、$1/2\le\Delta<3/2$，则 $v_\mu(\lambda)=\lambda^{6-2\Delta}$，(2) 的最后因子为 $\lambda^{3-4\Delta}$。只要 $j<\infty$ 且 $\Delta\ne3/4$，在 $\Delta>3/4$ 的大尺度端、$\Delta<3/4$ 的小尺度端，**整端**的原磁切线尺度流收敛到具有同一个协方差的高斯场：所有积聚点高斯且协方差相同，紧性给整端收敛。这个结论没有假定六点或四点齐次。如果原来的四点本身也有 $4\Delta$ 的齐次律，则其沿整个尺度轨道固定，由此原来的整个磁律也已经高斯，原来的这条子列本身就有 Ward。反之，在 $\Delta\ne3/4$ 的共形四点分支，只要真实四点不同于 Wick 四点，就必须沿该子列有
$$
                         J_R=e(R)P_R\longrightarrow\infty .               \tag{3}
$$
尤其 $\Delta=1$、$B>0$ 时成立：广义自由标量的磁对首个自旋二层在 $2\Delta+2=4$，维三权重为零。如果在完整尺度族中协方差唯一，则[基础原稿的指数界](../input/foundation.md)已要求 $\Delta\le3/4$；这一量词不能直接用于预给的单条纯幂子列。式 (3) 则是在后一量词下得到的必要条件。$\Delta=3/4$ 时 (2) 的系数在整条轨道上恒定，改进后的系数仍然没有尺度增益；此时 $J_R\to0$ 依然足够。对于给定 $P_R$ 有界的子列，所有维数均因 $e(R)\to0$ 得高斯，复得原缓存结论。以上高斯子列上的完整局部 Ward 由同一[原格谱滤波](spectral-contact.md)实现。


在 $\Delta>3/4$ 且四点齐次时还可利用大尺度的单调方向，保留原改进系数。取任意固定 $c>0$；若沿子子列 $e_0(cR)P_R$ 有界，则对放大至 $\lambda R$ 的测量剪除互距 $d\lambda R$ 以下的近对。固定 $d>0$ 后让 $\lambda\to\infty$，当 $d\lambda>c$ 时余图使用的 $e_0(d\lambda R)\le e_0(cR)$，乘 (2) 的 $\lambda^{3-4\Delta}$ 趋零；近对误差从头至尾为 $C_f d^3$。用四点齐次再令 $d\downarrow0$ 得高斯。故 $\Delta=1$ 等此类非 Wick 四点必有 $P_Re_0(cR)\to\infty$，每个固定 $c>0$ 都成立。改进定理未给 $e_0$ 的普遍数值速率。
