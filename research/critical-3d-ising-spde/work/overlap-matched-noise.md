# 超过局部渐近正态尺度的完整重叠资料

2026-11-30，作者推导。令 $I$ 为含 $n\asymp R^3$ 格点的固定比例体窗。两份原三维临界自由自旋独立，$O_i=\sigma_i\tau_i$。给 $I$ 内每点一份独立高斯报告 $Z_s=g+\sqrt s\,O$，其完整律记作 $P_s$。设 $G_{ij}=\mu(\sigma_i\sigma_j)$，$Q_{ij}=G_{ij}^2$。在严格记录上写 $\chi=\chi_R$、$J=\chi^2/R^3$、$t=sJ$、$z=s\sqrt n$。同协方差的高斯资料是 $\Gamma_s=N(0,I_n+sQ)$。在已知的 $z=O(1)$ 区间，原整份资料趋于这一高斯实验。以下将整份资料的匹配范围扩大一个尺度幂。[有限 $z$ 的完整匹配及其两次观测](overlap-likelihood-truncation.md)

沿每一条严格二点记录，存在常数 $c>0$ 使得
$$
 z\le c Z_R,\qquad
 Z_R=\min\left\{\left(\frac{\sqrt n}{J}\right)^{1/7},
                    \frac{R^{1/6}}{[\log(2+R)]^{1/6}}\right\}
 \quad\Longrightarrow\quad
 \|P_s-\Gamma_s\|_{\rm TV}\longrightarrow0 .                                \tag{1}
$$
判别器可以任意使用全部实数坐标，也可用两台独立仪器观测同一 $O$，此时在 (1) 中用二者强度之和。由于 $J\le CR$，(1) 至少允许 $z=c'R^{1/14}$。在 $z\to\infty$ 时仅用 $\sum_i Z_i^2$ 就能以趋一概率区分原资料与白底。取 (1) 中常数的一半后，对每个 $EM=0$、$E|M|^4\le C$ 的先验标记，包括随 $R$ 变化的标记，都有 $\operatorname{Var}E[M\mid Z_s]\to0$。对固定光滑非负归一磁源 $Y_\sigma=a\cdot\sigma$、$Y_\tau=a\cdot\tau$ 的平方标记及宏观重叠 $\Psi_R(f)=\chi^{-1}\sum_i f(i/R)O_i$，下面也给直接的带标记估计。

对完整资料及上述任意先验标记还有不需选择严格记录的版本。令 $b_R=\|Q\|_{\rm op}$，以 $b_R$ 替换 (1) 第一项中的 $J$ 即可在**所有原临界尺度**使用 (1)。其中 $b_R\le CR$ 总是成立，故所有尺度仍可取 $z=c'R^{1/14}$。严格记录另外给 $b_R\le CJ$，它将此结论接到原磁化恢复所用的物理强度 $t=sJ$ 上。

结合原远窗的强迫预测，题面 Binder 缺口在这些记录上满足
$$
             D_R\log(e/D_R)\ \ge\ c\,\frac{J}{\sqrt n}\,Z_R
                         \qquad (D_R\le 1/2).                              \tag{2}
$$
确实，$t_*=(J/\sqrt n)cZ_R\to0$。若 $K D_R\log(e/D_R)\le t_*$，取 $K$ 为原恢复定理给出的固定大常数。该定理在较弱仪器上已迫使一个远窗磁化标记具有统一正的解释方差，增强仪器保留这一下界，与 (1) 的标记结论冲突。每个固定 $R$ 的物理窗先穷竭自由外盒。[原远窗的强迫预测，式 (14)](complementary-susceptibility.md)

## 真实先验中随机乘法算子的指数尾

令 $K$ 为 $\beta_c^{-1}(-\Delta)^{-1}$ 在 $I$ 的压缩，$B=K\circ K$。在这里 $\circ$ 表示逐项积，算子乘法另写成通常矩阵积。令
$$
                 M_q=K^{1/2}\operatorname{diag}(q)K^{1/2},
                  \qquad W_q=\operatorname{tr}M_q^2=q^{\mathsf T}Bq .
$$
对一个固定 $q$ 和另一份独立的真实重叠 $q'$，单层带符号源的反射正性给
$$
 E_{q'}e^{S q\cdot q'}\le\det(I-S^2M_q^2)^{-1/2}
                   \quad\text{若 } S\|M_q\|_{\rm op}<1 .                 \tag{3}
$$
此处两次高斯支配都是对原临界态使用的。二点还满足 $0\le G_{ij},K_{ij}\le C(1+|i-j|)^{-1}$。[带符号源支配与行列式的有限窗推导](overlap-likelihood-truncation.md)

取固定常数 $\rho\in(0,1/\sqrt7)$，令 $S=s/\rho^2$、$\ell_R=\log(2+R)$。存在定常 $B_0,c_0,c_1>0$，使事件
$$
 \mathcal E=\{W_O\le B_0 n,\quad S\|M_O\|_{\rm op}\le1/2\},\qquad
 P(\mathcal E^c)\le C\exp\!\left[-\frac{c_0\sqrt R}{(1+z)\sqrt{\ell_R}}\right]   \tag{4}
$$
在右端指数的绝对值至少为一个固定常数时成立。先证迹的高矩。取独立高斯 $U\sim N(0,B)$ 及 $X,Y\sim N(0,G)$。由于 $G,B$ 逐项非负，对 $W_O^k$ 展开后，原两份零场偶矩各自由相同 $G$ 的 Wick 矩上盖。于是
$$
 E W_O^k\le \frac{E|\sum_i U_i X_iY_i|^{2k}}{(2k-1)!!}.
$$
右端的高斯混沌是三线性的。其系数张量的平方 Hilbert–Schmidt 范数为 $\sum B_{ij}G_{ij}^2\le Cn$。把 $U$ 一侧与 $X,Y$ 另一侧作矩阵化，算子范数至多为 $\sqrt{\|B\|\,\|G^{\circ2}\|}\le CR$；把 $X$ 或 $Y$ 单独置一侧，上界为 $\sqrt{\|G\|\,\|B\circ G\|}\le CR\sqrt{\ell_R}$。这是因为 $\|G\|\le CR^2$、$\|B\|,\|G^{\circ2}\|\le CR$、$\|B\circ G\|\le C\ell_R$，均由行和给出。三枚腿各自分块的张量范数不大于任一两块矩阵化范数。Latała 定理 1 因而给
$$
             (E W_O^k)^{1/(2k)}
                  \le C(\sqrt n+k R\sqrt{\ell_R}).                        \tag{5}
$$
取 $k$ 为 $c\sqrt R/\sqrt{\ell_R}$ 的整数部分，Markov 不等式即给第一项事件的指数尾。[Latała 的解耦高斯混沌矩定理](https://arxiv.org/abs/math/0505313)

为证算子范数部分，记 $\widetilde M=K^{1/2}\operatorname{diag}(X_iY_i)K^{1/2}$。$\operatorname{tr}M_q^4$ 作为 $q$ 的多项式只有非负系数，因为四边循环核是 $K_{12}K_{23}K_{34}K_{41}$。故对所有整数 $k\ge1$，
$$
 E(\operatorname{tr}M_O^4)^k\le E(\operatorname{tr}\widetilde M^4)^k,\qquad
 E\operatorname{tr}\widetilde M^4\le C nR\,\ell_R^2 .                    \tag{6}
$$
第二式用 $(G_{12}G_{34}+G_{13}G_{24}+G_{14}G_{23})^2$ 上盖为三种纯配对平方之和乘三。配对落在循环的对边 $(12)(34)$ 或 $(14)(23)$ 时，用 $H=K\circ G^{\circ2}$，费用为 $\operatorname{tr}(HKHK)\le\|H\|^2\operatorname{tr}K^2\le C nR\ell_R^2$。对横穿循环的配对 $(13)(24)$，固定 $i_1,i_3$ 并置 $v_j=K_{i_1j}K_{ji_3}\mathbf1_{j\in I}$。有 $\|v\|_{3/2}\le C\ell_R^{2/3}$，而窗位移上的 $G(x)^2$ 的 $\ell^{3/2}$ 范数也至多 $C\ell_R^{2/3}$。Young 卷积与 Hölder 给 $\sum_{j,k}v_jG_{jk}^2v_k\le C\ell_R^2$。再求和 $\sum_{i_1,i_3}G_{i_1i_3}^2\le CnR$ 即得 (6)。

$\widetilde M$ 是取值于四阶 Schatten 空间的二阶齐次高斯混沌。对高斯 Ornstein–Uhlenbeck 半群先用范数凸性、再用标量 $L^2$ 到 $L^{4k}$ 超收缩，且这层被半群乘以 $\rho'^2$，得到 $\|\|\widetilde M\|_{S_4}\|_{4k}\le (4k-1)\|\|\widetilde M\|_{S_4}\|_2$。再把右侧 $L^2$ 放宽到 $L^4$。结合 (6) 和 $\|M_O\|_{\rm op}\le(\operatorname{tr}M_O^4)^{1/4}$，得到
$$
             \|\|M_O\|_{\rm op}\|_{4k}\le C k R\sqrt{\ell_R}.              \tag{7}
$$
在 $k$ 为 $c/(S R\sqrt{\ell_R})$ 的整数部分处使用 Markov，给 (4)。这里典型集的迹阈值 $B_0$ 为固定数，扩大指数常数所需的余量来自尺度条件，并未移动这个阈值。

用 $L_S=dP_S/d\gamma_n$，$L_{\mathcal E,S}$ 是先验截在 $\mathcal E$ 后未经归一化的密度。高斯噪声分部积分或直接平方完成，配合 (3) 得
$$
 \|L_{\mathcal E,S}\|_{2,\gamma_n}^2
     =E[\mathbf1_{\mathcal E}(O)\mathbf1_{\mathcal E}(O')e^{S O\cdot O'}]
     \le e^{C z^2}.                                                        \tag{8}
$$
只使用一份截断即可得到末步。全体 $L_S$ 的平方可积费用没有出现在 (8)。

## 在未经截断的资料律中逼近有界测试

给任意弱仪器测试 $|f|\le1$，令 $T_\rho f$ 为白高斯 Ornstein–Uhlenbeck 平滑，$P=\Pi_{\le m}T_\rho f$ 是总 Hermite 次数至多 $m$ 的投影。对一切先验标记 $M$ 有 $E[M f(Z_s)]=E[M T_\rho f(Z_S)]$，因为独立退化强仪器正好产生弱仪器。在白底上，
$$
 \|T_\rho f-P\|_2\le\rho^{m+1},\qquad \|P\|_8\le1.                      \tag{9}
$$
第二式对 $\sum_{k\le m}(\sqrt7\,\rho)^k\Pi_k f$ 用 $L^2$ 到 $L^8$ 的超收缩。

还需要在原资料律下约束 $P$ 在罕见构形上的增长。记 $B_3=\sup_i\sum_{j\in I}G_{ij}^3\le C\ell_R$。原模型完整四副本的低次矩上界给偶数 $k\ge2$
$$
          \|\Pi_k L_S\|_{2,\gamma_n}^2\le
       [C S(\sqrt{n/k}+\sqrt{\chi B_3}+kJ)]^k .                           \tag{10}
$$
奇次为零，$\chi\le CR^2$。据此，只要 $S\sqrt{\chi B_3}\le c_1$、$4mSJ\le c_1$ 且 $c_1$ 足够小，
$$
 \|\Pi_{\le4m}L_S\|_2\le e^{C(1+z^2)},\qquad
 E_{P_S}|P|^4=\langle\Pi_{\le4m} L_S,P^4\rangle_{\gamma_n}
                 \le e^{C(1+z^2)} .                                      \tag{11}
$$
事实上 (10) 中 $\sqrt{n/k}$ 产生的和至多为 $\sum_{k\ge0}(Cz)^k/\sqrt{k!}\le C e^{C'z^2}$，其余两项取几何和即可。式 (11) 作用于没有先验截断的物理数据。[真实四副本与 Latała 分割范数，式 (11)–(12)](overlap-weak-data.md)

设 $A=\{|T_\rho f-P|>\rho^{m/2}\}$。白底有 $\gamma_n(A)\le \rho^m$，而 (4)、(8) 给
$$
 P_S(A)\le C e^{-c_0\sqrt R/[(1+z)\sqrt{\ell_R}]}
                             +e^{C(1+z^2)}\rho^{m/2}.                     \tag{12}
$$
在 $A^c$ 用定义，在 $A$ 上用 $|T_\rho f|\le1$、(11) 及 Cauchy–Schwarz，于是
$$
 \|T_\rho f-P\|_{2,P_S}^2
       \le \rho^m+C\,[1+e^{C(1+z^2)}] P_S(A)^{1/2}.                    \tag{13}
$$
以上对所有 $|f|\le1$ 一致。这里先用指数尾保证事件实际罕见，再用未截先验的有限 Hermite 层估计负担罕见事件上的真实多项式；因此在下一步应用原累积量时不须改变自旋先验。

取 $z=c Z_R\to\infty$。先选固定的大数 $A_0$ 使 $m=\lceil A_0 z^2\rceil$ 在 (12) 第二项及 (13) 中支付所有 $e^{C(1+z^2)}$，再把 $c>0$ 取得足够小。由 (1) 的第二项，$\sqrt R/[(1+z)\sqrt{\ell_R}]\ge C(c) z^2$ 且 $C(c)$ 可任意大，故 (12) 首项也可支付 (13) 的指数因子。由 (1) 第一项，$m^3 SJ\le C A_0^3 c^7$；同时 $S\sqrt{\chi B_3}=O(z\sqrt{\ell_R}/\sqrt R)=o(1)$。于是 (11) 成立，(13) 给一致的 $L^2(P_S)$ 误差 $O(e^{-c' z^2})$，进而 $\|P\|_{2,P_S}\le1+o(1)$。

对 $M=Y_\sigma Y_\tau$、单层平方平均减一、两种共同或差平方减一及 $\Psi_R(f)$，原单层 Ursell 逐键不等式和两层独立性给全部连通开链的平方和界。所需的现成结论是，对实际 $Z_S$ 上次数至多 $m\le c_2(SJ)^{-1/3}$ 的每个多项式，
$$
                  |\operatorname{Cov}(M,P(Z_S))|
                      \le C_M\sqrt{SJ}\sqrt{\operatorname{Var}P(Z_S)}.     \tag{14}
$$
该不等式在原资料律中对 $P$ 的方差归一化，所有与标记不连通的分量均已消去。上面选的小 $c$ 保证这一度数条件。于是对最后一切有界测试，
$$
 \sup_{|f|\le1}|E[M f(Z_s)]|
      =E|E[M\mid Z_s]|\le C_M\sqrt t+C_M e^{-c' z^2}.                   \tag{15}
$$
条件均值有一致四阶矩，插值得这些特定标记的解释方差趋零。小于 $c Z_R$ 的 $z$ 由独立退化与方差单调性覆盖。用 $M=Y_\sigma Y_\tau$ 时，(15) 左侧恰等于按 $(Y_\sigma\pm Y_\tau)^2/2$ 两种标记所见整份资料的总变差。[全阶连通图及实际多项式估计，式 (6e)–(6f)](overlap-marked-chaos.md)

## 在整份资料的插值中消去所有二点项

取独立 $H\sim N(0,Q)$，$X_\theta=\sqrt\theta\,O+\sqrt{1-\theta}\,H$，$0\le\theta\le1$。写 $Y_{\theta,S}=g+\sqrt S X_\theta$，$E_\theta$ 表示此强资料下的期望。$Y_{\theta,S}$ 可由两份独立强仪器 $\mathcal L(g_1+\sqrt S O)=P_S$ 和 $\mathcal L(g_2+\sqrt S H)=\Gamma_S$ 作同系数线性组合生成，其白底同为 $\gamma_n$。因此 (9)–(13) 对所有 $\theta$ 及同一个 $P=\Pi_{\le m}T_\rho f$ 成立，只改变上界常数。具体地，$\|d\Gamma_S/d\gamma_n\|_2^2=\det(I_n-S^2Q^2)^{-1/2}\le e^{Cz^2}$，因为 $S\|Q\|\le C SJ=o(1)$、$\operatorname{tr}Q^2\le Cn$。乘积空间的截后密度 $L_{\mathcal E,S}\otimes (d\Gamma_S/d\gamma_n)$ 因此仍满足 (8)。未经截断的乘积密度，其 $\le4m$ 层的 $L^2$ 范数至多为 $\|\Pi_{\le4m}L_S\|_2\,\|d\Gamma_S/d\gamma_n\|_2$，由两个独立空间的 Hermite 正交性可见。线性组合向白底的推前是标准高斯空间的正交投影，条件期望收缩范数、保持各总次数。坏先验仍只有 (4) 那一份。所以 $\sup_\theta \|T_\rho f-P\|_{2,\mathcal L(Y_{\theta,S})}=O(e^{-c' z^2})$，而 $\sup_\theta\|P\|_{2,\mathcal L(Y_{\theta,S})}\le1+o(1)$。

设 $U_k=\kappa_k(O)$ 为原重叠的未缩放纯累积张量。对于 $k\ge4$ 的偶数，
$$
         \|U_k\|_{\rm HS}\le C^k(k!)^2
                    (CJ)^{(k-4)/2}\sqrt{\operatorname{tr}Q^4}.           \tag{15a}
$$
证明使用原两份零场自旋的连通分割。每个重叠组各有一枚来自每层的标记，单层累积块用指定两腿分裂并保持图连通，最后得到通过全部 $k$ 个组的一条闭路，沿路的边因子为 $G$。这包含相同格点上给多个不同的标签。每层所有分割对应的计数至多 $C^k k!$，由单符号 $|\kappa_{2j}|$ 的指数生成函数取指数后为 $\sec z$ 得到。给两层相乘并去掉连通限制仅用于上盖计数，故最多 $C^k(k!)^2$ 项。每条具体闭路的平方和是 $\operatorname{tr}Q^k\le\|Q\|^{k-4}\operatorname{tr}Q^4$；$Q$ 半正定且 $\|Q\|\le CJ$。借三角不等式得 (15a)。奇数张量为零。[纯闭路的逐次分裂与阶数计数](overlap-marked-chaos.md)

对任一总次数 $\le m$ 的多项式，在每个有限窗有精确式
$$
 \frac{d}{d\theta}E_\theta P
    =\sum_{\substack{4\le k\le m\\ k\ {\rm even}}}
       \frac{k\,\theta^{k/2-1}S^{k/2}}{2k!}
                     \langle U_k,E_\theta\nabla^kP\rangle .              \tag{15b}
$$
对指数测试，$Y_{\theta,S}$ 的对数矩母函数在零源的形式幂级数一次为零，二次为 $I_n+SQ$ 且独立于 $\theta$，更高次项是 $(\theta S)^{k/2}U_k/k!$。对其指数求导并读取有限个测试系数即证 (15b)。进一步，将实际的独立仪器噪声 $g$ 作高斯分部积分，则 $E_\theta\nabla^kP$ 是 $E[P(g+\sqrt S X_\theta)\mid g]$ 的 Hermite 张量，故 $\sum_{k\ge1}\|E_\theta\nabla^kP\|_{\rm HS}^2/k!\le \operatorname{Var}_\theta P$。将其与 (15a) 用 Cauchy–Schwarz 配对，得
$$
 \left|\frac{d}{d\theta}E_\theta P\right|^2
   \le C S^4\operatorname{tr}Q^4\,\operatorname{Var}_\theta P
       \sum_{k=4}^m k^2(k!)^3 C^k (SJ)^{k-4}
   \le C' S^4\operatorname{tr}Q^4\,\operatorname{Var}_\theta P .         \tag{15c}
$$
最后一项在 $m^3 SJ$ 足够小时由几何和上盖。沿整段 $\theta$ 积分，再放回两端实际 $L^2$ 误差，就得到对所有有界资料测试一致的估计
$$
        \|P_s-\Gamma_s\|_{\rm TV}
           \le C s^2\sqrt{\operatorname{tr}Q^4}+C e^{-c' z^2}
           \le C zt+C e^{-c' z^2},\qquad z=cZ_R.                         \tag{15d}
$$
其中 $\operatorname{tr}Q^4\le (CJ)^2\operatorname{tr}Q^2\le C J^2n$，且 $z^6 t$ 有界，$z\to\infty$。更弱的两套实验可通过同一独立高斯退化获得，故 (1) 成立。

在任意临界尺度，(4)–(9) 只使用 $G,K\le C/(1+|x|)$。在 (10) 的四副本矩估计中，把四枚高斯腿分为两对的矩阵化算子范数就是 $b_R$，三块及四块的分割都受该上界。单腿对其余三腿的矩阵化至多为 $\sqrt{\|G\|\|G^{\circ3}\|}\le CR\sqrt{\ell_R}$。因此可在 (10) 中以 $CR\sqrt{\ell_R}$ 和 $k b_R$ 替换 $\sqrt{\chi B_3}$ 和 $kJ$。纯闭路的 (15a) 也可原样以 $b_R$ 替换 $CJ$。从 (9)–(13) 直接接 (15a)–(15d)，令 $t_b=sb_R$ 代替 $t$，就证明了上述全尺度版本。直接的开链估计 (14) 与物理 Binder 推论 (2) 使用严格记录。

对同一 $O$ 的等强度两次读数作和差正交变换，联合律对应于 $P_{2s}\otimes\gamma_n$。对一般 $s_1,s_2$ 选与 $(\sqrt{s_1},\sqrt{s_2})$ 平行及垂直的两个方向。因此 (1) 也给完整的两读联合匹配。等强度匹配高斯对的最大相关是 $\|sQ(I_n+sQ)^{-1}\|\le Ct$。若对某个中心化、一致四阶可积的 $M$ 有 $\operatorname{Var}E[M\mid Z_1]\ge b>0$，截断后验均值得到一致有界的 $F$，使 $\operatorname{Cov}(M,F(Z_1))\ge b/2$。仪器在给定 $O$ 后独立于标记并相互独立，故该协方差平方至多 $\operatorname{Var}(M)\operatorname{Cov}(F(Z_1),F(Z_2))$。两读 TV 匹配及高斯最大相关使右边趋零。此论证只约束有一致矩的实际标记，允许其本身使用任意原自旋信息。[双读高斯的最大相关与原任意先验标记](overlap-likelihood-truncation.md)

## 任意真实强度的匹配熵和宏观方向

还有一个无需截断、在局部四点真空已经可见时仍可使用的**有标记判据**。记 $C_v$ 为原重叠给定 $vO+W_v$ 的后验协方差，$Q_v=Q(I_n+vQ)^{-1}$，$A_v=I_n+vQ$；$W$ 为与原自旋独立的标准布朗运动。定义 $\Delta_v=Q_v-E C_v\succeq0$，正号来自后验均值优于最优线性预测。在每个有限窗有
$$
 \begin{split}
 \Delta_s&=A_s^{-1}\int_0^s A_v\,E[(C_v-Q_v)^2]\,A_v\,dv\, A_s^{-1},\\
 D(P_s\Vert\Gamma_s)&=\tfrac12\int_0^s (s-v)
       \operatorname{tr}\!\left[A_v A_s^{-1}E[(C_v-Q_v)^2]\right]\,dv .
 \end{split}                                                             \tag{16}
$$
布朗条件均值的创新等式给 $d(EC_v)/dv=-E C_v^2$，而 $Q'_v=-Q_v^2$。对 $A_v\Delta_v A_v$ 求导就得到第一式。两种数据的协方差相同，故 $D(P_s\Vert\Gamma_s)$ 是高斯容量 $\frac12\log\det A_s$ 与实际互信息之差。互信息微分给其导数 $\operatorname{tr}\Delta_s/2$，再积分并用 $\int_v^s A_w^{-2}dw=(s-v)A_v^{-1}A_s^{-1}$ 即得第二式。$C_v-Q_v$ 无需与 $Q_v$ 对易；上式始终使用矩阵平方。[高斯信道互信息与均方误差](https://arxiv.org/abs/cs/0412108)

若 (16) 右侧在 $2s$ 趋零，Pinsker 将两份独立仪器的联合数据传给同协方差高斯对。其最大相关为 $\|sQ(I_n+sQ)^{-1}\|\le Ct$，所以 $t\to0$ 时所有一致有界的双仪器乘积测试都失去相关，进而每个一致四阶可积的先验标记只有趋零的方差可由资料解释。如果完整未标记熵较大，仍可单独取 $M=b^{\mathsf T}O$，如 $b_i=f(i/R)/\chi$。精确地，
$$
 \operatorname{Var}E[M\mid Z_s]
   = b^{\mathsf T}(Q-Q_s)b+
       \int_0^s E\|(C_v-Q_v)A_vA_s^{-1}b\|_2^2\,dv .                    \tag{17}
$$
第一项至多 $Ct\,b^{\mathsf T}Qb=O_f(t)$。第二项是仅沿这枚宏观探针的非负偏差，适用于任意 $s$。在 $Ns^4\to\infty$ 的分支，纯四点可使原数据与匹配高斯显著分离，该分离不直接给 (17) 的同方向预算。[匹配二点后仍能区分的原四点真空](overlap-marked-chaos.md)

例如 (17) 中距离至多 $L$ 的实际后验二点可以在全强度积分中逐项截去并估计其代价。严格记录有 $B_L=\max_i\sum_{|j-i|\le L}G_{ij}^2\le C\min\{1+L,J\}$，$0\le(C_v)_{ij}\le1$，且 $E(C_v)_{ij}\le Q_{ij}$。最后一条由全协方差及全部后验站点均值对关联报告递增得到。对 $t\le c$，$w_v=A_vA_s^{-1}b$ 的无穷范数至多 $C_f/\chi$，由 $s\|Q\|_{\infty\to\infty}<1/2$ 展开逆即可。写 $C_v^{\le L}$ 为只保留这些距离的矩阵，则
$$
 \int_0^s E\|C_v^{\le L} w_v\|_2^2\,dv
        \le C_f\,\frac{t(1+L)^3 B_L}{J^2}.                               \tag{18}
$$
每行平方先以该行格点数乘二次和，再用 $(C_v)_{ij}^2\le(C_v)_{ij}$ 即得；$n/\chi^2\asymp1/J$。整个确定项 $Q_v w_v=QA_s^{-1}b$ 的积分平方范数至多 $Ct$，无需作空间截断。因此若 $t\to0$ 时有常数阶的宏观预测，在 $t(1+L)^3 B_L=o(J^2)$ 的每个距离截断之后，远处的真实后验二点仍必须单独支付正的积分平方。式 (1) 在 $s\sqrt n$ 已按幂增长的一段原尺度证明了不可预测性；更强仪器直到固定宏观 $t$ 的原模型结果仍待建立。
