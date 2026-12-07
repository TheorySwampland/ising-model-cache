# 任意磁阶的原电流平移响应与近根并合

固定最近邻原临界自由态，取两个不同的近根 $a=x-v,b=x+v$。给 $n\ge2$ 个外磁标号 $A=(y_1,\ldots,y_n)$，$n$ 为偶数，允许重根以及 $y_i=a,b$。记 $\sigma_A=\prod_i\sigma_{y_i}$；作为电流源时所有标号按模二合并。以下有限格等式不要求磁标号分离。

## 向同一分量的外标号均分

记 $B=\{a,b\}\triangle A$ 为总奇源，$E=\{a\not\leftrightarrow b\}$ 是双流并图上的事件，$k=\#\{i:y_i\in C_a\}$ 含全部重数。$C_a$ 表示 $a$ 的连通分量，孤点也包括自身。写 $\mathcal G_A=\langle\sigma_B\rangle$。在 $B,\varnothing$ 的双流中，每个分量含偶数总奇源；在 $E$ 上有 $1+k\equiv0\pmod2$，所以 $k$ 为正奇数。设
$$
 g_{a,i}=G(a,y_i)\Big\langle\sigma_b\prod_{j\ne i}\sigma_{y_j}\Big\rangle,
 \qquad \mathbf P_{a,i}=\mathbf P^{\{a,y_i\},\,\{b\}\triangle (A\setminus i)} ,
$$
其中第一源也按奇偶，$A\setminus i$ 表示仅删去第 $i$ 个标号。则有
$$
 \operatorname{Cov}(\sigma_a\sigma_b,\sigma_A)
   =\mathcal G_A\mathbf P^{B,\varnothing}(E)
   =\sum_{i=1}^n g_{a,i}\mathbf E_{a,i}[\mathbf1_E/k].                 \tag{1}
$$
在 $E^c$ 上约定最后指标为零。有限自由盒内第一等式由在并图上将 $a,b$ 换色得到。对第二式，在 $E$ 上写 $1=\sum_i\mathbf1_{a\leftrightarrow y_i}/k$。给定总边流，能沿 $a,y_i$ 间的路换色时，两配色权相同；这些指标与 $k$ 均由并图决定。将有源二色再交换名字，使第一电流源为 $a,y_i$。若 $y_i=a$，换色是空路径，$G(a,a)=1$，第一电流无源，证明仍成立。以上也给任意有界并图权 $w$ 的逐标号公式
$$
 g_{a,i}\mathbf E_{a,i}[w]
   =\mathcal G_A\mathbf E^{B,\varnothing}[\mathbf1_{a\leftrightarrow y_i}\,w].
                                                                        \tag{2}
$$
这些式子可先对任意包含各根及下述短路的有限自由盒使用；无穷体积的磁量与已抽出的各项均是该原态的自由盒极限，余量的总和也由其差确定。对非局部连通事件，按原自由盒换流权读数，避免交换格距极限和穷尽极限。

写无并合限制前的和 $S_a=\sum_i g_{a,i}$，损失分成两部分，
$$
 \begin{aligned}
 S_a-\operatorname{Cov}(\sigma_a\sigma_b,\sigma_A)
 &=L_{a,\mathrm m}+L_{a,\mathrm o},\\
 L_{a,\mathrm m}&=\sum_i g_{a,i}\mathbf P_{a,i}(E^c)
   =\mathcal G_A\mathbf E^{B,\varnothing}[k\mathbf1_{E^c}],\\
 L_{a,\mathrm o}&=\sum_i g_{a,i}\mathbf E_{a,i}[(1-1/k)\mathbf1_E]
   =\mathcal G_A\mathbf E^{B,\varnothing}[(k-1)\mathbf1_E].             \tag{3}
 \end{aligned}
$$
两者非负。第二部分仅发生于近根仍然分开而 $C_a$ 内至少有三个外标号，计数奇偶使每个这样的并图至少多算两份。交换 $a,b$ 再平均，可得完全对称的原式 $\operatorname{Cov}=S-L_{\mathrm m}-L_{\mathrm o}$，三个符号均表示相应两项的半和。$n=2$ 时 $E$ 上恰有一个外标号在 $C_a$，故 $L_{\mathrm o}=0$；$S=G(a,y_1)G(b,y_2)+G(a,y_2)G(b,y_1)$，$-L_{\mathrm m}$ 精确等于通常四点累积量。较高阶的 $-L_{\mathrm m}-L_{\mathrm o}$ 是本分解的损失，里面包含不同低阶磁块的贡献。

重标号还可使过计在不改变任何原观测量的情况下精确显现。往 $A$ 插入同一点 $r$ 的两个标号，原自旋积、$B$、$\mathcal G_A$ 及协方差完全相同，$k$ 恰多 $2\mathbf1_{a\leftrightarrow r}$。因而
$$
 \Delta L_{a,\mathrm o}=2\mathcal G_A\mathbf P^{B,\varnothing}(E,\,a\leftrightarrow r),
 \qquad
 \Delta L_{a,\mathrm m}=2\mathcal G_A\mathbf P^{B,\varnothing}(E^c,\,a\leftrightarrow r).
$$
两式之和是 $\Delta S_a=2G(a,r)\langle\sigma_b\sigma_r\sigma_A\rangle$。特别取 $r=a$，每加入一对恒等的自旋，分量过计恰增加两倍原协方差。这是对任意外阶、任意有限温原磁权均可观测的系数，也说明只扣并合会在同样的磁观测量上产生依赖标号表示的结果。

## 从同一源权扣除并合

对 $v$ 取 $(1,1,0)$ 的带号立方轨道。在 (3) 的每个 $\mathbf P_{a,i}$ 上，使用[双磁窗的原流标记](marked-current-bridge.md)。保奇偶标记在任意两色奇偶图给定后，以共同概率 $\eta=[1-(\cosh\beta_c)^{-2}]^4$ 保留 $a,b$ 间一条长四的并图路。因此 $L_{a,\mathrm m}\ge\eta S_a$，特别有原磁矩的逐点界
$$
 0\le\operatorname{Cov}(\sigma_a\sigma_b,\sigma_A)
 \le (1-\eta)S_a-L_{a,\mathrm o}\le(1-\eta)S_a .                     \tag{4}
$$
保留规则只读近根电流，常数不依赖 $n$ 或任何外标号。对 $b$ 端独立读同式亦可。

另一种标记在 $a$ 的颜色上以单色路因子 $B$ 把源改到 $c$，在 $b$ 的颜色上把源改到 $d$。两路在一个微观点相交，成功必有 $E^c$，每条单色路简单。若两路总长为 $l$，由每边奇偶换源等式和颜色独立性，在原 $g_{a,i}\mathbf P_{a,i}$ 上的成功质量逐格恰为
$$
 \tanh(\beta_c/2)^l\,G(c,y_i)
                   \Big\langle\sigma_d\prod_{j\ne i}\sigma_{y_j}\Big\rangle . \tag{5}
$$
若一条路长零，则该色保留因子为一。根的重合只使源对称差消去；特别是 $y_i=a$ 且第一电流无源时，(5) 由同一边权等式成立。两路可在不同颜色共用格边。在 $a,b$ 对称平均时还要交换 $c,d$，或将路的分配一并交换。取 $c=d=x\pm v$、$c=d=x\pm v^\perp$ 可抽出两种公共角点项；取 $c=x-v^\perp,d=x+v^\perp$、两路均经 $x$ 可抽出另一条面对角项，权 $\kappa=\tanh(\beta_c/2)^8$。凡用预先抽签分流，所有分支仍是同一源权上的不交并合子事件。扣去后尚余 (3) 的未标记并合和完整的无并合过计，两项在每个外标号下都非负；对原剪切取向作差之后它们均须按有符号量求和。

## 用真实的多磁矩平移根

取盒单位 $u_R^2=\chi_R/R^3$、$q_R=u_R^2/R^2$，每只外磁窗以 $R^{-3}u_R^{-1}\sum_y f_i(y/R)\sigma_y$ 测量，各 $f_i$ 光滑紧支。沿原磁律收敛子列记其完整 $n$ 阶矩为 $M_n$，含接触部分。定义
$$
 F_i(X)=C*f_i(X),\qquad
 H_i(X)=M_n\Big(X;\, (f_j)_{j\ne i}\Big).
$$
第二式指只保留一个共同平移坐标，其余 $n-1$ 个位置按所示普通磁窗积分。它由平移不变的原磁矩分布唯一给出，可以把任意 $X$ 导数分到其余全部窗的共同平移上。具体地，在每个原网取光滑函数
$$
 H_{i,R}(X)=R^{-3(n-1)}u_R^{-n}
       \sum_{(z_j)_{j\ne i}}\Big\langle\sigma_0\prod_{j\ne i}\sigma_{z_j}\Big\rangle
                       \prod_{j\ne i}f_j(X+z_j/R),                     \tag{6}
$$
$F_{i,R}$ 同样取以 $0$ 为根的一条二点腿。对格点 $X$ 两式就是原格的真实卷积。其各阶导数在紧集一致有界：以固定非负大窗支配所有被平移的窗及所需绝对导数，将根也在一个固定小宏观盒中作平移平均；稍加宽其他大窗即由原磁 $n$ 窗正矩的一致上界控制 (6)。这里用零场铁磁偶矩非负和[输入的磁矩界](../input/foundation.md)。以另一光滑窗测根，(6) 的格点求和恰回到全部 $n$ 个真实磁窗的矩。紧性和极限分布逐一识别各导数，故 $H_{i,R}\to H_i$、$F_{i,R}\to F_i$ 在紧集 $C^k$ 收敛，对每个固定 $k$ 成立。由此也允许各窗相互重合、应变支撑同磁窗相交；没有取任一磁根点值的极限。

令
$$
 \mathcal B_n=\tfrac12\sum_i F_iH_i,\quad
 S_n=\tfrac12\sum_i\left(F_i\nabla^2H_i+H_i\nabla^2F_i
             -\nabla F_i\otimes\nabla H_i-\nabla H_i\otimes\nabla F_i\right),\quad
 D_n=\tfrac12\sum_i(\nabla F_i\otimes\nabla H_i+\nabla H_i\otimes\nabla F_i).
$$
设 $M(v)=vv^{\mathsf T}-(2/3)I$，$\mathcal L_\parallel[U]=\sum_v M(v)(v^{\mathsf T}Uv)$，$\mathcal L_\perp$ 把括号内的 $v$ 换成面对角 $v^\perp$。原对称和 $S$ 在第 $i$ 标号上于 $X=x/R$ 的实际卷积为
$$
 \tfrac12u_R^2\big[
 F_{i,R}(X-v/R)H_{i,R}(X+v/R)+F_{i,R}(X+v/R)H_{i,R}(X-v/R)\big].
$$
$u_R^2$ 来自二点腿用了两个盒单位、另一磁腿用了 $n$ 个，实际外窗合计只有 $n$ 个盒单位。对 $v$ 带 $M(v)$ 求和，常数、一次项逐格消掉；在真实光滑格函数上作二阶 Taylor，除以 $q_R$ 后取极限。于是 $S$ 得 $\mathcal L_\parallel[S_n]$。保奇偶并合对协方差贡献为 $-\eta S$，这条在取极限前即精确。交叉改根 (5) 的负贡献除以 $q_R$ 后为 $-\kappa\mathcal L_\perp[S_n]$。公共角点标记的两种负贡献分别给 $-\epsilon\mathcal L_\parallel[\nabla^2\mathcal B_n]$、$-\epsilon\mathcal L_\perp[\nabla^2\mathcal B_n]$，$\epsilon=\tanh(\beta_c/2)^4$；这里还须对两个角点等概率平均。以上张量均同紧支应变作积分。当 $n=2$，$H_1=F_2,H_2=F_1$，所以 $\mathcal B_2=F_1F_2$，$S_2=S^W$、$D_2$ 等于双窗稿中的对称梯度对，未多出二倍。

如双窗稿选保奇偶分支概率 $3\kappa/(\eta+3\kappa)$，另一分支采用交叉改根，记 $t=\eta\kappa/(\eta+3\kappa)$。同一组原路权对每一 $n$ 给 $-16t\,\mathrm{STF}[S_n]$。由 $S_n=\nabla^2\mathcal B_n-2D_n$，在每只紧支无散度 $h$ 上，这些已标并合对原协方差剪切的实际贡献除以 $q_R$ 收敛到
$$
                     32t\int \partial_i h_j (D_n)_{ij}.                \tag{7}
$$
这些等式针对逐标号的原流抽样和其总和。哪个颜色配两个源、哪个颜色配其余所有源由被分摊的外标号决定。(7) 对各磁阶使用同一条局部路规则；从这点尚不能推出它们是某个单一外源无关局部随机张量的各阶联合矩。任意跑动场强应先按 (1)–(5) 逐格乘入；此处的无速率角矩极限只对去掉场强后的 $q_R$ 单位使用。

## 单质量高斯磁律的全阶系数

若实际磁切线的正则谱为 $A_0\delta_m$、$A_0>0$，并具有[原磁单质量刚性](spectral-rigidity.md)所给的全阶高斯律，写 $C=c\delta_0+A_0G_m$。记 $M_{\widehat{i,j}}$ 为其余 $n-2$ 只磁窗的真实联合矩，零阶取一。高斯配对给 $H_i=\sum_{j\ne i}F_j M_{\widehat{i,j}}$，因此
$$
 D_n=\sum_{i<j}M_{\widehat{i,j}}
         (\nabla F_i\otimes\nabla F_j+\nabla F_j\otimes\nabla F_i).
$$
取应变支撑避开所有磁窗的紧支无散度位移。将 $F_i$ 在应变处换成 $A_0G_m*f_i$，以 Helmholtz 方程及紧支分部积分，双腿积分即为 $A_0 Y_{ij}$。$Y_{ij}$ 是这两只窗的二点平移目标；白接触的两项合为对 $f_i f_j$ 的共同无散度输运，积分为零，即使外窗相交也成立。高斯矩对平移微分是对每个配对逐条腿应用乘积法则，故 $\sum_{i<j}Y_{ij}M_{\widehat{i,j}}=Y_n$ 是原 $n$ 磁平移目标。于是 (7) 在每个偶磁阶精确给 $32tA_0Y_n$；奇数外磁标号的原响应及目标皆由自旋翻转为零。若 $c=0$ 此计算同样覆盖任意光滑重叠应变。对于一般非高斯磁律，(6)–(7) 保留真实的高阶腿；(3) 的多外根过计和剩余并合还须以同一原权重定出，方可决定完整微观应力的 Ward 系数及插入界。
