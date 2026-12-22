# 同一半径的热质量与临界四阶缺口

对充分大实数 $R$，选次临界逆温 $\beta_R$ 使原转移谱质量 $\tau_{\beta_R}=R^{-2}$。谱底连续降至零，任何这样的选择均可；轴向指数长度 $\xi(\beta_R)\asymp R$。写 $u_R=\chi_R(\beta_c)$，$B_R=\sum_{Q_R}G_c(x)^2$，以及
$$
 \delta=\beta_c-\beta_R,\qquad \theta_R=\delta u_R,\qquad
 J_R=u_R^2/R^3,\qquad \Xi_R=B_R/J_R .
$$
用同一参考窗 $\psi$ 定义 $d_R=3-\mathbb E_c X_{1/R}(\psi)^4$。采用原热质量及冷却估计，有模型和窗常数 $c,C>0$ 使
$$
 d_R\Xi_R\ge c\,\theta_R^{-2}\exp(-C\theta_R).                    \tag{1}
$$
若在固定倍率 $D$ 有 $u_{DR}\ge C_0u_R$，$C_0$ 为下文的模型常数，该半径上右边可加强为 $c_D\theta_R^{-2}$。这里没有高斯性或幂律前提。$d_R$ 是本单元固定窗的四阶缺口；参考热稿的缺口惯例是它的一半。[主仓热质量、窗冷却与谱积分，式 (W1)、(W2)、(W6)、(W9)、(S14)–(S16)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-3/work/native-critical-rate.md)

## 放大磁窗直至冷态不能保持其方差

令 $V_s=\mathbb E_c(\sum_x\psi(x/s)\sigma_x)^2$，$V_s(\beta)$ 为冷态对应量。在主仓 W2 中可先取任一支撑于单位立方内且有平台的固定测试，或对 $\psi$ 的支撑作一次固定换尺。磁化率和泡图的固定倍率比较使常数一致。该估计已对有限盒误差优化，给出
$$
 V_s\asymp s^3 u_s,\qquad B_s/s\le C B_R/R\ (s\ge R),\qquad
 1-\frac{V_s(\beta_R)}{V_s}
 \le C\left(\delta s^2\sqrt{d_s B_s/s}\right)^{1/3}.
$$
对 $s=DR,\ D\ge1$，用 $O(D^3)$ 个格平移的半径 $R$ 正窗覆盖半径 $DR$ 的测试，以四槽 Hölder 展开。未归一四阶缺口至多放大 $CD^{12}$ 倍，故
$$
 \sqrt{d_{DR}}\le C D^3\frac{u_R}{u_{DR}}\sqrt{d_R}.
$$
令 $A_R=\theta_R\sqrt{d_R\Xi_R}=\delta R^2\sqrt{d_R B_R/R}$。由此只要 $A_R D^5 u_R/u_{DR}\le\varepsilon$，冷态保持至少一半临界方差。冷态总磁化率 $v_R=\chi(\beta_R)\le C u_R$，来自轴向指数长度比较。正核行和给 $V_{DR}(\beta_R)\le C(DR)^3v_R$，于是保持一半要求 $u_{DR}\le C_1u_R$。若 $u_{DR}\ge2C_1u_R$ 就必须有 $A_R\ge\varepsilon D^{-5}u_{DR}/u_R$，给出固定倍率的加强版。[四槽界](scale-averaged-fourth-response.md#四源的尺度求和) · [指数长度与总磁化率，式 (1)](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md)

一般情况下，若 $A_R<\varepsilon$，则从 $1$ 到 $D_*=(\varepsilon/A_R)^{1/5}$ 的每个倍率均满足 $u_{DR}\le C_1u_R$。以 $B(t)=S_c(e^{-2t})\asymp u_{e^t}$ 记真实轴谱，$T=\log R$。将主仓 (S16) 的 $\int_0^{R^{-2}}du/[uS_c(u)]\le C\delta$ 乘以 $B(T)$，得到
$$
 2\int_0^\infty\frac{B(T)}{B(T+s)}\,ds\le C\theta_R .
$$
取积分的前 $\log D_*$ 一段，其中被积比有一致正下界。这给 $\log D_*\le C\theta_R$，故 $A_R\ge c\exp(-C\theta_R)$。当 $A_R\ge\varepsilon$ 此式直接成立；平方得到 (1)。相邻稿的有源电流结论给 $\delta\chi(\beta_R)\to\infty$，与 $v_R\le C u_R$ 合用还给 $\theta_R\to\infty$，所以 (1) 约束的是两个实际速率。[有源电流与热端点，式 (2)](../../critical-3d-ising-lorentzian/work/current-ergodic-intersection.md)

## 无需假设幂律的阈值

若 $d_R\theta_R^2\exp(C\theta_R)\to0$（这里 $C$ 取 (1) 内的常数），例如所有切线高斯且 $\theta_R=o(\log(1/d_R))$，则 $\Xi_R\to\infty$。由 MMS，立方壳中 $G_c(x)\le C u_R/R^3$，所以
$$
 0\le B_{2R}-B_R\le C J_R=o(B_R).
$$
单调性将二倍比趋一传到每个固定倍率，迭代得 $B_R=R^{o(1)}$。令 $q(k)=G_c(ke_1)$。Duminil-Copin–Panis 的临界折叠下界给 $q(R)R\sum_{k\le R}(1+k)q(k)\ge c$（整数半径）。MMS 对 $\ell^1$ 壳的下盖和 Cauchy–Schwarz 给 $\sum_{k\le R}(1+k)q(k)\le C\sqrt{RB_R}$，故 $q(R)\ge cR^{-3/2}/\sqrt{B_R}$。结合 $u_R\ge cR^3q(R)$ 与 $u_R\le C R^{3/2}\sqrt{B_R}$ 得
$$
 \frac{\log u_R}{\log R}\longrightarrow\frac32,\qquad
 \frac{\log q(n)}{\log n}\longrightarrow-\frac32 .
$$
这是全尺度对数指数；固定倍率的比值仍可能振荡。实际温差 $\theta_R$ 与缺口 $d_R$ 的相对速度是这里剩下的条件。[原格折叠下界，式 (2)](../../critical-3d-ising-lorentzian/work/marginal-shell-scale.md)
