# 真磁根及内部占据标记在原格小盒内的连通质量

在精确临界三维最近邻无限自由态，按 $u(a/R)v(b/R)G(a,b)$ 取两枚磁端，再抽独立的 $ab$ 电流和一份真空，$K$ 是完整源分量。以下假设在所选记录，原方差规范的场高斯，协方差为正倍数的 Newton 核，且没有接触原子。在避开对角的紧集上写 $G(\lfloor R x\rfloor)/h_R\to c/|x|$，$a_R=b_R^2R^3$，故 $a_R R^3 h_R\asymp1$。对每个固定 $0<\epsilon<1$，$a_R\chi_{\lfloor\epsilon R\rfloor}\asymp\epsilon^2$ 于先取格距极限的意义下成立，比较常数可统一取。所用 $\chi_s$ 是 $Q_s=[-s,s]^3$ 的易感率。原 $\mu_R=a_R\sum_{x\in K}\delta_{x/R}$ 与两端点联合趋于随机时长 Brownian 桥的占据和两端。[占据极限及端点联合识别](current-occupation-limit.md)

考察两种真实的格点标记 $z$。

* $z=a$ 是原磁端。两源 $u,v$ 是正距离分离的非负光滑体源。
* 在与两源都正距离分离的第三个体窗内，取非负非零光滑 $w$。给原试验乘 $\mu_R(w)/E\mu_R(w)$，再按 $w$ 从 $K$ 内选 $z$。这使内部标记按实际占据加权，称为 Palm 标记。逐 $a,b,z$，总图等同两份真正的独立 $az,bz$ 电流，二者的单色源骨架都从 $z$ 接向远端。

令 $s=\lfloor\epsilon R\rfloor$、$D=z+Q_s$，$\epsilon$ 足够小使端窗彼此有余量。$C_z^D$ 表示在同一原整数并图中只许使用 $D$ 内键时 $z$ 能到达的顶点。对两种标记均有
$$
 \limsup_{R\to\infty}
 P\bigl(|C_z^D|\le\delta\chi_s\bigr)
    \le C_\epsilon\sqrt\delta\,\bigl[\log(2/\delta)\bigr]^{3/2}
       \qquad(0<\delta<1/2).                                      \tag{1}
$$
因此对实际源和实际内部 Palm 点，量级 $\chi_s$ 的邻域质量可以用同一小盒内的格点路径接到标记。下面还控制两枚近点同属原源簇、却必须出盒再相连的概率。两个结论都保留了格点连通性，单独的测度弱收敛不能给出它们。

## 两个近点只有绕到盒外才能相连的费用

在有限自由图 $H$ 先固定四枚互异点 $a,b,x,z$。定义
$$
 e_D(x,z)=G_H(x,z)\,P_H^{xz}\{\text{从 }x\text{ 到 }z\text{ 的有序单色骨架离开 }D\}.
$$
第一、二色使用同一套预定边序。从 $x$ 出发，每次走所查见的第一条奇键。若额外的一份四源电流在 $x$ 出发首达 $a,b,z$ 之一，便在那里截断。对于 $ab$ 加真空的总图记 $x\not\leftrightarrow_D z$ 为没有盒内连通，得到有限图界
$$
\begin{aligned}
 G_H(a,b)\,P_H^{ab,0}(x,z\in K,\ x\not\leftrightarrow_D z)
 \le{}& G_H(a,b)e_D(x,z)^2\\
 &+[G_H(x,a)G_H(z,b)+G_H(x,b)G_H(z,a)]e_D(x,z).                \tag{2}
\end{aligned}
$$
确实，在 $x,z$ 全图相通事件上沿两色总图的一条 $xz$ 路换源，变成 $(abxz,xz)$。换源只改变整数的颜色，保留全图及盒内连通。此时可放宽 $z$ 还须与 $a$ 相通的条件。第二色真 $xz$ 骨架必出盒，给第一个 $e_D$。在独立第一色，若从 $x$ 首中 $z$，这条前缀也须出盒。对其高温权 $\rho_H(\gamma)$ 求和，余腿 $G_{H-I_\gamma}(a,b)\le G_H(a,b)$，前缀总和至多 $e_D(x,z)$。首中 $a$ 或 $b$ 时放开出盒限制，由同一分解得到交叉的两项。尤其 $G_H(a,b)$ 对应的配对付两笔出盒费用。[有序骨架及余图分解](first-backbone-meeting.md) · [多源的首个叶端分解](high-order-switching.md)

取全格自由耗尽。若 $|x-z|_\infty\le s/4$，在 $z+Q_s$ 的六面按首次出盒停骨架，逐面反射剩余磁端。每个像点到 $x$ 的距离至少 $cs$，得 $e_D(x,z)\le C q(\lfloor c s\rfloor)$，$q(r)=G(re_1)$。可先在对每个指定面反射对称的自由盒中操作，再耗尽。[Camia–Jiang–Newman，命题 2 和式 (48)–(58)](https://arxiv.org/html/2011.02814#S3)

在第一个标记律中，只有 $a$ 与 $x$ 两枚近点。在 $x\in K$ 上换源为 $(ax,xb)$，遂有
$$
 P_H^{ab,0}(x\in K,\ x\not\leftrightarrow_D a)
    \le e_D(x,a)\,\frac{G_H(x,b)}{G_H(a,b)}.                    \tag{3}
$$
第二种标记中，给定 $a,b,z$ 的单访恒等式把 (2) 的右边除以 $G(a,z)G(z,b)$。固定 $0<\rho<1/4$，在 $|x-z|_\infty\le\rho s$ 上，端窗间的各长腿均与 $h_R$ 常数倍可比。故第一种错接概率至多 $Cq(cs)$，第二种至多 $C[q(cs)+q(cs)^2/h_R]$。在两种情形都有
$$
 \limsup_R \frac{E\,|(K\setminus C_z^D)\cap(z+Q_{\lfloor\rho s\rfloor})|}{\chi_s}
 \le C_\epsilon\rho^3 .                                          \tag{4}
$$
第一种 $C_\epsilon$ 可统一取常数，第二种可取 $C(1+\epsilon^{-1})$。仅把两点在全图同簇的概率作常规树图上盖，会留下在 $x-z$ 奇异的短腿，内球大小只给 $\rho^2$，不够以下应用。

## Brownian 局部时间和真实小盒

对 Palm 标记，联合极限是先取 Brownian 的真实占据，再按同一 $w(z)\,d\mu(z)$ 作 Campbell 加权。确切地，对端点、标记、占据的有界连续局部测试，给 $\mu_R(dz)$ 积分即为一个连续积分泛函，截去 $\mu_R(w)$ 的大尾后可传极限。$\sup_R E\mu_R(w)^2<\infty$ 来自两访不等式及局部可积核。由 Brownian 半群和 Markov 性，给定离散化前的连续标记位置 $z$ 后，前后两段分别是从 $z$ 到 $u$、$v$ 的独立随机时长 Green 桥，端窗与标记有正余量。[Brownian 表示式 (2)](current-occupation-limit.md) · [有限图两访式 (A.10)–(A.12)](https://arxiv.org/html/1912.07973v4#A1)

取 $r=\rho\epsilon$ 的宏观半径。对真端点，在 Brownian 路径从以该端为心的半径 $r/2$ 的球首次离开前，时长全计入以 $r$ 为半径的盒占据。对 Palm 标记只用两段中的一段即可。Green 桥到源窗的条件权在出球处与在起端的比有共同上界，由分离的 Newton 磁势直接得到。普通 Brownian 运动的出球时间 $\tau$ 满足 $P(\tau\le t)\le C e^{-c r^2/t}$，例如对三条坐标的最大位移逐一反射。用一个以标记为心、缩放后支撑在上盒且在内球上为一的连续测试，连同原磁端或 Palm 标记取联合极限，得到
$$
 \limsup_R P\!\left(
        |K\cap(z+Q_{\lfloor\rho s\rfloor})|\le 2\delta\chi_s
                 \right)\le C e^{-c\rho^2/\delta}.               \tag{5}
$$
若 $|C_z^D|\le\delta\chi_s$ 且 (5) 中的质量大于 $2\delta\chi_s$，则 (4) 中被迫绕远的质量大于 $\delta\chi_s$。由 Markov 不等式，上极限至多 $C e^{-c\rho^2/\delta}+C_\epsilon\rho^3/\delta$。对充分小的 $\delta$ 取 $\rho^2=K_0\delta\log(2/\delta)$，其余 $\delta$ 放宽常数，即得 (1)。同尾界也用于另一外端。

## 独立单色电流能在哪些薄层接手

另有一个不经占据加权的排除。取固定宏观厚度的同心立方环带 $\mathcal A_R$，与磁端窗相隔正距。给独立于一份真实单色电流 $n$ 的任意点集 $T$。$n$ 可无源，也可在两个固定分离远窗中取源 $a,b$，以下一臂概率在其端点上一致。选足够小的固定 $d>0$，使对任一 $y\in\mathcal A_R$，$Q_{2dR}(y)$ 仍避开端窗。记 $J_R$ 为那些层 $j$，使 $T\cap\partial Q_j$ 含有某个在 $n$ 中具有长至少 $dR$ 的径向一臂的点。这里的一臂指从该点连到其自身 $Q_{dR}$ 的边界。若 $|T\cap\mathcal A_R|\le\delta\chi_R$，则逐 $T$ 有
$$
 E_n(|J_R|/R\mid T)\le C_d\delta .                               \tag{6}
$$
还可仅按 $T$ 先选环带中交点最少的层。在该层看到上述任一臂的概率至多 $C_d\delta$。例如 $T$ 可来自另一真实独立磁电流，其中的一条已选定骨架也可作 $T$。

证明对每个 $y$ 固定六个距 $y$ 为 $\lfloor dR\rfloor$ 的格面。若单色正支持触及其中一面，则在由此面折叠的单电流图中 $y$ 可达面。沿可达的折叠路径换色，给 $y,\theta y$ 添镜像双源。总重和折叠连通事件不变。对 $ab$ 电流，未归一事件质量因此至多 $\langle\sigma_a\sigma_b\sigma_y\sigma_{\theta y}\rangle$。Lebowitz 上界除以 $G(a,b)$ 得
$$
 P^{ab}(y\leftrightarrow\partial Q_{dR}(y))
 \le Cq(\lfloor c dR\rfloor)+C_d h_R .
$$
无源时只保留镜像二点。对每个面先取反射对称的自由耗尽。在 Coulomb 记录中上界为 $C_d h_R$，故 $E|J_R|\le C_d h_R |T\cap\mathcal A_R|$。由 $\chi_R\asymp R^3h_R$ 及红外 $Rh_R\le C$ 即得 (6)。最稀层的点数至多 $C|T\cap\mathcal A_R|/R$，逐点并集即给该层的论断。[Duminil-Copin–Panis，折叠换源引理 2.3](https://arxiv.org/html/2404.05700v2#S2.SS2)

因此任一占据量趋零的独立单色集合，无法在固定正比例的径向层都和另一份真实单色长臂重合。式 (1) 处理当前增广簇内真正的根与占据标记，但无权单色骨架首次过窗的分布可以相对于占据标记奇异。以到达格点的指标逐点移根，或只按穿过半径的次数抽样，仍有每次至少 $R$ 个格点与 $\chi_R$ 之间的量级差。任意固定开球失去全部占据、其中却有真正单色骨架穿越的概率，尚未由这里的估计排除。

## 真实首达前缀的尖端在干净半空间内不能集中于小集

这节采用正经典 Coulomb 振幅分支，故在所有格距有 $G(i,j)\asymp(1+|i-j|)^{-1}$。取原单色有序骨架首达一张格面后的前缀，$z$ 为尖端，$J$ 为删除已检查键的自由余图。对给定前缀这一图是确定的，前半空间的内部全部干净。$V$ 是深处的一枚光滑非负概率体源，$U$ 是与 $V$ 分离而能经干净深部窗口相连的另一枚开盒。取 $W\ge0$ 光滑、紧支撑在 $U$。几何以固定宏观比例选取，$s_z=G_J(z,V)>0$。每个可行前缀都满足以下局部反 Hölder 界，其中 $\eta>0$ 与前缀无关，
$$
 R^{-3}\sum_{x\in RU}\left[\frac{G_J(z,x)}{s_z}\right]^{1+\eta}
              \le C_U .                                           \tag{7}
$$
这里及以下可把 $U$ 略放大到若干宏观二进格盒；都与可能的检查键留有正距。

具体地，写 $f(x)=G_J(z,x)$。对 $U$ 内的格盒 $B$，设其边长与 $r\ge1$ 可比，且足够大的固定倍扩大盒仍在干净区域。这个要求只需在有限个覆盖 $U$ 的大格盒及各自子盒上满足。对每个 $x\in B$，在扩大盒用六面镜像下界，得 $\min_{i\in B}G_J(i,x)\ge c/(1+r)$。另一方面，Coulomb 上界及平方核求和给
$$
 \sup_{i,x\in B}|B|^{-1}\sum_{j\in B}G_J(i,j)G_J(j,x)
                 \le C/(1+r)^2 .
$$
在两点 $z,x$ 的中继不等式中，以 $B$ 上的均匀权作中间源，分子至少为 $(c\overline f_B/(1+r))^2$，分母至多为 $C\overline f_B/(1+r)^2$，其中 $\overline f_B$ 是 $B$ 内平均。故 $f(x)\ge c\,\overline f_B$。同一中继不等式在端点 $z,V$ 上取一枚固定深部测试 $B$，其 $G_J(i,V)\asymp h_R$ 由干净盒链保证，给 $\overline f_B\le C s_z$。[中继式及盒内传播 (1)–(2)](interior-point-correlation.md)

在包含子盒 $B$ 的固定大二进格盒上以 $M f$ 表示二进极大平均。对 $l$ 大于大盒平均 $m$，$\{M f>l\}$ 中每枚极大二进盒的平均最多为 $8l$，且盒上 $f\ge cl$。因此 $\int_{\{Mf>l\}}f\le8 l\,|\{f\ge cl\}|$。将 $\int f^{1+\eta}\le\int f(Mf)^\eta$ 按层积分，得
$$
 \int f^{1+\eta}\le m^\eta\int f+
          \frac{8\eta c^{-1-\eta}}{1+\eta}\int f^{1+\eta}.
$$
取足够小的固定 $\eta$ 吸收第二项，求和覆盖盒得 (7)。这一步使用全尺度的 Coulomb 比较，单列宏观二点核收敛本身不提供所用的逐二进盒常数。

这个尖端界让有限强度清除的平均存活率有确定的两点预解式。仍然逐前缀在 $J$ 中抽 $zV$ 电流与同图真空，$K_J$ 为其源簇。写 $G=G_J|_{RU\times RU}$、$B=\sqrt W$ 为格点乘子，下面的内积是**未归一格点求和**。则对每个先固定的 $T>0$ 一致于这些前缀有
$$
 E^{zV,0}_{J,J} e^{-T a_R\sum_{x\in K_J}W(x/R)}
 =1-\frac{T a_R}{s_z}
  \left\langle B G_J(\cdot,z),(I+T a_R B G B)^{-1}B G_J(\cdot,V)\right\rangle
  +o_R(1).                                                        \tag{8}
$$
(8) 允许 $s_z$ 远小于全格二点。其左端采用续腿余图的两份电流。[首达格面后与真实全图真空的逐探测集比较](first-plane-magnetic-mass.md)

为证 (8)，在 $J$ 的独立双真空上运行速率 $a_R W$ 的时钟，$J_j$ 暂记清除后协方差矩阵 $a_RB G_{{\rm rem}(j)} B$，$J_0=a_RBGB$。本段的空间范数与内积使用 $R^{-3}$ 倍格点计数。令 $A_j=J_0(I+jJ_0)^{-1}$。对任意确定的、有统一上界的格点测试 $w$，协方差流的强稳定性给 $(J_j-A_j)w=o(1)$ 于空间和概率的联合 $L^2$，以及
$$
 v_j-(I+jJ_0)^{-1}v_0=o(1)\quad\text{于同一 }L^2,\qquad
 v_j=B G_{{\rm rem}(j)}(\cdot,V)/h_R .
$$
这些界在 $0\le j\le T$ 和这里的余图中一致。确实，原证明中窗口正包络及 $V$ 的四阶缺口随删键不增，从上由未删全格的同一平滑正包络支付，并沿高斯记录趋零。近对角用全格可积核，行和也由全格上盖。无需预设 $J$ 自身的标度极限。矩阵测试可随余图改变，只要在开始时确定且保持统一的坐标上界。[有限时钟流与矩阵稳定化 (2)–(6)](volume-mask-prediction.md) · [删键下的负四阶单调性](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-3/work/local-magnetic-response.md)

在三维，由 $\sum_{|x|\le CR}G(x)^2\le C R$ 及 $a_R=O(R^{-2})$，$J_j$ 的空间 $L^2\to L^\infty$ 算子范数一致有界。$A_j$ 也有同一性质，因为谱上的 $(I+jJ_0)^{-1}$ 为压缩。$v_j$ 及 $(I+jJ_0)^{-1}v_0=v_0-j A_j v_0$ 均有坐标上界。因此上段的误差在任意固定有限指数的联合 $L^p$ 中仍趋零。

记 $k_j=B G_{{\rm rem}(j)}(\cdot,z)/s_z$。GKS 给 $0\le k_j\le k_0$，而 (7) 控制 $k_0$ 的 $L^{1+\eta}$。不必控制 $k_j$ 的随机波动。给定终止时刻 $\tau\le T$ 及有界确定测试 $w$，取 $w_j=(I+jJ_0)(I+\tau J_0)^{-1}w$。这些测试保持有界，且 $w'_j=A_jw_j$。原清除的准确漂移遂给
$$
 \frac{d}{dj}E\langle k_j,w_j\rangle
       =E\langle k_j,(A_j-J_j)w_j\rangle .
$$
右边的时间积分为 $o(1)$，用 (7) 与矩阵误差的联合 $L^{(1+\eta)/\eta}$ 界即可。因此 $E\langle k_\tau,w\rangle=\langle k_0,(I+\tau J_0)^{-1}w\rangle+o(1)$。最后 $E G_{{\rm rem}(j)}(z,V)/s_z$ 的负漂移为 $a_R R^3 h_R E\langle k_j,v_j\rangle$。先用强稳定性换去 $v_j$，再以上式取 $w=(I+jJ_0)^{-1}v_0$。对 $j$ 积分，使用 $\int_0^T(I+jJ_0)^{-2}\,dj=T(I+TJ_0)^{-1}$，便回到 (8) 的格点求和规范。有限图清除恒等式把该混合协方差准确等同于左端存活率。在固定 $R$ 的自由耗尽中可传递全部局部选择。

如果期望进一步让 $T$ 趋于无穷，尖端的归一初势 $G_J(z,\cdot)/s_z$ 仍出现在 (8) 中。反 Hölder 性支付了正深度窗口的稀疏高峰，尚未识别这份势在停止平面上究竟从何处进入，也未证明所有无权访问点处的占据正性。

## 停止平面上的正入口及其占据律

把停止平面记为 $P=\{x_1=0\}$、前方半空间记为 $H^+=\{x_1>0\}$。起源 $u$ 紧含于负半空间，真实远端 $V$ 紧含于正半空间，二者为非负光滑概率源。本节仍取正经典振幅分支，宏观协方差写为 $C(x,y)=A/|x-y|$，于是 Brownian 生成元为 $(4\pi A)^{-1}\Delta$。任取由真实首达前缀决定的权 $0\le E_R\le1$，它可以记录起点、真实首达位置 $Z_R$ 及先前的路径。对正半空间的目标 $y$ 取子列极限
$$
 F_E(y)=\lim_R a_R R^3\sum_a u_R(a)G(a,\lfloor Ry\rfloor)
                              P^{a,\lfloor Ry\rfloor}(E_R).
$$
这里 $u_R$ 归一成概率质量，$P(E_R)$ 对非指标权表示该权的期望。对正半空间的紧集，原反射正性给预紧性及 $0\le F_E\le C u$、$\Delta F_E=0$。这是过去只读首面以前的原权，而所有目标和反射后的测试都离该面有正距。在完全位于负半空间的半空间历史先用大盒截断，再去掉截断，亦可直接在过正深度的分隔面作同样的切口。$E_R=1$ 时 $F_1=C u$。[过去事件和外磁端的调和性 (14)–(15)](wire-tortuosity.md)

对任何 $W\in C_c^\infty(H^+),\ W\ge0$，定义 $C_W=(C^{-1}+W)^{-1}$。沿同一子列，带过去权的**原** $ab$ 加真空占据有
$$
 \lim_R E_{uV}\!\left[E_R\, e^{-\mu_R(W)}\right]
 =\frac{1}{C(u,V)}\left[\int V F_E-\int W F_E(C_W V)\right].    \tag{9}
$$
先可令 $W$ 与 $V$ 分离，窗口位置不分离时下面的清除估计同样成立。确切地，在固定 $W,V$ 的紧包络上，$G_J(i,V)\le Ch_R$ 由全格一次核行和给；$G_J(i,V)\ge c h_R$ 只须在 $V$ 支撑内另取一小块及一条干净盒链。后者可把与 $i$ 很近的共同支撑放在同一大自由内盒中作下界。因此 (7)–(8) 对该情形仍成立。

为证 (9)，先按真实 $u,V$ 磁腿权抽前缀 $\alpha$，作同图 $J,J$ 续腿试验。对任一正半空间的中间目标 $x$，所有通往 $x$ 的有序骨架都先过面，故前缀权分解给准确恒等式
$$
 E_{uV}\!\left[E_R\,G_J(z,x)/s_z\right]
   =\frac{\sum_a u_R(a)G(a,x)P^{a,x}(E_R)}{G(u_R,V_R)} .       \tag{10}
$$
还可在 (8) 中将 $J_0,v_0$ 换回全图的相应确定量，误差在前缀平均中趋零。确实，原增广簇 $K$ 含 $\alpha$ 的所有顶点，故 $J$ 保留全图删去 $K$ 后的图。任意固定非负体源对上的删域协方差损失，由其与 $u,V$ 的原负四阶缺口上盖，按原规范趋零。$W$ 的包络和 $V$ 允许重叠，删点的端点按零延拓，换源时保留原标记；重合格点的相应格胞对积分也可用全格可积二点上盖后忽略。对 $a_RR^3(G-G_J)$ 的核平方，距对角 $\le \epsilon$ 的误差期望以全格平方核积分 $C\epsilon+o(1)$ 上盖，离对角则以全格一致上界乘上述非负一次损失。因此在任何固定正半空间窗口有均方 Hilbert–Schmidt 损失趋零，相应的 $v_0$ 也在 $L^2$ 中恢复。预解恒等式、算子压缩和前节的 $L^\infty$ 上界遂将配对测试的误差压到任意固定的有限 $L^p$。最后用 (7) 的共轭指数使与 $k_0$ 配对的平均误差趋零，再用 (10) 对 $k_0$ 取平均得 (9) 的右边。[原磁腿硬删簇的四点等式 (1)](magnetic-component-deletion.md)

同图续腿与真实已停前缀的差也能去掉。对每个前缀，真实带源加全图真空的 $K$ 对任何正半空间探测集的命中概率至少是 $J,J$ 续腿源簇的命中概率。对 Poisson 标点平均，得到真实条件存活率不超过 (8) 左端。当 $E_R=1$，刚算出的 $J,J$ 存活率平均极限恰为 $C_W(u,V)/C(u,V)$，与原 Brownian 桥的实际存活率相等。逐前缀差非负，故差在前缀律的 $L^1$ 中趋零，乘回任意 $0\le E_R\le1$ 也成立。由此 (9) 读取同一份真实 $K$ 与无权首达前缀。[恢复前缀所接真空的正序比较](first-plane-magnetic-mass.md)

还可在 $P$ 上找到唯一正测度 $\lambda_E$，使
$$
 F_E(t,\xi)=A\int_{\mathbb R^2}
      \frac{\lambda_E(d\zeta)}{\sqrt{t^2+|\xi-\zeta|^2}},
 \qquad
 0\le\lambda_E\le\lambda_1,\qquad t>0 .                          \tag{11}
$$
这里 $\xi,\zeta$ 是切向坐标。把三维源 $u$ 投到平面的 $\lambda_1$ 是 Brownian 首达分布，
$$
 P_s(\xi)=\frac{s}{2\pi(s^2+|\xi|^2)^{3/2}},\qquad
 \lambda_1(d\xi)=
 \left[\int u(a)P_{-a_1}(\xi-a_\parallel)\,da\right]d\xi .
$$

为证正性，在 (9) 选目标紧含于 $0<y_1<d$，在其前方 $d<x_1<d+\epsilon$ 的平行带内放一个硬障碍。具体取仅依赖法向、在整条开带上为正且在其外为零的光滑剖面，先作切向紧截断，再乘有限强度 $T$。(9) 对所有非负目标的非负性给 $F_E(y)\ge[C_W(W F_E)](y)$。右边是从 $y$ 出发的自由 Brownian 在 $W$ 软杀死处读 $F_E$ 的期望，未杀死时记零。剖面所在处的 $F_E$ 有共同上界。先用同一指数钟去掉切向截断，再令 $T\to\infty$。一维法向 Brownian 几乎必到达高度 $d$，从该点立即进入开带。相应杀死时刻遂趋于第一次到达 $d$，有界收敛和切向首达 Poisson 核给
$$
 F_E(j,\cdot)\ \ge\ P_{d-j}*F_E(d,\cdot)
            = P_{2(d-j)}*F_E(j,\cdot),\qquad 0<j<d .            \tag{12}
$$
最后的等式使用有界调和函数在更高半空间的 Poisson 延拓。由 $P_s*F_E(j)=F_E(j+s)$，(12) 强迫 $-\partial_1 F_E\ge0$。把同一式用于 $1-E_R$，得到
$$
 0\le H_E(j,\xi):=-\frac{1}{2\pi A}\partial_1F_E(j,\xi)
     \le -\frac{1}{2\pi A}\partial_1 F_1(j,\xi)
     =(P_j*\lambda_1)(\xi).
$$
每个正高度的 $H_E$ 调和，向更高半空间按 $P_s$ 延拓。在 $j\downarrow0$ 时这些密度具有共同质量上界和紧性，上式使每一弱极限都是 $\lambda_1$ 的子测度。取极限便有 $H_E(t)=P_t*\lambda_E$，近似恒等元使 $\lambda_E$ 唯一。再从 $t$ 积到无穷，用 $F_E(+\infty,\xi)=0$ 和 $\int_t^\infty P_j(\xi)\,dj=(2\pi\sqrt{t^2+|\xi|^2})^{-1}$，即得 (11)。

因此，停止平面还携带一枚可同真实前缀耦合的 Brownian 入口 $\Xi$。例如只记录首达点 $Z$ 及一个紧的前缀标记，沿它们的联合收敛子列工作，给定未来目标 $V$ 的联合律由
$$
 P_{uV}(\alpha\in E,\ \Xi\in d\xi)
              =\frac{(C V)(0,\xi)}{C(u,V)}\,\lambda_E(d\xi)     \tag{13}
$$
确定。严格地，可先对该前缀标记的连续非负测试应用 (11)，取可数稠密测试的共同子列。$\lambda_E$ 对测试线性、正、对单位测试的测度有限，故给正的联合测度。(10) 与 (11) 使其前缀边际正是所取物理律。真实首达点也可先限制在大紧盒内再撤去，跨到该盒之外的六面像点估计保证紧性。

对任何 $W\ge0$ 紧含前半空间，由预解记号有 $\int V F_E-\int W F_E C_W V=\int (C_W V)(0,\xi)\lambda_E(d\xi)$。所以条件于 $(\alpha,\Xi)$，可从 $\Xi$ 抽一条终端按 $V$ 加权的 Brownian Green 桥，其在 $H^+$ 的占据与真实极限的前半占据和 $\alpha$ 有准确联合律。给定 $\Xi$ 后新桥与 $\alpha$ 独立。多个窗口由对势求和同时实现。这里说的是联合律的构造，$\Xi$ 不必能由无序占据单独恢复。

设 $\mu$ 为原 $K$ 的 Brownian 占据极限。固定平面上，$\operatorname{supp}\mu$ 与正半空间占据支撑的闭包有相同交集，几乎必成立。真实 Brownian 路径一旦在该平面取值而附近没有正侧路径点，该时刻就是法向 Brownian 在高度零的局部极大；用有理区间覆盖，任一固定正长度区间的最大值在零无原子。随机时长 Green 桥通过先固定时长、按端窗加权积分继承这条性质。起端和终端都严格离面。给定 $\alpha,\Xi$，若 $Z\ne\Xi$，一条由 $\Xi$ 出发的三维 Brownian 路径几乎必不命中单独指定的 $Z$，它在这个有限随机时长上的轨迹又是紧的；若 $Z=\Xi$，Brownian 起步后立即进入正侧。故耦合 (13) 有精确读数
$$
              P_{uV}(Z\in\operatorname{supp}\mu)
                         =P_{uV}(Z=\Xi).                          \tag{14}
$$
这将无权首达点的可见性化为两枚具体平面坐标的对角质量。两坐标的边际信息本身还不能决定 (14) 的数值。

若全尺度 $q(r)=r^{-1}\ell(r)$ 且 $\ell$ 正慢变，即使 $\ell(r)\to0$，在所取的无接触高斯 Coulomb 记录上 (7)–(14) 同样成立。对任意固定 $M$ 有 $\sum_{|x|\le Mr}G(x)^2\le C_M r^3q(r)^2$。这是 Potter 界取幂损失小于 $1/2$ 后的三维壳求和，有限小半径归入常数。干净的足够大固定倍扩大盒中 $\inf_{i,x\in B}G_J(i,x)\ge c q(r)$，因为全格同尺度腿由 MMS 下盖，而六面像的 $O(q(Lr))$ 费用可取 $L$ 大到压低。故 (7) 的中继分子分母都带 $q(r)^2$，反 Hölder 常数仍逐格尺度一致。在宏观窗口上矩阵的 $L^2\to L^\infty$ 平方费用是 $O(a_R^2 R^3\sum_{|x|\le C R}G(x)^2)=O(1)$，其余清除流估计不变。对只知一条 Newton 切点、没有上述历史尺度比较的情形，(1)–(6) 已适用；此处的逐前缀 (7) 尚未据此建立。[正则变化 Coulomb 核的尺度与规范](volume-band-power.md)
