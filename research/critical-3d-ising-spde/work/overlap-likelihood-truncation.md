# 临界重叠资料的典型先验截断与高斯似然

2026-11-30，作者推导。在原三维临界自由态中独立抽取 $\sigma,\tau$。取固定比例的规则体窗 $I$，$n=|I|\asymp R^3$，令 $q_i=\sigma_i\tau_i$、$G_{ij}=\mu(\sigma_i\sigma_j)$、$C_{ij}=G_{ij}^2$。在每个站点读 $Z_i=g_i+\sqrt s\,q_i$，$g_i$ 独立标准正态，整套资料律记作 $P_s$。这是逐点布朗观测的充分终值。对每个有界的 $s\sqrt n$，都有

$$
 \|P_s-N(0,I_n+sC)\|_{\rm TV}\longrightarrow0 . \tag{1}
$$

当 $s\sqrt n\to z>0$，资料与白噪声之间已有非零的极限总变差，但一个具有一致四阶矩的先验标记仍只有趋零的方差能由资料解释。式 (12) 进一步将完整高斯匹配与标记的不可重构性推广到 $s\sqrt n\le c(R/\log R)^{1/12}$。结论使用真实临界先验及其完整、未作投影的阵列。截断只用于证明。[原重叠通道的归一与两次读取](overlap-weak-data.md)

## 带符号的单层指数界

用无权最近邻组合 Laplacian $A=-\Delta$，即 $\langle u,Au\rangle=\sum_{\{x,y\}:x\sim y}(u_x-u_y)^2$，每条无向边计一次。令 $K(x,y)=\beta_c^{-1}A^{-1}(x,y)$ 为无限格点的瞬时 Green 核，$K=K_I$ 表示在观测窗的主子矩阵。对每个有限支撑实向量 $v$，任意符号均有

$$
 \mu\exp(v\cdot\sigma)\le\exp(v^{\mathsf T}Kv/2). \tag{2}
$$

确实，在偶周期盒中原权正比于 $\exp[-(\beta_c/2)\sum_e(\nabla_e\sigma)^2]$。反射正性的指数高斯支配说，把梯度平移为 $\nabla_e\sigma-\nabla_e u$ 不增加配分函数。完成平方，对总和为零的 $v$ 解 $\beta_c A_Lu=v$，得到 $\mu_L e^{v\cdot\sigma}\le\exp[v^{\mathsf T}A_L^\dagger v/(2\beta_c)]$，其中伪逆的零模取零。这个步骤直接控制带符号源的指数矩。[Fröhlich–Simon–Spencer，定理 2.1](https://math.caltech.edu/SimonPapers/65.pdf) · [本单元的梯度指数界 (1)](dipole-noise.md)

固定有限支撑的 $v$，在环面使用 $v-\bar v$。其 Green 二次型按 Fourier 和收敛至 $v^{\mathsf T}A^{-1}v$，因为三维的 $|k|^{-2}$ 局部可积。被减去的随机项是 $(\sum v_i)\,|\Lambda_L|^{-1}\sum_{\Lambda_L}\sigma_i$。临界自发磁化为零给唯一无限体积 Gibbs 态，周期局部律趋于原自由态。对固定小盒，所有平移小盒的自旋平均再作空间平均就是全环面平均，故 Jensen 把其二阶矩上盖于单个小盒平均的二阶矩。先令环面趋大，再扩大这个小盒，后者由 $G(x)\to0$ 趋于零。指数中的有限支撑项及零模项在固定 $v$ 下均有确定的界，故可撤去零模，得到 (2)。同时 $0\le G(x),K(x)\le C_0/(1+|x|)$，前者使用临界点态红外界，后者是三维格点 Green 界。因此 $\sum G^4$ 和 $\sum G^2K^2$ 都有限。[三维临界磁化连续性](https://arxiv.org/abs/1311.1937) · [点态红外界及适用范围](https://arxiv.org/abs/2404.05700)

## 只截取一份真实植入样本

给定 $q$，令 $D_q=\operatorname{diag}(q)$、$M_q=K^{1/2}D_qK^{1/2}$。对独立抽取的另一份双层重叠 $q'=\sigma'\tau'$，在 $|v|\|M_q\|_{\rm op}<1$ 时有

$$
 E_{q'}e^{v q\cdot q'}\le\det(I-v^2 M_q^2)^{-1/2},\qquad
 W(q)=\operatorname{tr}M_q^2=q^{\mathsf T}(K\circ K)q,\quad
 EW=\sum_{i,j\in I}K_{ij}^2G_{ij}^2\le Cn . \tag{3}
$$

其中 $\circ$ 是逐项积。先固定 $\tau'$ 对 $\sigma'$ 用 (2)。上界是 $\exp[v^2(\tau')^{\mathsf T}D_q K D_q\tau'/2]$。用独立高斯线性化此二次式，再对 $\tau'$ 用一次 (2)，剩下的高斯积分给行列式。$D_q$ 的正负号在两次使用中全部保留。

令 $L_s=dP_s/d\gamma_n$，$\gamma_n=N(0,I_n)$。将似然中的真实先验限制于事件 $E$，记所得未归一化密度为 $L_{E,s}$。高斯积分恒等式为 $\int L_{E,s}^2d\gamma_n=E[\mathbf1_E(q)\mathbf1_E(q')e^{s q\cdot q'}]$。先取 $E=\{s^2W(q)\le1/4\}$，则 $P(E^c)\le Cs^2n$。在 $E$ 中，(3) 至多为 $e^{Cs^2W}\le1+C's^2W$。只保留第一份的截断即可上盖平方积分，故 $\|L_{E,s}-1\|_2^2\le P(E^c)+Cs^2n$，同时 $\|L_s-L_{E,s}\|_1=P(E^c)$。这给全部 $R$ 的

$$
 \|P_s-\gamma_n\|_{\rm TV}\le C\min(1,s\sqrt n). \tag{4}
$$

在严格二点记录的记号 $h=\chi_R/R^3$、$J=\chi_R^2/R^3$、$t=sJ$ 中，白噪声范围是 $t=o(J/\sqrt n)=o(h\sqrt J)$。不需要额外的高阶级数或全资料似然的未截断二阶矩。

## 截到固定随机游走时间

在 $s\sqrt n$ 仅有界时，还需要排除一个特大的特征值。设 $K_T=\beta_c^{-1}\int_0^T e^{-uA}\,du$，$H_T=K-K_T$，两核均先在无限格定义，再取 $I$ 上的限制。二者均半正定且逐项非负，$\|K_T\|_{\rm op}\le T/\beta_c$。用 $B=(K_T^{1/2},H_T^{1/2})$ 将 $M_q$ 的非零谱写成 $B^{\mathsf T}D_qB$ 的非零谱，因为 $BB^{\mathsf T}=K$。在该双空间块矩阵中保留左上块 $K_T^{1/2}D_qK_T^{1/2}$，其算子范数至多 $T/\beta_c$。余块的平方 Hilbert–Schmidt 范数恰为 $q^{\mathsf T}(K\circ K-K_T\circ K_T)q$。该量式中矩阵半正定，其均值除以 $n$ 至多为

$$
 \varepsilon_T=\sum_{x\in\mathbb Z^3}G(x)^2[K(x)^2-K_T(x)^2]\ \downarrow0.
$$

这由逐项单调性和 (2) 段后的可和上界得到。故先固定 $T$ 再令 $n\to\infty$，由 Markov 不等式及 $T\to\infty$ 得

$$
 \frac{\|M_q\|_{\rm op}}{\sqrt n}\ \longrightarrow0\quad\text{依概率},\qquad
 \frac{W(q)}n\ \longrightarrow b_K=\sum_x G(x)^2K(x)^2\quad\text{在 }L^1 .
 \tag{5}
$$

第二式在固定 $T$ 下对可和核 $K_T(x)^2$ 先截有限位移，再用遍历定理。此处规则体窗可取立方体或固定 Lipschitz 区域的放大，任一固定位移的边缘比例趋零。原临界唯一 Gibbs 态尾平凡，故局部观测与远方平移的局部观测渐近独立，这也适用于两个独立副本，所得重叠遍历。最后以 $\varepsilon_T$ 控制余块的 $L^1$ 误差。

可据 (5) 确定性选择 $\delta_n\downarrow0$，使实际植入样本事件

$$
 E_n=\left\{\|M_q\|_{\rm op}\le\delta_n\sqrt n,\quad
                    W(q)\le(b_K+1)n\right\}
$$

有概率趋一。在这同一事件上，对每个固定 $z_0,B<\infty$，当 $s\sqrt n\le z_0$ 时 (3) 给

$$
 \sup_{q\in E_n} E_{q'}\exp(Bs q\cdot q')\le \exp(C_K B^2 z_0^2)
 \tag{6}
$$

于所有充分大 $n$ 成立。尤其是截断的非归一似然在白底有一致二阶矩。这只删除原先验中概率趋零的双层构形，另一份独立双副本可完全不截。它给真实资料的对数似然分位上界。例如 $P_s(\log L_s>x)\le P(E_n^c)+e^{-x/2}\|L_{E_n,s}\|_2$，直接用 $\gamma_n(L_s>e^x)\le e^{-x}$ 即得。

## 四份原自旋的中心极限

有

$$
 n^{-1/2}\sum_{i\in I}q_i q_i'
       \ \Rightarrow\ N(0,b_4),\qquad
 b_4=\sum_{x\in\mathbb Z^3}G(x)^4>0 .
 \tag{7}
$$

二阶矩为 $n^{-1}\sum_{i,j\in I}G_{ij}^4\to b_4$。为控制其余累积量，对每个位置放置一个四次组，其四条腿分别来自四份独立单层自旋。组累积量是相对于这些四次组连通的自旋累积分割之和，块内所有标记在同一层且为偶数。这个公式由普通矩的分割反演得到。对一个大小至少四的单层块，单层 Ursell 绝对值可按任意两枚指定的腿拆成两个更小偶块的乘积之和，两枚指定腿各分到一个块。此为已证的逐键 Ursell 单调性与交错符号的推论，包括重复位置。[单层块的指定两腿分裂 (3)](overlap-marked-chaos.md) · [单调性的修正证明](https://arxiv.org/html/2611.09151v1)

分裂可以保持整个图连通。画出组与自旋块组成的二分关联图，其中每个组度数四，每个块度数为偶。暂删待分裂的块后，每个外部连通分量通往它的半边数都是非零偶数。挑来自同一外部连通分量的两条半边作为指定腿。每个分项中的两新块仍可通过该外部分量相连，其余外部分量也有边接到它们。反复操作后，每个块都是带因子 $G_{ij}$ 的一对，得到数量仅依赖于组数 $k$ 的连通四正则多重图。两条腿属于同一自旋层才可配对，每个组在每层只有一条腿，故没有自环。

对这些图的每条边，把 $G$ 分为距离 $\le L$ 与 $>L$ 两部分。在所有短边的项里，连通性给至多 $C_{k,L}n$ 个格点选择。若某一枚固定边为长边，在各组的格点指标独立均匀时，对所有边因子用指数四的乘积空间 Hölder 不等式，每个独立指标刚好进入四个因子。即逐个指标对含它的四个因子用 Hölder，所得剩余因子的四次幂继续按下一指标积分。撤去概率归一化后，长边项至多为

$$
 n^{k/2}\,b_4^{(2k-1)/4}
       \left(\sum_{|x|>L}G(x)^4\right)^{1/4}.
$$

取长边的有限并集，再令 $n\to\infty$、$L\to\infty$。故 (7) 左边的每个 $k>2$ 阶累积量趋零，奇阶由整层反演恒为零。正态矩确定分布，得到 (7)。这一论证只用四层独立及原格点二点四次幂可和。

## 匹配协方差的完整资料

令 $\Gamma_s=N(0,I_n+sC)$，$L_s^{\rm G}=d\Gamma_s/d\gamma_n$，取任一 $s\sqrt n\to z\in[0,\infty)$ 的序列。红外界给 $\|C\|_{\rm op}\le\max_i\sum_jG_{ij}^2\le CR$，故 $s\|C\|_{\rm op}\to0$。有以下三个白底内积的共同极限

$$
 \int L_{E_n,s}^2\,d\gamma_n,\qquad
 \int L_{E_n,s}L_s^{\rm G}\,d\gamma_n,\qquad
 \int (L_s^{\rm G})^2\,d\gamma_n
             \ \longrightarrow\ e^{z^2 b_4/2}.
 \tag{8}
$$

第一项是两份独立截断植入样本的 $\exp(sq\cdot q')$ 平均。由 (7) 及两份植入样本的截断概率趋一，其被积函数依分布趋于 $\exp(zN(0,b_4))$。式 (6) 取 $B=2$ 给一致可积性。第三项是 $\det(I-s^2C^2)^{-1/2}$，取对数用 $s\|C\|_{\rm op}\to0$、$n^{-1}\operatorname{tr}(C^2)\to b_4$ 即得。

第二项以独立 $X\sim N(0,C)$ 作为高斯参照输入，等于 $E[\mathbf1_{E_n}\exp(s^2 q^{\mathsf T}Cq/2)]$。真实植入样本有 $E(q^{\mathsf T}Cq)=\operatorname{tr}C^2$ 及

$$
 \operatorname{Var}(q^{\mathsf T}Cq)
 \le C_1\left[\max_i\sum_{j\in I}G_{ij}^2\right]^2
                          \operatorname{tr}(C^2)
 \le C_2 R^2 n=o(n^2).
$$

这里应用原双副本任意二次型的方差界。另一方面，(2) 在零处的二阶系数给 $G\preceq K$。Schur 乘积定理给 $K\circ K-C=(K-G)\circ(K+G)\succeq0$，故 $q^{\mathsf T}Cq\le W(q)\le(b_K+1)n$ 于整个 $E_n$。这证明第二项的极限。[任意全秩二次型的原图方差界 (3)](overlap-observation.md)

将 (8) 三项组合得 $\|L_{E_n,s}-L_s^{\rm G}\|_{L^2(\gamma_n)}\to0$。补回先验所丢的 $L^1$ 质量 $P(E_n^c)=o(1)$ 即得 (1)。对任意固定 $z_0$，结论可以在 $0\le s\sqrt n\le z_0$ 上取上确界，这是对任意违例序列再取 $s\sqrt n$ 收敛子列的结果。

进一步，若 $s\sqrt n\to z$，在白噪声 $g$ 下有原模型的局部渐近正态展开

$$
 \log L_s(g)=\frac{s}{2}\big[g^{\mathsf T}Cg-\operatorname{tr}C\big]
             -\frac{s^2}{4}\operatorname{tr} C^2+o_{\gamma_n}(1).
 \tag{9}
$$

先对精确高斯似然展开 $\log\det(I+sC)$ 与 $sC(I+sC)^{-1}$。中心化二次余项方差为 $O(s^4\operatorname{tr}C^4)=o(1)$，确定高次余项为 $O(s^3\|C\|_{\rm op}\operatorname{tr}C^2)=o(1)$。首项是独立中心化高斯平方的加权和，因 $s\|C\|_{\rm op}\to0$，其极限为 $N(0,z^2b_4/2)$。故高斯似然在白底依概率避开任意趋零阈值，(1) 使取对数后也可将它替成真似然。取真实数据时，用高斯资料的精确二次型或指数换律，(9) 的极限正态均值改为 $+z^2b_4/4$，方差仍为 $z^2b_4/2$。特别地，若 $0\le z<\infty$，

$$
 \lim\|P_s-\gamma_n\|_{\rm TV}
    =2\Phi\!\left(\frac{z\sqrt{b_4}}{2\sqrt2}\right)-1 .
 \tag{10}
$$

高斯似然在白底的二阶矩有界，故总变差极限可由极限对数正态直接积分。若 $s\sqrt n\to\infty$，仅看 $\sum Z_i^2$ 已使总变差趋一。给定任意植入样本该统计的分布都是非中心 $\chi^2_n(ns)$，均值 $n+ns$、方差 $2n+4ns$，与白底在阈值 $n+ns/2$ 的误判概率都趋零。这说明 (4) 已达到了原白底能够覆盖的强度边界。

## 单个有标记观测的方差

用独立仪器对同一 $q$ 读两次，记为 $Z_1,Z_2$。在和、差方向作正交变换，其联合律正是 $P_{2s}\otimes\gamma_n$ 的逆变换。由 (1)，在 $s\sqrt n$ 有界时，该联合律与同协方差的高斯对在总变差上相差 $o(1)$。高斯对的两个边际协方差均为 $I_n+sC$，交叉协方差为 $sC$，因此两份资料的高斯最大相关系数为 $\|sC(I_n+sC)^{-1}\|_{\rm op}=o(1)$。可通过在对角基底中展开高斯 Hermite 多项式直接得到。于是任何一致有界的 $F_R$ 均有 $\operatorname{Cov}(F_R(Z_1),F_R(Z_2))=o(1)$。

若原先验标记 $H$ 有 $E H=0$、$E|H|^4\le C$，条件于 $q$ 时两份仪器独立于 $H$。若 $\operatorname{Var}(E[H\mid Z_1])$ 沿子列有正下界，可将此后验读数截于一个固定大区间取得有界的 $F_R$，使 $\operatorname{Cov}(H,F_R(Z_1))\ge c$。但其平方至多为 $\operatorname{Var}(H)\operatorname{Cov}(F_R(Z_1),F_R(Z_2))=o(1)$，矛盾。因此这个结论在每个有限 $z$ 上对所有这类可能随尺度改变的标记和解码器成立。结合真实重叠在 $t=K d_R\log(e/d_R)$ 的远窗重构结果，严格记录上有

$$
 \frac{d_R\log(e/d_R)}{J/\sqrt n}\longrightarrow\infty .
 \tag{11}
$$

若比值有一条有界子列，则 $J/\sqrt n\le CR^{-1/2}$ 使 $d_R\to0$，而该子列的两台仪器仍给上述不可重构性，与远窗重构矛盾。这里 $J/\sqrt n\asymp h\sqrt J$，下一节给出这个比值关于 $R$ 的显式发散下界。[真实远窗重构的使用与两次仪器 (9)–(10)](overlap-weak-data.md)

## 直接在匹配高斯底上截断

还能使已匹配资料的强度越过常数一个幂。令 $z_R^*=[R/\log(2+R)]^{1/12}$。存在固定 $c,c'>0$ 使

$$
 \sup_{0\le z=s\sqrt n\le c z_R^*}
 \|P_s-\Gamma_s\|_{\rm TV}\longrightarrow0,\qquad
 d_R\log(e/d_R)\ \ge\ c' z_R^* J/\sqrt n
 \quad\text{于上述严格记录}.                                      \tag{12}
$$

特别地，任意固定 $\epsilon<1/12$ 都有 $d_R\log(e/d_R)/(R^\epsilon J/\sqrt n)\to\infty$。对每个 $R$ 的参照保留完整协方差 $I_n+sC$，其相对白噪声的二阶矩在增长的强度下可非常大。下面直接估计相对 $\Gamma_s$ 的二阶矩。

**典型先验。** 对 $T\ge2$，上文的 $\varepsilon_T\le C\log(2+T)/\sqrt T$。事实上 $H_T(x)\le\min\{K(x),C/\sqrt T\}$，后一界由 $\int_T^\infty(e^{-uA})_{00}du\lesssim T^{-1/2}$ 得到，可用 Fourier 热核直接积分。对距离 $\sqrt T$ 分割 $G^2K H_T$ 的三维壳和即得。取 $T=R$，(5) 的双空间分块与 Markov 不等式给 $\|M_q\|_{\rm op}\le\sqrt n R^{-1/8}$ 的概率趋一。记 $v_n=\operatorname{tr}C^2/n$。式 (8) 的二次型方差还给 $|q^{\mathsf T}Cq/n-v_n|\le R^{-1/6}$ 的概率趋一。将这两个条件及 $W(q)\le(b_K+1)n$ 合成新的截断 $E$。它对 $q\mapsto-q$ 不变，且与 $z$ 无关。式 (3) 现在给 $\sup_{q\in E}E_{q'}e^{\pm 2s q\cdot q'}\le e^{Cz^2}$，在 (12) 全窗统一成立。

**四份高斯对照的连通矩。** 置 $S=q\cdot q'/\sqrt n$，并令 $S_{\rm G}=n^{-1/2}\sum_i X_i^1 X_i^2 X_i^3 X_i^4$，其中四份 $X$ 独立同律且为 $N(0,G)$。二者的二阶矩均为 $v_n$。对所有偶数 $k$，有 $E S^k\le E S_{\rm G}^k$，因为展开后的格点系数都为正，每个独立 Ising 层的偶矩均由同二点高斯的 Wick 矩上盖。于是只须对这份高斯对照的累积量给出随阶数的预算。其奇阶为零，偶数 $k\ge4$ 有

$$
 \frac{|\kappa_k(S_{\rm G})|}{k!}
 \le \left[C k R^{-1/4}\{\log(2+R)\}^{1/4}\right]^k .          \tag{13}
$$

取 $G_{ij}=\langle u_i,u_j\rangle$ 的实 Gram 向量，置 $\mathsf T=\sum_{i\in I}u_i^{\otimes4}$。它的 Hilbert–Schmidt 范数是 $\sqrt{nv_n}\asymp\sqrt n$。将 $j$ 条腿与余下 $4-j$ 条腿分到矩阵两侧，算子范数至多为 $\|G^{\circ j}\|_{\rm op}^{1/2}\|G^{\circ(4-j)}\|_{\rm op}^{1/2}$，由两族张量幂向量的 Gram 矩阵相乘得到。对 $j=1,2,3$，红外壳和依次给 $\|G\|_{\rm op}\lesssim R^2$、$\|G^{\circ2}\|_{\rm op}\lesssim R$、$\|G^{\circ3}\|_{\rm op}\lesssim\log(2+R)$。故三个展开矩阵的算子范数与 $\|\mathsf T\|_{\rm HS}$ 之比均至多为 $\eta=C R^{-1/2}\sqrt{\log(2+R)}$。

高斯累积量只留下四个独立 Wick 配对的连通并图。每一层自身就是一个完整匹配。任选第一层的 $k/2$ 个不共端点的匹配对，因图连通且 $k>2$，每对端点共用的边数只能为一至三。对每一对，先沿它们全部共用腿收缩两枚 $\mathsf T$，新张量的 Hilbert–Schmidt 范数至多为原两个范数乘积再乘 $\eta$，由矩阵乘法范数界即得。余下张量网络没有自环，其全收缩至多为各点 Hilbert–Schmidt 范数的乘积，可在任一正交基对绝对系数逐边用 Cauchy 不等式。故除去 $n^{k/2}$ 后，每个图至多 $C^k\eta^{k/2}$。共有至多 $[(k-1)!!]^4$ 个四重匹配，除以 $k!$ 后至多为 $(Ck)^k$。这就证明 (13)。

**相对高斯指数的比较。** 令 $m$ 为大于 $A(z^2+\log(2+R))$ 的最小偶数，$A$ 是足够大的固定常数。由截断对称性，奇幂积分为零，各偶幂非负，故将 $e^{zS}$ 展开至 $m$ 阶时，两份典型植入样本上的每个偶项都由原未截断矩上盖。其余幂总和在截断下至多 $2^{-m}E[\mathbf1_E(q)e^{2z|S|}]=o(1)$，由上面的条件指数界。对低阶多项式按矩与累积量分割，并将高于二阶的累积量换成绝对值，得

$$
 E[\mathbf1_E(q)\mathbf1_E(q')e^{zS}]
 \le e^{z^2 v_n/2}
       \exp\!\left(\sum_{j=3}^{m}\frac{z^j|\kappa_j(S_{\rm G})|}{j!}\right)+o(1)
 =e^{z^2 v_n/2}[1+o(1)].                                      \tag{14}
$$

第一步先用四份高斯对照上盖每个偶矩，再对次数 $\le m$ 的系数作矩与累积量展开，放开余下正系数。由 (13)，和式被公比 $CmzR^{-1/4}\{\log(2+R)\}^{1/4}$ 的几何级数上盖。在 $z\le c z_R^*$ 取充分小的固定 $c$，该公比至多 $1/2$，因为 $m=O_A(z^2+\log R)$。每个固定 $j\ge3$ 的项用 (13) 中的 $j$ 代替 $m$ 后趋零，故整个和式一致趋零。这里的误差相对于 $e^{z^2v_n/2}$，可以支付增长的 $z$。

**在正确底上的核。** 记 $H_s=C(I_n+2sC)^{-1}$、$a_s=\det(I_n+sC)/\sqrt{\det(I_n+2sC)}$。直接对两份确定植入样本的平移高斯密度作积分，得到

$$
 \int \frac{L_{E,s}^2}{L_s^{\rm G}}\,d\gamma_n
 = E\!\left[
 \mathbf1_E(q)\mathbf1_E(q')\,a_s
 \exp\left\{zS-\frac{s^2}{2}(q+q')^{\mathsf T}H_s(q+q')\right\}
 \right].                                                       \tag{15}
$$

例如，积分中的高斯精度是 $I_n+sC(I_n+sC)^{-1}$，其逆是 $I_n-sH_s$，而 $\|q\|^2=\|q'\|^2=n$。这给出 (15) 的因子及符号。行列式的对数为 $z^2 v_n/2+O(z^3 R^{-1/2})$，由 $s\|C\|_{\rm op}\le C z R^{-1/2}$ 得到。

交叉项也可在所需指数精度下控制。对每个偶整数 $p\ge2$，有 $\|q^{\mathsf T}Cq'\|_p\le C p^2\sqrt{\operatorname{tr} C^4}\le C p^2 n R^{-1/2}$。确实，$C$ 逐项非负，展开偶矩后逐层用 Wick 上盖，所得为四份独立协方差 $G$ 的高斯向量给出的纯四次混沌，二阶矩正是 $\operatorname{tr} C^4$。高斯超收缩给 $p^2$ 的常数。取 $p$ 为充分小常数乘 $R^{1/6}$ 附近的偶数，得到

$$
 P\big(|q^{\mathsf T}Cq'|>nR^{-1/6}\big)\le e^{-cR^{1/6}} .
$$

这部分在 (15) 中的总积分为 $o(1)$，因为 $z^2=o(R^{1/6})$，且 $H_s\succeq0$，对截断的 $e^{zS}$ 用 Cauchy 与 $E[\mathbf1_E(q)e^{2zS}]\le e^{Cz^2}$。在其它截断对上，用 $H_s\succeq(1-2s\|C\|_{\rm op})C$ 及两份自身的 $C$ 能量下界，得

$$
 \log a_s-\tfrac{s^2}{2}(q+q')^{\mathsf T}H_s(q+q')
     \le -z^2 v_n/2+O(z^2 R^{-1/6}+z^3R^{-1/2}).
$$

后一误差在 (12) 的范围趋零，与 (14) 合用将 (15) 上盖于 $1+o(1)$。因 $\int L_{E,s}d\gamma_n=P(E)\to1$，截断密度相对匹配高斯的 $L^2$ 距离趋零，补回 $P(E^c)$ 即得总变差结论。两台仪器用到 $2s$，可在 $z\le(c/2)z_R^*$ 上使用 (12) 第一式，且整段有 $\|sC\|_{\rm op}=o(1)$。前节的高斯最大相关证明遂给同样的全面失信。若远窗重构所需的 $K d_R\log(e/d_R)$ 在这段宏观强度内出现无穷多次，就得到矛盾，由此得到 (12) 的第二式。这个幂次增益仍未给出题面所需的尺度一致正缺口。
