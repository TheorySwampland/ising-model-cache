# 真空跳积的第二枚占据标记

沿用[首阶真空跳积](first-order-vacuum-jump.md)的 $U=-\kappa_4/2$。下面先在任意有限自由铁磁图 $D$ 证明一个两枚实际格点 $z,w$ 的精确等式，图可在任何一轮普通双真空清除后取定。对 $T$ 为 $D$ 中普通双真空的 $z$ 分量，写 $\Delta$ 为删去 $T$ 后该量的下降，已删站点磁腿补零。令 $f$ 为一枚非负磁源，$V=G(f,f)$、$F_x=G(f,x)$、$U_x=U(f,f,f,x)$。则
$$
 \begin{split}
 E_{00,D}\bigg[ &{\bf1}_{w\in T}
          \left(\frac{\Delta U(f^4)}6+\frac{(\Delta V)^2}2\right)
       +\frac23\,\Delta F_w\,\Delta U_w+\Delta V(\Delta F_w)^2\bigg]\\
     &=U(f,f,z,w)^2+\frac{G(z,w)}{12}\kappa_6(z,w,f,f,f,f).        \tag{1}
 \end{split}
$$
左边各项非负。此式允许 $z=w$。它使在同一份首阶必要的[普通原格跳积](first-order-vacuum-jump.md)上再加一枚分离的完整分量标记时，宏观归一权降到 $o(\delta_R)$。在选首阶非零尺度时还可让承担跳积的同一批中性分量在任一预定紧窗内的**全部磁占据**趋零。

## 两站外场微分

令 $Z_J(\mathbf h)=E_{0,J} e^{\sum h_x\sigma_x}$、$b_{x,J}(\mathbf h)=E_{0,J}\sigma_x e^{\sum h_x\sigma_x}$，缺失的自旋插入取零。$D$ 的重复标记 $zz$ 的源加真空是上述普通双真空根簇。其真实带场协方差等式，乘回分母后为
$$
   E_T Z_{D-T}(\mathbf h)^2=Z_D(\mathbf h)^2-b_{z,D}(\mathbf h)^2 .
$$
在 $h_w$ 作二次微分。对完整图，$\partial_w^2 Z_D=Z_D$、$\partial_w b_{z,D}=E(\sigma_z\sigma_w e^{\sum h_x\sigma_x})$。在 $D-T$，$\partial_w^2 Z_{D-T}={\bf1}_{w\notin T}Z_{D-T}$。再用未微分的式子消去常项、令 $\mathbf h=tf$，得到
$$
 E_T[{\bf1}_{w\in T}e^{2\phi_T(t)}]
 = G_{zw}(t)^2-m_w(t)^2+E_T[e^{2\phi_T(t)}m_{w,D-T}(t)^2],          \tag{2}
$$
其中 $\phi_T=\log(Z_{D-T}/Z_D)$，$G_{zw}(t)=E_{tf,D}(\sigma_z\sigma_w)$ 是带场**未截断**二点；$m$ 为相应磁化。此式直接从两站的真实配分比取得。[重复源的原场系数](connected-current-response.md#两种实际带源分量的揭示次序)

记 $g=G(z,w)$、$U_{zw}=U(f,f,z,w)$、$K_6=\kappa_6(z,w,f^4)$。到所需阶为止，
$$
 \begin{aligned}
 m_x(t)&=F_x t-U_x t^3/3+O(t^5),\\
 G_{zw}(t)&=g+(F_zF_w-U_{zw})t^2
    +[K_6/24-(F_zU_w+F_wU_z)/3]t^4+O(t^6),\\
 e^{2\phi_T(t)}&=1-\Delta V\,t^2+
                  [\Delta U(f^4)/6+(\Delta V)^2/2]t^4+O(t^6).
 \end{aligned}
$$
用 $E\Delta V=F_z^2$ 消去 $F_z^2 F_w^2$，用 $E\Delta F_w=F_zg$ 消去相应的 $g F_zU_w$。在末项中展开 $F_w U_w-E F_{w,D-T}U_{w,D-T}=F_w E\Delta U_w+U_wE\Delta F_w-E[\Delta F_w\Delta U_w]$。重复 $zz$ 的四槽根删式还给
$$
     E\Delta U_w=g U_z+3 F_z U_{zw}-3E[\Delta V\Delta F_w].
$$
代回 (2) 的 $t^4$ 系数，所有剩余的 $F_zF_wU_{zw}$、$gF_wU_z$、$F_wE[\Delta V\Delta F_w]$ 均消去，得到 (1)。同站公式也可直接按 $\sigma_z^2=1$ 取系数。该论证在 $D$ 已删的格点处可将无钟的查询项整体置零。

## 两个分离的实际标记

假定 $1<p<3/2$ 正则变化，且所有宏观磁化切向高斯。沿同样的原 $R$ 记录，取任意可随机的诱导删图 $D$，其后条件于 $D$ 再抽一份普通双真空。以 $\mu_C=(R^3 h)^{-1}\sum_{z\in C}\delta_{z/R}$ 衡量各完整分量的归一占据。若非负光滑 $W_1,W_2$ 的固定支撑有正距，则
$$
       \sup_D E_{00,D}\sum_C\mu_C(W_1)\mu_C(W_2)\,
                 [G_D(f,f)-G_{D-C}(f,f)]^2=o(\delta_R).             \tag{3}
$$
$f$ 已按磁化规范。按两个钟标格权求和时，(1) 右方可将 $G,U,\kappa_6$ 都换成原未删图上盖，来自有符号偶阶累积量对铁磁键的耦合单调性。$U_H(f,f,z,w)/h$ 对相隔正宏观距离的 $z,w$ 一致趋零。可按原格反射和热转移对两尖端加两光滑源作 Wick 识别；若两尖端靠近 $f$ 的支撑，在光滑端的时间坐标中先删投影重合的薄层，再用局部平方可积性撤薄层。另一方面，其按 $R^{-6}$ 两点积分由 $C\delta_R$ 支付。因此首项平方归一后的积分是 $o(\delta_R)$。$G(z,w)/h$ 在此有定上界；六阶归一积分由宽源 Lee–Yang 界 $C\delta_R^{3/2}$ 支付。[真实两尖端的 Wick 极限](point-vacuum-clearing.md#保留两个确切且分开的格点) · [六阶真磁上界](connected-current-response.md#两种实际带源分量的揭示次序)

## 补回近对角标记

以下说明怎样在必有非零跳积的同一首阶尺度混合中，把 $W_1,W_2$ 换成任意非负紧体形状。对任一单独的向后幂记录 $\delta_r\le (R/r)^\eta\delta_R$，也有相应的 $o(\delta_R)$ 单列式。在 $s\le 1+|z-w|<2s$ 的二进壳上令 $e=s/R$、$p<a<3/2$。两小盒统计及四槽 Hölder 给
$$
 h^{-1}\int_{R,\mathrm{壳}} U_H(f,f,z,w)
              \le C e^{3-a}\sqrt{\delta_s\delta_R}.                 \tag{4}
$$
这里 $\int_{R,\mathrm{壳}}$ 是两个紧窗变量的格胞和。证明是 $O(e^{-3})$ 组相邻小盒对，各取两份质量 $O(e^3)$，两小窗概率规范的二槽费用 $q(s)\sqrt{\delta_s}$，另两宏观磁源费用 $\sqrt{\delta_R}$。还总有 $U_H(f,f,z,w)\le F_zF_w\le C h$。[已接通磁簇的同一小盒估计](connected-current-pair-occupation.md#归一占据在格距处的磁能)

给 $\kappa_6$ 取两个均属于已平滑 $f$ 槽的锚。由四阶正亏损随这两锚间的铁磁耦合增加，六阶有上盖
$$
 0\le \kappa_6(z,w,f^4)\le C[ G(f,f)U(f,f,z,w)+F_zU(f,f,f,w)
                                      +F_wU(f,f,f,z)] .              \tag{5}
$$
确实对其余四个磁插入的负四阶就两锚的点耦合微分，把该导数写成负六阶加上将剩余四标签按 $1+3$ 分给这两锚的二点乘负四阶；再按两份 $f$ 的非负格权求和。同站两锚时直接由同站自旋平方和相同分拆取等。此取锚使二点那条腿至少有一个光滑端。$U(f,f,f,z)\le C\sqrt h\delta_R$ 对紧窗一致。结合 (4)、$G(z,w)/h\le C e^{-a}$，得 (1) 右方两项按 $h^{-2}\int_{R,\mathrm{壳}}$ 的和至多
$$
                 C e^{3-2a}\sqrt{\delta_s\delta_R}
                                 +C e^{3-a}\delta_R .                \tag{6}
$$
尤其在 $2a+\eta/2<3$ 的向后记录，归一后 $s\le\epsilon R$ 的总额至多 $C(\epsilon+R^{-1})^{3-2a-\eta/2}$。对其它标签先用 (3) 的离对角证明，再令 $\epsilon\downarrow0$。

为与一阶非零性一起选尺度，记[首阶齐次混合](fractional-retarded-defect.md#从原四端建立齐次一阶极限)中 $R=2^j$ 的概率权为 $\lambda_{n,j}=\beta_j e^{-b_n|j-k_n|}/Z_n$，$b_n\downarrow0$、$\beta_j\asymp\ell(2^j)^2\delta_{2^j}$、固定前缀的权趋零。对 $s=2^{j-d}$、$j\ge d$，有
$$
   \sum_{j\ge d}\lambda_{n,j}
             \sqrt{\delta_{2^{j-d}}/\delta_{2^j}}\le C_{\eta}2^{\eta d}
                                                                      \tag{7}
$$
于充分大的 $n$。用 Cauchy–Schwarz 后，只须按 $\lambda$ 求两个缺口的比；相消 $\delta_{2^j}$，在归一和中移 $j\mapsto j-d$，核权代价至多 $e^{b_n d}$，慢变因子的比由任一小的 Potter 幂支付。选 $\eta<3-2a$。由 (6)、(7)，同样能在该概率混合中统一撤去相对近对角，而固定分离的 (3) 因逐尺度趋零也在混合中趋零。故对任何固定紧 $W,W'$ 与有限 $T$，
$$
 \sum_j\lambda_{n,j}\frac1{\delta_R}
 \int_0^T E\,E_{00,J_t}\sum_C\mu_C(W)\mu_C(W')
                [G_{J_t}(f,f)-G_{J_t-C}(f,f)]^2\,dt\longrightarrow0. \tag{8}
$$
$J_t$ 可取[一阶跳积实验](first-order-vacuum-jump.md)自己的当时余图。因为单图上界对所有 $D$ 一致，累积时间不要求再作独立混合。

首阶全局反证也可直接对这组 $\lambda$ 作出：若所有确定协议的单标正跳积在该混合中均趋零，[确定性外腿传播及正截肢的矛盾](first-order-vacuum-jump.md#整空间杀灭使正截肢与次数冲突)逐式照用。故可选固定 $W,T,f$ 及一列尺度，使 (1) 所论的单标权 $\int_0^T E\sum_C\mu_C(W)(\Delta_C V)^2dt$ 至少为 $c\delta_R$，同时对任何给定有限组 $W'$ 有 (8) 中逐尺度归一量趋零。抽取时用单标权除 $\delta_R$ 的统一有界性，再对 (8) 用 Markov 不等式；可数穷竭紧窗按慢对角选择。在这份单标、平方磁损失偏置的实际清除跳跃中，被选的同一个中性分量 $C$ 满足
$$
                            E_{\mathrm{jump}}\mu_C(W')\to0             \tag{9}
$$
于每个固定紧窗。跳跃量按没有再添第二份图的完整本簇计数。它在一次真实分量删除中同时影响两份磁读数，却在这一抽样下具有趋零的宏观磁占据。$C$ 仍可能有宏观格距的细臂；(9) 单独不能把它的物理顶点压缩为单一位置。

## 同一个小磁占据分量仍须有多大格距

上述选择可同时要求 $\delta_R=R^{-o(1)}$。对每个固定 $b>0$，在 $\delta_{2^j}<2^{-bj}$ 的坏层有 $\beta_j\le C_b2^{-bj/2}$。于 $j\le k_n/4$ 用 $e^{-3b_n k_n/4}$ 乘这些坏层的可和上盖；其余直接用 $\sum_{j>k_n/4}2^{-bj/2}$。两项除以 $Z_n\ge\beta_{k_n}\ge e^{-b_n k_n/2}$ 都趋零。因此在已需的正概率混合份额中可逐个撤去这些坏层。

对由 (9) 的同一规律所选的真中性孔，还有
$$
 P_{\mathrm{jump}}\!\left(\operatorname{diam}(C)\le R^\gamma\right)\to0
               \quad\left(0<\gamma<\frac{p}{6-3p}\right).           \tag{10}
$$
确实在任一确定 $D$ 上，若 $C$ 是给定删点集，其引起的 $\Delta_C V$ 至多 $\sum_{x\in C}G_D(f,x)^2\le C h|C|$。给原 $ff$ 一条真骨架；避开删点的骨架在删图的未归一权只增，故删域损失至多旧磁腿乘骨架命中率。骨架包含在另加一份真空的开放分量内，以后者的一访对 $x\in C$ 作并集上盖并把两端平滑，就得所需式。$f$ 紧支撑有界且按原磁规范，$G_H(f,x)\le C\sqrt h$ 在全格一致。[真骨架的避障权与原磁一访](first-backbone-meeting.md)

清除时刻 $J_t$ 再取双真空的剩余分量，可与原一张普通双真空中尚未被时钟删掉的完整分量逐簇相同。故对直径至多 $s$ 的孔，未归一平方跳积时间质量至多
$$
 C_T h\sup_z E_{00,H}|C_z\cap Q_s(z)|^2\le C_T h s^6 q(s)^3 .
$$
前式将每个初始钟标 $z$ 的 $R^{-3}/h$ 权乘 $(Ch|C_z|)^2$，并只在固定紧窗求和。后式用双真空三点同簇率至多 $2G(z,x)G(x,y)G(y,z)$。对 $y$ 先用两条局部平方核的 Cauchy–Schwarz，代价至多 $C s^3q(s)^2$，再对 $x$ 用一次行和；$2p<3$ 支付至真实格点的平方和。若 $s=R^\gamma$ 且满足 (10)，这个上盖是 $R^{-c_\gamma+o(1)}$，相对单标质量 $\ge c\delta_R$ 可忽略。[真格点三访与磁核三角形](vacuum-palm-occupation.md#同端点两份有源电流及两次独立真空增广)

## 保留宏观格臂所需的一对磁零点

在 (9) 同一批首阶平方跳积的选取中，把其宽正磁源记 $f$，可使分母 $\int E\sum_C\mu_C(W)(\Delta_C V)^2dt\ge c\delta_R$。选一枚正宽包络 $F$ 同时支配所需的 $f$、钟区与固定小平移；它的四阶与原先选的 $\delta_R$ 有统一双侧比较。第三次单跳磁损失满足
$$
  E\int_0^T\sum_C\mu_C(W)(\Delta_C V)^3dt
              \le C\,[\kappa_{6,H}(F^6)+\delta_R^2].                \tag{11}
$$
在 $J_t$ 的重复根 $zz$ 源场指数式中看 $f$ 的六阶微分。各项同为负号，因 $\Delta V,\Delta U(f^4),\Delta\kappa_6(f^6)$ 在删点时均非负。留住 $(\Delta V)^3/6$ 在 $t_f^6$ 的系数（此处 $t_f$ 为外场），即 $E_{C_z}(\Delta V)^3\le[-\kappa_8(z,z,f^6)]/120$。在 $\partial_{h_z}^2\log Z=1-m_z^2$ 微分又得到
$$
 -\kappa_8(z,z,f^6)
        =12G(f,z)\kappa_6(z,f^5)+20\kappa_4(z,f^3)^2.
$$
各个右侧量以全图正形状上盖。$G(f,z)\le C\sqrt h$，把 $\kappa_6(z,f^5)$ 按 $W$ 平均并除 $\sqrt h$ 至多是 $C\kappa_6(F^6)$。四阶的单尖上界为 $C\sqrt h\delta_R$。乘站点钟率再积分即得 (11)。Lee–Yang 也总有 $\kappa_6(F^6)\le C\delta_R^{3/2}$。因此按已选平方磁损失偏置的单跳满足 $E_{\rm jump}\Delta_C V\le C\sqrt{\delta_R}$。反向有 $E_{\rm jump}(\Delta_C V)^{-1}\le C/\delta_R$，因一次损失的钟积分至多初始 $G(f,f)$。

大格臂的普通钟总质量有 $E\sum_{C:\,\operatorname{diam} C\ge\epsilon R}\mu_C(W)\le C_\epsilon$，并且对先前任一清除时刻的剩余分量也成立。第一式来自全格根在盒六面的一臂反射 $Cq(c\epsilon R)$；第二式仍可在原一张双真空中只保留未遇钟的整簇。对这样的大格臂，用一次总钟质量与 (11) 对平方跳积作 Hölder，即得
$$
 E\int_0^T\sum_{C:\,\operatorname{diam} C\ge\epsilon R}
           \mu_C(W)(\Delta_C V)^2dt
       \le C_{\epsilon,T}[\kappa_6(F^6)+\delta_R^2]^{2/3}.           \tag{12}
$$
从而若 $\kappa_6(F^6)=o(\delta_R^{3/2})$，则在 (9) 的同一首阶读数中 $\operatorname{diam}(C)/R\to0$ 依概率，而 (10) 的格距下界保持。如果另在一条子列有固定宏观 $\epsilon>0$ 的格臂承担正的平方跳积份额，则在该子列 $\kappa_6(F^6)\ge c_\epsilon\delta_R^{3/2}$。写 $iy_1$ 为宽磁源 $F$ 最近的上半轴 Lee–Yang 零点。$\sum y_l^{-6}\le y_1^{-2}\sum y_l^{-4}$，而 $\sum y_l^{-4}\asymp\delta_R$，所以此时
$$
             y_1\asymp\delta_R^{-1/4},\qquad
             y_1^{-4}\ge c_\epsilon\sum_l y_l^{-4}.                  \tag{13}
$$
可先在自由有限外图读零点，再沿耗尽取逼近该尺度前六磁矩的图；真实紧支撑归一磁化本身的整函数也有相同的偶零点乘积，可能的 Gaussian 整函数因子只影响二阶。固定 $\epsilon$ 后 (13) 约束一对实际磁零点必须承担的四阶份额。[磁化的实测零点乘积](shell-cluster-threshold.md) · [普通双真空的全窗一臂质量](magnetic-occupation-on-backbone.md#由共同双真空估计实际路径附近的所有长分量)
