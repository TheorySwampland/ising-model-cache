# 原磁响应对四阶缺口和谱方差的下界

写 $W_S=\sum_x\psi(x/S)\sigma_x$，$V_S=\mathbb E W_S^2=b_S^{-2}\asymp S^3\chi_S$，$B_S=3-\mathbb E(b_SW_S)^4$，$P(h)$ 为每格点临界均匀磁压力增量，$m(h)=P'(h)$（$h>0$）。由临界磁化连续性，$m(h)\to0$ 当 $h\downarrow0$。以下常数容许依赖固定原窗。压力指标为 $K_R=R^3P(b_R)$。

## 从均匀场响应得到非高斯尺度

设 $m_S(h)=\partial_h\log\mathbb E e^{h W_S}$。GKS 对非负外场的单调性给出
$$
   0\le m_S(h)\le C S^3 m(C_0 h), \qquad C_0=\max(1,\|\psi\|_\infty).
$$
近似时先取包含源的自由盒，再按无限体积极限比较均匀正场。原仓[磁饱和估计式 (2)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/magnetic-saturation-mesoscopic-defect.md)从 Lee–Yang 乘积和 Cauchy–Schwarz 已证 $m_S(h)\ge hV_S/(1+B_S V_S h^2/6)$，并用确定的自旋支撑界得到 $B_S\gtrsim\chi_S/S^3$。用上面的实际磁化代替支撑界，有
$$
 B_S\ge {6 b_S^2\over h^2}
     \left[ {c h\chi_S\over m(C_0h)}-1\right]_+. \tag{1}
$$
取 $h=1/\chi_S$，得到
$$
 B_S\gtrsim {\chi_S\over S^3 m(C_0/\chi_S)},\qquad
 B_S S^3/\chi_S\longrightarrow\infty . \tag{2}
$$
原先的多项式下界在所有晚尺度上都有一个发散改进因子。此式本身仍可趋于零。

GHS 使均匀磁化在正实轴凹，故 $m(h)\le 2 P(h)/h$，并有 $P(C_0h)\le C_0^2 P(h)$。于是 $m(C_0 b_R)/b_R\le C K_R\chi_R$。令 $h=b_R$ 代入 (1)：
$$
 \chi_S\ge C_* K_R\chi_R\quad\Longrightarrow\quad
 B_S\ge c\frac{(R/S)^3}{K_R}. \tag{3}
$$
常数 $C_*$ 选择使括号内第一项至少为二，最后用 $b_S^2/b_R^2\asymp R^3\chi_R/(S^3\chi_S)$。

特别地，若所有充分大 $R$ 满足 $K_R\le K<\infty$，则有固定 $L>1,\varepsilon>0$，在 $L$ 进网格上 $B_{L^j}\ge\varepsilon$ 的指标占正下密度。证明取 $A=\max(2,C_*K)$，选择 $L$ 大至 $L^{4/3}>A$。$\chi_{L^n}\ge c L^{4n/3}$，并且滑动红外或固定倍增给出单步比值 $\chi_{L^j}/\chi_{L^{j-1}}\le A_L$，其中可把常数增至 $A_L>A$。若前 $n$ 步中有 $k_n$ 个比值至少为 $A$，则
$$
 (4/3)n\log L-O(1)\le (n-k_n)\log A+k_n\log A_L .
$$
于是 $\liminf k_n/n>0$，这些步的末端由 (3) 给 $B_{L^j}\ge cL^{-3}/K$。由紧性和四阶矩收敛，存在非高斯原场切线。这不预设任何切线无接触，也不要求磁化率全尺度正则变化。所需的晚尺度压力上界尚待证明。

## 归一化谱方差落入哪些物理磁场

令 $u_{S,j}$ 为未归一化 $W_S$ 的正虚零点高度，$\lambda_{S,j}=b_S^2/u_{S,j}^2$。$2\sum_j\lambda_{S,j}=1$。同一乘积的一阶导数在实场 $H>0$ 给出
$$
 2\sum_{u_{S,j}>H}\lambda_{S,j}
 \le 2b_S^2 m_S(H)/H
 \le C\frac{m(C_0H)}{H\chi_S}. \tag{4}
$$
取 $H=b_R$，右端至多 $C\min(b_R^{-1},K_R\chi_R)/\chi_S$。源归一化的因子不可省略：单凭 [跨尺度计数](magnetic-zero.md) 下界中的 $c d^2 S/R$ 个零点，只能付出 $c d^3(R/S)^2\chi_R/\chi_S$ 的方差分数下界，该证书在远隔两尺度时趋零。

结合非高斯切线上无限多有限零点，还能在完全无条件的意义上找到中间谱带。固定 $k$。若 $B_S$ 很小，则前 $k$ 项和至多 $\sqrt{k B_S/12}$。若 $B_S\ge d_k>0$，第 $k+1$ 项由上述无限零点定理及紧性有正下界。因此对任一固定 $k$，充分大 $S$ 上 $2\sum_{j>k}\lambda_{S,j}\ge c_k>0$。因为 $u_{S,j}\le A b_S$ 者至多 $A^2/2$ 个，任意固定 $A>0$ 有
$$
 2\sum_{A b_S<u_{S,j}\le H}\lambda_{S,j}
   \ge c_A-C\frac{m(C_0H)}{H\chi_S}. \tag{5}
$$
举例，取 $H_S=1/\chi_S$，用临界磁化连续性，误差即为 $o(1)$。故对任何给定倍数 $A$，一份严格为正的归一化方差落在 $(A b_S,1/\chi_S]$。这里 $(1/\chi_S)/b_S\asymp(S^3/\chi_S)^{1/2}\to\infty$，而 $1/\chi_S\to0$。$c_A$ 依赖 $A$，不能据此从所有 $A$ 同时取得正的高斯剩余方差。

## 更粗磁场截止下的体积级计数

当 $S\ge C T$ 时，可把 $\gtrsim(S/T)^3$ 个互不相交的平移小窗放进大窗平台。在 $h=C_0 b_T$ 的大窗正场下，每份小窗受到的磁场至少为其自身的 $b_T\psi$，且大窗探针逐点支配其并除以 $C_0$。用 GKS 单调性和方差一 Lee–Yang 乘积 $\partial_t\log\mathbb E e^{t b_T W_T}|_{t=1}\ge 2/3$，求和得 $m_S(h)/h\ge c S^3\chi_T$。按物理零点 $u\le H$ 与 $u>H$ 分拆 $m_S(h)/h=2\sum_j(u_{S,j}^2+h^2)^{-1}$。前一部分至多 $2N_S(H)/h^2$，后一部分由 (4) 至多 $C S^3 m(C_0H)/H$。所以
$$
 S\ge CT,\quad \chi_T\ge C\,m(C_0H)/H
 \quad\Longrightarrow\quad
 N_S(H)\ge c(S/T)^3 . \tag{6}
$$
例如 $H=C/\chi_T$ 无条件支付该门槛。取 $H=b_R$，若 $T\ge C b_R^{-3/4}$，全尺度 $\chi_T\gtrsim T^{4/3}$ 也支付门槛；当 $S\ge CT$ 时有 $N_S(b_R)\gtrsim S^3 b_R^{9/4}$（取 $T$ 为该阈值的固定倍数）。这将计数提升为对大体积成比例的下界，代价是固定物理截止或更大的尺度分离。
