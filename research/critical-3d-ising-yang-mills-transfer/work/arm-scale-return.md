# 正边界单臂在严格记录回返上的代价

在三维临界、零场、无限体积自由态中，记 $h_j$ 为边长 $R_j=2^j$ 的立方平均自旋的方差，$d_j$ 为该平均自身方差归一后的负四阶累积量。写 $x_j=3j/2+\log_2h_j$、$y_j=\log_2d_j$、$p_*=\liminf_j(-\log_2h_j)/j$、$\alpha=3/2-p_*$。以下关于全高斯反设的推论沿用严格平方历史上的四腿体积界及其待独立复核的证明状态。可以用一次长回返的长度衡量单臂与体磁化之间容许的差距。[原记录式 (2)–(5b)](../../critical-3d-ising-lorentzian/work/strict-record-gap-drift.md) · [严格历史及前缀占比](susceptibility-record.md)

## 同端的单臂和四点

固定 $0<\delta<\alpha$。记 $G_\delta$ 为 $x_j-\delta j$ 的前缀最大时标，对于相邻的 $t<s$ 写 $L=s-t$、$\Delta x=x_s-x_t$。有 $\delta L\le\Delta x\le\delta L+C$。令 $M_j=m^+(\lfloor\rho 2^j\rfloor)$，其中 $m^+(r)$ 为同耦合、同零场的正边界盒中心磁化。$\rho>0$ 固定得足够小，只依赖 $\delta$ 及盒窗。每个充分大的 $j\in G_\delta$ 都有

$$
       d_j\,M_j^2/h_j\ge c_\delta>0.                                      \tag{1}
$$

确实，$h_j\asymp\chi_{R_j}/R_j^3$ 和严格历史使 $\chi_{\lfloor\rho R_j\rfloor}/\chi_{R_j}\le C\rho^{3/2+\delta}$。在 Atlas 的单截断证书中直接取精确立方指标作有限支撑源，$V/W^2=h_j$，$q\le C\chi_{\lfloor\rho R_j\rfloor}/\chi_{R_j}\le1/2$。这在原无限自由态上给 (1)。同盒的远端钉正推导也可给这个估计。[有限支撑源的接线证书](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/wired-cutoff-certificate.md) · [硬端式 (1)–(3)](hard-endpoint.md)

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

## 到下一次长回返的窗口占比

固定任意一列达到 $x_N/N\to\alpha>0$ 的原前缀。给定 $0<\delta<\alpha$，令 $N_\delta$ 为 $N$ 以前最后的 $\delta$ 记录。由 $x_{N_\delta}-\delta N_\delta\ge x_N-\delta N$ 和 $x_n/n\le\alpha+o(1)$，有 $N_\delta/N\to1$。因此可在原来选定的同一列 $N$ 上同时附加可数个 $\delta\downarrow0$ 的记录指示，再抽取一次联合平稳经验极限。在 $[0,N_\delta)$ 中拿出全部长度 $L>m$ 的相邻记录段，称为长回返。剩下的极大连续区间记为 $I=[a,b)$，包括可能的首、尾区间。对 $j\in I$ 写 $r(j)=b-j$，即从 $j$ 到下一长回返起点的剩余步数，前缀的末段截到 $N_\delta$。这些端点均从原两点序列取得。[共同平稳测度中的长短间距](covariance-spectrum.md)

取单一固定小二幂 $\rho=2^{-k_0}$ 对所有上述 $\delta$ 使用。称时刻 $j$ 可用，如果立方指标源的实际单截断量 $q_j=\chi_{\lfloor\rho R_j\rfloor}/(R_j^3 h_j)\le1/2$。每个充分大的记录都可用，且任何可用时刻都满足 (1)，这里常数可统一。确实有 $q_j\le C2^{-3k_0/2-(x_j-x_{j-k_0})}$，故选 $C2^{-3k_0/2}\le1/2$ 即可。在一个任意时刻也可用这个实测的 $q_j$ 判定。

以下固定 $\delta$，$\mathcal L$ 表示沿上述共同子列先取 $\limsup_N$、再取 $\limsup_{m\to\infty}$。记 $b_\delta$ 为长回返长度占比在这两次极限下的值。令
$$
 D_{\alpha,\delta}=1-2\alpha-(1-2\delta)b_\delta,\qquad
 \frac{2\alpha}{3/2+\delta}\le b_\delta
       \le\frac{1/2-\alpha}{1/2-\delta}.
$$
全高斯时，对每个 $0<\eta<1$ 有
$$
 \mathcal L\frac1N\#\{j\in\textstyle\bigcup I:q_j\le1/2,\ E_j<(1-\eta)r(j)\}
     \ \le\ \frac{D_{\alpha,\delta}}{\eta},\qquad
 \mathcal L\frac1N\#\{j\in\textstyle\bigcup I:q_j>1/2\}
     \ \le\ D_{\alpha,\delta}.                                        \tag{6}
$$

为证，在每个 $I$ 内可自适应地选至多一个子区间 $J\subset I$，也允许空集。$z=2x-y$ 的增量有统一上界和下界。以宽 $k$ 的未来滑动平均 $v_j^{(k)}=(z_{j+k}-z_j)/k$ 代替 $\Delta z$，每个 $J$ 的边界误差为 $O(k)$。这样的 $J$ 至多 $1+N/m$ 个，故
$$
 \frac1N\sum_J [\Delta z(J)]_+
 \le\frac1N\sum_{j\in\bigcup I}[v_j^{(k)}]_+
          +O(k/m+k/N).
$$
取 $\mathcal L$ 后右端只剩 $\int[v^{(k)}]_+\,d\lambda_\delta$。这里 $\lambda_\delta$ 是记录密度为正的遍历分量的总和，识别该事件仅需先对固定 $m$ 保留短段指示，再送 $m\to\infty$。在这些分量上平均 $\Delta z\le0$。由遍历定理和有界收敛再送 $k\to\infty$，上式左端为零。这一步控制了按整段取正部后的总和，因而容许根据单臂读数选段。

令 $e_j=1/2-(x_{j+1}-x_j)$。滑动红外上盖给 $[e_j]_-\to0$，其中 $[v]_-=[-v]_+$。短段总长度占 $1-b_\delta$、其 $\Delta x$ 总和除 $N$ 为 $\alpha-\delta b_\delta$，故 $2\sum_{\bigcup I}[e_j]_+/N$ 的上述极限为 $D_{\alpha,\delta}$。在每个含有式 (6) 左端所计时刻的 $I$，取最早的一个 $j$，选 $J=[j,b)$。端点 $b$ 的 $y_b$ 有统一上界，$j$ 可用给 $-y_j\le E_j+C$，所以
$$
       r(j)-E_j\le2\sum_{i\in J}[e_i]_+
                         +[\Delta z(J)]_+ +C .
$$
每个这样的 $J$ 覆盖 $I$ 中所有被计时刻，且 $r(j)-E_j>\eta|J|$。区间互不相交，求和即证第一式。至于第二式，除去每个 $I$ 最初 $k_0$ 个时刻，$q_j>1/2$ 迫使 $x_j-x_{j-k_0}<0$，故过去 $k_0$ 步的 $[e]_+$ 之和大于 $k_0/2$。每一步至多被计 $k_0$ 次，得所示上盖。

式 (6) 也给费用积分。记 $[v]_0^1=\min(1,[v]_+)$，$W_j=[1-E_j/r(j)]_0^1$。对可用的短段时刻，按 $0<\eta<1$ 积分 (6) 的第一式，得到
$$
 \mathcal L\frac1N\sum_{j\in\bigcup I,\ q_j\le1/2}W_j
 \ \le\ D_{\alpha,\delta}\big(1+\log(1/D_{\alpha,\delta})\big)
 \quad (0<D_{\alpha,\delta}\le1).                                     \tag{7}
$$
右端的对数取自然底，$D=0$ 时连续取零。此处对有界的超水平占比先后使用上极限形式的 Fatou 引理，并以 $\min(1,D/\eta)$ 积分。式 (5) 的几何费用加上同一个固定常数后亦可代替 $E_j$，其对应的节省只会变小。

在 $p_*=6/5$ 有 $D_{\alpha,\delta}\le 8\delta/[5(3/2+\delta)]$。送 $\delta\downarrow0$ 时短段总长度占 $3/5$。这些短段在任意固定的前后倍率窗内，协方差偏离归一库仑点的比例趋零。因此对每个固定 $\eta$，有占整个前缀 $3/5-o(1)$ 的真实时刻同时拥有可用的单臂截断、给定精度的库仑窗和 $E_j\ge(1-\eta)r(j)$。任意一份固定正的时间比例，若在同一短段串中用原 FK 判据省下 $\eta r(j)$，便与 (6) 抵触。一般的 $6/5\le p_*<3/2$ 有 $\limsup_{\delta\downarrow0}D_{\alpha,\delta}\le (10/3)(p_*-6/5)$，可用时刻取得该比例节省所需超过的全前缀占比为 $10(p_*-6/5)/(3\eta)$。这些检验按 $N,m,\delta$ 的次序读数。若只给一列随 $N$ 任意选取的 $m_N$，需要另证它实现相应极限。[库仑等号及同列的两份质量](covariance-spectrum.md)

还可在单个长回返 $[t_i,s_i)$ 的右端同时比较两侧。令 $I_i=[s_i,b_i)$ 为其后的短段串，长度可以为零。将证明中 $J$ 取为全部这些 $I_i$，并用 (4) 计另一侧，有
$$
 \mathcal L\frac1N\sum_i
   [\max\{(3/2-\delta)(s_i-t_i),\,|I_i|\}-E_{s_i}]_+
 \ \le\ (3/2+\delta)b_\delta-2\alpha+D_{\alpha,\delta}.               \tag{8}
$$
式 (4) 对应的单侧正部上界为 $(3/2+\delta)b_\delta-2\alpha$，用到了每一长段 $\Delta x=\delta L+O(1)$。另一侧的上界来自 $|I_i|-E_{s_i}\le2\sum_{I_i}[e_j]_++[\Delta z(I_i)]_++C$，空段可并入固定常数。两个长度共用同一端点，故 (8) 取较大者。$p_*=6/5$ 时第一项节省预算至多 $4\delta/[5(1/2-\delta)]$，两项随 $\delta\downarrow0$ 都消失。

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

在 $p_0=6/5$ 可以直接检查 (6) 中剩余长度的系数。给同一组正核读数重新配一条单臂 $M_j=\min\{1,\sqrt{h_j^0/d_j^0}\}$。原构造的磁斜率 $p$ 和四点斜率 $\gamma$ 满足 $p+\gamma\ge0$，所以 $M_j$ 单调，且 $\log_2(M_0/M_N)/N\to3/5$。在长回返以后的低衰减段，下一长回返的起点在周期末 $J_{k+1}+O_\delta(1)$。低段相对记录线的正斜率使这里其余所有间隔都有统一上盖。于是对该段的短串中心，
$$
 E_j=-y_j^0+O(1)=r(j)+k+O_\delta(1).
$$
去掉距低段两端不超过 $k^{3/2}$ 的位置，仅损失 $o(k^2)$ 个中心，余处 $E_j/r(j)\to1$。此处的实际局部磁核也趋于库仑核，因为在低段中 $2^j h_j^0$ 恒定，其内部的 Yukawa 质量增量为零。对深在内部的中心，较大质量的贡献指数小，较小质量的指数截止在任意固定倍率窗内趋一。所有低段总占比趋 $3/5$，其中为收回上一个高段而消耗的比例在 $\delta\downarrow0$ 时趋零。原臂的总对数变差可以全部得到这个匹配的全程指数，而窗口上仍无正比例节省。原两点数值在同一例中还给 $G(R/4)\chi_R=R^{3-2p_0+o(1)}\to\infty$，因此锐性估计 $1\lesssim G(R/4)[\chi_R+R\mathcal H_R]$ 中单是第一项已足够。此项原数值约束也容许上述窗口分配。边界单臂和重接的真实 FK 分布仍是这个标量例以外的输入。[锐性不等式 (8b)](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit/work/boundary-magnetization-bound.md)

在 $p_*=3/2$ 处 $\alpha=0$，这一严格记录论证失去正门槛。此时已有单截断证书仍可直接使用沿匹配子列有界的 $M_j/\sqrt{h_j}$。例如标量 $h_j=2^{-3j/2}$、$d_j=(1+j)^{-1}$、$M_j=2^{-3j/4}\sqrt{1+j}$ 同时给 (1) 取等、倍径衰减率趋向 $3/4$ 和归一比例发散，说明仅匹配幂指数在该端点仍允许 $d_j\to0$。

## 新高区段中保留一半壳质量的温度

记 $c=\beta_c$，$u_R=\chi_R(c)$，$h_R^{\rm bulk}=u_R/R^3$，$H_R=u_R/R^{3/2}$，$\Delta_R(\beta)=\chi_{2R}(\beta)-\chi_R(\beta)$。取任一真实尺度列使 $\Delta_R(c)\ge\gamma u_R$，其中 $\gamma>0$ 固定。这样的步可选在 $H$ 刷新最大值前的最后一步，也在新高区段中占固定正比例。固定 $0<\tau<1$，取使 $\Delta_R(\beta_R)=\tau\Delta_R(c)$ 的最小逆温 $\beta_R$。壳中各偶关联随温度连续单调，零温度参数的壳质量为零，在临界端由下连续，故可这样选。[新高区段的壳占比 (10)](wired-crossing-mass.md) · [原临界温窗](../../critical-3d-ising-free-tangent/work/thermal-window-rigidity.md)

有一个原普通单臂的亚临界端检验。令 $b_\beta(r)$ 为同温全正立方的中心磁化。在上述尺度取一个边长 $LR$ 的立方指标窗，$L=L(\tau,\gamma)$ 为足够大的固定整数，$d_c^{(L)}(R)$ 为临界原无限自由态中该窗自身方差归一的负四点。则
$$
        d_c^{(L)}(R)\ \ge\ c_{\tau,\gamma}\,
             \frac{h_R^{\rm bulk}}{b_{\beta_R}(R)^2},
        \qquad (c-\beta_R)u_R\longrightarrow\infty .                   \tag{9}
$$
后一结论沿用仓内真实热窗刚性的证明状态，适用于其覆盖的剩余 $p_*\ge6/5$ 分支。对任何固定 $T$，$\beta\in[c-T/u_R,c]$ 时 $\Delta_R(c)-\Delta_R(\beta)=o(u_R)$，所以保留固定分数的端点最终在该窗以外。由固定亚临界易感率有限及 $u_R\to\infty$ 亦有 $\beta_R\to c$。

为证第一式，记 $W=(LR)^3$，$V_\beta$ 为该立方自旋和在无限自由态的方差。位移 $z\in Q_{2R}$ 的立方重叠权至少 $1-C/L$，故
$$
  V_{\beta_R}/W\ge(1-C/L)\chi_{2R}(\beta_R)
             \ge \chi_R(\beta_R)+(\tau\gamma/2)u_R .
$$
这里 $\chi_{2R}(\beta_R)\le C_0u_R$，固定 $L$ 可让重叠损失小于 $(\tau\gamma/2)u_R$。还有 $V_{\beta_R}\ge c_{\tau,\gamma}Wu_R$ 及 $V_c\le C_LWu_R$。单截断证书在该温度、截断半径恰取 $R$，于是 $W\chi_R(\beta_R)/V_{\beta_R}\le1-\epsilon_{\tau,\gamma}$。这给亚临界端的四点缺口至少 $c_{\tau,\gamma}V_{\beta_R}/[W^2 b_{\beta_R}(R)^2]$。把未归一的负四点用原模型的增耦合单调性传到临界，再除以 $V_c^2$ 即得 (9)。固定立方指标窗的正缺口可由负四点核的非负性传给覆盖它的固定光滑磁源。[有限源单截断证书](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/wired-cutoff-certificate.md) · [负四点的增键比较](free-box-transfer.md)

因此在这些原新高步上，只须以临界 $h_R^{\rm bulk}$ 为单位上盖亚临界端单臂。若选用一段保留分数 $[\tau_0,\tau_1]\subset(0,1)$，$L$ 及下界常数均可按 $\tau_0$ 统一。任取这段中实测单臂最小的温度，或对保留分数按任意概率平均 (9) 中的 $h_R^{\rm bulk}/b_\beta(R)^2$，都针对同一临界四点。亚临界端是否已有有界的单臂比例，仍是原模型的一项估计。

半壳温度还有一个不含对数损失的长度下盖。令 $q_\beta(k)=G_\beta(ke_1)$，$\xi_{\rm ax}(\beta)^{-1}=-\lim_{k\to\infty}k^{-1}\log q_\beta(k)$。真实轴向转移谱的 Laplace 表示给 $q_\beta(R)\le q_\beta(\lfloor R/2\rfloor)\exp[-(R-\lfloor R/2\rfloor)/\xi_{\rm ax}(\beta)]$。MMS 和临界体内平均使 $q_\beta(\lfloor R/2\rfloor)\le C h_R^{\rm bulk}$，壳内各点又由 $q_\beta(R)$ 上盖。因而
$$
 \frac{\Delta_R(\beta)}{u_R}\le C\exp[-R/(2\xi_{\rm ax}(\beta))].
                                                                    \tag{9a}
$$
凡保有 $\tau\gamma u_R$ 真壳质量，均有 $\xi_{\rm ax}(\beta)\ge c_{\tau,\gamma}R$。在半径 $\lfloor R/2\rfloor$ 的轴向谱权中，至少固定正份额来自质量 $\le C_{\tau,\gamma}/R$ 的模式，因为再走 $R-\lfloor R/2\rfloor$ 步的期望衰减因子仍至少为 $c_{\tau,\gamma}$。所以用 $\xi_{\rm ax}\ll R$ 直接屏蔽两壁的那个温度自身不能提供上述壳磁权。两温度界面法正好在同一图中连接持有热屏蔽和持有磁信号的两个不同端点。[原轴向转移谱](covariance-spectrum.md) · [两温度的配分比](annular-wall-budget.md#两个实际温度的一次界面比较)

## 自由柱中按原磁通逐层选择切面

同一壳质量也能直接供给自由侧壁柱。固定 $\tau,\gamma$ 如上，$\beta$ 可取 $\beta_R$ 或 $[\beta_R,c]$ 中任意温度。选择横截面 $\Gamma_R$ 边长 $2MR+O(1)$ 的方柱，供给磁源的整根自由柱纵向长也为 $2MR+O(1)$，$M=M(\tau,\gamma)$ 足够大且固定。将两枚小的固定光滑非负体源的正平台放在柱轴中央的 $-R/8$ 与 $R/8$ 附近，支撑在相应侧，所有跨平台的位移 $\ell^1$ 长小于 $R$。取中央高度 $\asymp R$ 的一个无源子柱，它的两端都在平台之间，侧壁是原供给柱的自由边，没有侧向绕路。

在此温度，MMS 与 $\Delta_R(\beta)\ge\tau\gamma u_R$ 给 $G_\beta(Re_1)\ge c\tau\gamma h_R^{\rm bulk}$。两平台间全格的每条磁腿均至少有此值。供给自由柱六面镜像的每站对费用由 $Cq_c(c_0MR)\le C h_R^{\rm bulk}/M$ 支付，$q_c(s)=G_c(\lfloor s\rfloor e_1)$。所以该有限自由柱内的真实跨窗磁权至少 $c_{\tau,\gamma}R^3u_R$。多源的物理不交路都须穿越中央子柱，给其外部自旋后，只需对子柱两端取全接线支配，四面侧壁继续自由。同一个无实开路事件在这个子柱中的概率为 $e^{-I_{\rm cyl}(\beta)}$，$I_{\rm cyl}=\log(Z_{++}/Z_{+-})$。有限图多源尾界与未归一负四点的增键单调性给临界固定宽磁源的缺口
$$
                   d_c(R)\ge \frac{c_{\tau,\gamma}}{1+I_{\rm cyl}(\beta)}.
                                                                         \tag{10}
$$
固定的原非负光滑宽源可一次盖住这两枚磁源和式 (9) 的立方，并用其自身临界方差归一。这里同时固定 $M$ 和所有宏观尺寸后再放大格柱。[六面镜像与滑动红外](../../critical-3d-ising-lorentzian/work/free-cylinder-variance.md) · [无源区域的多源支配与无路事件 (1)–(6)](wired-crossing-mass.md)

在中央子柱的两端侧分别取一个厚 $n\asymp R$ 的区段，它们的两个出口之间仍隔有 $c_1R$ 的无源带。两侧关于中面对称。给一侧编号，从自由出口 $0$ 走至钉正端 $n$。任选 $0\le v_1<\cdots<v_l\le n/2$，$u_1=0$，$u_i=v_{i-1}+1$，也容许不切。定义只用无场自由膜的非负矩阵
$$
 A_i(x,y)=\beta\,G^{\rm f}_{\Gamma_R\times[0,v_i],\beta}
                      ((x,u_i),(y,v_i)),\qquad
 P_R(\beta)=\inf_{(v_i)}
       \frac{{\bf1}^{\mathsf T}A_1\cdots A_l{\bf1}}{|\Gamma_R|}.
                                                                         \tag{11}
$$
空乘积的面平均为一。逐次在 $\Gamma_R\times[0,v_i]$ 上作 Simon–Lieb 切割，跨出该域只有 $v_i$ 层向前的法向键。第 $i$ 步的根刚好在 $u_i$ 层，切内的磁腿由 $A_i$ 计，切外的剩余磁腿仍在整个原半柱中，故可以再切。只有最后一次使用剩余根到硬端的距离 $\ge n/2-O(1)$，将该处磁化上盖为 $b_\beta(\lfloor c_2R\rfloor)$。出口删去同层其它站时，只会减少每次切内的两点。于是 (8) 型的两个单侧自由出口各自的面平均都至多为 $C b_\beta(\lfloor c_2R\rfloor)P_R(\beta)$。[两壁的两张真实出口，式 (8)](hard-face-pressure.md#同一立方环带上的两张自由出口)

令
$$
 Z_R(\beta)=\frac{b_\beta(\lfloor c_2R\rfloor)^2}{h_R^{\rm bulk}},\qquad
 U_R(\beta)=\frac{u_R}{R}P_R(\beta).
$$
使用同一中央子柱的单侧或双侧线性化。单侧另一个硬端的磁化由 $b_\beta(\lfloor c_2R\rfloor)$ 上盖。双侧间的跨面自由二点由 $q_c(c_1R)\le C h_R^{\rm bulk}$ 上盖，两个面分别有 $O_M(R^2)$ 个站。因而
$$
 I_{\rm cyl}(\beta)\le C_{\tau,\gamma}Z_R(\beta)
                           \min\{U_R(\beta),U_R(\beta)^2\}.             \tag{12}
$$
式 (10)–(12) 允许中央子柱的**两个端侧都享有表面衰减**。当真实单臂比自然体幅度大时，$U_R$ 可以承担其中一部分或全部费用。再结合 (9) 的单臂检验，注意两个普通单臂的半径分别是 $R$ 与 $c_2R$，无需把它们假定成常数倍可比。若全高斯，则在一切保持固定壳质量的上述尺度、温度上，(12) 右端必须发散。

面平均矩阵积可以直接估计角度分布和尺度平均。令 $\nu_1$ 为出口上的均匀概率，$f_i=\nu_i A_i{\bf1}$，$\nu_{i+1}=\nu_i A_i/f_i$。则 (11) 中指定切序的面平均精确等于 $\prod_i f_i$。每一层按前面实际传播到的横坐标分布收费。也可将半径在互相错开的二幂区间内随机选取，取期望后有 $\log P_R\le\sum_i\mathbb E\log f_i$。给定每份选样，所有 $A_i$ 同温、同横截面，末端单臂只用一次。一个足以闭合的实际阈值是 $P_R\le C R/[u_R\sqrt{Z_R}]$（双侧）或 $P_R\le C R/(u_R Z_R)$（单侧）。无需为每个前驱点或每个倍频程建立最坏行和上盖。

对只切一次的简便读数，可放大横面至 $\mathbb Z^2$。令 $T_v(z)$ 是同温、双自由薄膜 $[0,v]\times\mathbb Z^2$ 的相对两面横移 $z$ 的二点，$S(k)$ 是自由半空间同一表面两点在轴向相距 $k$ 的临界二点。法向中面反射的 Cauchy–Schwarz 给 $T_v(z)\le T_v(0)$。沿最大横坐标的中面作同一比较，再将两根同面磁腿各扩到半空间，得 $T_v(z)\le S(|z|_\infty)$。整数站镜面可用条件独立，键中镜面用铁磁反射正性。因此
$$
 P_R(\beta)\le \min\!\left\{1,\ \beta\inf_{1\le v\le n/2}
   \sum_{z\in\mathbb Z^2}\min\{T_v(0),S(|z|_\infty)\}\right\}.           \tag{13}
$$
也可仅对实际横移 $|z|_\infty\le2MR+O(1)$ 求和。$T_v(0)\le q_c(v)\to0$，故若 $\sum_k(1+k)S(k)<\infty$，则此单次传输确实趋零。若 $S(k)\le C(1+k)^{-s}$、$s>2$，按两项交叉处切开平面求和可得更明确的 $P_R\le C\inf_{1\le v\le n/2}T_v(0)^{1-2/s}$。这控制的是实际自由薄膜的相对面传播。要达到 (12) 所需的强度，还须让该单次读数或 (11) 的实际传递积支付 $u_R/R$ 和同温单臂余量。[自由半空间的表面磁核与面反射](surface-flux-history.md) · [临界双自由面的相对二点](../../critical-3d-ising-lorentzian/work/film-seam-purity.md)

还有一个不需事先匹配两种好尺度的占比。对新高区段内**所有**二幂步都按该步自身的壳增量选半壳温度，即取 $\tau=1/2$；临界壳增量在每步均正。记 $B_j=b_{\beta_{2^j}}(2^j)^2/h_{2^j}^{\rm bulk}$。若所有切向都高斯，则对每个固定 $K<\infty$，任何一列上述新高区段 $[t+1,N)$ 均满足
$$
       \limsup\frac{\#\{t<j<N:B_j\le K\}}{N-t-1}\le\frac14 .         \tag{14}
$$
确实在 $B_j\le K$ 上，$g_j=\log_2(u_{2^{j+1}}/u_{2^j})$ 必趋零，否则有某个固定 $\gamma>0$ 的子列，(9) 已给同一个固定探针的正缺口。先前选取的新高区段中 $g_j$ 均值至少为 $3/2$，每步上界是 $2+o(1)$，故至多四分之一的历时可以这样消耗。允许在固定区间 $[\tau_0,\tau_1]\subset(0,1)$ 中逐个尺度选择保留分数。于是即使只知道保留半壳磁质量时的原单臂在整个区段超过四分之一的尺度上达到自然量级，也已充分。

同样，可把 (11) 的自由膜在横向扩到整平面，取相同切序所得标量行和的乘积再取下确界，记作 $P_R^\infty$，含空乘积。此数上盖所有固定横宽 $M$ 的 $P_R$。在 (14) 中将 $B_j$ 换成 $Z_R\min\{U^\infty_R,(U^\infty_R)^2\}$，$U^\infty_R=(u_R/R)P_R^\infty$、$R=2^j$、各量读半壳温度，结论仍成立。因为这项检验独立于供给图横宽，抽到固定 $\gamma$ 后才取 (10) 需要的固定 $M$，实测费用不变。若只掌握与 $M$ 有关的有限膜数据，可预定 $\gamma$ 和其所需宽度，此时足以超出的对应占比是 $1/[2(2-\log_2(1+\gamma))]$，适用于 $0<\log_2(1+\gamma)<3/2$。这些结论把同温的单臂、角向传递及两点端点约束接在同一原历程上。给出超过该比例的物理节省仍待证明。
