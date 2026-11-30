# 任意弱的格点高斯报告与三枚分离重叠的后验响应

在精确临界无限自由态取 $q_x=\sigma_x^1\sigma_x^2$，沿 $p_*<3/2$ 的严格记录，用体窗概率 $\pi$、$h=h_R$ 和 $Y=h^{-1}\sum_x\pi_xq_x$。令 $B_x$ 为独立标准布朗运动，给观察者

$$
       W_x(t)=B_x(t)+t\frac{\sqrt{\pi_x}}h q_x,\qquad
       D_R(t)=\operatorname{Var}E[Y\mid W(t)] .
$$

每个尺度只有有限个 $\pi_x>0$。最终值已经是整段路径的充分统计量。若原磁化场沿此子列高斯，则对每个固定 $t>0$ 有 $E\operatorname{Var}(Y\mid W(t))\to0$。下面的推导还将发生恢复所需的非线性响应定位到三枚彼此分离的原重叠格点。

## 从离散报告到独立高斯噪声

先固定 $R$。每次从 $\pi$ 独立抽精确坐标，报告实际重叠乘一枚均值 $\eta>0$ 的独立符号。取 $\eta\downarrow0$，令 $n\eta^2h^2\to t$。对每个 $x$，充分统计量是 $S_x=\operatorname{arctanh}(\eta)\sum_{i:z_i=x}b_i$，后验相对原律的密度正比于 $\exp(\sum_x S_xq_x)$。给定原 $q$，多维中心极限定理使 $S_x$ 联合收敛于彼此独立的正态量，其均值为 $t\pi_xq_x/h^2$、方差为 $t\pi_x/h^2$，即 $\sqrt{\pi_x}W_x(t)/h$。抽样次数的坐标间协方差乘 $nO(\eta^4)$ 后消失。固定尺度上，任一可积 $m(q)$ 的条件均值只含观测位置各有限符号型上的原条件均值，是外场的有界连续函数；条件协方差也同理。

记 $A(t)=E\operatorname{Cov}(m,Y\mid W(t))$、$V=\operatorname{Var}m$、$d=-2\operatorname{Cov}(m(q),m(-q))$。对递增 $m$，[带噪符号揭示不等式](sparse-overlap-degree.md)与其非增的离散 $A_j$ 给 $t A(t)^2/4\le\sqrt{2Vd}$。在原高斯假设下，固定平滑宽度的域响应 $m_\epsilon$ 有 $d\to0$，而 $Y$ 在 $L^2$ 中由 $m_\epsilon(q)-m_\epsilon(-q)$ 的有界倍数以趋零误差逼近。先取 $R\to\infty$、再取 $\epsilon\downarrow0$ 即得上述完全恢复。[原平滑逼近与翻转公式](sparse-overlap-reconstruction.md)

原高斯通道后验本身就是原重叠在外场 $\sqrt{\pi_x}W_x/h$ 中的倾斜，因 $q_x^2=1$ 使似然的二次项为常数。故每份后验均保持 FKG 格条件。令 $\langle\cdot\rangle_s$ 表示时刻 $s$ 的后验均值，写

$$
 a_x=\langle q_x\rangle_s,\quad c_x=\operatorname{Cov}_s(Y,q_x),\quad
 K_{xz}=\operatorname{Cov}_s(q_x,q_z),\quad
 P_R(s)=E\sum_x\pi_xa_x^2.
$$

对任一有界 $s$，实际上 $\sup_x E a_x^2\to0$。额外公开以 $x$ 为心、半宽 $L$ 的立方盒外两份原自旋。给定它们，盒内两份原场独立，各自在 $x$ 的均值绝对值至多原盒正边界磁化 $m^+(L)$，而盒外高斯报告已无额外信息。盒内报告相对纯高斯的条件相对熵平均至多 $s\sum_{z\in Q_L(x)}\pi_z/(2h^2)$，也是它们对 $q_x$ 的条件互信息上界。二元 Pinsker 不等式控制新增条件均值的均方，得到

$$
             E a_x^2\le m^+(L)^4+C s (1+L)^3/(R^3h^2).
$$

严格记录上 $R^3h^2\to\infty$。先取场极限，再由精确临界的正边界磁化衰减令 $L\to\infty$。[临界唯一性输入](infinite-overlap-domain.md)

## 三阶条件累积量与近点费用

以下范数及内积以 $\pi$ 为格点权，$\kappa_s$ 为后验累积量。独立高斯增量给

$$
\begin{aligned}
 D_R'(s)&=h^{-2}E\|c\|_2^2,\qquad
 P_R'(s)=h^{-2}E\|K\|_{\rm HS}^2,\\
 D_R''(s)&=h^{-4}E\left[
    \sum_{x,z}\pi_x\pi_z\kappa_s(Y,q_x,q_z)^2-2\langle c,Kc\rangle
 \right].
\end{aligned} \tag{1}
$$

确实，利用后验的有限和表达式对高斯增量用 Itô 公式。写 $dI_x=dW_x-(\sqrt{\pi_x}/h)a_x\,ds$，它在观测过滤下是标准布朗增量，因为扣去条件漂移后是连续鞅，且二次变差矩阵为单位阵。$d\langle F\rangle_s=\sum_z(\sqrt{\pi_z}/h)\operatorname{Cov}_s(F,q_z)\,dI_z$。于是 $dc_x$ 的噪声系数为 $(\sqrt{\pi_z}/h)\kappa_s(Y,q_x,q_z)$，漂移为 $-h^{-2}\sum_z\pi_z c_z K_{zx}\,ds$，即得 (1)。在零场 $\kappa_0(Y,q_x,q_z)=0$。由 $K_0(x,z)=G(x,z)^2$、$\|K_0\|_{\rm op}\le Ch^2$ 和 $\langle{\bf1},K_0{\bf1}\rangle\asymp h^2$，谱 Jensen 不等式给 $D_R'(0)\asymp1$、$-D_R''(0)=2\langle{\bf1},K_0^3{\bf1}\rangle/h^6\asymp1$。

取格距半径 $\ell$，令 $m_\ell=\sup_x\pi(Q_\ell(x))$。定义仅保留三枚两两距离大于 $\ell$ 的项

$$
  T_\ell(s)= h^{-6}E\!\sum_{|x-z|_\infty>\ell}\!\pi_x\pi_z
  \left[\sum_{y:\min(|y-x|_\infty,|y-z|_\infty)>\ell}
       \pi_y\kappa_s(q_y,q_x,q_z)\right]^2.
$$

原模型对每个 $t,\ell$ 满足

$$
 D_R(t)\le tD_R'(0)+C t\frac{m_\ell}{h^2}D_R(t)
      +C t\left(\frac{m_\ell}{h^2}\right)^2P_R(t)
      +2\int_0^t(t-s)T_\ell(s)\,ds . \tag{2}
$$

因为 $q_x+q_z\pm q_xq_z$ 都递增，FKG 使 $|\kappa_s(Y,q_x,q_z)|\le2(c_x+c_z)$。将 $|x-z|_\infty\le\ell$ 的项代入 (1)，费用至多 $16m_\ell D_R'(s)/h^2$。对另外两种近碰令 $\tau(y,x,z)=\kappa_s(q_y,q_x,q_z)$。当 $y$ 靠近 $x$ 时，用递增的 $q_z$ 作测试得 $|\tau|\le2(K_{zx}+K_{zy})$。因此 $\sum_{|y-x|_\infty\le\ell}\pi_y|\tau|$ 在 $L^2(\pi_x\pi_z)$ 的范数至多 $4m_\ell\|K\|_{\rm HS}$：第一项直接成立，第二项中的近邻求和算子因对称及行和至多 $m_\ell$ 而有相同算子范数界。$y$ 靠近 $z$ 同理。以 $(u+v)^2\le2u^2+2v^2$ 分开远近项后，目标点近碰的费用至多 $C(m_\ell/h^2)^2 P_R'(s)$。最后 $K$ 半正定，将 (1) 二次积分，并用 $D_R(0)=P_R(0)=0$，即得 (2)。

若原场高斯，可选 $t_R\downarrow0$ 的对角序列，使恢复成立且 $P_R(t_R)=o(t_R)$。这是逐个固定 $t$ 的两项极限，选取时亦可使 $h^2/t_R\to0$。取 $\ell_R=\lfloor c R (h^2/t_R)^{1/3}\rfloor$，有 $\ell_R\to\infty$、$\ell_R/R\to0$。选小的固定 $c$，第二项可吸收到左侧，第三项趋零，$D_R(t_R)$ 有正常数下界。因此

$$
           \liminf_{R\to\infty}\int_0^{t_R}(t_R-s)T_{\ell_R}(s)\,ds>0. \tag{3}
$$

这个远点贡献还发生在正常数概率的一组观测历史上。令 $T=t_R$，用 $U_\ell(s)$ 记 $T_\ell(s)$ 拿掉外部期望后的路径读数。存在固定 $a,b>0$ 使同一对角序列满足

$$
     \liminf_{R\to\infty}P\!\left(\int_0^T (T-s) U_{\ell_R}(s)\,ds\ge a\right)\ge b. \tag{4}
$$

确实，令 $b_s=c_s/h$、$M_s=\langle Y\rangle_s$、$B_u=[M]_u=\int_0^u\|b_s\|_2^2ds$。连续鞅的 Burkholder–Davis–Gundy 与 Doob 不等式给 $EB_T^2\le C E|M_T|^4\le C EY^4\le C'$。以加权 $U_{\ell_R}$ 积分首次达到 $a$ 的时刻与 $T$ 的最小值为 $\tau$。对 $(T-s)\|b_s\|_2^2$ 用停止 Itô 公式，半正定漂移和末时非负边界项都可从上界中去掉。剩下的总括号按 (2) 的近远分拆支付，因近项均非负可用整段近项的原期望上界，得到

$$
     E B_\tau\le T D_R'(0)+2a+
           C T(m_\ell/h^2)D_R(T)+C T(m_\ell/h^2)^2P_R(T).
$$

选取上述足够小的格宽常数 $c$ 及足够小的 $a$，右侧低于 $D_R(T)$ 一项固定正量。$EB_T=D_R(T)$，而 $E(B_T-B_\tau)\le (EB_T^2)^{1/2}P(\tau<T)^{1/2}$，所以得到 (4)。这里三枚插入共用同一份由原重叠生成的随机外场。如何上盖这些远点的累计贡献，仍是全次数不可恢复的缺口。

## 线性高斯观测能压缩到多少维

对 $W(t)/\sqrt t$ 先作任一由先验信息固定的 $m$ 维正交投影，之后允许任意非线性估计。其互信息至多 $C t m^{2p'/3}$，其中 $p'<3/2$ 是严格记录的二点包络指数。事实上，与纯标准高斯相比较，互信息至多 $t/(2h^2)$ 乘以加权协方差 $K_0$ 的前 $m$ 个特征值之和。按宏观距离 $u$ 将 $K_0$ 拆开，近核算子范数至多 $Ch^2u^{3-2p'}$，远核 Hilbert–Schmidt 范数至多 $Ch^2u^{3/2-2p'}$。前者用行和，后者用严格记录的 $G^4$ 积分。对秩 $m$ 的投影分别乘 $m$ 与 $\sqrt m$，取 $u=m^{-1/3}$，得到所述上界；格点数为 $O(R^3)$，截止在一个格距只改变固定常数。

高斯反设下的极限 $Y=\int f\Phi_1\Phi_2$ 无原子。可取协方差平方根与乘 $f$ 算子的奇异值分解，得到一组独立高斯对的乘积和，至少有一个非零系数。条件在第一份高斯坐标上，所得分布几乎必然是方差为正的正态。若预测均方误差趋于零，对极限分布作任意固定 $k$ 个等概率区间划分，格点 $Y$ 的区间标签便能以误差趋零恢复。因此互信息下极限至少为 $\log k$，任取 $k$ 得互信息必须发散。完全恢复要求 $t_R m_R^{2p'/3}\to\infty$，即使所选读数是依原协方差最优的线性模式。

压缩还会影响原揭示证明所用的条件 FKG。考虑任一线性高斯观测 $Aq+Z$，$Z$ 有可逆协方差 $\Sigma$，令 $J=A^{\mathsf T}\Sigma^{-1}A$。后验除了外场还含 $-q^{\mathsf T}Jq/2$。要在全部原重叠上保持格条件，任何图距至少五的两点 $x,y$ 都须有 $J_{xy}\le0$。确实，在两点的半径二格球内，除两中心以外固定交替棋盘符号。每个中心的同号分量无论中心取何符号都只可能为孤点或周围的封闭星形。由[同号域的原重叠权](overlap-vacuum-color.md)，给定其余符号时这两个中心的权分解，原对数权在 $x,y$ 的二元混合差恰为零。该局部背景有正概率，也可直接在有限自由盒验证。加入观测后混合差成为 $-4J_{xy}$。

若各报告独立加噪且 $A$ 非负，则每个报告的支撑直径至多四。故任意弱的一个正权宏观平均也会破坏原后验格条件。对允许带符号权重的一般 $A$，将格点按三坐标模五分成 $125$ 类。每类中 $\Sigma^{-1/2}A$ 的非零列单位化后两两内积非正。若一类有 $k$ 列，单位列 Gram 矩阵 $H$ 满足 $\operatorname{tr}H^2\le k-\sum_{i\ne j}H_{ij}\le2k$，从而 $k^2\le\operatorname{rank}(H)\operatorname{tr}H^2$ 给秩至少 $k/2$。因此一个真正保留全重叠格条件的线性高斯观测，若对 $N$ 个格点均有非零列，其秩至少为 $N/250$。这个秩界针对精确格条件，近似正关联若足以控制 (2) 仍需另外估计。
