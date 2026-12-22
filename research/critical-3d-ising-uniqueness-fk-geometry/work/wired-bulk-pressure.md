# 从接线单臂恢复退火体压强

令 $P(y)$ 是临界最近邻 Ising 原态在无量纲均匀场 $y$ 中每格点的热力学压强增量，$M=P'$。$P$ 偶，$M$ 奇；正半轴上 $M$ 单调且凹，故 $P(y)\le yM(y)\le2P(y)$。对紧支实 Lipschitz 探针 $f$，定义原零场的局部退火压强
\[
 F_R(y;f)=\log\big\langle\exp(y\sum_x f(x/R)\sigma_x)\big\rangle .
\]
令 $w(l)$ 为外邻层全正时 $[-l,l]^3$ 中心的零场磁化，$v_r=\sqrt{r^3\chi_r}$，$a_r=\chi_r/v_r$，$b_R$ 为原固定窗方差归一。以下先给任意尺度的估计；指定接线单臂界之后，取得高场强的空间压强系数与磁化大偏差系数。

## 有符号源的有限半径比较

对 $y>0$，整数 $1\le l\le R$，
\[
 \left|F_R(y;f)-R^3\int P(yf(x))\,dx\right|
 \le C_f R^3\left[yw(l)+\frac{l+1}{R}P(y)\right].                         \tag{1}
\]
这同时比较了有正有负的实际场与均匀体压强。空间误差可以直接由半径 $l$ 的边界磁化估算。

写 $a=f(x/R)$，$\delta=\sqrt3\operatorname{Lip}(f)l/R$。在从零沿 $tf$ 加场的过程中，$x$ 处的磁化 $m_x(t)$ 由以 $x$ 为中心盒内的常场 $t(a\pm\delta)$ 和相应的全正、全负边界夹住。Ding–Song–Sun 的边界影响定理给同一均匀场下两种极端边界的一点均值差至多 $2w(l)$。无限体积均匀磁化 $M(t(a\pm\delta))$ 也在相应的两极值之间，故
\[
 M(t(a-\delta))-2w(l)\le m_x(t)\le M(t(a+\delta))+2w(l).
\]
该比较允许负均匀场，并适用于盒外仍带其原非均匀源的条件分布。[Ding–Song–Sun，式 (1.3) 与边界影响](https://arxiv.org/pdf/2107.09243)

将此式乘 $a$ 在 $0\le t\le y$ 积分，对负 $a$ 交换上下端。常场积分为 $aP(ys)/s$，其中 $s=a\pm\delta$，在零处连续延拓。它与 $P(ya)$ 的差至多 $C_f\delta\,yM(C_f y)$。若 $|a|\le2\delta$，对两个积分直接用 $M(C_fy)$ 控制；否则从 $s=a$ 到 $a\pm\delta$ 微分，$|a/s|\le2$ 且 $P(ys)\le |ys|M(y|s|)$。GHS 凹性给 $yM(C_fy)\le C'_f P(y)$。只对 $a\ne0$ 的 $O_f(R^3)$ 个格点求和，得到 (1) 的格点和版本。求积误差亦由 $yM(C_f y)$ 支付，每点多一项 $O_f(1/R)$。常场外的全局均值可先由有限自由耗尽定义，临界零场磁化连续。

还有锐立方体 $Q_N=[0,N)^3\cap\mathbb Z^3$ 的表面估计。记 $F_{Q_N}(y)$ 为其常源压强，则
\[
 0\le P(y)-N^{-3}F_{Q_N}(y)
 \le \frac C N\sum_{j=0}^{N}\min\{P(y), y w(j)\}.                           \tag{2}
\]
在每一内点取完整包含于 $Q_N$ 的最大同心盒。在非负场下，原局部倾斜的一点磁化在零与 $M(t)$ 之间，与 $M(t)$ 之差又由 $2w(j)$ 上盖。按距边界的整数层求和即得 (2)。这给[键插值的表面比较 LP3](https://github.com/TheorySwampland/ising-model-cache/blob/bab77164816a545e8ff8b47089768de46764065a/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/local-pressure-response.md)之外一个直接以原接线单臂计价的上界。

## 热力学磁化与零场完整簇

$S=|C(0)|$ 为无限自由 FK 原点簇。对每个 $r\ge1$ 和 $y>0$，
\[
 c\,y^2\mathbb E(S\wedge y^{-1})\ \le\ P(y)
       \ \le\ y w(r)+y^2\chi_r/2 .                                           \tag{3}
\]
下界由 $P(y)\ge P_*(y)=\mathbb E[\log\cosh(yS)/S]$ 给出：固定 $y$ 在大盒先对簇颜色取条件对数压强，Jensen 给退火上盖；再用[完整原点簇体积公式](cluster-pressure-locality.md)取热力学极限。上界在中心先用全正边界比较再用 GHS，给 $M(t)\le w(r)+t\chi_r$，积分即得。[中心盒的外场比较](wired-window-pressure.md)

因此不加臂假设已有 $\limsup_{y\downarrow0}M(y)/y^{1/3}=\infty$。而若 $M(y)/y^{1/3}$ 只在一列 $y\downarrow0$ 上有界，(3) 便迫使原磁场至少有两条不同协方差切线。这两条推论分别采用[原点截断平均体积的无界上极限与分离判据](root-volume-growth.md)，其极小费用输入见该稿。这里直接使用真正的热力学等温线。

余下取以下原几何假设，在所有大整数半径有
\[
                         w(r)\le C a_r.                                      \tag{4}
\]
选二进半径 $s=s(y)$ 使 $v_s\le 1/y<v_{2s}$。固定倍数比较给 $v_s\asymp 1/y$。由[截断体积下界 (2)](root-volume-growth.md)与 (3)，对所有充分小的 $y>0$ 有
\[
 P(y)\asymp P_*(y)\asymp y^2\mathbb E(S\wedge1/y)\asymp s^{-3},
 \qquad M(y)\asymp\mathbb E\min(1,yS)\asymp a_s .                            \tag{5}
\]
这里 $a_s\asymp 1/(ys^3)$，$P(y)$ 的上界用 (4)。这建立了退火磁化、零场自由簇和方差长度之间的双向比较，无须假设三个量的指数存在。

## 大窗及移动场强

由滑动红外 $\chi_l/\chi_s\le C(l/s)^2$，(4) 给 $w(l)/a_s\le C(s/l)^{1/2}$ 对 $l\ge s$ 成立。在 (1) 取 $l\asymp R^{2/3}s^{1/3}$，于是对 $R\ge s$，
\[
 \frac{\left|F_R(y;f)-R^3\int P(y f(x))\,dx\right|}{R^3P(y)}
                 \le C_f(s/R)^{1/3}.                                         \tag{6}
\]
故在 $y\downarrow0,\ y/b_R\to\infty$ 的任意联合极限，确切的空间压强由一个均匀体压强函数给出。由 $v_R/v_s\lesssim(R/s)^{5/2}$ 及 $v_s\asymp1/y,\ v_R\asymp1/b_R$，此误差也至多 $C_f(y/b_R)^{-2/15}$。非零连续源的主项与 $R^3P(y)$ 可比，源上的非零区域给下界，幅度比较用 $1\le yP'(y)/P(y)\le2$。

(2) 在同一条件下给更快的锐盒界 $0\le 1-F_{Q_N}(y)/(N^3P(y))\le C(s/N)^{1/2}$，$N\ge s$。特别对固定 $t>0$，令 $R_j\to\infty$ 实现实际场切线 $X$，则
\[
 \lim_j R_j^3 P(t b_{R_j})=
 \lim_{L\to\infty}L^{-3}\log\mathbb E\exp[tX(\mathbf1_{[0,L)^3})].           \tag{7}
\]
事实上 $s(t b_R)\asymp_t R$，$R^3P(t b_R)\asymp_t1$，故 $N=\lfloor LR\rfloor$ 的归一绝对误差 $O_t(L^{-1/2})$ 对充分大 $L$ 一致于 $R$。固定 $L$ 的锐盒矩母函数沿切线收敛，由平滑逼近及归一二点测度的局部质量上盖得到，详见[锐盒与切线的体压强](https://github.com/TheorySwampland/ising-model-cache/blob/bab77164816a545e8ff8b47089768de46764065a/research/critical-3d-ising-uniqueness-scale-path/work/recurrent-pressure-tail.md)。比较任意两个标量聚点再令 $L\to\infty$ 得 (7)。于是只要 $R^3P(t b_R)$ 对某一 $t$ 有两个聚点，原场就有两个不同的完整场律。

若原场沿全实格距唯一，则 $b_R$ 以指数 $-\kappa$ 正则变化。[精确尺度流](../input/foundation.md) 与 (7) 给 $q(t)=\lim R^3P(tb_R)$ 满足 $q(s^\kappa t)=s^3 q(t)$。这里用 $b_R/b_{sR}\to s^\kappa$，相邻强度的替换由 GHS 的压强倍率夹逼控制。因此 $q(t)=q(1)t^{3/\kappa}$。$b_R$ 连续、单调且趋零，所有小场强均可写作 $b_R$。故 (4) 下全场唯一必使热力学 $P(y)$ 正则变化，指数恰为 $3/\kappa$。等温线倍率若不收敛，可排除全场唯一。

## 确切的大磁化振幅

若另有 $P(y)$ 在零处以 $1<p<2$ 正则变化，则任一实际场切线满足 $A=\lim_j R_j^3P(b_{R_j})\in(0,\infty)$，对每个非零实紧支光滑探针
\[
 \lim_{t\to\infty}t^{-p}\log\mathbb E e^{tX(f)}
             =A\int |f(x)|^p dx=:A_f,\qquad
 \lim_{x\to\infty}\frac{-\log\mathbb P(X(f)>x)}{x^{p/(p-1)}}
             =(p-1)p^{-p/(p-1)}A_f^{-1/(p-1)}.                              \tag{8}
\]
用 (6) 于 $y=t b_R$，先固定充分大的 $t$ 取 $R$ 极限，再取 $t\to\infty$。归一主项由 $P(tb_R f)/P(b_R)\to |tf|^p$ 给出；归一相对误差至多 $C_f t^{-2/15}$，其中 $R^3P(tb_R)\to At^p$。尾公式用指数倾斜：若 $H(t)\sim A_f t^p$，在倾斜律 $e^{tX-H(t)}$ 下，以 $H((1\pm\epsilon)t)-H(t)$ 作 Chernoff 界使 $X/t^{p-1}$ 依概率趋 $pA_f$。限制到该点的一个小邻域并还原权重得到下尾概率的下界，普通 Chernoff 给另一侧，令邻域收缩即得常数。原自旋翻转给另一侧同常数。这一振幅是包含几何涨落的退火大偏差，$P$ 及 $A$ 也采用同一退火约定。
