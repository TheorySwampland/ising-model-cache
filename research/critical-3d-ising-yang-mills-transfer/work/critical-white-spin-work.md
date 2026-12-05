# 在精确临界原态用一盒白自旋测量磁功

取三维最近邻、单位耦合、精确临界 $c=\beta_c$ 的无限体积零场自由态。直接在每个整数尺度 $R$ 上操作。下述磁源、耦合剂量及参照值只由这一温度的未改两点函数给定。记 $Q_R=[-R,R]^3$、$u_R=\sum_{Q_R}G_c(0,x)$，$d_{CR}$ 是固定光滑临界窗的归一负四阶，平台覆盖 $Q_{R+2}$。若所有临界子列均为高斯，则 $d_{CR}\to0$。三维近邻热键在 $O(1/u_R)$ 的降键下只改变 $o(u_R)$ 的局部磁行和，这项既有原格估计在该反设下成立。[原临界各尺度的反泡图分界](bubble-four-point-bound.md) · [近根 IIC 与真热宽稳定性 (1)](../../critical-3d-ising-free-tangent/work/thermal-window-rigidity.md)

## 原格实验

取 $D_B$ 为 $Q_R$ 的黑站、$D_W$ 为这些站的全部最近邻白站，$D=D_B\cup D_W$。选一个固定整数 $l\ge1$。将 $Q_R$ 每轴均分为 $l$ 段，取整使各段长度只差一；中心的黑站由此分成 $l^3$ 个胞。固定 $l$，所有胞最终都有 $\asymp_l R^3$ 个黑站。$\mathsf N$ 是 $D$ 上对称的原黑白键矩阵，其黑行给每个真实最近邻 $1/6$。对每个黑站 $x$，将其行替为本胞全部黑站的 $\mathsf N$ 行平均；所得黑白块连同其转置记作 $A$。两个矩阵对应的每一行和均相等，包含盒边白站。每个黑站的六条原键和它的全部新键都已真实计入。

用普通白磁窗 $w=\mathbf1_{D_W}$、$Y=\sum_{D_W}\sigma_y$。记 $G$ 为原临界两点在 $D\times D$ 的矩阵、$V=w^\mathsf T G w$、$\Lambda=\rho(G A)$。对预定的 $0<\eta<1$，只用这些两点量确定 $t_R$，
$$
       \frac{w^\mathsf T (I-t_R G A)^{-1}G w}{V}
              =\frac1\eta,\qquad 0<t_R<1/\Lambda .                  \tag{1}
$$
原态每个黑站的分子场为 $L_x=c\sum_{y\sim x}\sigma_y$，$\bar L_{B(x)}$ 是本胞的 $L$ 平均。设 $\lambda=t_R/(6c)$，定义只依所列白自旋的
$$
 {\cal B}_R=\sum_{x\in D_B}
   \{\log\cosh L_x-
     \log\cosh[(1-\lambda)L_x+\lambda\bar L_{B(x)}]\}\ge0 .           \tag{2}
$$
给定真实白号后黑自旋独立，胞内求和的凸性给非负号。以 $E_c$ 表原无限体积自由期望。**全高斯要求**每个固定 $l,\eta$、实数 $T$ 都满足
$$
 \log\frac{E_c\exp[T Y/\sqrt V-{\cal B}_R]}
               {E_c\exp[-{\cal B}_R]}
       = \frac{T^2}{2\eta}+o(1) \quad (R\to\infty).                  \tag{3}
$$
例如 $\eta=1/2,T=1$ 时规定值为一，同一 $Y/\sqrt V$ 撤去 (2) 的磁功趋于 $1/2$。在任何趋无穷的整数子列上若独立证明 (3) 偏离固定正量，就得到目标的非高斯子列。两项期望均只用精确临界、未改耦合的一盒普通白自旋。原无序态的磁极点残数、$\chi_\beta/u_a$ 和温列对接都已从实验中消去。[暖场上同类全空间试验 (11)–(13)](magnetic-response-bond-range.md)

## 实际两点决定的校准和剩余谱距离

$A$ 逐项非负，行和至多一，最大元至多 $C_l/R^3$。$G$ 的每行和至多 $C u_R$。此外 $G\mathbf1_{D_W}$ 及 $G\mathbf1_{D_B}$ 在 $D$ 上均至少为 $c_0 u_R$。从盒边每个站向内可取一个固定比例八分立方，立方对称与 MMS 的固定倍率和比较给这份磁量。只保留一种宇称可先向近邻平移一步，用 $G(i,j+e)\ge G(i,j)G(j,j+e)$，再舍去一格边缘；四周留在所需集合中的更小八分立方即可。故 $V\asymp R^3u_R$，$GA$ 的最小行和和最大行和夹出 $\Lambda\asymp u_R$。

$\mathsf B=G^{1/2}A G^{1/2}$ 对称，$GA$ 逐项正且与之相似，$\|\mathsf B\|_{2\to2}=\Lambda$。在 $A G$ 的正 Perron 向量 $f$ 上取 $\sum f=|D|$。由 $f=A G f/\Lambda$、最大元及行和界，$\|f\|_\infty\le C_l$。$w$ 在顶谱的相对磁权重为
$$
 \frac{(w^\mathsf T G f)^2}{V(f^\mathsf T G f)}\ge c_l>0.           \tag{4}
$$
分子由 $G w\ge c_0u_R$ 下盖，分母用上述行和及 $\|f\|_\infty$ 上盖。在 $t\Lambda<1$，(1) 左端按谱是 $(1-tE)^{-1}$ 在 $w$ 的磁谱上的平均；按非负幂级数严格递增，且 (4) 使其趋于无穷。各个其余谱值的贡献非负。因此解唯一，且 $\eta c_l\le1-t_R\Lambda\le\eta$。校准可以在任意大的 $R$ 上从有限矩阵完成。

写 $T_v=(I-v G A)^{-1}$。对 $0\le v\le t_R$ 有
$$
 \|T_v^\mathsf T w\|_\infty\le C_{l,\eta},\qquad
         \max_{i,j}|(T_v^\mathsf T A T_v)_{ij}|
                     \le C_{l,\eta}/R^3 .                            \tag{5}
$$
事实上 $(A G A)_{ii}\le C_l u_R/R^3$，即 $A G^{1/2}$ 的各行二范数平方上盖。用 $T_v^\mathsf T w=w+v A G^{1/2}(I-v\mathsf B)^{-1}G^{1/2}w$ 得首式。第二式的级数除 $A$ 外是 $(j+1)v^j A G^{1/2}\mathsf B^{j-1}G^{1/2}A$ 对 $j\ge1$ 的和，以这两行和共同的谱距离求和即得。这里容许屡次回到同一个胞和 $A$ 本身有负谱。

## 从降去的最近邻键回到原磁功

真实插入先把 $D_B$ 中每一黑站的六键各减 $t_R/6$，随后加对称核 $t_R A$。$t_R=O_{l,\eta}(1/u_R)$ 使所有途中耦合非负。令 $G^-$ 是只降键后同一 $D$ 的真实两点。GKS 把 $0\le G-G^-$ 逐项上盖于将**全格**从 $c$ 降到 $c-t_R/6$ 的两点差。由开头所引热稳定性，$\|G-G^-\|_\infty=o(u_R)$，此处用最大行和。负四阶在此降键图上的各原正槽均受未改临界值上盖。若以 $C_t^-=(I-tG^-A)^{-1}G^-$ 表降键后的二次参照，则
$$
     w^\mathsf T C^-_{t_R} w=V/\eta+o(V).
$$
这是两预解相减的乘积恒等式，两个外向量分别为 $T_{t_R}^\mathsf T w$ 和以 $G^-$ 替 $G$ 的同一非负向量，后者逐项至多前者。由 (5) 所花的双线性费用至多 $C_{l,\eta}|D|\,o(u_R)$。

给降键图逐步加 $A$，记终图为 $J$。由[正耦合的四槽与方差输运 (1)–(2)](positive-coupling-transport.md)，
$$
 \begin{split}
 0\le w^\mathsf T(C^-_{t_R}-G_J)w
      &\le C_{l,\eta}\frac{t_R}{R^3}d_{CR}(R^3u_R)^2
       \le C'_{l,\eta}\,d_{CR}V,\\
             -\kappa_{4,J}(Y)&\le C_{l,\eta}\,d_{CR}V^2 .            \tag{6}
 \end{split}
$$
两式在每个积分时刻把 $G^-$ 的非负传播因子上盖到 (5)；剩余内部两槽的总和由同一个固定临界平台接收。故真实终图的方差是 $V/\eta+o(V)$。对 $TY/\sqrt V$ 用非负白磁源的 Lee–Yang 对数矩上下盖，误差由 (6) 的第二式乘 $T^4/(24V^2)$ 支付。给定全部白号，已变的黑站分子场恰为 $(1-\lambda)L_x+\lambda\bar L_{B(x)}$，故真实终图磁功准确等于 (3) 的左边。各步可先固定 $R$ 在有限自由宿主证、再耗尽，或直接以有限支撑的正 Gibbs 权重改未改无限态。最后才令 $R$ 增长。

## 扣净原近邻热损后，偏离的方向和大小

记 $d_W=-\kappa_{4,c}(Y)/V^2$。仍用 (1) 的 $t_R$，$T\ne0$ 固定。只由降去原近邻键后的磁二点另算参照
$$
 L_R^-=\frac{T^2}{2V}w^\mathsf T(I-t_R G^- A)^{-1}G^- w ,
 \qquad W_R^{\rm obs}=\log
 \frac{E_c\exp[T Y/\sqrt V-\mathcal B_R]}{E_c\exp[-\mathcal B_R]} .
$$
对于所有充分大的 $R$，有两个固定正数 $c_{l,\eta,T},C_{l,\eta,T}$ 使
$$
              c_{l,\eta,T}d_W
                 \le L_R^--W_R^{\rm obs}
                 \le C_{l,\eta,T}d_W .                               \tag{7}
$$
(7) 无需假设任何子列已经高斯。$L_R^-\le T^2/(2\eta)$，所以真正磁功在每个有限尺度都从下方接近原二点的未降键参照。两参照的显式差只收撤去近邻真键的费用。

为证双侧强度，先比较黑白两种槽。对任何一枚原近邻 $ij$，只要其耦合保在 $[c/2,c]$，逐点有
$$
 -\kappa_4(\sigma_i,\sigma_b,\sigma_e,\sigma_f)
       \le C_c[-\kappa_4(\sigma_j,\sigma_b,\sigma_e,\sigma_f)] .     \tag{8}
$$
在 $ib$、$ef$ 两源流的未归一权中，左侧正是四标同通的权乘二，再除以两份共同真空配分。只看每边在各色的零、正偶或奇重，三权为 $1,\cosh J-1,\sinh J$。将第一色在 $ij$ 上的零或正偶改成奇，将奇改成正偶。源从 $i$ 改为 $j$，输出中的 $ij$ 一定开，原并图的所有已开边仍开，因此新四标同通。每份输出至多有两个输入，单边权比在上述温区有统一界。两端重合时仍按四个标签进行。将 $D_B$ 的每个黑站映到一枚相邻白站，重数有界，对所有磁槽分别用 (8)，得 $D_J(\mathbf1_D^4)\le C D_J(w^4)$，此处 $D_J=-\kappa_{4,J}$，该比较只需用在未改及降键图。

从降键图沿 $v\mathsf N$ 把原近邻键全部补回，$0\le v\le t_R$。四阶增键微分的六阶扣项非负，其余四项各把一个 $\mathbf1_D$ 槽换成 $\mathsf N G_v\mathbf1_D$。这个势逐站至多 $C u_R\mathbf1_D$，因为中间图受原临界图上盖，$\mathsf N$ 的行和至多一。故
$$
   D_c(\mathbf1_D^4)\le e^{C t_R u_R}D_{G^-}(\mathbf1_D^4),
   \qquad D_J(w^4)\ge D_{G^-}(w^4)\ge c_{l,\eta} D_c(w^4),           \tag{9}
$$
第二式的 $J$ 是 (2) 对应的真实终图，所用单调性仅在由 $G^-$ 加正核的这段。上侧的 (6) 则可全用 $D_c(\mathbf1_D^4)\le C D_c(w^4)$ 付费。最后写有限图的实 Lee–Yang 乘积 $\prod_j(1+q_j h^2)$，$2\sum q_j=\operatorname{Var}_JY$、$12\sum q_j^2=D_J(w^4)$。在 $h=T/\sqrt V$ 有 $\sup_j q_j h^2\le T^2/(2\eta)$。由 $x^2/[2(1+x)]\le x-\log(1+x)\le x^2/2$，真实对数磁功距其本态二次项的亏损与 $D_J(w^4)/V^2$ 双侧可比。二次项相对 $L_R^-$ 的额外亏损非负且受 (6) 上盖，得到 (7)。这把两色制备和轻度降温可能造成的偏差与原四点的大小在同一温度单位核算。

## 只记录六邻站的七种取值

若只用一个胞，可以把 (1) 的校准写成一个方差。此处取 $w=\mathsf N^\mathsf T\mathbf1_{D_B}$ 在白站上的权，$Y=\sum w_y\sigma_y$，于是 $Y=(6c)^{-1}\sum_{x\in D_B}L_x$。$w$ 在其支撑上介于 $1/6$ 与一。令 $X=\sum_{D_B}\sigma_x$、$n=|D_B|$、$V=E_cY^2$。用
$$
                 t_R=\frac{(1-\eta)n}{2V}                            \tag{10}
$$
所得 (3) 仍成立。确实 $Y$ 为 $X$ 的六个最近邻平移的平均，原临界红外界给 $\operatorname{Var}_c(X-Y)\le C n$。在 Fourier 空间差分乘子是 $1-\widehat P_1(k)$，其平方乘 $\widehat G_c(k)$ 有统一上盖，再用 Parseval。$V\asymp n u_R$，所以 $E X^2/V$、$E XY/V$ 都趋于一。当前矩阵的黑白块为 $\mathbf1_{D_B}w^\mathsf T/n$；相应二次权是 $t_R XY/n$。将 $X,Y$ 的归一二乘二磁协方差矩阵代入，其极限的四元均为一，正顶谱乘 $t_R$ 趋于 $1-\eta$，白磁方差比趋于 $1/\eta$。余下 (5)–(6) 原样适用。(7) 亦适用于 (10) 的真实 $L_R^-$，取连续谱余量即可。[三维原临界红外界](https://arxiv.org/html/2404.05700v2#S1.SS1)

令 $N_j$ 为 $D_B$ 中六邻白站有 $j$ 枚正号的黑站数，$j=0,\ldots,6$。此时 $Y=\sum_j(2j-6)N_j/6$；(2) 中将 $L_x$ 按 $L_j=c(2j-6)$ 分组，$\bar L=\sum_j L_jN_j/n$。因此在每个实际格距，只读这七个普通局部计数和未改的 $V$，就能实施 (10) 的有限剂量试验。它在物理上只保留一个胞的磁模，多个分离胞间的相互作用仍须用 (1) 的分胞版本。
