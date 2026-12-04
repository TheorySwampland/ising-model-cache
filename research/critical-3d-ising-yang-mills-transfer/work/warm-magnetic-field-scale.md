# 在无序侧以真实匀场测量临界磁窗

三维最近邻 Ising 中令 $c=\beta_c$，$\beta<c$。$\chi_\beta=\sum_zG_{\beta,0}(0,z)$，$m_\beta(H)$ 为均匀外场 $H\ge0$ 下的体磁化。令 $\ell_\beta$ 为最小的整数半宽，使 $Q_{\ell_\beta}$ 中的零场两点和至少为 $0.9\chi_\beta$。写 $u_R=\sum_{Q_R}G_{c,0}$。以 $H_{1/2}(\beta)$ 表真割线 $m_\beta(H)/(H\chi_\beta)$ 首次降至 $1/2$ 的场。它等于匀体场从零到 $H$ 的平均截断磁易感率除以 $\chi_\beta$ 降到一半的位置。

取一个预先固定的充分大常数 $K$，置 $R=\lceil K\ell_\beta\rceil$。用一枚固定的非负光滑宽窗，在尺度 $R$ 的未改临界自由态测归一负四阶 $d_R$。在所有充分近临界的无序温度，有
$$
 H_{1/2}(\beta)^2 R^3u_R
 \ \ge\ c_1\max\left\{\frac{u_R}{\chi_\beta},
                       \frac{\chi_\beta}{u_R d_R}\right\}
 \ \ge\ c_1 d_R^{-1/2}.                                              \tag{1}
$$
于是沿一列 $\beta\uparrow c$，若 $H_{1/2}(\beta)\sqrt{\ell_\beta^3u_{\ell_\beta}}$ 有界，原精确临界场即有非高斯子列。这个条件不需要知道 $\chi_\beta/u_{\ell_\beta}$ 是否有正常数下界；它在假设的有界读数下会自行得到。$\ell_\beta$ 只需保住实际易感率的规定份额，允许两点振幅任意振荡。[旧均匀场半值与临界块的单侧估计 (6)](../../critical-3d-ising-lorentzian/work/ghost-crossover-scale.md#一个固定临界块的四点判据)

## 同一枚暖磁窗的两个上盖

选定 $0\le f\le1$，支撑于单位立方，在微小固定内缩以后的立方等于一。记 $F=\sum_x f(x/R)\sigma_x$，$W=\sum_x f(x/R)\asymp R^3$，$V_\beta=\operatorname{Var}_{\beta,0}F$，$U_\beta=-\kappa_{4,\beta,0}(F)$。窗形和 $K$ 可先固定，使所有平台往里再退 $\ell_\beta$ 后仍留至少 $0.85W$ 个格站。因此
$$
          \tfrac34 W\chi_\beta \le V_\beta\le W\chi_\beta .
$$
上盖由每站的全格行和给出。同一窗在临界满足 $V_c\le CWu_R$。固定倍下改变 $u_R$ 只花常数，由 MMS 的轴向比较和立方求和可得。

在这个有限支撑的 $F$ 上施真实场 $Hf$，混合 Lee–Yang 正谱对同一支撑的施场和读出给
$$
 E_{\beta,Hf}F\ge \frac{HV_\beta}{1+H^2 U_\beta/(6V_\beta)} .
$$
均匀场 $H$ 支配 $Hf$，故左边至多为 $Wm_\beta(H)$。在 $H_{1/2}$，$HV_\beta/[Wm_\beta(H)]\ge3/2$。同一温度、同一磁窗已有
$$
 \frac{c_2 W\chi_\beta}{H_{1/2}^2}
   \le U_\beta
   \le \min\{2V_\beta^2,\ U_c\}
   \le C W^2\min\{\chi_\beta^2,\ d_R u_R^2\}.                        \tag{2}
$$
第一个上盖只用 $E(F^4)\ge [E(F^2)]^2$ 和零场翻号对称。第二个上盖用未归一负四阶的增键单调性；在温度和规范都改变以前各做一次估计。两者相乘即消去未知的 $\chi_\beta/u_R$，给出 (1)。$\ell_\beta\to\infty$ 因为 $\chi_\beta\to\infty$ 而有限盒的两点质量有界。若检验值至多 $L$，在所选温列 (1) 直接给 $d_R\ge c/(1+L)^4$，可用原场的紧性与四阶一致可积性取子列。[有限源的实场正谱](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/mixed-source-response.md) · [Ursell 函数的增键单调性](https://arxiv.org/abs/2207.12247) · [定理证明的勘误](https://arxiv.org/abs/2611.09151) · [原场四阶判据](bubble-four-point-bound.md)

## 只读两个实场的磁两点

更一般地，给定 $0<\eta<1$。若在某个 $H>0$ 有 $m_\beta(H)/(H\chi_\beta)\le1-\eta$，可先将暖质量分位由 $0.9$ 提到 $1-\eta/4$，再取一枚依 $\eta$ 固定的平台和 $K_\eta$，使 $V_\beta/W\ge(1-\eta/2)\chi_\beta$。式 (2) 随即以 $c_\eta$ 取代 $c_2$。若原先只报告 $\chi_\beta(H)=\sum_x\operatorname{Cov}_{\beta,H}(\sigma_0,\sigma_x)\le(1-\eta)\chi_\beta$，GHS 凹性给 $m_\beta(2H)\le(2-\eta)H\chi_\beta$，再用刚才的割线即可。因此只需给一列无序温度、一列正场以及两次真实磁两点和，一次在零场另一次在该正场。

也可固定用轴向物理指数长度 $a=\lceil\xi_{\rm ax}(\beta)\rceil$ 作单位。对每个预定 $\delta>0$，$Q_{C_\delta a}$ 都包含至少 $(1-\delta)\chi_\beta$。确实 $q_\beta(n)\le q_\beta(\lfloor n/2\rfloor)e^{-n/(2\xi_{\rm ax})+O(1/\xi_{\rm ax})}$；对 $n\ge 4a$，单调求和给 $q_\beta(\lfloor n/2\rfloor)\le C\chi_\beta/a^3$。MMS 后按横壳求和，外尾至多 $C\chi_\beta e^{-c C_\delta}$。因此若原场全部子列高斯，**任意** $\beta\uparrow c$、$H\sqrt{a^3u_a}$ 有界，都必须有
$$
   \frac{m_\beta(H)}{H\chi_\beta}\longrightarrow1,\qquad
   \frac{\chi_\beta(H)}{\chi_\beta}\longrightarrow1.                 \tag{3}
$$
这里的 $H$ 为正。任一固定 $\eta$ 的失败都会由相应的固定形状磁窗给出临界正常数。反过来在 $a$ 单位检验时，$H_{1/2}\sqrt{a^3u_a}$ 沿一列有界就够；可直接取 $R=K'a$ 使式 (1) 也在这枚固定倍的窗上成立。[真无序质量的轴向指数率与整层磁两点](thermal-aperture-length.md)

这个启动只用齐次体磁响应。要闭合尚须在原模型证明，某个实际场 $H=O((\ell_\beta^3u_{\ell_\beta})^{-1/2})$ 已经使割线减半，或在相应分位尺度使截断易感率下降预定份额。原来的热半值比较用温度改变固定窗方差；这里两次测量保持相同的无序温度，两种热量可以独立估计。
