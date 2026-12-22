# 临界高斯子列的首个非高斯修正

设 $Y_R(f)=M_R(f)/\sqrt{V_R}$，$V_R=\mathbb E_c M_R(\psi)^2$，$K_R=-\kappa_{4,c}(M_R(\psi))>0$，$D_R=K_R/V_R^2$。用实际格点负四阶核构造正测度
\[
 \Theta_R=\frac{1}{K_R}\sum_{x_1,\ldots,x_4\in\mathbb Z^3}
 [-U_{4,c}(x_1,\ldots,x_4)]\,\delta_{(x_1/R,\ldots,x_4/R)},\qquad
 \Theta_R(\psi^{\otimes4})=1.
\]
给定固定紧窗 $A$ 和幅度 $B$，对所有实光滑 $f$ 满足 $\mathrm{supp}\, f\subset A$、$\|f\|_\infty\le B$，当 $D_R$ 充分小时，一致有
\[
 \log\mathbb E_c e^{iY_R(f)}=-\frac{v_R(f)}{2}
              -\frac{D_R}{24}\Theta_R(f^{\otimes4})+O_{A,B}(D_R^{3/2}),
 \qquad v_R(f)=\mathbb E_cY_R(f)^2 .                                        \tag{1}
\]
因而在每条 $D_R\to0$ 的真实尺度列上，可以取共同子列使实际协方差趋于 $v$、$\Theta_R$ 趋于某一非零正温和测度 $\Theta$，对每个固定实紧支光滑源有
\[
 \frac{\mathbb E_c e^{iY_R(f)}-e^{-v_R(f)/2}}{D_R}
       \longrightarrow -\frac{e^{-v(f)/2}}{24}\,\Theta(f^{\otimes4}).          \tag{2}
\]
相减使用每个格距自身的协方差；协方差到 $v$ 的收敛速度无需与 $D_R$ 比较。有限源族的联合特征函数包括在 $f=\sum_j t_jf_j$ 中，$t$ 可以取固定紧集。$f=\psi$ 时 (2) 精确给 $-e^{-1/2}/24$。

**测度的紧性。** 对 $L\ge1$，用 $O((1+L)^3)$ 个原归一化窗的整数平移覆盖 $[-LR,LR]^3$，由[原四槽 Hölder 及平移覆盖 (3)](window-holder.md) 给出 $\Theta_R(([-L,L]^3)^4)\le C(1+L)^{12}$。逐紧集模糊紧性、对 Schwartz 尾部的统一多项式控制及 $\Theta_R(\psi^{\otimes4})=1$ 给所称非零温和极限。共同格点平移逼近连续平移，故极限对共同平移不变，且保留标号置换、立方点群及原四槽半正定性。

**带符号源的统一余项。** 取固定非负紧支光滑 $h$，在 $A$ 上 $h\ge B$。对每个 $s\in[-1,1]$，$h+sf\ge0$。以同一临界 $V_R$ 归一，平移覆盖得 $0\le-\kappa_4(Y_R(h+sf))\le C_{A,B}D_R$。对这个正源使用[Lee–Yang 乘积及无限体积传递](stationary-fourth.md)。正逆零点平方 $b_i$ 满足 $\sum_i b_i^2=-\kappa_4/12$，而 $|\kappa_{2m}|/(2m)!=\sum_i b_i^m/m$ 对 $m\ge2$ 成立。故
\[
 \frac{|\kappa_{2m}(Y_R(h+sf))|}{(2m)!}\le (C_{A,B}\sqrt{D_R})^m
       \qquad(m\ge2).
\]
这里用了 $\sum b_i^m\le(\sum b_i^2)^{m/2}$，常数的底数与 $m$ 无关。把左边去掉绝对值后视为关于 $s$ 的 $2m$ 次多项式，其 $s^{2m}$ 系数是 $\kappa_{2m}(Y_R(f))/(2m)!$。区间 $[-1,1]$ 上绝对值至多 $b$ 的实 $n$ 次多项式，首项系数至多 $2^{n-1}b$，由 Chebyshev 极值性得出。故去掉正包络仅把上述底数增至 $4C_{A,B}$。一旦 $D_R$ 充分小，所有 $m\ge3$ 的绝对和至多 $C'_{A,B} D_R^{3/2}$。奇阶因零场对称性全为零。累积量幂级数在含特征参数 $1$ 的复圆盘收敛，其指数在零的邻域等于真实特征函数。每个固定 $R$ 时源仅涉及有限个自旋，特征函数整，故等式延至全圆盘且实对数从零连续延拓。这给出 (1)，指数展开给 (2)。

同一结论对全部固定混合矩也有直接形式。写 $C_R(f,g)=\mathbb E_cY_R(f)Y_R(g)$，$\mathrm{Wick}_{C_R}(S)$ 为标号集 $S$ 的高斯配对和（空集值一），$N$ 为偶数。对共同固定包络下的实 $f_i$，
\[
 \mathbb E_c\prod_{i=1}^N Y_R(f_i)=\mathrm{Wick}_{C_R}([N])
 - D_R\sum_{|I|=4}\Theta_R\!\left(\bigotimes_{i\in I} f_i\right)
                      \mathrm{Wick}_{C_R}([N]\setminus I)
 +O_{N,A,B}(D_R^{3/2}).                                                       \tag{3}
\]
对固定阶重复源累积量作极化，再用矩–累积量分划公式；恰有一个四元块而其余均配对给上式求和。含六元或更大块的项至少有 $D_R^{3/2}$，含两个四元块的项至少有 $D_R^2$。

此前[累加原四点亏额的磁场方程 (1)–(2)](https://github.com/TheorySwampland/ising-model-cache/blob/2eae9725b005946878258d98bf6e1e145c62e891/research/critical-3d-ising-lorentzian/work/linearized-magnetic-equation.md)在经典规范的四点质量不可和假设下，对多个二进尺度加权后得到满足二进齐次及磁场方程的极限；其后有相应的[分布分类](https://github.com/TheorySwampland/ising-model-cache/blob/2eae9725b005946878258d98bf6e1e145c62e891/research/critical-3d-ising-lorentzian/work/linearized-fourpoint-spectrum.md)。这里每个原实尺度各自按自己的 $K_R$ 归一，不要求级数发散；(1)–(3) 描述任何实际近高斯尺度列上的场响应。不同子列的 $\Theta$ 是否相同、是否齐次及是否满足同一附加偏微分方程，仍需原模型的尺度选择信息。
