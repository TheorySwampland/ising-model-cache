# 用磁端的二阶矩半径截取完整四点响应

沿用高温无限自由态，$H=-u_{4,\beta}\ge0$、$D=\sum_{x,y,z}H(0,x,y,z)$。以 $G_\beta(0,x)/\chi$ 抽取位移 $X$，记 $R=1+|X|_\infty$、$s=\lceil(ER^2)^{1/2}\rceil$。在任意趋近临界的列上 $s\to\infty$，因为有限盒的质量分数最多为 $|Q_k|/\chi$。记
$$
 A_s=\frac{D}{s^3 u_s^2},\qquad h_s=\frac{\sqrt\chi}{s^{3/2}u_s}.
$$
若 $\limsup A_s>0$，可从精确临界场取出四个固定互离磁窗见证非高斯子列。在该正振幅子列上 $H_1\le C h_s$。这里允许 $s/r\to0$；若出现这种长度分离，入口指定的比值 $H_1/h_0$ 反而必趋于无穷。下述直径尾界给出这两种场强判据的适用范围。

## 最近端对保留的位移分布

令 $R_1,R_2$ 独立且与 $R$ 同律。对任何 $L\ge0$ 有
$$
 \sum_{\mathrm{diam}>L} H(0,x,y,z)
 \le C\chi^2 E\big[\min(R_1,R_2)^3\,
                         \mathbf1_{\max(R_1,R_2)>L/3}\big].                  \tag{1}
$$
对全和去掉指标也成立。逐四端选一个距离最近的有标号端对并把第一端平移至零；原来的锚定求和对重标号及重锚不变，至多六种选择。将近对写为 $0,w$，余两端写为 $u,w+v$。换源给 $H\le2G_\beta(0,u)G_\beta(0,v)$。近对的定义给 $|w|\le\min(|u|,|v|)$，所以在保持 $u,v$ 时 $w$ 至多有 $C(1+\min(|u|,|v|))^3$ 种。四端由长度 $|u|,|w|,|v|$ 的三条边连通，直径条件使至少一条配对位移长于 $L/3$。去掉其余条件后，两条位移可各自独立求和。这也处理了重合标号。用最长配对支付直径会得到单根位移的三阶截尾矩。[原单腿直径尾界 (8)](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-free-tangent/work/massive-sharp-window.md) · [四点换源上界](https://arxiv.org/abs/1912.07973)

例如 $D\le C\chi^2(ER^{3/2})^2$，这项无截尾总量估计已见 Fernández–Fröhlich–Sokal (14.50)；(1) 保留的是直径与两条实际磁腿的联合约束。在 $R_1>L/3$ 上用 $\min(R_1,R_2)^3\le R_1 R_2^2$，独立性及二阶矩给
$$
 \sum_{\mathrm{diam}>Ks} H(0,x,y,z)\le C\chi^2s^3/K,\quad K\ge1.           \tag{2}
$$
若指定一对距离 $<\epsilon s$，仍用拆开该对的配对上盖，费用至多 $C\chi^2(1+\epsilon s)^3$。因此 (2) 的尺度可以同时控制远尾及融合。[经典总量界 §14.1.6](https://webspace.science.uu.nl/~ferna107/papers/root.pdf#page=324)

一个定量后果是，若磁化率在半径 $T$ 外的比例为 $\alpha$，则
$$
 g\le C\big[((1+T)/r)^3+\alpha^2(1+\log(1/\alpha))^3\big].              \tag{3}
$$
确实 $E\min(R_1,R_2)^3$ 的层蛋糕积分含尾概率的平方。在 $v>1+T$ 用 $P(R>v)\le\min(\alpha,Ce^{-cv/r})$，在 $Cr(1+\log(1/\alpha))$ 分割积分即得 (3)。该指数尾来自原二点的加权可和性。尤其 $g\le C(s/r)^3$，$s/r\to0$ 时 $A=g z^2\to0$，由[原首次下降下界 (6)](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/response-crossover.md) 得 $H_1/h_0\to\infty$。这些结论不要求临界二点正则变化。

## 在二阶矩半径上返回临界

Markov 给 $P(|X|\le 2s)\ge3/4$，故 $\chi\lesssim u_{2s}\lesssim u_s$，后一步为 MMS 的固定倍数比较。因而 $A_s\le C$。若 $A_s\ge a>0$，则 (2) 和近对费用允许先取只依赖 $a$ 的 $K$ 大、$\epsilon$ 小，使固定区域 $\epsilon s\le\min d_{ij}\le\max d_{ij}\le Ks$ 至少保有 $a s^3u_s^2/2$ 的逐根四点和。把根平移到边长 $s$ 的盒，对该区域作固定有限个小盒的覆盖并取子列，得到四个互离的固定光滑上包络。零场四点的温度单调性将其下界送到 $\beta_c$，公共临界方差的平方为 $\asymp s^6u_s^2$。混合四矩沿实际方差归一的场子列传递，给出所述见证。[原临界传递与共同归一](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/thermal-four-point.md)

在同一高温态，令 $B=Q_{\lceil 2Ks\rceil}$，$S_B=\sum_{x\in B}\sigma_x$。上述平移也给 $U_B=-\kappa_4(S_B)\gtrsim_a s^6u_s^2$；$V_B=ES_B^2\le |B|\chi$。原稿的局域 Lee–Yang 与 GHS 比较给
$$
 \chi-f(h)\ge \frac{h^2 U_B}{6|B|(1+h^2 V_B/2)} .
$$
于是 $1-f(h_s)/\chi\ge c_a$。在较小的 $\delta h_s$，全空间 Lee–Yang 上界给 $1-f(\delta h_s)/\chi\le \delta^2 A_s/6$。固定二幂小数 $\delta$ 使其低于 $c_a/2$，两场之间有一次差分 $D_f\ge c'_a\chi$。在首次下降前这样的差分每步都耗费至少 $c'_a\chi$，总预算只有 $\chi$，遂有 $H_1\le C_a h_s$。这给出一个直接从总热四点或从 $f(h_s)$ 的固定比例损失返回临界的方法。尚需在某列温度上实证这样的固定损失；要得到入口的 $H_1/h_0$ 目标还需匹配两个场强。

## 同一半径的自由盒零点

在边长 $O(s)$ 的真正自由盒也可检验 $A_s$。具体而言，沿给定温度列 $A_s$ 有一致正下界，等价于存在固定 $K,C$ 使 $\alpha_1(Q_{\lceil Ks\rceil})\le C h_s$，其中 $\alpha_1$ 是全盒均匀场下首个正虚零点的纵坐标。必要的近远截取常数依赖振幅下界。

由上一节先固定内窗 $B$，使 $U_B^\infty\gtrsim_a s^6 u_s^2$、$|B|\asymp_a s^3$。随后选比该内窗大得多的固定倍数 $K$，作自由外盒 $\Lambda=Q_{\lceil Ks\rceil}$。六面镜像的每项二点费用对一个内窗根求和至多 $\chi P(|X|\ge Ks/2)\le C\chi/K^2$。故 $V_B^\infty-V_B^\Lambda\le C|B|\chi/K^2$。在[自由盒磁化耦合](finite-volume-zero.md)中用二阶误差和同温高斯矩上盖，得 $|U_B^\infty-U_B^\Lambda|\le C(|B|\chi)^2/K$。此处 $B$ 已固定为 $s$ 的一确定倍数，取 $K$ 足够大可使误差小于 $U_B^\infty/2$。全盒 $U_\Lambda\ge U_B^\Lambda$，$V_\Lambda\le|\Lambda|\chi$，代入 $\alpha_1^2\le 6V_\Lambda/U_\Lambda$ 给所需上界。反向用 $12\alpha_1^{-4}\le U_\Lambda\le |\Lambda| D$ 及 $s^3Dh_s^4=A_s(\chi/u_s)^2$、$\chi/u_s\le C$。因此即使二阶矩长度与指数长度之比趋零，也可以在较小自由盒单独检验临界场非高斯的充分条件。
