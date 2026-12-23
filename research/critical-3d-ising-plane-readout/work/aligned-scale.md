# 在同一原宽保留整面残差和镜像预测增益

取 $p_*=3/2$，固定入口规定的正乘积体窗，以自身标准差归一为 $X_R$。记 $d_R=-\kappa_4(X_R)$，$\delta_R=\|E[X_R\mid\sigma_\Pi]-P_{\rm lin}X_R\|_2^2$，$G_\eta(R)$ 为从带噪镜像窗预测 $X_R$ 的非线性增益。存在同一列整数原宽 $R\to\infty$、一档固定的 $\eta\in\{2,3\}$ 和 $\delta>0$，使
\[
 \delta_R\ge\delta,\qquad
 \frac{\log^+(1/G_\eta(R))}{\sqrt{\log R}}\longrightarrow0.          \tag{1}
\]
在这列保有正常数残差的尺度上，原有 $R^{-o(1)}$ 下界加强到 $\exp[-o(\sqrt{\log R})]$。单独选出的逆对数平方下界见[镜像回归](mirror-regression.md)。

## 在逆谱曲率低的区间估计磁化率

置 $y=\log R$，$t=e^{-2y}$。令 $F$ 为原格同尺度 Stieltjes 参照传播子，$p=1/F$，置
\[
 u(y)=e^{-3y/2}F(t),\quad A(y)=1+\int_0^y u(s)^2ds,\quad
 v(y)=u(y)^2/A(y),\quad e=tp'/p,\quad K=-t^2p''/p.
\]
写 $G(x)=E[\sigma_0\sigma_x]$、$q(r)=G(re_1)$、$\chi_r=\sum_{|x|_\infty\le r}G(x)$。在本分支 $F(t)\asymp\chi_{\lfloor R\rfloor}$，$0\le e\le1$，且
\[
 (\log u)'=2e-3/2,\qquad e'=2[K-e(1-e)],\qquad (\log A)'=v .
\]
固定 $0<k<3/16$，称 $K\ge k$ 的实宽为好宽。每个充分晚的 $[Y/2,Y]$ 中都有好宽。好宽的整数取整至多把阈值降为 $k/2$，因为 $K$ 对 $y$ 一致 Lipschitz。任意 $K\ge k/2$ 的无界整数列上 $\delta_R$ 均有相同正下界。具体地，原五频差额至少为 $K^3/64$，每个 Stieltjes 子极限的逆谱都非仿射，再用正体窗逐切向频率的严格方差及紧性即可。[逆谱曲率与选宽](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261207-gap-audit/work/magnetic-spectral-turn.md) · [面投影的方差公式 (3)–(4)](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261207-gap-audit/work/magnetic-plane-residual.md)

对每条 $K<k$ 的区间 $I$，连同其任意截段，有
\[
                       \int_I u^2\le C_k\sup_I u^2.                   \tag{2}
\]
取 $h>0$ 充分小，使 $|e-3/4|\le h$ 时 $e(1-e)\ge k+b$，$b>0$。在此带内 $e'\le-2b$，所以 $e$ 至多向下通过一次，在带内总时长至多 $h/b$。在 $e>3/4+h$ 的前段，$\log u$ 至少以 $2h$ 增长；$e<3/4-h$ 的后段，$\log u$ 至少以 $2h$ 下降。分别积分指数上盖，得到 (2)。

## 把区间估计传回原四阶

写 $B_R=\sum_{|x|_\infty\le R}G(x)^2$。MMS 的两点壳上盖及 $q(r)=G(re_1)\lesssim\chi_r/r^3$ 给 $B_{CR}\lesssim_C A(y)$。确实每个二幂壳至多贡献 $C u(\log r)^2$，而 $|(\log u)'|\le3/2$ 允许把这些项换成积分，并吸收固定倍径。原点态下界 $q(r)\gtrsim1/(rJ_r)$，其中 $J_r=\sum_{j\le r}(j+2)q(j)\lesssim\sqrt{r B_{Cr}}$，后式由壳计数和 Cauchy–Schwarz 得到。代入 $\chi_r\gtrsim r^3q(r)$ 及原窗反泡不等式，得到在每个充分大实宽上
\[
             v(y)\ge c/A(y)^2,\qquad d_{\lfloor R\rfloor}\ge c v(y).
                                                                        \tag{3}
\]
先考虑 $d_R\to0$ 的分支，此时 $v(y)\to0$。另由 $|(\log u)'|\le3/2$，对 $u^2$ 作单位区间积分可得 $v$ 一致有界，故 $\log v$ 一致 Lipschitz。[原临界点态与壳估计](../../critical-3d-ising-lorentzian/work/marginal-shell-scale.md) · [同窗反泡下界](../../critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)

任给 $\epsilon>0$，反设所有足够晚的好宽都满足 $v(y)<e^{-\epsilon\sqrt y}$。在 $[Y/2,Y]$ 仅保留含某个 $v>Y^{-2}$ 的坏区间截段。由 $\log v$ 的 Lipschitz 界，该点距 $[Y/2,Y]$ 内任一好宽至少 $c\epsilon\sqrt Y$。除至多两个碰到外端点的截段外，每段至少占这么长，故保留段数至多 $2+C\sqrt Y/\epsilon$。对每个保留段 $[s,t]$，(2) 给
\[
        A(t)-A(s)\le C_k A(t)\sup_{z\ge Y/2}v(z)=o(A(t)).
\]
每段的 $\log A$ 增量因而一致为 $o(1)$。剩余点的总增量至多 $Y^{-1}$。得到 $\log A(Y)-\log A(Y/2)=o(\sqrt Y)$；按二幂向前求和即有 $\log A(Y)=o(\sqrt Y)$。由 (3)，所有晚宽均有 $v(y)\ge\exp[-o(\sqrt y)]$，与好宽无界及反设矛盾。

依次令 $\epsilon\downarrow0$ 并取越来越晚的好宽，再取整。式 (3) 给同列 $d_R\ge\exp[-o(\sqrt{\log R})]$，且 $E[X_R\theta X_R]\ge\delta_R\ge\delta$。两档镜像三次读数给 $\max(G_2,G_3)\gtrsim (\delta d_R)^2$，抽取其中一档实现 (1)。

## 四阶已保留正份额的原宽

其余情形可取 $d_R\ge d_0>0$ 的整数列。场紧性与同列四矩收敛给出非高斯切线。在这一切线上，非接触协方差的正质量测度支撑无界，允许另有白噪声接触项。实际窗方差与 $R^3F(R^{-2})$ 一致可比，原格与参照的归一行和误差为 $o(1)$，故再取谱子列只改变协方差的共同正标量。在面投影公式的固定非零切向动量矩形上，若等时谱有限，至少两种质量给严格正的深度窗 Laplace 变换方差；若等时谱无穷，线性投影项趋零，剩余反射谱严格正。横窗在该矩形的傅里叶模可取有正下界。Fatou 引理遂给同列 $\liminf\delta_R>0$。两档镜像读数中至少一档沿进一步子列有正常数增益。这也给 (1)。[非高斯切线的无界质量谱及同宽面预测](https://github.com/TheorySwampland/research-atlas-cache/blob/cc5b24b909114ec1af9984cd6f51debfa0483a55/problem/0013-three-dimensional-ising-limit/attempt/20261207-gap-audit/work/magnetic-mass-tail.md) · [正深度窗的严格方差](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261207-gap-audit/work/magnetic-plane-residual.md)

要在端点得到非高斯子列，仍需把 (1) 的增益提高到正常数。
