# 正边界单臂在严格记录回返上的代价

在三维临界、零场、无限体积自由态中，记 $h_j$ 为边长 $R_j=2^j$ 的立方平均自旋的方差，$d_j$ 为该平均自身方差归一后的负四阶累积量。写 $x_j=3j/2+\log_2h_j$、$y_j=\log_2d_j$、$p_*=\liminf_j(-\log_2h_j)/j$、$\alpha=3/2-p_*$。以下关于全高斯反设的推论沿用严格平方历史上的四腿体积界及其待独立复核的证明状态。可以用一次长回返的长度衡量单臂与体磁化之间容许的差距。[原记录式 (2)–(5b)](../../critical-3d-ising-lorentzian/work/strict-record-gap-drift.md) · [严格历史及前缀占比](susceptibility-record.md)

## 同端的单臂和四点

固定 $0<\delta<\alpha$。记 $G_\delta$ 为 $x_j-\delta j$ 的前缀最大时标，对于相邻的 $t<s$ 写 $L=s-t$、$\Delta x=x_s-x_t$。有 $\delta L\le\Delta x\le\delta L+C$。令 $M_j=m^+(\lfloor\rho 2^j\rfloor)$，其中 $m^+(r)$ 为同耦合、同零场的正边界盒中心磁化。$\rho>0$ 固定得足够小，只依赖 $\delta$ 及盒窗。每个充分大的 $j\in G_\delta$ 都有

$$
       d_j\,M_j^2/h_j\ge c_\delta>0.                                      \tag{1}
$$

确实，$h_j\asymp\chi_{R_j}/R_j^3$ 和严格历史使 $\chi_{\lfloor\rho R_j\rfloor}/\chi_{R_j}\le C\rho^{3/2+\delta}$。在 Atlas 的单截断证书中直接取精确立方指标作有限支撑源，$V/W^2=h_j$，$q\le C\chi_{\lfloor\rho R_j\rfloor}/\chi_{R_j}\le1/2$。这在原无限自由态上给 (1)。同盒的远端钉正推导也可给这个估计。[有限支撑源的接线证书](../../../../../research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/wired-cutoff-certificate.md) · [硬端式 (1)–(3)](hard-endpoint.md)

定义 $E_j=\log_2(M_j^2/h_j)$、$S_j=E_j+y_j$ 及 $A_{t,s}=\log_2(M_t/M_s)$。$E_j$ 只用边界单臂与体方差，$S_j$ 记录 (1) 的实际松弛量。正边界的区域单调性给 $A_{t,s}\ge0$，(1) 给 $S_j\ge-O_\delta(1)$。在同一记录对上直接相减，有

$$
 y_t-y_s=\tfrac32 L-\Delta x-2A_{t,s}+S_t-S_s,
 \qquad y_t-y_s\le E_s+C_\delta .                                      \tag{2}
$$

后一式用 $y_t\le\log_2 2$。原四源的跨尺度界还给 $y_t-y_s\le3L/2-\Delta x+C_\delta$，故两项上盖可逐段取小。

在 $1<p_*<3/2$ 的全高斯反设下，选达到 $x_N/N\to\alpha$ 的记录前缀。原记录式 (5b) 给一列相邻记录，其 $L\to\infty$ 且 $(y_t-y_s)/L\ge\kappa_\delta-o(1)$，其中

$$
 \kappa_\delta=\frac{2\alpha(1/2-\delta)}{1/2-\alpha}-2\delta
 =\frac{\alpha-\delta}{1/2-\alpha}>0 .
$$

因此同一列同时满足

$$
 \frac{E_s}{L}\ge\kappa_\delta-o(1),\qquad
 \frac{2A_{t,s}-(S_t-S_s)}{L}
       \le\tfrac32-\delta-\kappa_\delta+o(1).                           \tag{3}
$$

例如，只须在一列达到 $\alpha$ 的完整记录前缀上，对其中所有充分长的相邻记录统一取得 $E_s/L\le\kappa_\delta-\varepsilon$，其中 $\varepsilon>0$ 固定，即可推出非高斯子列。所容许的比例 $M_s/\sqrt{h_s}$ 可以随间距按 $2^{(\kappa_\delta-\varepsilon)L/2}$ 增长。另一检验是给上述长段的 $2A_{t,s}-(S_t-S_s)$ 一个严格超过 (3) 的下界。取 $p_*=6/5$ 时，$\kappa_\delta=3/2-5\delta$，第二个门槛恰为 $4\delta$。若真单臂在长回返上平均每层至少衰减 $\eta$ 个二进单位，则全高斯迫使式 (3) 的同一列出现 $S_t-S_s\ge(2\eta-4\delta-o(1))L$。只测两点及边界磁化时，还可用 $S_t-S_s\le E_t+C_\delta$ 检验该门槛。

也可按前缀合计代价。取原稿 (5a) 所用的极限，记 $b$ 为长度超过 $m$ 的相邻记录段的总长度占比在先送 $N\to\infty$、再送 $m\to\infty$ 后的极限。沿同一列前缀，全高斯必有

$$
 \liminf_{m\to\infty}\liminf_N\frac1N
 \sum_{\substack{t<s\text{ 相邻于 }G_\delta\\ L>m,\ s\le N}}
       \min\left\{E_s,\,\tfrac32 L-\Delta x\right\}
     \ \ge\ 2\alpha-2\delta b .                                        \tag{4}
$$

每项略去的常数之和至多 $O_\delta(N/m)$。式 (4) 允许个别回返承担全部原四源上盖，只要求其余回返确实省下足够的总额。[长段的有号总亏损 (5a)](../../critical-3d-ising-lorentzian/work/strict-record-gap-drift.md)

## 一个原自由 FK 检验

用同一临界无限自由 FK 律。从立方中取所有满足 $R_j/2\le |u-v|_\infty\le3R_j/4$ 的有序点对，所占比例有正常数下界。$H_u$ 表示 $u$ 在它自己的小盒内连到半径 $r=\lfloor\rho R_j\rfloor$ 的正边界所用钉扎层，$\pi_j=\mathbb P(H_u)$。若所用正边界固定在外邻层，小盒事件取首次抵达该外邻层。原自由律受把该层接线的律支配，故 $\pi_j\le M_j$。取 $\rho<1/8$ 后，$u\leftrightarrow v$ 蕴含 $H_u\cap H_v$。记 $\theta_j$ 为这些点对的 $\mathbb P(u\leftrightarrow v\mid H_u\cap H_v)$ 的算术平均。FKG 给每一对 $\mathbb P(H_u\cap H_v)\ge\pi_j^2$。对连接概率求和并用 Edwards–Sokal 恒等式，有

$$
 h_j\ge c\,\pi_j^2\theta_j,\qquad
 E_j\le 2\log_2(M_j/\pi_j)+\log_2(1/\theta_j)+O(1).                   \tag{5}
$$

这给出弱于固定概率重接的几何输入。在 (3) 的检验中，若能沿相应前缀的全部充分长回返，把同一右端上自由臂与接线臂的对数差的两倍、加上两条自由臂的条件同簇费用，控制在 $(\kappa_\delta-\varepsilon)L$ 以下，已足以闭合。式 (4) 也可直接代入该几何上盖。单个环带中的臂延伸率只涉及 $M_t/M_s$。接线改为自由和两条臂实际重接的费用由 (5) 分别计量。[FK 的边界单调性、正关联及其与自旋的耦合，§2](https://link.springer.com/article/10.1007/s00220-019-03633-y)

## 倍径衰减和全程指数的标量反例

对任意 $p_0\in[6/5,3/2)$，取原长间距稿的正 Yukawa 磁核、四槽星形核及其宽源尺度数。其理想序列 $h^0,d^0$ 与实际积分 $h,d$ 各自相差固定倍数。记 $P=p_0/(2-p_0)$。第 $k$ 个周期先有长 $H_k=k^2/P+O(k)$ 的高衰减段，磁指数 $P$，随后 $k^2$ 层的磁指数为一。高段上 $y^0=\log_2d^0$ 总下降 $k^2+1$，且除最初 $k$ 层外其每层下降率为 $P+O(k^{-2})$，低段每层上升一。周期末峰高逐次下降一。故 $j\asymp k^3$，完整周期相对斜率 $p_0$ 的磁误差为 $O(k)$，当前半周期的误差为 $O(k^2)$。特别地，

$$
 |\log_2h_j+p_0j|+|\log_2 d_j|=O((1+j)^{2/3}),\qquad d_j\longrightarrow0.
$$

给这些读数配上标量单臂
$$
 M_j=\min\{1,2^{-p_0j/2+D(1+j)^{2/3}}\}.
$$
取充分大的固定 $D$。它单调非增，在相邻大尺度的对数衰减率趋向 $p_0/2$，从而对任意 $\eta<p_0/2$ 有 $M_s/M_t\le2^{-\eta(s-t)}$ 对所有充分大的 $t<s$ 成立。它满足 (1)，因为 $2D(1+j)^{2/3}$ 足以覆盖上式两个误差，且有限初项可由常数吸收。它还有 $E_j=O(j^{2/3})=o(j)$。把尺度下移固定倍数 $\rho$ 只改变有界的对数项。

以 $t$ 为高段开始处的记录，$s$ 为越过高段后的首次回返。理想序列在高段相对 $x_j^0-\delta j$ 的下降率是 $P-3/2+\delta$，低段回升率是 $1/2-\delta$，全周期净增长为正。故返回前所用的低段长度为 $K_k=(P-3/2+\delta)H_k/(1/2-\delta)+O(1)$。两个真实记录时刻相对于理想端点各只差 $O_\delta(1)$，因为 $x-x^0$ 有界而两侧斜率都严格偏离零。于是 $L=H_k+K_k+O_\delta(1)\asymp j^{2/3}$，并且
$$
 \frac{y_t-y_s}{L}
 =\frac{PH_k-K_k+O_\delta(k)}{H_k+K_k+O_\delta(1)}
 \longrightarrow
 \frac{(3-P)/2-(P+1)\delta}{P-1}
 =\kappa_\delta ,\qquad \alpha=3/2-p_0 .
$$

这样，任一固定倍率上的单臂都能按匹配的指数衰减，同时记录对上的四点损失仍可达到 (5b)。正核给出相对尺度比较，所配的 $M_j$ 是检验这些标量前提的数列。构造未给出原三维 Ising 的边界律或 FK 重接概率。原模型可在同一回返的右端压低 (5) 的总费用，或直接证明两端的松弛量下降小于实际臂衰减所留下的余量。[正核构造与实际体积分 (6)–(7)](../../critical-3d-ising-lorentzian/work/strict-record-gap-drift.md)

在 $p_*=3/2$ 处 $\alpha=0$，这一严格记录论证失去正门槛。此时已有单截断证书仍可直接使用沿匹配子列有界的 $M_j/\sqrt{h_j}$。例如标量 $h_j=2^{-3j/2}$、$d_j=(1+j)^{-1}$、$M_j=2^{-3j/4}\sqrt{1+j}$ 同时给 (1) 取等、倍径衰减率趋向 $3/4$ 和归一比例发散，说明仅匹配幂指数在该端点仍允许 $d_j\to0$。
