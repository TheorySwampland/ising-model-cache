# 两个原副本的异号域中，两个时间层能留下宏观四点缺口

在精确 $\beta_c$ 的自由盒 $Q_{MR}$ 取独立原自旋 $\sigma^1,\sigma^2$，记 $q_x=\sigma_x^1\sigma_x^2$，$D_\pm=\{q=\pm1\}$，以及 $u=(\sigma^1+\sigma^2)/\sqrt2$、$v=(\sigma^1-\sigma^2)/\sqrt2$。给定全部 $q$ 后，$u$、$v$ 分别是各自域上 $\sqrt2$ 倍的零场自由 Ising 自旋，在域外为零，域内耦合为 $2\beta_c$，两域条件独立。此处的 $u,v$ 分别是旧稿 (21) 的 $a,b$ 乘 $\sqrt2$。[原双副本的条件域律 (21)–(23)](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit/work/fk-fourth-defect.md#a-rotated-replica-connection-criterion)

在两张固定的分离时间层各取一个非负光滑空间探针 $g,h$，都在盒内留有固定宏观余量，非零。切片测试乘 $b_RR$，$b_R$ 始终是[原无限体积磁场的方差归一化](../input/problem.md)。以 $v_i$ 表示抹平后的读数，定义 $m_{ij}(q)=E[v_iv_j\mid q]$，$d^-_{ijkl}(q)=\sum_{ij|kl}m_{ij}m_{kl}-E[v_i v_j v_k v_l\mid q]$，配对和含三项。写 $d^\sigma$ 为同盒同探针的单份原自旋缺口。

在每个充分大的 SQ 半径，令 $h_R$ 为该尺度的二点值，$B_R=\sum_x e^{-|x|^2/(4R^2)}G(x)^2$。有

$$
 E\,d^-_{gghh}\ \ge\ 2\operatorname{Var}m_{gh}
       \ \ge\ c_{g,h,M}\frac{R^3 h_R^2}{B_R}. \tag{1}
$$

若 $p_*<3/2$，在相应的严格记录上，右边有正常数下界。在此子列的进一步无界子列上，能在两层各选**两个互相分离的固定光滑子探针** $A,C$ 与 $B,D$，使

$$
        P_q(d^-_{ABCD}\ge c_1)\ge c_2. \tag{2}
$$

这些结论没有预设原磁场高斯。四盘和两层不随 $q$ 移动。(2) 的模型是从原两份临界自旋抽出的实际异号域；域内温度与原格的区别在接回原交换子时必不可少。

## 由一个体重叠探针控制切片条件二点

零场铁磁域的二点 $m_{ij}$ 随 $D_-$ 增大。全体 $q$ 有 FKG 格条件。事实上，其权重正比于 $Z(D_+)Z(D_-)$。自由零场配分函数除去独立自旋因子后，键集上的对数递增且超模，分别由 GKS 的一阶、二阶键导数得到。顶点并的诱导边集包含两边集的并，顶点交的诱导边集是两边集的交，所以超模性也传给顶点集及其补集，独立自旋因子的乘积恒定。因而 $m_{gg}$ 与 $m_{hh}$ 的协方差非负。

独立原副本的四阶累积量在 $v$ 上为原值的一半。对条件二、四点展开，得到

$$
 E\,d^-_{gghh}
    =\tfrac12 d^\sigma_{gghh}
       +\operatorname{Cov}(m_{gg},m_{hh})+2\operatorname{Var}(m_{gh}).
$$

原缺口由 Lebowitz 不等式非负。这一步延用[重叠域的总累积量分解](../../critical-3d-ising-conformal-limit-phase-2-session-1/work/overlap-balance-20.md)，保留两个预定的分离切片。取固定非负非零体形状 $f$，支撑也在内盒。令

$$
 Y_R=b_R^2R^3\sum_z f(z/R)q_z,\qquad
 F_i(z)=\langle \sigma(i)\sigma_z\rangle_{Q_{MR}},
$$

其中 $\sigma(i)$ 是抹平的原切片探针。展开两个独立副本给

$$
 \operatorname{Cov}(m_{gh},Y_R)
        =-b_R^2R^3\sum_z f(z/R)F_g(z)F_h(z).
$$

在 $f$ 的支撑上，每条磁腿均至少为 $c b_R R^3h_R$，[内盒逐点下界](interior-point-correlation.md)适用于每个切片点。结合 $b_R^2R^6h_R\asymp1$，该协方差的绝对值至少为一个正常数。两个副本独立又给 $\operatorname{Var}Y_R\le C B_R/(R^3h_R^2)$，因为 $E q_zq_w=G_{Q_{MR}}(z,w)^2\le G(z-w)^2$。Cauchy–Schwarz 即得 (1)。一般 SQ 半径的保证至少为 $c/\log(2+R)$，在[严格记录](intact-thermal-bound.md)上费用有界。

## 从重复的切片探针取出四个分离的子探针

固定 $q$ 及四个格点。四点条件缺口逐点非负；在异号域用 GKS 将每项二点积上界为同一条件四点，故缺口至多为条件四点的两倍。再取 $q$ 平均，$v$ 的四点至多为同盒原二点的三个 Wick 积之和，这是上面的副本展开及原 Lebowitz 不等式。

保留原来两层间的宏观时间距离。在两枚同层端点距离至多 $\delta R$ 的事件上，对上述三种 Wick 积求和。当这两枚直接配对时，[切片 SQ 包络](sharp-time-trace.md)在二维平面给归一质量 $C(\delta+R^{-1})^{2-3/2}$；另一个同层对的总积分有界。在另外两个配对中，两条二点都跨越固定时间距离，核在归一化后有界，近点只占 $C(\delta+R^{-1})^2$。相同估计适用于另一层。因此在 (1) 有统一常数的子列，取固定小 $\delta>0$ 就可舍弃两层的全部近点记录，同时保住固定比例的缺口。

将 $g,h$ 各用有限光滑非负分割拆为直径至多 $\delta/8$ 的子探针。凡同层两支撑距离小于 $\delta/2$ 的项，其所有取样点均落在刚估过的坏事件内。余下有限组四探针的缺口和期望有正下界，选择进一步子列可固定一组。条件缺口的二阶矩有统一上界，来自刚才的逐点界、条件 Jensen 与原切片八阶矩界。Paley–Zygmund 得 (2)。条件换源还有

$$
  d^-_{ABCD}(q)=2m_{AB}(q)m_{CD}(q)\,
          P_{D_-,2\beta_c}^{AB,CD}(\text{两条磁腿接通}).
$$

端点按域内各自二点乘探针权选取，零分母时本式两端取零。二点的任意固定阶矩可用条件 Jensen 及原切片矩上界控制，故 (2) 中还能同时要求两条腿的价格均有常数上界，以及该域内实际两源电流的接通率有正常数下界。

对原磁腿，记 $m^+_{ij}=E[u_i u_j\mid q]$。另一个精确等式是 $d^\sigma_{ABCD}=-2\operatorname{Cov}(m^+_{AB},m_{CD})$，按旧稿 (27)，两枚条件二点各因 $\sqrt2$ 的场规范多一倍，原系数八相应成为二；给定 $q$ 后两张域 FK 图独立，故可先对它们各自积分。[四个探针的连接恒等式 (25)–(27)](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit/work/fk-fourth-defect.md#a-rotated-replica-connection-criterion)上面的常数下界控制同一域的四点以及该域二点的波动。将它传给相反两域二点的协方差仍缺一个比较。整个原图自由盒取任一固定宽高比 $M$ 均可，先定 $R$ 再增大外盒也保留 (1) 所用的原磁腿下界。

[八自旋自由立方的精确枚举](../script/disagreement_slice_check.py)用 $\tanh\beta=2/9$ 的整数 Boltzmann 权，核对两个恒等式及 (1) 的重叠投影步骤。两层各取四点均值时，原缺口为 $.02433$，域缺口均值为 $.08407$，重叠投影单独支付 $.03867$。
