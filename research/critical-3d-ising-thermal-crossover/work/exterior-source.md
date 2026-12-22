# 只给盒外自旋加场的三次响应

设 $S$ 是不含原点的一组有限格点。仍在原零场自由态，定义
$$
 v_S=\sum_{x\in S}G(0,x),\qquad D_S=\sum_{x,y,z\in S}[-u_4(0,x,y,z)].
$$
令 $b_S$ 为把 $S$ 的自旋全钉成正后原点的磁化。在任何有限自由图及高温无限自由态上，
$$
                       D_S b_S^2\ge\tfrac32 v_S^3 .                   \tag{1}
$$
这是三个外端均落在 $S$ 中的原零场四点质量。对任何有限个不交集合 $S_i$ 同时使用 (1)，其三元组互不重叠，可把各下界直接相加。[原单截止比较用整窗四阶矩](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/wired-cutoff-certificate.md)

## 单站读数的正测度

在有限图中只在 $S$ 上加共同场 $w$，记 $m_S(w)=\langle\sigma_0\rangle_{w1_S}$。对 $\mathrm{Re}\,w>0$，$m_S$ 解析且实部非负。为说明这一点，先给所有非原点自旋加正偏移 $\delta$，保留 $S$ 的附加场 $w$。将原点场 $v$ 单列后配分函数为 $a(w)e^v+b(w)e^{-v}$。多元 Lee–Yang 定理保证它在 $|e^{-2v}|<1$ 无零点，且 $a(w)\ne0$（把原点钉成正，邻点增加非负场后仍适用定理）。于是 $|b/a|\le1$。取 $v=\delta$，$m=(1-e^{-2\delta}b/a)/(1+e^{-2\delta}b/a)$ 的实部非负。令 $\delta\downarrow0$，由 Hurwitz 定理，沿 $w$ 的配分函数在右半平面仍无零点，因它在正实轴严格正。实部界随之保留。[多元 Lee–Yang 定理与 polydisc 表述](https://www.unige.ch/~velenik/smbook/Ising_Model.pdf)

对右半平面的正实部函数用 Herglotz 表示。由磁化在实轴取实值以及自旋翻转对称，边界测度关于虚轴坐标的正负对称，配对后对 $h>0$ 得
$$
 m_S(h)=a_0 h+\int_0^\infty \frac{h}{h^2+y^2}\,d\rho(y),\quad a_0\ge0,\quad \rho\ge0 .
$$
这里配对公式也可由上半平面函数 $i m_S(-i\zeta)$ 的 Herglotz 公式得到，偶测度使常数补偿项相消。有限图磁化在零点附近解析，并在虚轴的这一段取纯虚值，故该段无表示测度；实轴上 $m_S\le1$ 又给 $a_0=0$。微分给 $v_S=\int y^{-2}d\rho$、$D_S=6\int y^{-4}d\rho$，因为两者分别是 $m_S'(0)$ 和 $-m_S'''(0)$。若 $v_S>0$，以 $y^{-2}d\rho/v_S$ 为概率用 Jensen，得
$$
 m_S(h)\ge\frac{v_S h}{1+h^2D_S/(6v_S)} .
$$
随 $h$ 增大，GKS 给 $m_S(h)\uparrow b_S$。取 $h^2=6v_S/D_S$ 即证 (1)；$v_S=0$ 时结论直接成立。单点 $S=\{x\}$ 时，$m_S(h)=G(0,x)\tanh h$、$b_S=v_S=G(0,x)$、$D_S=2G(0,x)$；这也检验了三次微分在重合外端的系数。固定 $S$ 耗尽自由图，零场矩收敛。有限集合上条件全正的概率至少 $2^{-|S|}$（FKG），故条件磁化亦收敛到原无限态的条件读数。

## 送回热侧振幅

令 $b_\beta(R)$ 表示 $Q_R$ 所有外邻点钉正时的中心磁化。若 $S\subset Q_R^c$，由域 Markov 与加边界支配，$b_S\le b_\beta(R)$。取 $S=Q_T\setminus Q_R$ 并使 $T\to\infty$，零场 $-u_4\ge0$ 保证收敛；同样可保留有限 $T$。记 $v(R)=\sum_{x\in Q_R}G_\beta(0,x)$，便有
$$
 \sum_{x,y,z\notin Q_R}[-u_4(0,x,y,z)]
 \ \ge\ \frac{3[\chi-v(R)]^3}{2 b_\beta(R)^2},\qquad
 A\ge\frac32\left(1-\frac{v(R)}\chi\right)^3
             \left(\frac{\chi h_0}{b_\beta(R)}\right)^2 .             \tag{2}
$$
因此在一列温度上，只要某个半径保留固定比例的盒外磁化率且 $b_\beta(R)\lesssim\chi h_0$，就由原稿的比较得到精确临界分离磁窗的正四阶缺口。反过来，若 $A\to0$，则在每个满足 $v(R)\le\theta\chi$ 的半径（固定 $\theta<1$）都有 $b_\beta(R)/(\chi h_0)\gtrsim_\theta A^{-1/2}$。

更局部地，对两两不交的有限壳 $S_i\subset Q_{R_i}^c$，令 $p_i=v_{S_i}/\chi$。保留同一张图上的各份响应，得到
$$
              A\ge\tfrac32\sum_i p_i^3
                           [\chi h_0/b_{S_i}]^2 .
$$
薄壳只承载 $p_i$ 份磁化率时，右端要付三次方。现有 $p_*=3/2$ 下的临界加边界幂次估计容许慢变损失，尚不能让此和沿一列保持正值。可直接在承担磁化率的高温壳估计 $b_{S_i}$，并与[冻结根簇检验](cluster-mass.md)的自由单臂区分。[既有加边界估计 (1)–(2)](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/boundary-marginal.md) · [原热侧到临界的空间截取](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/thermal-four-point.md)
