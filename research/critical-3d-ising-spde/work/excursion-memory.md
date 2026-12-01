# 消去游程半径后的全符号频率算子

2026-11-30，作者推导。三维最近邻 Ising 的单标量锐扩散在每个符号正交区内有独立 OU 内部能量。用半高斯的偶 Hermite 基把每个零面写为一组线性约束，可将全部符号的物理频率算子 $\Sigma(z)$ 精确写成一个带二次能量的最小化。单径向模给 $\kappa(z)H_{\rm b}$，两站的面约束再给正算子下界 $c_\Delta\sum_{i\to j}Q_iQ_jQ_i$，在零频至高频都有统一系数。对线性磁化，这个修正只从真相邻对产生。在长物理时差 $T$，零频算子本身以 $C/(1+T)$ 的绝对算子误差描述全体硬读数的转移。单站逆局部时间及单面迹的已有推导见[游程构造](scalar-excursion-clock.md)和[一站零面的物理谱](excursion-thermal-response.md)。

## 频率与径向模

取有限图上的真实锐扩散，$D\ge0$ 为其自伴生成元，$\mu$ 为指定 Ising 平衡律。符号空间写作 $\mathcal H=L^2(\mu)$。给定符号 $\eta$ 后各半径 $r_i$ 服从独立半高斯 $\nu$。令 $S f(\eta,r)=f(\eta)$，$P=S^*$ 为给定符号后对半径积分。令 $P_i$ 是原物理符号第 $i$ 站的热浴条件期望，$Q_i=I-P_i$ 是正交投影，$H_{\rm b}=\sum_i Q_i$。跨越第 $i$ 站零面的两个函数迹必须相同；两侧的符号权正是 $\mu$ 的条件热浴权。因而锐 Dirichlet 型在各正交区内就是径向 OU 能量，定义域另外要求 $Q_i F|_{r_i=0}=0$。这是对形式定义域的连续迹要求，域中一般函数不须另有导数迹。

取 $z>0$，定义 $R(z)=P(z+D)^{-1}S$，$\Sigma(z)=R(z)^{-1}-zI$。写 $\psi_m(r)=\mathrm{He}_{2m}(r)/\sqrt{(2m)!}$，其半高斯范数为一，Neumann 径向能量特征值为 $2m$。置
$$
 b_m=\psi_m(0)=\frac{(-1)^m\sqrt{(2m)!}}{2^m m!},\quad b_0=1,\qquad
 A(z)=\sum_{m\ge1}\frac{b_m^2}{z+2m},\quad \kappa(z)=A(z)^{-1}.
$$
每个函数的多重径向展开系数记为 $f_{\boldsymbol k}\in\mathcal H$。有精确式
$$
 \langle f,\Sigma(z)f\rangle
  =\inf\sum_{\boldsymbol k\ne0}(z+2|\boldsymbol k|)
                               \|f_{\boldsymbol k}\|_\mu^2,\qquad
 f_{\boldsymbol0}=f,\quad
 Q_i\sum_{m\ge0}b_m f_{(\boldsymbol k_{\ne i},m)}=0
       \quad\text{对所有 }i,\boldsymbol k_{\ne i}.                         \tag{1}
$$
坐标 $(\boldsymbol k_{\ne i},m)$ 表示第 $i$ 位取 $m$。由 $b_m^2\asymp(1+m)^{-1/2}$ 及加权平方可和，各个零面级数在 $\mathcal H$ 收敛，逐个其它径向模的条件等价于相应零面的整个迹条件。Neumann 基在单个正交区的形式域给对角能量，即使函数在边界上的导数不为零也成立，可用偶延拓至整高斯证明。在 $\mathcal E(F)+z\|F\|^2$ 中固定 $PF=f$，其最小值为 $\langle f,R(z)^{-1}f\rangle$，再扣 $z\|f\|^2$ 即得 (1)。有限图内总有满足条件的延拓，例如用在各面为零、各正交区径向均值一的光滑函数乘 $f$。$z=0$ 时同一最小化也有唯一延拓，半高斯 Poincaré 保证在固定均值的仿射空间中强制；常数 $f$ 给常延拓。以此定义 $\Sigma(0)$。

从生成函数 $\sum_{m\ge0} b_m^2 x^m=(1-x)^{-1/2}$ 得
$$
      A(z)=\int_0^\infty e^{-zt}\left[(1-e^{-2t})^{-1/2}-1\right]dt,
      \qquad A(0)=\log 2,\qquad \kappa(z)\asymp\sqrt{1+z}.               \tag{2}
$$
大 $z$ 时 $\kappa(z)\sim\sqrt{2z/\pi}$。下文使用同一 $z$，没有把每个站的物理时间独立重参。

式 (1) 也给空间粗化。对站点分划 $\mathcal P$，只保留 $\operatorname{supp}\boldsymbol k$ 整个位于某个块 $B\in\mathcal P$ 的非零模，并仅实施相应块内的面约束，舍去跨块的非负能量及约束。这时下界恰为各块单独计算的 $\Sigma_B^{\rm rad}(z)$ 之和；在每块内仍使用原 $P_i$，也就是固定外部符号后的真实条件热浴。若将两个块并为一个，所得下界单调增大；最后合成全图时等于 (1)。另可只要求保留所选空间区块的**符号读数**。若 $\mathcal C$ 是它们生成的子空间，$E_{\mathcal C}$ 为 $\mathcal H$ 中的相应条件期望，则新频率能量为
$$
 \langle f,\Sigma_{\mathcal C}(z)f\rangle
   =\min_{g:\,E_{\mathcal C}g=f}
       \{\langle g,\Sigma(z)g\rangle+z\|g-f\|^2\},\qquad f\in\mathcal C.  \tag{3}
$$
这是同一约束最小化先给全部符号均值、再给可见均值。对嵌套区块可依次应用，终值与一步消去相同。额外隐藏符号有可能引入慢时间；以下统一径向快隙仅用于 (1) 的第一个消元。

## 第一项相邻更新的正修正

若只实施 $\boldsymbol k_{\ne i}=0$ 的面约束，则单径向模的唯一最省解为
$$
     f^0_{m e_i}=-d_m(z) Q_i f,\qquad
     d_m(z)=\frac{\kappa(z)b_m}{z+2m},\qquad m\ge1 .
$$
在准确解写 $w_{im}=f_{m e_i}-f^0_{m e_i}$，一径向能量恰为 $\kappa(z)\langle f,H_{\rm b}f\rangle+\sum_{i,m}(z+2m)\|w_{im}\|^2$，因为两个解有相同的约束。两径向约束还包含
$$
 d_m(z)Q_j Q_i f
   =Q_j w_{im}+Q_j\sum_{n\ge1}b_n f_{m e_i+n e_j},
                         \qquad i\ne j,\ m\ge1 .                           \tag{4}
$$
给定一个有向位置对集合 $\mathcal A$，源站出度至多 $\Delta$、每方向每有序对只计一次。令
$$
 B(z)=\kappa(z)^2\sum_{m\ge1}
               \frac{b_m^2\kappa(z+2m)}{(z+2m)^2}.
$$
则全图的有效频率算子满足
$$
 \boxed{\displaystyle
 \Sigma(z)\succeq\kappa(z)H_{\rm b}
     +c_\Delta B(z)\sum_{(i,j)\in\mathcal A}Q_iQ_jQ_i,\qquad
                      0<c\le B(z)\le C<\infty,\quad z\ge0 .}             \tag{5}
$$
在 (4) 上取平方乘 $\kappa(z+2m)$。第一项按出度合并，$\kappa(z+2m)/(z+2m)\le C$。第二项用带权 Cauchy–Schwarz，$\|\sum_{n\ge1}b_n f_{m e_i+n e_j}\|^2\le A(z+2m)\sum_{n\ge1}(z+2m+2n)\|f_{m e_i+n e_j}\|^2$。每个两站径向模在两个方向中最多出现两次。于是已付费用至多为一径向能量超过最省值的部分加全部两径向能量的 $C_\Delta$ 倍。其它非负模保持，即得 (5)。$z\ge1$ 时和式与 $z\sum_{m\ge1}m^{-1/2}(z+m)^{-3/2}$ 同阶，$0\le z\le1$ 用连续性及首项。这样得到频率一致的正常数。

取 $\mathcal A$ 为原图的两向近邻边，$Y=\sum_i a_i\sigma_i$，令 $m_i=E[\sigma_i\mid\sigma_{\ne i}]=\tanh H_i$。对 $i\sim j$ 写
$$
 c_{ij}(\sigma)=\tfrac12[\tanh(H_{i\setminus j}+J_{ij})
                             -\tanh(H_{i\setminus j}-J_{ij})].
$$
它不读 $\sigma_i,\sigma_j$。对不同的 $i,j$ 有
$$
 Q_jQ_iY=-a_i c_{ij}(\sigma)(\sigma_j-m_j),\qquad
 \|Q_jQ_iY\|^2=a_i^2 E[c_{ij}^2(1-m_j^2)],                               \tag{6}
$$
非邻边令 $c_{ij}=0$。这由把 $m_i$ 写成关于 $\sigma_j$ 的仿射函数得到。不需要 $a$ 同号。在零场、原近邻键固定正且度有界时，$c_{ij}$ 与 $1-m_j^2$ 在每种外部构形中都有统一正下界。故在原立方自由盒
$$
  \langle Y,[\Sigma(z)-\kappa(z)H_{\rm b}]Y\rangle
          \ge c\sum_i\deg(i)a_i^2,\qquad z\ge0.                           \tag{7}
$$
方差归一的临界磁化的费用至少为 $c/\chi_R$。这里 $\kappa(z)H_{\rm b}$ 已经保留单站的完整频率依赖。(4) 指出还须向哪一种双径向模支付能量。这个局部修正不能单独确定粗化后的慢谱。

## 高频首个两站系数

在任一固定有限图，高频常数项还可精确分解。只保留两站 $i,j$ 的径向时钟，外部符号冻结。由两条独立标准布朗运动起于正数，条件于两条均在单位时段内触零；各初值独立，条件初值密度正比于 $2\bar\Phi(r)$，给初值后用相应的条件触零路径。沿这两个零集的先后次序交替施原物理 $P_i,P_j$，连续同站更新合并。所得平均算子记为 $K_{ij}^0$。具体的相邻对算子是
$$
 \begin{split}
 E_{ij}&=\frac{8}{\pi^2}
 \left[\frac{\pi}{4}(Q_iQ_j+Q_jQ_i)
           -(K_{ij}^0-P_i-P_j+I)\right],\\
 \Sigma(z)&=\kappa(z)H_{\rm b}+\sum_{i<j}E_{ij}
                    +O_V(z^{-1/2})\qquad(z\to\infty).                    \tag{7a}
 \end{split}
$$
每个 $E_{ij}$ 单独半正定；对非邻点它恰等于 $\frac8{\pi^2}(\frac\pi2-1)Q_iQ_j$。后者在任一线性磁化上为零。因此 (7a) 在线性磁化中给出的首项额外能量完全来自实际最近邻键。对一般非线性读数，两个独立时钟仍可以产生这笔两站费用。

为证 (7a)，用 $p_T=1-(2/\pi)\arcsin(e^{-T})=a\sqrt T+O(T^{3/2})$，$a=2\sqrt2/\pi$。在给定全部径向时钟后，符号转移是热浴投影的有序积。在独立 Bernoulli 的触零遮罩上展开，只有一站触零的条件核恰为 $P_i$。条件于指定两站都触零，其更新词核 $K_{ij,T}$ 与其余非活动时钟独立，后者在词中不出现。OU 零集可通过共同的确定时间变换看成时段 $e^{2T}-1$ 中的布朗零集。将该时段缩放到一，给定触零的缩放初值密度正比于
$e^{-(e^{2T}-1)r^2/2}\,2\bar\Phi(r)$，与 $K_{ij}^0$ 所用密度的 TV 距离为 $O(T)$，因为后一密度有有限二阶矩。条件于缩放初值的布朗词完全相同，词是收缩算子，故 $\|K_{ij,T}-K_{ij}^0\|=O(T)$。两个零集在紧时段中几乎处处不同时含零，所以只须有限次换站。

按遮罩大小展开精确的符号转移，得
$$
 Pe^{-TD}S
 =I-a\sqrt T H_{\rm b}
     +a^2 T\sum_{i<j}(K_{ij}^0-P_i-P_j+I)+O_V(T^{3/2}).
$$
$O_V$ 允许依赖被固定的有限图。Laplace 积分后对有限维算子取逆，$\sqrt T$ 的系数乘 $\Gamma(3/2)$，逆展开还出现 $a^2\Gamma(3/2)^2H_{\rm b}^2$。由 (2) 在零时展开被积核，
$\kappa(z)=a\Gamma(3/2)\sqrt z+a^2\Gamma(3/2)^2+O(z^{-1/2})$，又有 $\Gamma(3/2)^2=\pi/4$，消去一站项即得 (7a)。固定外部符号仅在该对内实施面约束，重复同一展开，再把 (5) 用于该两站条件块并取 $z\to\infty$。这说明 $E_{ij}\succeq c(Q_iQ_jQ_i+Q_jQ_iQ_j)$，常数独立于外部现场。两站非邻时投影可交换，每个条件词都等于 $P_iP_j$，给所写公式。此推导使用更新词的概率律，整个图上的各对不需要同时对角化。

## 零频算子的真实长时间误差

令 $U_f$ 为 (1) 中 $z=0$ 的最小能量延拓，$L f=U_f-S f$ 为它的径向均值零部分。在真正的整体形式域中取 $P w=0$ 的闭子域，记其中形式的 Friedrichs 算子为 $D_\perp$，作用于 $\ker P$。此子域稠密于 $\ker P$：可先在每个正交区用不接触边界的光滑函数逼近，再用各正交区中固定的内支撑均值一函数消掉小的径向均值。每个符号背景下，独立半高斯的第一个非常数 Neumann 特征值为二，所以
$$
    D_\perp\succeq2,\qquad
      \|Lf\|^2\le\tfrac12\mathcal E(U_f)
                        =\tfrac12\langle f,\Sigma(0)f\rangle.             \tag{8}
$$
$Lf$ 本身只要求属于 $\ker P$ 的 $L^2$ 空间；硬函数 $S f$ 可以在面上跳跃。对任一同均值的延拓写成 $U_f+w$，$w$ 在上述子域。零频最小性给 $\mathcal E(U_f,w)=0$。因此 (1) 中的附加费用是 $\inf_w[\mathcal E(w)+z\|Lf+w\|^2]$。精确的全格记忆算子为
$$
      \boxed{\displaystyle \Sigma(z)=\Sigma(0)+
                 L^*\frac{z D_\perp}{z+D_\perp}L.}                       \tag{9}
$$
在每个固定有限盒，(9) 先由谱积分于 $z>0$ 得到。它也给沿任一硬方向都非负且导数完全单调的频率修正。时间表述中每个谱值 $\lambda\ge2$ 的因子为 $\int_0^\infty(1-e^{-zt})\lambda^2 e^{-\lambda t}\,dt$。因此径向补偿的记忆有体积一致的正频隙，完整硬符号的慢时间仍可发散。

对正 $z$，由 (8)–(9) 有 $0\preceq\Sigma(z)-\Sigma(0)\preceq z\Sigma(0)/2$，进而
$$
 0\preceq(z+\Sigma(0))^{-1}-P(z+D)^{-1}S
 \preceq \tfrac z2(z+\Sigma(0))^{-1}\Sigma(0)(z+\Sigma(0))^{-1}
 \preceq\tfrac18 I .                                                       \tag{10}
$$
中间一步使用正算子附加后逆的损失至多为一阶预解式，末步用 $\sup_{\lambda\ge0}z\lambda/(z+\lambda)^2=1/4$。还可在实物理时间获得算子范数界
$$
          \|Pe^{-TD}S-e^{-T\Sigma(0)}\|_{\mathcal H\to\mathcal H}
                                \le \frac{C}{1+T},\qquad T>0,             \tag{11}
$$
其中 $C$ 不依赖图、耦合或具体读数。这里 $e^{-T\Sigma(0)}$ 是有效自伴算子的半群；(1) 没有假定它是逐站跳链。

证明取固定角 $\pi/2<\omega<\pi$。在 $|\arg z|\le\omega$ 时写 $r=|z|$、$B_r=r+\Sigma(0)$。$B_r^{-1/2}(z+\Sigma(0))B_r^{-1/2}$ 及其逆均有统一范数界，而 $\|LB_r^{-1/2}\|\le1/\sqrt2$，$\|D_\perp(z+D_\perp)^{-1}\|\le C_\omega$。故 $r\le r_0(\omega)$ 时，(9) 的新增项左右乘 $B_r^{-1/2}$ 后范数至多为 $C_\omega r$。用逆的扰动恒等式再乘回 $B_r^{-1/2}$，两个未归一化预解式之差的范数至多 $C_\omega$。这里从正轴到扇形的等式可由解析延拓取得；小扇形中上述可逆性也直接保证延拓。$r\ge r_0$ 时用两个非负自伴算子的原预解式界 $C_\omega/r$，对 $D$ 的压缩不增加范数。在两条 $z=r e^{\pm i\omega}$ 上的半群逆 Laplace 公式中，近零的小圆弧因差有界而消失。积分 $C_\omega\int_0^\infty e^{rT\cos\omega}\min(1,r^{-1})\,dr\le C/T$ 于 $T\ge1$ 成立，$T<1$ 用两半群收缩即得 (11)。

例如，对方差一的非负磁源 $Y_A,Y_B$，$F=Y_A^3-3Y_A$、$G=Y_B$，零场偶矩给 $\|F\|_2\|G\|_2\le C$。因此真实锐动力的三次–线性时滞配对与 $\langle F,e^{-T\Sigma(0)}G\rangle_\mu$ 的差至多 $C/(1+T)$。若两个窗相隔 $\asymp R$，已有真实传播估计在适用的时段内保留静态负配对 $-\lvert\kappa_\mu(Y_A,Y_A,Y_A,Y_B)\rvert$ 的固定比例。记这个具体四点幅度为 $d_{AB,R}$，当该传播误差为 $o(d_{AB,R})$ 且 $T d_{AB,R}\to\infty$ 时，零频算子也保留相同的负号和比例。这里必须使用这个混合四点本身的尺度，不能用自磁源 Binder 替代它的下界。[锐扩散的远窗时滞与混合四点，式 (11)–(12)](excursion-thermal-response.md)

## 相邻记忆与原截断四点的正量

下面将 (5) 中确实进入磁化的物理更新项与一枚原截断四点联系。在零场铁磁有限图取 $F^A_i=E_\mu[\sigma_iY_A]$、$F^B_i=E_\mu[\sigma_iY_B]$，$Y_A,Y_B$ 为非负系数磁源，支撑可以远离边。对任何不同站点 $i,j$ 及从 $i$ 到 $j$ 的一条图测地路 $\gamma=(i_0,\ldots,i_\ell)$，有
$$
 \begin{split}
  -\kappa_\mu(\sigma_i,\sigma_j,Y_A,Y_B)
  &\ge
      \big[F_i^A F_j^B+F_j^A F_i^B\big]\,
               \mathbb P_{\mathrm{bond}}\{i\leftrightarrow j\}\\
  &\ge\big[F_i^A F_j^B+F_j^A F_i^B\big]\,
               \|Q_{i_\ell}\cdots Q_{i_0}\sigma_i\|_\mu^2 .              \tag{12}
 \end{split}
$$
$\mathbb P_{\mathrm{bond}}$ 是各原键独立以 $\tanh^2 J_e$ 打开的测度。第二行尤其适用于 (6) 的真实邻站系数 $E[c_{ij}^2(1-m_j^2)]$。在一条固定的最近邻边和严格记录正平台，若两枚磁源在该边都有 $F\asymp\sqrt{\chi_R/R^3}$，则这个真实截断四点的负值至少为 $c\chi_R/R^3$；这包括磁源与被测边宏观分离的情形，只须相应的二点下界成立。

证明第一步时，对两个具体原自旋根 $x,y$ 使用双电流切换恒等式
$$
 -\kappa_\mu(\sigma_i,\sigma_j,\sigma_x,\sigma_y)
    =2G_{ix}G_{jy}\,
      \mathbb P^{\,i\triangle x,\,j\triangle y}(i\leftrightarrow j).
$$
重复根按奇偶求源。若 $i=x$ 或 $j=y$ 等使某条电流无源，连通事件仍按上式解释；某个配对的两点为零时该项不给下界。给两路电流的**整张边奇偶图**，各路各边的电流量独立地按具有相应奇偶性的 Poisson$(J_e)$ 权取样。任一路为奇的边必开，二路均偶的边以 $1-\operatorname{sech}^2 J_e=\tanh^2J_e$ 打开。因此有源和图在此条件下逐边上盖同一个独立键图。再用交错配对 $iy,jx$，将两式的下界平均，并对 $x,y$ 按正磁源求和。[原 Ising 四点的双电流切换表示](https://arxiv.org/abs/1912.07973)

沿测地路逐次施用真实热浴残差，反复用 (6) 得精确式
$$
 Q_{i_\ell}\cdots Q_{i_0}\sigma_i
   =(-1)^\ell\left[\prod_{k=0}^{\ell-1}c_{i_k i_{k+1}}(\sigma)\right]
                 (\sigma_{i_\ell}-m_{i_\ell}).                            \tag{13}
$$
测地性保证下一站不在任何更早的邻点系数中。每个 $0\le c_{uv}\le\tanh J_{uv}$ 且最后的条件方差至多为一，因此 (13) 的平方范数至多为该路每条边同时打开的概率，不超过 (12) 第一行的连通概率。这段静态论证将首枚与下一枚选择了特定实际站点的更新所产生的平方，放在真正的有源连通事件之下；(5) 的算子正性本身不允许对不同读数随意作有符号极化。

对于一条实际边，更可在 (12) 中保留 (7a) 的**整个**首个邻对修正的对角元。固定边外全部符号，置 $s_i^2=\operatorname{Var}(\sigma_i\mid\text{边外})$，用 $u,v$ 表示两端各自条件中心化并归一化的自旋，$\theta=E[uv\mid\text{边外}]=\sqrt{c_{ij}c_{ji}}\in[0,\tanh J_{ij}]$。两种投影在这两个方向上满足 $P_i u=\theta v,\ P_j v=\theta u,\ P_i v=v,\ P_j u=u$。记 $N_i$ 为 (7a) 那个布朗时钟词中，被 $j$ 隔开的 $i$ 段数。其与外部物理符号独立。每个这样的词与两个 $u$ 配对的结果准确为 $\theta^{2N_i}$；减去条件均值不改变 $E_{ij}$ 的配对。此外 $\langle u,(Q_iQ_j+Q_jQ_i)u\rangle=0$。因此
$$
 \langle\sigma_i,E_{ij}\sigma_i\rangle_\mu
  =\frac8{\pi^2}\,E_\mu\!\left[s_i^2
                 \big(\theta^2-E_{\rm word}\theta^{2N_i}\big)\right]
  \le\frac8{\pi^2}\tanh^2 J_{ij}.                                        \tag{14}
$$
反向，$\mathbb P_{\rm word}(N_i\ge2)>0$ 是一个与图无关的常数。可要求第一条布朗路径在首、末两个互不相交的小时间段内变号，第二条路径在其间另一段内变号，并将初值限制于一个正紧区间；布朗有限维密度严格正给出正概率。于是 (14) 也至少为 $c E[s_i^2\theta^2(1-\theta^2)]=c\|Q_jQ_i\sigma_i\|^2$。由 (12) 的第一行及 (14)，得到原静态四点与频率修正的直接关系
$$
 -\kappa_\mu(\sigma_i,\sigma_j,Y_A,Y_B)
 \ \ge\ \frac{\pi^2}{8}\,[F_i^A F_j^B+F_j^A F_i^B]\,
        \max_{k\in\{i,j\}}\langle\sigma_k,E_{ij}\sigma_k\rangle_\mu .
                                                                            \tag{15}
$$

(12) 在相邻根给出明确的连通四点下界；对宏观相隔的两枚根，只沿一条指定路径的乘积可以指数变小。对两个根都按同一方差归一磁源积分，邻边单独贡献的保证量通常只有 $R^{-3}$。式 (11) 则精确控制了已存在的迟时四点幅度如何传至全符号零频算子。把 (1) 的更大空间块与远距离有源连通关联起来、在无穷多尺度得到正常数的 Binder 下界，仍是未决步骤。
