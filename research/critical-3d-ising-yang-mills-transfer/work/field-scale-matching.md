# 用真实临界等温线给每个零场块选场

取三维最近邻 Ising 无限自由态，记 $m_c(h)$ 为精确临界、全格无量纲均匀正场的磁化，$K(h)=m_c(h)^3/h$。取固定非负光滑紧支磁窗 $0\le f\le1$，在一枚立方上有正下界。写 $M_R=\sum_x f(x/R)\sigma_x$、$W_R=\sum_x f(x/R)$、$V_R=\operatorname{Var}_{c,0}M_R$、$d_R=-\kappa_{4,c}(M_R)/V_R^2$。沿用 $u_R=\sum_{Q_R}G_c$、$B_R=\sum_{Q_R}G_c^2$、$J_R=u_R^2/R^3$。

对每个充分大的整数 $R$，用同一原模型的割线磁化率选场，令 $m_c(h_R)/h_R=V_R/(2W_R)$。右端与 $u_R$ 可比、趋于无穷。左端在正实轴上连续非增，在原点趋于无穷、在无穷远趋于零，因此这样的场存在，且 $h_R\to0$。有
$$
 d_R\ \ge\ \frac{6}{h_R^2 V_R},\qquad
 d_R\ \ge\ c_f\,\frac{J_R}{\min\{B_R,K(h_R)\}}.                    \tag{1}
$$

事实上，记 $D_R=d_RV_R^2$。仅按 $hf(x/R)$ 施场，标量 Lee–Yang 正谱和 Jensen 给 $E_{hf_R}M_R\ge hV_R/(1+h^2D_R/(6V_R))$。GKS 将左侧上盖于全格施场的 $W_Rm_c(h)$。在 $h_R$ 处后者恰为 $h_RV_R/2$，所以有第一式。又 $1/(h_R^2V_R)=[V_R^2/(8W_R^3)]/K(h_R)$，方括号与 $J_R$ 可比。合并同一窗的原反泡图下界即有第二式。在同一个 $h_R$，GHS 还给 $\operatorname{Var}_{c,h_R} M_R\le W_Rm_c'(h_R)\le V_R/2$。所有比较先固定 $R$ 耗尽自由宿主。[有限源的实轴下界](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/mixed-source-response.md) · [有限图的反泡图下界](bubble-four-point-bound.md)

因此只要 $K(h_R)\le C J_R$ 在无界尺度列上成立，就有非高斯子列，即使 $J_R/B_R\to0$。旧的均匀场判据已经能在有前向增长的零场记录上，要求块单位均值场的截断磁化率逃离每个固定倍数的半径；(1) 将场改由割线磁化率和同一个块的方差确定，可用于全部半径。假如全高斯，逐半径有 $J_R=o(K(h_R))$。将 $B_{2R}-B_R\le C J_R$ 按二幂半径相加，因 $B_R\to\infty$，得到
$$
 B_{2^n}
   =o\!\left(\sum_{j\le n}K(h_{2^j})\right).                          \tag{2}
$$
特别地，若 $m_c(h)\le C h^{1/3}[\log(1/h)]^b$（$b\ge0$），则全高斯要求 $B_R=o((\log R)^{1+3b})$。这里 $m_c(h)\ge c h^{1/3}$、$u_R\lesssim R^2$ 给 $\log(1/h_R)\lesssim\log R$。当 $G_c(re_1)\asymp r^{-3/2}(\log r)^a$ 且 $3b=2a$ 时，$J_R\asymp(\log R)^{2a}$，所以每个充分大的 $R$ 均有 $d_R\ge c_f'>0$。已有无条件临界等温线估计给 $K(h)\gtrsim\log\log(1/h)$，尚缺 (1) 所需的上盖。具体地，标量量级 $J_R\asymp(\log R)^{2a}$、$B_R\asymp(\log R)^{2a+1}$、$K(h)\asymp(\log(1/h))^{2a+1}$（$a>0$）容许 (1) 右侧为 $1/\log R$，也满足 (2)。这个幂次检验只比较上述不等式。[以前的块单位均值场及长度结果](../../critical-3d-ising-lorentzian/work/centered-ghost-window.md) · [原临界等温线的逐场下盖](../../critical-3d-ising-lorentzian/work/ghost-crossover-scale.md)

## 先指定真实外场的全部取值

也可先给任一充分小的真实均匀场 $h>0$，再选零场半径。令 $S(h)=m_c(h)/h$，$a_R=V_R/(2W_R)$，取 $R(h)$ 为 $a_R\ge S(h)$ 首次成立的二幂半径。$a_R\asymp u_R$、$u_{2R}\le C u_R$ 给 $S(h)\le a_{R(h)}\le C S(h)$；各 $a_R$ 自身可以起伏。令 $R=R(h)$，式 (1) 的场可选 $h_R\le h$，因为割线磁化率随场非增并连续。于是
$$
 K(h_R)=a_R^3 h_R^2\le C\,S(h)^3 h^2=C K(h),\qquad
 d_{R(h)}\ \ge\ c_f\max\left\{\frac{J_R}{B_R},
                                  \frac{1}{R^3 h\,m_c(h)}\right\}.       \tag{2a}
$$
第二项用 $J_R\asymp S(h)^2/R^3$。因此在这个只由两份齐次磁化率配准的半径上，只要原磁场做的无量纲功 $R(h)^3 h\,m_c(h)$ 沿任一小场列有界，原四点就有正常数下盖。该式对每个 $h$ 成立，无需假设 $K$ 或两点振幅慢变。

这里已有一笔原模型必须支付的场幅度。取 $p_*=3/2$，用 $r_j=\lfloor\exp(D^j)\rfloor$，$D>1$ 固定，计 $r_{j+1}\le R$ 且 $B_{r_{j+1}}\ge e^\vartheta B_{r_j}$ 的个数 $k(R)$，其中 $0<\vartheta<\log D$。同一个宽窗已有 $d_R\le C R^{-3/2}+C J_R e^{-c k(R)}$。因 $J_R=R^{o(1)}$、$k(R)=O(\log\log R)$，第一项能被第二项吸收。由 (1)、$d_R\le2$ 和上述 $K(h_R)\le CK(h)$ 得到对**全部**充分小场的原临界下界
$$
     K(h)\ \ge\ c_f\max\{J_{R(h)},\,\exp[c' k(R(h))]\},
                \qquad R(h)= h^{-4/9+o(1)} .                          \tag{2b}
$$
末式将旧端点结果 $m_c(h)=h^{1/3+o(1)}$、$u_R=R^{3/2+o(1)}$ 代回 $a_R\asymp S(h)$。若 $B_{\lfloor r^D\rfloor}\ge e^{2\vartheta}B_r$ 在全部大 $r$ 成立，所数真环有 $k(R)\ge c_D\log\log R$，于是每个充分小 $h$ 均有 $m_c(h)^3/h\ge c[\log(1/h)]^\gamma$，某个 $\gamma>0$。这笔场振幅由已有的真实四点上盖和匹配场付出。要证明非高斯，需要在 (2a) 的同一尺度对磁功给上盖，或用其它路线。[当前半径以前的真泡环，式 (6a)–(6b)](thermal-peak-return.md#每个指定半径的温宽和它以前的好环) · [端点两轴的幂次](../../critical-3d-ising-lorentzian/work/critical-field-alternative.md)

## 反泡图在非零场中的剂量范围

另取真实亚临界温度 $\beta\uparrow\beta_c$，写 $\chi=\sum_xG_{\beta,0}(x)$、$B=\sum_xG_{\beta,0}(x)^2$、$z=h^2\chi^3$。对全部 $h>0$ 有
$$
 1-\frac{m_\beta(h)}{h\chi}
    \ \ge\ c\min\!\left\{\frac{z}{B},B^{-3/4}\right\}.                 \tag{3}
$$
同样的下盖适用于 $1-m'_\beta(h)/\chi$ 和 $1-2[p_\beta(h)-p_\beta(0)]/(h^2\chi)$。特别在 $0<z\le c B^{1/4}$ 的整个真实非零场窗，能保留零场四点给出的单个 $B$。Aizenman–Fernández 的正场微分下界在这段单独积分给 $z/B^3$。[原正场微分不等式 (5.33)](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf#page=43)

令 $L=\lceil L(\beta)\rceil$ 为锐长度取整，$A=\chi/L^{3/2}$，令 $Q$ 为边长 $10L+1$ 的立方体，$N=|Q|$、$S_Q=\sum_{x\in Q}\sigma_x$。阈值 $1/2$ 的见证集包含原点且位于 $Q_{2L}$。将 Simon–Lieb 不等式在 $Q_{2L}$ 之外求和，外部二点质量至多为 $\chi/2$，故内半盒上 $(G_{\beta,0}\mathbf1_Q)(x)\ge\chi/2$。在反泡图定理中取这个内区的站权和磁窗 $\mathbf1_Q$，得到 $D_Q=-\kappa_{4,\beta,0}(S_Q)\gtrsim N\chi^4/B$。这两个立方都嵌在原无限宿主内。[锐长度定义与见证集](https://arxiv.org/html/2404.05700v2#S1.SS1)

仅在 $Q$ 施场时记 $m_Q(h)=E_{h{\bf1}_Q}S_Q$、$V_Q=\operatorname{Var}_{\beta,0}S_Q$。其标量 Lee–Yang 零点为 $\pm i\alpha_j$，按重数取全部正零点，$\sum_j\alpha_j^{-4}=D_Q/12$。每项用 $\alpha_j^{-2}\le\sqrt{D_Q/12}$，得
$$
 V_Q-\frac{m_Q(h)}h
 =2h^2\sum_j\frac{\alpha_j^{-4}}{1+h^2\alpha_j^{-2}}
 \ \ge\ \frac{h^2D_Q}{6(1+h^2\sqrt{D_Q/12})}.                         \tag{4}
$$
GHS 给 $G^T_{\beta,s}(x,y)\le G^T_{\beta,s\mathbf1_Q}(x,y)\le G_{\beta,0}(x,y)$。零场与全格场的差非负，故在全格易感率损失中，仅保留 $Q$ 中的点对便有 $N[\chi-m_\beta'(s)]\ge V_Q-m_Q'(s)$。从 $0$ 到 $h$ 积分，并用 (4) 右侧随 $D_Q$ 递增，得到
$$
 1-\frac{m_\beta(h)}{h\chi}
 \ \ge\ c\,\frac{z/B}{1+C z/(A\sqrt B)}.                              \tag{5}
$$

在三维，$A\gtrsim B^{-1/4}$。确实，写 $q(k)=G_{\beta,0}(ke_1)$。MMS 及壳计数给 $\sum_k(k+1)^2q(k)\lesssim\chi$、$\sum_k(k+1)^2q(k)^2\lesssim B$。在 $K_0\asymp(\chi^2/B)^{1/3}$ 以下用 Cauchy–Schwarz，以上用第一项总和，得 $\sum_{k\le4L}(k+2)q(k)\lesssim\sqrt{K_0 B}+\chi/K_0\lesssim(\chi B)^{1/3}$。在 $n=\lfloor L(\beta)\rfloor$ 用 Duminil-Copin–Panis 的下界，同时 $q(n)\lesssim\chi/L^3$，得 $1\lesssim A^2+A^{4/3}B^{1/3}$。代回 (5) 即证 (3)。切线易感率的结论由 GHS 凹性直接推出，磁压的结论在 $[h/2,h]$ 积分。由于 (5) 的下盖只升至 $A/\sqrt B$ 的量级，它自身给不出半响应场的统一上盖，也尚不能将临界匹配场的 $K(h_R)$ 压至 $O(J_R)$。[Duminil-Copin–Panis 定理 1.3](https://arxiv.org/html/2404.05700v2#S1.Thmtheorem3)
