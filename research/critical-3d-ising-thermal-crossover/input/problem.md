# 热磁化转折振幅：研究问题

## 对象与目标

取三维最近邻 Ising 的高温无限体积磁化 $m_\beta(h)$，$\beta<\beta_c$，$h>0$ 为 Gibbs 指数中的无量纲均匀场。定义

$$
f(h)=m_\beta(h)/h,\quad D_f(h)=f(h)-f(2h),\quad
Q(h)=D_f(2h)/D_f(h),\quad H_1=\inf\{h>0:Q(h)\le1\}.
$$

记 $t=\beta_c-\beta$、$r=\lceil\xi_{\exp}(\beta)\rceil$、$\chi=m'_\beta(0)$、$u_r=\sum_{x\in Q_r}G_c(0,x)$、$D=-m^{(3)}_\beta(0)$，沿用原稿

$$
z=\chi/u_r,\qquad g=D/(r^3\chi^2),\qquad A=gz^2,
\qquad h_0=\frac{\sqrt\chi}{r^{3/2}u_r}.
$$

在 $p_*\!=\!\liminf[-\log G_c(0,ne_1)/\log n]=3/2$ 分支，证明存在 $\beta_j\uparrow\beta_c$ 与固定 $C<\infty$ 使 $H_1(\beta_j)/h_0(\beta_j)\le C$，再经原稿的比较得到精确临界分离磁窗的正四阶缺口和非高斯场子列。

## 已有量级与本次目标

旧稿已有 $H_1=t^{3/2+o(1)}$、$h_0=t^{3/2+o(1)}$，并证明

$$
\liminf_{\beta\uparrow\beta_c}H_1/h_0<\infty
\quad\Longleftrightarrow\quad
\limsup_{\beta\uparrow\beta_c}A>0.
$$

待证的是有界振幅比。研究对象包含同一高温模型的整段真实状态方程；$Q$ 不要求单调，“首次”按上式下确界定义。

## 与原临界问题的接口

高温正场用于获得原模型信息，最终缺口回到 $\beta=\beta_c,h=0$，并完成磁窗尺度与共同方差归一的比较。严格 $p_*<3/2$ 的已有非高斯判据作为另一个分支接入。固定纯幂、全尺度唯一性及完整共形仍是 #13 的其他组成部分。
