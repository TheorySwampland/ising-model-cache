# 四点反演缺陷在远处应力球面上的精确代价

对本单元的相似协变候选，在四个分离端点 $Y=(y_1,\ldots,y_4)$ 写 $U=\sum_{ij|kl}g_{ij}g_{kl}-M_4$，$g_{ij}=A|y_i-y_j|^{-2\Delta}$，$0<\Delta<3/2$。取六边可微的非退化构型。用[原格边响应](four-point-collision.md) $E_{ij}=g_{ij}\partial_{g_{ij}}U$ 定义
$$
 d_i=\Delta\Big(\sum_{j\ne i}E_{ij}-U\Big),\qquad
 L(Y)=\sum_i d_i y_i,\qquad \sum_i d_i=0.                         \tag{1}
$$
$L$ 的环带平方积分正比于四点反演振幅 $C_4$。本稿把同一平方积分写成应力远场的最小代价。分隔端点处使用的力和标量接触都可由最近邻原格的同一组半差给出。

## 两种原格接触

沿固定磁子列，在格距 $a$ 取临界自由态的三个独立副本。每个端点自旋都乘共同的点场换算因子 $Z_a$（即使 $a^3\sum_w f(w) Z_a\sigma_w$ 为所用磁窗）。以 $O_a(Y)$ 记以下测量，在每个配对项中两对自旋分别取自副本一、二，三种配对相加，再减去副本三的四自旋乘积。故 $\mathbf E O_a=U_a$ 是实际 Wick 缺口。这里 $w,u\in a\mathbb Z^3$。在各副本取
$$
 m_u=\tanh\!\left(\beta_c\sum_{v\sim u}\sigma_v\right),\qquad
 d_u^\mathrm{lat}=\frac{\sigma_u-m_u}{1-m_u^2}.
$$
对不读中心的 $B$，$\mathbf E[d_u^\mathrm{lat}BF]=\mathbf E[B(F(\sigma_u=+1)-F(\sigma_u=-1))/2]$。定义两个半径仅为一格的原格插入
$$
 P_{u,j}=\sum_{r=1}^3d_u^{\mathrm{lat},r}
        \frac{\sigma^r_{u+a e_j}-\sigma^r_{u-a e_j}}{2a},
 \qquad S_u=\sum_{r=1}^3 d_u^{\mathrm{lat},r}m_u^r .
$$
在互距大于 $2a$ 的四个格点上，有精确等式
$$
 \mathbf E[P_{u,j}O_a(Y)]=\sum_i1_{u=y_i}\,\delta^c_{a,i,j}U_a(Y),
 \qquad \mathbf E[S_u O_a(Y)]=\sum_i1_{u=y_i}\,U_a(Y).           \tag{2}
$$
$\delta^c$ 为端点变量的中心差分。每个单项在每根只出现一只自旋；半差命中它时，分别以邻点差分和条件均值替换。后一替换在期望下恢复原来的自旋。测试应力位置按 $a^3\sum_u$ 求和时把插入乘 $a^{-3}$。在端点互相分离的联合光滑测试上先对第一式作离散分部积分，有限差分作用在把应力位置取为 $y_i$ 的测试截面上。磁矩子列收敛和各紧集磁矩的局部有界性，于是给出 $\sum_i\delta_{y_i}\nabla_i U$ 和 $\sum_i\delta_{y_i}U$ 两种联合分布。这里 $\delta_{y_i}$ 的变量是应力位置 $x$。这一步将原格近邻性传到指定的两个 Ward 接触；[共同讨论](https://github.com/ACACIA0047/research-discussion/blob/main/topic/approximate-renormalization/short-range-transport.zh.md)中的长程模型会在 $m_u$ 中读到远处自旋。

## 带指定接触的球面下界

考虑对称张量分布 $T_{ij}(x;Y)$，在端点外光滑（或在外区局部平方可积）。指定它对四点缺口的两个读数为
$$
 \partial_i T_{ij}=-\sum_k \delta_{y_k}\partial_{y_{k,j}} U,
 \qquad \operatorname{tr}T=-\Delta U\sum_k\delta_{y_k}.             \tag{3}
$$
以下定理容许 $T$ 依赖端点。若有一只原生局域应力在四磁阶给出 (3)，其读数当然也适用。对任一包住四根的原点球面，写 $n=x/|x|$、$s=n\cdot L$，并置
$$
 T^{\rm dip}_L(rn)=\frac{3}{8\pi r^4}
     [5s\,n\otimes n-n\otimes L-L\otimes n-sI].
$$
若 $T$ 仅局部平方可积，下式对几乎每个该半径成立；$d\Omega$ 是二球未归一面积元。
$$
 \int_{S^2}|T(rn)|^2d\Omega
 =\frac{15}{8\pi r^8}|L(Y)|^2+
        \int_{S^2}|T(rn)-T^{\rm dip}_L(rn)|^2d\Omega .               \tag{4}
$$

证明用常向量与特殊共形场 $K_b(x)=2(b\cdot x)x-|x|^2 b$ 测试 (3)。应力对称且 $\mathrm{sym}\,DK_b=2(b\cdot x)I$。平移不变性给出 $\sum_i\nabla_iU=0$；特殊共形场下欧氏边长的对数导数为 $b\cdot(y_i+y_j)$。因而穿过任一上述球面的总平移通量为零，共形通量为
$$
 -\sum_i K_b(y_i)\cdot\nabla_i U-2\Delta U\sum_i b\cdot y_i
 =2b\cdot L .
$$
分布版本把球的示性函数用光滑径向函数逼近；只须应力在所测球壳上局部平方可积。以 $R_n=2nn^t-I$ 记径向反射矩阵，消去面积因子后，两式为
$$
 \int T(rn)n\,d\Omega=0,qquad
 \int R_nT(rn)n\,d\Omega=2L/r^4 .                                  \tag{5}
$$
对 $|b|=1$，令 $A_b=\mathrm{dev}(n\odot b)$，$B_b=\mathrm{dev}(n\odot R_nb)$，$\odot$ 带 $1/2$，$\mathrm{dev}$ 表示无迹部分。两者在球面上的 Gram 矩阵为 $(4\pi/9)\left(\begin{smallmatrix}5&-1\\-1&5\end{smallmatrix}\right)$，由 $\int n_i n_jd\Omega=4\pi\delta_{ij}/3$ 直接可得；换成两个不同方向时矩阵再乘两方向内积。$B_b+A_b/5$ 与三个 $A$ 方向都正交，平方范数为 $32\pi/15$。式 (5) 固定了 $T$ 在这六维空间中的正交投影，具体为 $T^{\rm dip}_L$。它的范数平方给出 (4) 的第一项。

## 实现最小远场的张量

对边 $e=(i,j)$ 取[已校准的两磁应力](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-stress-renormalization/work/fusion-regular-magnetic-ward.md) $T^e$，二点取 $g_e$。该构造的散度是两端各自的负平移力，迹是 $-\Delta g_e(\delta_{y_i}+\delta_{y_j})$。具体地，离根处置 $V=\nabla\log(|x-y_i|/|x-y_j|)$，则
$$
 T^e=\frac{-3\Delta g_e}{8\pi}
     \left(|V|V\otimes V-\tfrac13|V|^3 I\right).
$$
在端点按所引稿的球面对称主值及接触项延拓。令 $T^0=\sum_e(\partial_{g_e}U)T^e$。链式法则给出 (3) 的第一式；第二式与 $\operatorname{tr}T^0$ 相差 $\tau=\sum_i d_i\delta_{y_i}$。令 $\Delta_x^{-1}$ 取核 $-1/(4\pi|x|)$，则
$$
 T^{\rm can}_{ij}=T^0_{ij}
      +\tfrac12(\delta_{ij}\tau-\partial_i\partial_j\Delta_x^{-1}\tau)
                                                                         \tag{6}
$$
恰好满足 (3)。第二项的散度为零，迹为 $\tau$。由于其总标量电荷为零，对 Newton 核作一次多极展开，远场首项正是 $T^{\rm dip}_L$。在 $y_1=0$, $1/2<\max_i|y_i|<1$ 的形状环带 $\mathcal A$ 和 $r>3$，余项有一致界
$$
 |T^{\rm can}(rn)-T^{\rm dip}_L(rn)|\le C_\Delta H(Y) r^{-5},
 \qquad H(Y)=\min_{ij|kl}g_{ij}g_{kl}.
$$
确实，$\sum_i|d_i|\le C_\Delta H$，而 $|V|=|y_i-y_j|/(|x-y_i||x-y_j|)$ 与 $\sum_e E_e=2U\le4H$ 给 $|T^0|\le C_\Delta H r^{-6}$。

令 $b_\Delta=\frac{16}{3}(4/\pi^2)^3 2^{-8\Delta}$，使 $C_4=b_\Delta\int_{\mathcal A}|L|^2\,dY$，$dY=dy_2dy_3dy_4$。对每只满足 (3) 的张量，在 $R>3$ 有
$$
 R^5\int_{\mathcal A}\int_{R<|x|<2R}|T(x;Y)|^2\,dx\,dY
 \ \ge\ \frac{93}{256\pi b_\Delta}\,C_4 .                            \tag{7}
$$
在 (6) 上左侧以 $O_\Delta(R^{-2}\int_{\mathcal A}H^2)$ 的误差趋于右侧，这是 (4) 对余项的正交性和环带上 $H^2$ 可积的直接结果。因此右端是可实现的尖锐远场系数。对实际近邻应力，若能在一列远壳上使 (7) 的左侧趋零，即可推出四点反演。原格半差 (2) 已提供右散度和迹的目标；(6) 给定每组四根后才构造张量，局域应力的共同实现及远壳估计仍待从模型证明。

## 从同一只原格球制备全部四根的最小远场

还有一种实现使 (4) 的余项在所有 $r>3$ 上精确为零。对所有支在单位球内的分离四根，它共用一套原格线性算子。其读取半径为固定宏观量级。写 $f=-\sum_i\delta_{y_i}\nabla_iU$，$t=-\Delta U\sum_i\delta_{y_i}$，$f_0=f-\nabla t/3$。这三个量均是 (2) 与光滑测试的读数。把特殊共形场在单位球外光滑截断，即可用三个固定测试读出 $L_j=f_0(K_{e_j})/2$，这里截断只在原格测量中使用，在整球上须取一。取径向 $\chi$ 在半径二以内为零，半径三以外为一，置 $D=\chi T^{\rm dip}_L$。此偶极尾是调和偶极势的 Hessian，故散度只支在过渡壳。于是
$$
 q=f_0-\operatorname{div}D
$$
支在半径三以内，且湮灭全部欧氏共形 Killing 多项式。事实上平移、转动、膨胀的 $f_0$ 读数皆由相似协变给零，特殊共形读数为 $2b\cdot L$。$\operatorname{div}D$ 对这些场的读数由外球面通量给出；平移通量为零，转动与膨胀通量由球面对径奇性为零，特殊共形通量由 (5) 给同一个 $2b\cdot L$。

可在同一只球中把 $q$ 写成无迹对称张量的散度。具体地，对向量测试 $v$ 在原点取其共形 Killing 多项式 $K[v]$，匹配 $v(0)$、反对称一阶导数、$\omega(0)$ 和 $\nabla\omega(0)$，$\omega=\operatorname{div}v/3$。置 $H=\mathrm{dev}\,\mathrm{sym}\,Dv$。存在作用在普通无迹张量测试上的线性算子 $\mathcal R$，在兼容应变上满足 $\mathcal R H=v-K[v]$，计算 $\mathcal R H(x)$ 只读取线段 $[0,x]$ 上 $H$ 的二阶及以下导数。为核查，把 $v-K[v]$ 在零点展开到二阶并保留三阶积分余项。其初值为零，一阶为 $H(0)$；二阶在原点由 $\partial_iH_{jk}+\partial_jH_{ik}-\partial_kH_{ij}$ 给出。在线段的三阶导数由该组合再微分，并加入 $\delta_{jk}\partial_l\partial_i\omega+\delta_{ik}\partial_l\partial_j\omega-\delta_{ij}\partial_l\partial_k\omega$。令 $N_{ij}=\partial_i\partial_l H_{lj}+\partial_j\partial_l H_{li}-\Delta_x H_{ij}$，则 $\partial_i\partial_j\omega=N_{ij}-\delta_{ij}\operatorname{tr}N/4$，由对称梯度的兼容恒等式得到。对任意输入的 $H$ 也照此 Taylor 积分定义 $\mathcal R$。[原格弱度量 Ward 的兼容计算](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-stress-scale-path/work/weak-metric-ward.md)

定义紧支无迹张量 $B$ 在测试 $h$ 上的读数为 $-q(\mathcal R(\mathrm{dev}\,h))$，则 $\operatorname{div}B=q$，因为 $q(K[v])=0$。故
$$
                 T=tI/3+D+B
$$
满足 (3)，而在半径三以外逐点等于 $T^{\rm dip}_L$。给定任一普通应力测试，以上操作只生成 (2) 的固定平滑测试及 $L$ 的三个固定测试；可在半径三之外乘等于一的紧支截断后采样原格。在所有分离四根的联合测试极限中，同一系列原格插入遂给出这个张量。此处共同制备已经实现，代价是读整只宏观球；把读取区域缩至应力点并保持快于偶极的壳衰减，仍是对最近邻模型的实质要求。
