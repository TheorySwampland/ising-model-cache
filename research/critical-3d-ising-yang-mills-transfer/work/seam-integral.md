# 原接缝中间耦合的磁化率读数

取三维临界格中镜面对称的两片相邻方窗，各含 $N$ 站，磁化为 $S_0,S_1$。把两半之间的所有最近邻键置为 $k\in[0,\beta_c]$，其余键仍为 $\beta_c$。以下统一用已缝零场方差 $V_P=\operatorname{Var}_{\beta_c}(S_0+S_1)$ 定标，写 $F_\pm=(S_0\pm S_1)/\sqrt{V_P}$、$F=F_+$、$s=V_P/N$。先在镜像有限自由盒推导，再对固定磁窗自由耗尽。采用原稿的双侧增长记录时，$s=R^{2-p+o(1)}$，已缝正模的缺口 $d=-\kappa_{4,\beta_c}(F)$ 的正常数下界可传到固定光滑体窗。[原面到体窗的传递](../../critical-3d-ising-free-tangent/work/layer-source-quartic-transfer.md) · [增长记录](../../critical-3d-ising-free-tangent/work/physical-plane-coupling-window.md)

## 从一个中间耦合传回硬端

令 $v_k=\operatorname{Var}_k F$，$D_k=-\kappa_{4,k}(F)$，$v_k(t)=\operatorname{Var}_{k,tF} F$ 是加同向实场后的截断两点在方窗上的和。对每个 $k$ 和实 $t$ 均有
$$
 \frac{t^2D_k}{6(1+t^2\sqrt{D_k/12})}
 \ \le\ v_k-v_k(t)\ \le\ \frac{t^2D_k}{2}
 \ \le\ \frac{t^2d}{2}.                                             \tag{1}
$$
有限盒正源 Lee–Yang 零点为 $\pm i a_j$，$v_k=2\sum_j a_j^{-2}$，$D_k=12\sum_j a_j^{-4}$。对对数乘积取二阶导，每项方差损失为 $2t^2a_j^{-4}(3+x_j)/(1+x_j)^2$，$x_j=t^2/a_j^2$。最后因子介于 $(1+t^2\sqrt{D_k/12})^{-1}$ 与 $3$ 之间。正源槽逐项增键的四阶单调性给 $D_k\le d$。这些不等式也适用于非均匀、逐键位于 $[0,\beta_c]$ 的真实接缝。[Lee–Yang 乘积的剪面应用](../../critical-3d-ising-free-tangent/work/sewn-surface-critical-window.md) · [Ursell 增键定理](https://arxiv.org/abs/2207.12247) · [证明勘误](https://arxiv.org/abs/2611.09151)

因此在一个中间耦合 $k_R$ 测得 $v_{k_R}-v_{k_R}(t)\ge\delta>0$，就有 $d\ge2\delta/t^2$。若按中间态自身的方差施固定归一场 $tF/\sqrt{v_k}$，读取相对跌幅 $q_k=1-v_k(t/\sqrt{v_k})/v_k$，则传到硬端的下界为 $2v_k^2q_k/t^2$。可用零场跨缝量 $B(k)=4\langle S_0S_1\rangle_k/V_P$ 选站。$B(0)=0$，$B(\beta_c)=1-O(1/s)$，且 $v_k-B(k)=\operatorname{Var}_kF_-\ge0$。固定 $0<b<1$，取 $B(k_R)=b$ 即保住 $v_{k_R}^2\ge b^2$。此中间值存在，因 GKS 与临界自由态唯一性给固定窗的连续性，也可在足够大的自由盒中先选站。所需的新物理输入便是一列这类中间态的 $q_{k_R}\ge c>0$。[跨缝二点与正负源](../../critical-3d-ising-free-tangent/work/intermediate-seam-response.md) · [缺陷面态的连续性](../../critical-3d-ising-free-tangent/work/physical-plane-coupling-window.md)

## 局部自旋能解释多少磁方差

允许按先前揭露的自旋值自适应选下一站，最多读 $m$ 个不同的站。记 $\mathcal A$ 为站址与读数的完整记录，可包括独立随机种子。在零场或单站幅度有固定上界 $H$ 的任意实外场下，对 $X=F_+$ 或 $F_-$ 都有
$$
 \operatorname{Var}(\mathbb E[X\mid\mathcal A])
 \le \cosh^2(6\beta_c+H)\,
          \mathbb E\sum_{z\ \mathrm{已读}} g(z)^2,
 \qquad g(z)=\langle F\sigma_z\rangle_{\beta_c,0}.                  \tag{2}
$$
给定过去，令 $u_z$ 为下一枚自旋的条件均值。因自旋取两值，揭露它对条件均值鞅所增加的条件方差精确为 $\operatorname{Cov}(X,\sigma_z\mid\mathrm{过去})^2/(1-u_z^2)$。有限能量给 $|u_z|\le\tanh(6\beta_c+H)$。给定过去等价于把已读站钉成指定符号。任意实场截断两点上盖可先作用于这些站的有限钉场，再取极限。FKG 给每个条件截断两点非负，故带符号磁源亦可用绝对系数上盖，再用 GKS 恢复全部缝键就得到 $g(z)$。最后对鞅增量求平方和。固定随机种子后每段历史只规定已读的值，故自适应选址无额外条件费用。[Ding–Song–Sun 推论 1.3](https://arxiv.org/abs/2107.09243)

原面方窗的全格磁势满足 $\sup_z g(z)^2\le C s/N$，其中 $z$ 可以在面外。于是任何由这份记录构成的读数 $Y$ 都满足
$$
 |\operatorname{Cov}(X,Y)|^2\le C_H\operatorname{Var}(Y)\,m s/N .   \tag{3}
$$
同样的上盖也约束整份报告分辨同场与反场的能力。对固定 $t$，沿 $uF_\pm$ 从零走到 $t$；若 $A$ 是报告的任一事件，$\partial_u\mathbb P_u(A)=\operatorname{Cov}_u(\mathbf1_A,F_\pm)$。以 (3) 积分，再经零场比较两端，得
$$
 \|\mathcal L_{k,tF_+}(\mathcal A)-\mathcal L_{k,tF_-}(\mathcal A)\|_{\rm TV}
              \le C_t\sqrt{m s/N}.                                   \tag{4}
$$
常数对 $k$ 一致，且两个端点使用同一读法。有限盒的上界对盒一致，固定有限报告可直接取自由耗尽；自适应随机种子先条件化再积分。故一个能获得固定份额磁方差、或能以固定优势分清这两种外场的原站报告至少要读 $cN/s=R^{p+o(1)}$ 站。这个结论针对所读的微观站数，允许的单个宏观磁化本身就汇集了大量微观站。[原面磁势的壳和上盖](../../critical-3d-ising-free-tangent/work/physical-plane-coupling-window.md)

## 零场秩与有限实场的差额

只保留每个 $k$ 的两层协方差矩阵，可以逐个 $k$ 构造高斯对照。取独立标准正态 $Z_+,Z_-$，设高斯对照的同反源分别为 $\sqrt{v_k} Z_+$ 与 $\sqrt{v_k-B(k)} Z_-$。镜面对称使真实同反源协方差为零，因而该对照逐点复制整条 $B(k)$、两个特征值及正模锁住的终点秩。其两份源压力之差恒为 $t^2B(k)/2$，在 $k=\beta_c$ 趋 $t^2/2$；其实场方差跌幅处处为零。这是对给定零场数据的高斯实现，实际 Gibbs 接缝的局部耦合导数仍可提供超出这些数据的约束。

原接缝两外场的逐键二点积分 $I_R(t)$ 满足 $t^2/2-I_R(t)\asymp_t d$。式 (1) 将同一缺口的下界缩到一处中间实场，式 (4) 划出小站数几何见证的分辨率。这些式子均未在三维原模型给出一处尺度一致的磁化率跌幅。齐次零场轴向两点慢衰减的既有充分条件涉及整格 $G(x)$ 的空间尺度变化，另用四根接通估计传给磁场。将接缝读数也称作“两点”并不能将两种输入互换。[原接缝面积公式 (7)–(8)](../../critical-3d-ising-free-tangent/work/sewn-surface-critical-window.md) · [齐次零场两点的条件结论及复核状态](../../critical-3d-ising-lorentzian/output/status.md)
