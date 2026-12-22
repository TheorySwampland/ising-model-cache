# 给定整个外部磁场的有限维密度与形变得分

取原临界自由态及[基础稿](../input/foundation.md)的任一实际磁矩子列。在固定开立方 $D$ 内取线性无关的实窗 $f_1,\ldots,f_d\in C_c^\infty(D)$，记 $Z=(X(f_i))_{i=1}^d$，$\mathcal A=\sigma(X(g):g\in C_c^\infty(\mathbb R^3\setminus\overline D))$。给定 $\mathcal A$ 的真实条件律几乎处处有非负 Schwartz 密度 $p$；它的每个固定 Schwartz 半范数在外磁律的每个有限 $L^q$ 中。特别对每个固定 $m,q<\infty$，$m\ge0,q\ge1$，
$$
 \left\|\int_{\{p>0\}}(1+|z|)^m\frac{|\nabla p(z)|^2}{p(z)}\,dz
 \right\|_{L^q(\mathcal A)}\le C_{D,f,m,q}.                             \tag{1}
$$
常数不依赖所选切线。原格上给定立方的全部外自旋，对按[局部磁矩矩阵稿](conditional-block-moment.md)定义的 $Z+\delta J$ 有相同的一致估计。该格点版本也允许固定多项式窗乘立方指示。格点律本身是离散的，加入的独立噪声只用于构造有限范数的对照和估计。

所用的外部条件 Fourier 衰减亦见[原切线的外磁条件密度](https://github.com/TheorySwampland/ising-model-cache/blob/d991c6ef76f3c8e3cf3bcaf44b466373d17a20db/research/critical-3d-ising-uniqueness-scale-path/work/exterior-magnetic-density.md)。[有号窗的条件正密度](https://github.com/TheorySwampland/ising-model-cache/blob/d991c6ef76f3c8e3cf3bcaf44b466373d17a20db/research/critical-3d-ising-uniqueness-scale-path/work/positive-smooth-projection.md)还给出每个固定有限内窗族的几乎处处外边界上，各个紧集的密度下确界为正。式 (1) 的带权 Fisher 积分与下文形变得分只需要密度及其导数的上界。

## 外部条件与 Fourier 界

对固定 $e\in S^{d-1}$，$e\cdot f$ 在一只严格内盒同号、模有正下界。由单位球紧性可统一盒宽、模的下界与梯度上界。故[条件特征函数估计 (2)](conditional-block-moment.md)的证明逐字适用。立方尺度 $l\asymp R$，入口单位 $A_R$ 与 $\sqrt{v_l}$ 之比上下有界，由固定倍率磁化率比较得到。于是对格点 $\varphi_\eta(t)$，$\mathbb E|\varphi_\eta(t)|\le C\exp(-c|t|^{2/5})$ 直至 $c A_R$。取严格在外的有限多个光滑磁测量的任一有界连续函数 $H$，其原格版本从充分细格起对 $\eta$ 可测。固定 $t$ 取极限便有
$$
 |\mathbb E[H e^{it\cdot Z}]|\le\|H\|_\infty C e^{-c|t|^{2/5}}.
$$
有限磁窗的分布收敛由同列矩收敛及正窗包络的次高斯矩控尾给出。用有界柱函数在外磁律中的 $L^1$ 稠密性，再对 $|H|\le1$ 取上确界，得到完全相同的 $\mathbb E|\mathbb E[e^{it\cdot Z}|\mathcal A]|$ 上界。条件概率核可对欧氏向量取正则版本；对每个边界其特征函数连续，允许在 $t$ 上积分。

对于连续条件律，写 $\varphi$ 为其特征函数；格点光滑化时另乘 $\widehat J(\delta t)$，因而始终位于已付频带。$|\varphi|\le1$ 和上述期望界给 $\|\varphi(t)\|_{L^q}\le C_q e^{-c_q|t|^{2/5}}$。Fourier 反演及积分 Minkowski 给每个 $j$ 的 $C^j$ 上确界在外边界 $L^q$ 中一致有界；反演所得是相应概率的非负密度。全部条件多项式质量矩也有一致的外 $L^q$ 界，由条件 Jensen 和实际磁矩界得到。

## 空间衰减及 Fisher 积分

固定整数 $j,N$，置 $H=1+\|p\|_{C^{j+2}}+\int(1+|y|)^N p(y)dy$。给 $x$ 置 $r=2+|x|$。对 $B(x,2)$ 内各点作半径 $a=r^{-N/(d+1)}$ 的局部平均。梯度界控制平均误差 $CHa$，平均本身由非负性与质量矩控制为 $CH a^{-d}r^{-N}$，故 $\sup_{B(x,2)}p\le C H r^{-N/(d+1)}$。选择支于单位球、积分一且一至 $j$ 次矩消失的光滑有号核，在长度 $a^{1/(j+1)}$ 作卷积。将 $j$ 次导数移到核上花 $C H a^{1/(j+1)}$，而原 $j$ 次导数与卷积的差由 $j+1$ 阶导数界至多花同一量。因此 $\sup_{B(x,1)}|\nabla^j p|\le C H r^{-N/[(d+1)(j+1)]}$。增大 $N$ 即得所需的所有带权导数估计。

在 $p(x)>0$ 处沿坐标下降方向对 $0\le s\le1$ 作 Taylor，由非负性有 $s|\partial_i p(x)|\le p(x)+s^2 M_i/2$，$M_i=\sup_{B(x,1)}|\partial_i^2 p|$。在 $s=1$ 和 $s=\sqrt{2p/M_i}$ 中取较小者，得 $|\partial_i p|^2/p\le C(p+M_i)$。在零点一阶导数为零，给比值赋零。对带权右边积分便得 (1)。上述论证无需条件密度处处严格正。

## 有限组磁探针的精确形变

设 $h$ 为紧支光滑位移。把有限组内窗 $f_i$ 和所有所需的 $\operatorname{div}(h f_i)$ 一起纳入同一个内窗空间 $V$，在它们张成的空间选基。导数窗仍严格在 $D$ 内。若 $f_i$ 有线性关系，导数窗具有同一关系，故存在 $V$ 上的线性延拓 $L$ 满足 $L f_i=\operatorname{div}(h f_i)$。以基磁坐标记 $z$，取线性向量场 $a(z)$ 使沿 $a$ 的方向导数将 $X(f_i)$ 送到 $X(Lf_i)$。定义
$$
 S=-{\operatorname{div}_z(a p)\over p}\,{\bf1}_{\{p>0\}} .
$$
由 (1)，$\|\mathbb E[S^2|\mathcal A]\|_{L^q}\le C$。对任意内测量多项式 $P$ 和任一有界外磁变量 $H$，普通分部积分给
$$
 \mathbb E[HS\,P(X(f_1),\ldots,X(f_n))]
 =\sum_i \mathbb E[H\,(\partial_iP)(X(f_1),\ldots,X(f_n))
                                      X(\operatorname{div}(h f_i))].    \tag{2}
$$
边界项由带权导数估计消失，也允许重复根与重叠窗。常向量场给磁坐标的加源得分；任意固定多项式 $a$ 同理。若只保留原 $f_i$ 坐标和全部外场，可取 $S$ 对这些变量的条件期望；该投影给这些探针上唯一的最小普通二范数代表。此结论为每个固定内探针族成立，常数可以依赖该族。转成对所有探针的同一个原格局部力，需要控制空间 Taylor 槽及增长的磁阶。
