# 原磁场与 FK 分划对细障碍的容量估计

取三维最近邻零场临界自由 Ising 态。给定有限格点集 $F$，允许将每条至少有一端在 $F$ 的铁磁耦合分别减至 $[0,\beta_c]$，其余耦合保持临界。给定这些耦合后取相应的真实自由 FK 律。设 $h\ge0$ 是固定光滑紧支窗，$Y=b_R\sum_x h(x/R)\sigma_x$，$Y'$ 是改键后以相同规范读取的磁化。定义
$$
 \operatorname{cap}_R(F)=\inf_{\substack{\eta\text{ 有限支撑}\\\eta|_F=1}}
 \left(R^{-3}\sum_x \eta_x^2+
             R^{-1}\sum_{\{x,y\}:x\sim y}(\eta_x-\eta_y)^2\right).
$$
沿全部实半径 $R\ge2$ 有
$$
         0\le \mathbb E Y^2-\mathbb E(Y')^2\le C_h\,\operatorname{cap}_R(F).           \tag{1}
$$
常数对被改耦合的位置及降幅一致。特别地，任意最多 $A R$ 步的格点路径都可以连同宽 $r=o(R)$ 的整条管状邻域从图中切除，代价至多 $C_h(1+A)/\log(R/(1+r))$。路径可绕行、折返、交叉，并可在每个半径另选。单条平移坐标整线的已知结果采用沿线动量分解；这里的比较适用于无平移对称性的障碍。[删键投影及坐标线估计](../../critical-3d-ising-uniqueness-source-flow/work/line-defect.md)

## 在缺陷上延拓临界磁势

记 $Q$ 为原格自旋协方差，$w(x)=b_R h(x/R)$，$u=Qw$。上引删键投影式给方差损失上界 $u_F^\top Q_{FF}^{-1}u_F$。对每个有限支撑 $U$，只要 $U|_F=u_F$，便有
$$
   u_F^\top Q_{FF}^{-1}u_F
     =\sup_{a:\, \operatorname{supp}(a)\subset F}
        [2(a,U)-(a,Qa)]
     \le \int_{\mathbb T^3}\frac{|\widehat U(k)|^2}{\widehat G_c(k)}\,dk .       \tag{2}
$$
取归一 Haar 测度，末步逐动量配方。$Q_{FF}$ 可逆由两色子格的条件方差下界得到。有限删弱边的无限格投影式由有限自由盒耗尽取得。与此相配的[临界动量与盒磁化率比较](../../critical-3d-ising-uniqueness-source-flow/work/relative-momentum-profile.md)给 $\widehat G_c(k)\asymp\chi_{1/|k|}$ 于小动量，$\chi_s/\chi_r\le C(s/r)^2$ 于 $s\ge r\ge1$，而 $\widehat G_c\ge c$ 几乎处处。结合 $\chi_R\le CR^2$，可在全 Brillouin 区使用
$$
 \frac1{\widehat G_c(k)}
       \le \frac C{\chi_R}\left[1+R^2\sum_{j=1}^3|e^{ik_j}-1|^2\right].
$$
对于 $|k|\le R^{-1}$ 只需磁化率单调性。更大且仍小的动量用定量增长界，其余用谱下界。

全格上一致地 $|u_x|\le C_h b_R\chi_R$ 且
$|u_{x+e_j}-u_x|\le C_h b_R\chi_R/R$。第一式来自 $G_c$ 的滑动盒行和上界；第二式可把差分移至光滑窗，其差分由扩大固定支撑上的 $C_h/R$ 上盖。[滑动二点界](fk-response-law.md)
取 $U=\eta u$。由上述估计及 Parseval，(2) 至多
$$
 C_h b_R^2\chi_R
   \left[\sum_x\eta_x^2+R^2\sum_{\{x,y\}:x\sim y}(\eta_x-\eta_y)^2\right].
$$
因 $b_R^2\chi_R\asymp R^{-3}$，即得 (1)。截断函数到 $[0,1]$ 同时减小两项。另可直接用 $Q_{FF}\succeq cI$ 得代价至多 $C_h\chi_R |F|/R^3$。例如单条至多 $AR$ 步的零宽路径由两个上界共同得到 $C_h(1+A)(\chi_R/R^2)/(1+(\chi_R/R^2)\log R)$。

## 弯曲管道及稠密的细网

设 $K$ 为至多 $A R$ 步的格点路径的顶点集合，$F=\{x:d(x,K)\le r\}$，$d$ 为格图距离。从路径出发每走 $s$ 步留一点，可用 $1+AR/s$ 个半径 $2s$ 的格球覆盖其 $s$ 邻域。因此对 $1\le s\le 2R$ 有 $|\{d(x,K)\le s\}|\le C(1+A)R s^2$。以下只用此体积界；任意有限集在相关各尺度满足同一界也适用。记 $r_0=1+r$，对 $1\le r_0\le R/2$ 取
$$
 \eta_x=\min\left(1,\frac{[\log(R/(1+d(x,K)))]_+}{\log(R/r_0)}\right).
$$
逐个二倍壳 $s\le 1+d(x,K)<2s$ 计数，每边差分绝对值至多 $C/[s\log(R/r_0)]$，从 $s\asymp r_0$ 到 $R$ 共 $O(1+\log(R/r_0))$ 壳。故边差平方和至多 $C(1+A)R/\log(R/r_0)$。函数平方和用相反顺序的壳 $s\asymp 2^{-j}R$ 计数，界为 $C(1+A)R^3/\log^2(R/r_0)$，因为 $\sum_{j\ge0}(1+j)^2 4^{-j}<\infty$ 且最内管体积至多 $C(1+A)R r_0^2$。代回 (1) 得所述管径与长度界。

在边长 $O(R)$ 的固定宏观立方中还可同时清除一张稠密格架。以 $\ell$ 为线间距，在每个坐标方向摆放约 $(R/\ell)^2$ 条穿盒线段，取这些线段各自的截止函数的逐点最大值。对有限个 $[0,1]$ 值函数，最大值的平方至多平方和，每条格边上最大值的差平方亦至多各函数的差平方和，故容量次可加。宽 $r$ 的格架代价于是至多 $C_h(R/\ell)^2/\log(R/(1+r))$。例如 $r$ 固定且 $\ell\asymp R/(\log R)^a$、$0<a<1/2$，其宏观网距趋零，整张格架的硬删除仍保持全部原磁场子列。

在连续空间，若固定紧集 $K\subset\mathbb R^3$ 的 $H^1$ 容量为零，则对每个 $\epsilon>0$ 可取光滑紧支 $\eta$，在 $K$ 某邻域内等于一，且 $\int(\eta^2+|\nabla\eta|^2)<\epsilon$。对满足 $\sup_{x\in F_R}d(x/R,K)\to0$ 的任何格点障碍，把 $\eta(x/R)$ 限制在格点上即为可用测试，其离散代价由 Riemann 求和趋于上述积分。因此 $\operatorname{cap}_R(F_R)\to0$。若只需删去有限组小球，可对每球选紧支径向截止：归一半径 $\rho=(1+r)/R\le1$ 的代价至多 $C\rho$，任意多球可用次可加性相加。

## 在同一原簇上读取分划

在单调耦合中令 $\zeta$ 为真正切除全部触 $F$ 键的自由 FK 图，$\omega$ 为原图。两者之间也可夹入任一指定降幅的真实 FK 图。对 $w\ge0$，$Q_w(\omega)-Q_w(\zeta)$ 是连接改变的有序点对总权，其中 $Q_w$ 表示完整簇窗质量的平方和。其期望即为 (1) 的两端方差之差（取全部硬删除）。所以强度 $m w_x$ 的独立 Poisson 测试云在这两图的完整分划不同概率至多 $m^2 C_h\,\operatorname{cap}_R(F)/2$。在同一 $\omega$ 上事后任意关闭触 $F$ 的边也必介于这两个图之间。故只要这两端图在测试云上分划一致，所有这样的删法就同时保持完整分划，即使删法依赖原图或云。上界要求障碍顶点覆盖 $F$ 预先给定，或独立于原样本及测试云。

用各父簇中最大包络质量的子簇继承同一颜色，[颜色均方耦合](sparse-bond-rewiring.md)给每组固定光滑紧支源磁化的均方差 $O_h(\operatorname{cap}_R(F))$；此处真实改键环境可预先固定或独立抽取。Wick 上盖及临界偶矩支配给所有固定混合矩的收敛比较。对 Schwartz 源可先截断，再由临界正包络的可和单位盒方差上界控制剩余尾部。结合[原场紧性接口](../input/foundation.md)和逐源的零场偶矩支配，同一强 $\mathcal S'$ 子列极限遂沿原半径保留。这个结论可在每一观测尺度取互不相同的障碍；对于剩余图上的实际宏观簇记录，仍须控制它们的跨尺度分布。
