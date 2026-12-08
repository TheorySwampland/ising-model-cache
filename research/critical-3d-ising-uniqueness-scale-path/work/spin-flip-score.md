# 单站翻转分数把相互作用的距离传给红外二次响应

设临界零场自由 Ising 态的权重采用无量纲键 $J_{xy}$，写 $h_x=\sum_y J_{xy}\sigma_y$，$\rho_x=\exp(-2\sigma_xh_x)$。令 $D_x F=(F|_{\sigma_x=+1}-F|_{\sigma_x=-1})/2$。保留原构形，在每个站上测量
$$
 S_x=\frac{\sigma_x-\tanh h_x}{1-\tanh^2 h_x}
     =\tfrac12\sigma_x(1+\rho_x).
$$
在最近邻模型，$S_x$ 只读取自身和六个邻点。其一站、两站响应都可与任意有界磁化观测同时测量。以 $f_x=f(x/R)$ 记光滑紧支实函数取样，以下二次响应在最近邻模型收敛到局域梯度形式；对 $J(z)\sim j|z|^{-3-\alpha}$、$0<\alpha<2$，则收敛到非局域分数形式。后者包含共同讨论中的 $\alpha=3/2$；若用 $\ell^1$ 距离定义键，分数核中的距离亦取 $\ell^1$。[短程性的跨尺度传递](https://github.com/ACACIA0047/research-discussion/blob/main/topic/approximate-renormalization/short-range-transport.zh.md)

## 同时翻转两个站产生的正差

对任意局域有界 $F$，一次 DLR 条件化给 $E[S_xF]=E[D_xF]$，特别 $E S_x=0$、$E S_x\sigma_y=\delta_{xy}$。对 $x\ne y$，同时翻转二站的概率比为
$$
 \rho_{xy}=\rho_x\rho_y e^{4J_{xy}\sigma_x\sigma_y}.
$$
在离散二阶差分的四项中分别作对应翻转换元，即得
$$
 E[D_xD_yF]=E[T_{xy}F],\qquad
 T_{xy}=\tfrac14\sigma_x\sigma_y(1+\rho_x+\rho_y+\rho_{xy}).
$$
因此二阶响应减两份单站分数的乘积，逐构形等于
$$
 K_{xy}=T_{xy}-S_xS_y
   =\tfrac14\sigma_x\sigma_y\rho_x\rho_y(e^{4J_{xy}\sigma_x\sigma_y}-1)\ge0.        \tag{1}
$$
当且仅当 $J_{xy}=0$ 时 $K_{xy}=0$。对不互邻的一组不同站点，联合翻转概率比完全分解；对它的每个子集换元得到 $E[(\prod S_x)F]=E[(\prod D_x)F]$。这些式子在任一 Gibbs 态成立，允许无穷多可和的远键。利用一次条件化也可把二点系数写成
$$
 a_{xy}=E K_{xy}=-E S_xS_y
 =\tfrac12\sinh(2J_{xy})[\cosh(2J_{xy})-G(x,y)\sinh(2J_{xy})].                    \tag{2}
$$
事实上 $D_x S_y=-e^{-2\sigma_y(h_y-J_{xy}\sigma_x)}\sinh(2J_{xy})/2$。将该指数写为 $\rho_y e^{2J_{xy}\sigma_x\sigma_y}$ 并翻转 $y$ 即得 (2)。特别对长键 $a_{xy}/J_{xy}=1+O(J_{xy})$ 一致成立。

## 带磁化观测的局域与非局域极限

取 $\delta_{xy}f=f_y-f_x$。在原三维最近邻模型有以下 $L^2$ 极限
$$
 \frac1{2R}\sum_{x\ne y}\delta_{xy}f\,\delta_{xy}g\ K_{xy}
       \longrightarrow a_{0e_1}\int\nabla f\cdot\nabla g .                         \tag{3}
$$
每个方向只剩原始一步键，Taylor 展开后的权为 $R^{-3}\partial_i f\partial_i g$。平移不变自由态中，局部有界键函数 $K_{x,x+e_i}$ 的协方差在大间距趋零。例如对有限支撑函数，用逐坐标振荡的正权自旋和加减该函数均为单调，再应用 FKG，可用两支撑间的二点函数之和上盖协方差绝对值。于是加权空间平均的方差趋零。只取支撑有正距离的两个窗，二阶翻转响应与两个一站插入的差对每一构形、所有充分大的格宽精确为零。

在平移不变的可和长程模型，若对某一范数 $J(z)\sim j\|z\|^{-3-\alpha}$，则
$$
 \frac{R^{\alpha-3}}2\sum_{x\ne y}\delta_{xy}f\,\delta_{xy}g\ K_{xy}
 \longrightarrow \frac j2\iint
 \frac{(f(v)-f(u))(g(v)-g(u))}{\|u-v\|^{3+\alpha}}\,du\,dv
 \quad\text{于 }L^2 .                                                              \tag{4}
$$
证明使用带权经验测度 $M_R=R^{-3}\sum_x\rho_x\delta_{x/R}$。$\rho_x$ 一致有界，$E\rho_x=1$。翻转 $x$ 得 $E[\rho_x\rho_y]=E[\rho_y e^{4J_{xy}\sigma_x\sigma_y}]$，故 $|\mathrm{Cov}(\rho_x,\rho_y)|\le C J_{xy}$。可和性即给 $M_R$ 在紧支测试上依均方趋于 Lebesgue 测度。在固定 $\epsilon R<|x-y|<MR$ 的区域，(1) 给 $K_{xy}=J_{xy}\rho_x\rho_y(1+O(J_{xy}))$。两份 $M_R$ 的张量积因而给 (4) 的截断积分，可先用连续截断及张量函数逼近；局部总质量有确定上界。近端由一阶差分乘积和 $K_{xy}\le C J_{xy}$ 一致付 $C\epsilon^{2-\alpha}$，远端由紧支撑付 $CM^{-\alpha}$，所以也是均方收敛。

(3)、(4) 都能乘任何与原构形共同测量的一致有界 $F_R$ 后取期望。被积的 $E[K_{xy}F_R]$ 恰是 $E[D_xD_yF_R]-E[S_xS_yF_R]$；两个原始量都未改律。对两个正的分离窗，也可直接用双站权 $f_xg_y$。此时最近邻差逐格为零，长程模型按 $R^{\alpha-3}$ 归一后却趋于正数 $j\iint f(u)g(v)\|u-v\|^{-3-\alpha}du\,dv$，有界旁观量照样保留。这给带原磁场的响应区别，无需假定磁二点的幂指数。

## 一站分数的涨落和磁场响应采用不同的归一化

现在固定最近邻模型，取 $Q_R(f)=R^{-3/2}\sum_x f_x S_x$。式 (2) 给出精确有限支撑协方差，零动量系数为 $c_0=E S_0^2-6a_{0e_1}$。有 $c_0>0$，而且对一切实有限向量 $t$ 有 $\mathrm{Var}(\sum_x t_x S_x)\ge c\sum_x t_x^2$。为证此点，给定偶子格时，奇站自旋条件独立，条件方差均有确定正下界 $v_*$。 每个偶站 $x$ 的 $S_x$ 是六邻点多重仿射函数，对六个奇邻点的最高次项系数为 $\sigma_x(\sinh 2\beta_c)^6/2$。奇站的 $S_y$ 在此条件下只对 $\sigma_y$ 线性；另一偶站不含同一组六邻点。用各奇站自旋减其条件均值所成的乘积正交展开，这个最高次系数保持；对每个偶站都可保留该项的方差，下界为 $v_*^6(\sinh 2\beta_c)^{12}\sum_{x\ \mathrm{偶}}t_x^2/4$。对换两类站后取两下界之半和即可。

$Q_R$ 沿全部尺度趋于强度 $c_0$ 的高斯白噪声，且沿任一原场收敛列与其场极限独立。给出联合矩论证。展开固定 $m$ 阶 $Q_R$ 乘积，并乘磁场特征函数 $e^{iX_R(g)}$，其中 $X_R(g)=b_R\sum g_x\sigma_x$。用距离零或一连接有标号根的位置。设有 $l$ 个单点分量，它们互不相邻，其余分数不读取这些单点。给定其余自旋后，各单点各出现一次，条件积分利用 $E_x[S_x e^{ib_R g_x\sigma_x}]=i\sin(b_R g_x)$，共得 $O(b_R^l)$。若有 $t$ 个非单点分量，位置排法为 $O(R^{3(l+t)})$。正规化后，任何含单点的项至多是 $O((R^{3/2}b_R)^l)$，趋零因 $R^3b_R^2\asymp1/\chi_R$。无单点而有大小至少三分量时，体积幂也严格消失。

剩下全为二元分量，位置相同或最近邻。各分量间距可先限于大于 $L$，删去的占比趋零。每一对分数之积是固定支撑有界函数。用上述 FKG 振荡估计，它与其余远分量的协方差为 $o_L(1)$，与 $e^{iX_R(g)}$ 的共同估计另付 $O(b_R\chi_{C R})=o(1)$（分别取实虚部，乘积的坐标振荡相加）。故贡献为普通 Wick 配对，系数是对两个根相对位置求和所得 $c_0$，并乘以原磁场特征函数均值。先传格距再送 $L\to\infty$。取 $g=0$ 的同一估计给任意阶矩有界，高斯矩确定性和极化完成联合识别。格距下精确有限支撑的二点上盖使每个局部 Fourier 模式的二矩一致有界，得到局部 $H^{-s}$ 紧性，$s>3/2$。

尽管两场独立，一站磁响应在下一归一化仍有明确的混合 Ward 式。写 $Z_R(f)=Q_R(f)/(b_R R^{3/2})$。对有限个 $g_i$ 和有界且前两阶导有界的光滑 $\Phi$，单站差分给
$$
 \lim_R E[Z_R(f)\Phi((X_R(g_i))_i)]
   =\sum_i\left(\int f g_i\right) E[\partial_i\Phi((X(g_j))_j)]                      \tag{5}
$$
于每条场收敛子列。将 $D_x\Phi$ 在原构形处一阶展开的逐项误差为 $O(b_R^2)$，故归一求和仅付 $O(b_R)$。(5) 对线性测试精确至 Riemann 和，但 $Z_R(f)$ 的方差对非零 $f$ 是 $\asymp\chi_R$。因此 (3) 保留了短程键的局域二次响应，(5) 给出它的一站源与原场的接触项；把这个奇异归一的源表示为磁场自身具有受控方差的观测，还需另外的估计。这两种涨落归一在 $p_*=3/2$ 的假设下仍然分离。

## 三个分离窗的三阶差直接读回长程磁化

取有两两正距离紧支撑的非负光滑窗 $f,g,h$。对不同站的集合 $A$ 定义联合分数
$$
 T_A=2^{-|A|}\left(\prod_{u\in A}\sigma_u\right)\sum_{B\subseteq A}\rho_B,\qquad
 \rho_B=\left(\prod_{u\in B}\rho_u\right)
             \exp\left(4\sum_{u<v\in B}J_{uv}\sigma_u\sigma_v\right).
$$
$\rho_\varnothing=1$，同时翻转换元给 $E[T_A F]=E[(\prod_{u\in A}D_u)F]$。三站连通组合是如下逐构形可测量
$$
 B_{xyz}=T_{xyz}-T_{xy}S_z-T_{xz}S_y-T_{yz}S_x+2S_xS_yS_z.
$$
最近邻原格上只要三站的诱导图不连通，$B_{xyz}=0$，因联合分数在无跨键的分组之间分解。三个宏观分离窗中的求和于是整项为零。

在上节的长程模型中，取方差归一的临界磁场 $X_R(f)=b_R\sum f_x\sigma_x$，设 $b_R R^{3/2}\to0$。这由发散的磁化率及按盒磁化标准差归一化得到；假定一条原场子列收敛，且任一固定有界宏观盒的归一磁化方差有界。采用非负、在一小盒有正下界的参考窗时，后一性质也可由平移、有限覆盖与协方差非负直接获得。对处于窗外且相距正数的 $u$，写 $Lg(u)=\int\|u-v\|^{-3-\alpha}g(v)dv$。则有随机变量的均方比较
$$
 \left\|b_R R^{2\alpha}\sum_{x,y,z} f_xg_yh_z B_{xyz}
      +2j^2 X_R\big(f\,Lg\,Lh+g\,Lf\,Lh+h\,Lf\,Lg\big)\right\|_2\longrightarrow0 .  \tag{6}
$$
只有被相应窗截出的分离位置用到 $L$。因此分数的三阶差在该子列上与原场联合收敛到一个具体的磁化读数。对非零正窗和通常具有正的分离二点核的切线，该读数具有正方差。核在分离窗上连续；必要时用紧支光滑窗一致逼近，盒方差上界确保均方逼近。

为证 (6)，置 $w_{uv}=e^{4J_{uv}\sigma_u\sigma_v}-1$。将分数定义逐项展开，只有连接三站的乘积剩下，
$$
 B_{xyz}=\tfrac18\sigma_x\sigma_y\sigma_z\rho_x\rho_y\rho_z
       (w_{xy}w_{xz}+w_{xy}w_{yz}+w_{xz}w_{yz}+w_{xy}w_{xz}w_{yz}).
$$
因窗两两分离，每条出现的键至多 $CR^{-3-\alpha}$。取 $x$ 为两边的公共顶点，其两边项的首项恰为 $2\sigma_x\rho_x\rho_y\rho_z J_{xy}J_{xz}$。三边项及二阶展开余项合计乘 (6) 的因子后绝对值为 $O(b_R R^{-\alpha})$。定义
$$
 H_{R,g}(x)=R^\alpha\sum_y J_{xy}g_y\rho_y .
$$
上一节的 $\rho$ 可和协方差给 $\|H_{R,g}(x)-EH_{R,g}(x)\|_2\le C R^{-3/2}$，对 $x/R\in\operatorname{supp} f$ 一致，且 $|H_{R,g}(x)|\le C$ 确定成立。两个叶窗的 $H_{R,g}H_{R,h}$ 可在根的求和中换为各自均值的积，在 (6) 的尺度付 $O(b_R R^{3/2})$。分离支撑上的通常 Riemann 和与键尾渐近给 $EH_{R,g}(x)\to j Lg(x/R)$ 一致。对于剩下的确定权函数，可用精确恒等式 $\sigma_x\rho_x=2S_x-\sigma_x$。由 (2) 和 $\sum J<\infty$，$S$ 的协方差绝对可和，故 $b_R\sum S_x$ 加任一有界紧窗权的均方根为 $O(b_R R^{3/2})$；$\sigma$ 项对权的确界误差由盒磁化方差控制。三个根的贡献相加，即得 (6)。在这里，长程作用的差异进入了可与原磁化同时观察的随机极限。该式并未强迫最近邻模型的磁化本身采用某个幂指数。

还可恢复长程模型的**全部磁场律**。先固定三个两两分离的非零正窗，以 $P=f Lg Lh+g Lf Lh+h Lf Lg$ 表示 (6) 的正形状，$\int P>0$。将三个窗同时平移到 $t$ 并按 $\epsilon$ 缩放，各窗取 $f((\cdot-t)/\epsilon)$ 等，则形状恰为 $\epsilon^{-2\alpha}P((\cdot-t)/\epsilon)$。在 (6) 的极限读数上以 $-\epsilon^{2\alpha-3}/(2j^2\int P)$ 校准，所得为 $X(\epsilon^{-3}P((\cdot-t)/\epsilon)/\int P)$。有限组此类读数有相同的联合均方比较。将中心 $t$ 按光滑紧支权求积，由有限 Riemann 和及盒方差控制即可得到磁化场的平滑版本，最后令 $\epsilon\downarrow0$，近似恒等核恢复一切测试与联合律。每次先取固定 $\epsilon>0$，三个原窗仍有正的宏观间距。故零场磁化即使有高斯切线，联合翻转的三阶响应仍把这条长程切线完整读出；最近邻模型在同样的三窗实验中对每个固定 $\epsilon$ 只给零。
