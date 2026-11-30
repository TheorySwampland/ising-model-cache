# 从弱观测到任意固定强度的幂率

2026-11-30，作者推导。在三维严格记录上，弱布朗观测的 Binder 幂率可传到每个固定强度的全阵列总变差。所得指数有一个裂缝扇形的显式调和测度公式。对独立于自旋的白高斯普通外场，在预先指定的强度、任意有界确定偏向下，真正后验磁化和全格点协方差也具有正幂收敛率。任意固定更高阶的完整混合热累积张量同样有依概率的幂率。

## 一个强度步的调和测度

沿用[原校准逐点信道](strong-observation.md)。$X$ 是校准后的一份原自旋，$K=E(XX^{\mathsf T})$、$\|K\|_{\rm op}=1$、$\operatorname{tr}K^2\le B$，$d=3-EY^4$。以 $\gamma$ 为标准白噪声底测度，$L_t,G_t$ 分别表示 $\sqrt t X+g$ 与 $N(0,I+tK)$ 的密度，$f_t=L_t-G_t$。本稿使用[弱观测的物理张量估计](observation-rate.md)中的固定 $t_0>0$ 及

$$
 \|f_{t_0}\|_{L^2(\gamma)}\le C_0d^\theta,\qquad
              \theta=\frac{a-2}{2(a-1)},\quad 2<a<3/p',
$$

其中 $p'<3/2$ 是选定记录的二点包络指数。

任意 $S>0$，可具体取 $\delta_S=[256(1+S^2)]^{-1}$，使

$$
 \|f_S\|_{1+\delta_S}\le M_B,\qquad M_B\ge2,                           \tag{1}
$$

且 $M_B$ 对 $S$ 一致。事实上在[植入律的似然估计 (1)](strong-observation.md)中，$\sup_{s\le S}\|E(X\mid O_s)\|^2/S$ 在 $u\ge 2B$ 的尾至多 $e^{-u/32}$；因此只要 $(\delta_S+2\delta_S^2)S^2\le1/64$，似然矩有仅依赖 $B$ 的界。高斯输入亦成立。令 $\mathsf P_z$ 表示标准 OU 半群，实 $s>0$ 时 $\mathsf P_s f_S=f_{Se^{-2s}}$。对于 $1<l\le 1+\delta_S$，它在 $L^l(\gamma)$ 上有维数一致的全纯压缩扇形，半角可用 $\alpha_l=2\arctan\sqrt{l-1}$。只需在任一略小扇形内使用，再取半角上限。[半群形式界与实强度恒等式](strong-observation.md)

设 $0<t_-<t<S$，且 $\|f_{t_-}\|_l\le e_-\le M_B$，记

$$
 x=\tfrac12\log(S/t),\qquad b=\tfrac12\log(S/t_-),\qquad
 \kappa_l=\frac{\pi}{2\alpha_l},\qquad
 \omega=\frac2\pi\arcsin\!\left[\left(\frac{x}{b}\right)^{\kappa_l}\right].
$$

那么

$$
               \|f_t\|_l\le M_B(e_-/M_B)^\omega .                       \tag{2}
$$

取任一 $\|g\|_{l'}\le1$ 的对偶测量，$F(z)=\int g\,\mathsf P_zf_S\,d\gamma$ 在完整扇形有界于 $M_B$，在实射线 $[b,\infty)$ 则由弱强度及实 OU 压缩上盖于 $e_-$。从扇形中删去该射线。映射 $z\mapsto(z/b)^{\kappa_l}$ 将裂缝域送至从 $1$ 向右割开的右半平面，再取复 $\arcsin$ 得竖直条带 $0<\Re w<\pi/2$。其右边界正是裂缝两侧，左边界来自原扇形两边。实点 $x$ 对右边界的调和测度恰为 $\omega$。对有界全纯函数用三线定理，再取对偶上确界得 (2)。相同证明也允许 $e_-=0$；此时由唯一性知目标差为零。

## 显式指数

令 $t_j=2^jt_0,\ S_j=2t_j,\ l_j=1+\delta_{S_j}$。每次从 $t_{j-1}$ 传至 $t_j$，(2) 的 $x/b=1/2$。$l_j$ 递减，前一步的 $L^{l_{j-1}}$ 界同时控制所需 $L^{l_j}$。对任意 $t>0$ 取 $J=\max(0,\lceil\log_2(t/t_0)\rceil)$，在 $J=0$ 时用 $l_0=1+\delta_{2t_0}$。有

$$
 \begin{split}
 \beta(t)&=\theta\prod_{j=1}^{J}
      \frac2\pi\arcsin\!\left(2^{-\pi/(2\alpha_{l_j})}\right)>0,\\
 \|f_t\|_{l_J}&\le C_{B,C_0}\,d^{\beta(t)},\qquad
 \beta(t)\ge\theta e^{-C_{t_0}(1+t)} .                                \tag{3}
 \end{split}
$$

最后从 $t_J$ 到任意 $t\le t_J$ 用实 OU 压缩。对于粗下界，$\alpha_{l_j}\ge c/(1+t_j)$、$\arcsin u\ge u$，各因子至少为 $e^{-C(1+t_j)}$，而 $\sum_{j\le J}(1+t_j)\le C_{t_0}(1+t)$。逐次翻倍避免让单一步骤的有限扇角跨越全部强弱尺度。完整路径总变差至多 $\frac12 C d^{\beta(t)}$，因为给定终点的布朗桥共用。例如当 $t$ 增长而 $\beta(t)\log(1/d)\to\infty$ 时，总变差仍趋零。式 (2) 允许按实际 $t,t_0$ 另行优化中间强度。

## 在指定白外场中恢复均值与协方差

固定 $t>0$，在 (3) 中取稍强的 $2t$，记 $\beta=\beta(2t)$、$l=l_{J(2t)}$。对每个固定整数 $k\ge0$，

$$
       \|D^k f_t\|_{L^l(\gamma;\,{\rm HS})}\le C_{k,t,B}d^\beta .       \tag{4}
$$

具体以 $\rho=2^{-1/2}$ 的 Mehler 核从 $f_{2t}$ 得 $f_t$。其 $k$ 次导数与任一单位 Hilbert–Schmidt 张量的配对，是在积分内乘以该张量和标准高斯 $k$ 次 Hermite 张量的收缩，再乘 $(\rho/\sqrt{1-\rho^2})^k$。此标量混沌的 $L^{l'}$ 范数至多 $\sqrt{k!}\max(1,l'-1)^{k/2}$，由 Wiener 等距与高斯超收缩得到，常数独立于维数和测试张量。对每个输入点在 Hölder 后取张量上确界，再积分白噪声即得 (4)。这个证明控制的是所有坐标的 Hilbert–Schmidt 范数。

设 $r=f_t/G_t$。对任意有限 $b>0$，$E_\gamma G_t^{-b}$ 一致有界。确实第 $i$ 个特征值 $\lambda_i$ 的因子为 $(1+t\lambda_i)^{b/2}/\sqrt{1+bt\lambda_i/(1+t\lambda_i)}$，其对数在原点没有一次项，总和至多 $C_{b,t}B$。此外 $\nabla\log G_t=t C_t y$、$\nabla^2\log G_t=t C_t$，其中 $C_t=K(I+tK)^{-1}$，向量在 $\gamma$ 下有一致的任意固定阶矩，矩阵有一致的平方迹。高阶对数导数为零。在 $r=f_t/G_t$ 上用乘积法则及 Hölder，可得对每个 $1\le q<l$，

$$
         \|D^k r\|_{L^q(\gamma;\,{\rm HS})}\le C_{k,t,B,q}d^\beta .    \tag{5}
$$

写 $m(z)=E_z X$、$H(z)=\operatorname{Cov}_zX$，其中下标是施加普通实场 $z\cdot X$ 的原单层自旋。对所有 $\|v\|\le L$，以 $g$ 为独立标准高斯，得到

$$
 \begin{split}
 &\|m(v+\sqrt t\,g)-C_t(v+\sqrt t\,g)\|_{L^q(g;\ell^2)}
  +\|H(v+\sqrt t\,g)-C_t\|_{L^q(g;{\rm HS})}\\
 &\hspace{22mm}\le C_{t,L,B,q}d^\beta,\qquad 1\le q<l.               \tag{6}
 \end{split}
$$

为证明这一完整矩阵界，记 $w_i=D^i\log(L_t/G_t)$，下标 $i$ 在这里是导数次数。$w_1=\sqrt t\,[m(\sqrt t\,y)-\sqrt t C_t y]$，$w_2=t[H(\sqrt t\,y)-C_t]$。由 DSS 逐点有 $\|w_2\|_{\rm HS}\le 2t\sqrt B$。$\|w_1\|$ 在白噪声下有一致的所有有限阶矩；事实上 $m(\sqrt t\,y)$ 为奇函数，其 Jacobian 为 $\sqrt t H$，用向量 Gaussian Poincaré 得二阶矩至多 $t B$，其范数又是 $\sqrt t$-Lipschitz，故有高斯尾。用以下精确乘积关系，不需要对真实似然取负矩，

$$
     w_1=Dr-rw_1,\qquad w_2=D^2r-rw_2-Dr\otimes w_1 .
$$

在 (5) 选稍大的 $q'<l$，Hölder 与刚给的先验矩给 (6) 在 $v=0$ 的结论。对有界 $v$，将白高斯平移 $v/\sqrt t$，Cameron–Martin 似然有任意固定阶的一致矩。再选稍大的 $q'$ 即可。特别地，两项中任一偏差大于 $\epsilon>0$ 的白外场概率至多

$$
                 C_{t,L,B,q}\epsilon^{-q}\,d^{q\beta(2t)} .            \tag{7}
$$

因此在同一组严格记录及预定强度上，固定概率的白外场偏差给出原 Binder 缺口的正下界。其常数依赖实际阈值、源的二点包络及 $t$。

对固定 $k\ge3$ 还有整个混合累积张量的概率形式。给定 $\|v\|\le L$ 和 $0<\epsilon\le1$，

$$
 P_g\!\left(\|\kappa^{(k)}_{v+\sqrt t\,g}(X)\|_{\rm HS}>\epsilon\right)
           \le C_{k,t,L,B,q}\epsilon^{-q}d^{q\beta(2t)}
                       \qquad(1\le q<l).                                \tag{8}
$$

高斯对照的这些对数导数全为零。对 $r$ 及其前 $k$ 次所有导数用 (5)，也可先作上述白高斯平移。在 $|r|\le1/2$ 且各次导数的 Hilbert–Schmidt 范数至多 $c_{k,t}\epsilon$ 的事件，$\log(1+r)$ 的链式法则是有限个对称张量乘积之和，各项的 Hilbert–Schmidt 范数由其因子范数乘积控制。因此第 $k$ 次导数至多 $t^{k/2}\epsilon$；其余事件用 Markov 不等式，即得 (8)。这项结论未对极少外场中的高阶张量另作一致矩假设。
