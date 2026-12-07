# 平方泡增长所选择的非高斯复返场

在题面的临界自由态中，记 $u_R=\chi_R$、$B_R=\sum_{|x|_\infty\le R}G(x)^2$，并记
$$
 P=\limsup_{R\to\infty}\frac{\log u_R}{\log R}.
$$
采用[原零场四点的反泡图稿](../../critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)的式 (2)，若 $P>3/2$，可从原实格距选到**同一枚双向复返的非高斯切线**。其协方差无接触项，质量谱 $\rho$ 满足
$$
 \lim_{M\downarrow0}\frac{\log\rho([0,M])}{\log M}
 =\lim_{M\to\infty}\frac{\log\rho([0,M])}{\log M}
 =2-p,\qquad P\le p<2 .
$$
假设只用从固定微观半径起算的上增长指数，容许任意晚时段的增长率不同。先前的原稿已在这一假设下选出某枚非高斯切线，并在另一路线上选出有双向谱指数的复返切线。这里保证两种性质由同一枚原场切线实现，并把选择接到一个实际固定磁强的压力。所用反泡图估计是仓内研究结果，尚待独立复核。[反泡图稿](../../critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md) · [复返场选择](../../critical-3d-ising-stress-scale-path/work/recurrent-tangent.md)

## 原磁强在一段尺度上的累计偏离

记 $X_j=X_{2^{-j}}(\psi)$ 为题面同一参考窗的单位方差磁化，$d_j=3-\mathbb E X_j^4$。对任意预先固定的 $h>0$，观测完整实压力的差
$$
 L_j(h)=h^2/2-\log\mathbb E e^{hX_j}.
$$
实 Lee–Yang 乘积写作 $\log\mathbb E e^{tX_j}=\gamma_j t^2+\sum_i\log(1+w_i t^2)$，$\gamma_j+\sum_i w_i=1/2$、$\sum_i w_i^2=d_j/12$。对 $0\le v\le h^2/2$，积分 $v-\log(1+v)=\int_0^v x/(1+x)\,dx$，得到
$$
 \frac{h^4d_j}{24(1+h^2/2)}\le L_j(h)\le\frac{h^4d_j}{24}.
$$
令 $y_j=u_{2^j}^2/(2^{3j}B_{2^j})$，$A_j=\log_2(u_{2^{j+1}}/u_{2^j})$，$b_j=\log_2(B_{2^{j+1}}/B_{2^j})$。Cauchy–Schwarz 给 $0<y_j\le C$。MMS 单调性给 $B_{2R}-B_R\le C u_R^2/R^3$，因此 $0\le b_j\le C y_j$。反泡图估计给 $y_j\le C_\psi d_j$。对任意二幂端点 $n>m\ge0$（吸收有限初段的常数），
$$
 \sum_{j=m}^{n-1} L_j(h)\ \ge\ c_{\psi,h}\log\frac{B_{2^n}}{B_{2^m}}.                  \tag{1}
$$
特别地，在 $\log_2 u_{2^N}/N\to P>3/2$ 的任一前缀列，因 $B_{2^N}\ge c\,2^{-3N}u_{2^N}^2$，平均压力差的下极限至少为 $c'_{\psi,h}(2P-3)>0$。又因 $L_j(h)\le h^2/2$，在每个这样的充分长前缀中，同一个实验超出固定正差值的时刻占正比例。用到的乘积及无限体积闭性见[固定弱源压力](separated-source-pressure.md)。

## 从原格增长记录到同一枚场

取实现 $P$ 的二幂前缀。把实场律连同有界标量序列 $(y_j,A_j,b_j)$ 一起平移，取这些前缀上等权占据测度的弱极限 $\Pi$。严格地说，可在乘积轨道空间记录每个整数偏移的坐标，负的早期坐标任意有界补齐。紧性给出极限，首末一项的权重趋零使 $\Pi$ 平移不变，几乎处处的场坐标是实际切线，后一坐标是前一坐标的归一化二倍伸缩。盒质量的边界在切线位移协方差中为零；故 $A=\log_2[M_\mu(2)/M_\mu(1)]$，$M_\mu(r)$ 为半径 $r$ 的闭立方体的协方差质量。$A$ 有界，单层饱和 $A=2$ 强制 $\mu$ 为无质量高斯自由场。参考窗四阶缺口随该拓扑连续。[盒质量、正质量表示及饱和](../../critical-3d-ising-lorentzian/work/coulomb-scale-selection.md) · [紧性与矩](../input/foundation.md)

极限记录满足
$$
 y\circ T=y\,2^{2A-3-b},\qquad 0\le b\le C y,\qquad d(\mu)\ge c_\psi y .
$$
而 $\int b\,d\Pi\ge 2P-3$ 由前缀首末的 $\log_2 B$ 之差给出。取一个遍历分量 $\pi$，其 $\beta=\int b\,d\pi\ge2P-3>0$。乘子有限且严格正，$\{y=0\}$ 为不变集，故 $y>0$ 在此分量上几乎处处成立。于是典型场及其全部有限二幂伸缩均有严格正的四阶缺口。$y$ 可以接近零。为对此情形积分，先将 $\log_2 y$ 从下方截在 $-L$；截断函数的一步增量按平稳性均值为零，且受有界的 $|2A-3-b|$ 控制。再令 $L\to\infty$，即得
$$
 p:=\int A\,d\pi=(3+\beta)/2\ge P.
$$
$A\le2$ 且等号强制高斯，故 $p<2$。[平方泡的相对幂上界](susceptibility-power-bound.md)还给 $\beta\le1-\epsilon$，因为任意 $k$ 步的 $b$ 之和至多 $(1-\epsilon)k+C$。

在同一双向回归的典型点，正反 Birkhoff 定理及盒质量的伸缩恒等式给 $M_\mu(r)=r^{p+o(1)}$ 于 $r\downarrow0,\infty$。正 Yukawa 核使 $M_\mu(r)$ 与切线动量谱 $S_\mu(r^{-2})$ 可比，常数不依赖 $r$ 或质量。事实上，半径 $r$ 球内的单质量积分与 $\min(r^2,m^{-2})$ 可比，球和立方体互相包含于固定倍率，接触项在两侧都是同一个常数。故谱在两端为 $S_\mu(M^2)=M^{-p+o(1)}$。$0<p<2$ 排除接触项及零质量原子。[复返质量谱稿](recurrent-mass-spectrum.md#有非端点平稳分量时的同一枚切线)末端的两条正谱不等式给出题首累计谱指数，无需正则变化或预给密度。

## 任意晚区间上的选取

这个选择还可以由可观测的相对泡增长触发。设
$$
 C_n=\limsup_{j\to\infty}\log_2\frac{B_{2^{j+n}}}{B_{2^j}},\qquad
 \beta_*=\lim_{n\to\infty} C_n/n .
$$
$C_n$ 次可加，极限是下确界，前面的相对幂界给 $0\le\beta_*\le1-\epsilon$。在越来越晚的起点实现这些上确界至 $o(n)$，连续 $n$ 步的占据测度给一个不变概率，满足 $\int b=\beta_*$。任一不变概率的 $n$ 步和不超过 $C_n$，所以能取到实现 $\beta_*$ 的遍历分量。若 $\beta_*>0$，同一选取证明给一枚非高斯双向复返场，且 $p=(3+\beta_*)/2$。这个条件也覆盖从微观起算的 $P=3/2$ 而某些晚区间的泡仍有正幂增长的情形。前缀选择还给 $\beta_*\ge2P-3$。由 (1)，任意一批具有固定正平均泡增长的晚区间上，都有正比例的时刻在同一弱磁强下显出正压力差。

若 $\beta_*=0$，则对任意 $\varepsilon>0$ 有 $B_s/B_R\le C_\varepsilon(s/R)^\varepsilon$ 于全部 $s\ge R\ge1$。取一个固定长度使 $C_n/n<\varepsilon/2$，迭代所有晚起点的固定步估计并吸收首段，即得此式。原前缀 $\log u_R/\log R\to3/2$ 随之由下节的两侧估计得到。还有更局部的后果。壳上 Cauchy–Schwarz 给
$$
 2^{b_j}-1\ \ge\ c\,y_j(2^{A_j}-1)^2 .
$$
若有某个平稳遍历分量满足 $y>0$，其 $b$ 均值在此分支为零，故 $b=0$、$A=0$ 几乎处处。这与截断 $\log_2 y$ 的平稳均值等式 $2\int A-3=\int b$ 冲突。于是每个平稳分量均有 $y=0$。在任意趋长的晚二幂区间中，实际比值 $u_R^2/(R^3 B_R)$ 超过固定正数的时刻所占比例都趋零，否则相应占据测度给反例。反泡下界在这些典型尺度趋零，四阶缺口本身的上界仍未由此确定。

## 两个高斯端点占据全部平稳质量的特例

若每个平稳场概率都支撑于白噪声 $W$ 与无质量高斯自由场 $G$，则从微观固定半径出发的整个二幂前缀场占据测度收敛到 $\tfrac14\delta_W+\tfrac34\delta_G$。任意前缀极限都有 $\int d=0$，故 $b\le C d$ 迫 $\log B_{2^N}=o(N)$。由 Cauchy–Schwarz 及 Duminil-Copin–Panis 的临界下界与壳层求和，
$$
 c R^{3/2}/\sqrt{B_{C R}}\ \le\ u_R\ \le\ C R^{3/2}\sqrt{B_R}.
$$
下界用 $u_R\gtrsim R^3 G(\lfloor R\rfloor e_1)$ 及[反泡图稿式 (4) 的逐尺度下界](../../critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md#从原临界格点到场子列)，后者的推导与全高斯假设无关。于是 $\log_2u_{2^N}/N\to3/2$，即每个前缀极限有 $\int A=3/2$。两端点对应 $A=0,2$，这确定上述权重。[此前的端点存在及晚区间占比结论](recurrent-mass-spectrum.md)同时适用。定值权重针对由固定起点累积的前缀；平移到任意晚起点的长区间可以有不同权重。实际模型是否处于这一分支仍开放。
