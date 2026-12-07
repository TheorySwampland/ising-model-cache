# 单臂概率怎样决定宏观簇的质量排序

设 $R=1/a$，原无限自由 FK 簇在归一化正窗内的质量为 $u_C=b(a)\sum_{x\in C}\psi(x/R)$，$Q=\sum_Cu_C^2$，$\mathbb EQ=1$。写 $N_R(t)=\#\{C:u_C>t\}$，$T_R(t)=\sum_{u_C\le t}u_C^2$，$\pi(r)=\mathbb P(0\leftrightarrow\partial[-r,r]^3)$，$\chi_r=\sum_{|x|_\infty\le r}G(x)$。以下只对原自由态的一臂概率使用上界。

## 未假设幂律的原格点界

每个整数 $1\le r\le R$、$t>0$ 都满足
\[
 \mathbb ET_R(t),\quad t^2\mathbb EN_R(t)
 \ \le C_\psi\left[\frac{\chi_r}{\chi_R}
           +t\sqrt{\frac{R^3}{\chi_R}}\,\pi(r)\right].                           \tag{1}
\]
直径不超过 $2r$ 的簇的整个平方质量期望至多 $C\chi_{2r}/\chi_R$，因为其中的每对点距离都不超过 $2r$。固定倍率的磁化率可比。直径超过 $2r$ 的每个簇中每个顶点均有到自身半径 $r$ 的臂，故全部这种簇的一次窗质量和 $W_r$ 的期望至多 $b(a)\sum_x\psi(x/R)\pi(r)$。对小质量簇用 $u_C^2\le t u_C$，计数时对短簇用 $t^2\le u_C^2$、对长簇用 $t^2\le t u_C$，得到 (1)。同理，若核只读间距超过 $2r$ 的点对，小质量协方差误差的期望上界只含 (1) 右侧第二项。

因而，若某条子列和固定 $s>0$ 上，零质量边界所承载的双点测度在 $|x-y|_\infty>2s$ 上有正质量，则沿实现**这条联合几何切线**的整列，
\[
            \sqrt{R^3/\chi_R}\,\pi(\lfloor sR\rfloor)\longrightarrow\infty .
                                                                                \tag{2}
\]
取一枚支撑在该开集的非负紧支连续探针使极限质量为正。若左端有有界子列，沿该子列先固定连续质量阈值 $t$，用长簇界后再令 $t\downarrow0$ 得零，矛盾。非局域高斯尘的识别沿用[硬截断的联合极限](deterministic-fk-dust.md)。因此单臂振幅有界直接排除相应距离上的逃逸。

## 临界排序指数

给定实际原格距列 $R_k\to\infty$。假设有 $0<d\le2$ 和固定 $A<\infty$，使每个充分小的固定二次幂 $s$ 都满足
\[
 A^{-1}s^d\le\liminf_k\chi_{\lfloor sR_k\rfloor}/\chi_{R_k}
 \le\limsup_k\chi_{\lfloor sR_k\rfloor}/\chi_{R_k}\le A s^d,
 \qquad
 \limsup_k\pi(\lfloor sR_k\rfloor)
       \sqrt{\frac{\lfloor sR_k\rfloor^3}{\chi_{\lfloor sR_k\rfloor}}}\le A .   \tag{3}
\]
例如唯一协方差给出前一条件；后一条件是同一自由态需要检验的单臂上界。(3) 只要求先固定空间比例后取格距极限。置 $p=6/(3+d)$。在每条排序质量与 $Q$ 的联合极限中，几乎处处
\[
 Q=\sum_i u_i^2,\qquad
 c i^{-1/p}\le u_i\le C i^{-1/p}\quad(i\text{ 充分大}),\qquad
 c J^{-d/3}\le\sum_{i>J}u_i^2\le C J^{-d/3}.                              \tag{4}
\]
常数可取确定，开始的秩可以依赖样本。这同时给出有界源实际颜色截尾的极限均方误差上界 $C J^{-d/3}$（此处为误差平方的期望），并给出正窗的匹配下界阶。下面给出期望上界的独立尾部控制。

在 (1) 取 $s\asymp t^{2/(3+d)}$ 的二次幂、$r=\lfloor sR_k\rfloor$。于是
\[
 \limsup_k\mathbb E T_{R_k}(t)\le C t^{2-p},\qquad
 \limsup_k\mathbb E N_{R_k}(t)\le C t^{-p} .                                \tag{5}
\]
前式令 $t\downarrow0$，结合联合紧性及 $Q$ 的一致矩界，得到零尘。对任一确定小 $t$，沿尾段只需将 (5) 的常数加倍。[原簇数的指数集中 (2)](ranked-covariance.md)给
\[
  \limsup_k\mathbb P\{N_{R_k}(t)>C_1t^{-p}+x/t\}\le C e^{-cx}.
\]
极限中同一界仍成立：至少给定个数的排序质量严格超过 $t$ 是有限坐标的开集。对二进 $t\downarrow0$ 取 $x=t^{1-p}$，因 $p>1$ 可用 Borel–Cantelli，故极限簇数几乎必然最终 $N(t)\le C_2t^{-p}$；单调性填满全部阈值。这给 (4) 的逐秩上界。另取 $t=(K/J)^{1/p}$、固定大 $K$ 使 $\mathbb E N_{R_k}(t)\le J/2$ 在充分迟时成立。除非 $N_{R_k}(t)>J$，前 $J$ 个簇之后的平方质量至多 $T_{R_k}(t)$。例外部分由 Cauchy–Schwarz、$\mathbb E Q^2\le3$ 及 $\exp(-c J^{1-1/p})$ 控制。由 (5) 得 $\limsup_k\mathbb E Z_{R_k,J}\le C J^{-d/3}$，这里 $Z_{R,J}=\sum_{i>J}u_i^2$。

下界用[不交格块的二阶与四阶质量估计 (2)–(3)](cluster-mass-tail.md)。写 $A_J=\sum_{i\le J}u_i$、$Z_J=\sum_{i>J}u_i^2$。其带指数版本在 (3) 第一条件下给出确定 $c_0,c_1>0$，几乎处处所有充分小的二次幂 $s$、全部 $J$ 同时满足
\[
       A_J^2<c_0s^{-(3-d)}\quad\Longrightarrow\quad Z_J\ge c_1s^d .
\]
零尘使 $Z_J\downarrow0$，从而 $A_J\to\infty$。于是最终 $Z_J A_J^{2d/(3-d)}\ge c_2>0$，常数来自上述确定的二次幂估计。由已得秩上界和 $p>1$，最终 $A_J\le C J^{1-1/p}$，有限个较早的随机项可由提高确定常数后在足够大的 $J$ 吸收。因此 $Z_J\ge c J^{-d/3}$。将它与秩上界给出的 $Z_{KJ}\le C(KJ)^{-d/3}$ 比较，固定足够大的整数 $K$，则 $(K-1)J u_{J+1}^2\ge Z_J-Z_{KJ}\ge(c/2)J^{-d/3}$。这完成 (4)。对正窗期望的渐近下界也可用 Fatou。这里得到两侧常倍；质量渐近常数及头部簇的跨格距联合分布仍未确定。

## 原点簇体量

若 (3) 的两个条件在全尺度分别由 $\chi_R$ 的指数 $d>0$ 正则变化和全程单臂上界给出，写 $v_r=(r^3\chi_r)^{1/2}$、$a_r=v_r/r^3$。在充分大的整数 $r$ 上，存在确定 $c,C>0$ 使
\[
                c a_r\le\mathbb P\{|C(0)|\ge c' v_r\}\le C a_r               \tag{6}
\]
对某个固定 $c'>0$。为证下界，令 $Y=|C(0)\cap(\Lambda_{2r}\setminus\Lambda_r)|$，则 $\mathbb EY\asymp\chi_r$，$\mathbb P(Y>0)\le C a_r$。在 $Y\le c'v_r$ 上的期望至多 $c'v_r C a_r$，可取 $c'$ 使其不超过总期望一半。由[同簇四点和的 Wick 上界 (5)](one-arm.md)有 $\mathbb EY^3\le C(\mathbb EY)v_r^2$；Hölder 给 $\mathbb P(Y>c'v_r)\ge c\chi_r/v_r=c a_r$。上界分为到达 $r$ 的臂和 $|C(0)\cap\Lambda_r|\ge c'v_r$ 的 Markov 界。因 $v_r$ 正则变化指数 $(3+d)/2$，由单调性插值 (6) 得 $\log\mathbb P(|C(0)|\ge n)/\log n\to-(3-d)/(3+d)$。单臂上界尚未由二点唯一性推出。
