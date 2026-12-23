# 边际两点衰减下的加边界磁化

在三维最近邻、单位耦合、零场的临界无限体积自由态中记 $G(x)=\langle\sigma_0\sigma_x\rangle$，$g(k)=G(ke_1)$，$Q_r=[-r,r]^3\cap\mathbb Z^3$。本文假定 $p_*=\liminf_{k\to\infty}[-\log g(k)]/\log k=3/2$。用 $b(r)=\langle\sigma_0\rangle^+_{Q_r,\beta_c,0}$ 表示普通加边界盒的中心磁化，定义

$$
 u_r=\sum_{Q_r}G,\quad B_r=\sum_{Q_r}G^2,\quad
 H_r=\frac{u_r}{r^{3/2}},\quad J_r=H_r^2,\quad
 P_r=r^{-1/2}\sum_{k=0}^r(k+2)g(k),\qquad
 a_r=\sqrt{u_r/r^3},\quad h_r=a_r/u_r .
$$

有下列所有整数半径上的上界

$$
 b(r)\ \le\ C r^{-3/4}B_r^2(1+P_r)^{1/2}
        \ \le\ C' r^{-3/4} B_r^{9/4}.                              \tag{1}
$$

若另外有 $g(r)=r^{-3/2}\ell(r)$，其中 $\ell$ 正慢变，则对每个 $\epsilon>0$，

$$
             \frac{b(r)}{a_r}\le C_\epsilon B_r^2
                                     (1+J_r)^{-1/8+\epsilon}.        \tag{2}
$$

式 (1) 只用 $p_*=3/2$，可用于振荡幅度。式 (2) 在正则分支改善当前尺度的 $J_r$ 因子。以下还给出实际亚临界泡图及温差的上界 (6)，以及在无接触尺度上固定强度锐长度收缩必付的温差 (9)。归一化四点需要的是 $b(\lfloor\rho r\rfloor)/a_r$ 在一列实际尺度上有界。[已有端点幂次](../../critical-3d-ising-lorentzian/work/critical-field-alternative.md) · [单截止边界证书](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/wired-cutoff-certificate.md)

## 用同一温度的磁响应恢复冷却键

写 $\delta=\beta_c-\beta>0$，$v=\chi(\beta)$，$\mathcal B(\beta)=\sum_x G_\beta(x)^2$，$m_\beta(h)$ 为无限体积在无量纲均匀场 $h$ 的磁化。每个固定 $K<\infty$，在 $\beta\uparrow\beta_c$、$0\le h\le K\delta$ 有

$$
 m_{\beta_c}(h)\le C\left[\mathcal B(\beta)h^{1/3}
                         +D(\beta)\right],\qquad
 D(\beta)=\mathcal B(\beta)^{3/2}\sqrt\delta.                       \tag{3}
$$

从端点假设在 $p<3/2$ 取任意接近端点的全局上盖 $G(x)\le C_p(1+|x|_\infty)^{-p}$，旧稿的亚临界插值给 $\mathcal B(\beta)\le C_\zeta\delta^{-\zeta}$，其中可选固定 $0<\zeta<1/3$。Aizenman–Fernández 的式 (2.1) 因而包含 $0\le g'\le (K+6)\delta$ 的整条竖段，充分接近临界即可。其式 (2.4) 在该处给 $m_\beta(g')\le C\mathcal B(\beta)(g')^{1/3}$。这一步保留这个温度的真实泡图。写 $m=m_{\beta_c}(h)$，等磁化线上的 GHS 界给 $m\le m_\beta(h+6\delta m)$，也即该文引理 2.1。由于 $m\le1$，可将两式合并为 $m^3\le C\mathcal B(\beta)^3(h+6\delta m)$。按括号中较大的一项解出 (3)。以上 $\zeta<1/3$ 还保证 $D(\beta)\to0$。[旧稿式 (3)–(8)](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit/work/boundary-magnetization-bound.md) · [Aizenman–Fernández，§2.1–2.3](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf#page=8)

令 $n$ 为二幂，取能在 $Q_{n/2-1}$ 找到含零集合 $S$、$\varphi_\beta(S)<\theta=1/4$ 的温度。冷却 $Q_{n/2}$ 内的键，外部耦合保持 $\beta_c$。记 $F_r(h)=\langle\sigma_0\rangle^+_{Q_r,\beta_c,h}$。由 GHS 对非负边界场比较磁导数，

$$
 F_r(h)-b(r)\le \langle\sigma_0\rangle^{\rm f}_{Q_r,\beta_c,h}
                 \le m_{\beta_c}(h).
$$

旧稿的有限盒插值给出

$$
 b(n)\le\theta F_{n/2}(h)+m_{\beta_c}(h)
               \qquad\text{若 } h\ge 6\delta F_{n/2}(h).             \tag{4}
$$

在每一级单独选 $h=A\delta[b(n/2)+D(\beta)]$。充分接近临界时 $h\le 2A\delta$，可用 (3)。令 $b=b(n/2)$、$D=D(\beta)$，得到

$$
 m_{\beta_c}(h)\le C\{A^{1/3}D^{2/3}(b+D)^{1/3}+D\}.
$$

固定充分大的 $A$ 使 $A\ge 6[1+C(A^{1/3}+1)]$，其中取 (3) 的常数，$K=2A$ 仅影响临界邻域的起点。因 $D^{2/3}(b+D)^{1/3}\le b+D$，(4) 的前提成立。再用 Young 不等式，给定任意 $\varepsilon>0$ 有 $m_{\beta_c}(h)\le\varepsilon b+C_\varepsilon D$。故可固定 $q$ 满足 $1/4<q<1/2$，使

$$
                   b(n)\le q b(n/2)+C_q D(\beta).                   \tag{5}
$$

这一步在每次冷却前取零场，得到的误差只涉及同一见证温度。特别地，若各级亚临界见证温度 $\beta_{2^i}\to\beta_c$，任意充分大的固定起始指标 $i_0$ 给

$$
 b(2^j)\le q^{j-i_0}b(2^{i_0})
    + C_q\sum_{i=i_0+1}^j q^{j-i}
        \mathcal B(\beta_{2^i})^{3/2}\sqrt{\beta_c-\beta_{2^i}}.     \tag{6}
$$

这允许用真实热响应直接定温。以 $v$ 参数化时，$\delta(v)v=\frac16\int_1^\infty [y^2\Pr_{yv}(\mathrm{sep})]^{-1}\,dy$，其中 $\mathrm{sep}$ 是原亚临界相邻根的两条有源电流在并图中分离。[带场 Simon–Lieb，引理 2.10](https://arxiv.org/html/2510.23423v2#S2.SS1) · [原有限盒插值 TC4](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/thermal-compensation.md) · [真热时钟](../../critical-3d-ising-free-tangent/work/massive-kinetic-clock.md)

## 见证温度的尺度上盖

取 $L_{1/4}(\beta)$ 为以 $\varphi_\beta<1/4$、直径 $\le2k$ 定义的锐长度。若 $m=\lfloor n/16\rfloor\le L_{1/4}(\beta)$，Duminil-Copin–Panis 的反射界、MMS 和 $\sum_{Q_m}G_\beta\le v$ 给

$$
 1\le C g_\beta(\lfloor m/4\rfloor)
       \left[v+m\sum_{k=0}^m(k+2)g_\beta(k)\right]
 \le C'\left[(v/m^{3/2})^2+(v/m^{3/2})P_m\right].                \tag{7}
$$

取 $v=c_0 n^{3/2}/(1+P_n)$。端点给 $B_n=n^{o(1)}$，轴壳上的 Cauchy–Schwarz 给 $P_n\le C\sqrt{B_n}$，故 $v\to\infty$。在临界重做 (7)，用 $g(\lfloor m/4\rfloor)\le C u_n/n^3$ 和内部 $\chi_m\le u_n$，得 $1\le C[H_n^2+H_nP_n]$。因此可先令 $c_0$ 充分小保证 $v\le u_n$，又由 $P_m\le C P_n$ 使 (7) 矛盾。所得 $L_{1/4}(\beta(v))<m$ 提供所需见证。相同论证允许把 $m$ 改成任何固定小倍数的 $n$，只须相应改变 $c_0$。[Duminil-Copin–Panis，式 (1.19)、注 2.6](https://arxiv.org/html/2404.05700v2#S2.SS2)

对 $v\le u_n$，在 $Q_n$ 外用 $C u_n/n^3$ 支付一根磁腿，即有 $\mathcal B(\beta(v))\le B_n+C J_n\le C'B_n$。沿用原热时钟的积分上盖 $\delta(v)v\le C B_n$，其证明已覆盖 $v\le u_n$，包含从 $u_n$ 至无穷的积分尾。这样 (5) 的误差至多 $C n^{-3/4}B_n^2(1+P_n)^{1/2}$。在 $k\le n$ 有 $B_k\le B_n$、$P_k\le(n/k)^{1/2}P_n$。将这两项用于 (6)，每个内二幂级的相对费用至多 $(2q)^{j-i}$。因 $q<1/2$，求和得到 (1)。对于任意整数 $n$，用左邻二幂的边界单调性及相同的 $P_k$ 比较。[原尺度泡图积分，式 (4)–(5)](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md)

正则分支有 $u_s\asymp s^{3/2}\ell(s)$、$P_s\asymp H_s$，$H_s$ 正慢变。由临界的 (7) 有 $H_s\gtrsim1$。在 $\chi(\beta)=u_s$ 时，用 $\sum_{k>s}(k+2)g_\beta(k)\le C u_s/s$，这是 MMS 对 $\ell^1$ 球壳求和的结果。于是对 $m\ge s$，(7) 的第一个不等式右端至多

$$
 C\big[(s/m)^3J_s+(s/m)^2J_s\big].
$$

取 $m$ 为 $Cs(1+H_s)$ 的上整、$C$ 足够大，即有 $L_{1/4}(\beta)<m$。可对每个大 $n$ 选 $s$ 使 $s(1+H_s)\asymp c n$，常数选到见证位于 $Q_{n/2-1}$。例如取 $s(1+H_s)$ 首次达到一个固定小目标的整数，正则变化保证相邻值之比趋一。记 $\tau_s=(\beta_c-\beta(u_s))u_s$。此步的实际误差除以 $a_n$ 至多

$$
 C\,\mathcal B(\beta(u_s))^{3/2}\sqrt{\tau_s}\,
 \frac{(n/s)^{3/4}}{\sqrt{H_sH_n}}
 \ \le\ C_\epsilon B_n^2(1+J_n)^{-1/8+\epsilon}.                  \tag{8}
$$

后一步使用 $\tau_s\le C B_s$ 及 $\mathcal B(\beta(u_s))\le C B_s$。具体地，$n/s\asymp1+H_s$，Potter 界给任意小 $\eta>0$ 下 $H_s/H_n\le C_\eta(1+H_s)^\eta$，故 $H_s^{1/4}/H_n^{1/2}\le C_\epsilon(1+J_n)^{-1/8+\epsilon}$。为将 (8) 代入 (6)，先以 $\epsilon/2$ 应用 (8)。除去 $B_n^2$ 和 $n^{-3/4}$ 以后，其余幅度为正慢变函数，内二幂求和时可用 $(n/k)^\eta$ 作上盖，$q2^{3/4+\eta}<1$。即得 (2)。这一推导保留 $\ell$ 的振荡，未对全部尺度预设常数倍的 $r^{-3/2}$。

## 固定比例收缩必付的真实响应

沿一列无接触原协方差尺度 $R\to\infty$，取固定 $\rho>0$ 足够小，使 $u_{\lfloor4\rho R\rfloor}/u_R\le1/4$ 在尾部成立。令 $n=\lfloor\rho R\rfloor$。若在 $\beta=\beta_c-\delta$ 有见证 $0\in S\subset Q_{n/2-1}$、$\varphi_\beta(S)\le1/4$，则

$$
 t_R=\delta u_R\longrightarrow\infty.
 \qquad
 \inf_{\delta\text{ 有上述见证}} \delta u_R
       \le C_\rho B_R H_R(1+P_R)
       \le C'_\rho B_R(1+\sqrt{J_R B_R}).                          \tag{9}
$$

对下界，在 $S$ 外求和 Simon–Lieb，$v\le\chi_{n/2}(\beta)+\varphi_\beta(S)v\le u_{n/2}+v/4$。若 $\delta u_R$ 有界，原模型热窗刚性给 $\chi_R(\beta)=(1-o(1))u_R$，与此界冲突。对上界，在所需的较小固定比例上使用 (7) 的 $v=c_\rho R^{3/2}/(1+P_R)$ 及 $\delta(v)v\le C B_R$ 即可。式 (9) 同时显示历史平方和的可用上盖与真实降温的发散方向。[热窗刚性 (1)](../../critical-3d-ising-free-tangent/work/thermal-window-rigidity.md)

原模型还给 $b(n/2)\ge c a_R$。对 $Q_R\setminus Q_{4n}$ 的每个位移 $x$，以 $0,x$ 为中心的两个半径 $\lfloor n/2\rfloor$ 的盒不相邻。给定其外面后，两中心条件独立，条件均值的绝对值各至多 $b(\lfloor n/2\rfloor)$。在该环求和即得下盖。故 (4) 的粗 GHS 补偿要求 $h\ge c\delta a_R=c t_R h_R$。

下面的有限体积下界可判断独立优化温度和外场会遇到什么代价。写 $V_s(\beta)=\operatorname{Var}^{\rm f}_{Q_{Ms},\beta,0}\sum_{x\in Q_s}\sigma_x$，$M$ 为一个固定充分大的整数。对任一有限自由比较盒，其耦合在 $Q_{(M+1)s}$ 内至少为 $\beta$，且其均匀场为 $h\ge0$，中心响应满足

$$
 m^{\rm f}_{\rm box}(h)\ \ge\
 c\min\left(h\frac{V_s(\beta)}{s^3},\,\frac{\sqrt{V_s(\beta)}}{s^3}\right). \tag{10}
$$

确实只在较小自由图 $Q_{Ms}$ 的内窗 $Q_s$ 施场。内窗磁化和 $X$ 在零场对称，$\log E e^{hX}\ge\log(1+h^2V_s/2)$。由凸性及一阶导数单调性，其一阶导数在全部 $h\ge0$ 上至少为 $c\min(hV_s,\sqrt{V_s})$。对每个 $x\in Q_s$ 将较小图平移 $-x$，所得图都落在大盒，GKS 使大盒中心磁化上盖每个相应的单站均值。对 $x$ 平均即得 (10)。当 $\delta u_s\le T$、$T$ 为任意先固定的常数，热窗刚性证明中的有限盒估计和六面像比较给 $V_s(\beta)\ge c s^3u_s$ 于充分大的 $s$。常数 $c>0$ 与 $T$ 无关，起始半径可依赖 $T$。内窗指示可用支撑于其内的固定光滑平台取下界。[有限盒热斜率 (4) 及六面比较](../../critical-3d-ising-free-tangent/work/thermal-window-rigidity.md)

首先在 $\beta_c$ 用 (10)。滑动红外给 $u_R/u_s\le C(R/s)^2$，故 $h_s/h_R\le C(R/s)^{5/2}$、$a_s/a_R\ge c(R/s)^{1/2}$。若 $1\ll\lambda\le C u_R$，取 $s$ 为 $C_1R\lambda^{-2/5}$ 的上整，选 $C_1$ 使 $h_s\le\lambda h_R$。由 $u_R\le CR^2$ 有 $s\to\infty$，且 $s=o(R)$。这证明

$$
 \frac{m^{\rm f}_{Q_n,\beta_c,\lambda h_R}}{a_R}\ge c_\rho\lambda^{1/5},
 \qquad
 \frac{m^{\rm f}_{Q_n,\beta_c,\lambda h_R}}{a_R}
       \ge c_{\rho,\epsilon}\lambda^{1/3-\epsilon}
       \quad\text{在正则边际分支}.                                   \tag{11}
$$

第二式在 $h_s$ 与 $\lambda h_R$ 匹配的尺度使用 $a_s^3/h_s=J_s$。具体地，Potter 界分别给 $h_s/h_R\le C_\eta(R/s)^{9/4+\eta}$、$a_s/a_R\ge c_\eta(R/s)^{3/4-\eta}$；取 $s\asymp R\lambda^{-1/(9/4+\eta)}$。取整和比较盒的余量在上述 $\lambda$ 区间内一致。若 $h<c\delta a_R$ 而在 TC4 保留未补完的正部，取 $c$ 足够小，该项 $\chi_{\lfloor n/2\rfloor}[6\delta F_{\lfloor n/2\rfloor}(h)-h]_+$ 至少为 $c_\rho t_R a_R$。于是即使在所有 $h$ 之间优化，含临界体响应的旧单步右端在 $a_R$ 单位中仍至少支付 $c_\rho t_R^{1/5}$，正则分支为 $c_{\rho,\epsilon}t_R^{1/3-\epsilon}$。[滑动红外，定理 5.6](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6)

这些下盖也约束 (6) 本身。取 $h=\delta a_R$ 使用 (3) 和 (11)，写 $z_R=D(\beta)/a_R=\mathcal B(\beta)^{3/2}\sqrt{t_R/J_R}$。由 $m_{\beta_c}(\delta a_R)/a_R\le C(z_R^{2/3}+z_R)$，所有趋临界的见证温度上均有

$$
 \mathcal B(\beta)^{3/2}\sqrt{t_R/J_R}\ge c_\rho t_R^{1/5},
 \qquad
 \mathcal B(\beta)^{3/2}\sqrt{t_R/J_R}
        \ge c_{\rho,\epsilon}t_R^{1/3-\epsilon}
        \quad\text{在正则边际分支}.                                   \tag{12}
$$

因此 (6) 只计最后一级的真实温差和同温泡图也已付出发散因子。这一结论不涉及用 $B_R$ 替换 $\mathcal B(\beta)$ 时的误差。

进一步，假定 $\delta\to0$，保留冷却后 $Q_n$ 中的真实自由响应，盒内所有耦合至少为 $\beta_c-\delta$。对于任何固定 $c_1>0$，

$$
       h\ge c_1\delta a_R,\quad \delta u_R\to\infty
       \quad\Longrightarrow\quad
       m^{\rm f}_{Q_n,J,h}/a_R\longrightarrow\infty .                \tag{13}
$$

固定 $T>1$，取 $s$ 使 $u_s$ 首次达到 $T/\delta$。相邻半径的易感率比有统一上盖，故 $s\to\infty$、$T\le\delta u_s\le C T$。因 $u_s/u_R\asymp T/t_R\to0$，滑动红外给 $s/R\le C\sqrt{T/t_R}\to0$ 以及 $a_s/a_R\ge c(t_R/T)^{1/4}$。这种选择保证真实亚临界小盒在 (10) 仍有上述方差下盖。于是左侧响应除以 $a_R$ 至少为 $c\min(c_1T,(t_R/T)^{1/4})$。先令 $R\to\infty$，再令 $T$ 任意增大，得到 (13)。这里的发散来自冷却和补偿后同一张图上的可测响应。

## 接回原场

对原非负宽磁窗的 Binder 缺口 $d_R$，单截止证书在上述无接触列上给 $d_R\gtrsim_\rho[a_R/b(n)]^2$，按探针再缩小 $\rho$ 即可。因 $P_n\le C_\rho P_R$、$B_n\le B_R$，式 (1) 在这些实际尺度给出 $d_R\gtrsim_\rho \sqrt{J_R}/[B_R^4(1+P_R)]$。正则分支固定比例的 $u,J,B$ 一致可比，式 (2) 给 $d_R\gtrsim_{\rho,\epsilon}(1+J_R)^{1/4-\epsilon}/B_R^4$。两者都允许缺口趋零。式 (9)–(13) 所排除的是用粗 GHS 补偿和固定强度锐长度收缩支付有界比的实现。原零场加边界磁化的匹配上盖仍开放。用真正的能量与磁响应之比恢复冷却键，或改变空间冷却范围时，(13) 指出应当压低哪一个实际场费用。[精确能量与磁响应之比 TC9–TC13](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/thermal-compensation.md#3-the-response-quotient-that-the-coarse-ghs-bound-discards)
