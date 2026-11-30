# $o(h_R^{-4/3})$ 个精确坐标样本不能恢复宏观重叠探针

取精确临界无限自由态的两份独立原自旋，记 $q_x=\sigma_x^1\sigma_x^2$。固定非负光滑体窗的格点概率 $\pi$，令 $h=h_R$、$Y=h^{-1}\sum_x\pi_xq_x$。在 $p_*<3/2$ 的严格记录上，从 $\pi$ 独立有放回抽取 $n$ 个位置，$\mathcal L_n$ 公开全部精确位置和真实符号。定义 $D_n=\operatorname{Var} E[Y\mid\mathcal L_n]$。当 $n h^2\le1$ 时，原模型满足

$$
                    D_n\le C h^2(n+n^{3/2}). \tag{1}
$$

因此 $n=o(h^{-4/3})$ 时，所有使用精确位置的非线性预测合起来也只能解释趋零的方差。报告附加独立噪声时，数据处理给同一上界。严格记录有 $\operatorname{Var}Y\asymp1$，故[高斯反设要求的均方恢复](sparse-overlap-reconstruction.md)如能发生，必须同时有 $n\ge c h^{-4/3}$ 与 $nh^2\to0$。这将此前由[告知整张双真空簇图](sparse-vacuum-oracle.md)所得的必要条件 $nh\to\infty$ 向前推进了一个幂次。式 (1) 的证明只用原自旋二点、四矩与任意外场的单点影响比较。

## 逐点预测与全部原副本信息

在 $L^2(\pi)$ 上，核 $K_0(x,z)=G(x,z)^2$ 是重叠的原协方差。严格记录的[平方可积二点包络](overlap-square-screen.md)给 $\sup_x\sum_z\pi_z K_0(x,z)\le C h^2$，从而 $\|K_0\|_{\mathrm{op}}\le C h^2$。记 $B=\|K_0\|_{\mathrm{HS}}^2=\sum_{x,z}\pi_x\pi_z G(x,z)^4\le C h^2$。非负权的任一重叠和 $Q$ 满足 $E Q^4\le9(E Q^2)^2$：将原自旋四矩的三个 Wick 配对上界平方，再用三项平方和。因此 $EY^4\le C$。

给定前 $j$ 次完整记录 $H_j=\mathcal L_j$，记 $a_j(x)=E[q_x\mid H_j]$、$K_j(x,z)=\operatorname{Cov}(q_x,q_z\mid H_j)$，以及 $P_j=E\|a_j\|_{L^2(\pi)}^2$。后者是预测一枚按 $\pi$ 独立选择的目标点时所能解释的平均方差。对所有 $j$ 有

$$
                        P_j\le jB+Cj(j-1)h^4. \tag{2}
$$

先固定采样位置表 $S=(s_1,\ldots,s_j)$。在单份普通原 Ising 自旋上顺次揭示 $\sigma_{s_i}$。给定此前任意符号，新点从负改正导致 $E[\sigma_x]$ 的变化量至多 $2G(x,s_i)$。这是 Ding–Song–Sun 单点边界影响比较，二元揭示的条件方差增量因此至多 $G(x,s_i)^2$。若位置已知，增量为零。迭代得 $v_x(S)=E[E(\sigma_x\mid\sigma|_S)^2]\le\sum_{i=1}^j G(x,s_i)^2$。有限自由盒上的比较可先耗尽到无限态，固定有限报告的分母由有限能保持为正。[Ding–Song–Sun，定理 1.1](https://arxiv.org/abs/2107.09243)

在这同一张位置表上，将两份原自旋各自的符号都给出。两副本独立，$q_x$ 的最佳预测是两个单副本条件均值的乘积，解释方差恰为 $v_x(S)^2$。原试验能解释的方差至多这个数。此时才平均独立位置与目标 $x$。平方展开的同下标项恰为 $jB$，系数为一。异下标项由 $\sup_x\sum_z\pi_zG(x,z)^2\le C h^2$ 上盖，即得 (2)。逐个固定 $x$ 也有 $E[a_j(x)^2]\le C[(jh^2)^2+jR^{-3}]$，因为三维红外界使 $\sum_zG(x,z)^4$ 一致有限，且 $\sup_z\pi_z\le C R^{-3}$。即使各原副本的采样符号都给出，该逐点界仍成立。[原格使用的逐点红外界](critical-near-contact.md)

## 扣除未观察时的短距离协方差

每读到一个新位置 $z$，二元投影给 $P$ 的条件增量为 $\sum_x\pi_x K_j(x,z)^2/(1-a_j(z)^2)$。若 $z$ 已报告，则相应的整行和整列为零，该分式也记零。因分母至多一，对下一独立位置和旧记录平均再求和得 $\sum_{j<n}E\|K_j\|_{\mathrm{HS}}^2\le P_n$。全协方差公式亦给

$$
             K_0-E K_j=E[a_j\otimes a_j],\qquad
             \langle K_0,K_0-E K_j\rangle_{\mathrm{HS}}
                  \le \|K_0\|_{\mathrm{op}} P_j .
$$

现在展开每个差的 Hilbert–Schmidt 范数平方：

$$
 \sum_{j<n}E\|K_j-K_0\|_{\mathrm{HS}}^2
    \le P_n-nB+2\|K_0\|_{\mathrm{op}}\sum_{j<n}P_j
    \le C n^2 h^4\qquad(nh^2\le1). \tag{3}
$$

末步将 (2) 代入，并用 $B\le C h^2$。式 (2) 中的精确系数一在此抵消了整份 $nB$。直接对未中心化的 $K_j$ 用平方预算则会留下 $nB$，会损失近邻格点携带的信息量。

写 $V_j=\operatorname{Var}(Y\mid H_j)$。未报告点的 $1-a_j(z)^2\ge v_\beta=\operatorname{sech}^2(6\beta_c)$：再给出第二份原自旋及第一份在 $z$ 以外的自旋，条件方差已有这个下界。$D$ 的第 $j+1$ 步条件增量平均于新位置后，至多 $v_\beta^{-1} h^{-2}\|K_j{\bf1}\|_2^2$。$K_j$ 是半正定协方差算子，$\langle{\bf1},K_j{\bf1}\rangle=h^2 V_j$，故此量至多 $v_\beta^{-1}V_j\|K_j\|_{\mathrm{op}}$。用 $\|K_j\|_{\mathrm{op}}\le Ch^2+\|K_j-K_0\|_{\mathrm{HS}}$、$EV_j^2\le EY^4\le C$ 和 (3)，对历史及步数作 Cauchy–Schwarz 就得到 (1)。其中平方根的 $\sqrt n$ 来自最后对 $n$ 步求和；控制定向的后验算子涨落仍有可能改进这一损失。

## 坐标可模糊到什么程度

将体窗切为边长 $\epsilon R$ 的立方格，$R^{-1}\le\epsilon\le1$。若每次只报所在立方格 $C$ 与符号，记 $p_C=\pi(C)$、$Q_C=p_C^{-1}\sum_{z\in C}\pi_zq_z$，忽略空格。给定 $q$ 及这些格号后，各次报告独立，均值分别为 $Q_C$。与独立公平符号比较相对熵，得到完整粗坐标记录与 $q$ 的互信息至多

$$
                   n\sum_C p_C E Q_C^2\le C n h^2\epsilon^{-2p'}. \tag{4}
$$

这里 $p'<3/2$ 是严格记录的包络指数。每格有 $p_C E Q_C^2\le\sup_{x\in C}\sum_{z\in C}\pi_zG(x,z)^2\le C h^2\epsilon^{3-2p'}$，相关格至多 $C\epsilon^{-3}$ 个。$\pi$ 在支撑边缘可以趋零。用 Pinsker 不等式先截断 $Y$，再以一致四矩撤去截断，(4) 趋零就排除所有粗位置预测。特别当 $\theta=nh^2\to0$，只报 $\epsilon=\theta^a$ 尺度的坐标已经不够，$0<a<1/(2p')$，可将格宽截在一个格距以上。

隐去位置会实际破坏条件正关联。取原临界格上两个不同点 $x,y$，在其中等概抽一点，只报干净符号 $b$。写 $t=G(x,y)^2<1$。全局翻转对称给 $E[q_xq_y\mid b]=t$、$E[q_x\mid b]=E[q_y\mid b]=b(1+t)/2$，故

$$
                 \operatorname{Cov}(q_x,q_y\mid b)=-(1-t)^2/4<0 .
$$

因而不能把需要条件 FKG 的高斯稀疏揭示定理直接用于这些粗格号。

在保留全部精确坐标的真历史上也能读出同一分辨率的限制。令 $c_j(z)=\operatorname{Cov}(Y,q_z\mid H_j)$，$\bar c_{j,C}=\operatorname{Cov}(Y,Q_C\mid H_j)$。条件 Cauchy–Schwarz 及两项四矩界给 $E\bar c_{j,C}^2\le (EY^4 E Q_C^4)^{1/2}\le C E Q_C^2$。记 $\operatorname{Var}_{\pi|C}$ 为只在格内位置上取方差。由同一个二元增量公式，

$$
 D_n\le C\sum_{j<n} E\sum_C p_C\operatorname{Var}_{\pi|C}(c_j)
                   +C n h^2\epsilon^{-2p'} . \tag{5}
$$

于是若 $nh^2\epsilon^{-2p'}\to0$ 而完整记录解释了正常数方差，其后验响应在这些缩小格内的空间振荡必须支付正常数的累计预算。带固定独立报告噪声时，增量分母改为 $1-\eta^2a_j(z)^2$、分子乘 $\eta^2$，同一结论成立。

这些响应在宏观空间仍须分散。精确报告下条件 FKG 给正测度 $\mu_j(\{z/R\})=h^{-1}\pi_z c_j(z)$，总质量恰为 $V_j$。对任意上述格宽，前一四矩论证给

$$
 E\sum_C\mu_j(C)^2\le C h^{-2}\sum_C p_C^2 EQ_C^2
                     \le C\epsilon^{3-2p'} .
$$

末项是同一小格内两点的平方核预算。相邻小格的质量积也由两格平方和控制，每格只涉及有界个邻格。对二进格宽求和，得到 $\mu_j$ 的核 $(|u-v|+R^{-1})^{-s}$ 能量在期望中一致有界，适于任意 $0<s<3-2p'$ 及任意观测步数 $j$。式 (5) 要求的细位置振荡仍可散布在许多小格，现有界尚允许 $h^{-4/3}\lesssim n\ll h^{-2}$ 的全次数恢复。
