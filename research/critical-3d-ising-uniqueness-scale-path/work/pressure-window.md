# 原生尺度的弱场稳定性与共同条件化窗口

这里的尺度 $r$ 总是原晶格上的观测半径。选入口固定的非负光滑截断 $\psi$，记
$$
 b_r=\left[\operatorname{Var}_0\sum_x\psi(x/r)\sigma_x\right]^{-1/2},
 \quad D(r)=r^3 b_r,\quad X_r(f)=b_r\sum_x f(x/r)\sigma_x .
$$
记 $P(h)$ 为原晶格齐次场相对于零场的单位格点压强，$m(h)=P'(h)$（$h>0$），$K_r=r^3P(b_r)$。所有结论在临界零场三维最近邻铁磁 Ising 模型的同一组原晶格测度上陈述。

## 全尺度判据

以下三项等价。

1. $\sup_{r\ge r_0}K_r<\infty$。
2. 对每个 $r_i\to\infty$ 和每个确定性有符号外场 $\|h_i\|_\infty=o(b_{r_i})$，沿任一原生零场收敛子列，归一化场的局部联合分布与所有固定探针的混合矩具有相同的极限。
3. 固定任一非负且非零的 $f\in C_c^\infty(\mathbb R^3)$。对每个 $r_i\to\infty$ 和齐次 $0\le h_i=o(b_{r_i})$，$X_{r_i}(f)$ 在场 $h_i$ 下紧。

用到的已有尺度界为
$$
 c(r/R)^{5/2}\le b_R/b_r\le C(r/R)^{3/2},\qquad
 c(R/r)^{1/2}\le D(R)/D(r)\le C(R/r)^{3/2}\quad(R\ge r\gg1).
 \tag{1}
$$
这是 $b_r^{-2}\asymp r^3\chi_r$、磁化率单调性以及滑动红外上界 $\chi_R/\chi_r\lesssim(R/r)^2$ 的直接推论。固定光滑截断给出 $b_r$ 连续，尺度界保证它趋于零；$D$ 连续且趋于无穷。由 GHS，$m$ 在正半轴上凹，又有临界连续性 $m(0+)=0$，故
$$
 \tfrac12 h m(h)\le P(h)=\int_0^h m(u)\,du\le h m(h).
 \tag{2}
$$

在第一项下令 $M=\sup K_r$。给定 $0<t\le1$，取 $R\ge r$ 满足 $b_R=t b_r$。由 (1)、(2)，
$$
 D(r)m(t b_r)\le 2M\,D(r)/D(R)
   =2M(r/R)^3/t\le C M t^{1/5}.                         \tag{3}
$$
单调耦合同时夹住零场与任意 $\|h\|_\infty\le t b_r$ 的自旋于齐次场 $\pm t b_r$ 之间。故耦合中，两归一化场作为有符号原子测度之差在固定紧区域上的全变差量的期望至多 $C_Q M t^{1/5}$。齐次与非齐次有界场的无限体积极限可用有限盒传递；有符号场的边界影响由零场控制。在实倾斜路径上，有符号场的截断两点函数逐点受临界零场两点函数支配。因此对固定实光滑紧支撑探针 $g$，中心化 $X_r(g)$ 具有一致次高斯界，由零场下 $X_r(|g|)$ 的有界方差控制。结合 (3) 与一致可积性即得第二项。零场原生场族的局部紧性给出第二项蕴含第三项。[Ding–Song–Sun 的外场比较](https://arxiv.org/abs/2107.09243)

现若 $\sup K_r=\infty$，取 $R_i\to\infty$ 使 $K_{R_i}\to\infty$，并置
$$
 H_i=b_{R_i},\qquad m_i=m(H_i),\qquad D(\ell_i)m_i=1.
$$
由 (2)，$K_{R_i}\le D(R_i)m_i\le2K_{R_i}$。由连续性可以在固定半径与 $R_i$ 之间取到 $\ell_i$，任意此种选择均趋于无穷，且 (1) 给出
$$
 cK_{R_i}^{2/3}\le R_i/\ell_i\le CK_{R_i}^{2}.            \tag{4}
$$
于是对**每个** $\ell_i\ll s_i\ll R_i$，
$$
 H_i/b_{s_i}\lesssim(s_i/R_i)^{3/2}\to0,\qquad
 D(s_i)m_i\gtrsim(s_i/\ell_i)^{1/2}\to\infty.             \tag{5}
$$
约定 $u_i\ll v_i$ 在本篇中表示 $u_i/v_i\to0$。齐次场 $H_i$ 下 $X_{s_i}(f)$ 的均值为 $D(s_i)m_i[s_i^{-3}\sum_x f(x/s_i)]$，其方差一致有界。因此它依概率趋于正无穷，否定第三项，且故障在零场收敛的进一步子列上持续存在。由 (2) 和 $b_{s_i}\ge H_i$，窗口中的压强还满足 $K_{s_i}\gtrsim (s_i/\ell_i)^{1/2}$。

## 一个远处条件同时选择整个观测窗口

在上述无界分支内定义
$$
 B_i=(H_i m_i)^{-1/3}
     =\ell_i (b_{\ell_i}/H_i)^{1/3}.
$$
(4)、(5) 中的比例界给出 $\ell_i\ll B_i\ll R_i$，后一个比值满足 $B_i/R_i\asymp K_{R_i}^{-1/3}$。任选
$$
 \ell_i\ll s_i^-\le s_i^+\ll B_i\ll a_i\ll R_i .
 \tag{6}
$$
可以同时要求 $s_i^+/s_i^-\to\infty$。令 $D_i$ 为半边长 $\lfloor a_i\rfloor$ 的中心格点立方体。存在半边长 $W_i\gg R_i$ 的同心外立方体，其与 $D_i$ 之差记为 $C_i$。在**原生零场**中只对远处壳层 $C_i$ 的总磁化施加一个精确格点条件 $E_i=\{\sum_{x\in C_i}\sigma_x=y_i\}$，其中 $y_i$ 为最接近 $|C_i|m_i$ 的允许奇偶值。对任一固定 $f\in C_c^\infty$ 有
$$
 \sup_{s_i^-\le s\le s_i^+}
 \left|\frac{1}{s^3m_i}\sum_x f(x/s)\sigma_x-\int_{\mathbb R^3}f\right|
 \ \xrightarrow[\mathbb P_0(\cdot\mid E_i)]{\ \mathbb P\ }\ 0.     \tag{7}
$$
同一族条件对有限组探针同时成立，并且
$$
 \sup_{s_i^-\le s\le s_i^+}
 \frac{-\log\mathbb P_0(E_i)}{|C_i|/s^3}\longrightarrow0.          \tag{8}
$$
特别地，对正探针 $f$，原生方差单位下的 $X_s(f)$ 在整个窗口上一致依条件概率趋于正无穷。每个 $s$ 使用自身的 $b_s$ 与物理体积单位 $s^3$，壳层及其条件在所有这些 $s$ 上完全相同。

**齐次场的窗口估计。** 写 $Z_s(g)=(s^3m_i)^{-1}\sum_x g(x/s)\sigma_x$，$T_s(g)=Z_s(g)-\mathbb E_{H_i}Z_s(g)$。由 (1) 与协方差支配，在 $s\ge\ell_i$ 上有 $\|T_s(g)\|_2\le C_g(\ell_i/s)^{1/2}$。对实对数尺度求导得 $\partial_{\log s}T_s(f)=T_s(-3f-x\cdot\nabla f)$。在每个 $[u,2u]$ 上积分该导数，并对从 $s_i^-$ 开始的二进制区间求和，得到
$$
 \left\|\sup_{s\ge s_i^-}|T_s(f)|\right\|_2\le C_f(\ell_i/s_i^-)^{1/2}.
$$
黎曼和 $s^{-3}\sum f(x/s)$ 在此尾区间上一致趋于 $\int f$。这先给出 (7) 在齐次场下的结论。

**删除内场。** 以 $H_i$ 为齐次背景，在有限集合 $D_i$ 上把场降到零。连接两场的倾斜的二阶导数至多 $H_i^2\operatorname{Var}_0(\sum_{D_i}\sigma)\lesssim(H_i/b_{a_i})^2$。相对熵的积分余项及 Pinsker 不等式给出两测度全变差距离 $O(H_i/b_{a_i})=o(1)$。对每个固定探针，(6) 保证窗口的整个上确界最终只需 $D_i$ 中的自旋。

**精确条件与体积代价。** 对每个固定的 $i$ 先令外半径 $W\to\infty$，内孔 $D_i$ 保持固定，记 $C=\Lambda_W\setminus D_i$。应用本单元已有的固定晶格非零场精确磁化等价系综估计（见 vanishing-field-equilibrium.md 中的定场步骤）。有限内孔只移去固定数目的倾斜位点，中心检验可以取 $D_i$ 上的每个柱事件。具体地，以 $\partial_h\log\mathbb E_0 e^{h\sum_C\sigma}=y$ 选择有限盒中心化场，$y$ 为目标允许奇偶值。正场压强的可微性与严格磁化响应使该场趋于 $H_i$。固定晶格的格点局部中心极限定理在分子、分母给出相同的奇偶晶格因子。有限内孔也可用固定的局部反倾斜权重 $e^{-h\sum_{D_i}\sigma}$ 实现，并对孔内的有限构型分别应用同一格点估计（此时总磁化目标只平移一个有界整数，奇偶性随该构型确定）。由此 $D_i$ 上的精确条件律在全变差中趋于外场 $H_i\mathbf1_{D_i^c}$ 的边际，同时
$$
 -|C|^{-1}\log\mathbb P_0(\textstyle\sum_C\sigma=y)
     \longrightarrow I_i=H_i m_i-P(H_i),\qquad 0\le I_i\le H_i m_i .
$$
逐个 $i$ 取 $W_i$ 足够大，使边际误差小于 $1/i$，使单位格点代价的误差至多 $1/[i(s_i^+)^3]$。将删场估计与齐次窗口估计传递到该边际即得 (7)；由 $(s_i^+)^3 I_i\le(s_i^+/B_i)^3$ 即得 (8)。这里没有使用趋零场上一致的格点局部中心极限定理，也没有断定临界三维模型实际落在哪一个压强分支。
