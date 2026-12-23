# 固定自由盒中的硬端保留

取 $\Lambda=Q_{MR}$，$M$ 固定且足够大，$n=|\Lambda|$。$\mu$ 是这张图在 $\beta_c$ 的原零场 Ising 自由律，$\nu_\lambda$ 是固定其全部二点 $C$、在全部站同时开四次势的轨道。固定非负光滑磁窗 $a_x=\varphi(x/R)$，置

$$
 v=a^{\mathsf T}Ca,\quad w=a/\sqrt v,\quad A=\sum_x w_x,\quad
 b_a=A^{-2},\quad T_\lambda=3-E_{\nu_\lambda}(w\cdot X)^4,\quad
 T_\infty=3-E_{\mu}(w\cdot\sigma)^4 .
$$

在这个盒内 $v\asymp R^3\chi_R$、$b_a\asymp b_R=\chi_R/R^3$。沿严格增长记录，软端已取得的 $T_{c/\chi_R}\asymp b_R$ 全部保留，且 $T_\infty/b_R\to\infty$。对同一条轨道，还可在任一 $\lambda\ge Cn$ 处用 $T_\lambda-C\sqrt{n/\lambda}$ 下盖硬端。[同盒方差、软端窗口及无限态传递 (5)–(5a)](matching-window.md)

## 从真实外场读出硬端

单点钉正后的 GHS 给 $-\kappa_\mu(\sigma_x,Y,Y,Y)\ge 2(E_\mu\sigma_xY)^3$，其中 $Y=w\cdot\sigma$。这是因为钉正后的三阶累积量恰为 $\kappa_\mu(\sigma_x,Y,Y,Y)+2(E_\mu\sigma_xY)^3$。乘 $w_x$ 求和并用 Jensen 即得 $T_\infty\ge2b_a$。可再利用三条远磁腿的实际饱和值。对每一站 $x$ 选任意确定的 $S_x\subset\Lambda$，写

$$
 Y_x=\sum_{y\in S_x}w_y\sigma_y,\qquad
 c_x=E_\mu(\sigma_xY_x),\qquad
 u_x=\lim_{t\to\infty}E_{\mu,tY_x}\sigma_x,\qquad
 \theta=\sum_xw_xc_x,\quad \bar u=A^{-1}\sum_xw_xu_x .
$$

$u_x$ 是仅将 $S_x$ 中有正权的站全部钉正后在 $x$ 的磁化。对 $\theta>0$ 有

$$
                T_\infty\ \ge\ \frac32 b_a\,\frac{\theta^3}{\bar u^2}.
                \tag{1}
$$

事实上，记 $d_x=-\kappa_\mu(\sigma_x,Y_x,Y_x,Y_x)$。有限铁磁图的混合 Lee–Yang 估计给 $E_{\mu,tY_x}\sigma_x\ge c_xt/(1+d_xt^2/(6c_x))$。对 $t$ 优化并用场单调得 $d_x\ge 3c_x^3/(2u_x^2)$，$c_x=0$ 的项取零。原四点核 $-U_4$ 逐项非负，故 $T_\infty\ge\sum_xw_x d_x$，即使各根保留的三个槽不同也成立。Hölder 给 $(\sum_xw_xc_x)^3\le(\sum_xw_xc_x^3/u_x^2)(\sum_xw_xu_x)^2$，即得 (1)。[单钉恒等式 CN3](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/conditional-nonlinearity.md) · [混合正谱与饱和界 MR2–MR4](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/mixed-source-response.md)

取 $S_x=\{y:|y-x|_\infty>s\}$，其中有正权的 $x$ 周围 $Q_s(x)$ 均在 $\Lambda$ 内。给定盒外自旋，盒内最近邻律的中心均值由普通全正边界盒的中心磁化 $m_s^+$ 上盖。于是 $\bar u\le m_s^+$，而

$$
   1-\theta=\sum_{|x-y|_\infty\le s} w_xw_y C_{xy}
       \le (\max_xa_x)(\sum_xa_x)\chi_s/v
       \le C_\varphi\chi_s/\chi_R .                                  \tag{2}
$$

沿严格记录，$\chi_s/\chi_R\le C(s/R)^\alpha$，取充分小的固定 $\rho>0$ 和 $s=\lfloor\rho R\rfloor$ 即给

$$
       T_\infty\ \ge\ c_\varphi\,\frac{b_R}{(m^+_{\lfloor\rho R\rfloor})^2}.
                                                                         \tag{3}
$$

在一般的 $R\to\infty$ 上，亦可取 $s_R\to\infty$、$s_R=o(R)$ 且 $\chi_{s_R}=o(\chi_R)$，因为临界 $\chi_R\to\infty$。例如在 $s\le\sqrt R$ 且 $\chi_s\le\sqrt{\chi_R}$ 的整数中取最大值。临界连续性给 $m_{s_R}^+\to0$，所以沿全部整数尺度都有 $T_\infty/b_R\to\infty$。在严格记录上，用 (3) 减去 $T_{c/\chi_R}=O(b_R)$，得到从软窗口右端到硬端的有号积分至少为 $c' b_R/(m^+_{\lfloor\rho R\rfloor})^2$。一侧传给原无限态再乘已知的 $(v/v_\infty)^2$。普通接线盒的同类门槛已有标量实场推导，(1) 还容许直接使用按根选的部分钉点及其平均饱和值。[原 Atlas 的固定截断推导](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/wired-cutoff-certificate.md) · [三维临界磁化连续性](https://arxiv.org/abs/1311.1937)

## 在有限四次强度传回同盒硬自旋

设 $\lambda\ge C_0 n$、$\eta=n/\lambda$。对所有非零非负源和有界度、有界耦合的原自由图，有同一组与图无关的常数，使

$$
        T_\lambda-C\sqrt{\eta}\ \le\ T_\infty
          \le\ T_\lambda+C\big(\sqrt{\eta}+\eta/b_a\big).               \tag{4}
$$

这里读 $\nu_\lambda$ 的**连续线性磁化**。旧稿已给整个固定协方差律相对一个显式参照 $P$ 的熵界 $D(\nu_\lambda\Vert P)\le C\eta$。在 $P$ 下先抽原 $\sigma\sim\mu$，再取 $X_x=\sigma_x U_x$，其中 $U_x$ 独立同分布并独立于 $\sigma$。模长密度正比于 $\exp[-\lambda(u^2-1)^2-b_\lambda u^2]$，$u\ge0$，$E U_x^2=1$，$|b_\lambda|\le C$。旧稿也给符号磁化四次矩的双向熵比较。[全配置熵界及符号比较 (5)–(7)](../../critical-3d-ising-spde/work/covariance-freezing.md)

写 $Z=w\cdot X$、$Y=w\cdot\sigma$、$W=Z^4$。原硬 $Y$ 具有方差一的次高斯上界，且 $|Y|\le A\le\sqrt n$，后一式来自 $v\ge\sum a_x^2$。单站积分给 $\|U_x-1\|_k\le C_k/\sqrt{\lambda}$ 及 $E\exp[c\lambda|U_x-1|^4]\le C$。可用 $|u-1|^2,|u-1|^4\le(u^2-1)^2$、有界的 $b_\lambda$ 及一维归一化 $\asymp\lambda^{-1/2}$ 逐项积分。因此对每个固定 $k$，$\|Z-Y\|_{L^k(P)}\le C_kA/\sqrt{\lambda}\le C_k\sqrt{\eta}$。特别地

$$
    |E_P W-E_\mu Y^4|\le C\sqrt{\eta},\qquad E_P W^4\le C .
$$

对非负的 $W$，$e^{-tW}\le1-tW+t^2W^2/2$ 给 $\log E_P e^{-t(W-E_PW)}\le Ct^2$ 于一切 $t\ge0$。熵变分随即给 $E_{\nu_\lambda}W\ge E_PW-C(\eta/t+t)$。取 $t=\sqrt\eta$ 即证 (4) 左侧。这一方向利用 $W\ge0$，误差与 $A$ 无关。

另一方向需要正指数矩。$0\le t\le c b_a$ 时，$tY^4\le cY^2$，且 $tA^4\le c A^2\le c n\le c'\lambda$。按 $w_x/A$ 用 Jensen，有

$$
 E_P e^{t|Z-Y|^4}\le\sum_x(w_x/A)E e^{tA^4|U_x-1|^4}\le C .
$$

再用 $Z^4\le8(Y^4+|Z-Y|^4)$、Cauchy–Schwarz、硬 $Y$ 的次高斯界，缩小 $c$ 得 $E_Pe^{2tW}\le C$。用 $E_P W^4\le C$ 支付 Taylor 余项，故 $\log E_Pe^{t(W-E_PW)}\le Ct^2$。取 $t=\min(\sqrt\eta,c b_a)$ 作熵变分，得到 (4) 右侧。

所以一处 $\lambda_R/n\to\infty$ 的连续磁化若有固定正四点，即可将其传回硬端。在严格记录上取 $\lambda_{\rm h}=C_0n/b_a^2$，则所有 $\lambda\ge\lambda_{\rm h}$ 与硬端的双向绝对误差均为 $O(b_R)$。由 (3)，从 $c/\chi_R$ 到这段**有限实参数**中的任一点，已经累积了至少 $c' b_R/(m^+_{\lfloor\rho R\rfloor})^2$ 的净面积。

逐站采用不同四次强度 $\lambda_i$，同一图上仍保持全部二点。令 $\nu_{\boldsymbol\lambda}$ 表示相应的二次参数对偶极小点。只要 $\eta=\sum_i\lambda_i^{-1}\le c_0$，(4) 对 $T_{\boldsymbol\lambda}=3-E_{\nu_{\boldsymbol\lambda}}(w\cdot X)^4$ 原样成立。这样可在其余站已高度冻结时单独计算一组待冻站的费用。以下说明统一参数证明中需改的两处。

在旧熵界的逆二元通道中对每站使用 $r_i=E U_i$、$q_i=(1-r_i)/(1+r_i)\le C/\lambda_i$。含指定 $x$ 的连通聚合物 $P_1$ 比较删点配分比时，权中出现 $\prod_{i\in P_1}q_i\le q_x(\sup q_i)^{|P_1|-1}$。旧稿同一有限度计数及删点归纳给各个比为 $1+O(q_x)$。故逆通道产生正的符号律，与原律逐构形的对数比为 $O(\sum_i q_i)$，其每个异点二阶矩为 $C_{ij}/(r_i r_j)$。配上独立模长后全部二点准确，原符号边能的期望差为 $O(\eta)$。按匹配分开各边的指数矩计算中，对任意固定 $|t|\le t_0$ 有 $\log E\exp[t(U_i U_j-1)]\le C_{t_0}(\lambda_i^{-1}+\lambda_j^{-1})$。一次项为 $r_i r_j-1$，余项由 $E[|U_i U_j-1|^2e^{t_0|U_i U_j-1|}]$ 和上述一站尾界支付。每点的度有界，积分全部边并使用同一熵变分，得 $D(\nu_{\boldsymbol\lambda}\Vert P)\le C\eta$。此处 $P$ 的各模长各用本站的 $\lambda_i$。[逆通道的删点递推及边匹配估计 (3)–(6)](../../critical-3d-ising-spde/work/covariance-freezing.md)

对观测，$\sum_iw_i^2\le1$ 给 $\|Z-Y\|_k\le C_k\sum_iw_i/\sqrt{\lambda_i}\le C_k\sqrt\eta$。正指数矩改按 $w_i\lambda_i^{-1/4}/B$ 使用 Jensen，其中 $B=\sum_iw_i\lambda_i^{-1/4}$。有 $B^2\le A\sum_iw_i/\sqrt{\lambda_i}\le A\sqrt\eta$。因此在 $t\le c b_a$ 时，$tB^4\le c\eta$，每个单站只须支付 $E\exp[tB^4\lambda_i|U_i-1|^4]\le C$。两侧熵估计随之给同一误差。

## 用真实铁磁键合并站内自旋时的四次系数

在 $\Lambda$ 的站 $i$ 放置有限枚 Ising 自旋，其站内耦合任意铁磁。取 $X_i=\sum_k p_{ik}\sigma_{ik}$，$p_{ik}\ge0$、$\sum_kp_{ik}=1$。站间相互作用为 $J_{ij}X_iX_j$，只在最近邻且 $0\le J_{ij}\le\beta_c$。将站内自旋逐步用铁磁键合并，并将全部原键恢复为 $\beta_c$，终端就是本盒原 Ising。由 CJN，沿这条真实铁磁比较，任一正磁源的未归一负四点均由硬端上盖。这里可以给允许保持宏观磁方差的站内律一个独立限制。[增键单调性](https://arxiv.org/abs/2207.12247) · [证明勘误](https://arxiv.org/abs/2611.09151)

令 $\rho_i$ 是断开各站之间的键后 $X_i$ 的律，$u_i=\int x^2d\rho_i>0$、$k_i=-\kappa_{4,\rho_i}(X_i)$。在尚未合并的有站间耦合的零场模型里，另记 $S=\sum_i a_i X_i$、$V=E S^2$、$F_i=E(X_iS)$、$\pi_i=F_i^2/\sum_jF_j^2$。有

$$
 \sum_i\pi_i/u_i
    \ \le\ \frac{F^{\mathsf T}JF+V}{\sum_iF_i^2}
    \ \le\ K,\qquad
 K=6\beta_c+\frac{\|a\|_2^2}{V},\qquad
 \sum_i\pi_i k_i\ \ge\ 2K^{-3}.                                    \tag{5}
$$

事实上，隔离站的标量磁化 $m_i(h)$ 由 GHS 满足 $0\le m_i'(h)\le u_i$ 于全实轴，负半轴由翻转给出。外加 $ta$ 后的全图与零场可单调耦合。对其站间标量坐标，给全体其余站后 $X_i$ 的条件均值为 $m_i(ta_i+\sum_jJ_{ij} X_j)$。因而各均值增量 $\Delta_i(t)$ 满足 $\Delta_i(t)\le u_i(ta_i+\sum_j J_{ij}\Delta_j(t))$。在有限图于零右求导得 $F_i/u_i\le a_i+(JF)_i$。乘 $F_i\ge0$ 求和，并用 $V=a\cdot F$、$F^{\mathsf T}JF\le6\beta_c\|F\|_2^2$ 和 Cauchy–Schwarz，即得 (5) 前两界。单钉下界应用于孤立的一束自旋，因 $\sum_k p_{ik}=1$，给 $k_i\ge2u_i^3$。Jensen 又给 $\sum_i\pi_i u_i^3\ge(\sum_i\pi_i/u_i)^{-3}$，即得末界。[GHS](https://doi.org/10.1063/1.1665211)

特别地，若这类中间物理图保有 $V\ge c v$，则在充分大的 $R$，令 $H_i=F_i/\sqrt V$，有

$$
 \sum_i k_i H_i^4
 \ \ge\ \frac{(\sum_i k_i H_i^2)^2}{\sum_i k_i}
 \ \gtrsim\ \frac1n\left(\frac{V}{\|a\|_2^2}\right)^2
 \ \gtrsim\ J_R=\chi_R^2/R^3 .                                       \tag{6}
$$

这里 $0\le k_i\le2u_i^2\le2$，第一项上界由二、四次矩的 Jensen 得到。式 (6) 对非齐次站内律同样成立。它标定了保住磁方差时站内裸四次在实际磁腿上的总量。式 (5) 还排除了在此类有界振幅、原站间键预算下，使所有磁腿所见的站内律一致弱四次而仍保有临界磁方差的方案。

对常数量级的目标，(1) 给出只读同盒二点与正钉磁化的充分条件，即同列可选 $\theta\ge c>0$、$\bar u\le C\sqrt{b_a}$。式 (3) 的普通全正盒是其中一选。采用 (4) 时，还须把软窗口的信号放大到常数量级并送至一处 $\lambda_R/n\to\infty$。采用 (6) 时，还须证明站内裸四次在有耦合的宏观磁源上实际保有固定份额。当前的净面积下界仍容许沿严格记录趋零。
