# 在实际两层热浴的磁响应位置测原单层屏蔽

2026-11-30，作者推导。对[由原二点函数确定的局域双层耦合](vertical-response.md)，近乎完全同步的宏观磁化还要求一种单层响应近乎没有损失。这次普通外场可取正负两种符号，由另一份真实自旋产生，测量位置和传播年龄则由原双层的可逆逐点热浴选取。

先固定有限自由图，并用其自身的零场二点函数、单位方差正磁化 \(Y=a\cdot\sigma\) 及 \(F_i=(Ga)_i,\ w_i=a_i/F_i\)。令 \(Y_1,Y_2\) 为两层读数，\(\nu_\gamma\) 为第 \(i\) 条竖键耦合 \(\gamma w_i\) 的平衡态，\(0<\gamma\le1\)，以及 \(V_\gamma=\nu_\gamma(Y_2^2)\)。给定第二层 \(\tau\)，第一层是处在**普通单层外场** \(h_i=\gamma w_i\tau_i\) 的原 Ising。写
\[
 f(\tau)=\mathbb E_{\nu_\gamma}[Y_1\mid\tau],\qquad
 H(\tau)=\gamma Y_2-f(\tau).
\]
二者都是第二层自旋的递增奇函数。在给定其余位置时令 \(\Delta_i\) 表示把 \(\tau_i\) 从 \(-1\) 改成 \(+1\) 的差。对任一 \(a_i>0\)，
\[
 \frac{\Delta_i H}{2\gamma a_i}
 =\frac1{2\gamma w_i}\int_{-\gamma w_i}^{\gamma w_i}
   \left[1-\frac{\operatorname{Cov}_{h^{i,s}}(Y,\sigma_i)}{F_i}\right]ds
                  \ \in[0,1].                                        \tag{1}
\]
这里 \(h^{i,s}\) 只把第 \(i\) 个场改为 \(s\)。下界由任意符号外场下两点截断相关不超过原零场二点，另一个方向用 FKG。积分前的因子精确依赖于 \(w_i F_i=a_i\)。由层间交换和[差磁化的重叠域比较 (6)](vertical-response.md)，
\[
 0\le\operatorname{Cov}_{\nu_\gamma}(H,Y_2)
       =\gamma V_\gamma-\langle Y_1Y_2\rangle_\gamma
       =\tfrac12\langle(Y_1-Y_2)^2\rangle_\gamma-(1-\gamma)V_\gamma
       \le1 .                                                         \tag{2}
\]
[Ding–Song–Sun 的任意符号外场定理](https://arxiv.org/abs/2107.09243)

## 用局域物理翻转抽取这个缺口

令 \(P_t=\exp(-tA)\) 为上述**完整双层自旋**的率一逐点热浴。对第二层的第 \(i\) 个格点，记 \(\eta\) 为其余全部物理自旋，\(c_{i,\eta}=\nu_\gamma(\eta)p_i(\eta)(1-p_i(\eta))\) 为该无向翻转边的电导，\(p_i\) 是由邻居和同位第一层自旋确定的热浴正概率。定义正的概率记录
\[
 \mathbb Q_\gamma(i,\eta,dt)=
     \frac{2a_i c_{i,\eta}}{V_\gamma}\,
                          \Delta_i P_t Y_2(\eta)\,dt,\qquad t\ge0.     \tag{3}
\]
吸引耦合给非负差分。对所有时间积分并用可逆 Dirichlet 形式，(3) 的总质量为 \(\operatorname{Var}_{\nu_\gamma}(Y_2)/V_\gamma=1\)。第一层翻转对 \(Y_2\) 的增量为零，故这个等式只数第二层更新。对 \(H\) 也同样。抽出 (3) 后，给被选中的格点独立抽一个在 \([-\gamma w_i,\gamma w_i]\) 均匀分布的场值 \(s\)，其余场用记录中第二层的真实符号。于是 (1)–(2) 给
\[
 \boxed{\,
 \mathbb E_{\mathbb Q_\gamma,s}
     \left[1-\frac{\operatorname{Cov}_{h^{i,s}}(Y,\sigma_i)}{F_i}\right]
   =1-\frac{\langle Y_1Y_2\rangle_\gamma}{\gamma V_\gamma}
   \le \frac1{\gamma V_\gamma} .\ }                                   \tag{4}
\]
分母不是逐样本的近似；式 (3) 的正权将 \(H\) 的格点差分精确积分成与 \(Y_2\) 的协方差。正响应随时间积分选取单点翻转的表示在原单层已有推导。这里底层链保留物理竖键，而被测的截断二点可在原**单层**有符号外场中重新采样。[原热浴的正响应记录](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/semigroup-stein.md)

另一方面记录的年龄满足
\[
 \mathbb Q_\gamma(t<T)
       =1-\frac{\nu_\gamma(Y_2 P_TY_2)}{V_\gamma}
       \le \frac{C T}{\chi_R V_\gamma},                               \tag{5}
\]
因为 \(Y_2\) 的 Dirichlet 能量至多 \(C\sum_i a_i^2\)。在给定探针和原记录尺度后，充分大的有限盒的二点数据及竖键可逼近无限态对象，(1)–(5) 的原模型陈述以此顺序成立。对记录的时间或未穷竭环境不要求预先有紧的无限维点态极限。

在 \(p_*<3/2\) 的严格记录上，若 \(d=D_R\to0\)，则 \(\gamma=1\) 或 \(\gamma=1-\lambda\sqrt d\) 时均有 \(V_\gamma\ge c_\lambda d^{-1/2}\)。由 (4)，在 (3) 实际选中的位置，把有符号场下磁响应除以 \(F_i\)，其损失期望至多为 \(C_\lambda\sqrt d\)。即使要求传播年龄至少 \(c_\lambda'\chi_R/\sqrt d\)，仍可保留至少半数概率，条件平均损失也只多一个固定因子。反向在 \(\gamma=1\)，若这个晚时翻转实验以统一的正概率给出固定正比例的屏蔽，便可排除该子列的高斯化。这里提出的未决估计直接涉及被测位置的原自旋协方差，而非竖边辅助坐标中的正负局部恢复力。

## 零竖场处的三阶系数

写 \(\rho_\gamma=\langle Y_1Y_2\rangle_\gamma/V_\gamma\)。式 (2) 给所有图上 \(\rho_\gamma\le\gamma\)。两者之差的三阶系数可在**独立两层**时计算。记 \(K_{aijk}=-\kappa_4(Y,\sigma_i,\sigma_j,\sigma_k)\)，\(M_{aijk}=\mu(Y\sigma_i\sigma_j\sigma_k)\)。则在每个固定有限探针的无限自由态上
\[
  \lim_{\gamma\downarrow0}\frac{\gamma-\rho_\gamma}{\gamma^3}
   = \frac16\sum_{ijk}w_iw_jw_k K_{aijk}M_{aijk}
   =: c_{3,R}.
                                                                         \tag{6}
\]
确实，条件均值 \(f(\tau)\) 是带场配分函数的对数源导数。对外场 \(\gamma w_i\tau_i\) 展开，其一次项是 \(\gamma Y_2\)，三次项是 \(-\gamma^3\sum w_iw_jw_k K_{aijk}\tau_i\tau_j\tau_k/6\)。因此 \(\operatorname{Cov}(H,Y_2)/(\gamma^3 V_\gamma)\) 在零点取 (6)，由于零耦合下第二层即为 \(\mu\)，\(V_0=1\)。每个固定 \(R\) 只对有限自旋集加场，泰勒系数可直接在原无限态中求取。

在上述严格记录上，若二点内区上包络指数为 \(p'<3/2\)，则
\[
                   c\,D_R\le c_{3,R}\le C\,D_R^{\,1-p'/3}.           \tag{7}
\]
GKS 给 \(M_{aijk}\ge F_iG(j,k)\)，且在支撑上 \(G(j,k)\ge c F_jF_k\)。故正的求和直接给下界。对上界，用 Wick 上界 \(M_{aijk}\le F_iG(j,k)+F_jG(i,k)+F_kG(i,j)\)。对于第一项，相当于在四点求和 \(\sum_{ijk}a_i a_j a_k K_{aijk}=D_R\) 里用 \(G(j,k)/(F_jF_k)\) 作权。若 \(|j-k|_\infty>\delta R\)，它至多为 \(C\delta^{-p'}\)。在余区用切换上界 \(K_{aijk}\le2F_jG(i,k)\)，再用 \(\sum_i a_iG(i,k)=F_k\)，其贡献至多为 \(2\sum_{|j-k|\le\delta R}a_j a_k G(j,k)\le C(\delta+R^{-1})^{3-p'}\)。其它配对相同。取 \(\delta=\min(1,D_R^{1/3})\)，并用重根下界 \(D_R\ge2/|\operatorname{supp}a|\)，得 (7)。一个独立自旋的 \(\rho_\gamma=\tanh\gamma\)，(6) 给 \(c_{3,R}=1/3\)。因而这一小耦合测量同时给非高斯性的双向判据；主要难点已集中到真实耦合附近的响应能否持续偏离其高斯值。
