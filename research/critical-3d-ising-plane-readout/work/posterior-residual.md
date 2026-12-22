# 有限精度报告后的平面热浴

在 $p_*=3/2$ 的[曲率见证宽](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261207-gap-audit/work/magnetic-plane-residual.md)上，将固定正体窗 $X$ 归一到方差一，令 $Y_0=\theta X$、$M=E[X\mid\Pi]$、$r=M-P_\Pi X$。原反射与线性投影给 $E[rY_0]=E r^2\ge\delta>0$，且 $\|r\|_2\le1$。读任意预定的有限维磁窗向量 $W$，其分量为原自旋的线性读数，满足 $\sup_R E|W|^2<\infty$。允许取负半空间体窗。令 $Z=W+\eta N$，$\eta>0$ 固定，$N$ 为独立标准高斯向量。写 $\nu_z$ 为观察到 $Z=z$ 后的平面自旋边际。

存在与原宽无关的 $K<\infty$。置 $q_z=\exp[-(|z|+K)^2/(2\eta^2)]$。对每个 $z$ 及 $1<p<3/2$，有
$$
 \operatorname{Var}_{\nu_z}r\ge q_z\delta^2/4,\qquad
 \frac{\mathcal D_{\nu_z}(r)}{\operatorname{Var}_{\nu_z}r}
 \le C_{p,X}\delta^{-2}q_z^{-2} R^{1-p}.
$$
其中 $\mathcal D_\nu(f)=\sum_{y\in\Pi} E_\nu\operatorname{Var}_\nu(f\mid \sigma_{\Pi\setminus\{y\}})$，对应各面站按单位速率更新的热浴。

**证明。** 取 $A=\{|W|\le K\}$。可使 $P(A)\ge1/2$ 且 $3^{1/4}P(A^c)^{1/4}\le\delta/2$。由原四阶 Wick 界 $EY_0^4\le3$ 和 Cauchy–Schwarz，$|E[rY_0;A^c]|\le 3^{1/4}P(A^c)^{1/4}$，从而 $E[r^2;A]\ge\delta^2/4$。整体翻号保持 $A$ 且使 $r$ 变号，故 $E[r;A]=0$。

令 $w=\exp[-|z-W|^2/(2\eta^2)]$。$\nu_z$ 相对原面律 $\mu$ 的密度为 $E[w\mid\Pi]/Ew$。在联合原律中 $w\ge q_z$ 于 $A$，且 $q_z/2\le Ew\le1$。于是对任意常数 $m$，
$$
 E_{\nu_z}(r-m)^2\ge q_z E[(r-m)^2;A]\ge q_z\delta^2/4.
$$
又 $d\nu_z/d\mu\le2/q_z$。每一站的热浴项是对其余面站的所有预测函数取最小均方误差，所以 $\mathcal D_{\nu_z}(r)\le(2/q_z)\mathcal D_\mu(r)$。[原面热浴估计 (10)](../../critical-3d-ising-yang-mills-transfer/work/magnetic-plane-prediction.md)给 $\mathcal D_\mu(r)\le C_{p,X}R^{1-p}$。

因此在任何有界读数区内，留下的残差方差都有正常数下界，且在该后验律的平衡热浴下，经过 $o(R^{p-1})$ 时间仍保有这一慢观测。结合[横向可见性](tangential-visibility.md)，同一仪器可以既解释部分残差，又留下正常数未解释方差。这一估计保留了部分读出超过原体窗高斯回归基准的可能。
