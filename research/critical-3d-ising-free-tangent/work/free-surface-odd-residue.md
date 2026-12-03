# 自由表面两个远点的非线性接缝响应

把三维临界零场自由半格的两份镜像副本沿边界匹配键以 $k\in[0,\beta_c]$ 缝合，半格内部耦合保持 $\beta_c$。用 $z\in\mathbb Z^2$ 标记成对面站 $z,z'$，令 $X_z=(\sigma_z-\sigma_{z'})/\sqrt2$，$D_k(x-y)=E_k[X_xX_y]$，$t_k=E_k[\sigma_z\sigma_{z'}]$。剪开时 $D_0=H$ 是真正的自由表面二点，缝好后

$$
 D(z):=D_{\beta_c}(z)=G((z,0))-G((z,1)).
$$

在 $p_*=\liminf[-\log G(ne_1)]/\log n>1$ 的分支，下述结论适用于[自由面二点下盖的同一批原格记录](defect-plane-propagator.md)。写 $u_R=\sum_{Q_R}G$、$h_R=u_R/R^3$，$\Phi_R$ 为该文的面到体通量，$\Phi_R\ge c>0$。将真实接缝在每个站被两枚磁腿强制的局部响应全部加回，所得可显式计算的核 $L$ 满足

$$
 L(z)\le C\,u_R/R^5,\qquad
 (H-L)(z)\ge c\,\frac{\Phi_R^2}{R u_R}-C\,\frac{u_R}{R^5}
 \quad (|z|_\infty\asymp R,\ |z|_1\le 4R).
 \tag{1}
$$

$H-L$ 等于两种实际钉扎边界下截断二点之差沿接缝强度的积分，两根外腿具有一致有界的总质量。这里 $L(z)/H(z)\le C(u_R/R^2)^2/\Phi_R^2\to0$，允许自由表面行和无穷。进一步，在倒数二点本身，相应非线性核在零动量与 $R^{-1}(1,1)$ 间的落差至少为 $cR/u_R$。这也排除了仅以单个可调表面质量产生 (1) 的解释。

## 正的奇通道热流

先取有限镜像自由盒，各匹配键的强度可以不同。只改变面站 $z$ 的一键 $k_z$，用 $C^{-,z}_{++},C^{-,z}_{+-}$ 记在两枚根自旋分别钉为 $++,+-$ 时，奇观测 $X_x$ 的**截断**协方差矩阵。全体场翻号处理另外两种取值。两种条件律都独立于 $k_z$，$\Pr(\sigma_z=\sigma_{z'})=(1+t_z)/2$，且 $\partial_{k_z}t_z=1-t_z^2$。在 $++$ 下 $E[X_x]=0$，在 $+-$ 下 $E[X_x]=\sqrt2 D_k(x,z)/(1-t_z)$，后者可由二元根上的奇函数线性展开得到。对 $E[X_xX_y]$ 作两类条件分解再求导，得到

$$
 -\partial_{k_z}D_k
 =\frac{1+t_z}{1-t_z}\,D_k(\cdot,z)D_k(z,\cdot)
   +\frac{1-t_z^2}{2}\,T_{k,z},\qquad
 T_{k,z}=C^{-,z}_{+-}-C^{-,z}_{++}\succeq0 .
 \tag{2}
$$

最后一项的符号对所有带号磁测试成立，使用[两根钉扎的有限图正核](massive-fusion-bias.md#把剩余涨落化成两种固定边界的两点核)。$T_{k,z}$ 在该根的行、列为零。第一项包括由根本身已有相关 $t_z$ 产生的完整局部系数。全格正则分支只影响随后对远端热流的估计。

对均匀接缝定义

$$
 \alpha(k)=\int_0^k\frac{1+t_s}{1-t_s}\,ds,\qquad
 N_k=\tfrac12(1-t_k^2)\sum_{z\in\mathbb Z^2}T_{k,z}.
$$

统一改变所有缝键，(2) 给 $-\partial_kD_k=\alpha'(k)D_k^2+N_k$。此处 $D_k^2$ 为算子平方，对应面内卷积。$N_k$ 为半正定平移不变核。对 $k>0$ 有

$$
 \partial_k(D_k^{-1}-\alpha(k)I)=D_k^{-1}N_k D_k^{-1}\succeq0 .
 \tag{3}
$$

下面说明极限与正则性。选 $1<s<p_*$，原格点态上盖给 $B_\parallel=\sum_{z\in\mathbb Z^2}G((z,0))^2<\infty$。铁磁增键比较及对一键的 Lebowitz 两磁腿上盖，使 $0\le t_k\le2k B_\parallel$。具体地，$\partial_{k_w}t_z$ 是两缝键的零场热协方差，受两项 Wick 跨腿乘积之和所界。每个磁腿由完整无限格上盖，跨一层的磁腿也受同层位移的磁腿所界。有限自由盒中的同一上盖成立。对任一固定 $x,y$ 亦可如此绝对控制 $\sum_z\partial_{k_z}D_k(x,y)$ 的求和，各乘积由 Cauchy–Schwarz 及 $B_\parallel$ 支付，故自由耗尽给逐条目积分式。

$D_k(x,y)$ 逐项非负且随均匀的 $k$ 非增。确实，折叠后在分歧域给定时，两次奇观测的相关是该域中双倍耦合的自由二点乘 $2$ 并要求两端在域内；随域增大而增大。真实匹配键对重叠的正场使分歧域随机缩小。另有

$$
 c_\beta I\preceq D_k\preceq(2k)^{-1}I\qquad (k>0).
 \tag{4}
$$

下界由完整二分格的奇偶条件方差给出。上界在有限两份相同半图上直接配方。缝键权正比于 $\exp(-k\|a-a'\|^2/2)$，$a,a'$ 是两个面对的自旋向量。加线性反源 $b\cdot(a-a')$ 后平移高斯核，抽出 $\exp(\|b\|^2/(2k))$。平移后的核对相同两份半图测度积分不超过平移前，由 Fourier 正权乘以余弦即可。取二阶导，并计入 $X$ 的 $\sqrt2$ 规范，即得 (4)。逐项非负连同 (4) 使 $\sum_y D_k(0,y)\le1/(2k)$，可用大面方形内积除以面积再增大方形。[折叠域的单调性及镜面高斯核](layer-source-quartic-transfer.md#镜面上同时保留两份带源配分函数)

对任一 $[k_1,k_2]\subset(0,\beta_c]$，$\int_{k_1}^{k_2}\sum_y|\partial_kD_k(0,y)|dk\le\sum_yD_{k_1}(0,y)<\infty$。这是逐项单调性与有限体积导数的极限所得。于是 Fourier 乘子在此区间绝对连续，有界逆及 (2) 给 (3)，$N_k$ 几乎处处有绝对可和的核。下端点的未缝 $H$ 对有限支撑测试用逐条目极限读取。逆算子可用 $k\downarrow0$ 的单调形式极限；动量零的倒数按相应行和的倒数定义，允许等于零。

## 局部响应的反向求和严格收敛

取一个固定 $k_0\in(0,\beta_c)$ 使 $t_k\le1/5$ 对 $0\le k\le k_0$ 成立。这只用有限的 $B_\parallel$。于是 $\alpha(k)\le3k/2$ 在该区间成立。由 (4) 得 $\alpha(k)D_k\preceq 3I/4$；到 $k=k_0$，更有 $D_{k_0}^{-1}-\alpha(k_0)I\succeq k_0 I/2$。由 (3) 该正余量传到所有 $k\ge k_0$。再用 (4) 的下界，存在尺度无关的 $\delta>0$ 使

$$
 \alpha(k)\sum_zD_k(z)\le1-\delta,\qquad
 K_k=(I-\alpha(k)D_k)^{-1}\ge0\ \text{逐项},\qquad
 \sum_z K_k(z)\le\delta^{-1}
 \quad(0<k\le\beta_c).
 \tag{5}
$$

在第二段由 $I-\alpha(k)D_k\succeq(k_0/2)D_k$ 得到算子余量；非负卷积的范数就是它的行和。定义 $L_k=D_kK_k$，并置 $L=L_{\beta_c}$。由 (3)

$$
 H-L=\int_0^{\beta_c} K_k N_k K_k\,dk\succeq0 .
 \tag{6}
$$

在固定有限支撑的 $f$ 上，$0\le\langle f,(L_k-D_k)f\rangle\le C\alpha(k)\|f\|_1^2 B_\parallel\to0$，因为 $0\le D_k(z)\le H(z)\le G((z,0))$。因此积分在 $k=0$ 的边界值确为真实自由面，(6) 对任意两枚格点也由极化成立。

在全强度端，沿横向距离最大的格轴用完整磁谱锥。设 $r=|z|_\infty$，$q(n)=G(ne_1)$。法向因子 $1-\cos p_3=2\sin^2(p_3/2)\le2\sinh^2(E/2)$，时间衰减给

$$
 0\le D(z)\le C(1+r)^{-2}q(\lfloor c r\rfloor).
 \tag{7}
$$

在 $|z|_\infty\asymp R$ 的记录上，$D^{*n}(z)\le n(\sum D)^{n-1}\sup_{|y|_\infty\ge |z|_\infty/n}D(y)$，因为至少一个增量达到该长度。记录过去侧 $q(r)\le C h_R(R/(1+r))^{p_0}$，其中 $p_0<2$，再用 $q$ 单调性，可将上确界上盖为 $C h_R R^{-2}n^{2+p_0}$，包括 $n>cR$。$L=\sum_{n\ge1}\alpha(\beta_c)^{n-1}D^{*n}$ 的多项式因子由 (5) 指数求和，即得 $L(z)\le C h_R/R^2$。在同一个二维壳配入真实自由面下界便得 (1)。$u_R/R^2\to0$ 由 $p_*>1$ 及三维 MMS 壳和得到。[完整格磁谱锥](../../critical-3d-ising-lorentzian/work/lattice-magnetic-cone.md) · [点态记录包络 (1)](dipole-slab-repulsion.md) · [自由面下界及二维壳 (1)](defect-plane-propagator.md)

## 非线性核的动量落差

写 $M(\xi)=\widehat D(\xi)^{-1}-\alpha(\beta_c)-\widehat H(\xi)^{-1}$，$\xi_R=(1,1)/R$。这是 (3) 右端的非负 Fourier 乘子沿 $k$ 的积分。沿同一批原格记录有

$$
 M(0)-M(\xi_R)\ \ge\ c\frac{R}{u_R}-C\frac{u_R}{R^3}.
 \tag{8}
$$

确实，(7) 给 $0\le\widehat D(0)-\widehat D(\xi_R)\le C h_R$。内侧二幂壳用 $1-\cos(\xi_R z)\le C(|z|/R)^2$ 与 $p_0<2$，外侧用滑动红外的 $q(cr)\le C Rh_R/r$。倒数差由 (4) 同样控制。若 $s_H=\sum_z H(z)<\infty$，取 (1) 下盖成立、$1-\cos(\xi_R z)\ge c$ 的固定比例二维小窗。于是 $\widehat H(0)-\widehat H(\xi_R)\ge cR^2/(Ru_R)$，倒数差至少为该数除以 $s_H^2$。

若 $s_H=\infty$，$\widehat H(0)^{-1}=0$。由面内各坐标的正转移，$\widehat H$ 在正象限的连续版本沿两坐标分别非增。具体地，对每个切向纤维使用法向转移的 $t^{|j|}$ 正混合；$t=1$ 的质量由 $H(ne_i)\to0$ 排除。这同样识别 $k\downarrow0$ 的 $D_k$ 乘子极限，亦可用 (3)、固定测试上的单调形式收敛及两方向的局部 Fourier 平均。取正的光滑面方形磁源，边长 $c_0R$，使其 Fourier 模在 $[0,1/R]^2$ 至少为常数乘 $R^2$。$H\le G$ 与记录中二维壳的面行和 $Cu_R/R$ 上盖其方差为 $CRu_R$。将 Fourier 积分限制到上述小方块，给 $\widehat H(\xi_R)\le C u_R/R$。于是倒数差在该分支也至少为 $cR/u_R$。这就证明 (8)。

(6) 与 (8) 给出两种测量。前者在两枚相距 $R$ 的真表面磁探针上计算非线性钉扎响应，后者还扣除了整个零动量常数。对 $u_R=R^{3-p+o(1)}$ 的该列，两种不同距离衰减的比为 $R^{2p-2+o(1)}$。现有全高斯反设约束同一齐次格上的宽磁源四点；(2) 含有可变强度接缝上相邻两枚固定根和反对称磁源。要用 (8) 排除该切向，仍须给出这项真实带钉两点落差的更小上界。

## 钉扎一枚重叠后远表层的实际差异

在同一均匀接缝模型中，记 $\tau_w=\sigma_w\sigma_{w'}$。给定面站 $z$ 上 $\tau_z=-1$ 或 $+1$，用折叠重叠的 FKG 分别抽取分歧域 $\Omega^-\supset\Omega^+$ 的单调耦合。$t_z$ 在全耦合区间与 $1$ 均匀隔开，由有限能量即可。对于半格任意站 $w$，两份分歧指示不同的确切概率等于

$$
 \frac{\operatorname{Cov}_k(\tau_z,\tau_w)}{1-t_z^2}
 \ \le\ C_s(1+|w-z|)^{-2s},\qquad 1<s<p_* .
$$

第一式是二值条件概率的差；上界把原四磁热协方差用两种跨腿配对上盖，且两边磁腿均被完整齐次格所盖。对距 $z$ 的横向距离至少 $R$、深度不超过 $R^\gamma$ 的整个远表层求和，得到

$$
 \Pr\big((\Omega^-\triangle\Omega^+)\text{ 碰到此层}\big)
       \le C_s (1+R^\gamma)R^{2-2s}.                              \tag{9}
$$

在 $p_*>4/3$ 的分支选 $s$ 接近 $p_*$，再取 $0<\gamma<2s+p_*-4$。由于同一记录上 $u_R=R^{3-p_*+o(1)}$，(9) 已为 $o(R/u_R)$。该估计对所有 $k$ 一致，且一次处理整片无限横向区域的占据状态。

带钉的 $T_{k,z}$ 还读到分歧域内磁传播。对给定域 $\Omega$ 写 $F_{ij}(\Omega)=G_{\Omega,2\beta_c}^{\,0}(i,j)$，端点出域时取零。由折叠后的条件着色，钉 $+-$ 时 $z$ 在分歧域内，且其颜色固定；钉 $++$ 时 $z$ 在符合域内。固定颜色相对于只给定 $\tau_z$ 的权恒为 $1/2$。定义

$$
 A_z(\Omega)=F_{xy}(\Omega\setminus\{z\})-F_{xy}(\Omega)
                  +F_{xz}(\Omega)F_{zy}(\Omega),\qquad z\in\Omega .
$$

此量逐点非负。后两项的相反数为给定该域中 $\sigma_z=+$ 的截断二点，由 Ding–Song–Sun 受删根后零场二点所盖。对 $x,y\ne z$，全协方差公式给出

$$
 \tfrac12 T_{k,z}(x,y)=
 E\!\left[F_{xy}(\Omega^-\setminus\{z\})-F_{xy}(\Omega^+)\right]
 +\operatorname{Cov}_{-}\!\left(F_{xz}(\Omega^-),F_{zy}(\Omega^-)\right)
 -E A_z(\Omega^-).
 \tag{10}
$$

前两项也分别非负，由域的嵌套、分歧指示的条件 FKG 及 GKS 得到。具体地，钉 $+-$ 后奇协方差的一半是 $E F_{xy}(\Omega^-)-E F_{xz}(\Omega^-)\,E F_{zy}(\Omega^-)$，钉 $++$ 后为 $E F_{xy}(\Omega^+)$。加减删根的自由两点即得 (10)。因此上界 (2) 中远点非线性项时，可以只用去根后真正改变的域和同一随机域中两磁腿的协方差。即使 (9) 使整个远表层在两种根下完全一致，连接 $x,y$ 的路径仍可经半空间深部，两根磁腿在相同域内也可一起涨落。这两项是占据差概率尚未控制的具体量。[任意场中的截断二点比较](https://arxiv.org/abs/2107.09243)
