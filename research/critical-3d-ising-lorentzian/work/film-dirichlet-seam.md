# 两张镜面之间的真实边界 Hessian 与反足二阶差

取零场有限膜 $B=\Gamma\times C_n$ 及二覆盖 $C=\Gamma\times C_{2n}$，$n\ge4$，$\Gamma$ 为正时间耦合 $\beta$ 的有限自由截面。记 $K(s,t)$ 为从第零面对到第 $n$ 面的真实条转移，端配置为 $s,t$，$F=\log K$。在两端水平作用各自付半份后，交叉导数只来自普通自由条内的原 Ising 磁协方差。与[薄膜交换压强](film-seam-purity.md)中的无场自由条上核 $h$ 对照，以下是对**真实覆盖**端配置的准确平均，
$$
 d_{xy}=\beta^{-2}E_C[\partial_{s_x}\partial_{t_y}F(s,t)]
       =G_C((x,1),(y,n-1))-G_C((x,1),(y,n+1)).
                                                                    \tag{1}
$$
这里先把端的竖键场 $\beta s_x,\beta t_y$ 延拓为实数，再在真正的自旋端配置评价。实际联合端权为 $K(s,t)^2/Z_C$。若在两张固定镜面均施给定实场，第一等式仍以该有场的差协方差成立；下面的定量谱上界使用零场的整圈时间平移。

## 两个镜面同时折叠

关于第零面反射 $j\mapsto-j$，第 $n$ 面也逐点固定。给定 $s,t$ 后，两个开半条是条件独立、互为反射的相同 Ising 律。在 $a=(x,i),\ b=(y,n-j)$ 取两个正半条内点，$1\le i,j<n$。跨半条的期望是各条件均值乘积，因此
$$
 E_C\operatorname{Cov}_{s,t}(\sigma_a,\sigma_b)
       =\tfrac12 E_C[(\sigma_a-\sigma_{\theta a})
                         (\sigma_b-\sigma_{\theta b})]
       =G_C(x,y;n-i-j)-G_C(x,y;n-i+j).                              \tag{2}
$$
零场简记 $G_C(x,y;k)$ 为时间差 $k$ 的二点。一般镜面对称场下，中项用普通乘积亦成立，因为每个差变量均值为零。式 (1) 为 $i=j=1$，由边界场两次求导即得。该核逐项非负，因为每个确定的条条件场仍满足 FKG。

也可用一份二覆盖的无源整数电流，把整个时间圈折到 $[0,n]$。揭示所有连接任一固定端面的折叠分量，记剩余内域为 $L^\circ$。镜面换源给
$$
     G_C(a,b)-G_C(a,\theta b)=E\,G_{L^\circ}(a,b).
$$
对同半边两源，折叠源分量一旦碰到任一端面，沿到该面的路改换 $b$ 所在半边；跨半边的源记录必碰这两个面之一。把镜面分量完整揭示，余边在两半各留一张同温度的自由图，未碰项给上式。这个图形识别只约束来自真实覆盖的端平均。[原折叠真空的磁腿披露](folded-vacuum-dirichlet.md#揭示附着到镜面的全部分量) · [Duminil-Copin–Panis，反射电流换源](https://arxiv.org/html/2404.05700v2#S2.SS2)

对于跨面两格点 $(x,0),(y,n)$，还有不用连续边界字段的识别。给定两端面其余全部自旋，记 $\mathcal J_{xy}$ 为这两个自旋真实条件联合概率的四格对数胜算除以四。二覆盖的端密度是 $K(s,t)^2/Z_C$，故
$$
                       \mathcal J_{xy}=\tfrac12\Delta_{s_x}\Delta_{t_y}F.
$$
例如 $\Delta_{s_x}$ 是将该号从负改正的有限差。固定其余端场，仅改变这两个字段时，条内 $\sigma_{x,1},\sigma_{y,n-1}$ 的非归一两点列联表按行列各自乘 $e^{\delta h\,\sigma}$。它的行列式不变，归一后协方差仅乘两个配分函数比的平方。将两场在 $[-\beta,\beta]$ 中移动，这个平方比介于 $e^{-8\beta}$ 与 $e^{8\beta}$。沿字段矩形积分，并在原两面条件律上平均，得到
$$
                 2e^{-8\beta}\beta^2 d_{xy}
          \le E_C\mathcal J_{xy}
          \le 2e^{8\beta}\beta^2 d_{xy}.                             \tag{3}
$$
所以 Dirichlet 核确实控制两张真实反足面上、给出其余边界符号后的直接有效耦合。整面集体换接是一项不同的压强读数。

## 任意非负反足锁边只会压低端面的反对称传播

在两面任意位置加入真实非负耦合 $\sum_x\lambda_x s_xt_x$，允许 $\lambda_x=\infty$ 表示两点合一。更一般，可在固定镜面顶点之间加入任意非负边。记所获二覆盖律为 $C^\lambda$。则对正半条任意 $a,b$，有
$$
     0\le E_{C^\lambda}\operatorname{Cov}_{s,t}(\sigma_a,\sigma_b)
         \le E_C\operatorname{Cov}_{s,t}(\sigma_a,\sigma_b).        \tag{3a}
$$
左边沿任何锁边的耦合增大单调下降。

为证，对每一对镜像内点记重叠 $\tau_z=\sigma_z\sigma_{\theta z}$。固定 $\tau$ 后，正、负重叠域上各有一份独立自由 Ising 符号；全体镜面站都属于正域。域内镜像成对的键耦合加倍，镜面原水平键与新锁边各保留一次。负域的符号给
$\tfrac12 E[(\sigma_a-\sigma_{\theta a})(\sigma_b-\sigma_{\theta b})\mid\tau]=2\mathbf1_{a,b\in D_-}G_{D_-,\,2\beta}(a,b)$，这是 $\tau$ 的递减函数。重叠边际权为 $Z(D_+)Z(D_-)$，满足 FKG 格条件：零场配分的对数对留边集合超模且递增，由 GKS 给出；诱导域的并集可能多收额外正边，交集精确，故两项各对站集合超模。固定镜面站不改变此性。在正域中增添一枚镜面端边 $u v$ 的配分乘数为 $\cosh\lambda[1+\tanh\lambda\,G_{D_+}(u,v)]$，随 $\tau$ 递增。逐根增边的 FKG 比较和 (2) 的条件两半分解即证 (3a)。已加过正边时，对该边再添一个正增量同样成立，硬锁由有限图极限取得。

因此若把除 $U\subset\Gamma$ 外的全部反足站对锁成相等，只让 $k=|U|$ 枚站可独立选择两端的号，真正的底/盖交换压强 $D(U)$ 满足
$$
     0\le D(U)
       \le C_\beta e^{C_\beta k+C_\beta k^2 q(n-2)}
                      \sum_{x,y\in U} d_{xy}.                     \tag{3b}
$$
具体 $D(U)=\log\big[\sum_{s=t\ {\rm off}\ U}K(s,s)K(t,t)/
                                 \sum_{s=t\ {\rm off}\ U}K(s,t)^2\big]$。由真实对称正转移，$L(s,t)=\log[K(s,s)K(t,t)/K(s,t)^2]\ge0$，而 $D(U)=\log E_{C^{\lambda}}e^{L(s,t)}$，此处锁住 $U$ 外。若 $U=\{x\}$，当两自旋不同时 $L=2\mathcal J_{xx}$，其余时刻为零。$U$ 内未装锁边，故 (3) 的局部条件比较及 (3a) 给 $E_{C^\lambda}\mathcal J_{xx}\le C d_{xx}$，由有限能 $\sup L\le C_\beta$，从而 $D(\{x\})\le C_\beta d_{xx}$。

一般情形，以各坐标一次只翻一站的两条路径展开 $L$。只能在 $U$ 中起矩形，其绝对值至多 $\sum_{x,y\in U}2\sup\mathcal J_{xy}$，上确界只在相对于原边界更动 $U$ 内的两份号上取。DSS 给各 $\mathcal J_{xy}\le C_\beta q(n-2)$。下文 (9a) 前的双副本改场比较给该上确界至多为原 $\mathcal J_{xy}$ 的 $e^{C_\beta k}$ 倍。再用 $E_{C^\lambda}\mathcal J_{xy}\le C_\beta d_{xy}$ 与 $\log E e^L\le e^{\sup L}E L$ 即得 (3b)。特别地，所有单站独立放开时的交换压强之和仅为 $O(|\Gamma|q(n)/n^2)$，固定面积比时趋于零；同时放开整个面时的交换压强由 (5) 保持正数。这个有限站结论直接对真实接缝的压强使用双面 Dirichlet 差。

对无界 $k$ 还可利用孔在横面上的稀度。固定 $U$ 外全部相等的面符号 $w$，剩余正矩阵记作 $K_w(s_U,t_U)$。原两份条件配分是 $(\operatorname{Tr}K_w)^2$ 与 $\operatorname{Tr}K_w^2$，所求 $D(U)$ 由各 $w$ 上这两个量之比的对数上界控制。对 $\pi_w(s_U)\propto K_w(s_U,s_U)$ 做原来的 FKG 共用随机数比较；$\pi_w$ 正好是底膜给定其余接缝号后的真实边际，条件协方差由 DSS 及 GKS 上盖为原零场 $A_{xy}=G_B((x,0),(y,0))$。条件条的 Hessian 依旧受 $h_{xy}$ 上盖，而 Cauchy–Schwarz 及横域单调给每一项 $h_{xy}\le h_n^\infty$。因此
$$
                    D(U)\le 2h_n^\infty\sum_{x,y\in U}A_{xy}.     \tag{3c}
$$
若开孔为固定宽比内的 $k$ 个格点，彼此间距至少 $c n/\sqrt k$，在二维环上按孔距逐壳求和，利用 $p<2$ 的 Potter 内包络及周期像的 $O(q(n))$ 尾，每个孔的非对角 $A$ 行和至多 $C_M k q(n)$。于是 $D(U)\le C_M h_n^\infty[k+k^2 q(n)]$。只用 $h_n^\infty\le C q(n)$，也已有 $k=o(1/q(n))$ 时压强趋零，$k=O(1/q(n))$ 时压强有界。这里的孔数可以无界；全接缝有 $\asymp_M n^2$ 个站。

## 反足热谱支付两次边界法向差

原真空归一的有限截面转移写作 $e^{-H}$，能级为 $E_r$，$Z_x$ 是切片自旋。对任意实横权 $v$ 写 $A=\sum v_x Z_x$。谱展开并交换 $r,l$ 后，$k$ 面二点为
$$
 G_C(v,v;n-k)=\frac1{P(2n)}
   \sum_{r,l}e^{-n(E_r+E_l)}|\langle r,A l\rangle|^2
                                    \cosh[k(E_r-E_l)] .
$$
因此 (2) 的矩阵在零场半正定，谱权的乘数是 $2\sinh(i\Delta E)\sinh(j\Delta E)$。当 $i,j\le n/8$，
$$
 0\preceq d^{\,i,j}\preceq C\,ij\,n^{-2}G_C(\lfloor n/2\rfloor),\qquad
 d_{xx}\le C n^{-2}q(n)                                            \tag{4}
$$
其中右侧的点态界用 $q(r)=r^{-p}\ell(r)$、$p>1$；前式对全部横权及大 $n$ 成立。确实用 $|\sinh(i z)|\le i|z|e^{i|z|}$ 后，$n^2 z^2e^{n|z|/4}$ 被固定常数乘 $\cosh(\lfloor n/2\rfloor z)$ 上盖。最后对轴向半周二点使用真实覆盖的周期展开与 $p>1$ 的可和尾。固定剩余小 $n$ 可增大常数。[覆盖磁腿的周期展开](film-pressure-bound.md)

所有横向点一起求和也有独立于面积的精确算子控制。仍令 $A=\sum_x v_x Z_x$，用真对称转移 $T$、覆盖热态 $\omega_{2n}$ 定义
$$
               Q(v)=\omega_{2n}([T A T^{-1},A]).
$$
在上述相同的谱和中，其乘数为 $2\sinh(n\Delta E)\sinh(\Delta E)$。所以 $Q$ 正，$d(v,v)$ 对应的乘数只是再乘以 $\sinh(\Delta E)/\sinh(n\Delta E)$，零差能处用连续延拓。此比至多 $1/n$。另一方面，写 $T=A_s e^{\kappa\sum_x X_x}A_s$ 至公用正数，$A_s$ 为原横键的对角半层，$X_x$ 翻一枚自旋，$\tanh\kappa=e^{-2\beta}$。若 $y\ne x$，则 $[T Z_xT^{-1},Z_y]=0$，因为共轭后的非对角作用仅在 $x$；本站上恰为 $2\sinh(2\kappa) A_sX_xA_s^{-1}$。于是任意有限自由截面均有
$$
    0\preceq d\preceq \tfrac1n\operatorname{diag}(w_x),\qquad
    w_x=2\sinh(2\kappa)\omega_{2n}(A_sX_xA_s^{-1})\in[0,C_\beta].
                                                                    \tag{4a}
$$
局部半层比只涉及本站有限条横键给统一上盖，非负性亦可从单点 $Q$ 的正谱读出。特别 $\sum_{xy}d_{xy}\le C_\beta |\Gamma|/n$。这一估计逐截面成立，无需原磁核的幂次、空间周期或层间极限。

可在 (4a) 的正谱和中保留其局域振子测度：$d$ 的通道权是 $[\sinh\omega/\sinh(n\omega)]\,dQ(\omega)$，其中 $dQ$ 为上面的正矩阵值谱。对 $|\omega|>A/n$，$n\sinh\omega/\sinh(n\omega)\le C(1+A)e^{-A/2}$，$n\ge4$。因而每个横向向量在这枚反足核中都只保留低相对频率，误差由单点振子强度之和支付。具体到两面其余字段已给定的局部有效耦合，(3) 与 (4a) 给 $\sum_{xy}E_C\mathcal J_{xy}\le C_\beta |\Gamma|/n$。

## 为什么压强不能直接改用这枚核

在 $\beta_c$ 取横截面半宽 $Mn$，固定 $M>0$，记 $D_0=2\log P(n)-\log P(2n)$，这里 $P(n)=\operatorname{Tr}e^{-nH}$。真实奇能窗给 $nm_1\le C_M$，故
$$
                D_0\ge\log P(n)\ge\log(1+e^{-nm_1})\ge c_M>0.     \tag{5}
$$
在正则 $1<p<3/2$ 上，(5) 对全部大 $n$ 成立，亦无需先假设普通磁化高斯。[固定自由截面比例的奇磁谱](interior-cylinder-scale.md)

若将[接缝上界 (8)](film-seam-purity.md#用实际底膜报告控制切片协方差)中的自由条 $h$ 直接换成任何固定常数乘 (1) 的 $\beta^2 d$，则 (4) 及 $g_x=G_C((x,0),(x,n))\le C q(n)$ 要给 $D_0\le C|\Gamma|q(n)/n=O_M(n q(n))\to0$，同 (5) 矛盾。即使只要求增大系数 $a_n$ 后可换，也至少需要 $a_n\ge c_M/[nq(n)]^2$。实际未换的 (8) 进一步说明，取两者的平均对角值，
$$
 \frac{\operatorname{Tr}(\beta^2 d)}{\operatorname{Tr}h}
      \le C_M[n q(n)]^2\ \longrightarrow 0 .                       \tag{6}
$$
这给出了同一个有限几何内，典型覆盖端字段怎样压低普通自由条面对面的磁传播。相应的无限横面自由条轴向二点无条件满足 $h_n^\infty\ge c_M/[n^4q(n)]$。若还假设原磁化的 Riesz 切向高斯，在其超面积 $D_0$ 下盖适用的每个充分大固定 $M$，同一推导把 (6) 的右侧再除以 $(\log M)^2$，常数除去几何面积比例后可同 $M$ 无关。这些估计没有把共同端场的 Dirichlet 平均识别为独立底膜端点的换接费用。一个仅用 $d_{xx}/g_x$ 这类相对曲率的压力比较不受 (5) 的反例排除，其成立仍需原格输入。

## 原交换实际需要哪一种离散边界记录

零场下记 $A_{xy}=G_B((x,0),(y,0))$。在[打开接缝的 FKG 共用随机数证明](film-seam-purity.md#打开普通膜和二覆盖)中，每份矩形差的两端可沿**一次只改一格**的单调路径行走。固定坐标次序，在 $a(v')\le a(v)$、$b(v')\le b(v)$ 时，先列出左面全部翻号，再列出右面全部翻号；有限差的逐步望远镜求和给一个个 $\Delta_{s_x}\Delta_{t_y}F$，它在去掉 $x,y$ 的实际离散边界字段上评价。若 $v'<v$ 的次序反向，将两边同步反排。全部共用输入坐标的增量，包括每一次的 $1/2$ 权，一起定义一份在 $(x,y,\hat s,\hat t)$ 上的正测度。对测试 $s_x t_y$，每个相关的小矩形的差恰为四，独立两端逐步合并后净增量为 $A_{xy}$。所以该正测度在 $(x,y)$ 的质量**恰为** $A_{xy}/4$。给定这对坐标后的边界律记为 $\omega_{xy}$，零质量对可略去。

由于 $\mathcal J_{xy}=\Delta_{s_x}\Delta_{t_y}F/2$，得到只含普通格点电极的精确线性预算
$$
    2\{E F(s,s)-E F(s,t)\}
                 =\sum_{xy} A_{xy} E_{\omega_{xy}}\mathcal J_{xy}
                 \ \ge D_0.                                       \tag{7}
$$
对照的真实覆盖律 $\nu_{xy}$ 是两固定镜面去掉所指两自旋后的原边际。两者都有普通有限图含义，$\nu_{xy}$ 对所有其余字段严格为正。置 $W_{xy}=d\omega_{xy}/d\nu_{xy}$，再以真权 $A_{xy}\mathcal J_{xy}\,d\nu_{xy}$ 归一选一对边界站及其余字段，记作 $E_* $。则 (3)、(7) 给
$$
      E_* W_{xy}\ \ge\
              \frac{D_0}{C_\beta\operatorname{Tr}(A d)} .          \tag{8}
$$
因此 (7) 中的反对称磁腿可以由 (1) 的真覆盖二阶差读取，但还同时乘有这个显式的、由两种真实离散字段律决定的权。

在 $1<p<3/2$，(4) 给 $d_{xy}\le C q(n)/n^2$。周期展开让 $|x-y|_\infty\le n$ 内每行 $A$ 至多 $C n^2 q(n)$，外面每项至多 $Cq(n)$。同 (4a) 及非负性结合，
$$
      \frac{\operatorname{Tr}(A d)}{|\Gamma|}
                   \le C[q(n)^2+q(n)/n]                            \tag{9}
$$
对所有自由截面一致。若只看半宽 $Mn$ 的固定宽比，整个 $A$ 行和也至多 $C_M n^2 q(n)$，故右侧可改为 $C_M q(n)^2$。由 (5)、(8)，在这种确定几何内，按真实局部交互选取的 $E_*W_{xy}$ 至少为 $c_M/[nq(n)]^2$。这项必需的放大无需猜测外场格点的典型大小，也无须假设原磁化高斯。

还有不依两份字段密度具体表达的改号下界。在任意外场 $H$ 的同一普通铁磁图中，取两份独立副本，条件于它们相等的全部站及其确定符号。剩下的异号域自旋是耦合 $2J$ 的零场自由 Ising。因此 $\operatorname{Cov}_H(\sigma_u,\sigma_v)$ 是 $2\mathbf1_{\{u,v\ {\rm 在异号域}\}}G_{\rm 异号域,2J}(u,v)$ 的非负期望。将 $H$ 改成 $H+\delta$ 所需的双副本倾斜只看一致站，归一密度介于 $e^{-4\|\delta\|_1},e^{4\|\delta\|_1}$。故任意这种场改动都使任一截断磁腿至多放大 $e^{4\|\delta\|_1}$ 倍。在 (3) 的确定端字段中改 $k$ 个其余端号，给条内的总改场至多 $2\beta k$，所以两针有效耦合至多放大 $e^{8\beta k}$，有限矩形积分保留同一界。

逐 $(x,y)$ 任意耦合原 $\nu_{xy},\omega_{xy}$ 字段。先按上述 $\mathcal J_{xy}$ 加权的真覆盖选择 $(x,y)$ 与 $\nu_{xy}$ 字段，再依该耦合的条件律选 $\omega_{xy}$ 字段；记两张其余端点表的 Hamming 距离为 $H_{\rm end}$。(7)、(8) 及刚得的逐场比较给
$$
             E_* e^{8\beta H_{\rm end}}
                   \ge\frac{D_0}{C_\beta\operatorname{Tr}(A d)}
                   \ge\frac{c_M}{[nq(n)]^2}.                      \tag{9a}
$$
若对全部相互作用正权记录只允许改动至多 $k_n$ 个其余端号，则 $k_n\ge[2\log(1/(nq(n)))-O_M(1)]/(8\beta)$。这排除了用固定数目的离散端点修正把真实交换场一律还原为典型覆盖场。指数矩约束容许少量大改动承担费用。

## 同一端面条件律中的非线性传播

把真实覆盖的两张反足面展成一组普通符号 $z=(s,t)$，只在这两面上作条件概率。设 $m_i=E[z_i\mid z_{\ne i}]$，定义单站条件得分
$$
             L_i=\frac{z_i-m_i}{1-m_i^2}.
$$
原有限度有限能使分母一致离零。对任意图上函数 $f(z)$，给定其它面符号后，$E[L_i f\mid z_{\ne i}]=[f(+)-f(-)]/2$。因此 $E L_i z_j=\delta_{ij}$，并且 $L_i$ 与其余站的任意可测函数正交。

对分居两面的一对 $i,j$，给出其余全部面符号，记剩余二元表为 $p_{ab}$，行、列和为 $p_a,p_b$。写 $\Delta=\det(p)\ge0$，则 $p_{ab}=p_a p_b+ab\Delta$。按 $L_i=a/[2P(z_i=a\mid z_j=b,\mathrm{rest})]$ 直接求和得
$$
  -E[L_i L_j\mid\mathrm{rest}]
    =-\tfrac14\sum_{a,b=\pm1}ab\,\frac{p_a p_b}{p_{ab}}
    =\tfrac{\Delta}{4}\sum_{a,b=\pm1}p_{ab}^{-1}.                  \tag{10}
$$
有限能使四种联合概率各有一致正下界；$\Delta=p_{+-}p_{-+}(e^{4\mathcal J_{ij}}-1)$，条件有效耦合亦一致有界。因此矩阵 $N_{ij}=-E L_iL_j$ 在跨面时逐项同 $d_{ij}$ 双边可比，常数只依原温度。式 (10) 描述的是所有微观端点都可见时真正的离散条件得分。

现在取半宽 $Mn$ 的固定比例自由截面，并在中央小盘放一组非负 $u_x$，以 $\sum u_x\asymp q(n)^{-1/2}$、$\max u_x\le C/[n^2\sqrt{q(n)}]$ 归一。记覆盖的两面全协方差为
$$
       C=\begin{pmatrix}A_c&B_c\\ B_c&A_c\end{pmatrix}.
$$
两个对角块相同，$B_c\succeq0$ 来自反足热谱，$A_c\pm B_c$ 正定来自全支撑。取固定足够大的 $M$，原周期上盖及自由厚管内区下盖分别给 $u^{\mathsf T}A_cu\le C_M$、$u^{\mathsf T}B_cu\ge c_M>0$；此处仍仅用 $1<p<3/2$ 的正则原磁腿。用一整圈的协方差行和还有 $\|A_c\|_{\rm op}\le C_M n^2q(n)$。置 $v=A_cu\ge0$，于是 $\|v\|_2^2\le C_M n^2q(n)$。令 $L_s(v),L_t(v)$ 表两面的 $v$ 加权得分，$\mathsf P$ 为向**两面所有线性自旋**张成空间的正交投影。由 (4a)、(10) 及 $v\ge0$，
$$
     -C_M n q(n)\le E[L_s(v)L_t(v)]\le0 .
$$
但 $E[L_i z_j]=\delta_{ij}$ 使它们的线性投影交叉为 $C^{-1}$ 的对应块，具体有
$$
 E[(\mathsf P L_s(v))(\mathsf P L_t(v))]
     =-\tfrac12 v^{\mathsf T}[(A_c-B_c)^{-1}-(A_c+B_c)^{-1}]v
     \le -u^{\mathsf T}B_c u .                                    \tag{11}
$$
要验证末式，在 $X=A_c^{-1/2}B_c A_c^{-1/2}$ 的谱上用 $0\le X<I$ 及 $X/(1-X^2)\succeq X$，再代入 $v=A_cu$。所以在同一实际薄膜上无条件有
$$
        E[((I-\mathsf P)L_s(v))((I-\mathsf P)L_t(v))]
                       \ge c_M-C_M n q(n).                         \tag{12}
$$
在 $p>1$ 时右边保留正常数。这是两个实际离散条件得分中、扣去两面全部线性回归后剩余的正跨面响应。它定量区分了覆盖 Dirichlet 端耦合与两面普通磁协方差的逆核。得分由全体微观面自旋决定，当前也未取得其加权自方差的尺度无关上盖；(12) 本身不构成固定线性四磁源的非高斯证明。

对偶地，可以保留两份一致有界的真实磁化。令 $\mathcal I=E[L L^{\mathsf T}]$ 为所有端点得分的 Gram 矩阵，因 $E[L z^{\mathsf T}]=I$ 有 $\mathcal I\succeq C^{-1}>0$。记 $\mathsf P_L$ 为向全部得分线性张成空间作投影，则端点自旋经该投影后的 Gram 矩阵恰为 $\mathcal I^{-1}$。以两个相同端面中的指标相配，写
$$
          \mathcal I=\begin{pmatrix}J&-N\\-N&J\end{pmatrix},
               \qquad W=J^{-1/2} N J^{-1/2}.
$$
通过只同左面原自旋作回归即有 $J\succeq A_c^{-1}$。而 (3)、(4)、(10) 使 $0\le N_{xy}\le C d_{xy}\le C q(n)/n^2$ 逐项成立。固定半宽 $Mn$ 时，$\|N\|_{\rm HS}\le C_M q(n)$、$\|J^{-1}\|_{\rm op}\le C_M n^2q(n)$，所以
$$
               \|W\|_{\rm HS}\le C_M[nq(n)]^2=o(1).                \tag{13}
$$
若用这个**实际离散条件得分**的 Gram 阵作一个普通 Gaussian 的精度，其左右两面的典型相关为 $W$ 的奇异值；先以 $J^{1/2}$ 作同面换基再对角化 $W$ 即得。因此这份参照 Gaussian **两整面的互信息**为 $-\tfrac12\log\det(I-W^2)\le C_M[nq(n)]^4$，连全部微观格点的联合分布都可在总变差中由两个边际的独立乘积逼近。

对于真正端面磁化 $X=u^{\mathsf T}s,\ Y=u^{\mathsf T}t$，其得分投影的交叉为 $\mathcal I^{-1}$ 的跨面块作用于 $u$；该块为 $J^{-1/2}W(I-W^2)^{-1}J^{-1/2}$。由 $u^{\mathsf T}J^{-1}u\le u^{\mathsf T}A_cu\le C_M$，
$$
     |E[(\mathsf P_L X)(\mathsf P_LY)]|\le C_M[nq(n)]^2,\qquad
     E[((I-\mathsf P_L)X)((I-\mathsf P_L)Y)]
                 \ge c_M-C_M[nq(n)]^2 .                            \tag{14}
$$
这里两枚剩余量的真正均方范数都由各自原磁盘的方差上盖。它们正交于两面所有单站条件得分，仍传递固定份额的原跨面磁关联。这使 (12) 的失配也能在有界均方的观测上读出；将该集体传播量进一步同换接压强比较仍有缺口。

## 真实两面的整份信息与任意小块中的条件信息

上述差别也完全出现在原覆盖自旋概率中。采用自然对数，固定同一足够大的宽度比、$1<p<3/2$，则
$$
 I_C(s;t)\ge c_M>0,\qquad
 \sum_{x,y} I_C(s_x;t_y\mid s_{\ne x},t_{\ne y})
                                \le C_M[nq(n)]^2 .                   \tag{15}
$$
第一式用上述 $X,Y$ 的正协方差和一致四矩。将两磁盘各自截断于固定的充分大对称区间，仍保留一半协方差；在两面独立乘积律该有界乘积的均值为零。总变差及 Pinsker 遂给定额。第二式对每个已给其余符号的二元表用 $p_{ab}=p_a p_b+ab\Delta$。有限能将它相对两边际乘积的 KL 上盖于 $\chi^2$ 距离 $C_\beta\Delta^2\le C_\beta\mathcal J_{xy}^2$。DSS 与 (3) 的确定字段积分给 $\mathcal J_{xy}\le C_\beta G_{L}((x,1),(y,n-1))\le Cq(n)$。而 (3)、(4) 给 $\sum E_C\mathcal J_{xy}\le C_M n^2q(n)$，即得 (15)。

任意将各完整端面分成互不相交的小块 $U_\alpha,V_\gamma$，每块最多 $k=k_n$ 个站；形状可依 $n$。当 $k=o(\log n)$ 时，
$$
 \sum_{\alpha,\gamma}
 I_C(s_{U_\alpha};t_{V_\gamma}\mid
                    s_{U_\alpha^c},t_{V_\gamma^c})
       \le C_M k^2 e^{C_\beta k}[nq(n)]^2=o(1).                    \tag{16}
$$
固定块对及块外字段。该两块联合表中任何四个行列排列的对数交叉比，其模至多
$D=4\sum_{x\in U,y\in V}\sup_{\mathrm{块内}}\mathcal J_{xy}$，由在两边单格翻号的两条路径作望远镜即得。这给任一行条件概率与另一行条件概率逐项比在 $[e^{-D},e^D]$，因为两行似然比的最大、最小比至多 $e^D$ 且归一均值为一。与行的混合比较，联合律相对两边际乘积也在相同范围。$D\le C k^2q(n)=o(1)$，所以条件 KL 至多 $C D^2$。有限能使任一块内剩余配置的条件概率至少 $e^{-C_\beta k}$，进而 $D^2\le C k^2e^{C_\beta k}\sum_{x\in U,y\in V}E[\mathcal J_{xy}^2\mid\mathrm{块外}]$。对块外平均并将所有块对求和，每一原站对只付一次，得 (16)。这两个极限同时成立于同一真实有限膜。所有小块对的全条件信息可趋零，而两整面的信息保持定额。
