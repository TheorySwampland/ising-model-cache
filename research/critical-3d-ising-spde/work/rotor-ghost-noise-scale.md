# 最近邻幽灵比较的长时质量与布朗波动

2026-12-01，作者推导。在三维格的所有最近邻边同时做 Brownian 幽灵比较，平坦体探针的终态在每个正质量宏观窗内留下正密度的活点。全程的质量平方和由原四点矩阵的一项离散 Dirichlet 能校准。这一项也等于总质量在 \(\sqrt N\) 标度上的布朗方差，经长波放大与两个不等强度的固定磁窗，非零的布朗方差子列与原 Binder 的正子列双向等价。若同一矩阵改在完整比较图上运行，全部质量在长时趋零，概率的指数上界对体积一致。分成许多完整块时，则可在对数时间内稳定选出各块的代表。

## 最近邻图的有限体积估计

取有限零场铁磁自由盒与正磁源 \(Y=\sum_i a_iq_i\)，\(\mu Y^2=1\)、\(d=3-\mu Y^4\)。比较图的顶点是 \(a_i>0\) 的 \(N\) 个原站点。记 \(F_i=\mu(q_iY)\)、\(\pi_i=a_iF_i\)、\(C_{ij}=\operatorname{Cov}_\mu(Y^2,q_iq_j)\)。原四点单位 Gram 向量满足
\[
 \delta_{ij}=\langle v_i,v_j\rangle=1-C_{ij}/(2F_iF_j)\in[0,1],\qquad
 \Big\|\sum_i\pi_i v_i\Big\|^2=d/2 .
\]
令 \(x(0)=\pi\)、\(u_i=\sum_j(1-\delta_{ij})x_j\)、\(c_i=u_i(0)\)。比较图每条无向边 \(ij\) 给独立标准布朗驱动，对 \(i,j\) 分别加入
\[
   \sqrt{x_ix_j u_j/u_i}\,dB_{ij},\qquad
   -\sqrt{x_ix_j u_i/u_j}\,dB_{ij}.
\]
零坐标吸收，只有一个全局活点时保持。以下取单位边速率。定义
\[
 \kappa=\sum_{ij\in{\cal E}}\pi_i\pi_j(1-\delta_{ij})
                  =\tfrac12\sum_{ij\in{\cal E}}a_i a_j C_{ij} .
\]
假设比较图度数至多 \(\Delta\)，\(\max\pi_i\le K/N\)，且 \(d\le d_0<2\)。常数可依赖 \(\Delta,K,d_0\)。于是 \(\kappa\le C/N\)，\(1-\sqrt{d_0/2}\le c_i\le1\)。固定 \(R\) 的每个原有限盒中，不同正源站有 \(1-\delta_{ij}>0\)，由正源展开中的 \(2a_ia_j\operatorname{Var}(q_iq_j)>0\) 给出。原过程每个坐标在有限时是真鞅，例如用这些有限个正数的最小值上盖各扩散系数为当时总质量的有限倍，再作局部化。本文全时定理取固定盒内的弱场极限扩散；正场原报告的有限时逼近沿用活臂紧域停止。[原连续观测、极限方程与同刻矩 (3)–(5)](rotor-ghost-diffusion.md) · [真实热矩阵和磁腿归一](rotor-ghost-thermal.md)

对任意确定的 \(|f_i|\le1\)，写
\[
 \begin{split}
 T_f(t)&= N\sum_i f_i x_i(t)^2,\qquad
 D_f=N\sum_{ij\in{\cal E}}\pi_i\pi_j(f_i c_j/c_i+f_jc_i/c_j),\\
 M_f(t)&=\sqrt N\sum_i f_i[x_i(t)-\pi_i],\\
 V_f&=N\sum_{ij\in{\cal E}}\pi_i\pi_j c_ic_j(f_i/c_i-f_j/c_j)^2 .
 \end{split}
\]
有同时覆盖任意晚时的有限盒界
\[
 \begin{split}
 \mathbb E\!\left[1\wedge\sup_{0\le t\le\infty}
       |T_f(t)-T_f(0)-(1-e^{-t})D_f|\right]&\le C N^{-1/2},\\
 \mathbb E\!\left[1\wedge\sup_{0\le t\le\infty}
       |[M_f]_t-(1-e^{-t})V_f|\right]&\le C N^{-1/2}.                 \tag{1}
 \end{split}
\]
这里 \([M_f]\) 是同一比较扩散的实际二次变差。若一列 \(V_f\to V\)，则在用 \(s=1-e^{-t}\) 紧化的 \(0\le s\le1\) 上，\(M_f\) 整条路径依分布趋于 \(B_{sV}\)。对固定族读数，交叉协方差由 \(V\) 的极化得到。每个 \(x_i\) 是非负鞅，有有限几乎处处极限。边乘积的期望为 \(e^{-t}\pi_i\pi_j\)，因此同一边的两端终态不能同时为正。终态指 \(t\to\infty\) 的极限。

特别对 \(f=1\)，
\[
 D_1-2N\sum_{ij\in{\cal E}}\pi_i\pi_j
 =V_1=N\sum_{ij\in{\cal E}}\pi_i\pi_j\frac{(c_i-c_j)^2}{c_ic_j}
 \le C d N\kappa .                                                     \tag{2}
\]
最后一步用 \(c_i-c_j=\langle\sum_k\pi_kv_k,v_j-v_i\rangle\)。所以质量平方和相对可知基准的超额和总质量的布朗方差读出同一个原四点量。若把 (1) 首式中的 \(D_1\) 暂换成 \(2N\sum_{ij\in{\cal E}}\pi_i\pi_j\)，实测的截断绝对偏差从上由 \(C(N^{-1/2}+dN\kappa)\) 控制。在允许 \(d\) 超过固定小常数的图列，左侧至多一，仍可由此反推带常数的 Binder 下界。

对于三维原固定正体探针，正源数 \(N\asymp R^3\)，磁腿与源的上盖给 \(\pi_i\le C_\varphi/N\)。在严格二点记录上，固定 \(R\) 先耗尽外自由盒，已有真实短键热导 \(\operatorname{Cov}(Y^2,E_Q)\le C_\varphi\chi_R D_R\log^2(e/D_R)\)。因 \(a_i a_j\le C_\varphi/(N\chi_R)\)，(2) 的原短键超额至多 \(C_\varphi D_R^2\log^2(e/D_R)\)，有限盒穷竭误差可任意缩小。普通记录上 \(V_1\le C d\) 已足以强迫高斯化时 \(\sqrt N(\sum x_i-1)\) 全时冻结。对 Lipschitz 宏观探针 \(f_i=f(i/R)\)，\(V_f\le C_f(R^{-2}+V_1)\)。对棋盘交错的 \(f_i=\pm1\)，\(V_f\ge4N\sum_{i\sim j}\pi_i\pi_j\)，在有正密度平台及相应磁腿下保有正量。若 \(\pi_i=1/N,\ c_i\) 为常数且平均度趋于六，后一方差趋于十二。真实自由盒可直接使用自身的 \(V_f\)。[严格记录短键热导及有限盒极限 (1)](fusion-descent.md)

在宏观窗 \(W\) 取 \(f={\bf1}_W\)。由 (1) 及布朗时钟紧性，\(X_W(\infty)=\sum_{i\in W}x_i(\infty)=\pi(W)+O_P(N^{-1/2})\)，而 \(N\sum_{i\in W}x_i(\infty)^2=T_f(0)+D_f+o_P(1)\)。故 Cauchy 给
\[
 \frac1N\#\{i\in W:x_i(\infty)>0\}
       \ \ge\ \frac{(\pi(W)+o_P(1))^2}{T_f(0)+D_f+o_P(1)} .          \tag{3}
\]
当 \(\pi(W)\) 有正下界时右侧保有正量。均匀 \(\pi\)、常数 \(c_i\) 的三维全窗下界为 \(1/7-o_P(1)\)。这些终态活点彼此在比较图上不相邻。中性守恒图扩散及其与独立集的关系已有 Mano 的结果；(1)–(3) 使用原 Ising 的随状态变化的非守恒系数，给增长格中的全时校准及正密度。[Mano 的中性图扩散与矩对偶](https://arxiv.org/abs/2209.04120)

## 控制全部真实时间的证明

写 \(S=\sum_i x_i,\ H=\sum_i x_i v_i\)，则 \(u_i=S-\langle H,v_i\rangle\)。取仅依 \(d_0\) 的固定小数 \(\eta>0\)，在 \(|S-1|+\|H-H_0\|\ge\eta\) 的首次 \(\tau\) 停止比较估计。停前所有 \(u_i\) 一致离零，且
\[
 \frac{d[S]}{dt}=\sum_{ij\in{\cal E}}x_ix_j\frac{(u_i-u_j)^2}{u_i u_j},
 \qquad
 \frac{d\,{\rm tr}[H]}{dt}-\frac{d[S]}{dt}
                 =2\sum_{ij\in{\cal E}}x_ix_j(1-\delta_{ij}).
\]
由于 \((u_i-u_j)^2\le2\|H\|^2(1-\delta_{ij})\)，每边 \(\mathbb E\int_0^\infty x_ix_j\,dt\le\pi_i\pi_j\)，鞅最大不等式给
\[
 \mathbb E\sup_{t\le\tau}\big(|S_t-1|+\|H_t-H_0\|\big)^2\le C\kappa,
                  \qquad \mathbb P(\tau<\infty)\le C\kappa/\eta^2 .   \tag{4}
\]
现在设 \(z_i=N c_i x_i\)。在 \(\tau\) 以前，边的两个系数为 \(\sqrt{z_i z_j \gamma_{ij}},-\sqrt{z_i z_j/\gamma_{ij}}\)，其中 \(\gamma_{ij}=(u_j/c_j)/(u_i/c_i)\)。为估计误差，在 \(\tau\) 后从届时的 \(z\) 继续运行中性守恒系数 \(\gamma=1\)。这个辅助过程和原过程的整条路径以至少 \(1-C\kappa/\eta^2\) 的概率相同。取 \(\eta\) 足够小使两方向的 \(\gamma\le1+1/16\)，并记 \(\Gamma=\sup_{t,ij}|\gamma_{ij}-1|\)，其二阶矩由 (4) 上盖为 \(C\kappa\)。切换后仍有 \(\mathbb E(z_i(t)z_j(t)\mid{\cal F}_s)=e^{-(t-s)}z_i(s)z_j(s)\) 于每条邻边。有限时矩可由有界系数比及线性增长先行局部化。

证明误差需要如下四次矩估计。若四枚标记可重复，且其支撑至少包含一条比较边，则辅助过程满足
\[
          \mathbb E(z_i z_j z_k z_l)(t)\le C e^{-ct}.                 \tag{5}
\]
常数只依 \(\Delta,K,d_0\)。四标记各异时，乘积期望的时间衰减率就是支撑诱导边数，且至少为一。三点支撑时用 \(m_i\) 表示在 \(i\) 重复一次的四次矩，另两点记 \(j,k\)。其导数的负项是 \(-(2d_U(i)+{\bf1}_{j\sim k})m_i\)，其中 \(d_U\) 是三点子图中的度。把重根的一次幂移到另一占据邻点的正项，每个至多为 \((1+1/16)\) 乘以相应 \(m\)；移到新点的项由刚证的四异点界支付。这个三维上界矩阵每行的和至多 \(-15/16\)，因为 \(d_U(i)+{\bf1}_{j\sim k}\ge1\)。取最大值并积分得三点结论。仅余两点时它们必为邻点。写 \(M=\max(m_{31},m_{13})\)，\(J=m_{22}\)，下标表示两点的幂次。移到新点的所有项由三点结果支付，而剩余上界满足
\[
 D^+M\le-3M+3(1+1/16)J+C e^{-ct},\qquad
 J'\le-4J+2(1+1/16)M+C e^{-ct}.
\]
在 \(\max\{2M/3,J\}\) 中两行均有严格负余量。初值由 \(Nc_i\pi_i\le K\) 一致控制，(5) 得证。特别对一条边 \(e=ij\)，\(A_e=\int_0^\infty z_i z_j\,dt\) 有 \(\|A_e\|_2\le C\)。确实条件期望公式及 Tonelli 给 \(\mathbb E A_e^2=2\int_0^\infty\mathbb E(z_i^2z_j^2)(t)\,dt\)。

任取确定且有界的边权 \(h_e\)，写 \(J_h(t)=N^{-1}\sum_e h_e z_i z_j\)。它满足 \(dJ_h=-J_hdt+dL_h\)。其鞅部分的预期总括号至多 \(C/N\)。每条边的噪声系数平方至多为 \(C N^{-2}z_i z_j(\sum_{k\in N[i]\cup N[j]}z_k)^2\)，积分用 (5)，再对 \(O(N)\) 条边求和。指数卷积与积分分部因此给
\[
 \mathbb E\sup_t|J_h(t)-e^{-t}J_h(0)|
 +\mathbb E\sup_t\left|\int_0^t J_h(s)\,ds-(1-e^{-t})J_h(0)\right|
 \le C N^{-1/2}.                                                       \tag{6}
\]
取 \(q_i=f_i/c_i^2\)。多项式 \(P=N^{-1}[\sum_i q_i z_i^2+\sum_{ij\in{\cal E}}(q_i+q_j)z_i z_j]\) 的鞅部分也有同一总括号上盖。其漂移为 \(N^{-1}\sum_e z_i z_j[q_i(\gamma_{ij}-1)+q_j(\gamma_{ji}-1)]\)。全时绝对积分在期望中至多 \(C\|\Gamma\|_2\|N^{-1}\sum_e A_e\|_2\le C\sqrt\kappa\)。再用 (6) 去掉边项，得 (1) 首式。对 \(M_f\)，括号的边系数是 \(N^{-1}z_iz_j[(f_i/c_i)\sqrt{\gamma_{ij}}-(f_j/c_j)/\sqrt{\gamma_{ij}}]^2\)。将平方内两比率换为一，同样只花 \(C\sqrt\kappa\)，再用 (6) 即得次式。两式最后用 (4) 的坏事件付截断误差。原鞅的时间变换与布朗路径在紧区间上的连续性给所述函数极限，终端时刻也由一致括号控制。

## 原平移不变体探针的长波标度

平移不变的原临界自由态及固定光滑 \(\varphi\) 还决定了 (2) 应取的放大。令 \({\cal E}\) 为正源支撑上的全部最近邻比较边，\(N\asymp_\varphi R^3\)，仍取 \(d\le d_0<2\)。写
\[
 {\cal V}_R=R^2 V_1,\qquad {\cal M}_R(t)=R\sqrt N\left(\sum_i x_i(t)-1\right).
\]
则有
\[
 \begin{split}
 0\le{\cal V}_R&\le C_{\varphi,d_0}d,\\
 \mathbb E[1\wedge\sup_{t\le\infty}
        |[{\cal M}_R]_t-(1-e^{-t}){\cal V}_R|]
                   &\le C_{\varphi,d_0}(1+R)/\sqrt N .                \tag{6a}
 \end{split}
\]
因而未放大的 \(V_1\) 即使在保持正 Binder 的子列也趋零。放大后，当 \({\cal V}_R\to v\)，整条过程趋于 \(B_{(1-e^{-t})v}\)。有限盒实现按每个固定 \(R\) 先自由穷竭，使原有限组腿及其所需平移逼近齐次极限；以下未给固定外盒倍数的边界误差率。

为证，记 \(U_i=-\kappa(q_i,Y,Y,Y)\)，则 \(c_i=1-U_i/(2F_i)\)。取一枚用同一分母归一的固定正包络 \(Z\)，使其系数上盖 \(Y\)、单位格平移后的 \(Y\)，并上盖其平移差绝对值的 \(R\) 倍。正四点核与固定平移覆盖给 \(d_Z=-\kappa_4(Z)\le C_\varphi d\)。四点矩阵 Cauchy 及重复根恒等式给
\[
 0\le-\kappa(q_i,Z,Z,Z)\le F^Z_i\sqrt{2d_Z},\qquad F^Z_i=\mu(q_i Z).
\]
将 \(q_{i+e}\) 移回 \(q_i\) 时其余三条磁腿作共同单位平移，逐个展开磁源差，得 \(|U_i-U_{i+e}|\le C_\varphi\sqrt d\,F_i^Z/R\)，同理 \(|F_i-F_{i+e}|\le C_\varphi F_i^Z/R\)。又有 \(|U_j/F_j|\le\sqrt{2d}\)，故
\[
 F_i|c_i-c_{i+e}|\le C_\varphi\sqrt d\,F_i^Z/R.                       \tag{6b}
\]
两端反向应用 (6b)，使用 \(F_i^Z\le C_\varphi b_R,\ b_R=\sqrt{\chi_R/R^3}\)、\(a_i\le C_\varphi/\sqrt{R^3\chi_R}\)，求和即得 (6a) 首式。在支撑边缘也无需 \(F_i/b_R\) 的统一下界。[固定形状的四阶比较与磁源平移](spatial-field-screen.md) · [题面探针的方差及腿上盖](source-geometry.md)

以下说明长波放大允许保留全部原比较边。令 \(r_i=F_i/b_R\)。在固定格距内 \(r_j\asymp r_i\)，因为 GKS 允许每跨一步以 \(\tanh\beta_c\) 为代价移动根。邻近这些点的初始 \(z_k=Nc_k\pi_k\le C_\varphi r_i\)。(5) 用到的每个四次矩一旦向新的邻点展开，支撑就增加一站；已有支撑内部只能转移重复的幂次。因此对于 \(i\sim j\) 且 \(k,l\) 均在该边固定邻域的四次矩，其初值只需取另一个固定邻域内的站点。该证明按四次齐次性给
\[
 \mathbb E(z_i z_j z_k z_l)(t)\le C_\varphi r_i^4 e^{-ct},
                \qquad \|A_{ij}\|_2\le C_\varphi r_i^2 .
\]
据此 (6) 也适用于边权 \(h_{ij}=R^2(1/c_i-1/c_j)^2\)。确实 (6b) 给 \(|h_{ij}|\le C_\varphi d/r_i^2\)，局部鞅括号里的权平方恰由上述四次矩上盖支付。

原放大括号的边平方为 \(R^2[(1/c_i)\sqrt{\gamma_{ij}}-(1/c_j)/\sqrt{\gamma_{ij}}]^2\)。将 \(\gamma\) 改为一，绝对误差的积分由 \(C R\Gamma N^{-1}\sum_{ij}|R(1/c_i-1/c_j)| A_{ij}+C R^2\Gamma^2 N^{-1}\sum_{ij} A_{ij}\) 上盖。第一项的期望至多 \(C_\varphi R/\sqrt N\)，使用 \(\|A_{ij}/r_i\|_2\le C_\varphi r_i\) 和 (4)。第二项的截断期望亦至多 \(C_\varphi R/\sqrt N\)，因为 \(1\wedge z\le\sqrt z\)、\(\mathbb E\Gamma^2\le C/N\) 且边占用平均的期望有界。再用局部权的 (6) 便证明了 (6a)。

## 用两个有限距离的磁化窗口刻画原 Binder

对给定的题面探针 \(\varphi\)，可确定一族固定的光滑正源，使上述放大布朗方差是否为正与原问题双向等价。取大整数 \(L\)，构造
\[
 \psi_L(x)=\varphi(x)+\tfrac12\varphi(x-Le_1)+L^{-5}b_L(x).
\]
这里 \(0\le b_L\le1\) 是光滑紧支撑函数，在覆盖两个源及中间区域的一枚立方体和其单位厚邻域上恒为一，其支撑边长至多 \(C_\varphi L\)。每个 \(L\) 先固定，再令 \(R\) 趋无穷。\({\cal V}_R(\psi_L)\) 按 \(\psi_L\) 的自身磁方差与正源点数归一。对所有充分大的固定 \(L\)，有
\[
 c_{\varphi,L}[D_R-C_\varphi/L]_+^2
       \ \le\ {\cal V}_R(\psi_L)\ \le\ C_{\varphi,L}D_R .               \tag{6c}
\]
因而原 \(D_R\) 有正下界子列，当且仅当其中某个固定的 \(\psi_L\) 使 \({\cal M}_R(1)\) 有非退化中心高斯的子列极限。此处只需读预定真实比较时刻；同一子列也可取得 (6a) 的整个布朗过程极限。

取原探针和其整数格距 \(LR\) 平移的方差一磁化 \(A,B\)。两者自身缺口都是 \(D_R\)；尺度可取整数 \(R\)。滑动红外给 \(\chi_{LR}/(LR)^2\le C\chi_R/R^2\)，MMS 与壳平均遂使两支撑间的二点至多 \(C_\varphi\chi_R/(LR^3)\)。因此 \(0\le\mu(AB)\le C_\varphi/L\)。混合四阶满足 \(0\le-\kappa(A,A,A,B)\le2\mu(A^2)\mu(AB)\)，因 \(\operatorname{Cov}(A^2,AB)\ge0\)。交换两源也成立，而 \(-\kappa(A,A,B,B)\le2\mu(AB)^2\)。给桥接项暂用原探针分母归一，其 \(L^2\) 范数至多 \(C_\varphi L^{-2}\)，由 \(O_\varphi(L^3)\) 个固定尺度的立方作平移覆盖得到；正源 Wick 上界给同阶的 \(L^4\) 范数。写 \(Z=A+B/2+\text{桥接项}\)，\(Y=Z/\sqrt{\mu Z^2}\)。所以
\[
 \mu Z^2=5/4+O_\varphi(1/L),\qquad
 d_Y=\frac{1+(1/2)^4}{(1+(1/2)^2)^2}D_R+O_\varphi(1/L).
\]
因为 \(D_R\le2\)，有 \(d_Y\le d_0<2\)，常数对充分大 \(L\) 一致。另一方面固定正包络比较给 \(d_Y\le C_{\varphi,L}D_R\)，由 (6a) 得 (6c) 上界。[滑动红外的全尺度用法](coulomb-rate.md) · [固定窗口比较](source-geometry.md)

在 \(A\) 的支撑，按其自身系数乘 \(F_i=\mu(q_iY)\) 归一作平均。所得 \(1-c_i\) 均值为 \(-\kappa(A,Z,Z,Z)/(2\mu Z^2\,\mu(AZ))\)。在 \(B\) 的支撑作同一平均，则分子主项由 \(D_R\) 变成 \(D_R/8\)，而 \(\mu(BZ)\) 主项由一变成 \(1/2\)。故两平均值之差为 \(3D_R/10+O_\varphi(1/L)\)。两组点概率均由 \(C_{\varphi,L}/R^3\) 上盖。在上述桥接立方中，\(\psi_L\) 的系数下界及其周围固定比例 \(R\) 的正探针给 \(\pi_i\ge c_{\varphi,L}/R^3\)，使用固定半径比例下的易感率比较。以该立方内的普通均值 \(\bar c\) 为参照，两个加权均值之差的平方至多
\[
 C_{\varphi,L}R^{-3}\sum_{i\ {\rm 在立方}}(c_i-\bar c)^2
 \le C_{\varphi,L}R^{-1}\sum_{i\sim j\ {\rm 在立方}}(c_i-c_j)^2
 \le C_{\varphi,L}{\cal V}_R(\psi_L) .
\]
第二步是立方的离散 Poincaré 不等式，第三步用桥接区内每条真实近邻比较边的权下界。这证明 (6c)。正子列方向可按它的下界只选一次足够大的 \(L\)；反向直接用 (6c) 上界。当前仍缺对这族原格试验之一建立正的放大方差子列。

## 完全图上最后的质量

保持给定有限盒的同一原 \(C,\pi\)，在所有不同站点对上同时给单位噪声。只要求至少两枚正源站。对任意 \(T\ge0,\ \varepsilon>0\)，有
\[
  \mathbb P\left(\sup_{t\ge T}S_t>\varepsilon\right)
            \le (2/\varepsilon+\sqrt{2/\varepsilon})e^{-T/10}.        \tag{7}
\]
体积、磁化腿幅度及四点缺口均未进入右侧。故完全图在每个有限体积的终态总质量为零，而且可以同时令体积和等候时间增长。

令 \(Q=\sum_{i<j}(1-\delta_{ij})x_ix_j\)。其梯度为 \(u_i\)，故所有比较噪声的一阶项消失。在完全图上 \(dQ=-Q\,dt\)。初始 \(Q>0\)，所以每个有限时仍有至少两枚正质量。对任何活点，直到其吸收以前，
\[
       \frac{d[\log x_i]}{dt}
       =\frac{\sum_{j\ne i}x_j u_j}{x_i u_i}\ge1 ,
 \qquad u_j\ge(1-\delta_{ij})x_i.
\]
于是对 \(0<p<1,\ t\ge s\)，\( \mathbb E[x_i(t)^p\mid{\cal F}_s]\le x_i(s)^p e^{-p(1-p)(t-s)/2}\)。这是非负局部超鞅的 Itô 公式，可先停在分量接近零或大阈值时，再取极限。逐根还给 \(\limsup_{t\to\infty} t^{-1}\log(x_i(t)/\pi_i)\le-1/2\)，将已吸收坐标的对数记作 \(-\infty\)。

为去除根数费用，在时刻 \(s\) 取任一最大根 \(I\)，记 \(L_s=S_s-x_I(s)\)。由 \(L_s^2\le S_s L_s\le2\sum_{i<j}x_ix_j\)，且每对期望衰减 \(e^{-s}\)，有 \(\mathbb E L_s\le e^{-s/2}\)。在 \(s\) 后保持这一指标，余根总和仍是非负鞅，从 \(T\ge s\) 起超过 \(\varepsilon/2\) 的概率至多 \(2e^{-s/2}/\varepsilon\)。对 \(x_I\) 用 \(p=1/2\) 的条件估计及非负超鞅最大不等式，得到其从 \(T\) 起超过 \(\varepsilon/2\) 的概率至多 \(\sqrt{2/\varepsilon}e^{-(T-s)/8}\)，因为 \(\mathbb E\sqrt{x_I(s)}\le1\)。取 \(s=T/5\) 得 (7)。每一有限时仍有 \(\mathbb E S_t=1\)，因此晚时均值由稀有的大质量实现。只有两枚正臂时，两臂恰分别为 \(x_1(0)e^{B_t-t/2}\)、\(x_2(0)e^{-B_t-t/2}\)。用一次离散的保方差比较则以各半概率留下某一枚的两倍原臂。这给连续比较与离散消元在同一原磁矩上的精确时间差异。[离散末臂与真实热树 (1)](rotor-ghost-thermal.md)

## 不交完整块的稳定选站时间

把全部正源分成 \(m\) 个确定块，满足 \(c/m\le p_B=\pi(B)\le C/m\)。仅在每块内部的完整图同时运行比较。令 \(I_B(t)\) 为当时块内最大质量的原站点，平票按固定序取。设 \(q_m=m^{-1}+md\)。则
\[
 \begin{split}
 \left\|\mathcal L((I_B(t))_B)-\bigotimes_B\pi(\cdot\mid B)\right\|_{\rm TV}
       &\le C(\sqrt{q_m}+me^{-t}),\\
 \mathbb P(\text{有块的最大站点在 }t\text{ 以后改变})
       &\le C(q_m+me^{-t}).                                           \tag{8}
 \end{split}
\]
当 \(m\to\infty,\ md\to0,\ t-\log m\to+\infty\)，整份块代表以趋一的概率已经稳定；这些块的终态均有唯一正质量。与 (7) 不同，各 \(u_i\) 同时包含其他块的真实热响应。

给出证明中所需的停止与时间估计。写 \(X_B=\sum_{i\in B}x_i\)。按 (4) 的鞅，在 \(\|H\|\ge1/4\) 或任一 \(|X_B/p_B-1|\ge1/2\) 时停住，记 \(\tau\)，只需考虑 \(q_m\) 小。停前所有 \(u_i\ge1/4,\ S\le3/2\)。同块边满足
\[
 |u_i-u_j|\le C/m+\sum_{k\ne i,j}x_k(\delta_{ik}+\delta_{jk}).
\]
后三标记和至多三。对其平方只付一次该和；不同的 \(i,j,k\) 只要 \(i,j\) 同块便有 \(\mathbb E\int_0^\infty x_i x_j x_k\,dt\le\pi_i\pi_j\pi_k\)，因为此三标记乘积至少以单位率衰减。对同块 \(j\) 求和即得 \(C d/m\)，对两标记的常数项得 \(C/m^3\)。可见
\[
 \mathbb E[S]_{\infty\wedge\tau}\le C(m^{-3}+d/m),\quad
 \mathbb E\,{\rm tr}[H]_{\infty\wedge\tau}\le C/m,\quad
 \mathbb P(\tau<\infty)\le C q_m .
\]
确实各块总和鞅的互括号为零，其括号之和等于 \([S]\)；对每个 \(X_B/p_B-1\) 的最大值作平方求和，再结合 Hilbert 鞅即得。相同步骤使停止的 \(\sum_B(X_B/p_B-1)\) 二阶矩及 \(\mathbb E\sum_B(X_B/p_B-1)^2\) 都受 \(Cq_m\) 控制。[离散三标记费用与乘积换测的推导 (4)–(6)](rotor-ghost-thermal.md)

在任何有限时，给定当前质量，在各块内按 \(x_i/X_B\) 独立抽一站，全零时约定任一站。把报告律乘以 \(\prod_B X_B/p_B\)，这些抽样点便恰按原 \(\pi(\cdot\mid B)\) 独立。因为各块无共用噪声，不同块各取一个坐标得到的乘积保均值。停止以前取密度的对数，使用 \(-\log(1+z)\le-z+Cz^2\) 于 \(|z|\le1/2\)，再用坏事件概率，真律与换测律的 TV 不超过 \(C\sqrt{q_m}\)。这一比较在有限时使用，无须额外假设无穷时的乘积一致可积。

对固定 \(t\)，在 \(\tau>t\) 时每块最大点以外的质量 \(L_B(t)\) 至多为 \(4p_B^{-1}\sum_{i<j\in B}x_i x_j\)。后者的期望至多 \(2p_Be^{-t}\)。因此所有按质量抽到的站都同时等于当时块最大点，失败概率至多 \(C(q_m+me^{-t})\)。在 \(t\) 后保持已选的最大站指标，它以外的总质量是非负鞅。若 \(\tau=\infty\) 且有站取代它，这个尾总量必达 \(p_B/4\)。对各块作条件最大不等式，得到 (8) 第二式；同块的每对终态乘积为零且好事件上总量至少 \(p_B/2\)。

在一般 \(d\le d_0<2\) 下还可对 \(k=o(m)\) 个任意指定块选站。各块的参照改为 \(\widehat\pi(i\mid B)=c_i\pi_i/\sum_{j\in B}c_j\pi_j\)，按 \(c_i x_i(t)\) 的最大值报代表。其 \(k\) 维标签律与独立 \(\widehat\pi\) 的 TV 至多
\[
                    C_{d_0}\big[(k/m)^{1/3}+k e^{-t}\big] .           \tag{9}
\]
确实完整块图仍有 \(\kappa\le C/m\)，(4) 适用。将势变化的停止阈值暂取 \(\eta\)，坏概率至多 \(C/(m\eta^2)\)。停前每块加权总量 \(Z_B=\sum_{i\in B}c_i x_i\) 的括号期望至多 \(C\eta^2p_B^2\)，因每条边的两端加权系数之差为 \(O(\eta\sqrt{x_ix_j})\)，边占用期望仍至多 \(\pi_i\pi_j\)。再停在所选任何一块的 \(Z_B/Z_B(0)\) 变动过半时，多付 \(Ck\eta^2\)。同一乘积换测用 \(k\) 个加权块的鞅，其误差至多 \(C[(m\eta^2)^{-1}+\sqrt k\,\eta+k\eta^2]\)。两点占用再给 \(Ck e^{-t}\) 的标签误差，取 \(\eta=(m\sqrt k)^{-1/3}\) 即得。按相同尾质量最大不等式，这些报告在 \(t\) 后再次改址的概率也趋零，当 \(k/m\to0,\ t-\log k\to+\infty\)。

(7)–(9) 只改变实际比较噪声所用的边，原零场四点矩阵保持给定。与原非高斯问题双向相连的是 (6c) 的长波放大试验。正密度幸存与完整图消失分别与 \(d\to0\) 相容。
