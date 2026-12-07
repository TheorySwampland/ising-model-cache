# 次线性原体积门槛的 FK 簇空间谱

在三维最近邻临界无限自由 FK 态，记 $S=|C(0)|$、$p(n)=\mathbb P(S\ge n)$、$b_R=V(1/R)^{-1/2}$。取非零非负紧支光滑窗 $h$。只假设 $P_*(z)=\mathbb E[\log\cosh(zS)/S]$ 在 $0+$ 以 $1<p<2$ 正则变化；无需[完整体积的双边条件 (2)](volume-selected-field.md)、磁化率的正则变化或自由单臂上界。由[体积尾的端点约束](root-volume-growth.md)已有 $p\le4/3$。取任意 $n=n_R\to\infty$ 且 $n=o(R)$，令 $L=R^3P_*(1/n)$、$\nu_C=n^{-1}\sum_{x\in C}h(x/R)\delta_{x/R}$。略去零测度。则原簇空间分布满足
\[
 \frac1L\sum_C\delta_{\nu_C}
 \ \xrightarrow{\ \mathbb P,\ {\rm vague}\ }\
 \frac1{C_p}\int h(x)^p dx\int_0^\infty p r^{-p-1}\delta_{r\delta_x}\,dr ,
 \qquad C_p=\int_0^\infty y^{-p}\tanh y\,dy.                                   \tag{1}
\]
模糊拓扑的紧支测试把总质量限制在正的有界区间。各簇原颜色在门槛 $\nu_C(1)\le s^{1/(2-p)}$ 的和 $\sum_C\varepsilon_C\nu_C(g)/\sqrt L$ 趋于[小质量空间谱 (5)–(7)](small-cluster-spectrum.md)的布朗过程，给定几何后依概率收敛。其协方差为 $(s\wedge t)p\int h^p g k/[(2-p)C_p]$。它与原场的每条子列极限联合渐近独立。

为证明 (1)，记 $U(n)=nP_*(1/n)\asymp\mathbb E(1\wedge S/n)$，它以 $1-p<0$ 正则变化。给每个格点施加 $z f(x/R)$，此处 $f$ 为紧支 Lipschitz 源。按簇比较给定 FK 的颜色压强 $F$ 与单点和，可将[旧局部化误差 (1)](cluster-pressure-locality.md)改为
\[
 0\le\sum_x P_*(z f_x)-\mathbb E F
 \le C_f |z| R^3\,\mathbb E\!\left[(1\wedge |z| S)(1\wedge S/R)\right].         \tag{2}
\]
事实上簇内 Jensen 给正号。比较每点函数 $\log\cosh(z S f_x)$ 与以簇平均代 $f_x$ 的同一函数，线段上导数绝对值至多 $C_f |z|S(1\wedge|z|S)$。再把差界为簇内所有点对的平均 $|f_x-f_y|$，每个有贡献的点对至少一端在支撑中，且簇的图直径小于 $S$。求和时固定支撑内一端、另一端有 $S$ 个选择，得到 (2)。这一步保留了低体积对外场灵敏度的额外因子。

令 $z=\lambda/n$，$\lambda>0$ 固定。将 (2) 除以 $L$，其在 $S\le A n$ 的贡献为 $O_{f,\lambda}(An/R)$，在 $S>An$ 的贡献为 $O_{f,\lambda}(U(An)/U(n))$，因为 $p(An)\le C U(An)$。先取 $R\to\infty$ 再令 $A\to\infty$，误差为零。直接对阶梯状 $f([Rx]/R)$ 用单调夹逼与正则变化，$\sum P_*(\lambda f_x/n)/L\to\lambda^p\int |f|^p$。已有[有符号颜色压强的几何集中 (6)](quenched-window-tail.md)给 $F/L$ 的随机误差为 $O_{\mathbb P,f,\lambda}(1/(b_R n L))$。此项至多常倍 $\sqrt{\chi_R/R^3}/U(n)$，由 $\chi_R\le CR^2$、$1/U(n)=n^{p-1+o(1)}$、$p-1\le1/3$ 趋零。故获得旧空间谱式 (7) 所需的所有强源投影，不用 $K_R$。旧稿从该式到经验测度、带秩平方质量和布朗过程的证明逐项适用。

最后处理与任何紧支磁源的联合独立性。固定 $A$，全部 $S\le An$ 簇在原磁化方差中的贡献至多 $C_f An/\chi_R\to0$（原磁化率 $\chi_R\gtrsim R^{4/3}$）。在放大过程内，仅将 $S>An$ 簇换用独立新颜色；这样做过的过程在给定几何后与原来的所有 $S>An$ 颜色独立，且其条件律不变。在 $0\le s\le1$ 上，改动涉及 $\nu_C(1)\le1$，故 $\nu_C(g)^2\le\|g\|_\infty^2\nu_C(1)$。按门槛的符号和用鞅最大不等式，整段改动的均方上界是 $C_{h,g}R^3 p(An)/(nL)\le C_{h,g}U(An)/U(n)$。在两次极限中此比消失。于是原磁化仅保留 $S>An$、放大过程使用独立颜色所引入的误差都可去掉，证明所称联合独立。次线性门槛保证相关体积的整簇即使伸到最大可能直径，在宏观窗内仍可作局部处理；门槛达到 $R$ 或更大时，式 (2) 还需簇形状输入。
