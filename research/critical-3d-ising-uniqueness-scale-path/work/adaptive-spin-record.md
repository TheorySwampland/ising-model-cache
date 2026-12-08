# 精确磁化下可适应地在原格选择显微探针

在[逐点揭示的原格设定](observation-capacity.md)中，$U$ 边长 $n=\lfloor Lr\rfloor$，$V=L^3$，$Y=b_r\sum_U\sigma_x$，盒场 $hb_r$，测量精确中心奇偶点 $|y-E_hY|\le C_0\sqrt V$。随机查询器起初只持有与自旋独立的随机数，每步根据已有针值选择下一格点或停止，最多查询 $k$ 次，允许在任意位置查询。$\mathcal T$ 记录起始随机数、位置、完整针值和停止时刻。在有界原磁压记录上，只要对充分小的固定 $c>0$ 有
$$
 k\chi_r\le c n^3,\qquad
 \frac{\min\{k(b_r\chi_n)^2,\ k2^k\}}{V}\longrightarrow0 ,
$$
就有
$$
   \chi^2\bigl(\operatorname{Law}_0(\mathcal T\mid Y=y)\,\Vert\,
                \operatorname{Law}_h(\mathcal T)\bigr)\longrightarrow0 .             \tag{1}
$$
第一种信息代价允许 $k\gg V$，无需预先给出所有可能访问点的集合大小。例如 $L=\log r$ 时，由 $b_r^2\asymp(r^3\chi_r)^{-1}$、$\chi_n/\chi_r\le C L^2$ 和 $\chi_r\le C r^2$，任意 $k=o(r/\log r)$ 次适应性查询都满足条件。另一种代价只用决策树深度及非负场。对任意同步增速，$k\le(1-\epsilon)\log_2 V$ 都满足此项。强度路径上另有 $\|\operatorname{Law}_h(\mathcal T)-\operatorname{Law}_0(\mathcal T)\|_{\rm TV}\le C\sqrt{k}\,b_r\chi_n$；在 $k(b_r\chi_n)^2=o(1)$ 并满足高频条件时，(1) 的精确点查询历程亦与原未施场历程在总变差中趋同。

给定独立种子，将短叶补至深度 $k$，只重复已读点（零查询时无须补）。在决策树上揭示一枚新的二值自旋时，条件均值的方差增量等于该函数与当前针的条件协方差绝对值平方除以针的条件方差，随后对历史求期望。有限能量给分母统一下界，DSS 给 $\langle Y;\sigma_z\mid\text{历史}\rangle\le Cb_r\chi_n$，因为每份历史只固定访问过的点。实或虚相位与下一针的条件协方差绝对值至多 $|\xi|$ 乘这个行和，由有序包络和 FKG 得到。故 $Y$ 的适应性预测方差至多 $C k(b_r\chi_n)^2$。此界沿实场 $t\in[0,h]$ 共同成立，积分查询边缘律的 Fisher 长度给上述未施场比较。对相位直接使用鞅计算则给
$$
  \operatorname{Var}_h E_h(e^{i\xi Y}\mid\mathcal T)
       \le C|\xi|^2 k(b_r\chi_n)^2
$$
（复方差取平方模）。另对于每一个叶，其事件等于该叶所经确定位置集合中指定的自旋串。对此固定集合，[带场分支 Fisher 上盖](sparse-field-information.md)及固定集合边缘上的相位有序包络给条件相位均值与无条件均值之差的 $L^2$ 平方至多 $C|\xi|^2 k$。只取指定针值的非负贡献再对全部至多 $2^k$ 个叶求和，即得第二种代价，常数可依赖 $h$ 的正下界。两项都不要求决策树的终端边缘律具有关联性。

## 高频格胞上的适应性查询鞅

令 $\eta$ 给出[有界场 Fourier 分块](bounded-field-cell.md)所取全部小胞外的自旋。每枚胞的线性大小为 $m$ 格步，$N\asymp n^3/m^3$，$w^2=b_r^2m^3\chi_m$，定义 $Y_D=b_r\sum_D\sigma_x$。所引好外部使一组固定正比例的胞满足原条件方差 $\operatorname{Var}(Y_D\mid\eta)\ge c_0w^2$。给定 $\eta$ 后，在每步查询历史 $\mathcal T_j$ 下，胞内剩余自旋仍在不同胞间独立：固定一份可能的历史只对每胞中曾查询的点强加了确定自旋值。定义
$$
 A_{D,j}=E_h(e^{i\xi Y_D}\mid\eta,\mathcal T_j),\qquad
 S_j=\sum_D |A_{D,j}|^2 .
$$
在 $|\xi|w$ 足够小时，好外部上有 $N-S_0\ge c_1 N\xi^2 w^2$，由好胞的条件方差和统一中心四阶矩计算。每次查询最多改变一个 $A_{D,j}$。对该胞的两个新针值，用有序耦合、有限能量及 DSS 的零场有限胞行和给
$$
 |A_{D,j+1}-A_{D,j}|\le C|\xi| b_r\chi_m .
$$
读取胞外点或重复读取时增量为零。若新位置落在胞中，则在给定 $\eta,\mathcal T_j$ 后该位置确定，位置选择本身不付代价。$A_{D,j}$ 是复鞅，平方模的条件漂移因此恰等于一步增量的条件平方模。$S_j$ 的可预测漂移每步介于零和 $C\xi^2 b_r^2\chi_m^2$ 之间，去掉漂移的鞅每步绝对值至多 $C|\xi|b_r\chi_m$（前界也可先取与一的小值）。由于 $m\le C r$，有
$$
 k \xi^2 b_r^2\chi_m^2
       \le C(k\chi_r/n^3)\, N\xi^2 w^2 .
$$
取开头的 $c$ 小，使所有漂移之和不足初始缺口的四分之一。对余下鞅用 Azuma–Hoeffding，失去初始缺口一半的概率至多
$$
 C\exp\!\left[-\,\frac{c_2(N\xi^2w^2)^2}{k\xi^2 b_r^2\chi_m^2}\right]
                      \le C e^{-c_3 N\xi^2w^2}.
$$
$\xi=0$ 或 $k=0$ 直接处理。其余历程的条件相位模由胞独立性至多为 $\prod_D|A_{D,k}|\le\exp[-(N-S_k)/2]$，所以在该 $\eta$ 上，平均条件相位模至多 $Ce^{-c_4 N\xi^2w^2}$。这里查询器可以在已看到部分胞自旋后，决定把剩余次数集中在哪一胞。

先取固定小物理胞 $m/r$ 控制所有有界 $\xi$；在更高频率里选择二幂 $m$ 使 $|\xi|w$ 与一个充分小的正常数可比。加回原坏外部的概率，并由条件 Jensen 去掉 $\eta$，得到 $E_h|E_h(e^{i\xi Y}\mid\mathcal T)|$ 的低频上盖 $C(e^{-cV\xi^2}+e^{-cL})$ 和中频上盖 $C e^{-c L|\xi|^{2/5}}$。在原对偶元胞余下的格端，给定选取奇子格外的自旋及任一固定查询叶，未被读到的奇点仍独立，有限能量且至少保留 $c n^3$ 枚，给 $Ce^{-c n^3}$。三个平均模上盖开平方即是 $L^2$ 模上盖。于是 $\sqrt V\,\xi$ 的固定球内有上述适应性低频方差趋零，大球外有共同消失的积分尾。按[原奇偶格观测似然的反演](sparse-field-information.md)除以中心密度下界即得 (1)。所有常数与种子无关，保留种子后对其分布积分仍成立。
