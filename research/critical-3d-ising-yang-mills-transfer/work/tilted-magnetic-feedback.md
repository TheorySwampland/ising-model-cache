# 临界平方倾斜下的远端拒绝与磁响应

取原零场正体源 $Y=\sum a_i\sigma_i$，方差一，$d=-\kappa_4(Y)>0$。无钳 Hubbard 联合律相对原自旋和标准高斯 $T$ 乘 $e^{TY}$；自旋边际为 $d\mu_\star\propto e^{Y^2/2}d\mu$。下述标量公式先在真实有限自由图上成立。正源 $F$ 的原二点为 $c_F=E[YF]>0$，令 $\delta_F=-\kappa_4(Y,Y,Y,F)/c_F$、$m_F(t)=E_{tY}F$。

## 在真实拒绝中扣掉标量自身的反馈

混合 Lee–Yang 表示给 $m_F(t)/(c_Ft)=\int(1+xt^2)^{-1}d\nu_F(x)$，其中 $\nu_F$ 是概率，$0\le x\le\sqrt{d/12}$，$\int x\,d\nu_F=\delta_F/6$。设 $R_F(t)=1-m_F(t)/(c_Ft)$。先以 $a_i f_jG(i,j)/c_F$ 取端对，再均匀取 $s\in[0,1]$；其在实际场 $stY$ 的磁提议平均拒绝率恰为 $R_F(t)$，因为 $m_F(t)/t=\int_0^1\operatorname{Cov}_{stY}(Y,F)\,ds$。给 $ij$ 源加独立零源，比较删除整个源分量前后的同场配分函数，即可读取真实拒绝位。定义
$$
 L_F=E[T^2 R_F(T)]\asymp\delta_F/d,\qquad
 L_Y=1,\qquad E_\star[Y(F-c_FY)]=c_F(1-L_F).                         \tag{1}
$$
第一项直接积分 $xT^4/(1+xT^2)$，因为 $E T^4\le C/d$，而 $|T|\in[d^{-1/4},2d^{-1/4}]$ 有一致正概率。后两式用 $T\mid\sigma=Y+N(0,1)$。所以[近胞三次的任意远端下盖 (2)](anchored-vertex-scale.md#远端只按在小胞内产生的磁势定价)在其正则尺度给每个真实远磁端 $L_F\ge c$，但标量自身已经给一。随一个正窗 $M_s$ 连续扩张，还可支付有号总和：$V_s=E M_s^2,\ Y_s=M_s/\sqrt{V_s},\ F_s=\partial_sM_s\ge0$ 时，直接微分得 $d\log E e^{Y_s^2/2}=(1-L_{F_s})\,d\log V_s/2$，其中 $L_{F_s}$ 总用当时的 $Y_s$。由 $E e^{Y^2/2}\asymp d^{-1/4}$，从起始窗到末窗的这份累计响应若沿无界尺度有统一上盖，就有原非高斯子列。[临界倾斜的真实标量包络](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/zero-spectrum.md#critical-tilt-theorem) · [真实有场磁提议的删域核](../../critical-3d-ising-spde/work/tilted-physical-killing.md)

确切的临界倾斜能让一枚固定源外磁窗出现正常数的正交响应。为保证真实跨窗二点，在这里取 $G(re_1)\asymp r^{-3/2}(\log r)^a$、$a>0$，并检验全高斯反设。$A,B,F$ 是相同形状的单位方差正磁胞；$A$ 与 $B$ 相隔 $Lr$，$F$ 在 $B$ 外侧，相距一个固定倍数 $r$，故 $G(B,F)\ge\pi_0>0$。取 $Y=(A+bB)/\|A+bB\|_2$，先固定小 $b>0$，再固定大 $L$。沿一条无界二幂列，
$$
            c_F\ge c b\pi_0,\qquad
        E_\star[Y(F-c_FY)]\ge c_F/2 .                                \tag{2}
$$
为证，记 $d_r=-\kappa_4(A)$，则 $d_Y\asymp d_r$，由四点正性及四槽 Hölder 得。把 $B,F$ 同盖在固定倍数母盒。[原方差单位的远移分簇 (9)](../../critical-3d-ising-lorentzian/work/first-order-magnetic-cluster.md#题面原方差规范下的远移)使 $-\kappa_4(Y^3,F)$ 展开中含 $A$ 的 $3+1,2+2,1+3$ 各项至多 $C L^{-1/2}d_r+o_L(d_r)$：对该固定 $L$ 的单个二幂位移 $k$，可选无界 $j$ 使包络窗的 $d_{2^{j+k}}\le 2d_{2^j}$，否则沿步长 $k$ 会无界增长。固定母盒与原窗四点用有限平移覆盖比较。分簇界的加项 $C/(L\chi_r)$ 是 $o_L(d_r)$，由[原反泡下界](bubble-four-point-bound.md)得到此分支 $d_r\ge r^{-o(1)}$。纯弱胞项至多 $b^3d_r$。代入 (1) 给 $L_F\le C(b^2+L^{-1/2}/b)/\pi_0+o(1)<1/2$。把 $L$ 再取到 $G(A,F)\lesssim b$（滑动红外界给 $C/L$），锚定下盖同时给这份外窗 $L_F\gtrsim b^2$。所有 $L_{\sigma_z}\ge0$，$L_F$ 是按 $f_zG(Y,\sigma_z)$ 的平均，故在读窗内固定份额的真实单站上也有 $1-L_{\sigma_z}\ge1/4$。若只在弱胞自身读 $F=B$，(2) 不需外窗的 $\pi_0$ 前提；同一远移估计在剩余平方边际的全高斯反设下仍适用。在 $F=B$ 已给 $L_B\le1/2$ 的同一现场，按两瓣分解 $L_Y=1$ 还得 $L_A-1=(b c_B/c_A)(1-L_B)\gtrsim b^2$，其中 $c_A=G(Y,A),c_B=G(Y,B)$。因此增加强瓣与增加弱瓣对临界配分的作用方向相反。

## 无钳局域场的观察时钟

现在取 $N\asymp r^3$ 站的固定刚度无钳辅助立方，使用本站驱动的真实自旋热浴与邻点 Langevin 联合平衡过程。$F,Y$ 取上述固定宽窗并要求 $c_F\ge c_0>0$。另取不改变环境的近邻提议行走，从均匀站出发，在 $i,j$ 间以对称率 $(a_i f_j+f_i a_j)G(i,j)/(2c_F)$ 提出磁跳（同站也计）；接受或拒绝均走到 $j$。每次按当前实际现场 $a_iH_i$ 用真实磁提议核读标记。若 $W_F$ 是首拒绝时刻，则在 $d=d_Y\to0,\ d\ge r^{-o(1)}$ 的上述尺度有
$$
           \Pr(W_F\le t)\asymp\min\{1,t\delta_F/(N\sqrt d)\}.          \tag{3}
$$
此处取 $\delta_F\ge c\,d$；$F=Y$ 自动成立，(2) 的正则外窗由弱胞锚定成立。全窗 $F=Y$ 的时长为 $N/\sqrt d$；此前把一枚软坐标钳住时所得的是 $N/d$。

证明只需平稳场，不用自旋混合时间。统一标量场 $TY$ 中，给定 $T$ 的总拒绝率乘 $N$ 为 $1-m_F'(T)/c_F$，其谱被积量为 $z(3+z)/(1+z)^2$，$z=xT^2$。它介于 $R_F(T)$ 的被积量及其三倍之间。因此其期望 $\asymp\delta_F/\sqrt d$、二矩至多 $C\delta_F^2/d$。由[无钳完整联合律比较 (3)](../../critical-3d-ising-spde/work/tilted-dipole-local-field.md#真实局域网与参照律)，原局域律与保留同一横模的标量参照律之差为 $r^{-c+o(1)}$ 于总变差。给定全场的两份自旋条件律，其平均总变差至多为该界的两倍。固定宽窗 $Y,F$ 的任意固定矩在两份联合律下均为 $d^{-O(1)}$，由参照律的条件次高斯界、$T$ 矩界及局域似然的一致固定阶矩得到。对条件一、二磁矩截尾或用条件耦合，故实际 $1-\operatorname{Cov}_{aH}(Y,F)/c_F$ 的一、二矩与上述参照值相差 $o(d^k)$，任意固定 $k$ 皆可。这一步未对 $c_F$ 趋零的单站声称同样的局域场精度。

每个出发站的提议总率至多 $C/N$，全图率之和为一。长于 $g_r=C r^2\log N$ 的间隔后，这条自治对称行走的转移概率至多 $2/N$，由原近邻谱隙得到。因此拒绝数的一阶矩为 $\asymp t\delta_F/(N\sqrt d)$，二阶阶乘矩至多为 $C[g_r/N]$ 乘一阶矩，加 $C[t\delta_F/(N\sqrt d)]^2$；短间隔只用行率，长间隔对平稳场用 Cauchy–Schwarz。Paley–Zygmund 与 Markov 给出 (3)。[真实标记与行走的原计数公式](../../critical-3d-ising-spde/work/tilted-repeated-magnetic-jump.md#不间断的磁提议)

补流贴根可用于提议以前选定的单个入口。在标准宽窗 $f$ 的内平台固定 $z$，$S$ 为普通 $ff$ 本色根，$K$ 是同一磁根补一份独立零源后的完整分量。取固定放大窗 $\Phi$ 支持覆盖 $f$ 的全部 $O(R)$ 小平移并逐点支配其权。则
$$
 \Pr_f(\operatorname{dist}(z,S)>l\mid z\in K)
      \le C[d_{\Phi,R}q(2l)/h_R]^{1/3}.
$$
未归一的坏事件概率对两原端权逐项非负，故可用 $\Phi$ 对应的每个平移标站上盖，再平均 $O(R^3)$ 个平移。由[体标记的原贴根界 (9)](annular-contact-density.md#全格双真空的镜面费用与本色根的足迹)，平均的坏质量至多 $Ch_R[d_{\Phi,R}q(2l)/h_R]^{1/3}$，原固定 $z$ 的一访概率为 $\asymp h_R$。这允许入口由另一份独立受体挑选。已经看过同一份拒绝位再挑入口时，还要除以给定标记的拒绝概率；即使它有 $\sqrt d$ 量级，宏距处原 $O(d^{1/3})$ 的费用也未付到这个精度。

式 (2) 排除了所有端点都只随 $Y$ 作同一种线性放大的解释。其量级仍小于发散的倾斜总方差 $E_\star Y^2\asymp d^{-1/2}$。例如两个独立的磁胞各为 $n$ 个公平硬自旋的归一和，取不同权重相加时也能制造正交响应，而未倾斜四点为 $O(1/n)$。所缺的是对 (1) 扩窗时的**累计**净响应作原几何上盖，或在 (3) 的全窗物理时钟 $t=O(N)$ 中独立取得正拒绝率。
