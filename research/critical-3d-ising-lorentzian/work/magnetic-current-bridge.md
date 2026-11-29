# 一条磁腿的温度导数就是带源双电流的桥数

设 $H$ 为有限自由零场 Ising 图，$C_H=\langle M_A M_B\rangle_H>0$。在 $H$ 上以 $f_A(a)f_B(b)G_H(a,b)/C_H$ 抽取端点 $a,b$，再独立抽取一份 $ab$ 整数电流和一份无源整数电流。令 $P$ 为它们并图中**删除整条键就使 $a,b$ 断开**的键集。对任一正耦合键 $e=\{u,v\}$，

$$
\frac{\langle M_A M_B;\sigma_u\sigma_v\rangle_H}{C_H}
=\frac{\mathbb P_H^{AB,\varnothing}(e\in P)}
       {\sinh J_e\cosh J_e}. \tag{1}
$$

这个桥在双电流并图里定义。它的第一色一定为奇，桥的两端都在第一色原生带源奇边分量中。

## 切去一份电流单位

先固定 $a,b$。对四源加真空的电流和使用交换引理，$\langle\sigma_a\sigma_b;\sigma_u\sigma_v\rangle_H$ 正是源集 $ab\triangle uv,\varnothing$ 中 $u$ 与 $v$ 断开的未归一化质量，归一化为 $Z_H^2$。在这样的记录上 $e$ 没有电流。给第一色的 $e$ 添一个单位，转为 $ab,\varnothing$ 记录；删掉这个唯一单位恰好使 $a,b$ 断开。反向从该键仅有一个单位的桥删去它，此单位必在第一色，因为无源色不能奇数次穿过任何割。边权变化给出 $J_e\langle\sigma_a\sigma_b;\sigma_u\sigma_v\rangle_H/G_H(a,b)$ 等于键是单单位桥的概率。

给定奇偶边图、其他边的开闭与桥事件，桥上第一色奇、第二色偶，其重数的权重分别为 $J_e^n/n!$ 在奇数、偶数上的条件律。桥的开通已由第一色的奇性保证。总重数为一的条件概率为 $J_e/(\sinh J_e\cosh J_e)$。消去 $J_e$，再按真实磁化端点权重平均即得 (1)。原生路径也须走过这条桥，否则它本身已经给出了绕路。[随机电流交换引理](https://arxiv.org/html/1912.07973v4#S3)

令 $\Gamma$ 及中间的独立树删点集 $W$ 如[温度插值](thermal-star.md)。在 $H(s)$ 中每条候选键的 $J_e=(1-s)\beta_c>0$。对固定 $W$ 因此精确有

$$
-\frac{d}{ds}\log C_{H(s)}
=\frac{\beta_c}{\sinh J_e\cosh J_e}\,
 E_{H(s)}^{AB,\varnothing}|P\cap F(W)|. \tag{2}
$$

在 $s=0$ 原图的电流与 $W$ 独立，令 $M=|P\cap F(W)|$。则 $D_R'(0)=\beta_c EM/(\sinh\beta_c\cosh\beta_c)$。初始热响应因而也可用一条带源电流加一份独立真空在完整图上直接测量。

## 只保留不同的桥命中

设 $I$ 为 $V$ 内属于 $P$ 中某条桥的端点集。$M>0$ 等价于 $W\cap I\ne\varnothing$。由 $I$ 属于红色未增广的真正奇边分量及[树容量的原四区比较](native-tree-charge.md)，在精确临界 SQ 尺度上

$$
\Delta_R\ge c\,E_{P}\mathbb P_W(W\cap I\ne\varnothing)
=c\, EM\ E^\#(1/M), \tag{3}
$$

其中 $E^\#$ 表示按 $M/EM$ 加权，$EM=0$ 时右端取零。最后一式的倒数只在 $M\ge1$ 上使用。$D'_R(0)$ 和 $E^\#(1/M)$ 分别测热响应和同一配置被几条不同桥重复计数的代价。在这条证明中全部非桥边都不支付重复费用。实际轴向树与固定 $3/2$ 次树均适用。若在无界子列上证明 $EM^2\le C(EM)^2$ 且 $EM>0$，Cauchy–Schwarz 也直接给出所需正下界。

## 完全删去后的精确断开试验

对任意较小耦合 $0\le J'_e\le J_e$，实际新图记为 $H'$。抽取一份原图 $AB$ 电流及一份独立的 **$H'$ 无源电流**。对原有源电流在键 $e$ 上的每个单位，独立以概率 $J'_e/J_e$ 保留，零耦合键跳过。令 $K'$ 为保留单位与新图真空的并图。则

$$
1-C_{H'}/C_H=\mathbb P(a\not\leftrightarrow b\ \text{in }K'). \tag{4}
$$

固定端点，把原键拆成平行的保留键 $J'_e$ 与多余键 $J_e-J'_e$，原有源电流的条件分配正是上述二项拆分。对分配给保留图的单位作交换：若其中有一条 $ab$ 路，就可沿路在两色间换标，把 $ab$ 源转移至第二色。换完后第二色已保证有一条保留的路径。逐个固定总多重图计数，原连通事件的权重遂为 $Z_H^\varnothing Z_{H'}^{ab}$；原试验的总权重为 $Z_H^{ab}Z_{H'}^\varnothing$。相除再对端点混合即得 (4)。这是不同域交换引理在本删点试验的应用。[Duminil-Copin–Tassion，不同图的交换引理](https://arxiv.org/abs/1502.03050)

若 $H'=\Gamma\setminus W$，(4) 允许先抽一条原磁腿，删去它在候选键上的所有单位，再用一份删后无源电流检查能否把它接回去。它直接给整个磁腿损失；此前[原 FK 簇被切断](native-fk-cut.md)给其下界。初始时刻的 (3) 使用两份原图电流来检出四区缺口，(4) 则在第二色取随 $W$ 变化的真空来读完整删点损失。
